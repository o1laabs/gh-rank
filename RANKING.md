# GitHub 热度项目排行榜

> 生成时间 **2026-12-28 07:34** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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

## 全部（425 个唯一仓库 + 886 个新仓） — 跨分类去重，每行标注所属分类

*分类清单 425 个成熟项目 ｜ D 榜另有 886 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 45,369★ · 13d | C 34 | Python | 2026-12-27 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **the-shop/mitnc** | 其他（未归类） | 25,494★ · 9d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 301,161★ · 137d | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **morluto/rea** | MCP 服务 | 512,687★ · 258d | B 61 | TypeScript | 2026-12-27 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 5 | **wrong-nebula/sculta** | MCP 服务 | 40,338★ · 26d | C 33 | Rust | 2026-12-27 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 6 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 81,726★ · 64d | D 15 ⚠关注比异常 | Dart | 2026-12-27 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 7 | **DietrichGebert/ponytail** | 其他（未归类） | 220,557★ · 199d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **mattpocock/skills** | 其他（未归类） | 358,592★ · 328d | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 9 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | 102,417★ · 95d | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-27 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 10 | **anomalyco/blood** | 其他（未归类） | 16,284★ · 16d | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **LewisOrton/tailremote** | 其他（未归类） | +9,795★/7d · 爆发 113.87% | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 2 | **anomalyco/blood** | 其他（未归类） | +7,559★/7d · 爆发 86.64% | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 3 | **Koimsurai/Arke** | 其他（未归类） | +6,437★/7d · 爆发 28.98% | D 25 | Rust | 2026-12-27 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **anefzaoui/misterdownloadmanager** | 其他（未归类） | +4,274★/7d · 爆发 18.37% | C 34 | Rust | 2026-12-27 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 5 | **janestreet/agent_skills** | 其他（未归类） | +2,818★/7d · 爆发 14.80% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 6 | **libracoder/kiri** | 其他（未归类） | +2,401★/7d · 爆发 14.11% | C 31 | Rust | 2026-12-27 | Extremely Fast Docker-compatible container runtime for macOS, Windows, |
| 7 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +3,105★/7d · 爆发 13.82% | C 40 | TypeScript | 2026-12-27 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **magnitudedev/magnitude** | 其他（未归类） | +3,027★/7d · 爆发 13.35% | C 34 | Rust | 2026-12-27 | Open source inference engine that spreads models across your GPU, RAM, |
| 9 | **wquguru/cicada** | 其他（未归类） | +556★/7d · 爆发 12.69% | C 34 | Swift | 2026-12-21 | 知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。L |
| 10 | **RinDig/icm-architect** | 其他（未归类） | +1,745★/7d · 爆发 12.38% | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **LewisOrton/tailremote** | 其他（未归类） | +9,795★ | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 2 | **anomalyco/blood** | 其他（未归类） | +7,559★ | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 3 | **mattpocock/skills** | 其他（未归类） | +7,448★ | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Koimsurai/Arke** | 其他（未归类） | +6,437★ | D 25 | Rust | 2026-12-27 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **anefzaoui/misterdownloadmanager** | 其他（未归类） | +4,274★ | C 34 | Rust | 2026-12-27 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 6 | **anomalyco/opencode** | 编码智能体 | +4,238★ | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 7 | **deepseek-ai/deepseek-harness** | 其他（未归类） | +4,238★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 8 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | +4,116★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **tt-a1i/archify** | 其他（未归类） | +4,055★ | D 29 | JavaScript | 2026-12-27 | Turn any idea, plan, or codebase into an interactive diagram or one-pa |
| 10 | **stablyai/orca** | 其他（未归类） | +3,790★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 16297c/100p/5a ⚠截断 | C 39 | TypeScript | 2026-12-27 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 15662c/100p/18a ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9651c/100p/53a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-27 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **badlogic/pi-mono** | 编码智能体 | 7226c/100p/32a ⚠截断 | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **gelenmedya/rustyfiles** | 其他（未归类） | 6906c/100p/23a ⚠截断 | D 28 | Rust | 2026-12-27 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 6 | **anomalyco/opencode** | 编码智能体 | 6088c/90p/39a (bot 10/100) ⚠截断 | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 7 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 5744c/100p/12a ⚠截断 | C 46 | Rust | 2026-12-27 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 8 | **yetone/magpie** | 其他（未归类） | 5414c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-27 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 4886c/99p/29a (bot 1/100) ⚠截断 | C 39 | TypeScript | 2026-12-27 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **anomalyco/blood** | 其他（未归类） | 5019c/100p/7a ⚠截断 | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 358,592★ | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 301,161★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 243,464★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 236,897★ | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 5 | **DietrichGebert/ponytail** | 其他（未归类） | 220,557★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **stablyai/orca** | 其他（未归类） | 216,980★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,033★ | B 65 | Rust | 2026-12-27 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 191,619★ | C 37 | Go | 2026-12-27 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,772★ | B 63 | Python | 2026-12-27 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,534★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 99 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 45,369★ · 13d | C 34 | Python | 2026-12-27 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 81,726★ · 64d | D 15 ⚠关注比异常 | Dart | 2026-12-27 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,172★ · 14d | C 46 | JavaScript | 2026-12-27 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 126,583★ · 307d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 14,881★ · 41d | D 27 | Python | 2026-12-27 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 91,014★ · 268d | B 50 | JavaScript | 2026-12-27 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 88,126★ · 339d | C 39 | Python | 2026-12-27 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,877★ · 352d | B 61 | Python | 2026-12-27 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,228★ · 60d | B 59 | Kotlin | 2026-12-26 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **INK-Q/agy-fast** | 6,413★ · 39d | C 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Deskto |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,238★/7d · 爆发 1.82% | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 2 | **oraios/serena** | +496★/7d · 爆发 1.55% | D 24 | Python | 2026-12-27 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 3 | **badlogic/pi-mono** | +1,151★/7d · 爆发 0.89% | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 4 | **charmbracelet/crush** | +207★/7d · 爆发 0.70% | C 34 | Go | 2026-12-27 | Glamourous agentic coding for all 💘 |
| 5 | **anthropics/claude-code** | +1,052★/7d · 爆发 0.66% | C 48 | TypeScript | 2026-12-27 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 6 | **openai/codex** | +789★/7d · 爆发 0.57% | C 37 | Rust | 2026-12-27 | Coding agent that runs in your terminal |
| 7 | **All-Hands-AI/OpenHands** | +523★/7d · 爆发 0.54% | C 44 | TypeScript | 2026-12-27 | 🙌 OpenHands: AI-Driven Development |
| 8 | **google-gemini/gemini-cli** | +513★/7d · 爆发 0.47% | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 9 | **cline/cline** | +328★/7d · 爆发 0.46% | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **block/goose** | +241★/7d · 爆发 0.42% | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,238★ | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 2 | **badlogic/pi-mono** | +1,151★ | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **anthropics/claude-code** | +1,052★ | C 48 | TypeScript | 2026-12-27 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 4 | **openai/codex** | +789★ | C 37 | Rust | 2026-12-27 | Coding agent that runs in your terminal |
| 5 | **All-Hands-AI/OpenHands** | +523★ | C 44 | TypeScript | 2026-12-27 | 🙌 OpenHands: AI-Driven Development |
| 6 | **google-gemini/gemini-cli** | +513★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 7 | **oraios/serena** | +496★ | D 24 | Python | 2026-12-27 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 8 | **zed-industries/zed** | +339★ | C 44 | Rust | 2026-12-27 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 9 | **cline/cline** | +328★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **block/goose** | +241★ | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 7226c/100p/32a ⚠截断 | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 6088c/90p/39a (bot 10/100) ⚠截断 | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 3 | **openai/codex** | 1499c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-27 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 687c/100p/16a ⚠截断 | C 34 | Go | 2026-12-27 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 300c/98p/73a (bot 2/100) ⚠截断 | C 44 | Rust | 2026-12-27 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 384c/70p/30a (bot 30/100) ⚠截断 | C 44 | TypeScript | 2026-12-27 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 40c/96p/60a (bot 4/100) ⚠截断 | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 113c/86p/58a (bot 14/100) ⚠截断 | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 23c/98p/73a (bot 2/100) ⚠截断 | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 37c/93p/64a (bot 7/100) ⚠截断 | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 236,897★ | C 46 | Rust | 2026-12-27 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 160,691★ | C 48 | TypeScript | 2026-12-27 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,296★ | C 37 | Rust | 2026-12-27 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 129,991★ | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,313★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,710★ | C 44 | Rust | 2026-12-27 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,515★ | C 44 | TypeScript | 2026-12-27 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,397★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,283★ | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,627★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 45,370★ · 13d | C 34 | Python | 2026-12-27 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 81,726★ · 64d | D 15 ⚠关注比异常 | Dart | 2026-12-27 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,172★ · 14d | C 46 | JavaScript | 2026-12-27 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 126,585★ · 307d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 6,764★ · 18d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2026-12-27 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 91,014★ · 268d | B 50 | JavaScript | 2026-12-27 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 88,126★ · 339d | C 39 | Python | 2026-12-27 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,877★ · 352d | B 61 | Python | 2026-12-27 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,228★ · 60d | B 59 | Kotlin | 2026-12-26 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 44,288★ · 271d | C 46 | Python | 2026-12-27 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | +126★/7d · 爆发 0.58% | C 45 | Python | 2026-12-27 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **openai/openai-agents-python** | +142★/7d · 爆发 0.45% | B 52 | Python | 2026-12-27 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **crewAIInc/crewAI** | +229★/7d · 爆发 0.37% | C 46 | Python | 2026-12-27 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **mastra-ai/mastra** | +111★/7d · 爆发 0.37% | C 41 | TypeScript | 2026-12-27 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 5 | **VoltAgent/voltagent** | +39★/7d · 爆发 0.35% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 6 | **camel-ai/camel** | +45★/7d · 爆发 0.25% | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |
| 7 | **Significant-Gravitas/AutoGPT** | +398★/7d · 爆发 0.21% | B 63 | Python | 2026-12-27 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 8 | **langchain-ai/langchain** | +315★/7d · 爆发 0.21% | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 9 | **agno-agi/agno** | +90★/7d · 爆发 0.21% | C 42 | Python | 2026-12-27 | The proactive agent platform |
| 10 | **microsoft/JARVIS** | +46★/7d · 爆发 0.18% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | +398★ | B 63 | Python | 2026-12-27 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | +315★ | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 3 | **crewAIInc/crewAI** | +229★ | C 46 | Python | 2026-12-27 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **openai/openai-agents-python** | +142★ | B 52 | Python | 2026-12-27 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **pydantic/pydantic-ai** | +126★ | C 45 | Python | 2026-12-27 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 6 | **FoundationAgents/MetaGPT** | +123★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 7 | **mastra-ai/mastra** | +111★ | C 41 | TypeScript | 2026-12-27 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **agno-agi/agno** | +90★ | C 42 | Python | 2026-12-27 | The proactive agent platform |
| 9 | **microsoft/JARVIS** | +46★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **camel-ai/camel** | +45★ | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2133c/97p/16a (bot 3/100) ⚠截断 | C 45 | Python | 2026-12-27 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1722c/77p/3a (bot 23/100) ⚠截断 | C 41 | TypeScript | 2026-12-27 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 825c/93p/13a (bot 7/100) ⚠截断 | B 63 | Python | 2026-12-27 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 413c/90p/5a (bot 10/100) ⚠截断 | B 52 | Python | 2026-12-27 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 165c/92p/52a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 6 | **crewAIInc/crewAI** | 212c/100p/30a ⚠截断 | C 46 | Python | 2026-12-27 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | 183c/100p/33a ⚠截断 | C 42 | Python | 2026-12-27 | The proactive agent platform |
| 8 | **ag2ai/ag2** | 100c/96p/49a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-27 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/52p/40a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/50p/28a | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,772★ | B 63 | Python | 2026-12-27 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,262★ | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,874★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,316★ | C 46 | Python | 2026-12-27 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,636★ | C 42 | Python | 2026-12-27 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,611★ | B 52 | Python | 2026-12-27 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,393★ | C 41 | TypeScript | 2026-12-27 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,008★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,370★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 21,972★ | C 45 | Python | 2026-12-27 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 127 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 45,372★ · 13d | C 34 | Python | 2026-12-27 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 512,687★ · 258d | B 61 | TypeScript | 2026-12-27 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 40,338★ · 26d | C 33 | Rust | 2026-12-27 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 330,414★ · 344d | C 36 | JavaScript | 2026-12-23 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 54,984★ · 81d | B 57 | Go | 2026-12-27 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 165,582★ · 269d | C 33 | Python | 2026-12-27 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **erkamyaman/rust-anything** | 18,555★ · 42d | C 38 | Rust | 2026-12-27 | Rewrite your app in Rust, piece by piece, checked against the original |
| 8 | **paperclipai/paperclip** | 124,795★ · 301d | C 37 | TypeScript | 2026-12-27 | The open-source app everyone uses to manage agents at work |
| 9 | **Panniantong/Agent-Reach** | 126,589★ · 307d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 10 | **heygen-com/hyperframes** | 115,010★ · 293d | C 38 | TypeScript | 2026-12-27 | Open-source AI video editor: edit your footage, create and remake any  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **googleapis/genai-toolbox** | +245★/7d · 爆发 1.43% | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 2 | **github/github-mcp-server** | +369★/7d · 爆发 1.05% | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 3 | **microsoft/playwright-mcp** | +359★/7d · 爆发 0.87% | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 4 | **tavily-ai/tavily-mcp** | +20★/7d · 爆发 0.79% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 5 | **upstash/context7** | +517★/7d · 爆发 0.78% | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **GLips/Figma-Context-MCP** | +126★/7d · 爆发 0.77% | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 7 | **awslabs/mcp** | +73★/7d · 爆发 0.73% | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |
| 8 | **modelcontextprotocol/inspector** | +80★/7d · 爆发 0.70% | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 9 | **LaurieWired/GhidraMCP** | +63★/7d · 爆发 0.51% | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |
| 10 | **executeautomation/mcp-playwright** | +25★/7d · 爆发 0.44% | D 24 | TypeScript | 2025-12-13 | Playwright Model Context Protocol Server - Tool to automate Browsers a |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **upstash/context7** | +517★ | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 2 | **github/github-mcp-server** | +369★ | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 3 | **microsoft/playwright-mcp** | +359★ | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 4 | **modelcontextprotocol/servers** | +359★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 5 | **googleapis/genai-toolbox** | +245★ | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 6 | **GLips/Figma-Context-MCP** | +126★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 7 | **activepieces/activepieces** | +100★ | C 47 | TypeScript | 2026-12-27 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 8 | **PrefectHQ/fastmcp** | +96★ | C 40 | Python | 2026-12-27 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 9 | **modelcontextprotocol/inspector** | +80★ | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 10 | **awslabs/mcp** | +73★ | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 736c/99p/41a (bot 1/100) ⚠截断 | C 40 | Python | 2026-12-27 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/inspector** | 641c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 3 | **modelcontextprotocol/servers** | 597c/93p/1a (bot 7/100) ⚠截断 | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 4 | **activepieces/activepieces** | 529c/95p/22a (bot 5/100) ⚠截断 | C 47 | TypeScript | 2026-12-27 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 5 | **upstash/context7** | 150c/78p/16a (bot 22/100) ⚠截断 | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 168c/95p/32a (bot 5/100) ⚠截断 | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **mcp-use/mcp-use** | 17c/88p/30a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-23 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 8 | **awslabs/mcp** | 43c/99p/60a (bot 1/100) ⚠截断 | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |
| 9 | **github/github-mcp-server** | 54c/92p/41a (bot 8/100) ⚠截断 | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 56c/73p/38a (bot 23/96) | C 42 | TypeScript | 2026-12-24 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,246★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 67,030★ | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,539★ | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,595★ | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,145★ | C 40 | Python | 2026-12-27 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,333★ | C 47 | TypeScript | 2026-12-27 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,860★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,370★ | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,502★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,600★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 74 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 165,583★ · 269d | C 33 | Python | 2026-12-27 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,673★ · 355d | D 29 | Python | 2026-12-26 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 41,118★ · 241d | C 36 | Python | 2026-12-27 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 28,034★ · 181d | D 29 | Rust | 2026-12-27 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **gogoymh/ontology-anything** | 1,935★ · 22d | D 23 | Rust | 2026-12-25 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 6 | **mirabase/mirabase** | 1,814★ · 21d | D 28 | TypeScript | 2026-12-27 | Open-source memory and context system for AI agents: files in, context |
| 7 | **eko-reddy/vectara** | 439★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For developers building RAG applications, Vectara is the API platform  |
| 8 | **daniel-ngo82/qdrant** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 9 | **ManishButler/lancedb** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores and queries embedded vectors with SQL-like filtering and column |
| 10 | **pixeldev52/redis-vector** | 436★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Indexes and queries vector embeddings alongside JSON and hash data dir |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +126★/7d · 爆发 0.49% | D 26 | Python | 2026-12-27 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **Mintplex-Labs/anything-llm** | +222★/7d · 爆发 0.32% | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 3 | **infiniflow/ragflow** | +304★/7d · 爆发 0.32% | C 39 | Go | 2026-12-27 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **langgenius/dify** | +487★/7d · 爆发 0.30% | C 50 | Python | 2026-12-27 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 5 | **langchain-ai/langchain** | +315★/7d · 爆发 0.21% | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 6 | **run-llama/llama_index** | +97★/7d · 爆发 0.18% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +43★/7d · 爆发 0.16% | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | +487★ | C 50 | Python | 2026-12-27 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | +315★ | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | +304★ | C 39 | Go | 2026-12-27 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | +222★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **HKUDS/RAG-Anything** | +126★ | D 26 | Python | 2026-12-27 | "RAG-Anything: All-in-One RAG Framework" |
| 6 | **run-llama/llama_index** | +97★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +43★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 8 | **OSU-NLP-Group/HippoRAG** | +12★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1155c/100p/36a ⚠截断 | C 50 | Python | 2026-12-27 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 743c/100p/58a ⚠截断 | C 39 | Go | 2026-12-27 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 165c/92p/52a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 238c/92p/74a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 196c/100p/40a ⚠截断 | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **run-llama/llama_index** | 60c/96p/73a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **HKUDS/RAG-Anything** | 123c/100p/32a ⚠截断 | D 26 | Python | 2026-12-27 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **gomate-community/TrustRAG** | 12c/6p/6a | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 163,832★ | C 50 | Python | 2026-12-27 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,262★ | B 51 | Python | 2026-12-27 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 95,963★ | C 39 | Go | 2026-12-27 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,696★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,413★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,335★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,868★ | D 26 | Python | 2026-12-27 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,211★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,287★ | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 78 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Covex-Code/covex-neuron** | 3,432★ · 23d | C 48 ⚠新仓无发版 | Python | 2026-12-27 | Performance-engineered production LLM inference engine and NKI kernel  |
| 2 | **jesdga95/basalt** | 10,470★ · 83d | C 48 | C++ | 2026-12-27 | Local inference engine optimized for NVIDIA Blackwell |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,758★ · 149d | C 35 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **ZackO2o/WenFeng** | 477★ · 6d | B 56 | Rust | 2026-12-27 | WenFeng v1.18.8: Zero-dep Rust + Blackwell sm_121a 4x GB10 DeepSeek-V4 |
| 5 | **bojieli/ai-infra-book** | 9,093★ · 128d | C 32 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **mw00/project-maya** | 4,551★ · 83d | C 45 | C++ | 2026-12-27 | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA |
| 7 | **incoai/splash** | 5,144★ · 101d | C 36 | C++ | 2026-12-25 | A local inference engine for Apple silicon, built around the model. |
| 8 | **sfumato-ai/seppia** | 1,240★ · 26d | C 43 | C++ | 2026-12-27 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 9 | **drumih/turbo-fieldfare** | 7,511★ · 164d | D 24 | Swift | 2026-12-27 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |
| 10 | **opensetlabs/openset-llm** | 2,020★ · 45d | C 46 | Python | 2026-12-09 | Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-co |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ggml-org/llama.cpp** | +798★/7d · 爆发 0.57% | B 55 | C++ | 2026-12-27 | LLM inference in C/C++ |
| 2 | **vllm-project/vllm** | +467★/7d · 爆发 0.47% | B 58 | Python | 2026-12-27 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **sgl-project/sglang** | +169★/7d · 爆发 0.42% | B 59 | Python | 2026-12-27 | SGLang is a high-performance serving framework for large language mode |
| 4 | **open-webui/open-webui** | +643★/7d · 爆发 0.40% | C 48 | Svelte | 2026-12-27 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 5 | **kvcache-ai/ktransformers** | +73★/7d · 爆发 0.37% | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 6 | **ollama/ollama** | +592★/7d · 爆发 0.31% | C 37 | Go | 2026-12-27 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **mudler/LocalAI** | +141★/7d · 爆发 0.28% | C 38 | Go | 2026-12-27 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **EricLBuehler/mistral.rs** | +21★/7d · 爆发 0.26% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 9 | **lm-sys/FastChat** | +88★/7d · 爆发 0.22% | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | +52★/7d · 爆发 0.19% | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ggml-org/llama.cpp** | +798★ | B 55 | C++ | 2026-12-27 | LLM inference in C/C++ |
| 2 | **open-webui/open-webui** | +643★ | C 48 | Svelte | 2026-12-27 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ollama/ollama** | +592★ | C 37 | Go | 2026-12-27 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 4 | **vllm-project/vllm** | +467★ | B 58 | Python | 2026-12-27 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **sgl-project/sglang** | +169★ | B 59 | Python | 2026-12-27 | SGLang is a high-performance serving framework for large language mode |
| 6 | **mudler/LocalAI** | +141★ | C 38 | Go | 2026-12-27 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **lm-sys/FastChat** | +88★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 8 | **kvcache-ai/ktransformers** | +73★ | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 9 | **Mozilla-Ocho/llamafile** | +52★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 10 | **nomic-ai/gpt4all** | +25★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2732c/100p/55a ⚠截断 | B 59 | Python | 2026-12-27 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2118c/100p/68a ⚠截断 | B 58 | Python | 2026-12-27 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 2022c/79p/16a (bot 21/100) ⚠截断 | C 38 | Go | 2026-12-27 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 909c/100p/86a ⚠截断 | B 55 | C++ | 2026-12-27 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 1108c/100p/13a ⚠截断 | C 48 | Svelte | 2026-12-27 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 239c/100p/64a ⚠截断 | C 37 | Go | 2026-12-27 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 23c/79p/26a (bot 1/80) | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **jmorganca/ollama-js** | 6c/36p/15a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 9 | **EricLBuehler/mistral.rs** | 1c/31p/16a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 10 | **mlc-ai/web-llm** | 6c/26p/20a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 191,619★ | C 37 | Go | 2026-12-27 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,258★ | C 48 | Svelte | 2026-12-27 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 140,981★ | B 55 | C++ | 2026-12-27 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,709★ | B 58 | Python | 2026-12-27 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,339★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,180★ | C 38 | Go | 2026-12-27 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,768★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,247★ | B 59 | Python | 2026-12-27 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,552★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 26,992★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 125 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 97,933★ · 288d | C 32 | TypeScript | 2026-12-27 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,165★ · 267d | C 34 | Python | 2026-12-25 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 28,034★ · 181d | D 29 | Rust | 2026-12-27 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,289★ · 48d | C 33 | TypeScript | 2026-12-27 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **volcengine/OpenViking** | 44,153★ · 357d | C 33 | Python | 2026-12-27 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 6 | **TencentCloud/TencentDB-Agent-Memory** | 31,703★ · 265d | D 24 | TypeScript | 2026-12-27 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 7 | **rohitg00/agentmemory** | 31,149★ · 306d | C 36 | TypeScript | 2026-12-27 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 8 | **mirabase/mirabase** | 1,815★ · 21d | D 28 | TypeScript | 2026-12-27 | Open-source memory and context system for AI agents: files in, context |
| 9 | **TencentCloud/Octop** | 14,068★ · 173d | C 42 | Python | 2026-12-27 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 10 | **hilloldstudio1995/honeyhive** | 438★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Honeyhive is an LLM observability and evaluation platform that traces  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +300★/7d · 爆发 0.42% | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **letta-ai/letta** | +96★/7d · 爆发 0.37% | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 3 | **run-llama/llama_index** | +97★/7d · 爆发 0.18% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 4 | **deepset-ai/haystack** | +43★/7d · 爆发 0.16% | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **pingcap/tidb** | +21★/7d · 爆发 0.05% | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +300★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +97★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +96★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **deepset-ai/haystack** | +43★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **pingcap/tidb** | +21★ | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 6 | **langchain-ai/langmem** | +9★ | D 21 | Python | 2026-12-14 |  |
| 7 | **memvid/memvid** | +0★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 238c/92p/74a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 2 | **run-llama/llama_index** | 60c/96p/73a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 223c/70p/29a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **mem0ai/mem0** | 3c/99p/52a (bot 1/100) ⚠截断 | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/11p/11a (bot 1/12) | D 21 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/4p/3a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 8 | **getzep/zep-python** | 0c/0p/0a | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,046★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,413★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,902★ | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,335★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,841★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 17,566★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,832★ | D 21 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 90 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 28,034★ · 181d | D 29 | Rust | 2026-12-27 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **volcengine/OpenViking** | 44,153★ · 357d | C 33 | Python | 2026-12-27 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 3 | **TencentCloud/TencentDB-Agent-Memory** | 31,703★ · 265d | D 24 | TypeScript | 2026-12-27 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 4 | **ARahim3/DigUp** | 7,201★ · 81d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **redstardeploy137/turbopuffer** | 439★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Turbopuffer is a vector and full-text search engine that stores its in |
| 6 | **chroy66/pgvector** | 439★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Open-source vector similarity search for Postgres, from the pgvector p |
| 7 | **DeployNet552/privategpt** | 438★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | PrivateGPT is a local question-answering tool that lets you chat with  |
| 8 | **ManishButler/lancedb** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores and queries embedded vectors with SQL-like filtering and column |
| 9 | **daniel-ngo82/qdrant** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 10 | **AbhishekLabs6585/supabase-vector** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Supabase Vector; vector database toolkit for embedding storage and sim |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +82★/7d · 爆发 0.23% | C 33 | Rust | 2026-12-27 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +54★/7d · 爆发 0.22% | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 3 | **chroma-core/chroma** | +51★/7d · 爆发 0.17% | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 4 | **opensearch-project/OpenSearch** | +24★/7d · 爆发 0.17% | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 5 | **milvus-io/milvus** | +50★/7d · 爆发 0.11% | C 35 | Go | 2026-12-27 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **weaviate/weaviate** | +15★/7d · 爆发 0.09% | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 7 | **pingcap/tidb** | +21★/7d · 爆发 0.05% | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 8 | **elastic/elasticsearch** | +21★/7d · 爆发 0.03% | B 69 | Java | 2026-12-27 | Free and Open Source, Distributed, RESTful Search Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +82★ | C 33 | Rust | 2026-12-27 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +54★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 3 | **chroma-core/chroma** | +51★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 4 | **milvus-io/milvus** | +50★ | C 35 | Go | 2026-12-27 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **opensearch-project/OpenSearch** | +24★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 6 | **pingcap/tidb** | +21★ | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **elastic/elasticsearch** | +21★ | B 69 | Java | 2026-12-27 | Free and Open Source, Distributed, RESTful Search Engine |
| 8 | **weaviate/weaviate** | +15★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 9 | **redis/redis** | +9★ | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 10 | **mongodb/mongo** | +7★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1653c/81p/37a (bot 19/100) ⚠截断 | B 69 | Java | 2026-12-27 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 914c/97p/23a (bot 3/100) ⚠截断 | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 886c/13p/8a | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 429c/100p/35a ⚠截断 | C 35 | Go | 2026-12-27 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 408c/98p/37a (bot 2/100) ⚠截断 | C 33 | Rust | 2026-12-27 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **redis/redis** | 50c/100p/57a ⚠截断 | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 7 | **opensearch-project/OpenSearch** | 138c/96p/46a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | 223c/70p/29a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **chroma-core/chroma** | 1c/80p/65a | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 111c/9p/7a | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,676★ | B 69 | Java | 2026-12-27 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,161★ | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,959★ | C 35 | Go | 2026-12-27 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,902★ | C 40 | Go | 2026-12-27 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,201★ | C 33 | Rust | 2026-12-27 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,965★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,863★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,132★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,022★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,193★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 102 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **OpenMontageInc/OpenMontage** | 91,445★ · 274d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 2 | **PopostAI/popost** | 12,078★ · 39d | D 18 | TypeScript | 2026-12-27 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 3 | **op7418/guizang-ppt-skill** | 31,797★ · 249d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 4 | **sfumato-ai/tela** | 3,182★ · 29d | C 38 | C++ | 2026-12-26 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 5 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,063★ · 76d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 6 | **HBAI-Ltd/Toonflow-app** | 25,379★ · 333d | C 48 | TypeScript | 2026-12-19 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 7 | **bumorales/text-generation-webui** | 437★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Text Generation Webui; local LLM inference and chat interface for Wind |
| 8 | **nataliealvarez/peft-lib** | 432★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Peft Lib is a Python library that adapts large pretrained models to ne |
| 9 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,479★ · 254d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 10 | **helloianneo/ian-xiaohei-illustrations** | 13,679★ · 215d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,243★/7d · 爆发 0.82% | C 35 | Python | 2026-12-27 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **mcmonkeyprojects/SwarmUI** | +28★/7d · 爆发 0.57% | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 3 | **invoke-ai/InvokeAI** | +82★/7d · 爆发 0.28% | C 41 | Python | 2026-12-27 | Invoke is a leading creative engine that uses image and video generati |
| 4 | **huggingface/diffusers** | +91★/7d · 爆发 0.26% | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 5 | **lllyasviel/stable-diffusion-webui-forge** | +28★/7d · 爆发 0.21% | D 24 | Python | 2025-07-31 |  |
| 6 | **lllyasviel/Fooocus** | +87★/7d · 爆发 0.16% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **AUTOMATIC1111/stable-diffusion-webui** | +184★/7d · 爆发 0.11% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 8 | **black-forest-labs/flux** | +18★/7d · 爆发 0.07% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **lllyasviel/ControlNet** | +15★/7d · 爆发 0.04% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **CompVis/stable-diffusion** | +26★/7d · 爆发 0.04% | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,243★ | C 35 | Python | 2026-12-27 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +184★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **huggingface/diffusers** | +91★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **lllyasviel/Fooocus** | +87★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **invoke-ai/InvokeAI** | +82★ | C 41 | Python | 2026-12-27 | Invoke is a leading creative engine that uses image and video generati |
| 6 | **lllyasviel/stable-diffusion-webui-forge** | +28★ | D 24 | Python | 2025-07-31 |  |
| 7 | **mcmonkeyprojects/SwarmUI** | +28★ | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 8 | **CompVis/stable-diffusion** | +26★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 9 | **black-forest-labs/flux** | +18★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/ControlNet** | +15★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 201c/100p/49a ⚠截断 | C 35 | Python | 2026-12-27 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 138c/100p/30a ⚠截断 | C 41 | Python | 2026-12-27 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 62c/99p/53a (bot 1/100) ⚠截断 | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 58c/15p/10a | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/7p/5a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/4p/3a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **Stability-AI/generative-models** | 0c/2p/2a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **lllyasviel/ControlNet** | 0c/2p/2a | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,534★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 153,431★ | C 35 | Python | 2026-12-27 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,631★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,174★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,204★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,220★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,515★ | C 41 | Python | 2026-12-27 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,385★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,116★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,231★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **heygen-com/hyperframes** | 115,014★ · 293d | C 38 | TypeScript | 2026-12-27 | Open-source AI video editor: edit your footage, create and remake any  |
| 2 | **JuneYaooo/rea-video** | 22,291★ · 60d | C 35 ⚠新仓无发版 | Python | 2026-12-27 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 3 | **OpenMontageInc/OpenMontage** | 91,445★ · 274d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 4 | **doorlessai/explainer-video** | 7,111★ · 22d | C 40 ⚠新仓无发版 | HTML | 2026-12-26 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 5 | **PopostAI/popost** | 12,080★ · 39d | D 18 | TypeScript | 2026-12-27 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **hypit-ai/hypit** | 33,666★ · 152d | C 35 | TypeScript | 2026-12-27 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 7 | **nexu-io/opentv** | 2,697★ · 14d | C 47 | TypeScript | 2026-12-27 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 8 | **Vincentwei1021/video-shotcraft** | 29,432★ · 162d | D 30 ⚠关注比异常 | TypeScript | 2026-12-24 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **museaigen/awesome-muse-prompts** | 2,191★ · 17d | D 26 ⚠新仓无发版 | - | 2026-12-22 | Curated Muse Image & Muse Video AI prompts with visual previews, sourc |
| 10 | **latent-spaces/brag** | 24,988★ · 195d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +89★/7d · 爆发 0.70% | D 27 | Python | 2026-12-27 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +39★/7d · 爆发 0.22% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +25★/7d · 爆发 0.19% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +20★/7d · 爆发 0.07% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +89★ | D 27 | Python | 2026-12-27 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +39★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +25★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +20★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 5 | **aigc-apps/VideoX-Fun** | +14★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 6 | **Stability-AI/generative-models** | +12★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | +4★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | +3★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 27c/72p/20a | D 27 | Python | 2026-12-27 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/5p/3a | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 3 | **Wan-Video/Wan2.1** | 0c/3p/3a | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 0c/2p/2a | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **Stability-AI/generative-models** | 0c/2p/2a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **hpcaitech/Open-Sora** | 0c/0p/0a | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | 0c/0p/0a | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | 0c/0p/0a | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **hpcaitech/Open-Sora** | 30,016★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,385★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,836★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,437★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,722★ | D 27 | Python | 2026-12-27 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,214★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,124★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,373★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 48 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **OldDat4Bird05/langsmith** | 438★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Traces LLM calls and evaluates agent runs with datasets and feedback c |
| 2 | **erdog1991/pearai-editor** | 434★ · 6d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Pearai, the open source team behind the Pearai AI code editor, ships a |
| 3 | **clipy-recorder/video-to-markdown** | 1,025★ · 22d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 4 | **repowise-dev/repowise** | 8,702★ · 280d | C 46 | Python | 2026-12-27 | More than a code graph - an open source index that joins your code to  |
| 5 | **nirholas/fresh-start** | 6,211★ · 272d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 6 | **tanzhiping01/CarMode** | 470★ · 30d | D 10 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 7 | **oil-oil/beautify-github-readme** | 2,123★ · 168d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **oh-my-mermaid/oh-my-mermaid** | 3,549★ · 281d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 9 | **westpoint-io/mimik** | 2,951★ · 283d | C 39 | TypeScript | 2026-12-23 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 10 | **brunnojob/reporelief** | 483★ · 52d | D 21 | JavaScript | 2026-12-27 | Turn repository maintenance into an actionable plan. Local-first CLI + |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +44★/7d · 爆发 0.32% | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +33★/7d · 爆发 0.18% | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 3 | **getzola/zola** | +22★/7d · 爆发 0.12% | D 25 | Rust | 2026-12-25 | A fast static site generator in a single binary with everything built- |
| 4 | **vuejs/vuepress** | +28★/7d · 爆发 0.12% | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 5 | **rust-lang/mdBook** | +19★/7d · 爆发 0.08% | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 6 | **facebook/docusaurus** | +43★/7d · 爆发 0.06% | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 7 | **squidfunk/mkdocs-material** | +17★/7d · 爆发 0.06% | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 8 | **hexojs/hexo** | +19★/7d · 爆发 0.05% | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +44★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 2 | **facebook/docusaurus** | +43★ | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 3 | **vuejs/vitepress** | +33★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 4 | **vuejs/vuepress** | +28★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 5 | **getzola/zola** | +22★ | D 25 | Rust | 2026-12-25 | A fast static site generator in a single binary with everything built- |
| 6 | **rust-lang/mdBook** | +19★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 7 | **hexojs/hexo** | +19★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 8 | **squidfunk/mkdocs-material** | +17★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 9 | **GitbookIO/gitbook** | +13★ | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 10 | **11ty/eleventy** | +10★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 286c/67p/18a (bot 33/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 137c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 3 | **sphinx-doc/sphinx** | 8c/100p/57a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 4 | **readthedocs/readthedocs.org** | 51c/84p/13a (bot 6/90) | B 69 | Python | 2026-12-27 | The source code that powers readthedocs.org |
| 5 | **facebook/docusaurus** | 135c/68p/1a (bot 32/100) ⚠截断 | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 6 | **doxygen/doxygen** | 171c/43p/14a | C 48 | C++ | 2026-12-27 | Official doxygen git repository |
| 7 | **google/docsy** | 74c/55p/3a (bot 27/82) | B 56 | JavaScript | 2026-12-26 | Hugo theme for open source documentation |
| 8 | **vuejs/vitepress** | 7c/33p/29a (bot 3/36) | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 9 | **docsifyjs/docsify** | 15c/27p/23a (bot 9/36) | C 43 | JavaScript | 2026-12-27 | 🃏 A magical documentation site generator. |
| 10 | **rust-lang/mdBook** | 48c/22p/9a (bot 7/29) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,013★ | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,796★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,625★ | C 43 | JavaScript | 2026-12-27 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,166★ | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,694★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,704★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,619★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,439★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,109★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,631★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 87 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **patch-gg/pixelfx** | 14,332★ · 59d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 2 | **nexu-io/opengame** | 7,860★ · 33d | D 21 ⚠新仓无发版 | TypeScript | 2026-12-27 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 3 | **horizon-rust/horizon** | 16,206★ · 86d | B 51 | Rust | 2026-12-27 | Minecraft 26.4 rewritten in Rust. |
| 4 | **Donchitos/Claude-Code-Game-Studios** | 44,750★ · 319d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 5 | **cayden970207/nb3-pixel-craft** | 1,932★ · 15d | D 14 ⚠新仓无发版 | Python | 2026-12-27 | Make a pixel-art game even if you can't draw: characters, pets, places |
| 6 | **gamedev-skills/awesome-gamedev-agent-skills** | 18,644★ · 187d | C 38 | Python | 2026-12-27 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 7 | **shinyobjectz/raea** | 6,590★ · 71d | C 37 | TypeScript | 2026-12-27 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 8 | **danielwh2/ply2d** | 3,221★ · 38d | C 34 | TypeScript | 2026-12-26 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 9 | **EL4CTEO/rust-blender-mcp** | 1,786★ · 25d | C 36 | Rust | 2026-12-23 | Blender MCP, in Rust. 20x faster tool calls. |
| 10 | **voyager-so/physika** | 709★ · 12d | D 16 | C++ | 2026-12-27 | Open-source physics engine for AI agents, starting in Blender. Cloth,  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +149★/7d · 爆发 0.49% | C 32 | JavaScript | 2026-12-27 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **love2d/love** | +19★/7d · 爆发 0.21% | D 26 | C++ | 2026-12-26 | LÖVE is an awesome 2D game framework for Lua. |
| 3 | **o3de/o3de** | +18★/7d · 爆发 0.18% | C 48 | C++ | 2026-12-27 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 4 | **bevyengine/bevy** | +88★/7d · 爆发 0.17% | D 25 | Rust | 2026-12-27 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **playcanvas/engine** | +28★/7d · 爆发 0.16% | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 6 | **godotengine/godot** | +183★/7d · 爆发 0.15% | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 7 | **raysan5/raylib** | +52★/7d · 爆发 0.14% | C 30 | C | 2026-12-27 | A simple and easy-to-use library to enjoy videogames programming |
| 8 | **OpenRCT2/OpenRCT2** | +20★/7d · 爆发 0.12% | C 36 | C++ | 2026-12-27 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 9 | **libgdx/libgdx** | +17★/7d · 爆发 0.07% | B 63 | Java | 2026-12-27 | Desktop/Android/HTML5/iOS Java game development framework |
| 10 | **pixijs/pixijs** | +32★/7d · 爆发 0.06% | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | +183★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **4ian/GDevelop** | +149★ | C 32 | JavaScript | 2026-12-27 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 3 | **bevyengine/bevy** | +88★ | D 25 | Rust | 2026-12-27 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **raysan5/raylib** | +52★ | C 30 | C | 2026-12-27 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **pixijs/pixijs** | +32★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 6 | **playcanvas/engine** | +28★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 7 | **OpenRCT2/OpenRCT2** | +20★ | C 36 | C++ | 2026-12-27 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 8 | **love2d/love** | +19★ | D 26 | C++ | 2026-12-26 | LÖVE is an awesome 2D game framework for Lua. |
| 9 | **o3de/o3de** | +18★ | C 48 | C++ | 2026-12-27 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 10 | **libgdx/libgdx** | +17★ | B 63 | Java | 2026-12-27 | Desktop/Android/HTML5/iOS Java game development framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 978c/98p/13a (bot 2/100) ⚠截断 | C 46 | C# | 2026-12-27 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 649c/100p/63a ⚠截断 | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **bevyengine/bevy** | 283c/97p/36a (bot 3/100) ⚠截断 | D 25 | Rust | 2026-12-27 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **BabylonJS/Babylon.js** | 259c/99p/26a (bot 1/100) ⚠截断 | B 50 | TypeScript | 2026-12-27 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 5 | **OpenRCT2/OpenRCT2** | 126c/100p/33a ⚠截断 | C 36 | C++ | 2026-12-27 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 6 | **playcanvas/engine** | 136c/100p/18a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 7 | **4ian/GDevelop** | 155c/93p/13a (bot 7/100) ⚠截断 | C 32 | JavaScript | 2026-12-27 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 8 | **melonjs/melonJS** | 97c/100p/12a ⚠截断 | C 46 | JavaScript | 2026-12-27 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |
| 9 | **pixijs/pixijs** | 31c/100p/63a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 10 | **o3de/o3de** | 68c/93p/18a | C 48 | C++ | 2026-12-27 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 123,011★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 50,909★ | D 25 | Rust | 2026-12-27 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,365★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,146★ | C 30 | C | 2026-12-27 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,637★ | C 32 | JavaScript | 2026-12-27 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,836★ | B 50 | TypeScript | 2026-12-27 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,694★ | B 63 | Java | 2026-12-27 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,299★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,032★ | C 43 | C# | 2026-12-20 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,628★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 21 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **syncshort/devart-dbforge-studio-oracle-6** | 624★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 2 | **opendev50/devart-dbforge-studio-sql-server-7** | 623★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | For SQL Server database developers, Devart dbForge Studio for SQL Serv |
| 3 | **umeshyakovlev/devart-dbforge-studio-mysql-10** | 620★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart dbForge Studio for MySQL 10 is an IDE for MySQL and MariaDB dat |
| 4 | **sandrepo2006/devart-dbforge-studio-postgresql-3** | 619★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart's DbForge Studio for PostgreSQL 3 provides a Windows IDE for da |
| 5 | **Ann4227/ampl** | 629★ · 15d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For Windows users who want a local music player, Ampl plays your libra |
| 6 | **bharatt2002/uad-lexicon-224** | 626★ · 15d | D 13 | Rust | 2026-12-24 | Emulates the Lexicon 224 digital reverb and its LARC controller as a W |
| 7 | **Fernandob1985/micro** | 621★ · 15d | D 13 | Rust | 2026-12-24 | Tracks activity, calories and sleep with a minimalist interface in the |
| 8 | **alekseevelena50/uad-teletronix-la-2a** | 615★ · 15d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Universal Audio ships the Teletronix LA-2A leveling amplifier as a Win |
| 9 | **vaxcer/vaxcer** | 379★ · 24d | C 49 ⚠新仓无发版 | Kotlin | 2026-12-27 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 10 | **pihedy/laravel-cobol** | 279★ · 26d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +60★/7d · 爆发 0.21% | D 27 | Rust | 2026-12-26 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **gogf/gf** | +16★/7d · 爆发 0.12% | C 40 | Go | 2026-12-25 | A powerful framework for faster, easier, and more efficient project de |
| 3 | **dotnet/aspnetcore** | +41★/7d · 爆发 0.11% | B 60 | C# | 2026-12-27 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 4 | **labstack/echo** | +27★/7d · 爆发 0.08% | C 32 | Go | 2026-12-20 | High performance, minimalist Go web framework |
| 5 | **django/django** | +73★/7d · 爆发 0.08% | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 6 | **nestjs/nest** | +60★/7d · 爆发 0.08% | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 7 | **fastify/fastify** | +27★/7d · 爆发 0.07% | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |
| 8 | **spring-projects/spring-boot** | +43★/7d · 爆发 0.05% | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 9 | **strapi/strapi** | +32★/7d · 爆发 0.04% | C 46 | TypeScript | 2026-12-27 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 10 | **spring-projects/spring-framework** | +24★/7d · 爆发 0.04% | A 71 | Java | 2026-12-24 | Spring Framework |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | +73★ | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 2 | **tokio-rs/axum** | +60★ | D 27 | Rust | 2026-12-26 | HTTP routing and request-handling library for Rust that focuses on erg |
| 3 | **nestjs/nest** | +60★ | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **spring-projects/spring-boot** | +43★ | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **dotnet/aspnetcore** | +41★ | B 60 | C# | 2026-12-27 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 6 | **strapi/strapi** | +32★ | C 46 | TypeScript | 2026-12-27 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **laravel/laravel** | +29★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 8 | **gin-gonic/gin** | +29★ | C 32 | Go | 2026-12-27 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 9 | **labstack/echo** | +27★ | C 32 | Go | 2026-12-20 | High performance, minimalist Go web framework |
| 10 | **fastify/fastify** | +27★ | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 4023c/100p/11a ⚠截断 | A 71 | PHP | 2026-12-27 | The Symfony PHP framework |
| 2 | **rails/rails** | 1459c/100p/26a ⚠截断 | B 62 | Ruby | 2026-12-27 | Ruby on Rails |
| 3 | **actix/actix-web** | 253c/91p/8a (bot 9/100) ⚠截断 | C 37 | Rust | 2026-12-24 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 4 | **spring-projects/spring-boot** | 325c/78p/54a (bot 7/85) | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 297c/80p/38a (bot 20/100) ⚠截断 | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **strapi/strapi** | 336c/68p/33a (bot 32/100) ⚠截断 | C 46 | TypeScript | 2026-12-27 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **cakephp/cakephp** | 182c/97p/23a (bot 3/100) ⚠截断 | A 72 | PHP | 2026-12-27 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 8 | **valyala/fasthttp** | 148c/97p/35a (bot 3/100) ⚠截断 | C 39 | Go | 2026-12-27 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 9 | **django/django** | 65c/100p/77a ⚠截断 | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 10 | **salvo-rs/salvo** | 156c/96p/3a (bot 4/100) ⚠截断 | C 34 | Rust | 2026-12-27 | A powerful web framework built with a simplified design. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,403★ | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,866★ | C 32 | Go | 2026-12-27 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,742★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,157★ | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,511★ | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,806★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,666★ | C 46 | TypeScript | 2026-12-27 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,933★ | B 58 | JavaScript | 2026-12-01 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,395★ | A 71 | Java | 2026-12-24 | Spring Framework |
| 10 | **rails/rails** | 59,295★ | B 62 | Ruby | 2026-12-27 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 25,494★ · 9d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **deepseek-ai/deepseek-harness** | 301,161★ · 137d | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **DietrichGebert/ponytail** | 220,557★ · 199d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 4 | **mattpocock/skills** | 358,592★ · 328d | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 5 | **Ebony-Vinyl/dsh-our-free-model** | 102,417★ · 95d | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-27 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 6 | **anomalyco/blood** | 16,284★ · 16d | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 7 | **stablyai/orca** | 216,980★ · 286d | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **Niko1221/Strata** | 70,362★ · 95d | C 37 | C++ | 2026-12-25 | Big AI models on any consumer hardware: one-click install for Windows  |
| 9 | **multica-ai/andrej-karpathy-skills** | 243,464★ · 335d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 10 | **ultraworkers/claw-code** | 194,033★ · 272d | B 65 | Rust | 2026-12-27 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **LewisOrton/tailremote** | +9,795★/7d · 爆发 113.87% | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 2 | **anomalyco/blood** | +7,559★/7d · 爆发 86.64% | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 3 | **Koimsurai/Arke** | +6,437★/7d · 爆发 28.98% | D 25 | Rust | 2026-12-27 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **anefzaoui/misterdownloadmanager** | +4,274★/7d · 爆发 18.37% | C 34 | Rust | 2026-12-27 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 5 | **janestreet/agent_skills** | +2,818★/7d · 爆发 14.80% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 6 | **libracoder/kiri** | +2,401★/7d · 爆发 14.11% | C 31 | Rust | 2026-12-27 | Extremely Fast Docker-compatible container runtime for macOS, Windows, |
| 7 | **twobirdsfly/Hentai-Park** | +3,105★/7d · 爆发 13.82% | C 40 | TypeScript | 2026-12-27 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **magnitudedev/magnitude** | +3,027★/7d · 爆发 13.35% | C 34 | Rust | 2026-12-27 | Open source inference engine that spreads models across your GPU, RAM, |
| 9 | **wquguru/cicada** | +556★/7d · 爆发 12.69% | C 34 | Swift | 2026-12-21 | 知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。L |
| 10 | **RinDig/icm-architect** | +1,745★/7d · 爆发 12.38% | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **LewisOrton/tailremote** | +9,795★ | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 2 | **anomalyco/blood** | +7,559★ | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 3 | **mattpocock/skills** | +7,448★ | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Koimsurai/Arke** | +6,437★ | D 25 | Rust | 2026-12-27 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **anefzaoui/misterdownloadmanager** | +4,274★ | C 34 | Rust | 2026-12-27 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 6 | **deepseek-ai/deepseek-harness** | +4,238★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 7 | **multica-ai/andrej-karpathy-skills** | +4,116★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 8 | **tt-a1i/archify** | +4,055★ | D 29 | JavaScript | 2026-12-27 | Turn any idea, plan, or codebase into an interactive diagram or one-pa |
| 9 | **stablyai/orca** | +3,790★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 10 | **DietrichGebert/ponytail** | +3,728★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 16297c/100p/5a ⚠截断 | C 39 | TypeScript | 2026-12-27 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 15662c/100p/18a ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9651c/100p/53a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-27 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 6906c/100p/23a ⚠截断 | D 28 | Rust | 2026-12-27 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **HakanSeven12/OpenCADStudio** | 5744c/100p/12a ⚠截断 | C 46 | Rust | 2026-12-27 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 6 | **yetone/magpie** | 5414c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-27 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 7 | **l0ng-ai/openidea** | 4886c/99p/29a (bot 1/100) ⚠截断 | C 39 | TypeScript | 2026-12-27 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **anomalyco/blood** | 5019c/100p/7a ⚠截断 | D 19 | C | 2026-12-27 | A stupidly fast language for building anything. |
| 9 | **milind-soni/OpenMausBot** | 4153c/100p/21a ⚠截断 | C 46 | TypeScript | 2026-12-27 | Open-source Grok Bot alternative with a virtual machine that bots can  |
| 10 | **openbot-hub/openbot** | 4067c/98p/8a (bot 2/100) ⚠截断 | C 36 | TypeScript | 2026-12-27 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 358,592★ | D 26 | Shell | 2026-12-27 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 301,161★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 243,464★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **DietrichGebert/ponytail** | 220,557★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **stablyai/orca** | 216,980★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-27 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **ultraworkers/claw-code** | 194,033★ | B 65 | Rust | 2026-12-27 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 147,271★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 146,075★ | C 48 | TypeScript | 2026-12-27 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 136,545★ | C 43 | Python | 2026-12-27 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 134,232★ | D 25 | JavaScript | 2026-12-27 | Agent skills that give coding agents taste: art direction, reference i |