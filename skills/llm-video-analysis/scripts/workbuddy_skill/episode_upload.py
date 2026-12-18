"""Confirm and bind a versioned original without passing API credentials to storage."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import os
from typing import Any, BinaryIO
from urllib.parse import urlsplit

import httpx

from .client import ApiClient, resource_id
from .config import trusted_base
from .errors import SkillError

_TYPES = {
    ".mp4": "video/mp4",
    ".mov": "video/quicktime",
    ".webm": "video/webm",
    ".mkv": "video/x-matroska",
}


async def _transfer(url: str, fields: dict[str, str], stream: BinaryIO, mime: str) -> None:
    async with (
        httpx.AsyncClient(
            follow_redirects=False, trust_env=False, timeout=httpx.Timeout(30, connect=5)
        ) as client,
        client.stream(
            "POST", url, data=fields, files={"file": ("episode", stream, mime)}
        ) as response,
    ):
        if response.status_code not in (200, 201, 204):
            raise SkillError("UPLOAD_REJECTED", "Check storage and the original upload.", 4)


def _validate_grant(api: ApiClient, grant: dict[str, Any], mime: str) -> str:
    invalid = SkillError("INVALID_UPLOAD_GRANT", "Unexpected upload authorization.", 4)
    url, media, fields = grant.get("uploadUrl"), grant.get("mediaId"), grant.get("formFields")
    if not isinstance(media, str) or not isinstance(url, str) or not isinstance(fields, dict):
        raise invalid
    parts = urlsplit(url)
    trusted_base(f"{parts.scheme}://{parts.netloc}", dev=api.config.dev)
    if (
        parts.username is not None
        or parts.fragment
        or parts.query
        or not all(isinstance(v, str) for v in fields.values())
        or "file" in fields
        or not fields.get("policy")
        or not fields.get("x-amz-signature")
        or fields.get("Content-Type") != mime
        or not fields.get("x-amz-meta-owner-id")
        or fields.get("key") != f"media/{fields.get('x-amz-meta-owner-id')}/{media}/original"
    ):
        raise invalid
    return resource_id(media)


def upload_episode(
    api: ApiClient, subject: str, path: str, args: argparse.Namespace
) -> dict[str, Any]:
    file = args.file
    previous = None if args.previous_media_id == "none" else resource_id(args.previous_media_id)
    mime = _TYPES.get(file.suffix.lower())
    if (
        not mime
        or not 1 <= args.number <= 1000
        or not 1 <= args.duration_ms <= 600_000
        or file.is_symlink()
        or not file.is_file()
        or any(word in file.name.lower() for word in ("试看", "预览", "preview"))
    ):
        raise SkillError("INVALID_EPISODE", "Provide a full episode and its measured duration.", 2)
    with file.open("rb") as stream:
        size = os.fstat(stream.fileno()).st_size
        if not 0 < size <= 5 * 1024**3:
            raise SkillError("INVALID_EPISODE", "File size must be between 1 byte and 5 GiB.", 2)
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        stream.seek(0)
        meta = {"fileName": file.name, "contentType": mime, "sizeBytes": size}
        source = {
            "number": args.number,
            "previousMediaId": previous,
            "durationMs": args.duration_ms,
        }
        plan = {**source, **meta, "sha256": digest, "projectId": args.project_id}
        if args.confirm_upload is None and not args.confirm_full_episode:
            return {"preview": True, **plan}
        if args.confirm_upload != digest or not args.confirm_full_episode:
            raise SkillError(
                "CONFIRMATION_REQUIRED", "Confirm the original episode and SHA-256.", 2
            )

        host = api.config.base_url
        state = api.state
        record = state.submission(host, subject, path + "/upload", plan)
        with state.guard("episode:" + record["key"]):
            record = state.submission(host, subject, path + "/upload", plan)
            if record["result"] is None:
                project = api.request("GET", path, expected_subject=subject)
                episode = next((e for e in project["episodes"] if e["number"] == args.number), None)
                if (
                    episode is None
                    or episode["mediaId"] != previous
                    or episode["status"] not in {"EMPTY", "READY", "FAILED", "CANCELLED", "EXPIRED"}
                    or args.duration_ms > project["maxDurationMs"]
                ):
                    raise SkillError(
                        "SERIES_CONFLICT", "Refresh the project and check the source.", 5
                    )
                grant = api.request(
                    "POST",
                    "/api/v1/media/uploads",
                    payload=meta,
                    idempotency_key=record["key"],
                    expected_subject=subject,
                )
                media = _validate_grant(api, grant, mime)
                if state.account(host) != subject:
                    raise SkillError("ACCOUNT_CHANGED", "Check the active account.", 3)
                # The non-idempotent storage POST may run once only, even after a crash.
                state.accepted(record["fingerprint"], {"mediaId": media})
                try:
                    asyncio.run(
                        asyncio.wait_for(
                            _transfer(grant["uploadUrl"], grant["formFields"], stream, mime), 600
                        )
                    )
                except (httpx.HTTPError, TimeoutError, OSError):
                    raise SkillError(
                        "UPLOAD_UNCERTAIN",
                        "Repeat the same command to check the object without uploading again.",
                        4,
                    ) from None
            else:
                media = resource_id(record["result"]["mediaId"])

    confirmation = f"/api/v1/media/{media}/upload-confirmations"
    confirmed = api.request(
        "POST",
        confirmation,
        expected_subject=subject,
        idempotency_key=state.submission(host, subject, confirmation, {})["key"],
    )
    if confirmed.get("id") != media or confirmed.get("status") != "UPLOADED":
        raise SkillError("INVALID_RESPONSE", "Upload confirmation is incomplete.", 4)
    attach = path + "/sources"
    body = {**source, "mediaId": media, "confirmedFullEpisode": True}
    return api.request(
        "POST",
        attach,
        payload=body,
        expected_subject=subject,
        idempotency_key=state.submission(host, subject, attach, body)["key"],
    )
