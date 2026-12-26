# GitHub 热度项目排行榜

> 生成时间 **2026-12-27 07:58** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 44,489★ · 12d | C 35 | Python | 2026-12-26 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **the-shop/mitnc** | 其他（未归类） | 25,173★ · 8d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 300,729★ · 136d | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **morluto/rea** | MCP 服务 | 511,713★ · 257d | B 61 | TypeScript | 2026-12-26 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 5 | **wrong-nebula/sculta** | MCP 服务 | 39,507★ · 25d | C 33 | Rust | 2026-12-25 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 6 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 79,894★ · 63d | D 15 ⚠关注比异常 | Dart | 2026-12-26 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 7 | **DietrichGebert/ponytail** | 其他（未归类） | 220,090★ · 198d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **mattpocock/skills** | 其他（未归类） | 358,049★ · 327d | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 9 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | 102,153★ · 94d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-26 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 10 | **affaan-m/ECC** | MCP 服务 | 329,722★ · 343d | C 36 | JavaScript | 2026-12-23 | The agent harness performance optimization system. Skills, instincts,  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **codeWithNitish01/OpenUltron** | 其他（未归类） | +2,815★/7d · 爆发 136.78% | C 38 | Python | 2026-12-26 | Your own voice AI assistant for Windows and Android, for $0. Talk to i |
| 2 | **LewisOrton/tailremote** | 其他（未归类） | +7,160★/7d · 爆发 68.95% | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 3 | **Koimsurai/Arke** | 其他（未归类） | +7,489★/7d · 爆发 36.69% | D 25 | Rust | 2026-12-26 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | +3,982★/7d · 爆发 20.66% | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +3,659★/7d · 爆发 16.79% | C 37 | TypeScript | 2026-12-26 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **ersinkoc/phonebox** | 其他（未归类） | +2,591★/7d · 爆发 14.87% | C 40 | JavaScript | 2026-12-26 | Turn an old Android phone into a desk panel and touch control deck for |
| 7 | **magnitudedev/magnitude** | 其他（未归类） | +3,181★/7d · 爆发 14.26% | C 34 | Rust | 2026-12-26 | Open source inference engine that spreads models across your GPU, RAM, |
| 8 | **janestreet/agent_skills** | 其他（未归类） | +2,600★/7d · 爆发 13.57% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 9 | **anefzaoui/misterdownloadmanager** | 其他（未归类） | +3,265★/7d · 爆发 13.55% | C 34 | Rust | 2026-12-26 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 10 | **amosblomqvist/learnharness** | 其他（未归类） | +2,153★/7d · 爆发 12.52% | D 28 | TypeScript | 2026-12-26 | Agent harness for learning difficult things. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **stablyai/orca** | 其他（未归类） | +17,830★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 2 | **mattpocock/skills** | 其他（未归类） | +9,759★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 3 | **colbymchenry/codegraph** | 其他（未归类） | +8,279★ | C 32 | TypeScript | 2026-12-26 | Pre-indexed code knowledge graph, auto syncs on code changes, for Clau |
| 4 | **Koimsurai/Arke** | 其他（未归类） | +7,489★ | D 25 | Rust | 2026-12-26 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **LewisOrton/tailremote** | 其他（未归类） | +7,160★ | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 6 | **deepseek-ai/deepseek-harness** | 其他（未归类） | +6,486★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 7 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | +4,780★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-26 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 8 | **DietrichGebert/ponytail** | 其他（未归类） | +4,114★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 9 | **gelenmedya/rustyfiles** | 其他（未归类） | +3,982★ | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 10 | **KnifeLemon/Filee** | 其他（未归类） | +3,758★ | C 32 | C# | 2026-12-25 | Free, open-source file converter. Convert 300+ formats offline by drag |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 15305c/100p/3a ⚠截断 | C 39 | TypeScript | 2026-12-26 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 15079c/100p/23a ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9747c/100p/47a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-26 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **badlogic/pi-mono** | 编码智能体 | 7440c/100p/31a ⚠截断 | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **gelenmedya/rustyfiles** | 其他（未归类） | 6079c/100p/40a ⚠截断 | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 6 | **anomalyco/opencode** | 编码智能体 | 6133c/81p/42a (bot 19/100) ⚠截断 | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 7 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 5707c/100p/10a ⚠截断 | C 46 | Rust | 2026-12-26 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 8 | **yetone/magpie** | 其他（未归类） | 5371c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-26 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 4977c/100p/21a ⚠截断 | C 39 | TypeScript | 2026-12-26 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **milind-soni/OpenMausBot** | 其他（未归类） | 4233c/100p/17a ⚠截断 | C 46 | TypeScript | 2026-12-26 | Open-source Grok Bot alternative with a virtual machine that bots can  |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 358,049★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 300,729★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 243,319★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 236,624★ | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 5 | **DietrichGebert/ponytail** | 其他（未归类） | 220,090★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **stablyai/orca** | 其他（未归类） | 215,219★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,056★ | B 65 | Rust | 2026-12-26 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 191,521★ | C 37 | Go | 2026-12-26 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,744★ | B 63 | Python | 2026-12-26 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,523★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 99 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 44,489★ · 12d | C 35 | Python | 2026-12-26 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 79,894★ · 63d | D 15 ⚠关注比异常 | Dart | 2026-12-26 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 8,841★ · 13d | C 47 | JavaScript | 2026-12-26 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 125,087★ · 306d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 14,805★ · 40d | D 26 | Python | 2026-12-26 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 90,831★ · 267d | B 50 | JavaScript | 2026-12-26 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 87,847★ · 338d | C 39 | Python | 2026-12-26 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,814★ · 351d | B 61 | Python | 2026-12-26 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,183★ · 59d | B 59 | Kotlin | 2026-12-26 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **INK-Q/agy-fast** | 6,371★ · 38d | C 31 ⚠关注比异常 | TypeScript | 2026-12-26 | Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Deskto |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **charmbracelet/crush** | +1,854★/7d · 爆发 6.62% | C 34 | Go | 2026-12-26 | Glamourous agentic coding for all 💘 |
| 2 | **Codium-ai/pr-agent** | +279★/7d · 爆发 1.64% | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 3 | **openai/codex** | +1,410★/7d · 爆发 1.02% | C 37 | Rust | 2026-12-26 | Coding agent that runs in your terminal |
| 4 | **block/goose** | +544★/7d · 爆发 0.94% | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 5 | **badlogic/pi-mono** | +1,144★/7d · 爆发 0.89% | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 6 | **oraios/serena** | +218★/7d · 爆发 0.67% | D 24 | Python | 2026-12-23 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 7 | **anomalyco/opencode** | +1,556★/7d · 爆发 0.66% | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 8 | **paul-gauthier/aider** | +295★/7d · 爆发 0.59% | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |
| 9 | **anthropics/claude-code** | +752★/7d · 爆发 0.47% | C 48 | TypeScript | 2026-12-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 10 | **cline/cline** | +333★/7d · 爆发 0.46% | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **charmbracelet/crush** | +1,854★ | C 34 | Go | 2026-12-26 | Glamourous agentic coding for all 💘 |
| 2 | **anomalyco/opencode** | +1,556★ | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 3 | **openai/codex** | +1,410★ | C 37 | Rust | 2026-12-26 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | +1,144★ | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **anthropics/claude-code** | +752★ | C 48 | TypeScript | 2026-12-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 6 | **block/goose** | +544★ | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 7 | **google-gemini/gemini-cli** | +491★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **All-Hands-AI/OpenHands** | +441★ | C 44 | TypeScript | 2026-12-26 | 🙌 OpenHands: AI-Driven Development |
| 9 | **zed-industries/zed** | +352★ | C 44 | Rust | 2026-12-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 10 | **cline/cline** | +333★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 7440c/100p/31a ⚠截断 | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 6133c/81p/42a (bot 19/100) ⚠截断 | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 3 | **openai/codex** | 1414c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-26 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 706c/100p/17a ⚠截断 | C 34 | Go | 2026-12-26 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 310c/98p/72a (bot 2/100) ⚠截断 | C 44 | Rust | 2026-12-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 386c/67p/28a (bot 33/100) ⚠截断 | C 44 | TypeScript | 2026-12-26 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 40c/96p/57a (bot 4/100) ⚠截断 | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 113c/84p/57a (bot 16/100) ⚠截断 | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 23c/97p/77a (bot 3/100) ⚠截断 | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 43c/90p/61a (bot 10/100) ⚠截断 | C 39 | Python | 2026-12-23 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 236,624★ | C 46 | Rust | 2026-12-26 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 160,571★ | C 48 | TypeScript | 2026-12-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,153★ | C 37 | Rust | 2026-12-26 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 129,839★ | C 45 | TypeScript | 2026-12-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,282★ | C 46 | TypeScript | 2026-12-24 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,673★ | C 44 | Rust | 2026-12-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,434★ | C 44 | TypeScript | 2026-12-26 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,374★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,260★ | C 42 | Rust | 2026-12-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,613★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 44,493★ · 12d | C 35 | Python | 2026-12-26 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 79,894★ · 63d | D 15 ⚠关注比异常 | Dart | 2026-12-26 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 8,844★ · 13d | C 47 | JavaScript | 2026-12-26 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 125,089★ · 306d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 6,289★ · 17d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2026-12-26 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 90,832★ · 267d | B 50 | JavaScript | 2026-12-26 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 87,847★ · 338d | C 39 | Python | 2026-12-26 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,814★ · 351d | B 61 | Python | 2026-12-26 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,183★ · 59d | B 59 | Kotlin | 2026-12-26 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 43,945★ · 270d | C 46 | Python | 2026-12-26 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | +272★/7d · 爆发 0.90% | C 41 | TypeScript | 2026-12-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **VoltAgent/voltagent** | +68★/7d · 爆发 0.61% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 3 | **crewAIInc/crewAI** | +274★/7d · 爆发 0.44% | C 46 | Python | 2026-12-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **openai/openai-agents-python** | +133★/7d · 爆发 0.42% | B 52 | Python | 2026-12-26 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **camel-ai/camel** | +45★/7d · 爆发 0.25% | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |
| 6 | **yoheinakajima/babyagi** | +48★/7d · 爆发 0.22% | C 34 | Python | 2026-01-31 |  |
| 7 | **FoundationAgents/MetaGPT** | +148★/7d · 爆发 0.21% | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 8 | **Significant-Gravitas/AutoGPT** | +386★/7d · 爆发 0.20% | B 63 | Python | 2026-12-26 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 9 | **langchain-ai/langchain** | +305★/7d · 爆发 0.20% | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 10 | **microsoft/JARVIS** | +51★/7d · 爆发 0.20% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | +386★ | B 63 | Python | 2026-12-26 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | +305★ | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 3 | **crewAIInc/crewAI** | +274★ | C 46 | Python | 2026-12-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **mastra-ai/mastra** | +272★ | C 41 | TypeScript | 2026-12-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 5 | **FoundationAgents/MetaGPT** | +148★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 6 | **openai/openai-agents-python** | +133★ | B 52 | Python | 2026-12-26 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **agno-agi/agno** | +69★ | C 42 | Python | 2026-12-26 | The proactive agent platform |
| 8 | **VoltAgent/voltagent** | +68★ | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 9 | **microsoft/JARVIS** | +51★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **yoheinakajima/babyagi** | +48★ | C 34 | Python | 2026-01-31 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2196c/97p/25a (bot 3/100) ⚠截断 | C 45 | Python | 2026-12-26 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1779c/77p/5a (bot 23/100) ⚠截断 | C 41 | TypeScript | 2026-12-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 780c/91p/11a (bot 9/100) ⚠截断 | B 63 | Python | 2026-12-26 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 406c/90p/5a (bot 10/100) ⚠截断 | B 52 | Python | 2026-12-26 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 164c/92p/53a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 6 | **agno-agi/agno** | 216c/100p/33a ⚠截断 | C 42 | Python | 2026-12-26 | The proactive agent platform |
| 7 | **crewAIInc/crewAI** | 203c/100p/28a ⚠截断 | C 46 | Python | 2026-12-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 8 | **ag2ai/ag2** | 90c/95p/45a (bot 5/100) ⚠截断 | B 52 | Python | 2026-12-26 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/49p/39a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/48p/26a | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,744★ | B 63 | Python | 2026-12-26 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,222★ | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,872★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,283★ | C 46 | Python | 2026-12-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,625★ | C 42 | Python | 2026-12-26 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,586★ | B 52 | Python | 2026-12-26 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,386★ | C 41 | TypeScript | 2026-12-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,004★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,369★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 21,953★ | C 45 | Python | 2026-12-26 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 127 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 44,494★ · 12d | C 35 | Python | 2026-12-26 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 511,713★ · 257d | B 61 | TypeScript | 2026-12-26 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 39,507★ · 25d | C 33 | Rust | 2026-12-25 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 329,722★ · 343d | C 36 | JavaScript | 2026-12-23 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 53,811★ · 80d | B 57 | Go | 2026-12-26 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 165,263★ · 268d | C 33 | Python | 2026-12-26 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **erkamyaman/rust-anything** | 18,482★ · 41d | C 38 | Rust | 2026-12-26 | Rewrite your app in Rust, piece by piece, checked against the original |
| 8 | **paperclipai/paperclip** | 124,581★ · 300d | C 37 | TypeScript | 2026-12-26 | The open-source app everyone uses to manage agents at work |
| 9 | **Panniantong/Agent-Reach** | 125,092★ · 306d | C 30 | Python | 2026-12-24 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 10 | **heygen-com/hyperframes** | 114,423★ · 292d | C 38 | TypeScript | 2026-12-26 | Open-source AI video editor: edit your footage, create and remake any  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **googleapis/genai-toolbox** | +915★/7d · 爆发 5.56% | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 2 | **mcp-use/mcp-use** | +192★/7d · 爆发 1.76% | C 46 | TypeScript | 2026-12-23 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 3 | **anthropics/anthropic-quickstarts** | +386★/7d · 爆发 1.72% | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 4 | **idosal/git-mcp** | +128★/7d · 爆发 1.51% | D 16 | TypeScript | 2026-05-08 | Put an end to code hallucinations! GitMCP is a free, open-source, remo |
| 5 | **upstash/context7** | +657★/7d · 爆发 0.99% | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **hangwin/mcp-chrome** | +111★/7d · 爆发 0.89% | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 7 | **microsoft/playwright-mcp** | +303★/7d · 爆发 0.74% | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 8 | **stripe/agent-toolkit** | +15★/7d · 爆发 0.70% | C 38 | JavaScript | 2026-12-24 | One-stop shop for building AI-powered products and businesses with Str |
| 9 | **LaurieWired/GhidraMCP** | +85★/7d · 爆发 0.69% | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |
| 10 | **tavily-ai/tavily-mcp** | +16★/7d · 爆发 0.63% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **googleapis/genai-toolbox** | +915★ | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 2 | **upstash/context7** | +657★ | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **anthropics/anthropic-quickstarts** | +386★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 4 | **microsoft/playwright-mcp** | +303★ | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 5 | **modelcontextprotocol/servers** | +254★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 6 | **mcp-use/mcp-use** | +192★ | C 46 | TypeScript | 2026-12-23 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 7 | **github/github-mcp-server** | +166★ | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 8 | **idosal/git-mcp** | +128★ | D 16 | TypeScript | 2026-05-08 | Put an end to code hallucinations! GitMCP is a free, open-source, remo |
| 9 | **hangwin/mcp-chrome** | +111★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 10 | **activepieces/activepieces** | +108★ | C 47 | TypeScript | 2026-12-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 734c/98p/34a (bot 2/100) ⚠截断 | C 40 | Python | 2026-12-26 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/inspector** | 658c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 3 | **modelcontextprotocol/servers** | 639c/93p/1a (bot 7/100) ⚠截断 | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 4 | **activepieces/activepieces** | 531c/92p/22a (bot 8/100) ⚠截断 | C 47 | TypeScript | 2026-12-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 5 | **upstash/context7** | 161c/78p/16a (bot 22/100) ⚠截断 | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 169c/95p/31a (bot 5/100) ⚠截断 | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **mcp-use/mcp-use** | 17c/88p/30a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-23 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 8 | **awslabs/mcp** | 44c/99p/59a (bot 1/100) ⚠截断 | B 52 | Python | 2026-12-24 | Open source MCP Servers for AWS |
| 9 | **github/github-mcp-server** | 55c/92p/41a (bot 8/100) ⚠截断 | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 57c/74p/38a (bot 26/100) ⚠截断 | C 42 | TypeScript | 2026-12-24 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,203★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 66,988★ | C 33 | TypeScript | 2026-12-25 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,493★ | C 36 | TypeScript | 2026-12-26 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,567★ | C 44 | Go | 2026-12-24 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,132★ | C 40 | Python | 2026-12-26 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,324★ | C 47 | TypeScript | 2026-12-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,848★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,367★ | C 38 | Go | 2026-12-25 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,495★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,601★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 74 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 165,264★ · 268d | C 33 | Python | 2026-12-26 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,635★ · 354d | D 29 | Python | 2026-12-26 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 40,987★ · 240d | C 36 | Python | 2026-12-26 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 28,015★ · 180d | D 29 | Rust | 2026-12-26 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **gogoymh/ontology-anything** | 1,919★ · 21d | D 26 | Rust | 2026-12-25 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 6 | **mirabase/mirabase** | 1,718★ · 20d | D 28 | TypeScript | 2026-12-26 | Open-source memory and context system for AI agents: files in, context |
| 7 | **daniel-ngo82/qdrant** | 400★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 8 | **eko-reddy/vectara** | 400★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For developers building RAG applications, Vectara is the API platform  |
| 9 | **CacheTrueRain02/pinecone-cli** | 398★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Pinecone Cli is a command line tool that lets you manage Pinecone vect |
| 10 | **Johngoel2000/ragas** | 397★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Ragas is an evaluation framework for LLM applications that scores retr |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +146★/7d · 爆发 0.57% | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **Mintplex-Labs/anything-llm** | +251★/7d · 爆发 0.36% | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 3 | **infiniflow/ragflow** | +303★/7d · 爆发 0.32% | C 39 | Go | 2026-12-26 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **langgenius/dify** | +487★/7d · 爆发 0.30% | C 50 | Python | 2026-12-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 5 | **run-llama/llama_index** | +132★/7d · 爆发 0.25% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 6 | **langchain-ai/langchain** | +305★/7d · 爆发 0.20% | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 7 | **deepset-ai/haystack** | +44★/7d · 爆发 0.16% | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | +487★ | C 50 | Python | 2026-12-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | +305★ | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | +303★ | C 39 | Go | 2026-12-26 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | +251★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **HKUDS/RAG-Anything** | +146★ | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 6 | **run-llama/llama_index** | +132★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +44★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 8 | **OSU-NLP-Group/HippoRAG** | +13★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1187c/100p/42a ⚠截断 | C 50 | Python | 2026-12-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 768c/100p/51a ⚠截断 | C 39 | Go | 2026-12-26 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 164c/92p/53a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 246c/92p/72a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 196c/100p/40a ⚠截断 | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **run-llama/llama_index** | 60c/96p/67a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 7 | **HKUDS/RAG-Anything** | 68c/91p/31a | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **gomate-community/TrustRAG** | 12c/6p/6a | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 163,768★ | C 50 | Python | 2026-12-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,224★ | B 51 | Python | 2026-12-26 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 95,927★ | C 39 | Go | 2026-12-26 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,659★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,404★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,333★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,854★ | D 26 | Python | 2026-12-23 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,210★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,287★ | D 29 | Python | 2026-12-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 78 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Covex-Code/covex-neuron** | 3,436★ · 22d | C 48 ⚠新仓无发版 | Python | 2026-12-26 | Performance-engineered production LLM inference engine and NKI kernel  |
| 2 | **jesdga95/basalt** | 10,241★ · 82d | C 48 | C++ | 2026-12-26 | Local inference engine optimized for NVIDIA Blackwell |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,724★ · 148d | C 35 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **ZackO2o/WenFeng** | 447★ · 5d | B 60 | Rust | 2026-12-26 | Zero-dependency Pure Rust + Blackwell sm_121a engine for unmodified 55 |
| 5 | **bojieli/ai-infra-book** | 9,078★ · 127d | C 32 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **mw00/project-maya** | 4,530★ · 82d | C 45 | C++ | 2026-12-26 | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA |
| 7 | **incoai/splash** | 5,060★ · 100d | C 36 | C++ | 2026-12-25 | A local inference engine for Apple silicon, built around the model. |
| 8 | **sfumato-ai/seppia** | 1,208★ · 25d | C 42 | C++ | 2026-12-26 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 9 | **drumih/turbo-fieldfare** | 7,514★ · 163d | D 20 | Swift | 2026-11-24 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |
| 10 | **opensetlabs/openset-llm** | 2,000★ · 44d | C 46 | Python | 2026-12-09 | Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-co |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | +254★/7d · 爆发 0.64% | B 59 | Python | 2026-12-26 | SGLang is a high-performance serving framework for large language mode |
| 2 | **ggml-org/llama.cpp** | +821★/7d · 爆发 0.59% | B 55 | C++ | 2026-12-26 | LLM inference in C/C++ |
| 3 | **vllm-project/vllm** | +471★/7d · 爆发 0.47% | B 58 | Python | 2026-12-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 4 | **mudler/LocalAI** | +230★/7d · 爆发 0.45% | C 38 | Go | 2026-12-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 5 | **open-webui/open-webui** | +703★/7d · 爆发 0.44% | C 48 | Svelte | 2026-12-25 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | +827★/7d · 爆发 0.43% | C 37 | Go | 2026-12-26 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **jmorganca/ollama-js** | +19★/7d · 爆发 0.43% | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 8 | **EricLBuehler/mistral.rs** | +20★/7d · 爆发 0.25% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 9 | **Mozilla-Ocho/llamafile** | +54★/7d · 爆发 0.20% | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 10 | **mlc-ai/web-llm** | +23★/7d · 爆发 0.12% | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | +827★ | C 37 | Go | 2026-12-26 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **ggml-org/llama.cpp** | +821★ | B 55 | C++ | 2026-12-26 | LLM inference in C/C++ |
| 3 | **open-webui/open-webui** | +703★ | C 48 | Svelte | 2026-12-25 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **vllm-project/vllm** | +471★ | B 58 | Python | 2026-12-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **sgl-project/sglang** | +254★ | B 59 | Python | 2026-12-26 | SGLang is a high-performance serving framework for large language mode |
| 6 | **mudler/LocalAI** | +230★ | C 38 | Go | 2026-12-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | +55★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **Mozilla-Ocho/llamafile** | +54★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |
| 9 | **nomic-ai/gpt4all** | +29★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 10 | **mlc-ai/web-llm** | +23★ | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2738c/100p/45a ⚠截断 | B 59 | Python | 2026-12-26 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2173c/100p/65a ⚠截断 | B 58 | Python | 2026-12-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 2277c/75p/16a (bot 25/100) ⚠截断 | C 38 | Go | 2026-12-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 918c/100p/86a ⚠截断 | B 55 | C++ | 2026-12-26 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 1125c/100p/10a ⚠截断 | C 48 | Svelte | 2026-12-25 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 216c/100p/66a ⚠截断 | C 37 | Go | 2026-12-26 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 23c/81p/26a (bot 1/82) | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **jmorganca/ollama-js** | 6c/34p/13a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 9 | **mlc-ai/web-llm** | 6c/26p/20a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 10 | **Mozilla-Ocho/llamafile** | 17c/28p/9a | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 191,521★ | C 37 | Go | 2026-12-26 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,186★ | C 48 | Svelte | 2026-12-25 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 140,847★ | B 55 | C++ | 2026-12-26 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,661★ | B 58 | Python | 2026-12-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,339★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,160★ | C 38 | Go | 2026-12-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,769★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,229★ | B 59 | Python | 2026-12-26 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,550★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 26,987★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 125 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 97,794★ · 287d | C 32 | TypeScript | 2026-12-23 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,152★ · 266d | C 34 | Python | 2026-12-25 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 28,015★ · 180d | D 29 | Rust | 2026-12-26 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,218★ · 47d | C 33 | TypeScript | 2026-12-26 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **volcengine/OpenViking** | 44,125★ · 356d | C 33 | Python | 2026-12-26 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 6 | **TencentCloud/TencentDB-Agent-Memory** | 31,693★ · 264d | D 25 | TypeScript | 2026-12-26 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 7 | **rohitg00/agentmemory** | 31,133★ · 305d | C 36 | TypeScript | 2026-12-26 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 8 | **mirabase/mirabase** | 1,718★ · 20d | D 28 | TypeScript | 2026-12-26 | Open-source memory and context system for AI agents: files in, context |
| 9 | **TencentCloud/Octop** | 14,052★ · 172d | C 42 | Python | 2026-12-26 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 10 | **hilloldstudio1995/honeyhive** | 403★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Honeyhive is an LLM observability and evaluation platform that traces  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +305★/7d · 爆发 0.43% | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **letta-ai/letta** | +59★/7d · 爆发 0.23% | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 3 | **run-llama/llama_index** | +115★/7d · 爆发 0.22% | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 4 | **deepset-ai/haystack** | +44★/7d · 爆发 0.16% | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **pingcap/tidb** | +23★/7d · 爆发 0.06% | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +305★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +115★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +59★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **deepset-ai/haystack** | +44★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **pingcap/tidb** | +23★ | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 6 | **langchain-ai/langmem** | +9★ | D 21 | Python | 2026-12-14 |  |
| 7 | **memvid/memvid** | +0★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 246c/92p/72a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 2 | **pingcap/tidb** | 236c/69p/29a (bot 31/100) ⚠截断 | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 3 | **run-llama/llama_index** | 60c/96p/67a (bot 4/100) ⚠截断 | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 4 | **mem0ai/mem0** | 5c/99p/51a (bot 1/100) ⚠截断 | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/10p/10a (bot 1/11) | D 21 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/3p/2a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 8 | **getzep/zep-python** | 0c/0p/0a | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,017★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,404★ | C 40 | Python | 2026-12-22 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,898★ | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,333★ | C 43 | Python | 2026-12-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,833★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 17,545★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,831★ | D 21 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 89 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 28,015★ · 180d | D 29 | Rust | 2026-12-26 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **volcengine/OpenViking** | 44,125★ · 356d | C 33 | Python | 2026-12-26 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 3 | **TencentCloud/TencentDB-Agent-Memory** | 31,693★ · 264d | D 25 | TypeScript | 2026-12-26 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 4 | **ARahim3/DigUp** | 7,189★ · 80d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **redstardeploy137/turbopuffer** | 401★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Turbopuffer is a vector and full-text search engine that stores its in |
| 6 | **daniel-ngo82/qdrant** | 401★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 7 | **nodeloud87/marqo** | 400★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Marqo; open-source tensor search engine for vector and multimodal retr |
| 8 | **chroy66/pgvector** | 399★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Open-source vector similarity search for Postgres, from the pgvector p |
| 9 | **CacheTrueRain02/pinecone-cli** | 398★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Pinecone Cli is a command line tool that lets you manage Pinecone vect |
| 10 | **ManishButler/lancedb** | 397★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Stores and queries embedded vectors with SQL-like filtering and column |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pgvector/pgvector** | +54★/7d · 爆发 0.22% | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 2 | **qdrant/qdrant** | +75★/7d · 爆发 0.21% | C 33 | Rust | 2026-12-26 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 3 | **opensearch-project/OpenSearch** | +24★/7d · 爆发 0.17% | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 4 | **chroma-core/chroma** | +43★/7d · 爆发 0.14% | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 5 | **milvus-io/milvus** | +53★/7d · 爆发 0.11% | C 39 | Go | 2026-12-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **redis/redis** | +69★/7d · 爆发 0.09% | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 7 | **weaviate/weaviate** | +15★/7d · 爆发 0.09% | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 8 | **pingcap/tidb** | +23★/7d · 爆发 0.06% | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **elastic/elasticsearch** | +26★/7d · 爆发 0.03% | B 69 | Java | 2026-12-26 | Free and Open Source, Distributed, RESTful Search Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +75★ | C 33 | Rust | 2026-12-26 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **redis/redis** | +69★ | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 3 | **pgvector/pgvector** | +54★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 4 | **milvus-io/milvus** | +53★ | C 39 | Go | 2026-12-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **chroma-core/chroma** | +43★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 6 | **elastic/elasticsearch** | +26★ | B 69 | Java | 2026-12-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 7 | **opensearch-project/OpenSearch** | +24★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | +23★ | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **weaviate/weaviate** | +15★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **mongodb/mongo** | +10★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1711c/87p/38a (bot 13/100) ⚠截断 | B 69 | Java | 2026-12-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1036c/97p/23a (bot 3/100) ⚠截断 | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 920c/17p/8a | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 444c/100p/33a ⚠截断 | C 39 | Go | 2026-12-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 408c/98p/32a (bot 2/100) ⚠截断 | C 33 | Rust | 2026-12-26 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **redis/redis** | 53c/100p/59a ⚠截断 | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 7 | **opensearch-project/OpenSearch** | 141c/96p/44a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | 236c/69p/29a (bot 31/100) ⚠截断 | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **chroma-core/chroma** | 2c/83p/68a | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 114c/10p/8a | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,650★ | B 69 | Java | 2026-12-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,132★ | B 64 | C | 2026-12-25 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,957★ | C 39 | Go | 2026-12-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,898★ | C 40 | Go | 2026-12-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,194★ | C 33 | Rust | 2026-12-26 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,950★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,861★ | C 46 | C++ | 2026-12-24 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,126★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,021★ | C 35 | Go | 2026-12-24 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,192★ | C 46 | Java | 2026-12-24 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 102 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **OpenMontageInc/OpenMontage** | 91,228★ · 273d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 2 | **PopostAI/popost** | 11,734★ · 38d | D 18 | TypeScript | 2026-12-24 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 3 | **op7418/guizang-ppt-skill** | 31,773★ · 248d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 4 | **sfumato-ai/tela** | 3,108★ · 28d | C 39 | C++ | 2026-12-26 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 5 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,046★ · 75d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 6 | **bumorales/text-generation-webui** | 401★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Text Generation Webui; local LLM inference and chat interface for Wind |
| 7 | **nataliealvarez/peft-lib** | 400★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Peft Lib is a Python library that adapts large pretrained models to ne |
| 8 | **HBAI-Ltd/Toonflow-app** | 25,328★ · 332d | B 51 | TypeScript | 2026-12-19 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 9 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,478★ · 253d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 10 | **helloianneo/ian-xiaohei-illustrations** | 13,670★ · 214d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mcmonkeyprojects/SwarmUI** | +37★/7d · 爆发 0.76% | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 2 | **huggingface/diffusers** | +109★/7d · 爆发 0.31% | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 3 | **comfyanonymous/ComfyUI** | +469★/7d · 爆发 0.31% | C 35 | Python | 2026-12-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 4 | **Stability-AI/generative-models** | +75★/7d · 爆发 0.27% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 5 | **lllyasviel/stable-diffusion-webui-forge** | +22★/7d · 爆发 0.17% | D 24 | Python | 2025-07-31 |  |
| 6 | **lllyasviel/Fooocus** | +82★/7d · 爆发 0.15% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **invoke-ai/InvokeAI** | +36★/7d · 爆发 0.12% | C 41 | Python | 2026-12-26 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **black-forest-labs/flux** | +16★/7d · 爆发 0.06% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **AUTOMATIC1111/stable-diffusion-webui** | +101★/7d · 爆发 0.06% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 10 | **lllyasviel/ControlNet** | +17★/7d · 爆发 0.05% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +469★ | C 35 | Python | 2026-12-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **huggingface/diffusers** | +109★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 3 | **AUTOMATIC1111/stable-diffusion-webui** | +101★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 4 | **lllyasviel/Fooocus** | +82★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **Stability-AI/generative-models** | +75★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **mcmonkeyprojects/SwarmUI** | +37★ | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 7 | **invoke-ai/InvokeAI** | +36★ | C 41 | Python | 2026-12-26 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **CompVis/stable-diffusion** | +29★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 9 | **lllyasviel/stable-diffusion-webui-forge** | +22★ | D 24 | Python | 2025-07-31 |  |
| 10 | **lllyasviel/ControlNet** | +17★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 201c/100p/45a ⚠截断 | C 35 | Python | 2026-12-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 138c/100p/28a ⚠截断 | C 41 | Python | 2026-12-26 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 67c/99p/52a (bot 1/100) ⚠截断 | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 58c/15p/10a | D 29 | C# | 2026-12-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/5p/3a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/4p/3a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **Stability-AI/generative-models** | 0c/2p/2a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 10 | **black-forest-labs/flux** | 0c/1p/1a | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,523★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 153,202★ | C 35 | Python | 2026-12-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,633★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,159★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,200★ | C 46 | Python | 2026-12-24 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,219★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,500★ | C 41 | Python | 2026-12-26 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,384★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,113★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,231★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **heygen-com/hyperframes** | 114,425★ · 292d | C 38 | TypeScript | 2026-12-26 | Open-source AI video editor: edit your footage, create and remake any  |
| 2 | **JuneYaooo/rea-video** | 22,068★ · 59d | C 35 ⚠新仓无发版 | Python | 2026-12-26 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 3 | **OpenMontageInc/OpenMontage** | 91,228★ · 273d | D 27 | Python | 2026-12-24 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 4 | **doorlessai/explainer-video** | 6,752★ · 21d | C 36 ⚠新仓无发版 | HTML | 2026-12-26 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 5 | **PopostAI/popost** | 11,734★ · 38d | D 18 | TypeScript | 2026-12-24 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **hypit-ai/hypit** | 33,588★ · 151d | C 35 | TypeScript | 2026-12-24 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 7 | **nexu-io/opentv** | 2,646★ · 13d | C 41 | TypeScript | 2026-12-26 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 8 | **Vincentwei1021/video-shotcraft** | 29,223★ · 161d | D 30 ⚠关注比异常 | TypeScript | 2026-12-24 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **latent-spaces/brag** | 24,936★ · 194d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |
| 10 | **museaigen/awesome-muse-prompts** | 1,996★ · 16d | D 26 ⚠新仓无发版 | - | 2026-12-22 | Curated Muse Image & Muse Video AI prompts with visual previews, sourc |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +102★/7d · 爆发 0.81% | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +83★/7d · 爆发 0.47% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **Stability-AI/generative-models** | +75★/7d · 爆发 0.27% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 4 | **zai-org/CogVideo** | +24★/7d · 爆发 0.18% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **hpcaitech/Open-Sora** | +19★/7d · 爆发 0.06% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +102★ | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +83★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **Stability-AI/generative-models** | +75★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 4 | **zai-org/CogVideo** | +24★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **hpcaitech/Open-Sora** | +19★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 6 | **aigc-apps/VideoX-Fun** | +8★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |
| 7 | **PKU-YuanGroup/Open-Sora-Plan** | +5★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 8 | **AILab-CVC/VideoCrafter** | +4★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 27c/72p/20a | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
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
| 1 | **hpcaitech/Open-Sora** | 30,015★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,384★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,821★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,435★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,716★ | D 27 | Python | 2026-12-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,213★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,124★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,373★ | D 22 | Python | 2026-12-21 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 48 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **OldDat4Bird05/langsmith** | 394★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Traces LLM calls and evaluates agent runs with datasets and feedback c |
| 2 | **erdog1991/pearai-editor** | 393★ · 5d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Pearai, the open source team behind the Pearai AI code editor, ships a |
| 3 | **clipy-recorder/video-to-markdown** | 1,023★ · 21d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 4 | **repowise-dev/repowise** | 8,694★ · 279d | C 46 | Python | 2026-12-26 | Open source index for coding agents. Up to 99% fewer files opened, plu |
| 5 | **nirholas/fresh-start** | 6,211★ · 271d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 6 | **tanzhiping01/CarMode** | 459★ · 29d | D 10 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 7 | **oil-oil/beautify-github-readme** | 2,122★ · 167d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **oh-my-mermaid/oh-my-mermaid** | 3,546★ · 280d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 9 | **westpoint-io/mimik** | 2,937★ · 282d | C 39 | TypeScript | 2026-12-23 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 10 | **brunnojob/reporelief** | 478★ · 51d | D 18 ⚠新仓无发版 | JavaScript | 2026-12-26 | Turn repository maintenance into an actionable plan. Local-first CLI + |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +43★/7d · 爆发 0.31% | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +23★/7d · 爆发 0.12% | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 3 | **facebook/docusaurus** | +73★/7d · 爆发 0.11% | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 4 | **rust-lang/mdBook** | +19★/7d · 爆发 0.08% | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 5 | **getzola/zola** | +15★/7d · 爆发 0.08% | D 25 | Rust | 2026-12-25 | A fast static site generator in a single binary with everything built- |
| 6 | **11ty/eleventy** | +15★/7d · 爆发 0.07% | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 7 | **squidfunk/mkdocs-material** | +19★/7d · 爆发 0.07% | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 8 | **hexojs/hexo** | +15★/7d · 爆发 0.04% | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | +73★ | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 2 | **fuma-nama/fumadocs** | +43★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 3 | **vuejs/vitepress** | +23★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 4 | **squidfunk/mkdocs-material** | +19★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 5 | **rust-lang/mdBook** | +19★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 6 | **getzola/zola** | +15★ | D 25 | Rust | 2026-12-25 | A fast static site generator in a single binary with everything built- |
| 7 | **hexojs/hexo** | +15★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 8 | **11ty/eleventy** | +15★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 9 | **just-the-docs/just-the-docs** | +10★ | B 52 | SCSS | 2026-12-25 | A modern, high customizable, responsive Jekyll theme for documentation |
| 10 | **GitbookIO/gitbook** | +9★ | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 288c/66p/15a (bot 34/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-26 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 144c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 3 | **sphinx-doc/sphinx** | 8c/100p/56a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 4 | **facebook/docusaurus** | 152c/68p/1a (bot 32/100) ⚠截断 | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 5 | **readthedocs/readthedocs.org** | 51c/84p/13a (bot 5/89) | B 69 | Python | 2026-12-25 | The source code that powers readthedocs.org |
| 6 | **doxygen/doxygen** | 128c/40p/13a | C 48 | C++ | 2026-12-26 | Official doxygen git repository |
| 7 | **google/docsy** | 75c/55p/3a (bot 27/82) | B 56 | JavaScript | 2026-12-26 | Hugo theme for open source documentation |
| 8 | **vuejs/vitepress** | 7c/30p/26a (bot 3/33) | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 9 | **rust-lang/mdBook** | 48c/21p/8a (bot 7/28) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 10 | **docsifyjs/docsify** | 14c/24p/20a (bot 9/33) | C 43 | JavaScript | 2026-12-26 | 🃏 A magical documentation site generator. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,009★ | C 38 | TypeScript | 2026-12-25 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,794★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-22 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,624★ | C 43 | JavaScript | 2026-12-26 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,164★ | C 40 | TypeScript | 2026-12-24 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,698★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,703★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,618★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,435★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,109★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,627★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 87 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **patch-gg/pixelfx** | 14,220★ · 58d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 2 | **nexu-io/opengame** | 7,802★ · 32d | D 21 ⚠新仓无发版 | TypeScript | 2026-12-26 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 3 | **horizon-rust/horizon** | 16,155★ · 85d | B 51 | Rust | 2026-12-26 | Minecraft 26.4 rewritten in Rust. |
| 4 | **Donchitos/Claude-Code-Game-Studios** | 44,593★ · 318d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 5 | **cayden970207/nb3-pixel-character-craft** | 1,858★ · 14d | D 14 ⚠新仓无发版 | Python | 2026-12-18 | Open-source Nano Banana 3 Agent Skill for true-pixel 2D game character |
| 6 | **gamedev-skills/awesome-gamedev-agent-skills** | 18,376★ · 186d | C 34 | Python | 2026-12-20 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 7 | **shinyobjectz/raea** | 6,572★ · 70d | C 37 | TypeScript | 2026-12-26 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 8 | **danielwh2/ply2d** | 3,191★ · 37d | C 34 | TypeScript | 2026-12-26 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 9 | **EL4CTEO/rust-blender-mcp** | 1,772★ · 24d | C 37 | Rust | 2026-12-23 | Blender MCP, in Rust. 20x faster tool calls. |
| 10 | **voyager-so/physika** | 675★ · 11d | D 16 | C++ | 2026-12-20 | Physics engine for AI agents. Rigid bodies, fracture and destruction f |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +138★/7d · 爆发 0.45% | C 32 | JavaScript | 2026-12-26 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **love2d/love** | +38★/7d · 爆发 0.42% | D 26 | C++ | 2026-12-26 | LÖVE is an awesome 2D game framework for Lua. |
| 3 | **renpy/renpy** | +15★/7d · 爆发 0.21% | C 42 | Ren'Py | 2026-12-26 | The Ren'Py Visual Novel Engine |
| 4 | **o3de/o3de** | +19★/7d · 爆发 0.19% | C 48 | C++ | 2026-12-25 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 5 | **bevyengine/bevy** | +88★/7d · 爆发 0.17% | D 25 | Rust | 2026-12-26 | A refreshingly simple data-driven game engine built in Rust |
| 6 | **OpenRCT2/OpenRCT2** | +19★/7d · 爆发 0.11% | C 36 | C++ | 2026-12-26 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **raysan5/raylib** | +41★/7d · 爆发 0.11% | C 30 | C | 2026-12-26 | A simple and easy-to-use library to enjoy videogames programming |
| 8 | **libgdx/libgdx** | +23★/7d · 爆发 0.09% | B 63 | Java | 2026-12-25 | Desktop/Android/HTML5/iOS Java game development framework |
| 9 | **godotengine/godot** | +105★/7d · 爆发 0.09% | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 10 | **BabylonJS/Babylon.js** | +15★/7d · 爆发 0.06% | B 50 | TypeScript | 2026-12-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +138★ | C 32 | JavaScript | 2026-12-26 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **godotengine/godot** | +105★ | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **bevyengine/bevy** | +88★ | D 25 | Rust | 2026-12-26 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **raysan5/raylib** | +41★ | C 30 | C | 2026-12-26 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **love2d/love** | +38★ | D 26 | C++ | 2026-12-26 | LÖVE is an awesome 2D game framework for Lua. |
| 6 | **pixijs/pixijs** | +24★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 7 | **libgdx/libgdx** | +23★ | B 63 | Java | 2026-12-25 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **o3de/o3de** | +19★ | C 48 | C++ | 2026-12-25 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 9 | **OpenRCT2/OpenRCT2** | +19★ | C 36 | C++ | 2026-12-26 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 10 | **BabylonJS/Babylon.js** | +15★ | B 50 | TypeScript | 2026-12-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 989c/98p/13a (bot 2/100) ⚠截断 | C 46 | C# | 2026-12-26 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 632c/100p/67a ⚠截断 | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **bevyengine/bevy** | 252c/97p/41a (bot 3/100) ⚠截断 | D 25 | Rust | 2026-12-26 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **BabylonJS/Babylon.js** | 247c/99p/26a (bot 1/100) ⚠截断 | B 50 | TypeScript | 2026-12-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 5 | **OpenRCT2/OpenRCT2** | 123c/98p/33a | C 36 | C++ | 2026-12-26 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 6 | **playcanvas/engine** | 138c/100p/15a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 7 | **4ian/GDevelop** | 155c/92p/12a (bot 8/100) ⚠截断 | C 32 | JavaScript | 2026-12-26 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 8 | **pixijs/pixijs** | 32c/100p/62a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 9 | **o3de/o3de** | 69c/100p/17a ⚠截断 | C 48 | C++ | 2026-12-25 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 10 | **melonjs/melonJS** | 84c/86p/10a | C 46 | JavaScript | 2026-12-26 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 122,911★ | B 52 | C++ | 2026-12-22 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 50,876★ | D 25 | Rust | 2026-12-26 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,353★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,129★ | C 30 | C | 2026-12-26 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,587★ | C 32 | JavaScript | 2026-12-26 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,818★ | B 50 | TypeScript | 2026-12-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,695★ | B 63 | Java | 2026-12-25 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,296★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,023★ | C 43 | C# | 2026-12-20 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,622★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 21 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **syncshort/devart-dbforge-studio-oracle-6** | 525★ · 13d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 2 | **opendev50/devart-dbforge-studio-sql-server-7** | 522★ · 13d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | For SQL Server database developers, Devart dbForge Studio for SQL Serv |
| 3 | **sandrepo2006/devart-dbforge-studio-postgresql-3** | 521★ · 13d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart's DbForge Studio for PostgreSQL 3 provides a Windows IDE for da |
| 4 | **umeshyakovlev/devart-dbforge-studio-mysql-10** | 518★ · 13d | D 10 ⚠新仓无发版 | Rust | 2026-12-17 | Devart dbForge Studio for MySQL 10 is an IDE for MySQL and MariaDB dat |
| 5 | **bharatt2002/uad-lexicon-224** | 528★ · 14d | D 13 | Rust | 2026-12-24 | Emulates the Lexicon 224 digital reverb and its LARC controller as a W |
| 6 | **Ann4227/ampl** | 527★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | For Windows users who want a local music player, Ampl plays your libra |
| 7 | **alekseevelena50/uad-teletronix-la-2a** | 514★ · 14d | D 10 ⚠新仓无发版 | Rust | 2026-12-24 | Universal Audio ships the Teletronix LA-2A leveling amplifier as a Win |
| 8 | **Fernandob1985/micro** | 514★ · 14d | D 13 | Rust | 2026-12-24 | Tracks activity, calories and sleep with a minimalist interface in the |
| 9 | **vaxcer/vaxcer** | 380★ · 23d | C 48 ⚠新仓无发版 | Kotlin | 2026-12-26 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 10 | **pihedy/laravel-cobol** | 278★ · 25d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +56★/7d · 爆发 0.20% | D 27 | Rust | 2026-12-26 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **go-chi/chi** | +28★/7d · 爆发 0.12% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 3 | **nestjs/nest** | +74★/7d · 爆发 0.10% | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **actix/actix-web** | +21★/7d · 爆发 0.08% | C 37 | Rust | 2026-12-24 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **gin-gonic/gin** | +73★/7d · 爆发 0.08% | C 31 | Go | 2026-12-26 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 6 | **dotnet/aspnetcore** | +30★/7d · 爆发 0.08% | B 60 | C# | 2026-12-26 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 7 | **fastify/fastify** | +28★/7d · 爆发 0.07% | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |
| 8 | **spring-projects/spring-boot** | +59★/7d · 爆发 0.07% | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 9 | **strapi/strapi** | +38★/7d · 爆发 0.05% | C 46 | TypeScript | 2026-12-26 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 10 | **symfony/symfony** | +16★/7d · 爆发 0.05% | A 71 | PHP | 2026-12-26 | The Symfony PHP framework |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **nestjs/nest** | +74★ | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 2 | **gin-gonic/gin** | +73★ | C 31 | Go | 2026-12-26 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **spring-projects/spring-boot** | +59★ | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 4 | **tokio-rs/axum** | +56★ | D 27 | Rust | 2026-12-26 | HTTP routing and request-handling library for Rust that focuses on erg |
| 5 | **strapi/strapi** | +38★ | C 46 | TypeScript | 2026-12-26 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 6 | **dotnet/aspnetcore** | +30★ | B 60 | C# | 2026-12-26 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 7 | **go-chi/chi** | +28★ | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 8 | **fastify/fastify** | +28★ | C 38 | JavaScript | 2026-12-23 | Fast and low overhead web framework, for Node.js |
| 9 | **actix/actix-web** | +21★ | C 37 | Rust | 2026-12-24 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 10 | **spring-projects/spring-framework** | +20★ | A 71 | Java | 2026-12-24 | Spring Framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 3570c/98p/25a (bot 2/100) ⚠截断 | A 71 | PHP | 2026-12-26 | The Symfony PHP framework |
| 2 | **rails/rails** | 1493c/100p/29a ⚠截断 | B 62 | Ruby | 2026-12-26 | Ruby on Rails |
| 3 | **spring-projects/spring-boot** | 375c/76p/52a (bot 7/83) | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 4 | **actix/actix-web** | 253c/91p/8a (bot 9/100) ⚠截断 | C 37 | Rust | 2026-12-24 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **strapi/strapi** | 348c/79p/38a (bot 21/100) ⚠截断 | C 46 | TypeScript | 2026-12-26 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 6 | **nestjs/nest** | 304c/75p/39a (bot 25/100) ⚠截断 | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 7 | **cakephp/cakephp** | 182c/97p/24a (bot 3/100) ⚠截断 | A 72 | PHP | 2026-12-26 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 8 | **django/django** | 66c/100p/79a ⚠截断 | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 9 | **valyala/fasthttp** | 141c/95p/32a (bot 5/100) ⚠截断 | C 39 | Go | 2026-12-26 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 10 | **meteor/meteor** | 140c/90p/26a (bot 1/91) | C 49 | JavaScript | 2026-12-26 | Meteor, the JavaScript App Platform |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,354★ | C 49 | Python | 2026-12-22 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,851★ | C 31 | Go | 2026-12-26 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,712★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,127★ | A 72 | Java | 2026-12-25 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,488★ | C 43 | TypeScript | 2026-12-25 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,764★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,660★ | C 46 | TypeScript | 2026-12-26 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,907★ | B 58 | JavaScript | 2026-12-01 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,401★ | A 71 | Java | 2026-12-24 | Spring Framework |
| 10 | **rails/rails** | 59,268★ | B 62 | Ruby | 2026-12-26 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 25,173★ · 8d | D 7 ⚠高星低采用 | - | 2026-12-24 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for ev |
| 2 | **deepseek-ai/deepseek-harness** | 300,729★ · 136d | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **DietrichGebert/ponytail** | 220,090★ · 198d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 4 | **mattpocock/skills** | 358,049★ · 327d | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 5 | **Ebony-Vinyl/dsh-our-free-model** | 102,153★ · 94d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-26 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 6 | **stablyai/orca** | 215,219★ · 285d | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 7 | **Niko1221/Strata** | 69,754★ · 94d | C 37 | C++ | 2026-12-25 | Big AI models on any consumer hardware: one-click install for Windows  |
| 8 | **multica-ai/andrej-karpathy-skills** | 243,319★ · 334d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **ultraworkers/claw-code** | 194,056★ · 271d | B 65 | Rust | 2026-12-26 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 10 | **LewisOrton/tailremote** | 17,544★ · 25d | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **codeWithNitish01/OpenUltron** | +2,815★/7d · 爆发 136.78% | C 38 | Python | 2026-12-26 | Your own voice AI assistant for Windows and Android, for $0. Talk to i |
| 2 | **LewisOrton/tailremote** | +7,160★/7d · 爆发 68.95% | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 3 | **Koimsurai/Arke** | +7,489★/7d · 爆发 36.69% | D 25 | Rust | 2026-12-26 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 4 | **gelenmedya/rustyfiles** | +3,982★/7d · 爆发 20.66% | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **twobirdsfly/Hentai-Park** | +3,659★/7d · 爆发 16.79% | C 37 | TypeScript | 2026-12-26 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **ersinkoc/phonebox** | +2,591★/7d · 爆发 14.87% | C 40 | JavaScript | 2026-12-26 | Turn an old Android phone into a desk panel and touch control deck for |
| 7 | **magnitudedev/magnitude** | +3,181★/7d · 爆发 14.26% | C 34 | Rust | 2026-12-26 | Open source inference engine that spreads models across your GPU, RAM, |
| 8 | **janestreet/agent_skills** | +2,600★/7d · 爆发 13.57% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |
| 9 | **anefzaoui/misterdownloadmanager** | +3,265★/7d · 爆发 13.55% | C 34 | Rust | 2026-12-26 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 10 | **amosblomqvist/learnharness** | +2,153★/7d · 爆发 12.52% | D 28 | TypeScript | 2026-12-26 | Agent harness for learning difficult things. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stablyai/orca** | +17,830★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 2 | **mattpocock/skills** | +9,759★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 3 | **colbymchenry/codegraph** | +8,279★ | C 32 | TypeScript | 2026-12-26 | Pre-indexed code knowledge graph, auto syncs on code changes, for Clau |
| 4 | **Koimsurai/Arke** | +7,489★ | D 25 | Rust | 2026-12-26 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 5 | **LewisOrton/tailremote** | +7,160★ | C 36 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 6 | **deepseek-ai/deepseek-harness** | +6,486★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 7 | **Ebony-Vinyl/dsh-our-free-model** | +4,780★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-26 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 8 | **DietrichGebert/ponytail** | +4,114★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 9 | **gelenmedya/rustyfiles** | +3,982★ | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 10 | **KnifeLemon/Filee** | +3,758★ | C 32 | C# | 2026-12-25 | Free, open-source file converter. Convert 300+ formats offline by drag |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 15305c/100p/3a ⚠截断 | C 39 | TypeScript | 2026-12-26 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 15079c/100p/23a ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9747c/100p/47a ⚠截断 | B 50 ⚠关注比异常 | TypeScript | 2026-12-26 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 6079c/100p/40a ⚠截断 | D 28 | Rust | 2026-12-26 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **HakanSeven12/OpenCADStudio** | 5707c/100p/10a ⚠截断 | C 46 | Rust | 2026-12-26 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 6 | **yetone/magpie** | 5371c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-26 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 7 | **l0ng-ai/openidea** | 4977c/100p/21a ⚠截断 | C 39 | TypeScript | 2026-12-26 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **milind-soni/OpenMausBot** | 4233c/100p/17a ⚠截断 | C 46 | TypeScript | 2026-12-26 | Open-source Grok Bot alternative with a virtual machine that bots can  |
| 9 | **Niko1221/Strata** | 4092c/100p/43a ⚠截断 | C 37 | C++ | 2026-12-25 | Big AI models on any consumer hardware: one-click install for Windows  |
| 10 | **openbot-hub/openbot** | 4053c/97p/8a (bot 3/100) ⚠截断 | C 36 | TypeScript | 2026-12-26 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 358,049★ | D 25 | Shell | 2026-12-23 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 300,729★ | C 35 | TypeScript | 2026-12-26 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 243,319★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **DietrichGebert/ponytail** | 220,090★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **stablyai/orca** | 215,219★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-26 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **ultraworkers/claw-code** | 194,056★ | B 65 | Rust | 2026-12-26 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 146,788★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 145,940★ | C 48 | TypeScript | 2026-12-26 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 136,080★ | C 43 | Python | 2026-12-26 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 133,891★ | D 25 | JavaScript | 2026-12-26 | Agent skills that give coding agents taste: art direction, reference i |