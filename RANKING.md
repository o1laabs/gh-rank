# GitHub 热度项目排行榜

> 生成时间 **2026-12-30 07:40** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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

## 全部（425 个唯一仓库 + 878 个新仓） — 跨分类去重，每行标注所属分类

*分类清单 425 个成熟项目 ｜ D 榜另有 878 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 编码智能体 · AI Agent 框架 · MCP 服务 | 47,000★ · 15d | C 35 | Python | 2026-12-29 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **the-shop/mitnc** | 其他（未归类） | 26,100★ · 11d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 302,333★ · 139d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **andrew-babo/gflow4ai** | AI 图像生成 · AI 视频生成 | 2,062★ · 1d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 5 | **morluto/rea** | MCP 服务 | 515,572★ · 260d | B 61 | TypeScript | 2026-12-29 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 6 | **wrong-nebula/sculta** | MCP 服务 | 41,870★ · 28d | C 33 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 7 | **anomalyco/blood** | 其他（未归类） | 23,179★ · 18d | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 8 | **ccch1mneyyy/dsh-Go** | 编码智能体 · AI Agent 框架 | 84,704★ · 66d | D 15 ⚠关注比异常 | Dart | 2026-12-29 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 9 | **DietrichGebert/ponytail** | 其他（未归类） | 221,867★ · 201d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 10 | **mattpocock/skills** | 其他（未归类） | 360,739★ · 330d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 其他（未归类） | +26,095★/7d · 爆发 521900.00% | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **Bndrwe/bob** | 其他（未归类） | +4,901★/7d · 爆发 14414.71% | C 33 | Python | 2026-12-28 | A 3D modeling, lighting and rendering engine for AI agents. One small  |
| 3 | **context-dot-dev/blood-browser** | 其他（未归类） | +4,854★/7d · 爆发 5778.57% | D 25 | JavaScript | 2026-12-29 | A headless browser written from scratch in Blood: HTML, Markdown, scre |
| 4 | **Leonxlnx/cinetic** | 其他（未归类） | +5,292★/7d · 爆发 50.55% | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 5 | **anomalyco/blood** | 其他（未归类） | +6,013★/7d · 爆发 35.03% | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 6 | **LewisOrton/tailremote** | 其他（未归类） | +5,105★/7d · 爆发 34.42% | C 35 ⚠关注比异常 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **twobirdsfly/Hentai-Park** | 其他（未归类） | +4,229★/7d · 爆发 19.45% | C 40 | TypeScript | 2026-12-29 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **Koimsurai/Arke** | 其他（未归类） | +4,928★/7d · 爆发 18.74% | D 25 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **mrnote-ai/MRNote** | 其他（未归类） | +742★/7d · 爆发 18.22% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 10 | **janestreet/agent_skills** | 其他（未归类） | +3,266★/7d · 爆发 17.24% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 其他（未归类） | +26,095★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **Ebony-Vinyl/dsh-our-free-model** | 其他（未归类） | +12,198★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-29 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 3 | **pingdotgg/t3code** | 其他（未归类） | +7,803★ | C 50 ⚠关注比异常 | TypeScript | 2026-12-29 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **anomalyco/blood** | 其他（未归类） | +6,013★ | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 5 | **yetone/magpie** | 其他（未归类） | +5,679★ | D 26 ⚠关注比异常 | Go | 2026-12-29 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 6 | **KnifeLemon/Filee** | 其他（未归类） | +5,621★ | C 32 | C# | 2026-12-29 | Free, open-source file converter. Convert 300+ formats offline by drag |
| 7 | **DietrichGebert/ponytail** | 其他（未归类） | +5,488★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | +5,370★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **Leonxlnx/cinetic** | 其他（未归类） | +5,292★ | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 10 | **LewisOrton/tailremote** | 其他（未归类） | +5,105★ | C 35 ⚠关注比异常 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 其他（未归类） | 22048c/100p/8a ⚠截断 | C 39 | JavaScript | 2026-12-29 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 其他（未归类） | 17726c/99p/21a (bot 1/100) ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 其他（未归类） | 9641c/99p/43a (bot 1/100) ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-29 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 其他（未归类） | 8121c/100p/30a ⚠截断 | D 29 | Rust | 2026-12-29 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **badlogic/pi-mono** | 编码智能体 | 7078c/100p/38a ⚠截断 | C 45 | TypeScript | 2026-12-29 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 6 | **HakanSeven12/OpenCADStudio** | 其他（未归类） | 6449c/100p/15a ⚠截断 | C 46 | Rust | 2026-12-29 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 7 | **anomalyco/blood** | 其他（未归类） | 6266c/100p/7a ⚠截断 | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 8 | **anomalyco/opencode** | 编码智能体 | 5987c/86p/42a (bot 14/100) ⚠截断 | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 9 | **l0ng-ai/openidea** | 其他（未归类） | 5159c/100p/8a ⚠截断 | C 39 | TypeScript | 2026-12-29 | Open-source IDE with a workspace for running coding agents in parallel |
| 10 | **yetone/magpie** | 其他（未归类） | 5328c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-29 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 其他（未归类） | 360,739★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 302,333★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 243,923★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **anomalyco/opencode** | 编码智能体 | 237,626★ | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 5 | **stablyai/orca** | 其他（未归类） | 222,902★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 6 | **DietrichGebert/ponytail** | 其他（未归类） | 221,867★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 194,017★ | B 65 | Rust | 2026-12-29 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **ollama/ollama** | LLM 推理引擎 | 191,870★ | C 37 | Go | 2026-12-29 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 9 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 188,821★ | B 63 | Python | 2026-12-29 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,535★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 99 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,000★ · 15d | C 35 | Python | 2026-12-29 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 84,704★ · 66d | D 15 ⚠关注比异常 | Dart | 2026-12-29 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,718★ · 16d | C 45 | JavaScript | 2026-12-29 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 130,183★ · 309d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **microsoft/FreeHand** | 15,179★ · 43d | D 28 | Python | 2026-12-29 | The bitter lesson, applied to agent harnesses: preset workflows help w |
| 6 | **career-ops-hq/career-ops** | 91,587★ · 270d | B 50 | JavaScript | 2026-12-29 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 88,733★ · 341d | C 39 | Python | 2026-12-29 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,949★ · 354d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,318★ · 62d | B 59 | Kotlin | 2026-12-29 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 44,850★ · 273d | C 45 | Python | 2026-12-29 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | +1,196★/7d · 爆发 0.92% | C 45 | TypeScript | 2026-12-29 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | +1,847★/7d · 爆发 0.78% | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 3 | **All-Hands-AI/OpenHands** | +605★/7d · 爆发 0.63% | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 4 | **openai/codex** | +775★/7d · 爆发 0.55% | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 5 | **block/goose** | +315★/7d · 爆发 0.54% | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 6 | **oraios/serena** | +170★/7d · 爆发 0.52% | D 24 | Python | 2026-12-28 | A powerful MCP toolkit for coding, providing semantic retrieval and ed |
| 7 | **cline/cline** | +338★/7d · 爆发 0.47% | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 8 | **continuedev/continue** | +168★/7d · 爆发 0.46% | C 39 | TypeScript | 2026-12-28 | open-source coding agent |
| 9 | **anthropics/claude-code** | +735★/7d · 爆发 0.46% | C 48 | TypeScript | 2026-12-29 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 10 | **google-gemini/gemini-cli** | +486★/7d · 爆发 0.44% | C 46 | TypeScript | 2026-12-29 | An open-source AI agent that brings the power of Gemini directly into  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | +1,847★ | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 2 | **badlogic/pi-mono** | +1,196★ | C 45 | TypeScript | 2026-12-29 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **openai/codex** | +775★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **anthropics/claude-code** | +735★ | C 48 | TypeScript | 2026-12-29 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **All-Hands-AI/OpenHands** | +605★ | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 6 | **google-gemini/gemini-cli** | +486★ | C 46 | TypeScript | 2026-12-29 | An open-source AI agent that brings the power of Gemini directly into  |
| 7 | **zed-industries/zed** | +404★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 8 | **cline/cline** | +338★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | +315★ | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | +191★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | 7078c/100p/38a ⚠截断 | C 45 | TypeScript | 2026-12-29 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | 5987c/86p/42a (bot 14/100) ⚠截断 | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 3 | **openai/codex** | 1488c/0p/0a (bot 100/100) ⚠截断 | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **charmbracelet/crush** | 504c/100p/18a ⚠截断 | C 34 | Go | 2026-12-29 | Glamourous agentic coding for all 💘 |
| 5 | **zed-industries/zed** | 289c/99p/68a (bot 1/100) ⚠截断 | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 6 | **All-Hands-AI/OpenHands** | 378c/68p/29a (bot 32/100) ⚠截断 | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | 41c/90p/59a (bot 10/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **block/goose** | 113c/86p/59a (bot 14/100) ⚠截断 | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 9 | **cline/cline** | 22c/98p/69a (bot 2/100) ⚠截断 | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 10 | **Codium-ai/pr-agent** | 15c/91p/63a (bot 9/100) ⚠截断 | C 39 | Python | 2026-12-28 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 237,626★ | C 46 | Rust | 2026-12-29 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 160,914★ | C 48 | TypeScript | 2026-12-29 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 140,590★ | C 37 | Rust | 2026-12-28 | Coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 130,510★ | C 45 | TypeScript | 2026-12-29 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 110,389★ | C 46 | TypeScript | 2026-12-29 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 97,834★ | C 44 | Rust | 2026-12-29 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 96,669★ | C 44 | TypeScript | 2026-12-29 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 72,435★ | C 40 | TypeScript | 2026-12-23 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 58,367★ | C 42 | Rust | 2026-12-29 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 50,649★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 140 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,002★ · 15d | C 35 | Python | 2026-12-29 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **ccch1mneyyy/dsh-Go** | 84,704★ · 66d | D 15 ⚠关注比异常 | Dart | 2026-12-29 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机 |
| 3 | **saadkamal/opensky** | 9,718★ · 16d | C 45 | JavaScript | 2026-12-29 | The best open-source alternative to OpenAI Skydive for macOS, Windows  |
| 4 | **Panniantong/Agent-Reach** | 130,184★ · 309d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 5 | **future-agi/omega** | 7,777★ · 20d | D 16 ⚠高星低采用/关注比异常 | TypeScript | 2026-12-29 | Next-generation open-source framework for long-running, self-improving |
| 6 | **career-ops-hq/career-ops** | 91,587★ · 270d | B 50 | JavaScript | 2026-12-29 | Open-source AI job search agent and job finder with a shared map of wh |
| 7 | **mvanhorn/last30days-skill** | 88,733★ · 341d | C 39 | Python | 2026-12-29 | The #1 agentic social search engine. AI agent skill that researches an |
| 8 | **ZhuLinsen/daily_stock_analysis** | 78,949★ · 354d | B 61 | Python | 2026-12-28 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 9 | **wangzan101/Mika** | 12,318★ · 62d | B 59 | Kotlin | 2026-12-29 | An on-device AI agent for Android that operates apps and the web to ge |
| 10 | **HKUDS/Vibe-Trading** | 44,850★ · 273d | C 45 | Python | 2026-12-29 | "Vibe-Trading: Your Personal Trading Agent" |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | +215★/7d · 爆发 0.71% | C 41 | TypeScript | 2026-12-29 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **openai/openai-agents-python** | +180★/7d · 爆发 0.57% | B 52 | Python | 2026-12-29 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **pydantic/pydantic-ai** | +107★/7d · 爆发 0.49% | C 46 | Python | 2026-12-29 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 4 | **crewAIInc/crewAI** | +224★/7d · 爆发 0.36% | C 46 | Python | 2026-12-28 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **VoltAgent/voltagent** | +37★/7d · 爆发 0.33% | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 6 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 7 | **microsoft/JARVIS** | +49★/7d · 爆发 0.19% | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 8 | **agno-agi/agno** | +82★/7d · 爆发 0.19% | C 42 | Python | 2026-12-29 | The proactive agent platform |
| 9 | **camel-ai/camel** | +30★/7d · 爆发 0.17% | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |
| 10 | **FoundationAgents/MetaGPT** | +94★/7d · 爆发 0.13% | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 2 | **crewAIInc/crewAI** | +224★ | C 46 | Python | 2026-12-28 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 3 | **mastra-ai/mastra** | +215★ | C 41 | TypeScript | 2026-12-29 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 4 | **openai/openai-agents-python** | +180★ | B 52 | Python | 2026-12-29 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **Significant-Gravitas/AutoGPT** | +163★ | B 63 | Python | 2026-12-29 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 6 | **pydantic/pydantic-ai** | +107★ | C 46 | Python | 2026-12-29 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 7 | **FoundationAgents/MetaGPT** | +94★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 8 | **agno-agi/agno** | +82★ | C 42 | Python | 2026-12-29 | The proactive agent platform |
| 9 | **microsoft/JARVIS** | +49★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **VoltAgent/voltagent** | +37★ | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pydantic/pydantic-ai** | 2174c/93p/17a (bot 7/100) ⚠截断 | C 46 | Python | 2026-12-29 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 2 | **mastra-ai/mastra** | 1709c/91p/9a (bot 9/100) ⚠截断 | C 41 | TypeScript | 2026-12-29 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 3 | **Significant-Gravitas/AutoGPT** | 821c/90p/21a (bot 10/100) ⚠截断 | B 63 | Python | 2026-12-29 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 4 | **openai/openai-agents-python** | 445c/89p/5a (bot 11/100) ⚠截断 | B 52 | Python | 2026-12-29 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **langchain-ai/langchain** | 163c/92p/56a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 6 | **crewAIInc/crewAI** | 205c/99p/38a (bot 1/100) ⚠截断 | C 46 | Python | 2026-12-28 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **agno-agi/agno** | 178c/100p/39a ⚠截断 | C 42 | Python | 2026-12-29 | The proactive agent platform |
| 8 | **ag2ai/ag2** | 93c/95p/46a (bot 5/100) ⚠截断 | B 52 | Python | 2026-12-29 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 9 | **VoltAgent/voltagent** | 8c/57p/44a | D 29 | TypeScript | 2026-12-21 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | 8c/51p/29a | C 30 | Python | 2026-12-21 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 188,821★ | B 63 | Python | 2026-12-29 | AutoGPT gives you a team of AI experts for research, content, sales, a |
| 2 | **langchain-ai/langchain** | 151,334★ | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 71,885★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **crewAIInc/crewAI** | 62,390★ | C 46 | Python | 2026-12-28 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 5 | **agno-agi/agno** | 43,655★ | C 42 | Python | 2026-12-29 | The proactive agent platform |
| 6 | **openai/openai-agents-python** | 31,668★ | B 52 | Python | 2026-12-29 | A lightweight, powerful framework for multi-agent workflows |
| 7 | **mastra-ai/mastra** | 30,422★ | C 41 | TypeScript | 2026-12-29 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 8 | **microsoft/JARVIS** | 26,022★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 9 | **yoheinakajima/babyagi** | 22,372★ | C 34 | Python | 2026-01-31 |  |
| 10 | **pydantic/pydantic-ai** | 22,006★ | C 46 | Python | 2026-12-29 | How Python does AI. Agents, realtime voice, image generation, embeddin |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 125 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **walidboulanouar/freefall** | 47,002★ · 15d | C 35 | Python | 2026-12-29 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voi |
| 2 | **morluto/rea** | 515,572★ · 260d | B 61 | TypeScript | 2026-12-29 | Reverse engineer anything, Reimagine everything. RE anything from app  |
| 3 | **wrong-nebula/sculta** | 41,870★ · 28d | C 33 | Rust | 2026-12-29 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent al |
| 4 | **affaan-m/ECC** | 331,712★ · 346d | C 36 | JavaScript | 2026-12-29 | The agent harness performance optimization system. Skills, instincts,  |
| 5 | **BaaRai/ARTEX** | 58,175★ · 83d | B 57 | Go | 2026-12-29 | ARTEX: AI autonomous penetration testing system. Self-hosted, model-ag |
| 6 | **Graphify-Labs/graphify** | 166,473★ · 271d | C 33 | Python | 2026-12-29 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 7 | **erkamyaman/rust-anything** | 18,748★ · 44d | C 38 | Rust | 2026-12-29 | Rewrite your app in Rust, piece by piece, checked against the original |
| 8 | **gary23w/f-ck_data_brokers** | 14,367★ · 34d | D 25 ⚠新仓无发版 | Python | 2026-12-29 | f*ck_data_brokers.py is a free, open-source Python script that sends o |
| 9 | **Panniantong/Agent-Reach** | 130,185★ · 309d | D 30 | Python | 2026-12-28 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 10 | **paperclipai/paperclip** | 125,259★ · 303d | C 38 | TypeScript | 2026-12-29 | The open-source app everyone uses to manage agents at work |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **idosal/git-mcp** | +131★/7d · 爆发 1.55% | D 16 | TypeScript | 2026-05-08 | Put an end to code hallucinations! GitMCP is a free, open-source, remo |
| 2 | **awslabs/mcp** | +128★/7d · 爆发 1.29% | B 52 | Python | 2026-12-29 | Open source MCP Servers for AWS |
| 3 | **supabase-community/supabase-mcp** | +28★/7d · 爆发 0.92% | C 42 | TypeScript | 2026-12-29 | Connect Supabase to your AI assistants |
| 4 | **upstash/context7** | +606★/7d · 爆发 0.91% | C 33 | TypeScript | 2026-12-29 | Context7 Platform -- Up-to-date docs for AI agents |
| 5 | **microsoft/playwright-mcp** | +325★/7d · 爆发 0.79% | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 6 | **googleapis/genai-toolbox** | +126★/7d · 爆发 0.73% | C 38 | Go | 2026-12-29 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **tavily-ai/tavily-mcp** | +15★/7d · 爆发 0.59% | D 24 | TypeScript | 2026-12-24 | Production ready MCP server with real-time search, extract, map & craw |
| 8 | **PrefectHQ/fastmcp** | +167★/7d · 爆发 0.58% | C 40 | Python | 2026-12-29 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 9 | **modelcontextprotocol/servers** | +526★/7d · 爆发 0.57% | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 10 | **LaurieWired/GhidraMCP** | +64★/7d · 爆发 0.52% | D 21 | Java | 2026-10-10 | MCP Server for Ghidra |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **upstash/context7** | +606★ | C 33 | TypeScript | 2026-12-29 | Context7 Platform -- Up-to-date docs for AI agents |
| 2 | **modelcontextprotocol/servers** | +526★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 3 | **microsoft/playwright-mcp** | +325★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **PrefectHQ/fastmcp** | +167★ | C 40 | Python | 2026-12-29 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 5 | **github/github-mcp-server** | +149★ | C 44 | Go | 2026-12-29 | GitHub's official MCP Server |
| 6 | **idosal/git-mcp** | +131★ | D 16 | TypeScript | 2026-05-08 | Put an end to code hallucinations! GitMCP is a free, open-source, remo |
| 7 | **awslabs/mcp** | +128★ | B 52 | Python | 2026-12-29 | Open source MCP Servers for AWS |
| 8 | **googleapis/genai-toolbox** | +126★ | C 38 | Go | 2026-12-29 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **activepieces/activepieces** | +106★ | C 47 | TypeScript | 2026-12-29 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 10 | **GLips/Figma-Context-MCP** | +78★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **PrefectHQ/fastmcp** | 801c/94p/27a (bot 6/100) ⚠截断 | C 40 | Python | 2026-12-29 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 2 | **modelcontextprotocol/inspector** | 641c/100p/1a ⚠截断 | C 47 | TypeScript | 2026-12-26 | Deterministic testing tools for MCP servers |
| 3 | **modelcontextprotocol/servers** | 597c/93p/1a (bot 7/100) ⚠截断 | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 4 | **activepieces/activepieces** | 511c/95p/19a (bot 5/100) ⚠截断 | C 47 | TypeScript | 2026-12-29 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 5 | **upstash/context7** | 153c/84p/19a (bot 16/100) ⚠截断 | C 33 | TypeScript | 2026-12-29 | Context7 Platform -- Up-to-date docs for AI agents |
| 6 | **googleapis/genai-toolbox** | 197c/96p/35a (bot 4/100) ⚠截断 | C 38 | Go | 2026-12-29 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 7 | **awslabs/mcp** | 54c/99p/65a (bot 1/100) ⚠截断 | B 52 | Python | 2026-12-29 | Open source MCP Servers for AWS |
| 8 | **mcp-use/mcp-use** | 20c/88p/29a (bot 12/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 9 | **github/github-mcp-server** | 54c/95p/42a (bot 5/100) ⚠截断 | C 44 | Go | 2026-12-29 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 56c/74p/38a (bot 26/100) ⚠截断 | C 42 | TypeScript | 2026-12-29 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 93,291★ | C 46 | TypeScript | 2026-12-26 | Model Context Protocol Reference Servers |
| 2 | **upstash/context7** | 67,132★ | C 33 | TypeScript | 2026-12-29 | Context7 Platform -- Up-to-date docs for AI agents |
| 3 | **microsoft/playwright-mcp** | 41,653★ | C 36 | TypeScript | 2026-12-28 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 35,642★ | C 44 | Go | 2026-12-29 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 29,174★ | C 40 | Python | 2026-12-29 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 26,379★ | C 47 | TypeScript | 2026-12-29 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 22,886★ | D 29 | Python | 2026-12-21 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 17,380★ | C 38 | Go | 2026-12-29 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 16,512★ | C 31 | TypeScript | 2026-12-20 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,598★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 70 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 166,474★ · 271d | C 33 | Python | 2026-12-29 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 82,758★ · 357d | D 30 | Python | 2026-12-29 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 41,261★ · 243d | C 36 | Python | 2026-12-28 | Turn books and documents into structured, on-demand Agent Skills — rea |
| 4 | **xerj-org/xerj** | 28,074★ · 183d | D 29 | Rust | 2026-12-29 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 5 | **KrisWuli006/k-graph-saas** | 1,940★ · 20d | D 6 | Python | 2026-12-26 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 6 | **mirabase/mirabase** | 2,065★ · 23d | D 26 | TypeScript | 2026-12-29 | Open-source memory and context system for AI agents: files in, context |
| 7 | **gogoymh/ontology-anything** | 1,969★ · 24d | C 40 | Rust | 2026-12-28 | Turn any data (text, PDF, Office, HWP, images, audio, video) into a ve |
| 8 | **ConardLi/garden-skills** | 17,270★ · 253d | C 33 | JavaScript | 2026-12-13 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 9 | **daniel-ngo82/qdrant** | 508★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 10 | **pixeldev52/redis-vector** | 506★ · 8d | D 0 ⚠新仓无发版 | Rust | 2026-12-29 | Indexes and queries vector embeddings alongside JSON and hash data dir |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **HKUDS/RAG-Anything** | +160★/7d · 爆发 0.62% | D 29 | Python | 2026-12-29 | "RAG-Anything: All-in-One RAG Framework" |
| 2 | **infiniflow/ragflow** | +521★/7d · 爆发 0.54% | C 40 | Go | 2026-12-29 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **OSU-NLP-Group/HippoRAG** | +16★/7d · 爆发 0.38% | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 4 | **Mintplex-Labs/anything-llm** | +228★/7d · 爆发 0.33% | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **langgenius/dify** | +489★/7d · 爆发 0.30% | C 50 | Python | 2026-12-29 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 6 | **run-llama/llama_index** | +131★/7d · 爆发 0.25% | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 7 | **langchain-ai/langchain** | +311★/7d · 爆发 0.21% | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 8 | **deepset-ai/haystack** | +40★/7d · 爆发 0.15% | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **infiniflow/ragflow** | +521★ | C 40 | Go | 2026-12-29 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 2 | **langgenius/dify** | +489★ | C 50 | Python | 2026-12-29 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 3 | **langchain-ai/langchain** | +311★ | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 4 | **Mintplex-Labs/anything-llm** | +228★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **HKUDS/RAG-Anything** | +160★ | D 29 | Python | 2026-12-29 | "RAG-Anything: All-in-One RAG Framework" |
| 6 | **run-llama/llama_index** | +131★ | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 7 | **deepset-ai/haystack** | +40★ | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 8 | **OSU-NLP-Group/HippoRAG** | +16★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 1240c/100p/36a ⚠截断 | C 50 | Python | 2026-12-29 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | 886c/93p/62a (bot 7/100) ⚠截断 | C 40 | Go | 2026-12-29 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 3 | **langchain-ai/langchain** | 163c/92p/56a (bot 8/100) ⚠截断 | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 250c/92p/70a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 196c/100p/48a ⚠截断 | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **HKUDS/RAG-Anything** | 164c/100p/37a ⚠截断 | D 29 | Python | 2026-12-29 | "RAG-Anything: All-in-One RAG Framework" |
| 7 | **run-llama/llama_index** | 60c/100p/78a ⚠截断 | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 8 | **gomate-community/TrustRAG** | 13c/6p/6a | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 9 | **OSU-NLP-Group/HippoRAG** | 0c/1p/1a | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **llm-tools/embedJs** | 0c/1p/1a | C 34 | TypeScript | 2026-06-26 | A NodeJS RAG framework to easily work with LLMs and embeddings |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 163,945★ | C 50 | Python | 2026-12-29 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 151,334★ | B 51 | Python | 2026-12-29 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 96,642★ | C 40 | Go | 2026-12-29 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation  |
| 4 | **Mintplex-Labs/anything-llm** | 69,779★ | C 35 | JavaScript | 2026-12-24 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 53,417★ | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 27,348★ | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 25,891★ | D 29 | Python | 2026-12-29 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 4,212★ | C 31 | Python | 2026-10-06 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 1,288★ | D 29 | Python | 2026-12-29 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **SensAI-PT/RAGMeUp** | 681★ | C 38 | Python | 2026-09-12 | Generic rag framework to apply the power of LLMs on any given dataset |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 78 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Covex-Code/covex-neuron** | 3,425★ · 25d | C 48 ⚠新仓无发版 | Python | 2026-12-29 | Performance-engineered production LLM inference engine and NKI kernel  |
| 2 | **jesdga95/basalt** | 11,008★ · 85d | C 48 | C++ | 2026-12-29 | Local inference engine optimized for NVIDIA Blackwell |
| 3 | **oy-ai/konyok** | 804★ · 8d | D 17 | Rust | 2026-12-29 | Local LLM inference engine in Rust for Macs with Apple silicon. More t |
| 4 | **FareedKhan-dev/kimi-k3-in-c** | 13,782★ · 151d | C 35 | C | 2026-11-16 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 5 | **bojieli/ai-infra-book** | 9,137★ · 130d | C 32 | Python | 2026-12-04 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 6 | **ZackO2o/WenFeng** | 544★ · 8d | B 57 | Rust | 2026-12-29 | Zero-dependency Rust + CUDA engine for running 552B DeepSeek-V4.1-Flas |
| 7 | **mw00/project-maya** | 4,591★ · 85d | C 45 | C++ | 2026-12-29 | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA |
| 8 | **incoai/splash** | 5,321★ · 103d | C 36 | C++ | 2026-12-28 | A local inference engine for Apple silicon, built around the model. |
| 9 | **sfumato-ai/seppia** | 1,295★ · 28d | C 42 | C++ | 2026-12-29 | Bare-metal C++20/CUDA LLM inference for Qwen4-35B-A3B, Qwen3.6-35B-A3B |
| 10 | **drumih/turbo-fieldfare** | 7,513★ · 166d | D 24 | Swift | 2026-12-27 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **kvcache-ai/ktransformers** | +447★/7d · 爆发 2.31% | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 2 | **ggml-org/llama.cpp** | +807★/7d · 爆发 0.57% | B 55 | C++ | 2026-12-29 | LLM inference in C/C++ |
| 3 | **sgl-project/sglang** | +217★/7d · 爆发 0.54% | B 59 | Python | 2026-12-29 | SGLang is a high-performance serving framework for large language mode |
| 4 | **vllm-project/vllm** | +410★/7d · 爆发 0.41% | B 58 | Python | 2026-12-29 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **open-webui/open-webui** | +624★/7d · 爆发 0.39% | C 48 | Svelte | 2026-12-29 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | +654★/7d · 爆发 0.34% | C 37 | Go | 2026-12-29 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **EricLBuehler/mistral.rs** | +25★/7d · 爆发 0.31% | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |
| 8 | **mudler/LocalAI** | +143★/7d · 爆发 0.28% | C 38 | Go | 2026-12-29 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 9 | **mlc-ai/web-llm** | +35★/7d · 爆发 0.18% | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 10 | **oobabooga/text-generation-webui** | +54★/7d · 爆发 0.11% | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ggml-org/llama.cpp** | +807★ | B 55 | C++ | 2026-12-29 | LLM inference in C/C++ |
| 2 | **ollama/ollama** | +654★ | C 37 | Go | 2026-12-29 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 3 | **open-webui/open-webui** | +624★ | C 48 | Svelte | 2026-12-29 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **kvcache-ai/ktransformers** | +447★ | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 5 | **vllm-project/vllm** | +410★ | B 58 | Python | 2026-12-29 | A high-throughput and memory-efficient inference and serving engine fo |
| 6 | **sgl-project/sglang** | +217★ | B 59 | Python | 2026-12-29 | SGLang is a high-performance serving framework for large language mode |
| 7 | **mudler/LocalAI** | +143★ | C 38 | Go | 2026-12-29 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **oobabooga/text-generation-webui** | +54★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 9 | **mlc-ai/web-llm** | +35★ | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 10 | **lm-sys/FastChat** | +32★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 2843c/100p/56a ⚠截断 | B 59 | Python | 2026-12-29 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 2262c/100p/67a ⚠截断 | B 58 | Python | 2026-12-29 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **mudler/LocalAI** | 2198c/86p/19a (bot 14/100) ⚠截断 | C 38 | Go | 2026-12-29 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 4 | **ggml-org/llama.cpp** | 957c/100p/87a ⚠截断 | B 55 | C++ | 2026-12-29 | LLM inference in C/C++ |
| 5 | **open-webui/open-webui** | 1108c/100p/11a ⚠截断 | C 48 | Svelte | 2026-12-29 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 6 | **ollama/ollama** | 260c/100p/61a ⚠截断 | C 37 | Go | 2026-12-29 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 7 | **kvcache-ai/ktransformers** | 23c/83p/30a (bot 1/84) | D 24 | Python | 2026-12-22 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 8 | **jmorganca/ollama-js** | 6c/39p/18a | D 24 | TypeScript | 2026-12-21 | Ollama JavaScript library |
| 9 | **mlc-ai/web-llm** | 6c/32p/26a | D 21 | TypeScript | 2026-12-12 | High-performance In-browser LLM Inference Engine |
| 10 | **EricLBuehler/mistral.rs** | 1c/35p/18a | D 24 | Rust | 2026-12-04 | Fast, flexible LLM inference |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 191,870★ | C 37 | Go | 2026-12-29 | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss |
| 2 | **open-webui/open-webui** | 162,467★ | C 48 | Svelte | 2026-12-29 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 141,209★ | B 55 | C++ | 2026-12-29 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 99,841★ | B 58 | Python | 2026-12-29 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,334★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 51,223★ | C 38 | Go | 2026-12-29 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,775★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **sgl-project/sglang** | 40,314★ | B 59 | Python | 2026-12-29 | SGLang is a high-performance serving framework for large language mode |
| 9 | **lm-sys/FastChat** | 39,551★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 10 | **Mozilla-Ocho/llamafile** | 27,011★ | D 22 | C++ | 2026-12-21 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 125 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **KnowifyLab/Understand-Anything** | 98,255★ · 290d | C 32 | TypeScript | 2026-12-27 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 61,191★ · 269d | C 34 | Python | 2026-12-25 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **xerj-org/xerj** | 28,074★ · 183d | D 29 | Rust | 2026-12-29 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 4 | **simplexai-labs/linger** | 7,451★ · 50d | C 33 | TypeScript | 2026-12-29 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  W |
| 5 | **volcengine/OpenViking** | 44,261★ · 359d | C 33 | Python | 2026-12-29 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 6 | **TencentCloud/TencentDB-Agent-Memory** | 31,744★ · 267d | D 24 | TypeScript | 2026-12-29 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 7 | **rohitg00/agentmemory** | 31,185★ · 308d | C 36 | TypeScript | 2026-12-29 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 8 | **mirabase/mirabase** | 2,065★ · 23d | D 26 | TypeScript | 2026-12-29 | Open-source memory and context system for AI agents: files in, context |
| 9 | **TencentCloud/Octop** | 14,111★ · 175d | C 42 | Python | 2026-12-29 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 10 | **hilloldstudio1995/honeyhive** | 506★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Honeyhive is an LLM observability and evaluation platform that traces  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +304★/7d · 爆发 0.43% | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **memvid/memvid** | +70★/7d · 爆发 0.40% | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 3 | **letta-ai/letta** | +78★/7d · 爆发 0.30% | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **run-llama/llama_index** | +131★/7d · 爆发 0.25% | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 5 | **deepset-ai/haystack** | +40★/7d · 爆发 0.15% | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 6 | **pingcap/tidb** | +18★/7d · 爆发 0.04% | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +304★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +131★ | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +78★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **memvid/memvid** | +70★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 5 | **deepset-ai/haystack** | +40★ | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 6 | **pingcap/tidb** | +18★ | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **langchain-ai/langmem** | +11★ | D 22 | Python | 2026-12-14 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 250c/92p/70a (bot 8/100) ⚠截断 | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 2 | **run-llama/llama_index** | 60c/100p/78a ⚠截断 | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 250c/60p/27a (bot 40/100) ⚠截断 | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **mem0ai/mem0** | 3c/99p/49a (bot 1/100) ⚠截断 | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 5 | **langchain-ai/langmem** | 4c/14p/13a (bot 1/15) | D 22 | Python | 2026-12-14 |  |
| 6 | **memvid/memvid** | 0c/5p/4a | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **letta-ai/letta** | 0c/0p/0a | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 8 | **getzep/zep-python** | 0c/0p/0a | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 71,141★ | D 29 | Python | 2026-12-16 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 53,417★ | C 40 | Python | 2026-12-29 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,901★ | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 27,348★ | C 43 | Python | 2026-12-29 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 25,870★ | C 32 | - | 2026-10-18 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 17,575★ | D 25 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,835★ | D 22 | Python | 2026-12-14 |  |
| 8 | **getzep/zep-python** | 214★ | C 36 | Python | 2026-11-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 87 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **xerj-org/xerj** | 28,074★ · 183d | D 29 | Rust | 2026-12-29 | AI search engine and MCP server for bots and agents. One Rust binary i |
| 2 | **volcengine/OpenViking** | 44,261★ · 359d | C 33 | Python | 2026-12-29 | Self-evolving Context Database for AI Agents. Unify Agent Memory, Know |
| 3 | **TencentCloud/TencentDB-Agent-Memory** | 31,744★ · 267d | D 24 | TypeScript | 2026-12-29 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 4 | **KrisWuli006/k-graph-saas** | 1,940★ · 20d | D 6 | Python | 2026-12-26 | GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系，支持 RAG 问答、知识图谱可视化、跨文档溯源和 Doc |
| 5 | **ARahim3/DigUp** | 7,218★ · 83d | D 16 ⚠新仓无发版 | Swift | 2026-10-26 | Search your computer by what's in your files: photos, PDFs, documents, |
| 6 | **daniel-ngo82/qdrant** | 508★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Stores, indexes and searches high-dimensional vectors with filtering a |
| 7 | **DeployNet552/privategpt** | 508★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | PrivateGPT is a local question-answering tool that lets you chat with  |
| 8 | **pixeldev52/redis-vector** | 506★ · 8d | D 0 ⚠新仓无发版 | Rust | 2026-12-29 | Indexes and queries vector embeddings alongside JSON and hash data dir |
| 9 | **RyanCodrai/turbovec** | 17,613★ · 279d | D 27 | Rust | 2026-10-07 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 10 | **Hemantdong9179/weaviate** | 503★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Weaviate is an open-source vector database for semantic and hybrid sea |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +86★/7d · 爆发 0.24% | C 33 | Rust | 2026-12-29 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +54★/7d · 爆发 0.22% | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 3 | **opensearch-project/OpenSearch** | +26★/7d · 爆发 0.18% | C 46 | Java | 2026-12-29 | 🔎 Open source distributed and RESTful search engine. |
| 4 | **chroma-core/chroma** | +43★/7d · 爆发 0.14% | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 5 | **milvus-io/milvus** | +54★/7d · 爆发 0.12% | C 35 | Go | 2026-12-29 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **pingcap/tidb** | +18★/7d · 爆发 0.04% | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **redis/redis** | +33★/7d · 爆发 0.04% | B 64 | C | 2026-12-29 | For developers, who are building real-time data-driven applications, R |
| 8 | **elastic/elasticsearch** | +33★/7d · 爆发 0.04% | B 69 | Java | 2026-12-29 | Free and Open Source, Distributed, RESTful Search Engine |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +86★ | C 33 | Rust | 2026-12-29 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **milvus-io/milvus** | +54★ | C 35 | Go | 2026-12-29 | Milvus is a high-performance, cloud-native vector database built for s |
| 3 | **pgvector/pgvector** | +54★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 4 | **chroma-core/chroma** | +43★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 5 | **elastic/elasticsearch** | +33★ | B 69 | Java | 2026-12-29 | Free and Open Source, Distributed, RESTful Search Engine |
| 6 | **redis/redis** | +33★ | B 64 | C | 2026-12-29 | For developers, who are building real-time data-driven applications, R |
| 7 | **opensearch-project/OpenSearch** | +26★ | C 46 | Java | 2026-12-29 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | +18★ | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **weaviate/weaviate** | +13★ | C 35 | Go | 2026-12-29 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **mongodb/mongo** | +10★ | C 46 | C++ | 2026-12-29 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1701c/85p/35a (bot 15/100) ⚠截断 | B 69 | Java | 2026-12-29 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1074c/96p/17a (bot 4/100) ⚠截断 | C 35 | Go | 2026-12-29 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **mongodb/mongo** | 972c/14p/8a | C 46 | C++ | 2026-12-29 | The MongoDB Database |
| 4 | **milvus-io/milvus** | 485c/100p/31a ⚠截断 | C 35 | Go | 2026-12-29 | Milvus is a high-performance, cloud-native vector database built for s |
| 5 | **qdrant/qdrant** | 408c/98p/44a (bot 2/100) ⚠截断 | C 33 | Rust | 2026-12-29 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **redis/redis** | 53c/100p/59a ⚠截断 | B 64 | C | 2026-12-29 | For developers, who are building real-time data-driven applications, R |
| 7 | **opensearch-project/OpenSearch** | 138c/96p/47a (bot 4/100) ⚠截断 | C 46 | Java | 2026-12-29 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **pingcap/tidb** | 250c/60p/27a (bot 40/100) ⚠截断 | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **chroma-core/chroma** | 0c/91p/72a | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 107c/11p/8a | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 79,681★ | B 69 | Java | 2026-12-29 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 78,187★ | B 64 | C | 2026-12-29 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,969★ | C 35 | Go | 2026-12-29 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,901★ | C 40 | Go | 2026-12-29 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 36,231★ | C 33 | Rust | 2026-12-29 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,973★ | D 25 | Rust | 2026-12-25 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,854★ | C 46 | C++ | 2026-12-29 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 24,151★ | D 25 | C | 2026-12-26 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 17,023★ | C 35 | Go | 2026-12-29 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 14,203★ | C 46 | Java | 2026-12-29 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 103 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,062★ · 1d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **OpenMontageInc/OpenMontage** | 91,897★ · 276d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 3 | **PopostAI/popost** | 13,235★ · 41d | D 9 | TypeScript | 2026-12-29 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 4 | **op7418/guizang-ppt-skill** | 31,872★ · 251d | D 10 | HTML | 2026-10-30 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 5 | **sfumato-ai/tela** | 3,369★ · 31d | C 40 | C++ | 2026-12-29 | Bare-metal C++20/CUDA inference engine for MiniMax-H3 — +81% faster th |
| 6 | **Arekejoker/qwen21-nsfw-pose-skill** | 6,110★ · 78d | C 49 | JavaScript | 2026-12-17 | Qwen-Image 2.1 NSFW/姿势出图 skill：作者级提示词 + NSFW LoRA + 136 个 VNCCS 3D 姿势  |
| 7 | **HBAI-Ltd/Toonflow-app** | 25,781★ · 335d | C 47 | TypeScript | 2026-12-29 | 短剧、漫剧制作工具 Toonflow：开源 AI 视频创作平台，集成剧本创作、智能分镜、角色与场景资产管理、图像生成和视频生成。融合无限画布 |
| 8 | **Evolink-AI/awesome-gpt-image-2-API-Prompts** | 17,484★ · 256d | D 27 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 9 | **helloianneo/ian-xiaohei-illustrations** | 13,697★ · 217d | D 14 ⚠关注比异常 | - | 2026-12-15 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |
| 10 | **nataliealvarez/peft-lib** | 496★ · 8d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Peft Lib is a Python library that adapts large pretrained models to ne |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,220★/7d · 爆发 0.80% | C 35 | Python | 2026-12-29 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **mcmonkeyprojects/SwarmUI** | +32★/7d · 爆发 0.65% | D 29 | C# | 2026-12-29 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 3 | **Stability-AI/generative-models** | +74★/7d · 爆发 0.27% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 4 | **lllyasviel/stable-diffusion-webui-forge** | +26★/7d · 爆发 0.20% | D 24 | Python | 2025-07-31 |  |
| 5 | **lllyasviel/Fooocus** | +75★/7d · 爆发 0.14% | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 6 | **huggingface/diffusers** | +44★/7d · 爆发 0.13% | C 49 | Python | 2026-12-29 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 7 | **invoke-ai/InvokeAI** | +36★/7d · 爆发 0.12% | C 41 | Python | 2026-12-29 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **black-forest-labs/flux** | +25★/7d · 爆发 0.10% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 9 | **AUTOMATIC1111/stable-diffusion-webui** | +105★/7d · 爆发 0.06% | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 10 | **lllyasviel/ControlNet** | +18★/7d · 爆发 0.05% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +1,220★ | C 35 | Python | 2026-12-29 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **AUTOMATIC1111/stable-diffusion-webui** | +105★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 3 | **lllyasviel/Fooocus** | +75★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 4 | **Stability-AI/generative-models** | +74★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 5 | **huggingface/diffusers** | +44★ | C 49 | Python | 2026-12-29 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **invoke-ai/InvokeAI** | +36★ | C 41 | Python | 2026-12-29 | Invoke is a leading creative engine that uses image and video generati |
| 7 | **mcmonkeyprojects/SwarmUI** | +32★ | D 29 | C# | 2026-12-29 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 8 | **CompVis/stable-diffusion** | +29★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 9 | **lllyasviel/stable-diffusion-webui-forge** | +26★ | D 24 | Python | 2025-07-31 |  |
| 10 | **black-forest-labs/flux** | +25★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 202c/100p/55a ⚠截断 | C 35 | Python | 2026-12-29 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | 134c/100p/32a ⚠截断 | C 41 | Python | 2026-12-29 | Invoke is a leading creative engine that uses image and video generati |
| 3 | **huggingface/diffusers** | 63c/98p/51a (bot 2/100) ⚠截断 | C 49 | Python | 2026-12-29 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 4 | **mcmonkeyprojects/SwarmUI** | 65c/15p/11a | D 29 | C# | 2026-12-29 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/7p/5a | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/Fooocus** | 0c/4p/3a | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 7 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/2a | D 24 | Python | 2025-07-31 |  |
| 8 | **lllyasviel/ControlNet** | 0c/2p/2a | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 9 | **CompVis/stable-diffusion** | 0c/1p/1a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 10 | **black-forest-labs/flux** | 0c/1p/1a | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,535★ | C 38 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 153,811★ | C 35 | Python | 2026-12-29 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,636★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 54,184★ | C 37 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 35,209★ | C 49 | Python | 2026-12-29 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,223★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 29,526★ | C 41 | Python | 2026-12-29 | Invoke is a leading creative engine that uses image and video generati |
| 8 | **Stability-AI/generative-models** | 27,387★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 26,115★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,226★ | D 24 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 86 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **andrew-babo/gflow4ai** | 2,062★ · 1d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | GFlow for AI Agents — a free, open-source Windows studio that lets Cla |
| 2 | **heygen-com/hyperframes** | 116,334★ · 295d | C 39 | TypeScript | 2026-12-29 | Open-source AI video editor: edit your footage, create and remake any  |
| 3 | **JuneYaooo/rea-video** | 22,825★ · 62d | C 34 ⚠新仓无发版 | Python | 2026-12-28 | Reverse-engineer any video, shot by shot: filmed, AI-generated or code |
| 4 | **OpenMontageInc/OpenMontage** | 91,898★ · 276d | D 26 | Python | 2026-12-28 | Create and edit videos with AI agents. OpenMontage is an open-source v |
| 5 | **PopostAI/popost** | 13,235★ · 41d | D 9 | TypeScript | 2026-12-29 | Remake viral videos and image posts with AI agents. Turn links from 10 |
| 6 | **doorlessai/explainer-video** | 7,740★ · 24d | C 41 ⚠新仓无发版 | HTML | 2026-12-29 | Recreate the visual styles of 100+ viral YouTube 3D & animation channe |
| 7 | **hypit-ai/hypit** | 33,816★ · 154d | C 35 | TypeScript | 2026-12-29 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 8 | **Vincentwei1021/video-shotcraft** | 29,837★ · 164d | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | AI video skill for Claude Code & Codex — cinematic, editable product p |
| 9 | **nexu-io/opentv** | 2,868★ · 16d | B 53 | TypeScript | 2026-12-29 | 🎬 Open-source Higgsfield & LibTV alternative — 200+ viral short drama  |
| 10 | **museaigen/awesome-muse-prompts** | 2,446★ · 19d | D 16 ⚠新仓无发版 | - | 2026-12-29 | Curated Muse Image & Muse Video AI prompts with visual previews, sourc |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +51★/7d · 爆发 0.40% | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +61★/7d · 爆发 0.34% | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **Stability-AI/generative-models** | +74★/7d · 爆发 0.27% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 4 | **zai-org/CogVideo** | +27★/7d · 爆发 0.20% | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **PKU-YuanGroup/Open-Sora-Plan** | +15★/7d · 爆发 0.12% | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 6 | **hpcaitech/Open-Sora** | +20★/7d · 爆发 0.07% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Stability-AI/generative-models** | +74★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 2 | **Wan-Video/Wan2.1** | +61★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **NVIDIA/Cosmos** | +51★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 4 | **zai-org/CogVideo** | +27★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **hpcaitech/Open-Sora** | +20★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | +15★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | +8★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | +0★ | D 22 | Python | 2026-12-29 | 📹 A more flexible framework that can generate videos at any resolution |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 28c/73p/21a | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/5p/3a | D 22 | Python | 2026-12-29 | 📹 A more flexible framework that can generate videos at any resolution |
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
| 2 | **Stability-AI/generative-models** | 27,387★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,855★ | C 41 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,442★ | D 29 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **NVIDIA/Cosmos** | 12,740★ | D 27 | Python | 2026-12-29 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | 12,214★ | D 16 | Python | 2026-11-18 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | 5,125★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,375★ | D 22 | Python | 2026-12-29 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 46 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **clipy-recorder/video-to-markdown** | 1,177★ · 24d | C 45 ⚠新仓无发版 | Shell | 2026-12-25 | Convert video to Markdown for AI agents: YouTube to Markdown, Loom or  |
| 2 | **repowise-dev/repowise** | 8,718★ · 282d | C 47 | Python | 2026-12-29 | More than a code graph - an open source index that joins your code to  |
| 3 | **nirholas/fresh-start** | 6,209★ · 274d | D 11 ⚠高星低采用 | - | 2026-12-10 | Record of the former nirholas/claude-code mirror: the DMCA, the leak t |
| 4 | **zuhairhalawa/ReadmeProof** | 1,189★ · 64d | D 10 ⚠新仓无发版 | TypeScript | 2026-12-23 | Check whether README instructions actually work: offline static checks |
| 5 | **tanzhiping01/CarMode** | 515★ · 32d | D 7 | - | 2026-12-03 | CarMode 文档：不用车机、不用盒子的手机车联方案 —— 安装说明、兼容性、常见问题 |
| 6 | **oh-my-mermaid/oh-my-mermaid** | 3,556★ · 283d | D 18 | TypeScript | 2026-11-29 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 7 | **oil-oil/beautify-github-readme** | 2,131★ · 170d | D 16 | Python | 2026-12-17 | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂 |
| 8 | **westpoint-io/mimik** | 2,970★ · 285d | C 39 | TypeScript | 2026-12-23 | 🎬 A browser extension and desktop app that turns your clicks into step |
| 9 | **brunnojob/reporelief** | 489★ · 54d | D 21 | JavaScript | 2026-12-29 | Turn repository maintenance into an actionable plan. Local-first CLI + |
| 10 | **agent0ai/dox** | 1,564★ · 212d | C 38 | - | 2026-09-01 | Self-documenting AGENTS.md |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +48★/7d · 爆发 0.35% | C 34 ⚠关注比异常 | TypeScript | 2026-12-29 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vuepress** | +54★/7d · 爆发 0.24% | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 3 | **vuejs/vitepress** | +22★/7d · 爆发 0.12% | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 4 | **11ty/eleventy** | +23★/7d · 爆发 0.11% | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 5 | **facebook/docusaurus** | +39★/7d · 爆发 0.06% | C 38 | TypeScript | 2026-12-29 | Easy to maintain open source documentation websites. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **vuejs/vuepress** | +54★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 2 | **fuma-nama/fumadocs** | +48★ | C 34 ⚠关注比异常 | TypeScript | 2026-12-29 | The beautiful & flexible React.js docs framework. |
| 3 | **facebook/docusaurus** | +39★ | C 38 | TypeScript | 2026-12-29 | Easy to maintain open source documentation websites. |
| 4 | **11ty/eleventy** | +23★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 5 | **vuejs/vitepress** | +22★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 6 | **just-the-docs/just-the-docs** | +14★ | B 52 | SCSS | 2026-12-28 | A modern, high customizable, responsive Jekyll theme for documentation |
| 7 | **squidfunk/mkdocs-material** | +12★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 8 | **getzola/zola** | +12★ | D 25 | Rust | 2026-12-28 | A fast static site generator in a single binary with everything built- |
| 9 | **hexojs/hexo** | +11★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 10 | **docsifyjs/docsify** | +10★ | C 43 | JavaScript | 2026-12-29 | 🃏 A magical documentation site generator. |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 304c/69p/19a (bot 31/100) ⚠截断 | C 34 ⚠关注比异常 | TypeScript | 2026-12-29 | The beautiful & flexible React.js docs framework. |
| 2 | **GitbookIO/gitbook** | 144c/99p/14a (bot 1/100) ⚠截断 | C 40 | TypeScript | 2026-12-29 | The open source frontend for GitBook doc sites |
| 3 | **sphinx-doc/sphinx** | 8c/100p/59a ⚠截断 | B 55 | Python | 2026-12-21 | The Sphinx documentation generator |
| 4 | **facebook/docusaurus** | 167c/73p/1a (bot 27/100) ⚠截断 | C 38 | TypeScript | 2026-12-29 | Easy to maintain open source documentation websites. |
| 5 | **readthedocs/readthedocs.org** | 60c/87p/13a (bot 5/92) | B 69 | Python | 2026-12-29 | The source code that powers readthedocs.org |
| 6 | **doxygen/doxygen** | 178c/47p/15a | B 51 | C++ | 2026-12-29 | Official doxygen git repository |
| 7 | **google/docsy** | 74c/56p/4a (bot 28/84) | B 56 | JavaScript | 2026-12-29 | Hugo theme for open source documentation |
| 8 | **vuejs/vitepress** | 7c/37p/32a (bot 3/40) | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |
| 9 | **docsifyjs/docsify** | 20c/33p/28a (bot 9/42) | C 43 | JavaScript | 2026-12-29 | 🃏 A magical documentation site generator. |
| 10 | **rust-lang/mdBook** | 47c/24p/9a (bot 7/31) | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 67,023★ | C 38 | TypeScript | 2026-12-29 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,798★ | D 22 ⚠高星低采用 | TypeScript | 2026-12-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,627★ | C 43 | JavaScript | 2026-12-29 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,171★ | C 40 | TypeScript | 2026-12-29 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,697★ | C 42 | Python | 2026-12-25 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,702★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,624★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,446★ | D 22 | Rust | 2026-12-24 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 20,111★ | D 26 ⚠高星低采用 | JavaScript | 2026-12-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,643★ | C 37 | TypeScript | 2026-12-22 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 89 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **patch-gg/pixelfx** | 14,532★ · 61d | D 17 ⚠新仓无发版 | JavaScript | 2026-11-13 | 244 pixel art effects, every one a small piece of code. Plus a Claude  |
| 2 | **nexu-io/opengame** | 8,031★ · 35d | D 20 ⚠新仓无发版 | TypeScript | 2026-12-29 | The Super Game Agent — ship your first $100K game with AI. Unity & Unr |
| 3 | **horizon-rust/horizon** | 16,313★ · 88d | B 52 | Rust | 2026-12-29 | Minecraft 26.4.1 rewritten in Rust. |
| 4 | **Donchitos/Claude-Code-Game-Studios** | 45,061★ · 321d | D 22 | Shell | 2026-11-09 | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workfl |
| 5 | **cayden970207/nb3-pixel-craft** | 2,173★ · 17d | D 14 ⚠新仓无发版 | Python | 2026-12-29 | Make a pixel-art game even if you can't draw: characters, pets, places |
| 6 | **shinyobjectz/raea** | 7,729★ · 73d | C 36 | TypeScript | 2026-12-29 | Render Anything Engine: tell your AI what to make. Videos, motion grap |
| 7 | **gamedev-skills/awesome-gamedev-agent-skills** | 19,256★ · 189d | C 38 | Python | 2026-12-27 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game |
| 8 | **danielwh2/ply2d** | 3,283★ · 40d | C 35 | TypeScript | 2026-12-29 | ply2d: zero-WebGL 2.5D pixel-art engine (6.9 KiB gzip), model importer |
| 9 | **EL4CTEO/rust-blender-mcp** | 1,826★ · 27d | C 35 | Rust | 2026-12-23 | Blender MCP, in Rust. 20x faster tool calls. |
| 10 | **voyager-so/physika** | 919★ · 14d | D 16 | C++ | 2026-12-28 | Open-source physics engine for AI agents, starting in Blender. Cloth,  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +155★/7d · 爆发 0.51% | C 32 | JavaScript | 2026-12-29 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **bevyengine/bevy** | +142★/7d · 爆发 0.28% | D 25 | Rust | 2026-12-29 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **love2d/love** | +20★/7d · 爆发 0.22% | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 4 | **turanszkij/WickedEngine** | +15★/7d · 爆发 0.20% | C 36 | C++ | 2026-12-29 | 3D engine with modern graphics |
| 5 | **o3de/o3de** | +18★/7d · 爆发 0.18% | C 48 | C++ | 2026-12-29 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 6 | **godotengine/godot** | +179★/7d · 爆发 0.15% | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 7 | **OpenRCT2/OpenRCT2** | +21★/7d · 爆发 0.13% | C 36 | C++ | 2026-12-29 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 8 | **playcanvas/engine** | +20★/7d · 爆发 0.11% | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 9 | **BabylonJS/Babylon.js** | +19★/7d · 爆发 0.07% | B 50 | TypeScript | 2026-12-29 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 10 | **pixijs/pixijs** | +24★/7d · 爆发 0.05% | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | +179★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **4ian/GDevelop** | +155★ | C 32 | JavaScript | 2026-12-29 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 3 | **bevyengine/bevy** | +142★ | D 25 | Rust | 2026-12-29 | A refreshingly simple data-driven game engine built in Rust |
| 4 | **pixijs/pixijs** | +24★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 5 | **OpenRCT2/OpenRCT2** | +21★ | C 36 | C++ | 2026-12-29 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 6 | **love2d/love** | +20★ | D 26 | C++ | 2026-12-29 | LÖVE is an awesome 2D game framework for Lua. |
| 7 | **playcanvas/engine** | +20★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 8 | **BabylonJS/Babylon.js** | +19★ | B 50 | TypeScript | 2026-12-29 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 9 | **o3de/o3de** | +18★ | C 48 | C++ | 2026-12-29 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 10 | **turanszkij/WickedEngine** | +15★ | C 36 | C++ | 2026-12-29 | 3D engine with modern graphics |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **stride3d/stride** | 1020c/97p/13a (bot 3/100) ⚠截断 | C 46 | C# | 2026-12-29 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 2 | **godotengine/godot** | 639c/100p/61a ⚠截断 | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 3 | **BabylonJS/Babylon.js** | 343c/100p/14a ⚠截断 | B 50 | TypeScript | 2026-12-29 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 4 | **bevyengine/bevy** | 316c/97p/31a (bot 3/100) ⚠截断 | D 25 | Rust | 2026-12-29 | A refreshingly simple data-driven game engine built in Rust |
| 5 | **melonjs/melonJS** | 163c/100p/12a ⚠截断 | C 46 | JavaScript | 2026-12-29 | A modern & fully featured HTML5 game engine (2D & 3D) for JavaScript/T |
| 6 | **OpenRCT2/OpenRCT2** | 129c/100p/30a ⚠截断 | C 36 | C++ | 2026-12-29 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **playcanvas/engine** | 132c/100p/22a ⚠截断 | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |
| 8 | **4ian/GDevelop** | 153c/93p/13a (bot 7/100) ⚠截断 | C 32 | JavaScript | 2026-12-29 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 9 | **pixijs/pixijs** | 31c/100p/64a ⚠截断 | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 10 | **o3de/o3de** | 71c/100p/21a ⚠截断 | C 48 | C++ | 2026-12-29 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 123,172★ | B 52 | C++ | 2026-12-27 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 50,994★ | D 25 | Rust | 2026-12-29 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 49,398★ | C 37 | TypeScript | 2026-12-23 | The HTML5 Creation Engine: Create beautiful games, apps and interactiv |
| 4 | **raysan5/raylib** | 36,172★ | C 30 | C | 2026-12-29 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 30,746★ | C 32 | JavaScript | 2026-12-29 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,870★ | B 50 | TypeScript | 2026-12-29 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,698★ | B 62 | Java | 2026-12-29 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,299★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 18,051★ | C 43 | C# | 2026-12-29 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 17,649★ | C 40 | JavaScript | 2026-12-25 | Open-source web graphics engine built on WebGPU and WebGL2 |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 20 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **opendev50/devart-dbforge-studio-sql-server-7** | 692★ · 16d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | For SQL Server database developers, Devart dbForge Studio for SQL Serv |
| 2 | **sandrepo2006/devart-dbforge-studio-postgresql-3** | 685★ · 16d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Devart's DbForge Studio for PostgreSQL 3 provides a Windows IDE for da |
| 3 | **umeshyakovlev/devart-dbforge-studio-mysql-10** | 684★ · 16d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | Devart dbForge Studio for MySQL 10 is an IDE for MySQL and MariaDB dat |
| 4 | **syncshort/devart-dbforge-studio-oracle-6** | 681★ · 16d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | DbForge Studio for Oracle is a database development IDE for Oracle on  |
| 5 | **Ann4227/ampl** | 694★ · 17d | D 10 ⚠新仓无发版 | Rust | 2026-12-29 | For Windows users who want a local music player, Ampl plays your libra |
| 6 | **Fernandob1985/micro** | 691★ · 17d | D 13 | Rust | 2026-12-29 | Tracks activity, calories and sleep with a minimalist interface in the |
| 7 | **bharatt2002/uad-lexicon-224** | 687★ · 17d | D 13 | Rust | 2026-12-29 | Emulates the Lexicon 224 digital reverb and its LARC controller as a W |
| 8 | **vaxcer/vaxcer** | 379★ · 26d | C 49 ⚠新仓无发版 | Kotlin | 2026-12-29 | A non-blocking Kotlin web framework built on Netty. Define HTTP routes |
| 9 | **pihedy/laravel-cobol** | 279★ · 28d | C 32 | COBOL | 2026-12-08 | The COBOL framework for ambitious mainframe applications. AI-first, 19 |
| 10 | **nocompiler-dev/h5i** | 1,078★ · 294d | C 30 | Lean | 2026-12-15 | A Rust framework for building and formally verifying applications with |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +59★/7d · 爆发 0.21% | D 27 | Rust | 2026-12-29 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **go-chi/chi** | +16★/7d · 爆发 0.07% | D 23 | Go | 2026-12-07 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 3 | **dotnet/aspnetcore** | +26★/7d · 爆发 0.07% | B 60 | C# | 2026-12-29 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 4 | **koajs/koa** | +24★/7d · 爆发 0.07% | C 36 | TypeScript | 2026-12-29 | Expressive middleware for node.js using ES2017 async functions |
| 5 | **fastify/fastify** | +25★/7d · 爆发 0.07% | C 38 | JavaScript | 2026-12-28 | Fast and low overhead web framework, for Node.js |
| 6 | **actix/actix-web** | +15★/7d · 爆发 0.06% | C 37 | Rust | 2026-12-29 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 7 | **django/django** | +52★/7d · 爆发 0.06% | C 49 | Python | 2026-12-29 | The Web framework for perfectionists with deadlines. |
| 8 | **nestjs/nest** | +44★/7d · 爆发 0.06% | C 43 | TypeScript | 2026-12-29 | A progressive TypeScript framework for Node.js backends: from a small  |
| 9 | **gin-gonic/gin** | +45★/7d · 爆发 0.05% | C 32 | Go | 2026-12-27 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 10 | **strapi/strapi** | +34★/7d · 爆发 0.05% | C 46 | TypeScript | 2026-12-29 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +59★ | D 27 | Rust | 2026-12-29 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **django/django** | +52★ | C 49 | Python | 2026-12-29 | The Web framework for perfectionists with deadlines. |
| 3 | **gin-gonic/gin** | +45★ | C 32 | Go | 2026-12-27 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 4 | **nestjs/nest** | +44★ | C 43 | TypeScript | 2026-12-29 | A progressive TypeScript framework for Node.js backends: from a small  |
| 5 | **spring-projects/spring-boot** | +36★ | A 72 | Java | 2026-12-29 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 6 | **strapi/strapi** | +34★ | C 46 | TypeScript | 2026-12-29 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **pallets/flask** | +27★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 8 | **dotnet/aspnetcore** | +26★ | B 60 | C# | 2026-12-29 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 9 | **laravel/laravel** | +25★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 10 | **fastify/fastify** | +25★ | C 38 | JavaScript | 2026-12-28 | Fast and low overhead web framework, for Node.js |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 4676c/100p/15a ⚠截断 | A 71 | PHP | 2026-12-29 | The Symfony PHP framework |
| 2 | **rails/rails** | 1539c/100p/30a ⚠截断 | B 62 | Ruby | 2026-12-29 | Ruby on Rails |
| 3 | **nestjs/nest** | 383c/94p/34a (bot 6/100) ⚠截断 | C 43 | TypeScript | 2026-12-29 | A progressive TypeScript framework for Node.js backends: from a small  |
| 4 | **actix/actix-web** | 277c/91p/9a (bot 9/100) ⚠截断 | C 37 | Rust | 2026-12-29 | Actix Web is a powerful, pragmatic, and extremely fast web framework f |
| 5 | **spring-projects/spring-boot** | 311c/72p/52a (bot 8/80) | A 72 | Java | 2026-12-29 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 6 | **strapi/strapi** | 339c/68p/38a (bot 32/100) ⚠截断 | C 46 | TypeScript | 2026-12-29 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **meteor/meteor** | 185c/95p/24a (bot 1/96) | C 49 | JavaScript | 2026-12-29 | Meteor, the JavaScript App Platform |
| 8 | **valyala/fasthttp** | 164c/99p/34a (bot 1/100) ⚠截断 | C 39 | Go | 2026-12-29 | Fast HTTP package for Go. Tuned for high performance. Zero memory allo |
| 9 | **cakephp/cakephp** | 194c/98p/18a (bot 2/100) ⚠截断 | A 72 | PHP | 2026-12-29 | CakePHP: The Rapid Development Framework for PHP - Official Repository |
| 10 | **django/django** | 73c/100p/76a ⚠截断 | C 49 | Python | 2026-12-29 | The Web framework for perfectionists with deadlines. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 90,425★ | C 49 | Python | 2026-12-29 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,886★ | C 32 | Go | 2026-12-27 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,755★ | B 55 | Blade | 2026-12-22 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 82,154★ | A 72 | Java | 2026-12-29 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 77,516★ | C 43 | TypeScript | 2026-12-29 | A progressive TypeScript framework for Node.js backends: from a small  |
| 6 | **pallets/flask** | 73,840★ | B 58 | Python | 2026-10-30 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,662★ | C 46 | TypeScript | 2026-12-29 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,958★ | B 58 | JavaScript | 2026-12-29 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,389★ | A 71 | Java | 2026-12-28 | Spring Framework |
| 10 | **rails/rails** | 59,298★ | B 62 | Ruby | 2026-12-29 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | 26,100★ · 11d | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **deepseek-ai/deepseek-harness** | 302,333★ · 139d | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **anomalyco/blood** | 23,179★ · 18d | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 4 | **DietrichGebert/ponytail** | 221,867★ · 201d | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **mattpocock/skills** | 360,739★ · 330d | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 6 | **Ebony-Vinyl/dsh-our-free-model** | 103,002★ · 97d | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-29 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 7 | **context-dot-dev/blood-browser** | 4,938★ · 5d | D 25 | JavaScript | 2026-12-29 | A headless browser written from scratch in Blood: HTML, Markdown, scre |
| 8 | **stablyai/orca** | 222,902★ · 288d | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 9 | **Niko1221/Strata** | 71,485★ · 97d | C 37 | C++ | 2026-12-29 | Big AI models on any consumer hardware: one-click install for Windows  |
| 10 | **multica-ai/andrej-karpathy-skills** | 243,923★ · 337d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | +26,095★/7d · 爆发 521900.00% | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **Bndrwe/bob** | +4,901★/7d · 爆发 14414.71% | C 33 | Python | 2026-12-28 | A 3D modeling, lighting and rendering engine for AI agents. One small  |
| 3 | **context-dot-dev/blood-browser** | +4,854★/7d · 爆发 5778.57% | D 25 | JavaScript | 2026-12-29 | A headless browser written from scratch in Blood: HTML, Markdown, scre |
| 4 | **Leonxlnx/cinetic** | +5,292★/7d · 爆发 50.55% | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 5 | **anomalyco/blood** | +6,013★/7d · 爆发 35.03% | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 6 | **LewisOrton/tailremote** | +5,105★/7d · 爆发 34.42% | C 35 ⚠关注比异常 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |
| 7 | **twobirdsfly/Hentai-Park** | +4,229★/7d · 爆发 19.45% | C 40 | TypeScript | 2026-12-29 | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 | Cross-p |
| 8 | **Koimsurai/Arke** | +4,928★/7d · 爆发 18.74% | D 25 | Rust | 2026-12-29 | A fast, beautiful file explorer for Windows that never makes you wait. |
| 9 | **mrnote-ai/MRNote** | +742★/7d · 爆发 18.22% | D 21 ⚠新仓无发版 | TypeScript | 2026-12-20 | There can be more than Notion, Miro and Microsoft Office. MRNote is a  |
| 10 | **janestreet/agent_skills** | +3,266★/7d · 爆发 17.24% | D 23 ⚠新仓无发版 | - | 2026-11-30 | Agent skills |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **the-shop/mitnc** | +26,095★ | D 7 ⚠高星低采用 | - | 2026-12-28 | MIT + No Capture License (MITNC-1.1): MIT-style permissive license exc |
| 2 | **Ebony-Vinyl/dsh-our-free-model** | +12,198★ | D 29 ⚠高星低采用/关注比异常 | JavaScript | 2026-12-29 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网 |
| 3 | **pingdotgg/t3code** | +7,803★ | C 50 ⚠关注比异常 | TypeScript | 2026-12-29 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **anomalyco/blood** | +6,013★ | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 5 | **yetone/magpie** | +5,679★ | D 26 ⚠关注比异常 | Go | 2026-12-29 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 6 | **KnifeLemon/Filee** | +5,621★ | C 32 | C# | 2026-12-29 | Free, open-source file converter. Convert 300+ formats offline by drag |
| 7 | **DietrichGebert/ponytail** | +5,488★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 8 | **multica-ai/andrej-karpathy-skills** | +5,370★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **Leonxlnx/cinetic** | +5,292★ | D 19 ⚠关注比异常 | TypeScript | 2026-12-26 | Cinematic launch films and motion design from code, directed by your c |
| 10 | **LewisOrton/tailremote** | +5,105★ | C 35 ⚠关注比异常 | C | 2026-12-26 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linu |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Yeachan-Heo/oh-my-claudecode** | 22048c/100p/8a ⚠截断 | C 39 | JavaScript | 2026-12-29 | Teams-first Multi-agent orchestration for Claude Code |
| 2 | **stablyai/orca** | 17726c/99p/21a (bot 1/100) ⚠截断 | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 3 | **pingdotgg/t3code** | 9641c/99p/43a (bot 1/100) ⚠截断 | C 50 ⚠关注比异常 | TypeScript | 2026-12-29 | The best way to control Claude Code, Codex and more from any computer  |
| 4 | **gelenmedya/rustyfiles** | 8121c/100p/30a ⚠截断 | D 29 | Rust | 2026-12-29 | A fast file manager for Windows and macOS that never freezes: tabs, du |
| 5 | **HakanSeven12/OpenCADStudio** | 6449c/100p/15a ⚠截断 | C 46 | Rust | 2026-12-29 | A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, an |
| 6 | **anomalyco/blood** | 6266c/100p/7a ⚠截断 | D 20 | C | 2026-12-29 | A stupidly fast language for building anything. |
| 7 | **l0ng-ai/openidea** | 5159c/100p/8a ⚠截断 | C 39 | TypeScript | 2026-12-29 | Open-source IDE with a workspace for running coding agents in parallel |
| 8 | **yetone/magpie** | 5328c/0p/0a | D 26 ⚠关注比异常 | Go | 2026-12-29 | Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Pla |
| 9 | **openbot-hub/openbot** | 4609c/100p/7a ⚠截断 | C 36 | TypeScript | 2026-12-29 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claud |
| 10 | **Niko1221/Strata** | 4436c/100p/51a ⚠截断 | C 37 | C++ | 2026-12-29 | Big AI models on any consumer hardware: one-click install for Windows  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mattpocock/skills** | 360,739★ | D 25 | Shell | 2026-12-28 | Skills for Real Engineers. Straight from my .agents directory. |
| 2 | **deepseek-ai/deepseek-harness** | 302,333★ | C 35 | TypeScript | 2026-12-29 | DeepSeek Harness: Everything is a Plugin. |
| 3 | **multica-ai/andrej-karpathy-skills** | 243,923★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 4 | **stablyai/orca** | 222,902★ | D 30 ⚠关注比异常 | TypeScript | 2026-12-29 | Orca lets you run a fleet of bots with your own subscription (e.g. Cla |
| 5 | **DietrichGebert/ponytail** | 221,867★ | D 22 | JavaScript | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 6 | **ultraworkers/claw-code** | 194,017★ | B 65 | Rust | 2026-12-29 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **VoltAgent/awesome-design-md** | 148,758★ | D 17 | - | 2026-12-21 | A collection of DESIGN.md files analysis by popular brand design syste |
| 8 | **garrytan/gstack** | 146,406★ | C 48 | TypeScript | 2026-12-29 | Ship agent-written code you can trust: review, QA, a destructive-comma |
| 9 | **debpalash/VoiceStudio** | 137,790★ | C 43 | Python | 2026-12-29 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **Leonxlnx/taste-skill** | 135,024★ | D 24 | JavaScript | 2026-12-28 | Agent skills that give coding agents taste: art direction, reference i |