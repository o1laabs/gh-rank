# GitHub 热度项目排行榜

> 生成时间 **2027-01-02 07:58** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

## 五榜口径

| 榜 | 含义 | 指标 | 数据来源 |
|---|---|---|---|
| **A 累计星数** | 历史积累，看格局 | `stargazerCount` | GitHub GraphQL |
| **E 近 7 天爆发榜** | 爆发度 = 7天新增 ÷ 7天前总星数 | star-history 曲线差分 | api.star-history.com |
| **B 近 30 天增长** | 当下热度，近 30 天新增 ★ | star-history 曲线差分 | api.star-history.com |
| **C 综合活跃** | 真的在动，近 30 天 | commits×1 + PR×3 + 贡献者×2 + release×5 | GitHub GraphQL |
| **D 新秀榜** ⭐默认 | 蹿升最快的新仓 | 建仓 < 12 月，按 **日均涨星 = ★÷年龄** | GitHub GraphQL |

**「质量」列**：A/B/C/D 等级 + 0~100 分。由**采用度信号**算出，不只看星数 —— fork/★(35%) + 贡献者(25%) + issue 关闭率(20%) + 发版数(10%) + 关注比(10%)。标 ⚠ 的是可疑信号（如 `高星低采用`＝★ 高但 fork/★ 极低、`新仓无发版` 等）。**星数可以刷，fork 和 issue 很难刷** —— 这是区分「真有人用」和「只是被收藏」的关键。

**视图**: 「全部」（默认）把 12 个分类合并去重后统一排名，每行标注所属分类；点分类标签可切到单分类视图。跨分类重复的仓库只保留一次，标签合并（如 `langchain` 同时属「AI Agent 框架」和「RAG 框架」）。

### ⚠️ 用这份榜单前必须知道的四件事

1. **B 榜（增长）是逆向解析出来的，不是官方数据。** GitHub 官方 API **不提供星标时间序列**（`stargazers` 端点与 GraphQL `stargazers` 均已下线/受限，实测返回 0），所以 B 榜的「近 30 天新增」是从 star-history.com 渲染出的 SVG 里**反解坐标**得到的。已用 6 个仓库的 `created_at` 交叉验证：曲线起点与建仓日**逐日吻合**，终点与今日吻合，总星数误差 <0.15%。但它是曲线插值，**不是逐日精确值**，看趋势可以，别当审计数字。
2. **C 榜已剔除 bot PR。** 实测发现头部项目（如 openai/codex）近 30 天 100 个 PR **全部来自 bot**，人类 PR 为 0 —— 如果只数 PR 总数，会把自动化流水线误判成「社区活跃」。表内 `bot n/m` 显示被剔除的比例。PR 数受 `first:100` 上限约束，满 100 且窗口内未结束的标 `⚠截断`，**真实值只会更高，不可当精确值比较**。
3. **E 榜是「爆发度」榜，不是「增量」榜 —— 两者结论完全不同。** 实测直接按「7 天新增星数」排序，**12/12 个分类的 top10 与 30 天榜完全相同**（189 个仓库的 7d/30d 比值中位 0.179、标准差仅 0.045，分布过窄）。中间还试过「升温倍数」(7天日均÷30天日均)，区分度也差（σ/中位 仅 0.24），且因曲线末端采样稀疏导致中位 0.765、仅 1/175 &gt;1.0，容易被误读成「都在减速」。最终改用**爆发度 = 7天新增 ÷ 7天前总星数**，σ/中位 = 2.30（区分度约为前者 10 倍），**且基数小的新项目能自然浮上来** —— 例如 AI Agent 记忆 分类榜首 `langchain-ai/langmem` 总星数仅 1,684，任何按增量排序的榜单都看不到它。门槛：总星数 ≥800 且 7 天新增 ≥15，滤掉「3 星涨到 6 星」的小样本噪音。
4. **D 榜与 A/B/C 榜的数据源不同，因此不可横向比较。** A/B/C 的候选池来自 OSSInsight 的 138 个分类清单，那些清单是**人工策展的成熟项目**（实测各分类中位年龄 900~2000 天，1 年内新仓基本为 0）；若只从该池里筛「建仓 <12 月」，**12 个分类里有 11 个会是空的**。所以 D 榜改用 GitHub Search 独立发现新仓库（topic + 建仓日期 + 星数门槛）。**D 榜回答「这个领域最近冒出了什么」，A/B/C 回答「这个领域的老牌选手谁更强」。**

---

## 全部（425 个唯一仓库 + 872 个新仓） — 跨分类去重，每行标注所属分类

*分类清单 425 个成熟项目 ｜ D 榜另有 872 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 48,742★ · 18d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 303,744★ · 142d | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **morluto/rea** | MCP 服务 | 519,425★ · 263d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 4 | **the-shop/mitnc** | 其他（未归类） | 26,799★ · 14d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 5 | **DeadInternetStudios/wet-pixels** | 游戏引擎 | 5,238★ · 3d | C 33 ⚠关注比异常 | Python | 2027-01-01 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 6 | **anomalyco/blood** | 其他（未归类） | 35,650★ · 21d | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 7 | **wrong-nebula/sculta** | MCP 服务 | 43,658★ · 31d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 8 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 88,741★ · 69d | D 15 ⚠关注比异常 | Dart | 2027-01-01 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 9 | **DietrichGebert/ponytail** | 其他（未归类） | 223,855★ · 204d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 10 | **mattpocock/skills** | 其他（未归类） | 364,784★ · 333d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +9,470★/7d · 爆发 55.47% | C 40 | TypeScript | 2027-01-01 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 2 | **NVlabs/nanolize** | 其他（未归类） | +1,706★/7d · 爆发 54.11% | D 20 ⚠新仓无发版 | Python | 2026-12-30 | Start nano. Stay nano. Nano code2video. https://discord.com/invite/dfV |
| 3 | **anomalyco/blood** | 其他（未归类） | +9,756★/7d · 爆发 37.68% | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 4 | **Leonxlnx/cinetic** | 其他（未归类） | +4,167★/7d · 爆发 31.62% | D 18 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 5 | **Koimsurai/Arke** | 其他（未归类） | +7,243★/7d · 爆发 26.53% | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **LewisOrton/tailremote** | 其他（未归类） | +4,317★/7d · 爆发 25.64% | C 36 ⚠关注比异常 | C | 2027-01-01 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **NVIDIA/NOCA** | 其他（未归类） | +2,868★/7d · 爆发 22.73% | D 21 | Python | 2026-12-31 | NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for de |
| 8 | **gelenmedya/rustyfiles** | 其他（未归类） | +4,231★/7d · 爆发 17.07% | D 29 | Rust | 2027-01-01 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 9 | **SoMarkAI/OXR** | 其他（未归类） | +655★/7d · 爆发 15.79% | D 8 ⚠新仓无发版 | Python | 2026-11-06 | An open-source document parsing model with SOTA accuracy and speed, us |
| 10 | **PrimeIntellect-ai/prime-agent** | 其他（未归类） | +2,874★/7d · 爆发 14.01% | C 42 | Rust | 2027-01-01 | A self-improving RLM agent for coding workflows and long-running auton |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | 其他（未归类） | +9,756★ | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 2 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +9,470★ | C 40 | TypeScript | 2027-01-01 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 3 | **mattpocock/skills** | 其他（未归类） | +8,392★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | +7,400★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2027-01-01 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **Koimsurai/Arke** | 其他（未归类） | +7,243★ | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **deepseek-ai/deepseek-harness** | 其他（未归类） | +7,187★ | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 7 | **stablyai/orca** | 其他（未归类） | +6,540★ | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **DietrichGebert/ponytail** | 其他（未归类） | +6,087★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 9 | **Leonxlnx/taste-skill** | 其他（未归类） | +5,006★ | D 21 | JavaScript | 2027-01-01 | Agent skills that give coding agents taste: art direction, reference i |
| 10 | **debpalash/VoiceStudio** | 其他（未归类） | +4,388★ | C 43 | Python | 2027-01-01 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 22028c/100p/3a ⚠截断 | C 39 | JavaScript | 2027-01-01 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 20933c/100p/18a ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9603c/100p/32a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2027-01-01 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | 8768c/100p/39a ⚠截断 | D 29 | Rust | 2027-01-01 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 其他（未归类） | 7961c/100p/9a ⚠截断 | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 6 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 6301c/100p/15a ⚠截断 | C 46 | Rust | 2027-01-01 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 7 | **badlogic/pi-mono** | 编码智能体 | 6055c/100p/43a ⚠截断 | C 45 | TypeScript | 2027-01-01 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 8 | **anomalyco/opencode** | 编码智能体 | 5631c/86p/38a (bot 14/100) ⚠截断 | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 5497c/100p/26a ⚠截断 | C 39 | TypeScript | 2027-01-01 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **symfony/symfony** | Web 框架 | 5154c/100p/22a ⚠截断 | A 71 | PHP | 2027-01-01 | The Symfony PHP framework |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 364,784★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 303,744★ | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 244,527★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 238,683★ | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 5 | **stablyai/orca** | 其他（未归类） | 229,850★ | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **DietrichGebert/ponytail** | 其他（未归类） | 223,855★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,017★ | B 65 | Rust | 2027-01-01 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 192,153★ | C 37 | Go | 2027-01-01 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,876★ | B 62 | Python | 2027-01-01 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,530★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 100 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,742★ · 18d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 88,741★ · 69d | D 15 ⚠关注比异常 | Dart | 2027-01-01 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 10,304★ · 19d | C 44 | JavaScript | 2027-01-01 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 132,186★ · 312d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 15,623★ · 46d | D 30 | Python | 2027-01-01 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 92,252★ · 273d | C 47 | JavaScript | 2027-01-01 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,347★ · 344d | C 39 | Python | 2027-01-01 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,293★ · 357d | B 61 | Python | 2027-01-01 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,424★ · 65d | B 59 | Kotlin | 2027-01-01 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **kajisho5/ffmpeg-skill** | 20,086★ · 121d | C 37 ⚠关注比异常 | Rust | 2027-01-01 | Video editing for AI agents: say what should change, one call makes it |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,384★/7d · 爆发 1.87% | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 2 | **badlogic/pi-mono** | +2,404★/7d · 爆发 1.87% | C 45 | TypeScript | 2027-01-01 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **Codium-ai/pr-agent** | +284★/7d · 爆发 1.66% | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 4 | **anthropics/claude-code** | +1,140★/7d · 爆发 0.71% | C 48 | TypeScript | 2027-01-01 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **continuedev/continue** | +192★/7d · 爆发 0.52% | C 39 | TypeScript | 2027-01-01 | open-source coding agent |
| 6 | **oraios/serena** | +166★/7d · 爆发 0.51% | D 24 | Python | 2026-12-28 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 7 | **All-Hands-AI/OpenHands** | +472★/7d · 爆发 0.49% | C 44 | TypeScript | 2027-01-01 | 🙌 OpenHands: AI-Driven Development |
| 8 | **openai/codex** | +678★/7d · 爆发 0.48% | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 9 | **charmbracelet/crush** | +133★/7d · 爆发 0.45% | C 35 | Go | 2027-01-01 | Glamourous agentic coding for all 💘 |
| 10 | **block/goose** | +237★/7d · 爆发 0.41% | C 42 | Rust | 2027-01-01 | an open source, extensible AI agent that goes beyond code suggestions  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,384★ | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 2 | **badlogic/pi-mono** | +2,404★ | C 45 | TypeScript | 2027-01-01 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **anthropics/claude-code** | +1,140★ | C 48 | TypeScript | 2027-01-01 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 4 | **openai/codex** | +678★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 5 | **All-Hands-AI/OpenHands** | +472★ | C 44 | TypeScript | 2027-01-01 | 🙌 OpenHands: AI-Driven Development |
| 6 | **zed-industries/zed** | +356★ | C 44 | Rust | 2027-01-01 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **google-gemini/gemini-cli** | +289★ | C 46 | TypeScript | 2027-01-01 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **Codium-ai/pr-agent** | +284★ | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 9 | **cline/cline** | +247★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **block/goose** | +237★ | C 42 | Rust | 2027-01-01 | an open source, extensible AI agent that goes beyond code suggestions  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 6055c/100p/43a ⚠截断 | C 45 | TypeScript | 2027-01-01 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 5631c/86p/38a (bot 14/100) ⚠截断 | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 3 | **openai/codex** | 1274c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 520c/98p/17a (bot 2/100) ⚠截断 | C 35 | Go | 2027-01-01 | Glamourous agentic coding for all 💘 |
| 5 | **All-Hands-AI/OpenHands** | 336c/72p/32a (bot 28/100) ⚠截断 | C 44 | TypeScript | 2027-01-01 | 🙌 OpenHands: AI-Driven Development |
| 6 | **zed-industries/zed** | 209c/99p/72a (bot 1/100) ⚠截断 | C 44 | Rust | 2027-01-01 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **google-gemini/gemini-cli** | 40c/91p/62a (bot 9/100) ⚠截断 | C 46 | TypeScript | 2027-01-01 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 93c/85p/56a (bot 15/100) ⚠截断 | C 42 | Rust | 2027-01-01 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 21c/97p/66a (bot 3/100) ⚠截断 | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 17c/91p/63a (bot 9/100) ⚠截断 | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 238,683★ | C 46 | Rust | 2027-01-01 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 161,199★ | C 48 | TypeScript | 2027-01-01 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,992★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 131,077★ | C 45 | TypeScript | 2027-01-01 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,520★ | C 46 | TypeScript | 2027-01-01 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 98,019★ | C 44 | Rust | 2027-01-01 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,837★ | C 44 | TypeScript | 2027-01-01 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,483★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,449★ | C 42 | Rust | 2027-01-01 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,679★ | D 26 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,744★ · 18d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 88,743★ · 69d | D 15 ⚠关注比异常 | Dart | 2027-01-01 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 10,304★ · 19d | C 44 | JavaScript | 2027-01-01 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 132,186★ · 312d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 8,625★ · 23d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2027-01-01 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 92,252★ · 273d | C 47 | JavaScript | 2027-01-01 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,347★ · 344d | C 39 | Python | 2027-01-01 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,293★ · 357d | B 61 | Python | 2027-01-01 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,424★ · 65d | B 59 | Kotlin | 2027-01-01 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 45,153★ · 276d | C 42 | Python | 2027-01-01 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ag2ai/ag2** | +46★/7d · 爆发 0.90% | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 2 | **openai/openai-agents-python** | +201★/7d · 爆发 0.64% | B 52 | Python | 2027-01-01 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **pydantic/pydantic-ai** | +137★/7d · 爆发 0.63% | C 46 | Python | 2027-01-01 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 4 | **langroid/langroid** | +25★/7d · 爆发 0.60% | C 39 | Python | 2027-01-01 | Harness LLMs with Multi-Agent Programming |
| 5 | **VoltAgent/voltagent** | +52★/7d · 爆发 0.46% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 6 | **crewAIInc/crewAI** | +268★/7d · 爆发 0.43% | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **mastra-ai/mastra** | +109★/7d · 爆发 0.36% | C 41 | TypeScript | 2027-01-01 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | +52★/7d · 爆发 0.20% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **langchain-ai/langchain** | +295★/7d · 爆发 0.20% | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 10 | **agno-agi/agno** | +77★/7d · 爆发 0.18% | C 42 | Python | 2027-01-01 | The proactive agent platform |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +295★ | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 2 | **crewAIInc/crewAI** | +268★ | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 3 | **openai/openai-agents-python** | +201★ | B 52 | Python | 2027-01-01 | A lightweight, powerful framework for multi-agent workflows |
| 4 | **Significant-Gravitas/AutoGPT** | +172★ | B 62 | Python | 2027-01-01 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 5 | **pydantic/pydantic-ai** | +137★ | C 46 | Python | 2027-01-01 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 6 | **mastra-ai/mastra** | +109★ | C 41 | TypeScript | 2027-01-01 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 7 | **FoundationAgents/MetaGPT** | +104★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 8 | **agno-agi/agno** | +77★ | C 42 | Python | 2027-01-01 | The proactive agent platform |
| 9 | **VoltAgent/voltagent** | +52★ | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **microsoft/JARVIS** | +52★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 1943c/91p/27a (bot 9/100) ⚠截断 | C 46 | Python | 2027-01-01 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1476c/90p/7a (bot 10/100) ⚠截断 | C 41 | TypeScript | 2027-01-01 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 896c/99p/7a (bot 1/100) ⚠截断 | B 62 | Python | 2027-01-01 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 417c/86p/3a (bot 14/100) ⚠截断 | B 52 | Python | 2027-01-01 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 145c/80p/57a (bot 20/100) ⚠截断 | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 6 | **crewAIInc/crewAI** | 186c/100p/44a ⚠截断 | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | 172c/100p/50a ⚠截断 | C 42 | Python | 2027-01-01 | The proactive agent platform |
| 8 | **ag2ai/ag2** | 91c/96p/47a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/59p/47a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/46p/29a | C 30 | Python | 2026-12-30 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,876★ | B 62 | Python | 2027-01-01 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,437★ | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,906★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,465★ | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,673★ | C 42 | Python | 2027-01-01 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,743★ | B 52 | Python | 2027-01-01 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,453★ | C 41 | TypeScript | 2027-01-01 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,043★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,368★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 22,035★ | C 46 | Python | 2027-01-01 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 124 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,745★ · 18d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 519,425★ · 263d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 43,658★ · 31d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 333,133★ · 349d | C 36 | JavaScript | 2027-01-01 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 61,828★ · 86d | B 60 | Go | 2027-01-01 | Self-hosted autonomous penetration testing platform with replayable pr |
| 6 | **Graphify-Labs/graphify** | 168,078★ · 274d | C 33 | Python | 2027-01-01 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **tt-a1i/archify** | 116,781★ · 262d | D 28 | JavaScript | 2027-01-01 | Turn any idea, plan, or codebase into an interactive diagram or one-pa |
| 8 | **Panniantong/Agent-Reach** | 132,186★ · 312d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 9 | **paperclipai/paperclip** | 126,205★ · 306d | C 35 | TypeScript | 2027-01-01 | The open-source app everyone uses to manage agents at work |
| 10 | **erkamyaman/rust-anything** | 19,112★ · 47d | C 39 | Rust | 2027-01-01 | Rewrite your app in Rust, piece by piece, checked against the original |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mcp-use/mcp-use** | +168★/7d · 爆发 1.53% | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 2 | **tavily-ai/tavily-mcp** | +33★/7d · 爆发 1.31% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 3 | **PrefectHQ/fastmcp** | +353★/7d · 爆发 1.22% | C 40 | Python | 2027-01-01 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 4 | **upstash/context7** | +592★/7d · 爆发 0.89% | C 33 | TypeScript | 2027-01-01 | Context7 Platform -- Up-to-date docs for AI agents |
| 5 | **microsoft/playwright-mcp** | +352★/7d · 爆发 0.85% | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 6 | **awslabs/mcp** | +82★/7d · 爆发 0.82% | B 52 | Python | 2026-12-31 | Open source MCP Servers for AWS |
| 7 | **modelcontextprotocol/servers** | +655★/7d · 爆发 0.71% | C 46 | TypeScript | 2027-01-01 | Model Context Protocol Reference Servers |
| 8 | **modelcontextprotocol/inspector** | +80★/7d · 爆发 0.69% | C 47 | TypeScript | 2027-01-01 | Deterministic testing tools for MCP servers |
| 9 | **stripe/agent-toolkit** | +15★/7d · 爆发 0.69% | C 38 | JavaScript | 2026-12-31 | One-stop shop for building AI-powered products and businesses with Str |
| 10 | **LaurieWired/GhidraMCP** | +84★/7d · 爆发 0.68% | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | +655★ | C 46 | TypeScript | 2027-01-01 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | +592★ | C 33 | TypeScript | 2027-01-01 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **PrefectHQ/fastmcp** | +353★ | C 40 | Python | 2027-01-01 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 4 | **microsoft/playwright-mcp** | +352★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 5 | **mcp-use/mcp-use** | +168★ | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 6 | **github/github-mcp-server** | +157★ | C 43 | Go | 2026-12-31 | GitHub's official MCP Server |
| 7 | **activepieces/activepieces** | +133★ | C 44 | TypeScript | 2027-01-01 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 8 | **anthropics/anthropic-quickstarts** | +120★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 9 | **GLips/Figma-Context-MCP** | +86★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **LaurieWired/GhidraMCP** | +84★ | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 827c/96p/40a (bot 4/100) ⚠截断 | C 40 | Python | 2027-01-01 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/servers** | 621c/92p/1a (bot 8/100) ⚠截断 | C 46 | TypeScript | 2027-01-01 | Model Context Protocol Reference Servers |
| 3 | **modelcontextprotocol/inspector** | 549c/100p/1a ⚠截断 | C 47 | TypeScript | 2027-01-01 | Deterministic testing tools for MCP servers |
| 4 | **activepieces/activepieces** | 473c/98p/26a (bot 2/100) ⚠截断 | C 44 | TypeScript | 2027-01-01 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 5 | **upstash/context7** | 157c/79p/20a (bot 21/100) ⚠截断 | C 33 | TypeScript | 2027-01-01 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 191c/96p/32a (bot 4/100) ⚠截断 | C 38 | Go | 2026-12-31 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **awslabs/mcp** | 49c/96p/62a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-31 | Open source MCP Servers for AWS |
| 8 | **mcp-use/mcp-use** | 17c/88p/31a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 9 | **github/github-mcp-server** | 45c/93p/44a (bot 7/100) ⚠截断 | C 43 | Go | 2026-12-31 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 49c/60p/34a (bot 19/79) | C 42 | TypeScript | 2026-12-30 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,367★ | C 46 | TypeScript | 2027-01-01 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 67,252★ | C 33 | TypeScript | 2027-01-01 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,746★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,684★ | C 43 | Go | 2026-12-31 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,205★ | C 40 | Python | 2027-01-01 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,423★ | C 44 | TypeScript | 2027-01-01 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,916★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,412★ | C 38 | Go | 2026-12-31 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,523★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,596★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 70 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 168,080★ · 274d | C 33 | Python | 2027-01-01 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **virgiliojr94/book-to-skill** | 41,474★ · 246d | C 36 | Python | 2027-01-01 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 3 | **xerj-org/xerj** | 27,859★ · 186d | D 29 | Rust | 2027-01-01 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **mirabase/mirabase** | 2,295★ · 26d | D 25 | TypeScript | 2027-01-01 | Open-source memory and context system for AI agents: files in, context |
| 5 | **KrisWuli006/k-graph-saas** | 1,949★ · 23d | D 18 | Python | 2026-12-31 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 6 | **gogoymh/ontology-anything** | 2,002★ · 27d | C 40 | Rust | 2026-12-28 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 7 | **ConardLi/garden-skills** | 17,340★ · 256d | C 33 | JavaScript | 2026-12-13 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 8 | **RyanCodrai/turbovec** | 17,626★ · 282d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 9 | **pixeldev52/redis-vector** | 681★ · 11d | D 0 ⚠新仓无发版 | Rust | 2026-12-31 | Indexes and queries vector embeddings alongside JSON and hash data dir |
| 10 | **Hemantdong9179/weaviate** | 680★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Weaviate is an open-source vector database for semantic and hybrid sea |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +233★/7d · 爆发 0.91% | D 29 | Python | 2027-01-01 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **OSU-NLP-Group/HippoRAG** | +17★/7d · 爆发 0.40% | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 3 | **infiniflow/ragflow** | +392★/7d · 爆发 0.40% | C 41 | Go | 2027-01-01 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **langchain-ai/langchain** | +524★/7d · 爆发 0.35% | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 5 | **Mintplex-Labs/anything-llm** | +224★/7d · 爆发 0.32% | C 36 | JavaScript | 2027-01-01 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **langgenius/dify** | +428★/7d · 爆发 0.26% | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 7 | **run-llama/llama_index** | +113★/7d · 爆发 0.21% | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 8 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +524★ | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 2 | **langgenius/dify** | +428★ | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 3 | **infiniflow/ragflow** | +392★ | C 41 | Go | 2027-01-01 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **HKUDS/RAG-Anything** | +233★ | D 29 | Python | 2027-01-01 | "RAG-Anything: All-in-One RAG Framework" |
| 5 | **Mintplex-Labs/anything-llm** | +224★ | C 36 | JavaScript | 2027-01-01 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **run-llama/llama_index** | +113★ | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 8 | **OSU-NLP-Group/HippoRAG** | +17★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1086c/99p/60a (bot 1/100) ⚠截断 | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 931c/98p/55a (bot 2/100) ⚠截断 | C 41 | Go | 2027-01-01 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **HKUDS/RAG-Anything** | 261c/100p/44a ⚠截断 | D 29 | Python | 2027-01-01 | "RAG-Anything: All-in-One RAG Framework" |
| 4 | **langchain-ai/langchain** | 145c/80p/57a (bot 20/100) ⚠截断 | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 5 | **deepset-ai/haystack** | 225c/88p/69a (bot 12/100) ⚠截断 | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 6 | **Mintplex-Labs/anything-llm** | 252c/100p/35a ⚠截断 | C 36 | JavaScript | 2027-01-01 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 7 | **run-llama/llama_index** | 14c/97p/76a (bot 3/100) ⚠截断 | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 8 | **gomate-community/TrustRAG** | 13c/7p/7a | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 164,088★ | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,437★ | B 51 | Python | 2027-01-01 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 97,527★ | C 41 | Go | 2027-01-01 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,885★ | C 36 | JavaScript | 2027-01-01 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,431★ | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,363★ | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,902★ | D 29 | Python | 2027-01-01 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,217★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,287★ | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 79 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **jesdga95/basalt** | 11,652★ · 88d | C 50 | C++ | 2027-01-01 | Local inference engine optimized for NVIDIA Blackwell |
| 2 | **Covex-Code/covex-neuron** | 3,417★ · 28d | C 48 ⚠新仓无发版 | Python | 2026-12-31 | Performance-engineered production LLM inference engine and NKI kernel  |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,831★ · 154d | C 34 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **oy-ai/konyok** | 819★ · 11d | D 13 | Rust | 2026-12-30 | Local LLM inference engine in Rust for Macs with Apple silicon. More t |
| 5 | **bojieli/ai-infra-book** | 9,162★ · 133d | D 25 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **ZackO2o/WenFeng** | 665★ · 11d | B 59 | Rust | 2027-01-01 | Zero-dependency Rust + CUDA engine for running 552B DeepSeek-V4.1-Flas |
| 7 | **incoai/splash** | 5,625★ · 106d | C 36 | C++ | 2026-12-28 | A local inference engine for Apple silicon, built around the model. |
| 8 | **mw00/MayaEngine** | 4,636★ · 88d | C 45 | C++ | 2027-01-01 | An inference engine that runs large language models locally on NVIDIA, |
| 9 | **sfumato-ai/seppia** | 1,383★ · 31d | C 42 | C++ | 2027-01-01 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 10 | **drumih/turbo-fieldfare** | 7,515★ · 169d | D 24 | Swift | 2026-12-27 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | +221★/7d · 爆发 0.55% | B 56 | Python | 2027-01-01 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | +475★/7d · 爆发 0.48% | B 58 | Python | 2027-01-01 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **ollama/ollama** | +712★/7d · 爆发 0.37% | C 37 | Go | 2027-01-01 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 4 | **open-webui/open-webui** | +550★/7d · 爆发 0.34% | C 48 | Svelte | 2027-01-01 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 5 | **mlc-ai/web-llm** | +54★/7d · 爆发 0.28% | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 6 | **mudler/LocalAI** | +138★/7d · 爆发 0.27% | C 38 | Go | 2027-01-01 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **EricLBuehler/mistral.rs** | +16★/7d · 爆发 0.20% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 8 | **ggml-org/llama.cpp** | +272★/7d · 爆发 0.19% | B 56 | C++ | 2027-01-01 | LLM inference in C/C++ |
| 9 | **nomic-ai/gpt4all** | +111★/7d · 爆发 0.14% | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 10 | **kvcache-ai/ktransformers** | +25★/7d · 爆发 0.13% | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | +712★ | C 37 | Go | 2027-01-01 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | +550★ | C 48 | Svelte | 2027-01-01 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **vllm-project/vllm** | +475★ | B 58 | Python | 2027-01-01 | A high-throughput and memory-efficient inference and serving engine fo |
| 4 | **ggml-org/llama.cpp** | +272★ | B 56 | C++ | 2027-01-01 | LLM inference in C/C++ |
| 5 | **sgl-project/sglang** | +221★ | B 56 | Python | 2027-01-01 | SGLang is a high-performance serving framework for large language mode |
| 6 | **mudler/LocalAI** | +138★ | C 38 | Go | 2027-01-01 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **nomic-ai/gpt4all** | +111★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 8 | **mlc-ai/web-llm** | +54★ | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 9 | **kvcache-ai/ktransformers** | +25★ | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 10 | **oobabooga/text-generation-webui** | +22★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2944c/100p/48a ⚠截断 | B 56 | Python | 2027-01-01 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2224c/100p/71a ⚠截断 | B 58 | Python | 2027-01-01 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 1941c/84p/16a (bot 16/100) ⚠截断 | C 38 | Go | 2027-01-01 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 948c/100p/75a ⚠截断 | B 56 | C++ | 2027-01-01 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 878c/41p/3a (bot 59/100) ⚠截断 | C 48 | Svelte | 2027-01-01 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 276c/100p/48a ⚠截断 | C 37 | Go | 2027-01-01 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 26c/99p/31a (bot 1/100) ⚠截断 | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **EricLBuehler/mistral.rs** | 1c/58p/21a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 9 | **jmorganca/ollama-js** | 6c/44p/21a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 10 | **mlc-ai/web-llm** | 6c/31p/25a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 192,153★ | C 37 | Go | 2027-01-01 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,683★ | C 48 | Svelte | 2027-01-01 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 141,574★ | B 56 | C++ | 2027-01-01 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 100,035★ | B 58 | Python | 2027-01-01 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,332★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,265★ | C 38 | Go | 2027-01-01 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,775★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,378★ | B 56 | Python | 2027-01-01 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,549★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 27,057★ | D 19 | C++ | 2026-12-31 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 126 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 98,670★ · 293d | C 32 | TypeScript | 2026-12-27 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,252★ · 272d | C 34 | Python | 2027-01-01 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 27,859★ · 186d | D 29 | Rust | 2027-01-01 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,652★ · 53d | C 33 | TypeScript | 2027-01-01 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **TencentCloud/TencentDB-Agent-Memory** | 31,783★ · 270d | D 24 | TypeScript | 2027-01-01 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 6 | **rohitg00/agentmemory** | 31,237★ · 311d | C 36 | TypeScript | 2027-01-01 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 7 | **mirabase/mirabase** | 2,295★ · 26d | D 25 | TypeScript | 2027-01-01 | Open-source memory and context system for AI agents: files in, context |
| 8 | **TencentCloud/Octop** | 14,163★ · 178d | C 42 | Python | 2026-12-31 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 9 | **deeplethe/utopia** | 8,510★ · 148d | C 49 | Rust | 2027-01-01 | World's first open-source enterprise world model. |
| 10 | **StarTrail-org/PixelRAG** | 11,486★ · 218d | D 25 | Python | 2026-12-26 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginnin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langmem** | +15★/7d · 爆发 0.82% | D 22 | Python | 2026-12-14 |  |
| 2 | **mem0ai/mem0** | +474★/7d · 爆发 0.67% | D 29 | Python | 2027-01-01 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 3 | **letta-ai/letta** | +61★/7d · 爆发 0.24% | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 4 | **memvid/memvid** | +41★/7d · 爆发 0.23% | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 5 | **run-llama/llama_index** | +113★/7d · 爆发 0.21% | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 7 | **pingcap/tidb** | +38★/7d · 爆发 0.09% | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +474★ | D 29 | Python | 2027-01-01 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +113★ | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +61★ | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 4 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 5 | **memvid/memvid** | +41★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 6 | **pingcap/tidb** | +38★ | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **langchain-ai/langmem** | +15★ | D 22 | Python | 2026-12-14 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 225c/88p/69a (bot 12/100) ⚠截断 | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 2 | **pingcap/tidb** | 253c/75p/28a (bot 25/100) ⚠截断 | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 3 | **run-llama/llama_index** | 14c/97p/76a (bot 3/100) ⚠截断 | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 4 | **mem0ai/mem0** | 4c/100p/38a ⚠截断 | D 29 | Python | 2027-01-01 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/14p/13a (bot 1/15) | D 22 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/4p/3a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **getzep/zep-python** | 0c/1p/1a | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |
| 8 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,278★ | D 29 | Python | 2027-01-01 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,431★ | C 40 | Python | 2027-01-01 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,910★ | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,363★ | C 43 | Python | 2027-01-01 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,884★ | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 6 | **memvid/memvid** | 17,588★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,839★ | D 22 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 82 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 27,859★ · 186d | D 29 | Rust | 2027-01-01 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **TencentCloud/TencentDB-Agent-Memory** | 31,783★ · 270d | D 24 | TypeScript | 2027-01-01 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 3 | **KrisWuli006/k-graph-saas** | 1,949★ · 23d | D 18 | Python | 2026-12-31 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 4 | **ARahim3/DigUp** | 7,243★ · 86d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **chroy66/pgvector** | 693★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Open-source vector similarity search for Postgres, from the pgvector p |
| 6 | **RyanCodrai/turbovec** | 17,626★ · 282d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 7 | **pixeldev52/redis-vector** | 682★ · 11d | D 0 ⚠新仓无发版 | Rust | 2026-12-31 | Indexes and queries vector embeddings alongside JSON and hash data dir |
| 8 | **Hemantdong9179/weaviate** | 681★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Weaviate is an open-source vector database for semantic and hybrid sea |
| 9 | **nodeloud87/marqo** | 680★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Marqo; open-source tensor search engine for vector and multimodal retr |
| 10 | **DeployNet552/privategpt** | 679★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | PrivateGPT is a local question-answering tool that lets you chat with  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **chroma-core/chroma** | +155★/7d · 爆发 0.52% | D 25 | Rust | 2027-01-01 | Search infrastructure for AI |
| 2 | **pgvector/pgvector** | +54★/7d · 爆发 0.22% | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 3 | **qdrant/qdrant** | +78★/7d · 爆发 0.22% | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 4 | **opensearch-project/OpenSearch** | +26★/7d · 爆发 0.18% | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 5 | **milvus-io/milvus** | +51★/7d · 爆发 0.11% | C 35 | Go | 2027-01-01 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **pingcap/tidb** | +38★/7d · 爆发 0.09% | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **elastic/elasticsearch** | +24★/7d · 爆发 0.03% | B 69 | Java | 2027-01-01 | Free and Open Source, Distributed, RESTful Search Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **chroma-core/chroma** | +155★ | D 25 | Rust | 2027-01-01 | Search infrastructure for AI |
| 2 | **qdrant/qdrant** | +78★ | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 3 | **pgvector/pgvector** | +54★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 4 | **milvus-io/milvus** | +51★ | C 35 | Go | 2027-01-01 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **pingcap/tidb** | +38★ | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 6 | **opensearch-project/OpenSearch** | +26★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 7 | **elastic/elasticsearch** | +24★ | B 69 | Java | 2027-01-01 | Free and Open Source, Distributed, RESTful Search Engine |
| 8 | **weaviate/weaviate** | +14★ | C 35 | Go | 2027-01-01 | Weaviate is an open-source vector database that stores both objects an |
| 9 | **mongodb/mongo** | +12★ | C 46 | C++ | 2026-12-31 | The MongoDB Database |
| 10 | **redis/redis** | +0★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1547c/85p/35a (bot 15/100) ⚠截断 | B 69 | Java | 2027-01-01 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 882c/96p/8a (bot 4/100) ⚠截断 | C 35 | Go | 2027-01-01 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 883c/11p/6a | C 46 | C++ | 2026-12-31 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 489c/98p/33a (bot 2/100) ⚠截断 | C 35 | Go | 2027-01-01 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 276c/96p/53a (bot 4/100) ⚠截断 | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **pingcap/tidb** | 253c/75p/28a (bot 25/100) ⚠截断 | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **redis/redis** | 41c/100p/60a ⚠截断 | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 8 | **opensearch-project/OpenSearch** | 117c/96p/49a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 9 | **chroma-core/chroma** | 0c/97p/67a | D 25 | Rust | 2027-01-01 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 106c/12p/9a | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,746★ | B 69 | Java | 2027-01-01 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,271★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,975★ | C 35 | Go | 2027-01-01 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,910★ | C 40 | Go | 2027-01-01 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,263★ | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,994★ | D 25 | Rust | 2027-01-01 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,852★ | C 46 | C++ | 2026-12-31 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,171★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,022★ | C 35 | Go | 2027-01-01 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,214★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 101 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,172★ · 4d | D 14 ⚠新仓无发版 | TypeScript | 2027-01-01 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **OpenMontageInc/OpenMontage** | 92,531★ · 279d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 3 | **PopostAI/popost** | 14,342★ · 44d | D 9 | TypeScript | 2026-12-31 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 4 | **op7418/guizang-ppt-skill** | 31,938★ · 254d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 5 | **sfumato-ai/tela** | 3,576★ · 34d | C 39 | C++ | 2027-01-01 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 6 | **lukaizj/prompt-gallery** | 752★ · 9d | C 43 | JavaScript | 2027-01-01 | 27,036 AI image prompts with real previews across 14 categories & 100  |
| 7 | **HBAI-Ltd/Toonflow-app** | 26,090★ · 338d | B 51 | TypeScript | 2026-12-31 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 8 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,165★ · 81d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 9 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,489★ · 259d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 10 | **helloianneo/ian-xiaohei-illustrations** | 13,723★ · 220d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +871★/7d · 爆发 0.57% | C 35 | Python | 2027-01-01 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **lllyasviel/stable-diffusion-webui-forge** | +49★/7d · 爆发 0.37% | D 24 | Python | 2025-07-31 |  |
| 3 | **black-forest-labs/flux** | +87★/7d · 爆发 0.33% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 4 | **invoke-ai/InvokeAI** | +83★/7d · 爆发 0.28% | C 41 | Python | 2027-01-01 | Invoke is a leading creative engine that uses image and video generati |
| 5 | **lllyasviel/Fooocus** | +81★/7d · 爆发 0.15% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 6 | **InstantID/InstantID** | +17★/7d · 爆发 0.14% | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |
| 7 | **huggingface/diffusers** | +47★/7d · 爆发 0.13% | C 50 | Python | 2027-01-01 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 8 | **AUTOMATIC1111/stable-diffusion-webui** | +148★/7d · 爆发 0.09% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 9 | **lllyasviel/ControlNet** | +21★/7d · 爆发 0.06% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **CompVis/stable-diffusion** | +33★/7d · 爆发 0.04% | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +871★ | C 35 | Python | 2027-01-01 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +148★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **black-forest-labs/flux** | +87★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 4 | **invoke-ai/InvokeAI** | +83★ | C 41 | Python | 2027-01-01 | Invoke is a leading creative engine that uses image and video generati |
| 5 | **lllyasviel/Fooocus** | +81★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 6 | **lllyasviel/stable-diffusion-webui-forge** | +49★ | D 24 | Python | 2025-07-31 |  |
| 7 | **huggingface/diffusers** | +47★ | C 50 | Python | 2027-01-01 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 8 | **CompVis/stable-diffusion** | +33★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 9 | **lllyasviel/ControlNet** | +21★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **InstantID/InstantID** | +17★ | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 182c/100p/62a ⚠截断 | C 35 | Python | 2027-01-01 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 174c/100p/30a ⚠截断 | C 41 | Python | 2027-01-01 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 61c/98p/53a (bot 2/100) ⚠截断 | C 50 | Python | 2027-01-01 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 66c/13p/11a | D 29 | C# | 2026-12-30 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/7p/5a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/3p/2a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **black-forest-labs/flux** | 0c/2p/2a | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **lllyasviel/ControlNet** | 0c/2p/2a | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,530★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 154,286★ | C 35 | Python | 2027-01-01 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,626★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,195★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,225★ | C 50 | Python | 2027-01-01 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,227★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,550★ | C 41 | Python | 2027-01-01 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,388★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,120★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,223★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,172★ · 4d | D 14 ⚠新仓无发版 | TypeScript | 2027-01-01 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **heygen-com/hyperframes** | 118,217★ · 298d | C 39 | TypeScript | 2027-01-01 | Open-source AI video editor: edit your footage, create and remake any  |
| 3 | **JuneYaooo/rea-video** | 23,478★ · 65d | C 34 ⚠新仓无发版 | Python | 2026-12-30 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 4 | **OpenMontageInc/OpenMontage** | 92,531★ · 279d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 5 | **PopostAI/popost** | 14,342★ · 44d | D 9 | TypeScript | 2026-12-31 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **doorlessai/explainer-video** | 8,566★ · 27d | C 40 ⚠新仓无发版 | HTML | 2027-01-01 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 7 | **hypit-ai/hypit** | 34,003★ · 157d | C 32 | TypeScript | 2026-12-31 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 8 | **Vincentwei1021/video-shotcraft** | 30,275★ · 167d | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **nexu-io/opentv** | 3,013★ · 19d | B 54 | TypeScript | 2027-01-01 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 10 | **latent-spaces/brag** | 25,437★ · 200d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +180★/7d · 爆发 1.43% | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +48★/7d · 爆发 0.27% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +26★/7d · 爆发 0.19% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +21★/7d · 爆发 0.07% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +180★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +48★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +26★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +21★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 5 | **Stability-AI/generative-models** | +14★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **aigc-apps/VideoX-Fun** | +11★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | +3★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | +3★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 28c/72p/21a | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/5p/3a | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |
| 3 | **Wan-Video/Wan2.1** | 0c/4p/4a | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 0c/2p/2a | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **Stability-AI/generative-models** | 0c/1p/1a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **hpcaitech/Open-Sora** | 0c/0p/0a | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | 0c/0p/0a | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | 0c/0p/0a | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **hpcaitech/Open-Sora** | 30,021★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,388★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,885★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,450★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,764★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,213★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,123★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,378★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 46 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **clipy-recorder/video-to-markdown** | 1,216★ · 27d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 2 | **repowise-dev/repowise** | 8,741★ · 285d | C 47 | Python | 2027-01-01 | More than a code graph - an open source index that joins your code to  |
| 3 | **nirholas/fresh-start** | 6,209★ · 277d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 4 | **tanzhiping01/CarMode** | 570★ · 35d | D 7 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 5 | **zuhairhalawa/ReadmeProof** | 1,078★ · 67d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-30 | Check whether README instructions actually work: offline static checks |
| 6 | **oh-my-mermaid/oh-my-mermaid** | 3,560★ · 286d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 7 | **oil-oil/beautify-github-readme** | 2,142★ · 173d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **westpoint-io/mimik** | 3,018★ · 288d | C 39 | TypeScript | 2026-12-30 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 9 | **brunnojob/reporelief** | 513★ · 57d | C 30 | JavaScript | 2027-01-01 | Turn repository maintenance into an actionable plan. Local-first CLI + |
| 10 | **agent0ai/dox** | 1,569★ · 215d | C 38 | - | 2026-09-01 | Self-documenting AGENTS.md |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +80★/7d · 爆发 0.58% | C 34 ⚠关注比异常 | TypeScript | 2027-01-01 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +27★/7d · 爆发 0.14% | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 3 | **getzola/zola** | +15★/7d · 爆发 0.08% | D 25 | Rust | 2027-01-01 | A fast static site generator in a single binary with everything built- |
| 4 | **vuejs/vuepress** | +19★/7d · 爆发 0.08% | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 5 | **11ty/eleventy** | +15★/7d · 爆发 0.07% | D 26 ⚠高星低采用 | JavaScript | 2027-01-01 | A simpler site generator. Transforms a directory of templates (of vary |
| 6 | **rust-lang/mdBook** | +16★/7d · 爆发 0.07% | D 22 | Rust | 2027-01-01 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 7 | **squidfunk/mkdocs-material** | +17★/7d · 爆发 0.06% | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 8 | **facebook/docusaurus** | +40★/7d · 爆发 0.06% | C 38 | TypeScript | 2027-01-01 | Easy to maintain open source documentation websites. |
| 9 | **docsifyjs/docsify** | +16★/7d · 爆发 0.05% | C 43 | JavaScript | 2027-01-01 | 🃏 A magical documentation site generator. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +80★ | C 34 ⚠关注比异常 | TypeScript | 2027-01-01 | The beautiful & flexible React.js docs framework. |
| 2 | **facebook/docusaurus** | +40★ | C 38 | TypeScript | 2027-01-01 | Easy to maintain open source documentation websites. |
| 3 | **vuejs/vitepress** | +27★ | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 4 | **vuejs/vuepress** | +19★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 5 | **squidfunk/mkdocs-material** | +17★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **rust-lang/mdBook** | +16★ | D 22 | Rust | 2027-01-01 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 7 | **docsifyjs/docsify** | +16★ | C 43 | JavaScript | 2027-01-01 | 🃏 A magical documentation site generator. |
| 8 | **getzola/zola** | +15★ | D 25 | Rust | 2027-01-01 | A fast static site generator in a single binary with everything built- |
| 9 | **11ty/eleventy** | +15★ | D 26 ⚠高星低采用 | JavaScript | 2027-01-01 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **hexojs/hexo** | +12★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 330c/76p/27a (bot 24/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2027-01-01 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 131c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-31 | The open source frontend for GitBook doc sites |
| 3 | **doxygen/doxygen** | 235c/55p/19a (bot 1/56) | B 51 | C++ | 2027-01-01 | Official doxygen git repository |
| 4 | **facebook/docusaurus** | 180c/75p/1a (bot 25/100) ⚠截断 | C 38 | TypeScript | 2027-01-01 | Easy to maintain open source documentation websites. |
| 5 | **sphinx-doc/sphinx** | 3c/100p/46a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 6 | **readthedocs/readthedocs.org** | 48c/80p/12a (bot 5/85) | B 69 | Python | 2026-12-31 | The source code that powers readthedocs.org |
| 7 | **google/docsy** | 74c/55p/4a (bot 28/83) | B 56 | JavaScript | 2026-12-31 | Hugo theme for open source documentation |
| 8 | **docsifyjs/docsify** | 25c/44p/37a (bot 15/59) | C 43 | JavaScript | 2027-01-01 | 🃏 A magical documentation site generator. |
| 9 | **vuejs/vitepress** | 6c/39p/33a (bot 5/44) | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 10 | **rust-lang/mdBook** | 39c/22p/6a (bot 5/27) | D 22 | Rust | 2027-01-01 | Create book from markdown files. Like Gitbook but implemented in Rust |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,036★ | C 38 | TypeScript | 2027-01-01 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,803★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,627★ | C 43 | JavaScript | 2027-01-01 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,169★ | C 40 | TypeScript | 2026-12-31 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,694★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,702★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,626★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,455★ | D 22 | Rust | 2027-01-01 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,112★ | D 26 ⚠高星低采用 | JavaScript | 2027-01-01 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,653★ | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 83 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **DeadInternetStudios/wet-pixels** | 5,238★ · 3d | C 33 ⚠关注比异常 | Python | 2027-01-01 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 2 | **patch-gg/pixelfx** | 14,791★ · 64d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 3 | **nexu-io/opengame** | 8,340★ · 38d | D 20 ⚠新仓无发版 | TypeScript | 2027-01-01 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 4 | **horizon-rust/horizon** | 16,497★ · 91d | B 52 | Rust | 2027-01-01 | Minecraft 26.4.1 rewritten in Rust. |
| 5 | **Donchitos/Claude-Code-Game-Studios** | 45,446★ · 324d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 6 | **shinyobjectz/raea** | 10,286★ · 76d | C 34 | TypeScript | 2027-01-01 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 7 | **cayden970207/nb3-pixel-craft** | 2,353★ · 20d | D 14 ⚠新仓无发版 | Python | 2027-01-01 | Make a pixel-art game even if you can't draw: characters, pets, places |
| 8 | **gamedev-skills/awesome-gamedev-agent-skills** | 19,975★ · 192d | C 36 | Python | 2026-12-31 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 9 | **danielwh2/ply2d** | 3,360★ · 43d | C 33 | TypeScript | 2026-12-31 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 10 | **0x0funky/agent-sprite-forge** | 16,681★ · 254d | C 34 | Python | 2027-01-01 | Agent skills that make 2D game assets: pixel art characters, spriteshe |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +140★/7d · 爆发 0.46% | D 29 | JavaScript | 2027-01-01 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **bevyengine/bevy** | +130★/7d · 爆发 0.26% | D 25 | Rust | 2027-01-01 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **love2d/love** | +20★/7d · 爆发 0.22% | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 4 | **playcanvas/engine** | +36★/7d · 爆发 0.20% | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 5 | **o3de/o3de** | +18★/7d · 爆发 0.18% | C 48 | C++ | 2027-01-01 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 6 | **godotengine/godot** | +92★/7d · 爆发 0.07% | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 7 | **raysan5/raylib** | +27★/7d · 爆发 0.07% | C 30 | C | 2027-01-01 | A simple and easy-to-use library to enjoy videogames programming |
| 8 | **pixijs/pixijs** | +30★/7d · 爆发 0.06% | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +140★ | D 29 | JavaScript | 2027-01-01 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **bevyengine/bevy** | +130★ | D 25 | Rust | 2027-01-01 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **godotengine/godot** | +92★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 4 | **playcanvas/engine** | +36★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 5 | **pixijs/pixijs** | +30★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 6 | **raysan5/raylib** | +27★ | C 30 | C | 2027-01-01 | A simple and easy-to-use library to enjoy videogames programming |
| 7 | **love2d/love** | +20★ | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 8 | **o3de/o3de** | +18★ | C 48 | C++ | 2027-01-01 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 9 | **turanszkij/WickedEngine** | +13★ | C 36 | C++ | 2027-01-01 | 3D engine with modern graphics |
| 10 | **stride3d/stride** | +12★ | C 46 | C# | 2027-01-01 | Stride (formerly Xenko), a free and open-source cross-platform C# game |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 888c/97p/15a (bot 3/100) ⚠截断 | C 46 | C# | 2027-01-01 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 593c/100p/54a ⚠截断 | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **BabylonJS/Babylon.js** | 316c/99p/23a (bot 1/100) ⚠截断 | C 47 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 4 | **bevyengine/bevy** | 300c/97p/37a (bot 3/100) ⚠截断 | D 25 | Rust | 2027-01-01 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **melonjs/melonJS** | 212c/100p/14a ⚠截断 | C 46 | JavaScript | 2027-01-01 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |
| 6 | **OpenRCT2/OpenRCT2** | 149c/100p/29a ⚠截断 | C 36 | C++ | 2027-01-01 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **playcanvas/engine** | 131c/100p/27a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 8 | **pixijs/pixijs** | 30c/100p/62a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 9 | **4ian/GDevelop** | 129c/93p/15a (bot 7/100) ⚠截断 | D 29 | JavaScript | 2027-01-01 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 10 | **raysan5/raylib** | 115c/73p/40a | C 30 | C | 2027-01-01 | A simple and easy-to-use library to enjoy videogames programming |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 123,413★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 51,097★ | D 25 | Rust | 2027-01-01 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,421★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,225★ | C 30 | C | 2027-01-01 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,881★ | D 29 | JavaScript | 2027-01-01 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,939★ | C 47 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,712★ | B 62 | Java | 2026-12-29 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,301★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,074★ | C 43 | C# | 2026-12-29 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,712★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 16 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **syncshort/devart-dbforge-studio-oracle-6** | 872★ · 19d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 2 | **Ann4227/ampl** | 880★ · 20d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | For Windows users who want a local music player, Ampl plays your libra |
| 3 | **Fernandob1985/micro** | 873★ · 20d | D 13 | Rust | 2026-12-31 | Tracks activity, calories and sleep with a minimalist interface in the |
| 4 | **vaxcer/vaxcer** | 377★ · 29d | C 49 ⚠新仓无发版 | Kotlin | 2027-01-01 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 5 | **pihedy/laravel-cobol** | 280★ · 31d | D 28 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |
| 6 | **nocompiler-dev/h5i** | 1,076★ · 297d | C 30 | Lean | 2026-12-15 | A Rust framework for building and formally verifying applications with |
| 7 | **VinkyDev/vibestart** | 316★ · 90d | C 32 | TypeScript | 2026-12-25 | Compose a full-stack TypeScript stack and get a cutting-edge, verified |
| 8 | **Karovia/fullstack-ai-agent-roadmap** | 663★ · 197d | D 10 | - | 2026-09-07 | 🎯 从零基础到 AI Agent 全栈工程师 · 110 个详细教程 · 58 万字 · 400+ GitHub 项目精选 · Obsidi |
| 9 | **liyupi/yupi-hot-monitor** | 743★ · 309d | D 25 | TypeScript | 2026-11-23 | 2026 年编程导航 AI 编程实战新项目，基于 Node.js + Express + React + OpenRouter 的 AI 热 |
| 10 | **aws/cdk-blocks** | 420★ · 207d | C 36 | TypeScript | 2027-01-01 |  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +59★/7d · 爆发 0.21% | D 27 | Rust | 2027-01-01 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **gogf/gf** | +20★/7d · 爆发 0.15% | C 40 | Go | 2026-12-31 | A powerful framework for faster, easier, and more efficient project de |
| 3 | **go-chi/chi** | +22★/7d · 爆发 0.09% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 4 | **nestjs/nest** | +64★/7d · 爆发 0.08% | C 43 | TypeScript | 2027-01-01 | A progressive TypeScript framework for Node.js backends: from a small  |
| 5 | **phoenixframework/phoenix** | +19★/7d · 爆发 0.08% | C 46 | Elixir | 2027-01-01 | Peace of mind from prototype to production |
| 6 | **gin-gonic/gin** | +68★/7d · 爆发 0.08% | C 32 | Go | 2027-01-01 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 7 | **fastify/fastify** | +27★/7d · 爆发 0.07% | C 38 | JavaScript | 2027-01-01 | Fast and low overhead web framework, for Node.js |
| 8 | **django/django** | +62★/7d · 爆发 0.07% | C 49 | Python | 2027-01-01 | The Web framework for perfectionists with deadlines. |
| 9 | **laravel/laravel** | +40★/7d · 爆发 0.05% | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 10 | **dotnet/aspnetcore** | +17★/7d · 爆发 0.04% | B 60 | C# | 2027-01-01 | ASP.NET Core is a cross-platform .NET framework for building modern cl |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **gin-gonic/gin** | +68★ | C 32 | Go | 2027-01-01 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 2 | **nestjs/nest** | +64★ | C 43 | TypeScript | 2027-01-01 | A progressive TypeScript framework for Node.js backends: from a small  |
| 3 | **django/django** | +62★ | C 49 | Python | 2027-01-01 | The Web framework for perfectionists with deadlines. |
| 4 | **tokio-rs/axum** | +59★ | D 27 | Rust | 2027-01-01 | HTTP routing and request-handling library for Rust that focuses on erg |
| 5 | **laravel/laravel** | +40★ | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 6 | **strapi/strapi** | +30★ | C 46 | TypeScript | 2027-01-01 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **fastify/fastify** | +27★ | C 38 | JavaScript | 2027-01-01 | Fast and low overhead web framework, for Node.js |
| 8 | **pallets/flask** | +24★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 9 | **spring-projects/spring-framework** | +23★ | A 71 | Java | 2027-01-01 | Spring Framework |
| 10 | **go-chi/chi** | +22★ | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 5154c/100p/22a ⚠截断 | A 71 | PHP | 2027-01-01 | The Symfony PHP framework |
| 2 | **rails/rails** | 1774c/100p/20a ⚠截断 | B 62 | Ruby | 2027-01-01 | Ruby on Rails |
| 3 | **nestjs/nest** | 384c/83p/40a (bot 17/100) ⚠截断 | C 43 | TypeScript | 2027-01-01 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **actix/actix-web** | 281c/84p/8a (bot 16/100) ⚠截断 | C 37 | Rust | 2026-12-31 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **spring-projects/spring-boot** | 264c/68p/51a (bot 7/75) | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 6 | **cakephp/cakephp** | 243c/96p/18a (bot 4/100) ⚠截断 | A 72 | PHP | 2027-01-01 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 7 | **strapi/strapi** | 272c/67p/44a (bot 33/100) ⚠截断 | C 46 | TypeScript | 2027-01-01 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **valyala/fasthttp** | 178c/100p/38a ⚠截断 | C 39 | Go | 2026-12-31 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 9 | **salvo-rs/salvo** | 189c/97p/1a (bot 3/100) ⚠截断 | C 35 | Rust | 2027-01-01 | A powerful web framework built with a simplified design. |
| 10 | **meteor/meteor** | 168c/85p/24a (bot 1/86) | C 49 | JavaScript | 2026-12-30 | Meteor, the JavaScript App Platform |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,536★ | C 49 | Python | 2027-01-01 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,917★ | C 32 | Go | 2027-01-01 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,789★ | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,190★ | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,566★ | C 43 | TypeScript | 2027-01-01 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,941★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,660★ | C 46 | TypeScript | 2027-01-01 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 70,001★ | B 58 | JavaScript | 2026-12-29 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,389★ | A 71 | Java | 2027-01-01 | Spring Framework |
| 10 | **rails/rails** | 59,324★ | B 62 | Ruby | 2027-01-01 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepseek-ai/deepseek-harness** | 303,744★ · 142d | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 2 | **the-shop/mitnc** | 26,799★ · 14d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **anomalyco/blood** | 35,650★ · 21d | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 4 | **DietrichGebert/ponytail** | 223,855★ · 204d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **mattpocock/skills** | 364,784★ · 333d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **Ebony-Vinyl/dsh-our-free-model** | 104,159★ · 100d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2027-01-01 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 7 | **stablyai/orca** | 229,850★ · 291d | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **Niko1221/Strata** | 72,867★ · 100d | C 40 | C++ | 2027-01-01 | Big AI models on any consumer hardware: one-click install for Windows  |
| 9 | **multica-ai/andrej-karpathy-skills** | 244,527★ · 340d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 10 | **ultraworkers/claw-code** | 194,017★ · 277d | B 65 | Rust | 2027-01-01 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **twobirdsfly/Hentai-Park** | +9,470★/7d · 爆发 55.47% | C 40 | TypeScript | 2027-01-01 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 2 | **NVlabs/nanolize** | +1,706★/7d · 爆发 54.11% | D 20 ⚠新仓无发版 | Python | 2026-12-30 | Start nano. Stay nano. Nano code2video. https://discord.com/invite/dfV |
| 3 | **anomalyco/blood** | +9,756★/7d · 爆发 37.68% | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 4 | **Leonxlnx/cinetic** | +4,167★/7d · 爆发 31.62% | D 18 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 5 | **Koimsurai/Arke** | +7,243★/7d · 爆发 26.53% | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **LewisOrton/tailremote** | +4,317★/7d · 爆发 25.64% | C 36 ⚠关注比异常 | C | 2027-01-01 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **NVIDIA/NOCA** | +2,868★/7d · 爆发 22.73% | D 21 | Python | 2026-12-31 | NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for de |
| 8 | **gelenmedya/rustyfiles** | +4,231★/7d · 爆发 17.07% | D 29 | Rust | 2027-01-01 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 9 | **SoMarkAI/OXR** | +655★/7d · 爆发 15.79% | D 8 ⚠新仓无发版 | Python | 2026-11-06 | An open-source document parsing model with SOTA accuracy and speed, us |
| 10 | **PrimeIntellect-ai/prime-agent** | +2,874★/7d · 爆发 14.01% | C 42 | Rust | 2027-01-01 | A self-improving RLM agent for coding workflows and long-running auton |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | +9,756★ | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 2 | **twobirdsfly/Hentai-Park** | +9,470★ | C 40 | TypeScript | 2027-01-01 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 3 | **mattpocock/skills** | +8,392★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | +7,400★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2027-01-01 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **Koimsurai/Arke** | +7,243★ | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **deepseek-ai/deepseek-harness** | +7,187★ | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 7 | **stablyai/orca** | +6,540★ | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **DietrichGebert/ponytail** | +6,087★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 9 | **Leonxlnx/taste-skill** | +5,006★ | D 21 | JavaScript | 2027-01-01 | Agent skills that give coding agents taste: art direction, reference i |
| 10 | **debpalash/VoiceStudio** | +4,388★ | C 43 | Python | 2027-01-01 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 22028c/100p/3a ⚠截断 | C 39 | JavaScript | 2027-01-01 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 20933c/100p/18a ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9603c/100p/32a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2027-01-01 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 8768c/100p/39a ⚠截断 | D 29 | Rust | 2027-01-01 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 7961c/100p/9a ⚠截断 | D 23 | C | 2027-01-01 | A stupidly fast language for building anything. |
| 6 | **HakanSeven12/OpenCADStudio** | 6301c/100p/15a ⚠截断 | C 46 | Rust | 2027-01-01 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 7 | **l0ng-ai/openidea** | 5497c/100p/26a ⚠截断 | C 39 | TypeScript | 2027-01-01 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **yetone/magpie** | 5101c/0p/0a | D 27 ⚠关注比异常 | Go | 2027-01-01 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **openbot-hub/openbot** | 4707c/98p/12a (bot 2/100) ⚠截断 | C 37 | TypeScript | 2027-01-01 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |
| 10 | **milind-soni/OpenMausBot** | 4613c/100p/13a ⚠截断 | C 46 | TypeScript | 2027-01-01 | Open-source Grok Bot alternative with a virtual machine that bots can  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 364,784★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 303,744★ | C 35 | TypeScript | 2027-01-01 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 244,527★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **stablyai/orca** | 229,850★ | C 30 ⚠关注比异常 | TypeScript | 2027-01-01 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 5 | **DietrichGebert/ponytail** | 223,855★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **ultraworkers/claw-code** | 194,017★ | B 65 | Rust | 2027-01-01 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 150,352★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 146,852★ | C 48 | TypeScript | 2027-01-01 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 139,341★ | C 43 | Python | 2027-01-01 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 136,282★ | D 21 | JavaScript | 2027-01-01 | Agent skills that give coding agents taste: art direction, reference i |