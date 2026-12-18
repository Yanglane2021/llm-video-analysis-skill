# LLM Video Analysis Skill (`llm-video-analysis`)

> **短视频与短剧云端分析** · 拆解微信视频号、抖音等平台的公开短视频，提取口播和带时间戳的分镜。也可按集管理红果短剧，对比开场、冲突、反转和片尾悬念。
>
> **Video and Short Drama Analysis** · Transcribe public clips, review scenes by timestamp, and compare verified drama episodes across completed reports.

Powered by **[LLMAnalyzeVideo (czrw.com.cn)](https://www.czrw.com.cn)** · Version `0.4.0` · Published by **北京创智融维科技有限责任公司**

---

## v0.4.0 剧集工作区

1. 用红果公开分享链接导入目录，先核对剧名、目标集号和预览集号。分享页可能只有试看，不能据此认定正片。
2. 在 [剧集工作区](https://www.czrw.com.cn/series) 或支持剧集接口的桌面客户端中，逐集确认有权使用的完整片源。上传和启动分析需要分别确认。
3. 查看逐集报价和总积分上限，确认后才启动批次。可以暂停后续派发，查看进度和已完成报告。
4. 对比已完成集数的黄金三秒、人物关系、反转和片尾悬念。汇总时会列出缺集。

[剧集操作与恢复说明](skills/llm-video-analysis/references/series.md) · 桌面剧集接口需要服务端启用。若客户端无法获取目录，请使用网站剧集工作区，避免将短剧链接提交为普通视频。

## 核心能力 / Key Capabilities

- **短视频云端全链路拆解**：输入公开视频链接，云端自动完成拉流、语音转写、关键帧抽帧与六维结构化拆解报告。
- **开场与产品定位**：精准识别黄金 3 秒开场话术、镜头切换节点、口播台词与产品首次出场时间戳。
- **本地视觉草稿模式**：支持云端预处理（转写 + 关键帧拼图）后，在宿主 Agent 中结合本地视觉模型生成拍摄脚本与分镜草稿，并附带离线结构校验器。
- **历史报告检索与恢复**：查询历史分析任务、断点恢复轮询状态、分页拉取完整分析与创意报告。
- **安全与隐私优先**：使用 OAuth 2.0 Authorization Code + PKCE 登录用户自有账号，凭据仅存储于系统原生密钥链（macOS Keychain / Windows Credential Manager），不分发任何共享 API Key；Python 依赖采用独立虚拟环境与 SHA-256 哈希锁安装。

---

## 快速安装 / Quick Install

### 1. `skills.sh`（支持 Claude Code、Cursor、Codex、OpenCode、Gemini CLI 等）

```bash
npx skills add Yanglane2021/llm-video-analysis-skill
```

### 2. ClawHub / OpenClaw

```bash
npx clawhub install llm-video-analysis
```

### 3. Hermes Agent（Hermes Skills Hub）

```bash
hermes skills install Yanglane2021/llm-video-analysis-skill
```

### 4. Claude Code Marketplace

```text
/plugin marketplace add Yanglane2021/llm-video-analysis-skill
/plugin install llm-video-analysis@llm-video-analysis-skill
```

### 5. OpenAI Codex / 手动导入

从本仓库的 [GitHub Releases](https://github.com/Yanglane2021/llm-video-analysis-skill/releases/tag/v0.4.0) 下载 `llm-video-analysis-0.4.0-codex.zip`，解压至 Codex 的 `skills/` 目录即可。

### 6. 腾讯 WorkBuddy / SkillHub

从 [GitHub Releases](https://github.com/Yanglane2021/llm-video-analysis-skill/releases/tag/v0.4.0) 下载 `llm-video-analysis-0.4.0.zip`，在 WorkBuddy 桌面端「专家·技能·连接器 → 导入技能」中直接导入。

---

## 使用示例 / Example Prompts

- “查一下我的剧集项目，列出哪些集已经有报告，哪些还缺正片。”
- “对比已分析的前十集，按集号列出第一个反转和结尾悬念，给出时间戳。”

- “帮我拆解这条视频号公开链接，列出每一段的时间戳、口播和画面。”
- “这条产品视频开头怎么吸引观众？产品第一次出现在哪一秒？请指出对应的关键帧。”
- “用上次已处理的视频素材，帮我写一份拍摄脚本和分镜草稿。”
- “Break down this public short video by timestamp, dialogue, and visuals.”

---

## 运行环境与计费说明 / Requirements & Billing

- **运行环境**：Python 3.12，支持 macOS（Apple Silicon 原生二进制；Intel macOS 支持 `--allow-source-build`）与 Windows x64。
- **账号与计费**：需登录 [LLMAnalyzeVideo](https://www.czrw.com.cn) 账号；普通短视频最多处理前 5 分钟，预处理和分析以账号当前报价为准。剧集按每集开始的分钟数分别计费，单集最长 10 分钟。导入目录、查询任务和读取已有报告不启动新的付费分析。
- **详细文档**：
  - 技能指令：[skills/llm-video-analysis/SKILL.md](skills/llm-video-analysis/SKILL.md)
  - 隐私与认证说明：[skills/llm-video-analysis/references/privacy-and-auth.md](skills/llm-video-analysis/references/privacy-and-auth.md)
  - 接口契约：[skills/llm-video-analysis/references/api.md](skills/llm-video-analysis/references/api.md)
  - 依赖与许可证清单：[skills/llm-video-analysis/references/DEPENDENCIES.md](skills/llm-video-analysis/references/DEPENDENCIES.md)

---

## License

The Skill definition and client scripts in this repository are licensed under the [MIT License](LICENSE). Third-party Python dependencies installed at runtime follow their respective upstream licenses (including `certifi` under MPL-2.0); see [DEPENDENCIES.md](skills/llm-video-analysis/references/DEPENDENCIES.md) for the complete audited dependency table.
