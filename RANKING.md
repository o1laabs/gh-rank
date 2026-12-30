# GitHub 热度项目排行榜

> 生成时间 **2026-12-31 07:42** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 47,733★ · 16d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **the-shop/mitnc** | 其他（未归类） | 26,347★ · 12d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 302,982★ · 140d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **morluto/rea** | MCP 服务 | 517,146★ · 261d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 5 | **DeadInternetStudios/wet-pixels** | 游戏引擎 | 1,758★ · 1d | D 29 | Python | 2026-12-30 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 6 | **anomalyco/blood** | 其他（未归类） | 28,694★ · 19d | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 7 | **wrong-nebula/sculta** | MCP 服务 | 42,491★ · 29d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 8 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 85,992★ · 67d | D 15 ⚠关注比异常 | Dart | 2026-12-30 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 9 | **DietrichGebert/ponytail** | 其他（未归类） | 222,657★ · 202d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 10 | **mattpocock/skills** | 其他（未归类） | 362,345★ · 331d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | 其他（未归类） | +12,984★/7d · 爆发 82.65% | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 2 | **the-shop/mitnc** | 其他（未归类） | +10,477★/7d · 爆发 66.02% | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **RinDig/icm-architect** | 其他（未归类） | +5,245★/7d · 爆发 47.48% | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |
| 4 | **LewisOrton/tailremote** | 其他（未归类） | +6,346★/7d · 爆发 44.84% | C 36 ⚠关注比异常 | C | 2026-12-30 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 5 | **Koimsurai/Arke** | 其他（未归类） | +6,843★/7d · 爆发 26.44% | D 24 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **libracoder/kiri** | 其他（未归类） | +4,089★/7d · 爆发 26.00% | C 31 | Rust | 2026-12-30 | A drop-in Rust container runtime and free Docker Desktop alternative,  |
| 7 | **mrnote-ai/MRNote** | 其他（未归类） | +755★/7d · 爆发 18.06% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 8 | **Clash-Projects/LastWave-Desktop** | 其他（未归类） | +693★/7d · 爆发 16.47% | D 24 | Rust | 2026-12-30 | YouTube Client built with Rust & Tauri - infinite customization via co |
| 9 | **SoMarkAI/OXR** | 其他（未归类） | +640★/7d · 爆发 15.42% | D 8 ⚠新仓无发版 | Python | 2026-11-06 | An open-source document parsing model with SOTA accuracy and speed, us |
| 10 | **ersinkoc/phonebox** | 其他（未归类） | +2,475★/7d · 爆发 13.18% | C 40 | JavaScript | 2026-12-30 | Turn an old Android phone into a desk panel and touch control deck for |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | 其他（未归类） | +12,984★ | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 2 | **the-shop/mitnc** | 其他（未归类） | +10,477★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **mattpocock/skills** | 其他（未归类） | +9,151★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | +7,307★ | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-30 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **Koimsurai/Arke** | 其他（未归类） | +6,843★ | D 24 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **LewisOrton/tailremote** | 其他（未归类） | +6,346★ | C 36 ⚠关注比异常 | C | 2026-12-30 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **DietrichGebert/ponytail** | 其他（未归类） | +6,240★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **RinDig/icm-architect** | 其他（未归类） | +5,245★ | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |
| 9 | **stablyai/orca** | 其他（未归类） | +5,086★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 10 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | +4,669★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 22043c/100p/8a ⚠截断 | C 39 | JavaScript | 2026-12-30 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 18948c/100p/20a ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9571c/100p/48a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-30 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | 8385c/100p/45a ⚠截断 | D 29 | Rust | 2026-12-30 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 其他（未归类） | 6787c/100p/8a ⚠截断 | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 6 | **badlogic/pi-mono** | 编码智能体 | 6686c/100p/38a ⚠截断 | C 45 | TypeScript | 2026-12-30 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 7 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 6519c/100p/13a ⚠截断 | C 46 | Rust | 2026-12-30 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 8 | **anomalyco/opencode** | 编码智能体 | 5900c/70p/32a (bot 30/100) ⚠截断 | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 5380c/100p/9a ⚠截断 | C 39 | TypeScript | 2026-12-30 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **yetone/magpie** | 其他（未归类） | 5285c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-30 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 362,345★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 302,982★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 244,132★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 237,997★ | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 5 | **stablyai/orca** | 其他（未归类） | 225,819★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **DietrichGebert/ponytail** | 其他（未归类） | 222,657★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,025★ | B 65 | Rust | 2026-12-30 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 191,973★ | C 37 | Go | 2026-12-30 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,832★ | B 63 | Python | 2026-12-30 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,537★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 100 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,733★ · 16d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 85,992★ · 67d | D 15 ⚠关注比异常 | Dart | 2026-12-30 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,950★ · 17d | C 45 | JavaScript | 2026-12-30 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 131,230★ · 310d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 15,416★ · 44d | D 28 | Python | 2026-12-30 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 91,784★ · 271d | B 50 | JavaScript | 2026-12-30 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,026★ · 342d | C 39 | Python | 2026-12-30 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,103★ · 355d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,363★ · 63d | B 59 | Kotlin | 2026-12-29 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 44,992★ · 274d | C 45 | Python | 2026-12-30 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,537★/7d · 爆发 1.94% | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 2 | **Codium-ai/pr-agent** | +285★/7d · 爆发 1.67% | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 3 | **badlogic/pi-mono** | +1,582★/7d · 爆发 1.22% | C 45 | TypeScript | 2026-12-30 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 4 | **anthropics/claude-code** | +997★/7d · 爆发 0.62% | C 48 | TypeScript | 2026-12-30 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **openai/codex** | +793★/7d · 爆发 0.57% | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 6 | **block/goose** | +316★/7d · 爆发 0.54% | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 7 | **All-Hands-AI/OpenHands** | +514★/7d · 爆发 0.53% | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 8 | **oraios/serena** | +168★/7d · 爆发 0.52% | D 24 | Python | 2026-12-28 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 9 | **google-gemini/gemini-cli** | +532★/7d · 爆发 0.48% | C 46 | TypeScript | 2026-12-30 | An open-source AI agent that brings the power of Gemini directly into  |
| 10 | **charmbracelet/crush** | +133★/7d · 爆发 0.45% | C 34 | Go | 2026-12-30 | Glamourous agentic coding for all 💘 |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +4,537★ | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 2 | **badlogic/pi-mono** | +1,582★ | C 45 | TypeScript | 2026-12-30 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **anthropics/claude-code** | +997★ | C 48 | TypeScript | 2026-12-30 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 4 | **openai/codex** | +793★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 5 | **google-gemini/gemini-cli** | +532★ | C 46 | TypeScript | 2026-12-30 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **All-Hands-AI/OpenHands** | +514★ | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 7 | **zed-industries/zed** | +366★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 8 | **block/goose** | +316★ | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **Codium-ai/pr-agent** | +285★ | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 10 | **cline/cline** | +200★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 6686c/100p/38a ⚠截断 | C 45 | TypeScript | 2026-12-30 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 5900c/70p/32a (bot 30/100) ⚠截断 | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 3 | **openai/codex** | 1432c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 498c/100p/21a ⚠截断 | C 34 | Go | 2026-12-30 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 257c/99p/73a (bot 1/100) ⚠截断 | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 358c/68p/30a (bot 32/100) ⚠截断 | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 43c/90p/62a (bot 10/100) ⚠截断 | C 46 | TypeScript | 2026-12-30 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 107c/87p/57a (bot 13/100) ⚠截断 | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 22c/97p/67a (bot 3/100) ⚠截断 | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 17c/91p/63a (bot 9/100) ⚠截断 | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 237,997★ | C 46 | Rust | 2026-12-30 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 161,020★ | C 48 | TypeScript | 2026-12-30 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,736★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 130,725★ | C 45 | TypeScript | 2026-12-30 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,446★ | C 46 | TypeScript | 2026-12-30 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,910★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,727★ | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,457★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,407★ | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,654★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,734★ · 16d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 85,994★ · 67d | D 15 ⚠关注比异常 | Dart | 2026-12-30 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,950★ · 17d | C 45 | JavaScript | 2026-12-30 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 131,231★ · 310d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 8,151★ · 21d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2026-12-30 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 91,784★ · 271d | B 50 | JavaScript | 2026-12-30 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,026★ · 342d | C 39 | Python | 2026-12-30 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,103★ · 355d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,363★ · 63d | B 59 | Kotlin | 2026-12-29 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 44,992★ · 274d | C 45 | Python | 2026-12-30 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | +334★/7d · 爆发 1.11% | C 41 | TypeScript | 2026-12-30 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **ag2ai/ag2** | +47★/7d · 爆发 0.92% | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 3 | **pydantic/pydantic-ai** | +133★/7d · 爆发 0.61% | C 46 | Python | 2026-12-30 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 4 | **openai/openai-agents-python** | +164★/7d · 爆发 0.52% | B 52 | Python | 2026-12-30 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **VoltAgent/voltagent** | +42★/7d · 爆发 0.37% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 6 | **crewAIInc/crewAI** | +218★/7d · 爆发 0.35% | C 46 | Python | 2026-12-30 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | +142★/7d · 爆发 0.33% | C 42 | Python | 2026-12-30 | The proactive agent platform |
| 8 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 9 | **microsoft/JARVIS** | +47★/7d · 爆发 0.18% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **FoundationAgents/MetaGPT** | +125★/7d · 爆发 0.17% | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | +334★ | C 41 | TypeScript | 2026-12-30 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 3 | **crewAIInc/crewAI** | +218★ | C 46 | Python | 2026-12-30 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **openai/openai-agents-python** | +164★ | B 52 | Python | 2026-12-30 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **Significant-Gravitas/AutoGPT** | +160★ | B 63 | Python | 2026-12-30 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 6 | **agno-agi/agno** | +142★ | C 42 | Python | 2026-12-30 | The proactive agent platform |
| 7 | **pydantic/pydantic-ai** | +133★ | C 46 | Python | 2026-12-30 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 8 | **FoundationAgents/MetaGPT** | +125★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 9 | **microsoft/JARVIS** | +47★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **ag2ai/ag2** | +47★ | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2118c/90p/25a (bot 10/100) ⚠截断 | C 46 | Python | 2026-12-30 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1622c/94p/9a (bot 6/100) ⚠截断 | C 41 | TypeScript | 2026-12-30 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 799c/94p/15a (bot 6/100) ⚠截断 | B 63 | Python | 2026-12-30 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 429c/89p/4a (bot 11/100) ⚠截断 | B 52 | Python | 2026-12-30 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 162c/91p/58a (bot 9/100) ⚠截断 | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 6 | **crewAIInc/crewAI** | 195c/99p/43a (bot 1/100) ⚠截断 | C 46 | Python | 2026-12-30 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | 174c/100p/42a ⚠截断 | C 42 | Python | 2026-12-30 | The proactive agent platform |
| 8 | **ag2ai/ag2** | 94c/96p/46a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/59p/46a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/46p/29a | C 30 | Python | 2026-12-30 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,832★ | B 63 | Python | 2026-12-30 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,371★ | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,894★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,417★ | C 46 | Python | 2026-12-30 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,658★ | C 42 | Python | 2026-12-30 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,694★ | B 52 | Python | 2026-12-30 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,435★ | C 41 | TypeScript | 2026-12-30 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,023★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,371★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 22,021★ | C 46 | Python | 2026-12-30 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 124 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,736★ · 16d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 517,146★ · 261d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 42,491★ · 29d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 332,234★ · 347d | C 36 | JavaScript | 2026-12-30 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 59,717★ · 84d | B 60 | Go | 2026-12-30 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 167,157★ · 272d | C 33 | Python | 2026-12-30 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **Panniantong/Agent-Reach** | 131,231★ · 310d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 8 | **erkamyaman/rust-anything** | 18,888★ · 45d | C 39 | Rust | 2026-12-30 | Rewrite your app in Rust, piece by piece, checked against the original |
| 9 | **gary23w/f-ck_data_brokers** | 14,628★ · 35d | D 25 ⚠新仓无发版 | Python | 2026-12-30 | f*ck_data_brokers.py is a free, open-source Python script that sends o |
| 10 | **paperclipai/paperclip** | 125,709★ · 304d | C 38 | TypeScript | 2026-12-30 | The open-source app everyone uses to manage agents at work |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **googleapis/genai-toolbox** | +922★/7d · 爆发 5.60% | C 38 | Go | 2026-12-30 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 2 | **GLips/Figma-Context-MCP** | +167★/7d · 爆发 1.02% | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 3 | **modelcontextprotocol/inspector** | +114★/7d · 爆发 0.99% | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 4 | **upstash/context7** | +616★/7d · 爆发 0.93% | C 33 | TypeScript | 2026-12-30 | Context7 Platform -- Up-to-date docs for AI agents |
| 5 | **microsoft/playwright-mcp** | +324★/7d · 爆发 0.78% | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 6 | **anthropics/anthropic-quickstarts** | +167★/7d · 爆发 0.73% | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 7 | **modelcontextprotocol/servers** | +650★/7d · 爆发 0.70% | C 46 | TypeScript | 2026-12-30 | Model Context Protocol Reference Servers |
| 8 | **tavily-ai/tavily-mcp** | +17★/7d · 爆发 0.67% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 9 | **activepieces/activepieces** | +134★/7d · 爆发 0.51% | C 47 | TypeScript | 2026-12-30 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 10 | **PrefectHQ/fastmcp** | +139★/7d · 爆发 0.48% | C 40 | Python | 2026-12-30 | 🚀 The fast, Pythonic way to build MCP servers and clients. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **googleapis/genai-toolbox** | +922★ | C 38 | Go | 2026-12-30 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 2 | **modelcontextprotocol/servers** | +650★ | C 46 | TypeScript | 2026-12-30 | Model Context Protocol Reference Servers |
| 3 | **upstash/context7** | +616★ | C 33 | TypeScript | 2026-12-30 | Context7 Platform -- Up-to-date docs for AI agents |
| 4 | **microsoft/playwright-mcp** | +324★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 5 | **GLips/Figma-Context-MCP** | +167★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 6 | **anthropics/anthropic-quickstarts** | +167★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 7 | **github/github-mcp-server** | +157★ | C 43 | Go | 2026-12-30 | GitHub's official MCP Server |
| 8 | **PrefectHQ/fastmcp** | +139★ | C 40 | Python | 2026-12-30 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 9 | **activepieces/activepieces** | +134★ | C 47 | TypeScript | 2026-12-30 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 10 | **modelcontextprotocol/inspector** | +114★ | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 809c/100p/28a ⚠截断 | C 40 | Python | 2026-12-30 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/inspector** | 557c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 3 | **modelcontextprotocol/servers** | 525c/93p/1a (bot 7/100) ⚠截断 | C 46 | TypeScript | 2026-12-30 | Model Context Protocol Reference Servers |
| 4 | **activepieces/activepieces** | 477c/97p/21a (bot 3/100) ⚠截断 | C 47 | TypeScript | 2026-12-30 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 5 | **upstash/context7** | 154c/86p/18a (bot 14/100) ⚠截断 | C 33 | TypeScript | 2026-12-30 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 210c/96p/33a (bot 4/100) ⚠截断 | C 38 | Go | 2026-12-30 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **awslabs/mcp** | 54c/99p/65a (bot 1/100) ⚠截断 | B 52 | Python | 2026-12-30 | Open source MCP Servers for AWS |
| 8 | **mcp-use/mcp-use** | 20c/88p/31a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 9 | **github/github-mcp-server** | 54c/95p/43a (bot 5/100) ⚠截断 | C 43 | Go | 2026-12-30 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 54c/68p/36a (bot 23/91) | C 42 | TypeScript | 2026-12-30 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,318★ | C 46 | TypeScript | 2026-12-30 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 67,180★ | C 33 | TypeScript | 2026-12-30 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,693★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,655★ | C 43 | Go | 2026-12-30 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,183★ | C 40 | Python | 2026-12-30 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,398★ | C 47 | TypeScript | 2026-12-30 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,900★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,391★ | C 38 | Go | 2026-12-30 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,518★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,595★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 69 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 167,158★ · 272d | C 33 | Python | 2026-12-30 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,823★ · 358d | D 30 | Python | 2026-12-30 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 41,355★ · 244d | C 36 | Python | 2026-12-28 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 28,079★ · 184d | D 29 | Rust | 2026-12-30 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **KrisWuli006/k-graph-saas** | 1,947★ · 21d | D 7 | Python | 2026-12-26 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 6 | **mirabase/mirabase** | 2,142★ · 24d | D 26 | TypeScript | 2026-12-30 | Open-source memory and context system for AI agents: files in, context |
| 7 | **gogoymh/ontology-anything** | 1,981★ · 25d | C 40 | Rust | 2026-12-28 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 8 | **ConardLi/garden-skills** | 17,295★ · 254d | C 33 | JavaScript | 2026-12-13 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 9 | **Hemantdong9179/weaviate** | 579★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Weaviate is an open-source vector database for semantic and hybrid sea |
| 10 | **pixeldev52/redis-vector** | 578★ · 9d | D 0 ⚠新仓无发版 | Rust | 2026-12-29 | Indexes and queries vector embeddings alongside JSON and hash data dir |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **infiniflow/ragflow** | +606★/7d · 爆发 0.63% | C 41 | Go | 2026-12-30 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 2 | **OSU-NLP-Group/HippoRAG** | +20★/7d · 爆发 0.48% | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 3 | **langgenius/dify** | +561★/7d · 爆发 0.34% | C 50 | Python | 2026-12-30 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 4 | **Mintplex-Labs/anything-llm** | +222★/7d · 爆发 0.32% | C 35 | JavaScript | 2026-12-30 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | +111★/7d · 爆发 0.21% | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 7 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **infiniflow/ragflow** | +606★ | C 41 | Go | 2026-12-30 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 2 | **langgenius/dify** | +561★ | C 50 | Python | 2026-12-30 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 3 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 4 | **Mintplex-Labs/anything-llm** | +222★ | C 35 | JavaScript | 2026-12-30 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | +111★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 7 | **OSU-NLP-Group/HippoRAG** | +20★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 8 | **HKUDS/RAG-Anything** | +0★ | D 29 | Python | 2026-12-30 | "RAG-Anything: All-in-One RAG Framework" |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1212c/99p/42a (bot 1/100) ⚠截断 | C 50 | Python | 2026-12-30 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 922c/100p/54a ⚠截断 | C 41 | Go | 2026-12-30 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 162c/91p/58a (bot 9/100) ⚠截断 | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 253c/90p/67a (bot 10/100) ⚠截断 | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 208c/100p/45a ⚠截断 | C 35 | JavaScript | 2026-12-30 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **HKUDS/RAG-Anything** | 181c/100p/39a ⚠截断 | D 29 | Python | 2026-12-30 | "RAG-Anything: All-in-One RAG Framework" |
| 7 | **run-llama/llama_index** | 43c/97p/77a (bot 3/100) ⚠截断 | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 8 | **gomate-community/TrustRAG** | 13c/6p/6a | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 164,001★ | C 50 | Python | 2026-12-30 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,371★ | B 51 | Python | 2026-12-30 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 97,185★ | C 41 | Go | 2026-12-30 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,808★ | C 35 | JavaScript | 2026-12-30 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,416★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,352★ | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,895★ | D 29 | Python | 2026-12-30 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,212★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,288★ | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 79 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Covex-Code/covex-neuron** | 3,421★ · 26d | C 48 ⚠新仓无发版 | Python | 2026-12-30 | Performance-engineered production LLM inference engine and NKI kernel  |
| 2 | **jesdga95/basalt** | 11,221★ · 86d | C 49 | C++ | 2026-12-30 | Local inference engine optimized for NVIDIA Blackwell |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,796★ · 152d | C 34 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **oy-ai/konyok** | 812★ · 9d | D 17 | Rust | 2026-12-30 | Local LLM inference engine in Rust for Macs with Apple silicon. More t |
| 5 | **bojieli/ai-infra-book** | 9,148★ · 131d | C 32 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **ZackO2o/WenFeng** | 571★ · 9d | B 56 | Rust | 2026-12-30 | Zero-dependency Rust + CUDA engine for running 552B DeepSeek-V4.1-Flas |
| 7 | **mw00/project-maya** | 4,605★ · 86d | C 45 | C++ | 2026-12-30 | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA |
| 8 | **incoai/splash** | 5,391★ · 104d | C 37 | C++ | 2026-12-28 | A local inference engine for Apple silicon, built around the model. |
| 9 | **sfumato-ai/seppia** | 1,330★ · 29d | C 41 | C++ | 2026-12-30 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 10 | **drumih/turbo-fieldfare** | 7,515★ · 167d | D 24 | Swift | 2026-12-27 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ggml-org/llama.cpp** | +812★/7d · 爆发 0.58% | B 55 | C++ | 2026-12-30 | LLM inference in C/C++ |
| 2 | **sgl-project/sglang** | +225★/7d · 爆发 0.56% | B 59 | Python | 2026-12-30 | SGLang is a high-performance serving framework for large language mode |
| 3 | **ollama/ollama** | +978★/7d · 爆发 0.51% | C 37 | Go | 2026-12-30 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 4 | **vllm-project/vllm** | +478★/7d · 爆发 0.48% | B 58 | Python | 2026-12-30 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **EricLBuehler/mistral.rs** | +38★/7d · 爆发 0.48% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 6 | **open-webui/open-webui** | +625★/7d · 爆发 0.39% | C 48 | Svelte | 2026-12-30 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 7 | **Mozilla-Ocho/llamafile** | +69★/7d · 爆发 0.26% | D 22 | C++ | 2026-12-30 | Distribute and run LLMs with a single file. |
| 8 | **kvcache-ai/ktransformers** | +50★/7d · 爆发 0.25% | D 24 | Python | 2026-12-30 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 9 | **mudler/LocalAI** | +117★/7d · 爆发 0.23% | C 38 | Go | 2026-12-30 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 10 | **mlc-ai/web-llm** | +24★/7d · 爆发 0.12% | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | +978★ | C 37 | Go | 2026-12-30 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **ggml-org/llama.cpp** | +812★ | B 55 | C++ | 2026-12-30 | LLM inference in C/C++ |
| 3 | **open-webui/open-webui** | +625★ | C 48 | Svelte | 2026-12-30 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **vllm-project/vllm** | +478★ | B 58 | Python | 2026-12-30 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **sgl-project/sglang** | +225★ | B 59 | Python | 2026-12-30 | SGLang is a high-performance serving framework for large language mode |
| 6 | **mudler/LocalAI** | +117★ | C 38 | Go | 2026-12-30 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **Mozilla-Ocho/llamafile** | +69★ | D 22 | C++ | 2026-12-30 | Distribute and run LLMs with a single file. |
| 8 | **kvcache-ai/ktransformers** | +50★ | D 24 | Python | 2026-12-30 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 9 | **EricLBuehler/mistral.rs** | +38★ | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 10 | **lm-sys/FastChat** | +32★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2872c/100p/60a ⚠截断 | B 59 | Python | 2026-12-30 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2297c/100p/69a ⚠截断 | B 58 | Python | 2026-12-30 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 2215c/85p/17a (bot 15/100) ⚠截断 | C 38 | Go | 2026-12-30 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 957c/100p/81a ⚠截断 | B 55 | C++ | 2026-12-30 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 979c/100p/10a ⚠截断 | C 48 | Svelte | 2026-12-30 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 281c/99p/48a (bot 1/100) ⚠截断 | C 37 | Go | 2026-12-30 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 24c/86p/33a (bot 1/87) | D 24 | Python | 2026-12-30 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **jmorganca/ollama-js** | 6c/41p/20a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 9 | **EricLBuehler/mistral.rs** | 1c/40p/21a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 10 | **mlc-ai/web-llm** | 6c/32p/26a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 191,973★ | C 37 | Go | 2026-12-30 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,535★ | C 48 | Svelte | 2026-12-30 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 141,338★ | B 55 | C++ | 2026-12-30 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,915★ | B 58 | Python | 2026-12-30 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,333★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,246★ | C 38 | Go | 2026-12-30 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,776★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,338★ | B 59 | Python | 2026-12-30 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,550★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 27,021★ | D 22 | C++ | 2026-12-30 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 126 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 98,425★ · 291d | C 32 | TypeScript | 2026-12-27 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,208★ · 270d | C 34 | Python | 2026-12-30 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 28,079★ · 184d | D 29 | Rust | 2026-12-30 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,534★ · 51d | C 33 | TypeScript | 2026-12-30 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **TencentCloud/TencentDB-Agent-Memory** | 31,755★ · 268d | D 24 | TypeScript | 2026-12-30 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 6 | **rohitg00/agentmemory** | 31,203★ · 309d | C 36 | TypeScript | 2026-12-30 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 7 | **mirabase/mirabase** | 2,142★ · 24d | D 26 | TypeScript | 2026-12-30 | Open-source memory and context system for AI agents: files in, context |
| 8 | **TencentCloud/Octop** | 14,127★ · 176d | C 42 | Python | 2026-12-30 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 9 | **deeplethe/utopia** | 8,145★ · 146d | C 46 | Rust | 2026-12-30 | World's first open-source enterprise world model. |
| 10 | **StarTrail-org/PixelRAG** | 11,481★ · 216d | D 25 | Python | 2026-12-26 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginnin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langmem** | +18★/7d · 爆发 0.99% | D 22 | Python | 2026-12-14 |  |
| 2 | **memvid/memvid** | +121★/7d · 爆发 0.69% | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 3 | **mem0ai/mem0** | +309★/7d · 爆发 0.44% | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 4 | **letta-ai/letta** | +98★/7d · 爆发 0.38% | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 5 | **run-llama/llama_index** | +111★/7d · 爆发 0.21% | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 7 | **pingcap/tidb** | +16★/7d · 爆发 0.04% | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +309★ | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **memvid/memvid** | +121★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 3 | **run-llama/llama_index** | +111★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 4 | **letta-ai/letta** | +98★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 5 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 6 | **langchain-ai/langmem** | +18★ | D 22 | Python | 2026-12-14 |  |
| 7 | **pingcap/tidb** | +16★ | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 253c/90p/67a (bot 10/100) ⚠截断 | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 2 | **pingcap/tidb** | 260c/70p/24a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 3 | **run-llama/llama_index** | 43c/97p/77a (bot 3/100) ⚠截断 | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 4 | **mem0ai/mem0** | 3c/100p/46a ⚠截断 | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/14p/13a (bot 1/15) | D 22 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/4p/3a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **getzep/zep-python** | 0c/1p/1a | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |
| 8 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,187★ | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,416★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,900★ | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,352★ | C 43 | Python | 2026-12-30 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,877★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 17,582★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,837★ | D 22 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 85 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 28,079★ · 184d | D 29 | Rust | 2026-12-30 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **TencentCloud/TencentDB-Agent-Memory** | 31,755★ · 268d | D 24 | TypeScript | 2026-12-30 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 3 | **KrisWuli006/k-graph-saas** | 1,947★ · 21d | D 7 | Python | 2026-12-26 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 4 | **ARahim3/DigUp** | 7,230★ · 84d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **DeployNet552/privategpt** | 583★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | PrivateGPT is a local question-answering tool that lets you chat with  |
| 6 | **pixeldev52/redis-vector** | 579★ · 9d | D 0 ⚠新仓无发版 | Rust | 2026-12-29 | Indexes and queries vector embeddings alongside JSON and hash data dir |
| 7 | **Hemantdong9179/weaviate** | 579★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Weaviate is an open-source vector database for semantic and hybrid sea |
| 8 | **chroy66/pgvector** | 578★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Open-source vector similarity search for Postgres, from the pgvector p |
| 9 | **nodeloud87/marqo** | 578★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Marqo; open-source tensor search engine for vector and multimodal retr |
| 10 | **AbhishekLabs6585/supabase-vector** | 568★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Supabase Vector; vector database toolkit for embedding storage and sim |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **chroma-core/chroma** | +102★/7d · 爆发 0.34% | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 2 | **qdrant/qdrant** | +82★/7d · 爆发 0.23% | C 33 | Rust | 2026-12-30 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 3 | **pgvector/pgvector** | +53★/7d · 爆发 0.22% | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 4 | **weaviate/weaviate** | +35★/7d · 爆发 0.21% | C 35 | Go | 2026-12-30 | Weaviate is an open-source vector database that stores both objects an |
| 5 | **opensearch-project/OpenSearch** | +24★/7d · 爆发 0.17% | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 6 | **milvus-io/milvus** | +50★/7d · 爆发 0.11% | C 35 | Go | 2026-12-30 | Milvus is a high-performance, cloud-native vector database built for s |
| 7 | **pingcap/tidb** | +16★/7d · 爆发 0.04% | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 8 | **elastic/elasticsearch** | +28★/7d · 爆发 0.04% | B 69 | Java | 2026-12-30 | Free and Open Source, Distributed, RESTful Search Engine |
| 9 | **redis/redis** | +25★/7d · 爆发 0.03% | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **chroma-core/chroma** | +102★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 2 | **qdrant/qdrant** | +82★ | C 33 | Rust | 2026-12-30 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 3 | **pgvector/pgvector** | +53★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 4 | **milvus-io/milvus** | +50★ | C 35 | Go | 2026-12-30 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **weaviate/weaviate** | +35★ | C 35 | Go | 2026-12-30 | Weaviate is an open-source vector database that stores both objects an |
| 6 | **elastic/elasticsearch** | +28★ | B 69 | Java | 2026-12-30 | Free and Open Source, Distributed, RESTful Search Engine |
| 7 | **redis/redis** | +25★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 8 | **opensearch-project/OpenSearch** | +24★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 9 | **pingcap/tidb** | +16★ | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 10 | **mongodb/mongo** | +11★ | C 46 | C++ | 2026-12-30 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1691c/95p/31a (bot 5/100) ⚠截断 | B 69 | Java | 2026-12-30 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1087c/99p/11a (bot 1/100) ⚠截断 | C 35 | Go | 2026-12-30 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 966c/14p/8a | C 46 | C++ | 2026-12-30 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 497c/97p/38a (bot 3/100) ⚠截断 | C 35 | Go | 2026-12-30 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 408c/98p/46a (bot 2/100) ⚠截断 | C 33 | Rust | 2026-12-30 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **redis/redis** | 51c/100p/60a ⚠截断 | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 7 | **opensearch-project/OpenSearch** | 133c/96p/48a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | 260c/70p/24a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **chroma-core/chroma** | 0c/100p/73a ⚠截断 | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 108c/12p/9a | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,688★ | B 69 | Java | 2026-12-30 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,203★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,971★ | C 35 | Go | 2026-12-30 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,900★ | C 40 | Go | 2026-12-30 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,241★ | C 33 | Rust | 2026-12-30 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,982★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,851★ | C 46 | C++ | 2026-12-30 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,158★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,023★ | C 35 | Go | 2026-12-30 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,205★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 101 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,125★ · 2d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **OpenMontageInc/OpenMontage** | 92,084★ · 277d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 3 | **PopostAI/popost** | 13,659★ · 42d | D 9 | TypeScript | 2026-12-30 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 4 | **op7418/guizang-ppt-skill** | 31,904★ · 252d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 5 | **sfumato-ai/tela** | 3,453★ · 32d | C 39 | C++ | 2026-12-30 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 6 | **lukaizj/prompt-gallery** | 569★ · 7d | C 44 | JavaScript | 2026-12-30 | 27,036 AI image prompts with real previews across 14 categories & 100  |
| 7 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,132★ · 79d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 8 | **HBAI-Ltd/Toonflow-app** | 25,908★ · 336d | C 47 | TypeScript | 2026-12-30 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 9 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,488★ · 257d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 10 | **nataliealvarez/peft-lib** | 587★ · 9d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Peft Lib is a Python library that adapts large pretrained models to ne |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +694★/7d · 爆发 0.45% | C 35 | Python | 2026-12-30 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | +49★/7d · 爆发 0.17% | C 41 | Python | 2026-12-30 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **lllyasviel/stable-diffusion-webui-forge** | +18★/7d · 爆发 0.14% | D 24 | Python | 2025-07-31 |  |
| 4 | **lllyasviel/Fooocus** | +69★/7d · 爆发 0.13% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | +44★/7d · 爆发 0.13% | C 49 | Python | 2026-12-30 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **black-forest-labs/flux** | +18★/7d · 爆发 0.07% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 7 | **AUTOMATIC1111/stable-diffusion-webui** | +101★/7d · 爆发 0.06% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 8 | **lllyasviel/ControlNet** | +17★/7d · 爆发 0.05% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 9 | **CompVis/stable-diffusion** | +28★/7d · 爆发 0.04% | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +694★ | C 35 | Python | 2026-12-30 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +101★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **lllyasviel/Fooocus** | +69★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 4 | **invoke-ai/InvokeAI** | +49★ | C 41 | Python | 2026-12-30 | Invoke is a leading creative engine that uses image and video generati |
| 5 | **huggingface/diffusers** | +44★ | C 49 | Python | 2026-12-30 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **CompVis/stable-diffusion** | +28★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | +18★ | D 24 | Python | 2025-07-31 |  |
| 8 | **black-forest-labs/flux** | +18★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **lllyasviel/ControlNet** | +17★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **Stability-AI/generative-models** | +11★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 194c/100p/57a ⚠截断 | C 35 | Python | 2026-12-30 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 149c/100p/37a ⚠截断 | C 41 | Python | 2026-12-30 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 63c/98p/52a (bot 2/100) ⚠截断 | C 49 | Python | 2026-12-30 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 71c/14p/11a | D 29 | C# | 2026-12-30 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/7p/5a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/4p/3a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **black-forest-labs/flux** | 0c/2p/2a | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **lllyasviel/ControlNet** | 0c/2p/2a | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 10 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,537★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 153,991★ | C 35 | Python | 2026-12-30 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,631★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,183★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,214★ | C 49 | Python | 2026-12-30 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,224★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,533★ | C 41 | Python | 2026-12-30 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,386★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,116★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,223★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,125★ · 2d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **heygen-com/hyperframes** | 117,043★ · 296d | C 39 | TypeScript | 2026-12-30 | Open-source AI video editor: edit your footage, create and remake any  |
| 3 | **JuneYaooo/rea-video** | 23,085★ · 63d | C 34 ⚠新仓无发版 | Python | 2026-12-30 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 4 | **OpenMontageInc/OpenMontage** | 92,084★ · 277d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 5 | **PopostAI/popost** | 13,659★ · 42d | D 9 | TypeScript | 2026-12-30 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **doorlessai/explainer-video** | 7,999★ · 25d | C 41 ⚠新仓无发版 | HTML | 2026-12-29 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 7 | **hypit-ai/hypit** | 33,883★ · 155d | C 32 | TypeScript | 2026-12-30 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 8 | **Vincentwei1021/video-shotcraft** | 30,009★ · 165d | D 29 ⚠关注比异常 | TypeScript | 2026-12-29 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **nexu-io/opentv** | 2,925★ · 17d | B 53 | TypeScript | 2026-12-30 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 10 | **latent-spaces/brag** | 25,304★ · 198d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +48★/7d · 爆发 0.38% | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +63★/7d · 爆发 0.35% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +29★/7d · 爆发 0.22% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +20★/7d · 爆发 0.07% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Wan-Video/Wan2.1** | +63★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 2 | **NVIDIA/Cosmos** | +48★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 3 | **zai-org/CogVideo** | +29★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +20★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 5 | **Stability-AI/generative-models** | +11★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **aigc-apps/VideoX-Fun** | +6★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |
| 7 | **AILab-CVC/VideoCrafter** | +4★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **PKU-YuanGroup/Open-Sora-Plan** | +3★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 28c/73p/21a | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/5p/3a | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |
| 3 | **Wan-Video/Wan2.1** | 0c/3p/3a | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 0c/2p/2a | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **Stability-AI/generative-models** | 0c/1p/1a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **hpcaitech/Open-Sora** | 0c/0p/0a | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | 0c/0p/0a | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | 0c/0p/0a | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **hpcaitech/Open-Sora** | 30,018★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,386★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,865★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,446★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,747★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,213★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,123★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,376★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 46 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **clipy-recorder/video-to-markdown** | 1,214★ · 25d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 2 | **repowise-dev/repowise** | 8,722★ · 283d | C 46 | Python | 2026-12-30 | More than a code graph - an open source index that joins your code to  |
| 3 | **nirholas/fresh-start** | 6,211★ · 275d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 4 | **zuhairhalawa/ReadmeProof** | 1,094★ · 65d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-30 | Check whether README instructions actually work: offline static checks |
| 5 | **tanzhiping01/CarMode** | 539★ · 33d | D 7 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 6 | **oh-my-mermaid/oh-my-mermaid** | 3,557★ · 284d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 7 | **oil-oil/beautify-github-readme** | 2,133★ · 171d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **westpoint-io/mimik** | 2,981★ · 286d | C 39 | TypeScript | 2026-12-30 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 9 | **brunnojob/reporelief** | 496★ · 55d | D 24 | JavaScript | 2026-12-30 | Turn repository maintenance into an actionable plan. Local-first CLI + |
| 10 | **agent0ai/dox** | 1,566★ · 213d | C 38 | - | 2026-09-01 | Self-documenting AGENTS.md |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +40★/7d · 爆发 0.29% | C 34 ⚠关注比异常 | TypeScript | 2026-12-30 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +23★/7d · 爆发 0.12% | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 3 | **11ty/eleventy** | +23★/7d · 爆发 0.11% | D 26 ⚠高星低采用 | JavaScript | 2026-12-30 | A simpler site generator. Transforms a directory of templates (of vary |
| 4 | **facebook/docusaurus** | +68★/7d · 爆发 0.10% | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 5 | **getzola/zola** | +15★/7d · 爆发 0.08% | D 25 | Rust | 2026-12-30 | A fast static site generator in a single binary with everything built- |
| 6 | **rust-lang/mdBook** | +17★/7d · 爆发 0.08% | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 7 | **squidfunk/mkdocs-material** | +17★/7d · 爆发 0.06% | C 42 | Python | 2026-12-25 | Documentation that simply works |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | +68★ | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 2 | **fuma-nama/fumadocs** | +40★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-30 | The beautiful & flexible React.js docs framework. |
| 3 | **11ty/eleventy** | +23★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-30 | A simpler site generator. Transforms a directory of templates (of vary |
| 4 | **vuejs/vitepress** | +23★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 5 | **squidfunk/mkdocs-material** | +17★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **rust-lang/mdBook** | +17★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 7 | **getzola/zola** | +15★ | D 25 | Rust | 2026-12-30 | A fast static site generator in a single binary with everything built- |
| 8 | **hexojs/hexo** | +11★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 9 | **mkdocs/mkdocs** | +10★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 10 | **docsifyjs/docsify** | +10★ | C 43 | JavaScript | 2026-12-30 | 🃏 A magical documentation site generator. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 307c/71p/22a (bot 29/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-30 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 144c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-30 | The open source frontend for GitBook doc sites |
| 3 | **facebook/docusaurus** | 180c/80p/1a (bot 20/100) ⚠截断 | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 4 | **doxygen/doxygen** | 204c/51p/18a | B 51 | C++ | 2026-12-30 | Official doxygen git repository |
| 5 | **sphinx-doc/sphinx** | 3c/100p/41a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 6 | **readthedocs/readthedocs.org** | 58c/86p/13a (bot 5/91) | B 69 | Python | 2026-12-30 | The source code that powers readthedocs.org |
| 7 | **google/docsy** | 74c/55p/3a (bot 27/82) | B 56 | JavaScript | 2026-12-29 | Hugo theme for open source documentation |
| 8 | **vuejs/vitepress** | 7c/40p/34a (bot 3/43) | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 9 | **docsifyjs/docsify** | 22c/36p/30a (bot 9/45) | C 43 | JavaScript | 2026-12-30 | 🃏 A magical documentation site generator. |
| 10 | **rust-lang/mdBook** | 45c/23p/8a (bot 7/30) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,029★ | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,802★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,627★ | C 43 | JavaScript | 2026-12-30 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,171★ | C 40 | TypeScript | 2026-12-30 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,697★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,702★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,625★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,449★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,113★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-30 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,648★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 83 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **DeadInternetStudios/wet-pixels** | 1,758★ · 1d | D 29 | Python | 2026-12-30 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 2 | **patch-gg/pixelfx** | 14,629★ · 62d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 3 | **nexu-io/opengame** | 8,166★ · 36d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-30 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 4 | **horizon-rust/horizon** | 16,390★ · 89d | B 52 | Rust | 2026-12-30 | Minecraft 26.4.1 rewritten in Rust. |
| 5 | **Donchitos/Claude-Code-Game-Studios** | 45,204★ · 322d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 6 | **cayden970207/nb3-pixel-craft** | 2,261★ · 18d | D 14 ⚠新仓无发版 | Python | 2026-12-30 | Make a pixel-art game even if you can't draw: characters, pets, places |
| 7 | **shinyobjectz/raea** | 8,758★ · 74d | C 36 | TypeScript | 2026-12-30 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 8 | **gamedev-skills/awesome-gamedev-agent-skills** | 19,529★ · 190d | C 37 | Python | 2026-12-30 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 9 | **danielwh2/ply2d** | 3,308★ · 41d | C 35 | TypeScript | 2026-12-29 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 10 | **EL4CTEO/rust-blender-mcp** | 1,848★ · 28d | C 35 | Rust | 2026-12-23 | Blender MCP, in Rust. 20x faster tool calls. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +138★/7d · 爆发 0.45% | C 32 | JavaScript | 2026-12-30 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **love2d/love** | +26★/7d · 爆发 0.29% | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 3 | **playcanvas/engine** | +47★/7d · 爆发 0.27% | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 4 | **bevyengine/bevy** | +127★/7d · 爆发 0.25% | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **cocos/cocos-engine** | +19★/7d · 爆发 0.19% | B 50 | C++ | 2026-12-17 | Cocos simplifies game creation and distribution with Cocos Creator, a  |
| 6 | **o3de/o3de** | +19★/7d · 爆发 0.19% | C 48 | C++ | 2026-12-30 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 7 | **OpenRCT2/OpenRCT2** | +18★/7d · 爆发 0.11% | C 36 | C++ | 2026-12-30 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 8 | **raysan5/raylib** | +27★/7d · 爆发 0.07% | C 30 | C | 2026-12-30 | A simple and easy-to-use library to enjoy videogames programming |
| 9 | **godotengine/godot** | +74★/7d · 爆发 0.06% | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 10 | **pixijs/pixijs** | +25★/7d · 爆发 0.05% | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +138★ | C 32 | JavaScript | 2026-12-30 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **bevyengine/bevy** | +127★ | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **godotengine/godot** | +74★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 4 | **playcanvas/engine** | +47★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 5 | **raysan5/raylib** | +27★ | C 30 | C | 2026-12-30 | A simple and easy-to-use library to enjoy videogames programming |
| 6 | **love2d/love** | +26★ | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 7 | **pixijs/pixijs** | +25★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 8 | **o3de/o3de** | +19★ | C 48 | C++ | 2026-12-30 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 9 | **cocos/cocos-engine** | +19★ | B 50 | C++ | 2026-12-17 | Cocos simplifies game creation and distribution with Cocos Creator, a  |
| 10 | **OpenRCT2/OpenRCT2** | +18★ | C 36 | C++ | 2026-12-30 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 961c/97p/14a (bot 3/100) ⚠截断 | C 46 | C# | 2026-12-30 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 622c/100p/63a ⚠截断 | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **BabylonJS/Babylon.js** | 345c/99p/16a (bot 1/100) ⚠截断 | B 50 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 4 | **bevyengine/bevy** | 322c/97p/34a (bot 3/100) ⚠截断 | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **melonjs/melonJS** | 180c/100p/13a ⚠截断 | C 46 | JavaScript | 2026-12-30 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |
| 6 | **OpenRCT2/OpenRCT2** | 134c/100p/31a ⚠截断 | C 36 | C++ | 2026-12-30 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **playcanvas/engine** | 131c/100p/24a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 8 | **4ian/GDevelop** | 153c/93p/15a (bot 7/100) ⚠截断 | C 32 | JavaScript | 2026-12-30 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 9 | **pixijs/pixijs** | 30c/100p/62a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 10 | **o3de/o3de** | 71c/100p/20a ⚠截断 | C 48 | C++ | 2026-12-30 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 123,248★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 51,013★ | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,403★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,185★ | C 30 | C | 2026-12-30 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,792★ | C 32 | JavaScript | 2026-12-30 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,889★ | B 50 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,696★ | B 62 | Java | 2026-12-29 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,299★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,053★ | C 43 | C# | 2026-12-29 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,660★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 16 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **syncshort/devart-dbforge-studio-oracle-6** | 761★ · 17d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 2 | **Ann4227/ampl** | 778★ · 18d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | For Windows users who want a local music player, Ampl plays your libra |
| 3 | **Fernandob1985/micro** | 768★ · 18d | D 13 | Rust | 2026-12-29 | Tracks activity, calories and sleep with a minimalist interface in the |
| 4 | **vaxcer/vaxcer** | 379★ · 27d | C 49 ⚠新仓无发版 | Kotlin | 2026-12-30 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 5 | **pihedy/laravel-cobol** | 279★ · 29d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |
| 6 | **nocompiler-dev/h5i** | 1,076★ · 295d | C 30 | Lean | 2026-12-15 | A Rust framework for building and formally verifying applications with |
| 7 | **VinkyDev/vibestart** | 316★ · 88d | C 32 | TypeScript | 2026-12-25 | Compose a full-stack TypeScript stack and get a cutting-edge, verified |
| 8 | **Karovia/fullstack-ai-agent-roadmap** | 663★ · 195d | D 10 | - | 2026-09-07 | 🎯 从零基础到 AI Agent 全栈工程师 · 110 个详细教程 · 58 万字 · 400+ GitHub 项目精选 · Obsidi |
| 9 | **liyupi/yupi-hot-monitor** | 743★ · 307d | D 25 | TypeScript | 2026-11-23 | 2026 年编程导航 AI 编程实战新项目，基于 Node.js + Express + React + OpenRouter 的 AI 热 |
| 10 | **aws/cdk-blocks** | 419★ · 205d | C 36 | TypeScript | 2026-12-30 |  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +61★/7d · 爆发 0.22% | D 27 | Rust | 2026-12-30 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **actix/actix-web** | +29★/7d · 爆发 0.12% | C 37 | Rust | 2026-12-30 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 3 | **go-chi/chi** | +22★/7d · 爆发 0.09% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 4 | **phoenixframework/phoenix** | +21★/7d · 爆发 0.09% | C 46 | Elixir | 2026-12-30 | Peace of mind from prototype to production |
| 5 | **labstack/echo** | +27★/7d · 爆发 0.08% | C 32 | Go | 2026-12-20 | High performance, minimalist Go web framework |
| 6 | **nestjs/nest** | +60★/7d · 爆发 0.08% | C 43 | TypeScript | 2026-12-30 | A progressive TypeScript framework for Node.js backends: from a small  |
| 7 | **dotnet/aspnetcore** | +29★/7d · 爆发 0.08% | B 60 | C# | 2026-12-30 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 8 | **fastify/fastify** | +22★/7d · 爆发 0.06% | C 38 | JavaScript | 2026-12-28 | Fast and low overhead web framework, for Node.js |
| 9 | **django/django** | +47★/7d · 爆发 0.05% | C 49 | Python | 2026-12-30 | The Web framework for perfectionists with deadlines. |
| 10 | **pallets/flask** | +37★/7d · 爆发 0.05% | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +61★ | D 27 | Rust | 2026-12-30 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **nestjs/nest** | +60★ | C 43 | TypeScript | 2026-12-30 | A progressive TypeScript framework for Node.js backends: from a small  |
| 3 | **django/django** | +47★ | C 49 | Python | 2026-12-30 | The Web framework for perfectionists with deadlines. |
| 4 | **spring-projects/spring-boot** | +39★ | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **gin-gonic/gin** | +39★ | C 32 | Go | 2026-12-30 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 6 | **pallets/flask** | +37★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | +33★ | C 46 | TypeScript | 2026-12-30 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **actix/actix-web** | +29★ | C 37 | Rust | 2026-12-30 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 9 | **dotnet/aspnetcore** | +29★ | B 60 | C# | 2026-12-30 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 10 | **labstack/echo** | +27★ | C 32 | Go | 2026-12-20 | High performance, minimalist Go web framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 4725c/100p/21a ⚠截断 | A 71 | PHP | 2026-12-30 | The Symfony PHP framework |
| 2 | **rails/rails** | 1623c/100p/13a ⚠截断 | B 62 | Ruby | 2026-12-30 | Ruby on Rails |
| 3 | **nestjs/nest** | 390c/90p/32a (bot 10/100) ⚠截断 | C 43 | TypeScript | 2026-12-30 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **actix/actix-web** | 293c/84p/9a (bot 16/100) ⚠截断 | C 37 | Rust | 2026-12-30 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **strapi/strapi** | 326c/68p/41a (bot 32/100) ⚠截断 | C 46 | TypeScript | 2026-12-30 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 6 | **spring-projects/spring-boot** | 305c/70p/50a (bot 8/78) | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 7 | **cakephp/cakephp** | 204c/100p/19a ⚠截断 | A 72 | PHP | 2026-12-30 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 8 | **valyala/fasthttp** | 162c/99p/36a (bot 1/100) ⚠截断 | C 39 | Go | 2026-12-29 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 9 | **meteor/meteor** | 180c/88p/23a (bot 1/89) | C 49 | JavaScript | 2026-12-30 | Meteor, the JavaScript App Platform |
| 10 | **salvo-rs/salvo** | 180c/96p/3a (bot 4/100) ⚠截断 | C 35 | Rust | 2026-12-30 | A powerful web framework built with a simplified design. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,457★ | C 49 | Python | 2026-12-30 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,894★ | C 32 | Go | 2026-12-30 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,764★ | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,171★ | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,537★ | C 43 | TypeScript | 2026-12-30 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,863★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,660★ | C 46 | TypeScript | 2026-12-30 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,976★ | B 58 | JavaScript | 2026-12-29 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,387★ | A 71 | Java | 2026-12-30 | Spring Framework |
| 10 | **rails/rails** | 59,302★ | B 62 | Ruby | 2026-12-30 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 26,347★ · 12d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **deepseek-ai/deepseek-harness** | 302,982★ · 140d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **anomalyco/blood** | 28,694★ · 19d | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 4 | **DietrichGebert/ponytail** | 222,657★ · 202d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **mattpocock/skills** | 362,345★ · 331d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **Ebony-Vinyl/dsh-our-free-model** | 103,434★ · 98d | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-30 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 7 | **stablyai/orca** | 225,819★ · 289d | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **Niko1221/Strata** | 72,008★ · 98d | C 37 | C++ | 2026-12-30 | Big AI models on any consumer hardware: one-click install for Windows  |
| 9 | **multica-ai/andrej-karpathy-skills** | 244,132★ · 338d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 10 | **LewisOrton/tailremote** | 20,497★ · 29d | C 36 ⚠关注比异常 | C | 2026-12-30 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | +12,984★/7d · 爆发 82.65% | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 2 | **the-shop/mitnc** | +10,477★/7d · 爆发 66.02% | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **RinDig/icm-architect** | +5,245★/7d · 爆发 47.48% | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |
| 4 | **LewisOrton/tailremote** | +6,346★/7d · 爆发 44.84% | C 36 ⚠关注比异常 | C | 2026-12-30 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 5 | **Koimsurai/Arke** | +6,843★/7d · 爆发 26.44% | D 24 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **libracoder/kiri** | +4,089★/7d · 爆发 26.00% | C 31 | Rust | 2026-12-30 | A drop-in Rust container runtime and free Docker Desktop alternative,  |
| 7 | **mrnote-ai/MRNote** | +755★/7d · 爆发 18.06% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 8 | **Clash-Projects/LastWave-Desktop** | +693★/7d · 爆发 16.47% | D 24 | Rust | 2026-12-30 | YouTube Client built with Rust & Tauri - infinite customization via co |
| 9 | **SoMarkAI/OXR** | +640★/7d · 爆发 15.42% | D 8 ⚠新仓无发版 | Python | 2026-11-06 | An open-source document parsing model with SOTA accuracy and speed, us |
| 10 | **ersinkoc/phonebox** | +2,475★/7d · 爆发 13.18% | C 40 | JavaScript | 2026-12-30 | Turn an old Android phone into a desk panel and touch control deck for |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | +12,984★ | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 2 | **the-shop/mitnc** | +10,477★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **mattpocock/skills** | +9,151★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | +7,307★ | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-30 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **Koimsurai/Arke** | +6,843★ | D 24 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 6 | **LewisOrton/tailremote** | +6,346★ | C 36 ⚠关注比异常 | C | 2026-12-30 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **DietrichGebert/ponytail** | +6,240★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **RinDig/icm-architect** | +5,245★ | D 9 | Python | 2026-10-24 | Agent skill: design any process, idea, or problem into an ICM workspac |
| 9 | **stablyai/orca** | +5,086★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 10 | **multica-ai/andrej-karpathy-skills** | +4,669★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 22043c/100p/8a ⚠截断 | C 39 | JavaScript | 2026-12-30 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 18948c/100p/20a ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9571c/100p/48a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-30 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 8385c/100p/45a ⚠截断 | D 29 | Rust | 2026-12-30 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 6787c/100p/8a ⚠截断 | D 20 | C | 2026-12-30 | A stupidly fast language for building anything. |
| 6 | **HakanSeven12/OpenCADStudio** | 6519c/100p/13a ⚠截断 | C 46 | Rust | 2026-12-30 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 7 | **l0ng-ai/openidea** | 5380c/100p/9a ⚠截断 | C 39 | TypeScript | 2026-12-30 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **yetone/magpie** | 5285c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-30 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **openbot-hub/openbot** | 4735c/99p/8a (bot 1/100) ⚠截断 | C 37 | TypeScript | 2026-12-30 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |
| 10 | **Niko1221/Strata** | 4384c/100p/41a ⚠截断 | C 37 | C++ | 2026-12-30 | Big AI models on any consumer hardware: one-click install for Windows  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 362,345★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 302,982★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 244,132★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **stablyai/orca** | 225,819★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-30 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 5 | **DietrichGebert/ponytail** | 222,657★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **ultraworkers/claw-code** | 194,025★ | B 65 | Rust | 2026-12-30 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 149,360★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 146,580★ | C 48 | TypeScript | 2026-12-30 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 138,360★ | C 43 | Python | 2026-12-30 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 135,468★ | D 24 | JavaScript | 2026-12-28 | Agent skills that give coding agents taste: art direction, reference i |