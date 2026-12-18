"""Desktop series commands. Keep ordinary URL analysis and episode billing separate."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from .client import ApiClient, resource_id
from .episode_upload import upload_episode
from .errors import SkillError

ROOT = "/api/v1/series-projects"


def register_series[P: argparse.ArgumentParser](commands: argparse._SubParsersAction[P]) -> None:
    listing = commands.add_parser("series-list")
    listing.add_argument("--cursor")
    opening = commands.add_parser("series-open")
    opening.add_argument("--source-url", required=True)
    commands.add_parser("series-report").add_argument("job_id")
    for name in ("show", "upload", "quote", "start", "control", "insights"):
        cmd = commands.add_parser("series-" + name)
        cmd.add_argument("project_id")
        if name == "upload":
            cmd.add_argument("--number", type=int, required=True)
            cmd.add_argument("--file", type=Path, required=True)
            cmd.add_argument("--duration-ms", type=int, required=True)
            cmd.add_argument("--previous-media-id", required=True, help="Current UUID or none")
            cmd.add_argument("--confirm-upload", metavar="SHA256")
            cmd.add_argument("--confirm-full-episode", action="store_true")
        if name in ("quote", "start"):
            cmd.add_argument("--numbers", required=True, help="Example: 1-3,5,52")
        if name in ("start", "control"):
            cmd.add_argument("--revision", type=int, required=True)
            cmd.add_argument("--confirm-charge", action="store_true")
        if name == "start":
            cmd.add_argument("--max-credits", type=int, required=True)
        if name == "control":
            cmd.add_argument("action", choices=["pause", "resume", "cancel"])
            cmd.add_argument("--confirm-cancel", action="store_true")
        if name == "insights":
            cmd.add_argument("--after", type=int, default=0)


def episode_numbers(value: str) -> list[int]:
    selected: set[int] = set()
    error = SkillError("INVALID_EPISODES", "Select distinct episodes 1–1000, e.g. 1-3,5.", 2)
    for part in value.split(","):
        if not re.fullmatch(r"[1-9][0-9]{0,3}(?:-[1-9][0-9]{0,3})?", part):
            raise error
        limits = part.split("-")
        first, last = int(limits[0]), int(limits[-1])
        if not first <= last <= 1000:
            raise error
        for number in range(first, last + 1):
            if number in selected:
                raise error
            selected.add(number)
    return sorted(selected)


def _quote(project: dict[str, Any], numbers: list[int]) -> dict[str, Any]:
    selected = [ep for ep in project["episodes"] if ep["number"] in numbers]
    if (
        project["status"] in ("RUNNING", "PAUSED")
        or sorted(ep["number"] for ep in selected) != numbers
        or any(
            ep["status"] != "READY"
            or not ep["mediaId"]
            or type(ep["estimatedCredits"]) is not int
            or ep["estimatedCredits"] <= 0
            for ep in selected
        )
    ):
        raise SkillError("SERIES_NOT_READY", "Check the batch and all selected full episodes.", 5)
    total = sum(ep["estimatedCredits"] for ep in selected)
    return {
        "projectId": project["id"],
        "title": project["title"],
        "revision": project["revision"],
        "mode": "drama",
        "episodes": selected,
        "numbers": numbers,
        "maxCredits": total,
        "creditsPerMinute": project["creditsPerMinute"],
        "balance": project["balance"],
        "sufficientBalance": project["balance"] >= total,
    }


def run_series(api: ApiClient, args: argparse.Namespace) -> dict[str, Any]:
    subject = api.state.account(api.config.base_url)

    def write(path: str, body: dict[str, Any]) -> dict[str, Any]:
        receipt = api.state.submission(api.config.base_url, subject, path, body)
        return api.request(
            "POST", path, payload=body, expected_subject=subject, idempotency_key=receipt["key"]
        )

    cmd = args.command
    if cmd == "series-list":
        params = {"cursor": resource_id(args.cursor)} if args.cursor else {}
        return api.request("GET", ROOT, params=params, expected_subject=subject)
    if cmd == "series-open":
        url = urlsplit(args.source_url)
        if (
            url.scheme != "https"
            or url.netloc.lower() != "novelquickapp.com"
            or not re.fullmatch(r"/s/[A-Za-z0-9_-]{1,128}/?", url.path)
        ):
            raise SkillError("INVALID_SERIES_URL", "Use an HTTPS Hongguo share link.", 2)
        return write(ROOT, {"sourceUrl": "https://novelquickapp.com" + url.path.rstrip("/") + "/"})
    if cmd == "series-report":
        job = resource_id(args.job_id)
        drama = api.request("GET", f"/api/v1/reports/{job}/drama", expected_subject=subject)
        if not all(
            key in drama
            for key in ("opening", "beats", "ending", "adaptation", "retention", "characters")
        ):
            raise SkillError("INVALID_RESPONSE", "Incomplete episode report.", 4)
        return {"jobId": job, "drama": drama}
    path = ROOT + "/" + resource_id(args.project_id)
    if cmd == "series-insights":
        if not 0 <= args.after <= 1000:
            raise SkillError("INVALID_CURSOR", "Use nextAfter from the previous page.", 2)
        return api.request(
            "GET", path + "/insights", params={"after": args.after}, expected_subject=subject
        )
    if cmd == "series-upload":
        return upload_episode(api, subject, path, args)
    if cmd in ("series-start", "series-control"):
        if args.revision < 1:
            raise SkillError("INVALID_REVISION", "Use the confirmed project revision.", 2)
        if cmd == "series-start":
            if not args.confirm_charge or not 1 <= args.max_credits <= 1_000_000:
                raise SkillError("CONFIRMATION_REQUIRED", "Confirm episodes and exact cost.", 2)
            # The server recalls an accepted key before checking revision or balance.
            return write(
                path + "/batches",
                {
                    "revision": args.revision,
                    "mode": "drama",
                    "numbers": episode_numbers(args.numbers),
                    "maxCredits": args.max_credits,
                },
            )
        if (args.action == "resume" and not args.confirm_charge) or (
            args.action == "cancel" and not args.confirm_cancel
        ):
            raise SkillError("CONFIRMATION_REQUIRED", "Confirm the requested batch action.", 2)
        return write(path + "/controls", {"revision": args.revision, "action": args.action})
    project = api.request("GET", path, expected_subject=subject)
    if cmd == "series-quote":
        return _quote(project, episode_numbers(args.numbers))
    return project
