# GitHub 热度项目排行榜

> 生成时间 **2027-01-01 07:31** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 48,269★ · 17d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 303,390★ · 141d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **the-shop/mitnc** | 其他（未归类） | 26,662★ · 13d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 4 | **morluto/rea** | MCP 服务 | 518,328★ · 262d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 5 | **DeadInternetStudios/wet-pixels** | 游戏引擎 | 3,805★ · 2d | D 21 | Python | 2026-12-31 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 6 | **anomalyco/blood** | 其他（未归类） | 32,431★ · 20d | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 7 | **wrong-nebula/sculta** | MCP 服务 | 43,082★ · 30d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 8 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 87,306★ · 68d | D 15 ⚠关注比异常 | Dart | 2026-12-31 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 9 | **DietrichGebert/ponytail** | 其他（未归类） | 223,220★ · 203d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 10 | **mattpocock/skills** | 其他（未归类） | 363,570★ · 332d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | 其他（未归类） | +22,791★/7d · 爆发 236.42% | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 2 | **libracoder/kiri** | 其他（未归类） | +7,279★/7d · 爆发 57.50% | C 31 | Rust | 2026-12-31 | A drop-in Rust container runtime and free Docker alternative, with ful |
| 3 | **Leonxlnx/cinetic** | 其他（未归类） | +4,950★/7d · 爆发 41.30% | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 4 | **mrnote-ai/MRNote** | 其他（未归类） | +1,203★/7d · 爆发 31.74% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 5 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +6,132★/7d · 爆发 30.22% | C 40 | TypeScript | 2026-12-31 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **LewisOrton/tailremote** | 其他（未归类） | +4,693★/7d · 爆发 29.03% | C 36 ⚠关注比异常 | C | 2026-12-31 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **artemnovitckii/claude-animation-skills** | 其他（未归类） | +915★/7d · 爆发 23.75% | D 28 ⚠新仓无发版 | HTML | 2026-12-14 | Sixteen Claude Code skills that make animations for reels, no footage  |
| 8 | **Koimsurai/Arke** | 其他（未归类） | +5,152★/7d · 爆发 18.02% | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **anefzaoui/misterdownloadmanager** | 其他（未归类） | +4,224★/7d · 爆发 17.34% | C 34 | Rust | 2026-12-31 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 10 | **amosblomqvist/learnharness** | 其他（未归类） | +2,928★/7d · 爆发 17.10% | D 29 | TypeScript | 2026-12-31 | Agent harness for learning difficult things. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 其他（未归类） | +26,662★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **anomalyco/blood** | 其他（未归类） | +22,791★ | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 3 | **mattpocock/skills** | 其他（未归类） | +9,256★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | +7,983★ | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-31 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **libracoder/kiri** | 其他（未归类） | +7,279★ | C 31 | Rust | 2026-12-31 | A drop-in Rust container runtime and free Docker alternative, with ful |
| 6 | **DietrichGebert/ponytail** | 其他（未归类） | +6,781★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +6,132★ | C 40 | TypeScript | 2026-12-31 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **Koimsurai/Arke** | 其他（未归类） | +5,152★ | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **Leonxlnx/cinetic** | 其他（未归类） | +4,950★ | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 10 | **Niko1221/Strata** | 其他（未归类） | +4,766★ | C 39 | C++ | 2026-12-31 | Big AI models on any consumer hardware: one-click install for Windows  |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 22033c/100p/3a ⚠截断 | C 39 | JavaScript | 2026-12-31 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 20151c/98p/24a (bot 2/100) ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2026-12-31 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9554c/100p/45a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-31 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | 8621c/100p/32a ⚠截断 | D 29 | Rust | 2026-12-31 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 其他（未归类） | 7256c/100p/8a ⚠截断 | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 6 | **badlogic/pi-mono** | 编码智能体 | 6340c/100p/41a ⚠截断 | C 45 | TypeScript | 2026-12-31 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 7 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 6375c/100p/13a ⚠截断 | C 46 | Rust | 2026-12-31 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 8 | **anomalyco/opencode** | 编码智能体 | 5754c/72p/38a (bot 28/100) ⚠截断 | C 46 | Rust | 2026-12-31 | The open source coding agent. |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 5569c/100p/25a ⚠截断 | C 39 | TypeScript | 2026-12-31 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **symfony/symfony** | Web 框架 | 5024c/100p/20a ⚠截断 | A 71 | PHP | 2026-12-31 | The Symfony PHP framework |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 363,570★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 303,390★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 244,305★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 238,342★ | C 46 | Rust | 2026-12-31 | The open source coding agent. |
| 5 | **stablyai/orca** | 其他（未归类） | 228,241★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-31 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **DietrichGebert/ponytail** | 其他（未归类） | 223,220★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,027★ | B 65 | Rust | 2026-12-31 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 192,059★ | C 37 | Go | 2026-12-31 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,856★ | B 62 | Python | 2026-12-31 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,531★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 100 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,269★ · 17d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 87,306★ · 68d | D 15 ⚠关注比异常 | Dart | 2026-12-31 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 10,135★ · 18d | C 45 | JavaScript | 2026-12-31 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 131,758★ · 311d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 15,534★ · 45d | D 28 | Python | 2026-12-31 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 92,007★ · 272d | C 47 | JavaScript | 2026-12-31 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,179★ · 343d | C 39 | Python | 2026-12-31 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,223★ · 356d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,394★ · 64d | B 59 | Kotlin | 2026-12-31 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **kajisho5/ffmpeg-skill** | 19,750★ · 120d | C 37 ⚠关注比异常 | Rust | 2026-12-31 | Video editing for AI agents: say what should change, one call makes it |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | +2,148★/7d · 爆发 1.67% | C 45 | TypeScript | 2026-12-31 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **openai/codex** | +1,318★/7d · 爆发 0.94% | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 3 | **Codium-ai/pr-agent** | +162★/7d · 爆发 0.94% | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 4 | **anthropics/claude-code** | +1,226★/7d · 爆发 0.77% | C 48 | TypeScript | 2026-12-31 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **cline/cline** | +406★/7d · 爆发 0.56% | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 6 | **oraios/serena** | +158★/7d · 爆发 0.49% | D 24 | Python | 2026-12-28 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 7 | **charmbracelet/crush** | +134★/7d · 爆发 0.45% | C 34 | Go | 2026-12-31 | Glamourous agentic coding for all 💘 |
| 8 | **block/goose** | +247★/7d · 爆发 0.42% | C 42 | Rust | 2026-12-31 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **continuedev/continue** | +136★/7d · 爆发 0.37% | C 39 | TypeScript | 2026-12-31 | open-source coding agent |
| 10 | **zed-industries/zed** | +351★/7d · 爆发 0.36% | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | +2,148★ | C 45 | TypeScript | 2026-12-31 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **openai/codex** | +1,318★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 3 | **anthropics/claude-code** | +1,226★ | C 48 | TypeScript | 2026-12-31 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 4 | **cline/cline** | +406★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 5 | **zed-industries/zed** | +351★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | +256★ | C 44 | TypeScript | 2026-12-31 | 🙌 OpenHands: AI-Driven Development |
| 7 | **block/goose** | +247★ | C 42 | Rust | 2026-12-31 | an open source, extensible AI agent that goes beyond code suggestions  |
| 8 | **google-gemini/gemini-cli** | +192★ | C 46 | TypeScript | 2026-12-31 | An open-source AI agent that brings the power of Gemini directly into  |
| 9 | **Codium-ai/pr-agent** | +162★ | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 10 | **oraios/serena** | +158★ | D 24 | Python | 2026-12-28 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 6340c/100p/41a ⚠截断 | C 45 | TypeScript | 2026-12-31 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 5754c/72p/38a (bot 28/100) ⚠截断 | C 46 | Rust | 2026-12-31 | The open source coding agent. |
| 3 | **openai/codex** | 1355c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 502c/100p/20a ⚠截断 | C 34 | Go | 2026-12-31 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 230c/99p/71a (bot 1/100) ⚠截断 | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 354c/70p/32a (bot 30/100) ⚠截断 | C 44 | TypeScript | 2026-12-31 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 41c/91p/62a (bot 9/100) ⚠截断 | C 46 | TypeScript | 2026-12-31 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 106c/87p/57a (bot 13/100) ⚠截断 | C 42 | Rust | 2026-12-31 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 21c/97p/66a (bot 3/100) ⚠截断 | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 17c/91p/62a (bot 9/100) ⚠截断 | C 36 | Python | 2026-12-30 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 238,342★ | C 46 | Rust | 2026-12-31 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 161,123★ | C 48 | TypeScript | 2026-12-31 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,862★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 130,907★ | C 45 | TypeScript | 2026-12-31 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,492★ | C 46 | TypeScript | 2026-12-31 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,973★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,792★ | C 44 | TypeScript | 2026-12-31 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,472★ | C 40 | TypeScript | 2026-12-30 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,431★ | C 42 | Rust | 2026-12-31 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,663★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,270★ · 17d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 87,306★ · 68d | D 15 ⚠关注比异常 | Dart | 2026-12-31 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 10,135★ · 18d | C 45 | JavaScript | 2026-12-31 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 131,758★ · 311d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 8,441★ · 22d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2026-12-31 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 92,007★ · 272d | C 47 | JavaScript | 2026-12-31 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 89,179★ · 343d | C 39 | Python | 2026-12-31 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 79,224★ · 356d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,394★ · 64d | B 59 | Kotlin | 2026-12-31 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 45,083★ · 275d | C 45 | Python | 2026-12-30 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ag2ai/ag2** | +39★/7d · 爆发 0.76% | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 2 | **openai/openai-agents-python** | +215★/7d · 爆发 0.68% | B 52 | Python | 2026-12-31 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **pydantic/pydantic-ai** | +103★/7d · 爆发 0.47% | C 46 | Python | 2026-12-31 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 4 | **mastra-ai/mastra** | +121★/7d · 爆发 0.40% | C 41 | TypeScript | 2026-12-31 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 5 | **VoltAgent/voltagent** | +44★/7d · 爆发 0.39% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 6 | **crewAIInc/crewAI** | +212★/7d · 爆发 0.34% | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **langchain-ai/langchain** | +305★/7d · 爆发 0.20% | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 8 | **microsoft/JARVIS** | +52★/7d · 爆发 0.20% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **agno-agi/agno** | +83★/7d · 爆发 0.19% | C 42 | Python | 2026-12-31 | The proactive agent platform |
| 10 | **camel-ai/camel** | +26★/7d · 爆发 0.14% | C 30 | Python | 2026-12-30 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +305★ | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 2 | **openai/openai-agents-python** | +215★ | B 52 | Python | 2026-12-31 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **crewAIInc/crewAI** | +212★ | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 4 | **Significant-Gravitas/AutoGPT** | +168★ | B 62 | Python | 2026-12-31 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 5 | **mastra-ai/mastra** | +121★ | C 41 | TypeScript | 2026-12-31 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 6 | **pydantic/pydantic-ai** | +103★ | C 46 | Python | 2026-12-31 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 7 | **FoundationAgents/MetaGPT** | +92★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 8 | **agno-agi/agno** | +83★ | C 42 | Python | 2026-12-31 | The proactive agent platform |
| 9 | **microsoft/JARVIS** | +52★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **VoltAgent/voltagent** | +44★ | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2028c/91p/30a (bot 9/100) ⚠截断 | C 46 | Python | 2026-12-31 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1532c/90p/7a (bot 10/100) ⚠截断 | C 41 | TypeScript | 2026-12-31 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 907c/99p/7a (bot 1/100) ⚠截断 | B 62 | Python | 2026-12-31 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 427c/89p/3a (bot 11/100) ⚠截断 | B 52 | Python | 2026-12-31 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 154c/91p/63a (bot 9/100) ⚠截断 | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 6 | **crewAIInc/crewAI** | 193c/100p/42a ⚠截断 | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | 172c/100p/48a ⚠截断 | C 42 | Python | 2026-12-31 | The proactive agent platform |
| 8 | **ag2ai/ag2** | 92c/96p/47a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-30 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/61p/48a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/46p/29a | C 30 | Python | 2026-12-30 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,856★ | B 62 | Python | 2026-12-31 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,409★ | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,903★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,440★ | C 46 | Python | 2026-12-31 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,668★ | C 42 | Python | 2026-12-31 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,716★ | B 52 | Python | 2026-12-31 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,450★ | C 41 | TypeScript | 2026-12-31 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,033★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,371★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 22,030★ | C 46 | Python | 2026-12-31 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 124 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 48,270★ · 17d | C 35 | Python | 2026-12-30 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 518,328★ · 262d | B 58 | TypeScript | 2026-12-30 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 43,082★ · 30d | C 32 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 332,694★ · 348d | C 36 | JavaScript | 2026-12-31 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 60,961★ · 85d | B 57 | Go | 2026-12-31 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 167,553★ · 273d | C 33 | Python | 2026-12-30 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **Panniantong/Agent-Reach** | 131,759★ · 311d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 8 | **erkamyaman/rust-anything** | 19,008★ · 46d | C 39 | Rust | 2026-12-31 | Rewrite your app in Rust, piece by piece, checked against the original |
| 9 | **paperclipai/paperclip** | 125,941★ · 305d | C 38 | TypeScript | 2026-12-31 | The open-source app everyone uses to manage agents at work |
| 10 | **gary23w/f-ck_data_brokers** | 14,788★ · 36d | D 25 ⚠新仓无发版 | Python | 2026-12-31 | f*ck_data_brokers.py is a free, open-source Python script that sends o |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/inspector** | +96★/7d · 爆发 0.83% | C 47 | TypeScript | 2026-12-31 | Deterministic testing tools for MCP servers |
| 2 | **upstash/context7** | +541★/7d · 爆发 0.81% | C 33 | TypeScript | 2026-12-31 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | +302★/7d · 爆发 0.73% | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **PrefectHQ/fastmcp** | +205★/7d · 爆发 0.71% | C 40 | Python | 2026-12-31 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 5 | **LaurieWired/GhidraMCP** | +83★/7d · 爆发 0.67% | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |
| 6 | **activepieces/activepieces** | +163★/7d · 爆发 0.62% | C 44 | TypeScript | 2026-12-31 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **tavily-ai/tavily-mcp** | +15★/7d · 爆发 0.59% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 8 | **awslabs/mcp** | +54★/7d · 爆发 0.54% | B 52 | Python | 2026-12-31 | Open source MCP Servers for AWS |
| 9 | **modelcontextprotocol/servers** | +493★/7d · 爆发 0.53% | C 46 | TypeScript | 2026-12-31 | Model Context Protocol Reference Servers |
| 10 | **anthropics/anthropic-quickstarts** | +112★/7d · 爆发 0.49% | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **upstash/context7** | +541★ | C 33 | TypeScript | 2026-12-31 | Context7 Platform -- Up-to-date docs for AI agents |
| 2 | **modelcontextprotocol/servers** | +493★ | C 46 | TypeScript | 2026-12-31 | Model Context Protocol Reference Servers |
| 3 | **microsoft/playwright-mcp** | +302★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **PrefectHQ/fastmcp** | +205★ | C 40 | Python | 2026-12-31 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 5 | **activepieces/activepieces** | +163★ | C 44 | TypeScript | 2026-12-31 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 6 | **github/github-mcp-server** | +148★ | C 44 | Go | 2026-12-31 | GitHub's official MCP Server |
| 7 | **anthropics/anthropic-quickstarts** | +112★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **modelcontextprotocol/inspector** | +96★ | C 47 | TypeScript | 2026-12-31 | Deterministic testing tools for MCP servers |
| 9 | **LaurieWired/GhidraMCP** | +83★ | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |
| 10 | **GLips/Figma-Context-MCP** | +76★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 809c/100p/38a ⚠截断 | C 40 | Python | 2026-12-31 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/inspector** | 549c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-31 | Deterministic testing tools for MCP servers |
| 3 | **activepieces/activepieces** | 498c/97p/23a (bot 3/100) ⚠截断 | C 44 | TypeScript | 2026-12-31 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 4 | **modelcontextprotocol/servers** | 525c/93p/1a (bot 7/100) ⚠截断 | C 46 | TypeScript | 2026-12-31 | Model Context Protocol Reference Servers |
| 5 | **upstash/context7** | 158c/80p/17a (bot 20/100) ⚠截断 | C 33 | TypeScript | 2026-12-31 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 203c/96p/31a (bot 4/100) ⚠截断 | C 38 | Go | 2026-12-31 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **awslabs/mcp** | 53c/96p/63a (bot 4/100) ⚠截断 | B 52 | Python | 2026-12-31 | Open source MCP Servers for AWS |
| 8 | **mcp-use/mcp-use** | 19c/88p/31a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 9 | **github/github-mcp-server** | 45c/93p/42a (bot 7/100) ⚠截断 | C 44 | Go | 2026-12-31 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 51c/66p/35a (bot 19/85) | C 42 | TypeScript | 2026-12-30 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,345★ | C 46 | TypeScript | 2026-12-31 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 67,215★ | C 33 | TypeScript | 2026-12-31 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,722★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,672★ | C 44 | Go | 2026-12-31 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,190★ | C 40 | Python | 2026-12-31 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,414★ | C 44 | TypeScript | 2026-12-31 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,907★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,403★ | C 38 | Go | 2026-12-31 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,520★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,595★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 70 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 167,553★ · 273d | C 33 | Python | 2026-12-30 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,864★ · 359d | C 33 | Python | 2026-12-31 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 41,427★ · 245d | C 36 | Python | 2026-12-28 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 28,093★ · 185d | D 29 | Rust | 2026-12-31 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **KrisWuli006/k-graph-saas** | 1,948★ · 22d | D 18 | Python | 2026-12-31 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 6 | **mirabase/mirabase** | 2,213★ · 25d | D 25 | TypeScript | 2026-12-31 | Open-source memory and context system for AI agents: files in, context |
| 7 | **gogoymh/ontology-anything** | 1,989★ · 26d | C 40 | Rust | 2026-12-28 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 8 | **ConardLi/garden-skills** | 17,312★ · 255d | C 33 | JavaScript | 2026-12-13 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 9 | **RyanCodrai/turbovec** | 17,624★ · 281d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 10 | **rocketride-org/rocketride-server** | 19,763★ · 324d | B 58 ⚠关注比异常 | Python | 2026-12-31 | RocketRide is an open source AI meta-harness with the only enterprise- |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +148★/7d · 爆发 0.57% | D 29 | Python | 2026-12-31 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **Mintplex-Labs/anything-llm** | +279★/7d · 爆发 0.40% | C 35 | JavaScript | 2026-12-31 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 3 | **OSU-NLP-Group/HippoRAG** | +15★/7d · 爆发 0.36% | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 4 | **langgenius/dify** | +577★/7d · 爆发 0.35% | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 5 | **run-llama/llama_index** | +187★/7d · 爆发 0.35% | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **langchain-ai/langchain** | +305★/7d · 爆发 0.20% | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 7 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | +577★ | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | +305★ | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 3 | **Mintplex-Labs/anything-llm** | +279★ | C 35 | JavaScript | 2026-12-31 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 4 | **run-llama/llama_index** | +187★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 5 | **HKUDS/RAG-Anything** | +148★ | D 29 | Python | 2026-12-31 | "RAG-Anything: All-in-One RAG Framework" |
| 6 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 7 | **OSU-NLP-Group/HippoRAG** | +15★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 8 | **infiniflow/ragflow** | +0★ | C 41 | Go | 2026-12-31 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1165c/99p/48a (bot 1/100) ⚠截断 | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 965c/98p/57a (bot 2/100) ⚠截断 | C 41 | Go | 2026-12-31 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 154c/91p/63a (bot 9/100) ⚠截断 | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 242c/89p/66a (bot 11/100) ⚠截断 | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 236c/100p/43a ⚠截断 | C 35 | JavaScript | 2026-12-31 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **HKUDS/RAG-Anything** | 223c/100p/43a ⚠截断 | D 29 | Python | 2026-12-31 | "RAG-Anything: All-in-One RAG Framework" |
| 7 | **run-llama/llama_index** | 38c/97p/77a (bot 3/100) ⚠截断 | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 8 | **gomate-community/TrustRAG** | 13c/7p/7a | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 164,046★ | C 50 | Python | 2026-12-31 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,409★ | B 51 | Python | 2026-12-31 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 97,467★ | C 41 | Go | 2026-12-31 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,845★ | C 35 | JavaScript | 2026-12-31 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,422★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,357★ | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,898★ | D 29 | Python | 2026-12-31 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,215★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,287★ | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 79 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **jesdga95/basalt** | 11,433★ · 87d | C 49 | C++ | 2026-12-31 | Local inference engine optimized for NVIDIA Blackwell |
| 2 | **Covex-Code/covex-neuron** | 3,416★ · 27d | C 48 ⚠新仓无发版 | Python | 2026-12-31 | Performance-engineered production LLM inference engine and NKI kernel  |
| 3 | **FareedKhan-dev/kimi-k3-in-c** | 13,813★ · 153d | C 34 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 4 | **oy-ai/konyok** | 817★ · 10d | D 13 | Rust | 2026-12-30 | Local LLM inference engine in Rust for Macs with Apple silicon. More t |
| 5 | **bojieli/ai-infra-book** | 9,155★ · 132d | D 25 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **ZackO2o/WenFeng** | 614★ · 10d | B 59 | Rust | 2026-12-31 | Zero-dependency Rust + CUDA engine for running 552B DeepSeek-V4.1-Flas |
| 7 | **mw00/MayaEngine** | 4,624★ · 87d | C 45 | C++ | 2026-12-31 | An inference engine that runs large language models locally on NVIDIA, |
| 8 | **incoai/splash** | 5,534★ · 105d | C 36 | C++ | 2026-12-28 | A local inference engine for Apple silicon, built around the model. |
| 9 | **sfumato-ai/seppia** | 1,358★ · 30d | C 42 | C++ | 2026-12-31 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 10 | **drumih/turbo-fieldfare** | 7,516★ · 168d | D 24 | Swift | 2026-12-27 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **lm-sys/FastChat** | +258★/7d · 爆发 0.66% | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 2 | **jmorganca/ollama-js** | +24★/7d · 爆发 0.54% | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 3 | **EricLBuehler/mistral.rs** | +43★/7d · 爆发 0.54% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 4 | **sgl-project/sglang** | +213★/7d · 爆发 0.53% | B 56 | Python | 2026-12-31 | SGLang is a high-performance serving framework for large language mode |
| 5 | **kvcache-ai/ktransformers** | +99★/7d · 爆发 0.50% | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 6 | **vllm-project/vllm** | +454★/7d · 爆发 0.46% | B 58 | Python | 2026-12-31 | A high-throughput and memory-efficient inference and serving engine fo |
| 7 | **ollama/ollama** | +788★/7d · 爆发 0.41% | C 37 | Go | 2026-12-31 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 8 | **ggml-org/llama.cpp** | +560★/7d · 爆发 0.40% | B 55 | C++ | 2026-12-31 | LLM inference in C/C++ |
| 9 | **open-webui/open-webui** | +550★/7d · 爆发 0.34% | C 48 | Svelte | 2026-12-31 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 10 | **mlc-ai/web-llm** | +46★/7d · 爆发 0.24% | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | +788★ | C 37 | Go | 2026-12-31 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **ggml-org/llama.cpp** | +560★ | B 55 | C++ | 2026-12-31 | LLM inference in C/C++ |
| 3 | **open-webui/open-webui** | +550★ | C 48 | Svelte | 2026-12-31 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **vllm-project/vllm** | +454★ | B 58 | Python | 2026-12-31 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **lm-sys/FastChat** | +258★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 6 | **sgl-project/sglang** | +213★ | B 56 | Python | 2026-12-31 | SGLang is a high-performance serving framework for large language mode |
| 7 | **mudler/LocalAI** | +115★ | C 38 | Go | 2026-12-31 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **kvcache-ai/ktransformers** | +99★ | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 9 | **mlc-ai/web-llm** | +46★ | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 10 | **EricLBuehler/mistral.rs** | +43★ | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2991c/100p/59a ⚠截断 | B 56 | Python | 2026-12-31 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2297c/100p/65a ⚠截断 | B 58 | Python | 2026-12-31 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 1964c/84p/17a (bot 16/100) ⚠截断 | C 38 | Go | 2026-12-31 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 956c/100p/78a ⚠截断 | B 55 | C++ | 2026-12-31 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 957c/100p/11a ⚠截断 | C 48 | Svelte | 2026-12-31 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 279c/99p/45a (bot 1/100) ⚠截断 | C 37 | Go | 2026-12-31 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 26c/97p/35a (bot 1/98) | D 24 | Python | 2026-12-31 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **EricLBuehler/mistral.rs** | 1c/56p/21a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 9 | **jmorganca/ollama-js** | 6c/44p/21a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 10 | **mlc-ai/web-llm** | 6c/31p/25a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 192,059★ | C 37 | Go | 2026-12-31 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,621★ | C 48 | Svelte | 2026-12-31 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 141,441★ | B 55 | C++ | 2026-12-31 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,966★ | B 58 | Python | 2026-12-31 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,334★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,256★ | C 38 | Go | 2026-12-31 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,781★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,357★ | B 56 | Python | 2026-12-31 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,551★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 27,034★ | D 19 | C++ | 2026-12-31 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 126 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 98,562★ · 292d | C 32 | TypeScript | 2026-12-27 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,227★ · 271d | C 34 | Python | 2026-12-31 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 28,093★ · 185d | D 29 | Rust | 2026-12-31 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,581★ · 52d | C 33 | TypeScript | 2026-12-31 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **TencentCloud/TencentDB-Agent-Memory** | 31,771★ · 269d | D 24 | TypeScript | 2026-12-31 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 6 | **rohitg00/agentmemory** | 31,219★ · 310d | C 36 | TypeScript | 2026-12-31 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 7 | **mirabase/mirabase** | 2,213★ · 25d | D 25 | TypeScript | 2026-12-31 | Open-source memory and context system for AI agents: files in, context |
| 8 | **TencentCloud/Octop** | 14,153★ · 177d | C 42 | Python | 2026-12-31 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 9 | **deeplethe/utopia** | 8,321★ · 147d | C 46 | Rust | 2026-12-31 | World's first open-source enterprise world model. |
| 10 | **StarTrail-org/PixelRAG** | 11,485★ · 217d | D 25 | Python | 2026-12-26 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginnin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +814★/7d · 爆发 1.16% | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **memvid/memvid** | +65★/7d · 爆发 0.37% | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 3 | **run-llama/llama_index** | +187★/7d · 爆发 0.35% | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 4 | **letta-ai/letta** | +59★/7d · 爆发 0.23% | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 5 | **deepset-ai/haystack** | +51★/7d · 爆发 0.19% | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 6 | **pingcap/tidb** | +23★/7d · 爆发 0.06% | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +814★ | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +187★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 3 | **memvid/memvid** | +65★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 4 | **letta-ai/letta** | +59★ | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 5 | **deepset-ai/haystack** | +51★ | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 6 | **pingcap/tidb** | +23★ | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **langchain-ai/langmem** | +9★ | D 22 | Python | 2026-12-14 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 242c/89p/66a (bot 11/100) ⚠截断 | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 2 | **pingcap/tidb** | 260c/70p/27a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 3 | **run-llama/llama_index** | 38c/97p/77a (bot 3/100) ⚠截断 | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 4 | **mem0ai/mem0** | 3c/100p/44a ⚠截断 | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/14p/13a (bot 1/15) | D 22 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/4p/3a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **getzep/zep-python** | 0c/1p/1a | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |
| 8 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,234★ | D 29 | Python | 2026-12-30 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,422★ | C 40 | Python | 2026-12-30 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,908★ | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,357★ | C 43 | Python | 2026-12-31 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,879★ | C 32 | - | 2026-10-18 | Build stateful agents: AI that can learn and self-improve over time. |
| 6 | **memvid/memvid** | 17,585★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,839★ | D 22 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 37 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 84 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 28,093★ · 185d | D 29 | Rust | 2026-12-31 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **TencentCloud/TencentDB-Agent-Memory** | 31,771★ · 269d | D 24 | TypeScript | 2026-12-31 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 3 | **KrisWuli006/k-graph-saas** | 1,948★ · 22d | D 18 | Python | 2026-12-31 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 4 | **ARahim3/DigUp** | 7,234★ · 85d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 5 | **RyanCodrai/turbovec** | 17,624★ · 281d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 6 | **DeployNet552/privategpt** | 589★ · 10d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | PrivateGPT is a local question-answering tool that lets you chat with  |
| 7 | **Hemantdong9179/weaviate** | 588★ · 10d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Weaviate is an open-source vector database for semantic and hybrid sea |
| 8 | **pixeldev52/redis-vector** | 587★ · 10d | D 0 ⚠新仓无发版 | Rust | 2026-12-31 | Indexes and queries vector embeddings alongside JSON and hash data dir |
| 9 | **nodeloud87/marqo** | 584★ · 10d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Marqo; open-source tensor search engine for vector and multimodal retr |
| 10 | **chroy66/pgvector** | 582★ · 10d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | Open-source vector similarity search for Postgres, from the pgvector p |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +80★/7d · 爆发 0.22% | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +51★/7d · 爆发 0.21% | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 3 | **opensearch-project/OpenSearch** | +24★/7d · 爆发 0.17% | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 4 | **chroma-core/chroma** | +45★/7d · 爆发 0.15% | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 5 | **weaviate/weaviate** | +21★/7d · 爆发 0.12% | C 35 | Go | 2026-12-31 | Weaviate is an open-source vector database that stores both objects an |
| 6 | **milvus-io/milvus** | +51★/7d · 爆发 0.11% | C 35 | Go | 2026-12-31 | Milvus is a high-performance, cloud-native vector database built for s |
| 7 | **pingcap/tidb** | +23★/7d · 爆发 0.06% | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 8 | **elastic/elasticsearch** | +42★/7d · 爆发 0.05% | B 69 | Java | 2026-12-31 | Free and Open Source, Distributed, RESTful Search Engine |
| 9 | **redis/redis** | +19★/7d · 爆发 0.02% | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +80★ | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **milvus-io/milvus** | +51★ | C 35 | Go | 2026-12-31 | Milvus is a high-performance, cloud-native vector database built for s |
| 3 | **pgvector/pgvector** | +51★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 4 | **chroma-core/chroma** | +45★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 5 | **elastic/elasticsearch** | +42★ | B 69 | Java | 2026-12-31 | Free and Open Source, Distributed, RESTful Search Engine |
| 6 | **opensearch-project/OpenSearch** | +24★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 7 | **pingcap/tidb** | +23★ | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 8 | **weaviate/weaviate** | +21★ | C 35 | Go | 2026-12-31 | Weaviate is an open-source vector database that stores both objects an |
| 9 | **redis/redis** | +19★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 10 | **mongodb/mongo** | +11★ | C 46 | C++ | 2026-12-31 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1641c/93p/34a (bot 7/100) ⚠截断 | B 69 | Java | 2026-12-31 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1019c/100p/8a ⚠截断 | C 35 | Go | 2026-12-31 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 929c/13p/7a | C 46 | C++ | 2026-12-31 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 506c/98p/39a (bot 2/100) ⚠截断 | C 35 | Go | 2026-12-31 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 276c/96p/51a (bot 4/100) ⚠截断 | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **pingcap/tidb** | 260c/70p/27a (bot 30/100) ⚠截断 | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **redis/redis** | 45c/100p/58a ⚠截断 | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 8 | **opensearch-project/OpenSearch** | 125c/96p/48a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |
| 9 | **chroma-core/chroma** | 0c/100p/70a ⚠截断 | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 108c/12p/9a | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,719★ | B 69 | Java | 2026-12-31 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,241★ | B 64 | C | 2026-12-30 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,973★ | C 35 | Go | 2026-12-31 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,908★ | C 40 | Go | 2026-12-31 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,253★ | C 30 | Rust | 2026-12-31 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,988★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,853★ | C 46 | C++ | 2026-12-31 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,164★ | D 25 | C | 2026-12-30 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,023★ | C 35 | Go | 2026-12-31 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,209★ | C 46 | Java | 2026-12-30 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 100 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,157★ · 3d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **OpenMontageInc/OpenMontage** | 92,260★ · 278d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 3 | **PopostAI/popost** | 14,047★ · 43d | D 9 | TypeScript | 2026-12-31 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 4 | **op7418/guizang-ppt-skill** | 31,926★ · 253d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 5 | **sfumato-ai/tela** | 3,529★ · 33d | C 39 | C++ | 2026-12-31 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 6 | **lukaizj/prompt-gallery** | 679★ · 8d | C 43 | JavaScript | 2026-12-31 | 27,036 AI image prompts with real previews across 14 categories & 100  |
| 7 | **HBAI-Ltd/Toonflow-app** | 26,026★ · 337d | B 51 | TypeScript | 2026-12-31 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 8 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,155★ · 80d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 9 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,488★ · 258d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 10 | **helloianneo/ian-xiaohei-illustrations** | 13,712★ · 219d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mcmonkeyprojects/SwarmUI** | +23★/7d · 爆发 0.47% | D 29 | C# | 2026-12-30 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 2 | **comfyanonymous/ComfyUI** | +606★/7d · 爆发 0.39% | C 35 | Python | 2026-12-31 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **lllyasviel/stable-diffusion-webui-forge** | +38★/7d · 爆发 0.29% | D 24 | Python | 2025-07-31 |  |
| 4 | **invoke-ai/InvokeAI** | +82★/7d · 爆发 0.28% | C 41 | Python | 2026-12-31 | Invoke is a leading creative engine that uses image and video generati |
| 5 | **black-forest-labs/flux** | +57★/7d · 爆发 0.22% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 6 | **huggingface/diffusers** | +44★/7d · 爆发 0.13% | C 49 | Python | 2026-12-31 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 7 | **lllyasviel/Fooocus** | +67★/7d · 爆发 0.12% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 8 | **AUTOMATIC1111/stable-diffusion-webui** | +95★/7d · 爆发 0.06% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 9 | **CompVis/stable-diffusion** | +27★/7d · 爆发 0.04% | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +606★ | C 35 | Python | 2026-12-31 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +95★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **invoke-ai/InvokeAI** | +82★ | C 41 | Python | 2026-12-31 | Invoke is a leading creative engine that uses image and video generati |
| 4 | **lllyasviel/Fooocus** | +67★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **black-forest-labs/flux** | +57★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 6 | **huggingface/diffusers** | +44★ | C 49 | Python | 2026-12-31 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | +38★ | D 24 | Python | 2025-07-31 |  |
| 8 | **CompVis/stable-diffusion** | +27★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 9 | **mcmonkeyprojects/SwarmUI** | +23★ | D 29 | C# | 2026-12-30 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 10 | **lllyasviel/ControlNet** | +14★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 184c/100p/60a ⚠截断 | C 35 | Python | 2026-12-31 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 168c/100p/36a ⚠截断 | C 41 | Python | 2026-12-31 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 60c/98p/53a (bot 2/100) ⚠截断 | C 49 | Python | 2026-12-31 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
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
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,531★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 154,129★ | C 35 | Python | 2026-12-31 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,626★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,185★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,216★ | C 49 | Python | 2026-12-31 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,221★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,542★ | C 41 | Python | 2026-12-31 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,385★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,119★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,223★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,157★ · 3d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **heygen-com/hyperframes** | 117,612★ · 297d | C 39 | TypeScript | 2026-12-31 | Open-source AI video editor: edit your footage, create and remake any  |
| 3 | **JuneYaooo/rea-video** | 23,278★ · 64d | C 34 ⚠新仓无发版 | Python | 2026-12-30 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 4 | **OpenMontageInc/OpenMontage** | 92,260★ · 278d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 5 | **PopostAI/popost** | 14,046★ · 43d | D 9 | TypeScript | 2026-12-31 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **doorlessai/explainer-video** | 8,277★ · 26d | C 36 ⚠新仓无发版 | HTML | 2026-12-31 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 7 | **hypit-ai/hypit** | 33,938★ · 156d | C 32 | TypeScript | 2026-12-31 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 8 | **Vincentwei1021/video-shotcraft** | 30,156★ · 166d | D 29 ⚠关注比异常 | TypeScript | 2026-12-29 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **nexu-io/opentv** | 2,984★ · 18d | B 54 | TypeScript | 2026-12-31 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 10 | **latent-spaces/brag** | 25,363★ · 199d | D 25 | Python | 2026-12-21 | You built it. Now brag. Turn the project you just created into a short |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +49★/7d · 爆发 0.39% | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +62★/7d · 爆发 0.35% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **zai-org/CogVideo** | +26★/7d · 爆发 0.19% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 4 | **hpcaitech/Open-Sora** | +35★/7d · 爆发 0.12% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Wan-Video/Wan2.1** | +62★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 2 | **NVIDIA/Cosmos** | +49★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 3 | **hpcaitech/Open-Sora** | +35★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 4 | **zai-org/CogVideo** | +26★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **Stability-AI/generative-models** | +12★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 6 | **aigc-apps/VideoX-Fun** | +7★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |
| 7 | **AILab-CVC/VideoCrafter** | +6★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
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
| 2 | **Stability-AI/generative-models** | 27,385★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,873★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,449★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,755★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,213★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,123★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,378★ | D 22 | Python | 2026-12-30 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 46 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **clipy-recorder/video-to-markdown** | 1,216★ · 26d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 2 | **repowise-dev/repowise** | 8,729★ · 284d | C 47 | Python | 2026-12-31 | More than a code graph - an open source index that joins your code to  |
| 3 | **nirholas/fresh-start** | 6,209★ · 276d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 4 | **zuhairhalawa/ReadmeProof** | 1,082★ · 66d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-30 | Check whether README instructions actually work: offline static checks |
| 5 | **tanzhiping01/CarMode** | 557★ · 34d | D 7 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 6 | **oh-my-mermaid/oh-my-mermaid** | 3,560★ · 285d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 7 | **oil-oil/beautify-github-readme** | 2,140★ · 172d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **westpoint-io/mimik** | 2,988★ · 287d | C 39 | TypeScript | 2026-12-30 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 9 | **brunnojob/reporelief** | 508★ · 56d | D 25 | JavaScript | 2026-12-31 | Turn repository maintenance into an actionable plan. Local-first CLI + |
| 10 | **agent0ai/dox** | 1,567★ · 214d | C 38 | - | 2026-09-01 | Self-documenting AGENTS.md |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +69★/7d · 爆发 0.50% | C 34 ⚠关注比异常 | TypeScript | 2026-12-31 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +21★/7d · 爆发 0.11% | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 3 | **facebook/docusaurus** | +73★/7d · 爆发 0.11% | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 4 | **rust-lang/mdBook** | +20★/7d · 爆发 0.09% | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 5 | **vuejs/vuepress** | +19★/7d · 爆发 0.08% | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 6 | **squidfunk/mkdocs-material** | +20★/7d · 爆发 0.07% | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 7 | **docsifyjs/docsify** | +16★/7d · 爆发 0.05% | C 43 | JavaScript | 2026-12-31 | 🃏 A magical documentation site generator. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | +73★ | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 2 | **fuma-nama/fumadocs** | +69★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-31 | The beautiful & flexible React.js docs framework. |
| 3 | **vuejs/vitepress** | +21★ | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 4 | **squidfunk/mkdocs-material** | +20★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 5 | **rust-lang/mdBook** | +20★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 6 | **vuejs/vuepress** | +19★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **docsifyjs/docsify** | +16★ | C 43 | JavaScript | 2026-12-31 | 🃏 A magical documentation site generator. |
| 8 | **getzola/zola** | +14★ | D 25 | Rust | 2026-12-30 | A fast static site generator in a single binary with everything built- |
| 9 | **11ty/eleventy** | +13★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-30 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **mkdocs/mkdocs** | +11★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 324c/74p/24a (bot 26/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-31 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 141c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-31 | The open source frontend for GitBook doc sites |
| 3 | **doxygen/doxygen** | 233c/56p/19a | B 51 | C++ | 2026-12-31 | Official doxygen git repository |
| 4 | **facebook/docusaurus** | 180c/80p/1a (bot 20/100) ⚠截断 | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 5 | **sphinx-doc/sphinx** | 3c/100p/44a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 6 | **readthedocs/readthedocs.org** | 49c/79p/11a (bot 5/84) | B 69 | Python | 2026-12-31 | The source code that powers readthedocs.org |
| 7 | **google/docsy** | 74c/56p/4a (bot 28/84) | B 56 | JavaScript | 2026-12-31 | Hugo theme for open source documentation |
| 8 | **docsifyjs/docsify** | 25c/40p/34a (bot 9/49) | C 43 | JavaScript | 2026-12-31 | 🃏 A magical documentation site generator. |
| 9 | **vuejs/vitepress** | 6c/39p/34a (bot 5/44) | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |
| 10 | **rust-lang/mdBook** | 36c/23p/8a (bot 1/24) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,037★ | C 38 | TypeScript | 2026-12-30 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,803★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,626★ | C 43 | JavaScript | 2026-12-31 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,171★ | C 40 | TypeScript | 2026-12-31 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,698★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,702★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,628★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,455★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,117★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-30 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,652★ | C 37 | TypeScript | 2026-12-31 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 83 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **DeadInternetStudios/wet-pixels** | 3,805★ · 2d | D 21 | Python | 2026-12-31 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python |
| 2 | **patch-gg/pixelfx** | 14,706★ · 63d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 3 | **nexu-io/opengame** | 8,277★ · 37d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-31 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 4 | **horizon-rust/horizon** | 16,455★ · 90d | B 52 | Rust | 2026-12-31 | Minecraft 26.4.1 rewritten in Rust. |
| 5 | **Donchitos/Claude-Code-Game-Studios** | 45,322★ · 323d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 6 | **shinyobjectz/raea** | 9,515★ · 75d | C 35 | TypeScript | 2026-12-31 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 7 | **cayden970207/nb3-pixel-craft** | 2,303★ · 19d | D 14 ⚠新仓无发版 | Python | 2026-12-31 | Make a pixel-art game even if you can't draw: characters, pets, places |
| 8 | **gamedev-skills/awesome-gamedev-agent-skills** | 19,787★ · 191d | C 36 | Python | 2026-12-31 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 9 | **danielwh2/ply2d** | 3,342★ · 42d | C 32 | TypeScript | 2026-12-31 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 10 | **EL4CTEO/rust-blender-mcp** | 1,858★ · 29d | C 37 | Rust | 2026-12-31 | Your blender workflows now faster |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +136★/7d · 爆发 0.44% | C 32 | JavaScript | 2026-12-31 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **playcanvas/engine** | +63★/7d · 爆发 0.36% | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 3 | **bevyengine/bevy** | +140★/7d · 爆发 0.27% | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **love2d/love** | +20★/7d · 爆发 0.22% | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 5 | **stride3d/stride** | +15★/7d · 爆发 0.19% | C 46 | C# | 2026-12-30 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 6 | **o3de/o3de** | +17★/7d · 爆发 0.17% | C 48 | C++ | 2026-12-31 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 7 | **raysan5/raylib** | +51★/7d · 爆发 0.14% | C 30 | C | 2026-12-31 | A simple and easy-to-use library to enjoy videogames programming |
| 8 | **OpenRCT2/OpenRCT2** | +20★/7d · 爆发 0.12% | C 36 | C++ | 2026-12-31 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 9 | **godotengine/godot** | +114★/7d · 爆发 0.09% | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 10 | **pixijs/pixijs** | +29★/7d · 爆发 0.06% | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **bevyengine/bevy** | +140★ | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 2 | **4ian/GDevelop** | +136★ | C 32 | JavaScript | 2026-12-31 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 3 | **godotengine/godot** | +114★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 4 | **playcanvas/engine** | +63★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 5 | **raysan5/raylib** | +51★ | C 30 | C | 2026-12-31 | A simple and easy-to-use library to enjoy videogames programming |
| 6 | **pixijs/pixijs** | +29★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 7 | **love2d/love** | +20★ | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 8 | **OpenRCT2/OpenRCT2** | +20★ | C 36 | C++ | 2026-12-31 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 9 | **o3de/o3de** | +17★ | C 48 | C++ | 2026-12-31 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 10 | **libgdx/libgdx** | +15★ | B 62 | Java | 2026-12-29 | Desktop/Android/HTML5/iOS Java game development framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 899c/97p/15a (bot 3/100) ⚠截断 | C 46 | C# | 2026-12-30 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 609c/100p/59a ⚠截断 | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **BabylonJS/Babylon.js** | 332c/99p/21a (bot 1/100) ⚠截断 | C 47 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 4 | **bevyengine/bevy** | 298c/99p/37a (bot 1/100) ⚠截断 | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **melonjs/melonJS** | 197c/100p/14a ⚠截断 | C 46 | JavaScript | 2026-12-31 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |
| 6 | **OpenRCT2/OpenRCT2** | 148c/100p/32a ⚠截断 | C 36 | C++ | 2026-12-31 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **playcanvas/engine** | 131c/100p/25a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 8 | **4ian/GDevelop** | 138c/93p/15a (bot 7/100) ⚠截断 | C 32 | JavaScript | 2026-12-31 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 9 | **pixijs/pixijs** | 30c/100p/62a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 10 | **o3de/o3de** | 71c/100p/19a ⚠截断 | C 48 | C++ | 2026-12-31 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 123,333★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 51,055★ | D 25 | Rust | 2026-12-30 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,413★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,203★ | C 30 | C | 2026-12-31 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,833★ | C 32 | JavaScript | 2026-12-31 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,916★ | C 47 | TypeScript | 2026-12-30 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,706★ | B 62 | Java | 2026-12-29 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,302★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,068★ | C 43 | C# | 2026-12-29 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,694★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 16 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **syncshort/devart-dbforge-studio-oracle-6** | 771★ · 18d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 2 | **Ann4227/ampl** | 786★ · 19d | D 10 ⚠新仓无发版 | Rust | 2026-12-31 | For Windows users who want a local music player, Ampl plays your libra |
| 3 | **Fernandob1985/micro** | 776★ · 19d | D 13 | Rust | 2026-12-31 | Tracks activity, calories and sleep with a minimalist interface in the |
| 4 | **vaxcer/vaxcer** | 378★ · 28d | C 50 ⚠新仓无发版 | Kotlin | 2026-12-31 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 5 | **pihedy/laravel-cobol** | 279★ · 30d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |
| 6 | **nocompiler-dev/h5i** | 1,076★ · 296d | C 30 | Lean | 2026-12-15 | A Rust framework for building and formally verifying applications with |
| 7 | **VinkyDev/vibestart** | 316★ · 89d | C 32 | TypeScript | 2026-12-25 | Compose a full-stack TypeScript stack and get a cutting-edge, verified |
| 8 | **Karovia/fullstack-ai-agent-roadmap** | 663★ · 196d | D 10 | - | 2026-09-07 | 🎯 从零基础到 AI Agent 全栈工程师 · 110 个详细教程 · 58 万字 · 400+ GitHub 项目精选 · Obsidi |
| 9 | **liyupi/yupi-hot-monitor** | 743★ · 308d | D 25 | TypeScript | 2026-11-23 | 2026 年编程导航 AI 编程实战新项目，基于 Node.js + Express + React + OpenRouter 的 AI 热 |
| 10 | **aws/cdk-blocks** | 420★ · 206d | C 36 | TypeScript | 2026-12-31 |  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +60★/7d · 爆发 0.21% | D 27 | Rust | 2026-12-30 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **go-chi/chi** | +24★/7d · 爆发 0.10% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 3 | **actix/actix-web** | +18★/7d · 爆发 0.07% | C 37 | Rust | 2026-12-31 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 4 | **fastify/fastify** | +25★/7d · 爆发 0.07% | C 38 | JavaScript | 2026-12-28 | Fast and low overhead web framework, for Node.js |
| 5 | **django/django** | +59★/7d · 爆发 0.07% | C 49 | Python | 2026-12-31 | The Web framework for perfectionists with deadlines. |
| 6 | **nestjs/nest** | +48★/7d · 爆发 0.06% | C 43 | TypeScript | 2026-12-31 | A progressive TypeScript framework for Node.js backends: from a small  |
| 7 | **pallets/flask** | +42★/7d · 爆发 0.06% | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 8 | **gin-gonic/gin** | +40★/7d · 爆发 0.04% | C 32 | Go | 2026-12-31 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 9 | **strapi/strapi** | +32★/7d · 爆发 0.04% | C 46 | TypeScript | 2026-12-31 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 10 | **spring-projects/spring-framework** | +25★/7d · 爆发 0.04% | A 71 | Java | 2026-12-31 | Spring Framework |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +60★ | D 27 | Rust | 2026-12-30 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **django/django** | +59★ | C 49 | Python | 2026-12-31 | The Web framework for perfectionists with deadlines. |
| 3 | **nestjs/nest** | +48★ | C 43 | TypeScript | 2026-12-31 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **pallets/flask** | +42★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 5 | **gin-gonic/gin** | +40★ | C 32 | Go | 2026-12-31 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 6 | **strapi/strapi** | +32★ | C 46 | TypeScript | 2026-12-31 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **spring-projects/spring-boot** | +31★ | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 8 | **laravel/laravel** | +25★ | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 9 | **fastify/fastify** | +25★ | C 38 | JavaScript | 2026-12-28 | Fast and low overhead web framework, for Node.js |
| 10 | **spring-projects/spring-framework** | +25★ | A 71 | Java | 2026-12-31 | Spring Framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 5024c/100p/20a ⚠截断 | A 71 | PHP | 2026-12-31 | The Symfony PHP framework |
| 2 | **rails/rails** | 1700c/100p/19a ⚠截断 | B 62 | Ruby | 2026-12-31 | Ruby on Rails |
| 3 | **nestjs/nest** | 389c/89p/38a (bot 11/100) ⚠截断 | C 43 | TypeScript | 2026-12-31 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **actix/actix-web** | 290c/84p/8a (bot 16/100) ⚠截断 | C 37 | Rust | 2026-12-31 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **strapi/strapi** | 308c/67p/43a (bot 33/100) ⚠截断 | C 46 | TypeScript | 2026-12-31 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 6 | **spring-projects/spring-boot** | 264c/67p/50a (bot 7/74) | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 7 | **valyala/fasthttp** | 178c/100p/38a ⚠截断 | C 39 | Go | 2026-12-31 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 8 | **cakephp/cakephp** | 212c/96p/17a (bot 4/100) ⚠截断 | A 72 | PHP | 2026-12-31 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 9 | **meteor/meteor** | 178c/85p/23a (bot 1/86) | C 49 | JavaScript | 2026-12-30 | Meteor, the JavaScript App Platform |
| 10 | **salvo-rs/salvo** | 187c/96p/3a (bot 4/100) ⚠截断 | C 35 | Rust | 2026-12-31 | A powerful web framework built with a simplified design. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,502★ | C 49 | Python | 2026-12-31 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,906★ | C 32 | Go | 2026-12-31 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,768★ | B 55 | Blade | 2026-12-30 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,174★ | A 72 | Java | 2026-12-30 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,546★ | C 43 | TypeScript | 2026-12-31 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,901★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,663★ | C 46 | TypeScript | 2026-12-31 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,982★ | B 58 | JavaScript | 2026-12-29 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,387★ | A 71 | Java | 2026-12-31 | Spring Framework |
| 10 | **rails/rails** | 59,304★ | B 62 | Ruby | 2026-12-31 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepseek-ai/deepseek-harness** | 303,390★ · 141d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 2 | **the-shop/mitnc** | 26,662★ · 13d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **anomalyco/blood** | 32,431★ · 20d | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 4 | **DietrichGebert/ponytail** | 223,220★ · 203d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **mattpocock/skills** | 363,570★ · 332d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **Ebony-Vinyl/dsh-our-free-model** | 103,801★ · 99d | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-31 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 7 | **stablyai/orca** | 228,241★ · 290d | C 30 ⚠关注比异常 | TypeScript | 2026-12-31 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 8 | **Niko1221/Strata** | 72,465★ · 99d | C 39 | C++ | 2026-12-31 | Big AI models on any consumer hardware: one-click install for Windows  |
| 9 | **multica-ai/andrej-karpathy-skills** | 244,305★ · 339d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 10 | **ultraworkers/claw-code** | 194,027★ · 276d | B 65 | Rust | 2026-12-31 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/blood** | +22,791★/7d · 爆发 236.42% | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 2 | **libracoder/kiri** | +7,279★/7d · 爆发 57.50% | C 31 | Rust | 2026-12-31 | A drop-in Rust container runtime and free Docker alternative, with ful |
| 3 | **Leonxlnx/cinetic** | +4,950★/7d · 爆发 41.30% | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 4 | **mrnote-ai/MRNote** | +1,203★/7d · 爆发 31.74% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 5 | **twobirdsfly/Hentai-Park** | +6,132★/7d · 爆发 30.22% | C 40 | TypeScript | 2026-12-31 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 6 | **LewisOrton/tailremote** | +4,693★/7d · 爆发 29.03% | C 36 ⚠关注比异常 | C | 2026-12-31 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **artemnovitckii/claude-animation-skills** | +915★/7d · 爆发 23.75% | D 28 ⚠新仓无发版 | HTML | 2026-12-14 | Sixteen Claude Code skills that make animations for reels, no footage  |
| 8 | **Koimsurai/Arke** | +5,152★/7d · 爆发 18.02% | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **anefzaoui/misterdownloadmanager** | +4,224★/7d · 爆发 17.34% | C 34 | Rust | 2026-12-31 | misterdownloadmanager: The ultimate open-source, clean-room download m |
| 10 | **amosblomqvist/learnharness** | +2,928★/7d · 爆发 17.10% | D 29 | TypeScript | 2026-12-31 | Agent harness for learning difficult things. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | +26,662★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **anomalyco/blood** | +22,791★ | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 3 | **mattpocock/skills** | +9,256★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **Ebony-Vinyl/dsh-our-free-model** | +7,983★ | D 30 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-31 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 5 | **libracoder/kiri** | +7,279★ | C 31 | Rust | 2026-12-31 | A drop-in Rust container runtime and free Docker alternative, with ful |
| 6 | **DietrichGebert/ponytail** | +6,781★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **twobirdsfly/Hentai-Park** | +6,132★ | C 40 | TypeScript | 2026-12-31 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **Koimsurai/Arke** | +5,152★ | D 24 | Rust | 2026-12-31 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **Leonxlnx/cinetic** | +4,950★ | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 10 | **Niko1221/Strata** | +4,766★ | C 39 | C++ | 2026-12-31 | Big AI models on any consumer hardware: one-click install for Windows  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 22033c/100p/3a ⚠截断 | C 39 | JavaScript | 2026-12-31 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 20151c/98p/24a (bot 2/100) ⚠截断 | C 30 ⚠关注比异常 | TypeScript | 2026-12-31 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9554c/100p/45a ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-31 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 8621c/100p/32a ⚠截断 | D 29 | Rust | 2026-12-31 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **anomalyco/blood** | 7256c/100p/8a ⚠截断 | D 23 | C | 2026-12-31 | A stupidly fast language for building anything. |
| 6 | **HakanSeven12/OpenCADStudio** | 6375c/100p/13a ⚠截断 | C 46 | Rust | 2026-12-31 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 7 | **l0ng-ai/openidea** | 5569c/100p/25a ⚠截断 | C 39 | TypeScript | 2026-12-31 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **yetone/magpie** | 5264c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-31 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **openbot-hub/openbot** | 4747c/96p/9a (bot 4/100) ⚠截断 | C 37 | TypeScript | 2026-12-31 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |
| 10 | **Niko1221/Strata** | 4398c/100p/49a ⚠截断 | C 39 | C++ | 2026-12-31 | Big AI models on any consumer hardware: one-click install for Windows  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 363,570★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 303,390★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 244,305★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **stablyai/orca** | 228,241★ | C 30 ⚠关注比异常 | TypeScript | 2026-12-31 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 5 | **DietrichGebert/ponytail** | 223,220★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **ultraworkers/claw-code** | 194,027★ | B 65 | Rust | 2026-12-31 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 149,889★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 146,691★ | C 48 | TypeScript | 2026-12-31 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 138,832★ | C 43 | Python | 2026-12-31 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 135,917★ | D 23 | JavaScript | 2026-12-28 | Agent skills that give coding agents taste: art direction, reference i |