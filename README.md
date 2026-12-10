# LLM Video Analysis Skill (`llm-video-analysis`)

> **视频拆解云端分析** — 输入可公开解析的短视频链接，一键获取带时间戳的口播转写、关键帧拆解、开场话术分析、产品出场定位与拍摄分镜脚本。
>
> **Cloud Video Analysis** — Turn any publicly accessible short video link into a timestamped scene breakdown with speech transcription, keyframes, opening hook analysis, product appearance timing, and shooting scripts.

Powered by **[LLMAnalyzeVideo (czrw.com.cn)](https://www.czrw.com.cn)** · Version `0.3.1` · Published by **北京创智融维科技有限责任公司**

---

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

从本仓库的 [GitHub Releases](https://github.com/Yanglane2021/llm-video-analysis-skill/releases) 下载 `llm-video-analysis-0.3.1-codex.zip`，解压至 Codex 的 `skills/` 目录即可。

### 6. 腾讯 WorkBuddy / SkillHub

从 [GitHub Releases](https://github.com/Yanglane2021/llm-video-analysis-skill/releases) 下载 `llm-video-analysis-0.3.1.zip`，在 WorkBuddy 桌面端「专家·技能·连接器 → 导入技能」中直接导入。

---

## 使用示例 / Example Prompts

- “帮我拆解这条视频号公开链接，列出每一段的时间戳、口播和画面。”
- “这条产品视频开头怎么吸引观众？产品第一次出现在哪一秒？请指出对应的关键帧。”
- “用上次已处理的视频素材，帮我写一份拍摄脚本和分镜草稿。”
- “Break down this public short video by timestamp, dialogue, and visuals.”

---

## 运行环境与计费说明 / Requirements & Billing

- **运行环境**：Python 3.12，支持 macOS（Apple Silicon 原生二进制；Intel macOS 支持 `--allow-source-build`）与 Windows x64。
- **账号与计费**：需登录 [LLMAnalyzeVideo](https://www.czrw.com.cn) 账号；云端分析或预处理按每开始一分钟 100 积分计费（单条最多处理前 5 分钟），查询历史报告与任务状态免费。
- **详细文档**：
  - 技能指令：[skills/llm-video-analysis/SKILL.md](skills/llm-video-analysis/SKILL.md)
  - 隐私与认证说明：[skills/llm-video-analysis/references/privacy-and-auth.md](skills/llm-video-analysis/references/privacy-and-auth.md)
  - 接口契约：[skills/llm-video-analysis/references/api.md](skills/llm-video-analysis/references/api.md)
  - 依赖与许可证清单：[skills/llm-video-analysis/references/DEPENDENCIES.md](skills/llm-video-analysis/references/DEPENDENCIES.md)

---

## License

The Skill definition and client scripts in this repository are licensed under the [MIT License](LICENSE). Third-party Python dependencies installed at runtime follow their respective upstream licenses (including `certifi` under MPL-2.0); see [DEPENDENCIES.md](skills/llm-video-analysis/references/DEPENDENCIES.md) for the complete audited dependency table.
