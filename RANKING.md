# GitHub 热度项目排行榜

> 生成时间 **2026-12-25 07:43** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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

## 全部（425 个唯一仓库 + 871 个新仓） — 跨分类去重，每行标注所属分类

*分类清单 425 个成熟项目 ｜ D 榜另有 871 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 42,663★ · 10d | C 35 | Python | 2026-12-24 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **the-shop/mitnc** | 其他（未归类） | 24,083★ · 6d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 299,826★ · 134d | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **morluto/rea** | MCP 服务 | 509,894★ · 255d | B 61 | TypeScript | 2026-12-24 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 5 | **wrong-nebula/sculta** | MCP 服务 | 37,516★ · 23d | C 36 | Rust | 2026-12-24 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 6 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 75,274★ · 61d | D 15 ⚠关注比异常 | Dart | 2026-12-24 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 7 | **DietrichGebert/ponytail** | 其他（未归类） | 219,295★ · 196d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | 101,580★ · 92d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-24 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 9 | **mattpocock/skills** | 其他（未归类） | 356,917★ · 325d | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 10 | **affaan-m/ECC** | MCP 服务 | 328,093★ · 341d | C 36 | JavaScript | 2026-12-23 | The agent harness performance optimization system. Skills, instincts,  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 其他（未归类） | +24,081★/7d · 爆发 1204050.00% | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **LewisOrton/tailremote** | 其他（未归类） | +5,467★/7d · 爆发 50.82% | C 34 | C | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 3 | **gelenmedya/rustyfiles** | 其他（未归类） | +6,064★/7d · 爆发 40.81% | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 4 | **Koimsurai/Arke** | 其他（未归类） | +6,287★/7d · 爆发 31.63% | D 24 | Rust | 2026-12-24 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +5,205★/7d · 爆发 26.13% | C 38 | TypeScript | 2026-12-24 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **janestreet/agent_skills** | 其他（未归类） | +3,268★/7d · 爆发 17.82% | D 22 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 7 | **ersinkoc/phonebox** | 其他（未归类） | +2,929★/7d · 爆发 17.55% | C 40 | JavaScript | 2026-12-24 | Turn an old Android phone into a desk panel and touch control deck for |
| 8 | **magnitudedev/magnitude** | 其他（未归类） | +3,639★/7d · 爆发 17.05% | C 33 | Rust | 2026-12-24 | Open source inference engine that spreads models across your GPU, RAM, |
| 9 | **libracoder/kiri** | 其他（未归类） | +2,656★/7d · 爆发 16.31% | C 31 | Rust | 2026-12-24 | Small, fast containers on macOS, Windows and Linux, plus free public l |
| 10 | **wquguru/cicada** | 其他（未归类） | +614★/7d · 爆发 14.43% | C 34 | Swift | 2026-12-21 | 知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。L |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 其他（未归类） | +24,081★ | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **stablyai/orca** | 其他（未归类） | +18,602★ | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **Koimsurai/Arke** | 其他（未归类） | +6,287★ | D 24 | Rust | 2026-12-24 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | +6,064★ | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **mattpocock/skills** | 其他（未归类） | +5,945★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **LewisOrton/tailremote** | 其他（未归类） | +5,467★ | C 34 | C | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **deepseek-ai/deepseek-harness** | 其他（未归类） | +5,299★ | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 8 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +5,205★ | C 38 | TypeScript | 2026-12-24 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 9 | **yetone/magpie** | 其他（未归类） | +4,974★ | D 26 ⚠关注比异常 | Go | 2026-12-24 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 10 | **DietrichGebert/ponytail** | 其他（未归类） | +4,875★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **stablyai/orca** | 其他（未归类） | 13340c/97p/15a (bot 3/100) ⚠截断 | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 2 | **future-agi/future-agi** | 其他（未归类） | 13391c/100p/5a ⚠截断 | C 49 | Python | 2026-12-24 | Open-source, end-to-end platform for evaluating, observing, and improv |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9780c/100p/42a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-24 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **badlogic/pi-mono** | 编码智能体 | 7903c/100p/30a ⚠截断 | C 45 | TypeScript | 2026-12-24 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **anomalyco/opencode** | 编码智能体 | 6405c/81p/32a (bot 19/100) ⚠截断 | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 6 | **gelenmedya/rustyfiles** | 其他（未归类） | 5091c/100p/44a ⚠截断 | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 7 | **l0ng-ai/openidea** | 其他（未归类） | 4880c/100p/33a ⚠截断 | C 39 | TypeScript | 2026-12-24 | The IDE you know, rebuilt in Rust. IntelliJ IDEA–style keymap, tool wi |
| 8 | **yetone/magpie** | 其他（未归类） | 5184c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-24 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **Niko1221/Strata** | 其他（未归类） | 4281c/100p/53a ⚠截断 | C 37 | C++ | 2026-12-24 | Big AI models on any consumer hardware: one-click install for Windows  |
| 10 | **openbot-hub/openbot** | 其他（未归类） | 3874c/99p/5a (bot 1/100) ⚠截断 | C 36 | TypeScript | 2026-12-24 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 356,917★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 299,826★ | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 243,028★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 235,997★ | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 5 | **DietrichGebert/ponytail** | 其他（未归类） | 219,295★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **stablyai/orca** | 其他（未归类） | 210,700★ | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,114★ | B 65 | Rust | 2026-12-24 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 191,294★ | C 37 | Go | 2026-12-24 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,716★ | B 62 | Python | 2026-12-24 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,497★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 99 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 42,663★ · 10d | C 35 | Python | 2026-12-24 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 75,274★ · 61d | D 15 ⚠关注比异常 | Dart | 2026-12-24 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 8,135★ · 11d | C 46 | JavaScript | 2026-12-24 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 123,426★ · 304d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 14,539★ · 38d | D 25 | Python | 2026-12-24 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 90,493★ · 265d | B 50 | JavaScript | 2026-12-24 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **ZhuLinsen/daily_stock_analysis** | 78,709★ · 349d | B 61 | Python | 2026-12-23 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 8 | **wangzan101/Mika** | 12,113★ · 57d | B 59 | Kotlin | 2026-12-24 | An on-device AI agent for Android that operates apps and the web to ge |
| 9 | **INK-Q/agy-fast** | 6,298★ · 36d | C 30 ⚠关注比异常 | TypeScript | 2026-12-24 | Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Deskto |
| 10 | **kajisho5/ffmpeg-skill** | 18,675★ · 113d | C 36 ⚠关注比异常 | Python | 2026-12-24 | Local video editor for coding agents: 41 FFmpeg tools with a machine-r |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Codium-ai/pr-agent** | +286★/7d · 爆发 1.68% | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 2 | **anomalyco/opencode** | +3,173★/7d · 爆发 1.36% | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 3 | **badlogic/pi-mono** | +1,273★/7d · 爆发 0.99% | C 45 | TypeScript | 2026-12-24 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 4 | **openai/codex** | +1,339★/7d · 爆发 0.97% | C 37 | Rust | 2026-12-24 | Coding agent that runs in your terminal |
| 5 | **block/goose** | +439★/7d · 爆发 0.76% | C 42 | Rust | 2026-12-24 | an open source, extensible AI agent that goes beyond code suggestions  |
| 6 | **oraios/serena** | +226★/7d · 爆发 0.70% | D 24 | Python | 2026-12-23 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 7 | **google-gemini/gemini-cli** | +726★/7d · 爆发 0.66% | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **cline/cline** | +375★/7d · 爆发 0.52% | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **paul-gauthier/aider** | +245★/7d · 爆发 0.49% | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |
| 10 | **anthropics/claude-code** | +763★/7d · 爆发 0.48% | C 48 | TypeScript | 2026-12-24 | Claude Code is an agentic coding tool that lives in your terminal, und |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +3,173★ | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 2 | **openai/codex** | +1,339★ | C 37 | Rust | 2026-12-24 | Coding agent that runs in your terminal |
| 3 | **badlogic/pi-mono** | +1,273★ | C 45 | TypeScript | 2026-12-24 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 4 | **anthropics/claude-code** | +763★ | C 48 | TypeScript | 2026-12-24 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **google-gemini/gemini-cli** | +726★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **block/goose** | +439★ | C 42 | Rust | 2026-12-24 | an open source, extensible AI agent that goes beyond code suggestions  |
| 7 | **cline/cline** | +375★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 8 | **zed-industries/zed** | +369★ | C 44 | Rust | 2026-12-24 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 9 | **All-Hands-AI/OpenHands** | +336★ | C 44 | TypeScript | 2026-12-24 | 🙌 OpenHands: AI-Driven Development |
| 10 | **Codium-ai/pr-agent** | +286★ | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 7903c/100p/30a ⚠截断 | C 45 | TypeScript | 2026-12-24 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 6405c/81p/32a (bot 19/100) ⚠截断 | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 3 | **openai/codex** | 1523c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-24 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 730c/99p/21a (bot 1/100) ⚠截断 | C 34 | Go | 2026-12-24 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 335c/98p/71a (bot 2/100) ⚠截断 | C 44 | Rust | 2026-12-24 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 397c/66p/27a (bot 34/100) ⚠截断 | C 44 | TypeScript | 2026-12-24 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 43c/94p/52a (bot 6/100) ⚠截断 | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 135c/85p/63a (bot 15/100) ⚠截断 | C 42 | Rust | 2026-12-24 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 32c/97p/77a (bot 3/100) ⚠截断 | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 73c/90p/62a (bot 10/100) ⚠截断 | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 235,997★ | C 46 | Rust | 2026-12-24 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 160,339★ | C 48 | TypeScript | 2026-12-24 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 139,921★ | C 37 | Rust | 2026-12-24 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 129,375★ | C 45 | TypeScript | 2026-12-24 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,232★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,568★ | C 44 | Rust | 2026-12-24 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,291★ | C 44 | TypeScript | 2026-12-24 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,343★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,185★ | C 42 | Rust | 2026-12-24 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,599★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 42,664★ · 10d | C 35 | Python | 2026-12-24 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 75,276★ · 61d | D 15 ⚠关注比异常 | Dart | 2026-12-24 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 8,135★ · 11d | C 46 | JavaScript | 2026-12-24 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 123,426★ · 304d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **career-ops-hq/career-ops** | 90,493★ · 265d | B 50 | JavaScript | 2026-12-24 | Open-source AI job search agent and job finder with a shared map of wh |
| 6 | **future-agi/omega** | 4,599★ · 15d | D 16 | TypeScript | 2026-12-24 | Next-generation open-source framework for long-running, self-improving |
| 7 | **xingrui7878-crypto/LokoSpace-AI-Desktop** | 708★ · 3d | C 32 ⚠新仓无发版 | TypeScript | 2026-12-24 | LokoSpace AI Desktop — Multi-agent workspace, Agent Harness & AI plugi |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,709★ · 349d | B 61 | Python | 2026-12-23 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,113★ · 57d | B 59 | Kotlin | 2026-12-24 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 43,409★ · 268d | C 46 | Python | 2026-12-24 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | +301★/7d · 爆发 1.00% | C 41 | TypeScript | 2026-12-24 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **VoltAgent/voltagent** | +76★/7d · 爆发 0.68% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 3 | **ag2ai/ag2** | +32★/7d · 爆发 0.63% | B 52 | Python | 2026-12-23 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 4 | **pydantic/pydantic-ai** | +112★/7d · 爆发 0.51% | C 45 | Python | 2026-12-24 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 5 | **crewAIInc/crewAI** | +284★/7d · 爆发 0.46% | C 46 | Python | 2026-12-24 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 6 | **openai/openai-agents-python** | +143★/7d · 爆发 0.46% | B 52 | Python | 2026-12-24 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **camel-ai/camel** | +52★/7d · 爆发 0.29% | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |
| 8 | **FoundationAgents/MetaGPT** | +154★/7d · 爆发 0.21% | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 9 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 10 | **agno-agi/agno** | +89★/7d · 爆发 0.20% | C 42 | Python | 2026-12-24 | The proactive agent platform |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 2 | **mastra-ai/mastra** | +301★ | C 41 | TypeScript | 2026-12-24 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **crewAIInc/crewAI** | +284★ | C 46 | Python | 2026-12-24 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **Significant-Gravitas/AutoGPT** | +185★ | B 62 | Python | 2026-12-24 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 5 | **FoundationAgents/MetaGPT** | +154★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 6 | **openai/openai-agents-python** | +143★ | B 52 | Python | 2026-12-24 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **pydantic/pydantic-ai** | +112★ | C 45 | Python | 2026-12-24 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 8 | **agno-agi/agno** | +89★ | C 42 | Python | 2026-12-24 | The proactive agent platform |
| 9 | **VoltAgent/voltagent** | +76★ | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | +52★ | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2277c/99p/8a (bot 1/100) ⚠截断 | C 45 | Python | 2026-12-24 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1918c/77p/5a (bot 23/100) ⚠截断 | C 41 | TypeScript | 2026-12-24 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 717c/82p/7a (bot 18/100) ⚠截断 | B 62 | Python | 2026-12-24 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 395c/91p/3a (bot 9/100) ⚠截断 | B 52 | Python | 2026-12-24 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 167c/94p/48a (bot 6/100) ⚠截断 | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 6 | **agno-agi/agno** | 229c/100p/30a ⚠截断 | C 42 | Python | 2026-12-24 | The proactive agent platform |
| 7 | **crewAIInc/crewAI** | 210c/100p/25a ⚠截断 | C 46 | Python | 2026-12-24 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 8 | **ag2ai/ag2** | 86c/95p/41a (bot 5/100) ⚠截断 | B 52 | Python | 2026-12-23 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **camel-ai/camel** | 8c/54p/27a | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |
| 10 | **VoltAgent/voltagent** | 8c/46p/37a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,716★ | B 62 | Python | 2026-12-24 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,158★ | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,853★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,225★ | C 46 | Python | 2026-12-24 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,617★ | C 42 | Python | 2026-12-24 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,535★ | B 52 | Python | 2026-12-24 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,368★ | C 41 | TypeScript | 2026-12-24 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 25,981★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,363★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 21,918★ | C 45 | Python | 2026-12-24 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 127 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 42,666★ · 10d | C 35 | Python | 2026-12-24 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 509,894★ · 255d | B 61 | TypeScript | 2026-12-24 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 37,516★ · 23d | C 36 | Rust | 2026-12-24 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 328,093★ · 341d | C 36 | JavaScript | 2026-12-23 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 51,634★ · 78d | B 57 | Go | 2026-12-24 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 164,670★ · 266d | C 33 | Python | 2026-12-23 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **erkamyaman/rust-anything** | 18,278★ · 39d | C 38 | Rust | 2026-12-24 | Rewrite your app in Rust, piece by piece, checked against the original |
| 8 | **paperclipai/paperclip** | 124,166★ · 298d | C 37 | TypeScript | 2026-12-24 | The open-source app everyone uses to manage agents at work |
| 9 | **Panniantong/Agent-Reach** | 123,427★ · 304d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 10 | **gary23w/f-ck_data_brokers** | 11,707★ · 29d | D 26 ⚠新仓无发版 | Python | 2026-12-24 | f*ck_data_brokers.py is a free, open-source Python script that sends o |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anthropics/anthropic-quickstarts** | +392★/7d · 爆发 1.75% | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 2 | **hangwin/mcp-chrome** | +122★/7d · 爆发 0.98% | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 3 | **PrefectHQ/fastmcp** | +265★/7d · 爆发 0.92% | C 40 | Python | 2026-12-24 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 4 | **BeehiveInnovations/pal-mcp-server** | +103★/7d · 爆发 0.87% | D 23 | Python | 2026-11-23 | The power of Claude Code / GeminiCLI / CodexCLI + [Gemini / OpenAI / O |
| 5 | **supabase-community/supabase-mcp** | +25★/7d · 爆发 0.82% | C 42 | TypeScript | 2026-12-24 | Connect Supabase to your AI assistants |
| 6 | **awslabs/mcp** | +66★/7d · 爆发 0.66% | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |
| 7 | **GLips/Figma-Context-MCP** | +107★/7d · 爆发 0.65% | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 8 | **tavily-ai/tavily-mcp** | +15★/7d · 爆发 0.59% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 9 | **microsoft/playwright-mcp** | +219★/7d · 爆发 0.53% | C 36 | TypeScript | 2026-12-23 | Playwright MCP server |
| 10 | **modelcontextprotocol/inspector** | +61★/7d · 爆发 0.53% | C 47 | TypeScript | 2026-12-24 | Deterministic testing tools for MCP servers |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anthropics/anthropic-quickstarts** | +392★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 2 | **upstash/context7** | +348★ | C 33 | TypeScript | 2026-12-24 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **PrefectHQ/fastmcp** | +265★ | C 40 | Python | 2026-12-24 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 4 | **modelcontextprotocol/servers** | +229★ | C 46 | TypeScript | 2026-12-21 | Model Context Protocol Reference Servers |
| 5 | **microsoft/playwright-mcp** | +219★ | C 36 | TypeScript | 2026-12-23 | Playwright MCP server |
| 6 | **github/github-mcp-server** | +166★ | C 43 | Go | 2026-12-24 | GitHub's official MCP Server |
| 7 | **hangwin/mcp-chrome** | +122★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 8 | **activepieces/activepieces** | +110★ | B 51 | TypeScript | 2026-12-24 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 9 | **GLips/Figma-Context-MCP** | +107★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **BeehiveInnovations/pal-mcp-server** | +103★ | D 23 | Python | 2026-11-23 | The power of Claude Code / GeminiCLI / CodexCLI + [Gemini / OpenAI / O |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 698c/96p/30a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-24 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **activepieces/activepieces** | 555c/91p/25a (bot 9/100) ⚠截断 | B 51 | TypeScript | 2026-12-24 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 3 | **modelcontextprotocol/servers** | 572c/94p/1a (bot 6/100) ⚠截断 | C 46 | TypeScript | 2026-12-21 | Model Context Protocol Reference Servers |
| 4 | **modelcontextprotocol/inspector** | 480c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-24 | Deterministic testing tools for MCP servers |
| 5 | **upstash/context7** | 165c/73p/13a (bot 27/100) ⚠截断 | C 33 | TypeScript | 2026-12-24 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 171c/98p/30a (bot 2/100) ⚠截断 | C 38 | Go | 2026-12-24 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **mcp-use/mcp-use** | 19c/87p/30a (bot 13/100) ⚠截断 | C 46 | TypeScript | 2026-12-23 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 8 | **awslabs/mcp** | 44c/99p/57a (bot 1/100) ⚠截断 | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |
| 9 | **github/github-mcp-server** | 56c/92p/41a (bot 8/100) ⚠截断 | C 43 | Go | 2026-12-24 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 77c/74p/37a (bot 26/100) ⚠截断 | C 42 | TypeScript | 2026-12-24 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,150★ | C 46 | TypeScript | 2026-12-21 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 66,924★ | C 33 | TypeScript | 2026-12-24 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,427★ | C 36 | TypeScript | 2026-12-23 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,520★ | C 43 | Go | 2026-12-24 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,111★ | C 40 | Python | 2026-12-24 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,288★ | B 51 | TypeScript | 2026-12-24 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,830★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,356★ | C 38 | Go | 2026-12-24 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,484★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,601★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 67 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 164,670★ · 266d | C 33 | Python | 2026-12-23 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,553★ · 352d | D 29 | Python | 2026-12-24 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 40,852★ · 238d | C 36 | Python | 2026-12-23 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 27,994★ · 178d | D 29 | Rust | 2026-12-24 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **gogoymh/ontology-anything** | 1,870★ · 19d | D 26 | Rust | 2026-12-24 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 6 | **mirabase/mirabase** | 1,460★ · 18d | D 27 | TypeScript | 2026-12-24 | Give your agents precise context. Mirabase is an open-source context s |
| 7 | **ConardLi/garden-skills** | 17,112★ · 248d | C 34 | JavaScript | 2026-12-13 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 8 | **daniel-ngo82/qdrant** | 202★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 9 | **eko-reddy/vectara** | 201★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For developers building RAG applications, Vectara is the API platform  |
| 10 | **RyanCodrai/turbovec** | 17,600★ · 274d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +149★/7d · 爆发 0.58% | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **Mintplex-Labs/anything-llm** | +229★/7d · 爆发 0.33% | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 3 | **infiniflow/ragflow** | +302★/7d · 爆发 0.32% | C 39 | Go | 2026-12-24 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **langgenius/dify** | +486★/7d · 爆发 0.30% | C 46 | Python | 2026-12-24 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 5 | **run-llama/llama_index** | +132★/7d · 爆发 0.25% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 6 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 7 | **deepset-ai/haystack** | +41★/7d · 爆发 0.15% | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | +486★ | C 46 | Python | 2026-12-24 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | +302★ | C 39 | Go | 2026-12-24 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | +229★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **HKUDS/RAG-Anything** | +149★ | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 6 | **run-llama/llama_index** | +132★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +41★ | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 8 | **OSU-NLP-Group/HippoRAG** | +13★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1190c/98p/15a (bot 2/100) ⚠截断 | C 46 | Python | 2026-12-24 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 837c/100p/55a ⚠截断 | C 39 | Go | 2026-12-24 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 167c/94p/48a (bot 6/100) ⚠截断 | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 278c/92p/64a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 196c/100p/35a ⚠截断 | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **run-llama/llama_index** | 74c/96p/65a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **HKUDS/RAG-Anything** | 70c/76p/28a | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **gomate-community/TrustRAG** | 12c/6p/6a | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 163,670★ | C 46 | Python | 2026-12-24 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,158★ | B 51 | Python | 2026-12-24 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 95,859★ | C 39 | Go | 2026-12-24 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,580★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,379★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,325★ | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,832★ | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,206★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,287★ | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 76 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Covex-Code/covex-neuron** | 3,443★ · 20d | C 48 ⚠新仓无发版 | Python | 2026-12-24 | Performance-engineered production LLM inference engine and NKI kernel  |
| 2 | **jesdga95/basalt** | 9,805★ · 80d | C 47 | C++ | 2026-12-24 | Local inference engine optimized for NVIDIA Blackwell |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,594★ · 146d | C 35 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **bojieli/ai-infra-book** | 9,029★ · 125d | C 32 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 5 | **mw00/project-maya** | 4,473★ · 80d | C 44 | C++ | 2026-12-24 | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA |
| 6 | **incoai/splash** | 4,927★ · 98d | C 35 | C++ | 2026-12-23 | A local inference engine for Apple silicon, built around the model. |
| 7 | **sfumato-ai/seppia** | 1,114★ · 23d | C 42 | C++ | 2026-12-24 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 8 | **opensetlabs/openset-llm** | 1,969★ · 42d | C 46 | Python | 2026-12-09 | Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-co |
| 9 | **drumih/turbo-fieldfare** | 7,511★ · 161d | D 20 | Swift | 2026-11-24 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |
| 10 | **simplexai-labs/PolyStrata** | 3,133★ · 80d | C 46 | C++ | 2026-12-24 | Run large AI models on your own PC: Qwen3.8-Flash-Next on Strata's eng |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | +245★/7d · 爆发 0.61% | B 59 | Python | 2026-12-24 | SGLang is a high-performance serving framework for large language mode |
| 2 | **ggml-org/llama.cpp** | +803★/7d · 爆发 0.57% | B 55 | C++ | 2026-12-24 | LLM inference in C/C++ |
| 3 | **open-webui/open-webui** | +778★/7d · 爆发 0.48% | C 48 | Svelte | 2026-12-24 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **ollama/ollama** | +720★/7d · 爆发 0.38% | C 37 | Go | 2026-12-24 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 5 | **Mozilla-Ocho/llamafile** | +82★/7d · 爆发 0.30% | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 6 | **vllm-project/vllm** | +298★/7d · 爆发 0.30% | B 55 | Python | 2026-12-24 | A high-throughput and memory-efficient inference and serving engine fo |
| 7 | **mudler/LocalAI** | +140★/7d · 爆发 0.27% | C 38 | Go | 2026-12-24 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **lm-sys/FastChat** | +108★/7d · 爆发 0.27% | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 9 | **EricLBuehler/mistral.rs** | +20★/7d · 爆发 0.25% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 10 | **nomic-ai/gpt4all** | +152★/7d · 爆发 0.20% | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ggml-org/llama.cpp** | +803★ | B 55 | C++ | 2026-12-24 | LLM inference in C/C++ |
| 2 | **open-webui/open-webui** | +778★ | C 48 | Svelte | 2026-12-24 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ollama/ollama** | +720★ | C 37 | Go | 2026-12-24 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 4 | **vllm-project/vllm** | +298★ | B 55 | Python | 2026-12-24 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **sgl-project/sglang** | +245★ | B 59 | Python | 2026-12-24 | SGLang is a high-performance serving framework for large language mode |
| 6 | **nomic-ai/gpt4all** | +152★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 7 | **mudler/LocalAI** | +140★ | C 38 | Go | 2026-12-24 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **lm-sys/FastChat** | +108★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 9 | **Mozilla-Ocho/llamafile** | +82★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 10 | **kvcache-ai/ktransformers** | +24★ | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2700c/100p/69a ⚠截断 | B 59 | Python | 2026-12-24 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2259c/100p/68a ⚠截断 | B 55 | Python | 2026-12-24 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 2287c/64p/20a (bot 36/100) ⚠截断 | C 38 | Go | 2026-12-24 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 986c/100p/82a ⚠截断 | B 55 | C++ | 2026-12-24 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 1216c/100p/5a ⚠截断 | C 48 | Svelte | 2026-12-24 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 185c/100p/71a ⚠截断 | C 37 | Go | 2026-12-24 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 24c/77p/26a (bot 1/78) | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **jmorganca/ollama-js** | 6c/33p/13a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 9 | **Mozilla-Ocho/llamafile** | 17c/27p/9a | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 10 | **EricLBuehler/mistral.rs** | 1c/28p/16a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 191,294★ | C 37 | Go | 2026-12-24 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 161,977★ | C 48 | Svelte | 2026-12-24 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 140,564★ | B 55 | C++ | 2026-12-24 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,538★ | B 55 | Python | 2026-12-24 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,335★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,125★ | C 38 | Go | 2026-12-24 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,769★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,177★ | B 59 | Python | 2026-12-24 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,551★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 26,976★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 125 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 97,566★ · 285d | C 32 | TypeScript | 2026-12-23 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,135★ · 264d | D 29 | Python | 2026-12-24 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 27,994★ · 178d | D 29 | Rust | 2026-12-24 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,066★ · 45d | C 34 | TypeScript | 2026-12-24 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **volcengine/OpenViking** | 44,063★ · 354d | C 33 | Python | 2026-12-24 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 6 | **TencentCloud/TencentDB-Agent-Memory** | 31,654★ · 262d | D 25 | TypeScript | 2026-12-24 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 7 | **rohitg00/agentmemory** | 31,101★ · 303d | C 36 | TypeScript | 2026-12-24 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 8 | **TencentCloud/Octop** | 13,974★ · 170d | C 42 | Python | 2026-12-24 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 9 | **mirabase/mirabase** | 1,461★ · 18d | D 27 | TypeScript | 2026-12-24 | Give your agents precise context. Mirabase is an open-source context s |
| 10 | **hilloldstudio1995/honeyhive** | 207★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Honeyhive is an LLM observability and evaluation platform that traces  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +316★/7d · 爆发 0.45% | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +132★/7d · 爆发 0.25% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +53★/7d · 爆发 0.21% | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **deepset-ai/haystack** | +41★/7d · 爆发 0.15% | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 5 | **memvid/memvid** | +18★/7d · 爆发 0.10% | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 6 | **pingcap/tidb** | +18★/7d · 爆发 0.04% | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +316★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +132★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +53★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **deepset-ai/haystack** | +41★ | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 5 | **memvid/memvid** | +18★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 6 | **pingcap/tidb** | +18★ | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **langchain-ai/langmem** | +11★ | D 21 | Python | 2026-12-14 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 278c/92p/64a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 2 | **pingcap/tidb** | 261c/79p/35a (bot 21/100) ⚠截断 | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 3 | **run-llama/llama_index** | 74c/96p/65a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 4 | **mem0ai/mem0** | 6c/98p/49a (bot 2/100) ⚠截断 | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/11p/11a (bot 1/12) | D 21 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/3p/2a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 8 | **getzep/zep-python** | 0c/0p/0a | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 70,937★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,379★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,889★ | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,325★ | C 43 | Python | 2026-12-24 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,819★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 17,476★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,830★ | D 21 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 83 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 27,994★ · 178d | D 29 | Rust | 2026-12-24 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **volcengine/OpenViking** | 44,063★ · 354d | C 33 | Python | 2026-12-24 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 3 | **TencentCloud/TencentDB-Agent-Memory** | 31,654★ · 262d | D 25 | TypeScript | 2026-12-24 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 4 | **ARahim3/DigUp** | 7,166★ · 78d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **daniel-ngo82/qdrant** | 203★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 6 | **AbhishekLabs6585/supabase-vector** | 203★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Supabase Vector; vector database toolkit for embedding storage and sim |
| 7 | **amiralewis774/h2ogpt** | 202★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For teams running private chatbots, H2ogpt is a local LLM server that  |
| 8 | **RyanCodrai/turbovec** | 17,600★ · 274d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 9 | **hasimsek332/vector-canoe** | 369★ · 12d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Vector CANoe is a development and test tool for automotive networks an |
| 10 | **zvec-ai/zvec-grep** | 4,437★ · 168d | D 17 | Rust | 2026-12-24 | Local-first search across your workspace, built for humans and AI agen |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +88★/7d · 爆发 0.24% | C 33 | Rust | 2026-12-24 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +57★/7d · 爆发 0.24% | D 25 | C | 2026-12-23 | Open-source vector similarity search for Postgres |
| 3 | **weaviate/weaviate** | +34★/7d · 爆发 0.20% | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 4 | **opensearch-project/OpenSearch** | +25★/7d · 爆发 0.18% | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 5 | **milvus-io/milvus** | +73★/7d · 爆发 0.16% | C 39 | Go | 2026-12-24 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **chroma-core/chroma** | +41★/7d · 爆发 0.14% | D 25 | Rust | 2026-12-18 | Search infrastructure for AI |
| 7 | **redis/redis** | +50★/7d · 爆发 0.06% | B 64 | C | 2026-12-24 | For developers, who are building real-time data-driven applications, R |
| 8 | **elastic/elasticsearch** | +39★/7d · 爆发 0.05% | B 69 | Java | 2026-12-24 | Free and Open Source, Distributed, RESTful Search Engine |
| 9 | **pingcap/tidb** | +18★/7d · 爆发 0.04% | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +88★ | C 33 | Rust | 2026-12-24 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **milvus-io/milvus** | +73★ | C 39 | Go | 2026-12-24 | Milvus is a high-performance, cloud-native vector database built for s |
| 3 | **pgvector/pgvector** | +57★ | D 25 | C | 2026-12-23 | Open-source vector similarity search for Postgres |
| 4 | **redis/redis** | +50★ | B 64 | C | 2026-12-24 | For developers, who are building real-time data-driven applications, R |
| 5 | **chroma-core/chroma** | +41★ | D 25 | Rust | 2026-12-18 | Search infrastructure for AI |
| 6 | **elastic/elasticsearch** | +39★ | B 69 | Java | 2026-12-24 | Free and Open Source, Distributed, RESTful Search Engine |
| 7 | **weaviate/weaviate** | +34★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 8 | **opensearch-project/OpenSearch** | +25★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 9 | **pingcap/tidb** | +18★ | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 10 | **mongodb/mongo** | +0★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1905c/93p/38a (bot 7/100) ⚠截断 | B 69 | Java | 2026-12-24 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1160c/97p/23a (bot 3/100) ⚠截断 | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 1041c/15p/7a | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 431c/100p/36a ⚠截断 | C 39 | Go | 2026-12-24 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 408c/97p/29a (bot 3/100) ⚠截断 | C 33 | Rust | 2026-12-24 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **pingcap/tidb** | 261c/79p/35a (bot 21/100) ⚠截断 | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **opensearch-project/OpenSearch** | 153c/96p/44a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **redis/redis** | 56c/100p/54a ⚠截断 | B 64 | C | 2026-12-24 | For developers, who are building real-time data-driven applications, R |
| 9 | **chroma-core/chroma** | 2c/78p/63a | D 25 | Rust | 2026-12-18 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 112c/15p/7a | D 25 | C | 2026-12-23 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,580★ | B 69 | Java | 2026-12-24 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,039★ | B 64 | C | 2026-12-24 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,950★ | C 39 | Go | 2026-12-24 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,889★ | C 40 | Go | 2026-12-24 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,182★ | C 33 | Rust | 2026-12-24 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,939★ | D 25 | Rust | 2026-12-18 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,846★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,111★ | D 25 | C | 2026-12-23 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,014★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,189★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 100 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **OpenMontageInc/OpenMontage** | 90,870★ · 271d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 2 | **PopostAI/popost** | 10,580★ · 36d | D 18 | TypeScript | 2026-12-24 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 3 | **op7418/guizang-ppt-skill** | 31,716★ · 246d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 4 | **sfumato-ai/tela** | 2,958★ · 26d | C 38 | C++ | 2026-12-24 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 5 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,018★ · 73d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 6 | **HBAI-Ltd/Toonflow-app** | 25,189★ · 330d | B 51 | TypeScript | 2026-12-19 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 7 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,479★ · 251d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 8 | **helloianneo/ian-xiaohei-illustrations** | 13,642★ · 212d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |
| 9 | **s1dashu/ip-as-logo-skill** | 6,976★ · 129d | D 5 ⚠关注比异常 | Python | 2026-12-22 | A compact Agent Skill for highly simplified, rounded, subtly neo-skeuo |
| 10 | **atuizz/posewear** | 2,805★ · 56d | B 59 | JavaScript | 2026-12-22 | 12 个视觉参考图库与浏览器无限画布 AI 创作台（5,700+ 素材、中英提示词、多图对比、ComfyUI & MCP）· Visual  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,198★/7d · 爆发 0.79% | C 35 | Python | 2026-12-24 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | +78★/7d · 爆发 0.27% | C 41 | Python | 2026-12-24 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **InstantID/InstantID** | +28★/7d · 爆发 0.23% | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |
| 4 | **lllyasviel/ControlNet** | +64★/7d · 爆发 0.19% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 5 | **lllyasviel/Fooocus** | +84★/7d · 爆发 0.16% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 6 | **lllyasviel/stable-diffusion-webui-forge** | +20★/7d · 爆发 0.15% | D 24 | Python | 2025-07-31 |  |
| 7 | **huggingface/diffusers** | +44★/7d · 爆发 0.13% | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 8 | **Stability-AI/generative-models** | +26★/7d · 爆发 0.10% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | +20★/7d · 爆发 0.08% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | +103★/7d · 爆发 0.06% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,198★ | C 35 | Python | 2026-12-24 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +103★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **lllyasviel/Fooocus** | +84★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 4 | **invoke-ai/InvokeAI** | +78★ | C 41 | Python | 2026-12-24 | Invoke is a leading creative engine that uses image and video generati |
| 5 | **lllyasviel/ControlNet** | +64★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 6 | **huggingface/diffusers** | +44★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 7 | **CompVis/stable-diffusion** | +30★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 8 | **InstantID/InstantID** | +28★ | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |
| 9 | **Stability-AI/generative-models** | +26★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | +20★ | D 24 | Python | 2025-07-31 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 208c/100p/41a ⚠截断 | C 35 | Python | 2026-12-24 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 152c/100p/24a ⚠截断 | C 41 | Python | 2026-12-24 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 69c/99p/52a (bot 1/100) ⚠截断 | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 58c/16p/10a | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/4p/3a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/2p/2a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **Stability-AI/generative-models** | 0c/2p/2a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 10 | **black-forest-labs/flux** | 0c/1p/1a | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,497★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 152,882★ | C 35 | Python | 2026-12-24 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,632★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,146★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,185★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,210★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,479★ | C 41 | Python | 2026-12-24 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,382★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,114★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,230★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **heygen-com/hyperframes** | 113,413★ · 290d | C 38 | TypeScript | 2026-12-24 | Open-source AI video editor: edit your footage, create and remake any  |
| 2 | **JuneYaooo/rea-video** | 21,652★ · 57d | C 35 ⚠新仓无发版 | Python | 2026-12-24 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 3 | **OpenMontageInc/OpenMontage** | 90,871★ · 271d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 4 | **doorlessai/explainer-video** | 6,170★ · 19d | C 40 ⚠新仓无发版 | HTML | 2026-12-24 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 5 | **PopostAI/popost** | 10,581★ · 36d | D 18 | TypeScript | 2026-12-24 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **hypit-ai/hypit** | 33,455★ · 149d | C 35 | TypeScript | 2026-12-24 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 7 | **nexu-io/opentv** | 2,461★ · 11d | C 42 | TypeScript | 2026-12-24 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 8 | **Vincentwei1021/video-shotcraft** | 28,849★ · 159d | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **latent-spaces/brag** | 24,819★ · 192d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |
| 10 | **sfumato-ai/tela** | 2,959★ · 26d | C 38 | C++ | 2026-12-24 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **aigc-apps/VideoX-Fun** | +15★/7d · 爆发 0.64% | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 2 | **Wan-Video/Wan2.1** | +51★/7d · 爆发 0.29% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +25★/7d · 爆发 0.19% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +33★/7d · 爆发 0.11% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 5 | **Stability-AI/generative-models** | +26★/7d · 爆发 0.10% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Wan-Video/Wan2.1** | +51★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 2 | **hpcaitech/Open-Sora** | +33★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 3 | **Stability-AI/generative-models** | +26★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 4 | **zai-org/CogVideo** | +25★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **aigc-apps/VideoX-Fun** | +15★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | +12★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **NVIDIA/Cosmos** | +7★ | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 8 | **AILab-CVC/VideoCrafter** | +3★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 27c/71p/19a | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/5p/2a | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 3 | **Wan-Video/Wan2.1** | 0c/3p/3a | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 0c/2p/2a | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **Stability-AI/generative-models** | 0c/2p/2a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **hpcaitech/Open-Sora** | 0c/0p/0a | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | 0c/0p/0a | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | 0c/0p/0a | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **hpcaitech/Open-Sora** | 30,012★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,382★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,796★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,422★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,702★ | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,213★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,122★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,372★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 47 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **erdog1991/pearai-editor** | 204★ · 3d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Pearai, the open source team behind the Pearai AI code editor, ships a |
| 2 | **clipy-recorder/video-to-markdown** | 836★ · 19d | C 45 ⚠新仓无发版 | Shell | 2026-12-06 | Convert any video to Markdown for AI agents: YouTube, Loom or MP4 to a |
| 3 | **repowise-dev/repowise** | 8,686★ · 277d | C 45 | Python | 2026-12-24 | Open source index for coding agents. Up to 99% fewer files opened, plu |
| 4 | **nirholas/fresh-start** | 6,213★ · 269d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 5 | **tanzhiping01/CarMode** | 407★ · 27d | D 11 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 6 | **oil-oil/beautify-github-readme** | 2,118★ · 165d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 7 | **oh-my-mermaid/oh-my-mermaid** | 3,544★ · 278d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 8 | **westpoint-io/mimik** | 2,908★ · 280d | C 39 | TypeScript | 2026-12-23 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 9 | **brunnojob/reporelief** | 459★ · 49d | D 3 ⚠新仓无发版 | JavaScript | 2026-12-24 | Turn repository maintenance into an actionable plan. Local-first CLI + |
| 10 | **agent0ai/dox** | 1,563★ · 207d | C 38 | - | 2026-09-01 | Self-documenting AGENTS.md |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +33★/7d · 爆发 0.24% | C 34 ⚠关注比异常 | TypeScript | 2026-12-24 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vuepress** | +28★/7d · 爆发 0.12% | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 3 | **rust-lang/mdBook** | +26★/7d · 爆发 0.12% | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 4 | **vuejs/vitepress** | +19★/7d · 爆发 0.10% | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 5 | **squidfunk/mkdocs-material** | +20★/7d · 爆发 0.07% | C 42 | Python | 2026-12-17 | Documentation that simply works |
| 6 | **facebook/docusaurus** | +41★/7d · 爆发 0.06% | C 38 | TypeScript | 2026-12-24 | Easy to maintain open source documentation websites. |
| 7 | **hexojs/hexo** | +18★/7d · 爆发 0.04% | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | +41★ | C 38 | TypeScript | 2026-12-24 | Easy to maintain open source documentation websites. |
| 2 | **fuma-nama/fumadocs** | +33★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-24 | The beautiful & flexible React.js docs framework. |
| 3 | **vuejs/vuepress** | +28★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 4 | **rust-lang/mdBook** | +26★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 5 | **squidfunk/mkdocs-material** | +20★ | C 42 | Python | 2026-12-17 | Documentation that simply works |
| 6 | **vuejs/vitepress** | +19★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 7 | **hexojs/hexo** | +18★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 8 | **HugoBlox/hugo-blox-builder** | +13★ | B 55 | HTML | 2026-08-04 | 🧱 Describe your site, AI builds it, you own it as Markdown. Snap toget |
| 9 | **getzola/zola** | +13★ | D 25 | Rust | 2026-12-21 | A fast static site generator in a single binary with everything built- |
| 10 | **docsifyjs/docsify** | +11★ | C 43 | JavaScript | 2026-12-24 | 🃏 A magical documentation site generator. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 280c/64p/12a (bot 36/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-24 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 155c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 3 | **sphinx-doc/sphinx** | 8c/100p/56a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 4 | **facebook/docusaurus** | 167c/75p/1a (bot 25/100) ⚠截断 | C 38 | TypeScript | 2026-12-24 | Easy to maintain open source documentation websites. |
| 5 | **readthedocs/readthedocs.org** | 53c/85p/11a (bot 5/90) | B 69 | Python | 2026-12-24 | The source code that powers readthedocs.org |
| 6 | **doxygen/doxygen** | 123c/36p/12a | C 48 | C++ | 2026-12-24 | Official doxygen git repository |
| 7 | **google/docsy** | 65c/41p/3a (bot 28/69) | B 52 | JavaScript | 2026-12-24 | Hugo theme for open source documentation |
| 8 | **vuejs/vitepress** | 7c/31p/27a (bot 3/34) | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 9 | **rust-lang/mdBook** | 51c/23p/9a (bot 7/30) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 10 | **docsifyjs/docsify** | 12c/19p/16a (bot 9/28) | C 43 | JavaScript | 2026-12-24 | 🃏 A magical documentation site generator. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 66,999★ | C 38 | TypeScript | 2026-12-24 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,793★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,626★ | C 43 | JavaScript | 2026-12-24 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,159★ | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,697★ | C 42 | Python | 2026-12-17 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,701★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,618★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,425★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,103★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-23 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,616★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **nexu-io/opengame** | 7,634★ · 30d | D 21 ⚠新仓无发版 | TypeScript | 2026-12-24 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 2 | **patch-gg/pixelfx** | 14,003★ · 56d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 3 | **horizon-rust/horizon** | 16,030★ · 83d | B 51 | Rust | 2026-12-24 | Minecraft 26.4 rewritten in Rust. |
| 4 | **Donchitos/Claude-Code-Game-Studios** | 44,329★ · 316d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 5 | **cayden970207/nb3-pixel-character-craft** | 1,682★ · 12d | D 14 ⚠新仓无发版 | Python | 2026-12-18 | Open-source Nano Banana 3 Agent Skill for true-pixel 2D game character |
| 6 | **gamedev-skills/awesome-gamedev-agent-skills** | 17,838★ · 184d | C 34 | Python | 2026-12-20 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 7 | **shinyobjectz/raea** | 6,548★ · 68d | C 37 | TypeScript | 2026-12-24 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 8 | **danielwh2/ply2d** | 3,129★ · 35d | D 23 | TypeScript | 2026-12-17 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 9 | **EL4CTEO/rust-blender-mcp** | 1,735★ · 22d | C 37 | Rust | 2026-12-23 | Blender MCP, in Rust. 20x faster tool calls. |
| 10 | **voyager-so/physika** | 652★ · 9d | D 16 | C++ | 2026-12-20 | Physics engine for AI agents. Rigid bodies, fracture and destruction f |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +85★/7d · 爆发 0.28% | C 32 | JavaScript | 2026-12-24 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **bevyengine/bevy** | +135★/7d · 爆发 0.27% | D 25 | Rust | 2026-12-24 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **love2d/love** | +17★/7d · 爆发 0.19% | D 26 | C++ | 2026-12-22 | LÖVE is an awesome 2D game framework for Lua. |
| 4 | **o3de/o3de** | +18★/7d · 爆发 0.18% | C 48 | C++ | 2026-12-24 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 5 | **raysan5/raylib** | +54★/7d · 爆发 0.15% | C 30 | C | 2026-12-24 | A simple and easy-to-use library to enjoy videogames programming |
| 6 | **godotengine/godot** | +181★/7d · 爆发 0.15% | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 7 | **OpenRCT2/OpenRCT2** | +16★/7d · 爆发 0.10% | C 36 | C++ | 2026-12-24 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | +181★ | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | +135★ | D 25 | Rust | 2026-12-24 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **4ian/GDevelop** | +85★ | C 32 | JavaScript | 2026-12-24 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 4 | **raysan5/raylib** | +54★ | C 30 | C | 2026-12-24 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **o3de/o3de** | +18★ | C 48 | C++ | 2026-12-24 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 6 | **love2d/love** | +17★ | D 26 | C++ | 2026-12-22 | LÖVE is an awesome 2D game framework for Lua. |
| 7 | **OpenRCT2/OpenRCT2** | +16★ | C 36 | C++ | 2026-12-24 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 8 | **turanszkij/WickedEngine** | +14★ | C 36 | C++ | 2026-12-24 | 3D engine with modern graphics |
| 9 | **OpenRA/OpenRA** | +14★ | C 43 | C# | 2026-12-20 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **SFTtech/openage** | +13★ | D 28 | Python | 2026-12-23 | Clone of the Age of Empires II engine 🚀 |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 905c/99p/14a (bot 1/100) ⚠截断 | C 46 | C# | 2026-12-24 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 675c/100p/61a ⚠截断 | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **bevyengine/bevy** | 256c/98p/49a (bot 2/100) ⚠截断 | D 25 | Rust | 2026-12-24 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **BabylonJS/Babylon.js** | 228c/99p/24a (bot 1/100) ⚠截断 | B 50 | TypeScript | 2026-12-24 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 5 | **playcanvas/engine** | 146c/100p/13a ⚠截断 | C 40 | JavaScript | 2026-12-24 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 6 | **OpenRCT2/OpenRCT2** | 123c/98p/29a | C 36 | C++ | 2026-12-24 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **4ian/GDevelop** | 153c/91p/13a (bot 9/100) ⚠截断 | C 32 | JavaScript | 2026-12-24 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 8 | **pixijs/pixijs** | 37c/100p/60a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 9 | **o3de/o3de** | 65c/100p/16a ⚠截断 | C 48 | C++ | 2026-12-24 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 10 | **FlaxEngine/FlaxEngine** | 218c/43p/13a | D 28 | C++ | 2026-12-22 | Flax Engine – multi-platform 3D game engine |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 122,740★ | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 50,816★ | D 25 | Rust | 2026-12-24 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,309★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,109★ | C 30 | C | 2026-12-24 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,500★ | C 32 | JavaScript | 2026-12-24 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,790★ | B 50 | TypeScript | 2026-12-24 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,673★ | B 62 | Java | 2026-12-20 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,290★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,007★ | C 43 | C# | 2026-12-20 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,579★ | C 40 | JavaScript | 2026-12-24 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 21 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **opendev50/devart-dbforge-studio-sql-server-7** | 360★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | For SQL Server database developers, Devart dbForge Studio for SQL Serv |
| 2 | **syncshort/devart-dbforge-studio-oracle-6** | 352★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 3 | **umeshyakovlev/devart-dbforge-studio-mysql-10** | 351★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart dbForge Studio for MySQL 10 is an IDE for MySQL and MariaDB dat |
| 4 | **sandrepo2006/devart-dbforge-studio-postgresql-3** | 337★ · 11d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart's DbForge Studio for PostgreSQL 3 provides a Windows IDE for da |
| 5 | **Ann4227/ampl** | 354★ · 12d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For Windows users who want a local music player, Ampl plays your libra |
| 6 | **bharatt2002/uad-lexicon-224** | 350★ · 12d | D 13 | Rust | 2026-12-24 | Emulates the Lexicon 224 digital reverb and its LARC controller as a W |
| 7 | **alekseevelena50/uad-teletronix-la-2a** | 349★ · 12d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Universal Audio ships the Teletronix LA-2A leveling amplifier as a Win |
| 8 | **Fernandob1985/micro** | 348★ · 12d | D 13 | Rust | 2026-12-24 | Tracks activity, calories and sleep with a minimalist interface in the |
| 9 | **vaxcer/vaxcer** | 380★ · 21d | C 48 ⚠新仓无发版 | Kotlin | 2026-12-24 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 10 | **pihedy/laravel-cobol** | 278★ · 23d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +63★/7d · 爆发 0.22% | D 27 | Rust | 2026-12-23 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **go-chi/chi** | +23★/7d · 爆发 0.10% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 3 | **nestjs/nest** | +58★/7d · 爆发 0.07% | C 43 | TypeScript | 2026-12-24 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **dotnet/aspnetcore** | +28★/7d · 爆发 0.07% | B 60 | C# | 2026-12-24 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 5 | **fastify/fastify** | +27★/7d · 爆发 0.07% | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |
| 6 | **gin-gonic/gin** | +57★/7d · 爆发 0.06% | D 27 | Go | 2026-12-24 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 7 | **spring-projects/spring-boot** | +50★/7d · 爆发 0.06% | A 72 | Java | 2026-12-22 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 8 | **django/django** | +52★/7d · 爆发 0.06% | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 9 | **meteor/meteor** | +25★/7d · 爆发 0.06% | C 49 | JavaScript | 2026-12-24 | Meteor, the JavaScript App Platform |
| 10 | **expressjs/express** | +35★/7d · 爆发 0.05% | B 58 | JavaScript | 2026-12-01 | Fast, unopinionated, minimalist web framework for node. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +63★ | D 27 | Rust | 2026-12-23 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **nestjs/nest** | +58★ | C 43 | TypeScript | 2026-12-24 | A progressive TypeScript framework for Node.js backends: from a small  |
| 3 | **gin-gonic/gin** | +57★ | D 27 | Go | 2026-12-24 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 4 | **django/django** | +52★ | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 5 | **spring-projects/spring-boot** | +50★ | A 72 | Java | 2026-12-22 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 6 | **expressjs/express** | +35★ | B 58 | JavaScript | 2026-12-01 | Fast, unopinionated, minimalist web framework for node. |
| 7 | **strapi/strapi** | +34★ | C 46 | TypeScript | 2026-12-24 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **dotnet/aspnetcore** | +28★ | B 60 | C# | 2026-12-24 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 9 | **fastify/fastify** | +27★ | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |
| 10 | **meteor/meteor** | +25★ | C 49 | JavaScript | 2026-12-24 | Meteor, the JavaScript App Platform |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 3418c/100p/17a ⚠截断 | A 71 | PHP | 2026-12-24 | The Symfony PHP framework |
| 2 | **rails/rails** | 1504c/100p/30a ⚠截断 | B 62 | Ruby | 2026-12-24 | Ruby on Rails |
| 3 | **spring-projects/spring-boot** | 398c/76p/50a (bot 7/83) | A 72 | Java | 2026-12-22 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 4 | **strapi/strapi** | 396c/79p/35a (bot 21/100) ⚠截断 | C 46 | TypeScript | 2026-12-24 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 5 | **actix/actix-web** | 267c/91p/6a (bot 9/100) ⚠截断 | C 37 | Rust | 2026-12-24 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 6 | **nestjs/nest** | 366c/62p/31a (bot 38/100) ⚠截断 | C 43 | TypeScript | 2026-12-24 | A progressive TypeScript framework for Node.js backends: from a small  |
| 7 | **django/django** | 71c/100p/85a ⚠截断 | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 8 | **meteor/meteor** | 163c/92p/27a (bot 1/93) | C 49 | JavaScript | 2026-12-24 | Meteor, the JavaScript App Platform |
| 9 | **cakephp/cakephp** | 166c/97p/23a (bot 3/100) ⚠截断 | A 72 | PHP | 2026-12-24 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 10 | **dotnet/aspnetcore** | 173c/83p/28a (bot 17/100) ⚠截断 | B 60 | C# | 2026-12-24 | ASP.NET Core is a cross-platform .NET framework for building modern cl |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,240★ | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,836★ | D 27 | Go | 2026-12-24 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,637★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,072★ | A 72 | Java | 2026-12-22 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,421★ | C 43 | TypeScript | 2026-12-24 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,660★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,651★ | C 46 | TypeScript | 2026-12-24 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,836★ | B 58 | JavaScript | 2026-12-01 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,390★ | A 71 | Java | 2026-12-24 | Spring Framework |
| 10 | **rails/rails** | 59,207★ | B 62 | Ruby | 2026-12-24 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 24,083★ · 6d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **deepseek-ai/deepseek-harness** | 299,826★ · 134d | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **DietrichGebert/ponytail** | 219,295★ · 196d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | 101,580★ · 92d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-24 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **mattpocock/skills** | 356,917★ · 325d | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **Niko1221/Strata** | 68,806★ · 92d | C 37 | C++ | 2026-12-24 | Big AI models on any consumer hardware: one-click install for Windows  |
| 7 | **stablyai/orca** | 210,700★ · 283d | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **multica-ai/andrej-karpathy-skills** | 243,028★ · 332d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **ultraworkers/claw-code** | 194,114★ · 269d | B 65 | Rust | 2026-12-24 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 10 | **LewisOrton/tailremote** | 16,224★ · 23d | C 34 | C | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | +24,081★/7d · 爆发 1204050.00% | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **LewisOrton/tailremote** | +5,467★/7d · 爆发 50.82% | C 34 | C | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 3 | **gelenmedya/rustyfiles** | +6,064★/7d · 爆发 40.81% | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 4 | **Koimsurai/Arke** | +6,287★/7d · 爆发 31.63% | D 24 | Rust | 2026-12-24 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **twobirdsfly/Hentai-Park** | +5,205★/7d · 爆发 26.13% | C 38 | TypeScript | 2026-12-24 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **janestreet/agent_skills** | +3,268★/7d · 爆发 17.82% | D 22 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 7 | **ersinkoc/phonebox** | +2,929★/7d · 爆发 17.55% | C 40 | JavaScript | 2026-12-24 | Turn an old Android phone into a desk panel and touch control deck for |
| 8 | **magnitudedev/magnitude** | +3,639★/7d · 爆发 17.05% | C 33 | Rust | 2026-12-24 | Open source inference engine that spreads models across your GPU, RAM, |
| 9 | **libracoder/kiri** | +2,656★/7d · 爆发 16.31% | C 31 | Rust | 2026-12-24 | Small, fast containers on macOS, Windows and Linux, plus free public l |
| 10 | **wquguru/cicada** | +614★/7d · 爆发 14.43% | C 34 | Swift | 2026-12-21 | 知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。L |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | +24,081★ | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **stablyai/orca** | +18,602★ | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **Koimsurai/Arke** | +6,287★ | D 24 | Rust | 2026-12-24 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **gelenmedya/rustyfiles** | +6,064★ | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **mattpocock/skills** | +5,945★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **LewisOrton/tailremote** | +5,467★ | C 34 | C | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **deepseek-ai/deepseek-harness** | +5,299★ | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 8 | **twobirdsfly/Hentai-Park** | +5,205★ | C 38 | TypeScript | 2026-12-24 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 9 | **yetone/magpie** | +4,974★ | D 26 ⚠关注比异常 | Go | 2026-12-24 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 10 | **DietrichGebert/ponytail** | +4,875★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stablyai/orca** | 13340c/97p/15a (bot 3/100) ⚠截断 | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 2 | **future-agi/future-agi** | 13391c/100p/5a ⚠截断 | C 49 | Python | 2026-12-24 | Open-source, end-to-end platform for evaluating, observing, and improv |
| 3 | **pingdotgg/t3code** | 9780c/100p/42a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-24 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 5091c/100p/44a ⚠截断 | D 29 | Rust | 2026-12-24 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **l0ng-ai/openidea** | 4880c/100p/33a ⚠截断 | C 39 | TypeScript | 2026-12-24 | The IDE you know, rebuilt in Rust. IntelliJ IDEA–style keymap, tool wi |
| 6 | **yetone/magpie** | 5184c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-24 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 7 | **Niko1221/Strata** | 4281c/100p/53a ⚠截断 | C 37 | C++ | 2026-12-24 | Big AI models on any consumer hardware: one-click install for Windows  |
| 8 | **openbot-hub/openbot** | 3874c/99p/5a (bot 1/100) ⚠截断 | C 36 | TypeScript | 2026-12-24 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |
| 9 | **bilawalsidhu/gods-eye-view** | 3880c/100p/18a ⚠截断 | C 46 | JavaScript | 2026-12-24 | God's Eye View: a spy satellite simulator in your browser, except the  |
| 10 | **milind-soni/OpenMausBot** | 3461c/98p/27a (bot 2/100) ⚠截断 | C 38 | TypeScript | 2026-12-24 | Open-source Grok Bot alternative with a virtual machine that bots can  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 356,917★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 299,826★ | C 35 | TypeScript | 2026-12-23 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 243,028★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **DietrichGebert/ponytail** | 219,295★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **stablyai/orca** | 210,700★ | D 29 ⚠关注比异常 | TypeScript | 2026-12-24 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **ultraworkers/claw-code** | 194,114★ | B 65 | Rust | 2026-12-24 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 145,799★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 145,676★ | C 48 | TypeScript | 2026-12-24 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 135,214★ | C 43 | Python | 2026-12-24 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 133,267★ | D 25 | JavaScript | 2026-12-24 | Agent skills that give coding agents taste: art direction, reference i |