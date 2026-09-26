# GitHub 热度项目排行榜

> 生成时间 **2026-09-26 16:41** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history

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

## 全部（427 个唯一仓库 + 634 个新仓） — 跨分类去重，每行标注所属分类

*分类清单 427 个成熟项目 ｜ D 榜另有 634 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 236,352★ · 44d | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 2 | **NandhaKishorM/laya** | 其他（未归类） | 25,030★ · 8d | C 32 | Python | 2026-09-25 | Non-autoregressive System 1 decision engine. Typed choice, score and y |
| 3 | **browser-use/jev-ultrafast** | 其他（未归类） | 20,357★ · 10d | D 6 ⚠新仓无发版 | Python | 2026-09-25 | Fastest and cheapest web agent |
| 4 | **DietrichGebert/ponytail** | 其他（未归类） | 146,147★ · 106d | D 20 | JavaScript | 2026-09-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **openclaw/openclaw** | 其他（未归类） | 390,547★ · 306d | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 6 | **mattpocock/skills** | 其他（未归类） | 269,901★ · 235d | D 16 | Shell | 2026-09-24 | Skills for Real Engineers. Straight from my .agents directory. |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 195,286★ · 179d | B 55 | Rust | 2026-08-16 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **affaan-m/ECC** | MCP 服务 | 267,641★ · 251d | C 44 | JavaScript | 2026-09-24 | The agent harness performance optimization system. Skills, instincts,  |
| 9 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 215,219★ · 242d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 10 | **eternity4719/HowToLiveBetter** | 其他（未归类） | 16,801★ · 19d | D 24 | HTML | 2026-09-25 | 按性价比排序的循证生活指南：长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条 |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **getpaseo/paseo** | 其他（未归类） | +824★/7d · 爆发 4.64% | C 38 | TypeScript | 2026-09-26 | Orchestrate multiple coding agents from desktop and mobile |
| 2 | **openclaw/openclaw** | 其他（未归类） | +15,792★/7d · 爆发 4.21% | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 3 | **K-Dense-AI/scientific-agent-skills** | 其他（未归类） | +1,322★/7d · 爆发 2.91% | C 39 | Python | 2026-09-21 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library fo |
| 4 | **lbjlaq/Antigravity-Manager** | 其他（未归类） | +884★/7d · 爆发 2.86% | D 27 | Rust | 2026-09-26 | Professional Antigravity Account Manager & Switcher. One-click seamles |
| 5 | **YishenTu/claudian** | 其他（未归类） | +407★/7d · 爆发 2.70% | C 35 | TypeScript | 2026-09-26 | An Obsidian plugin that embeds Claude Code/Codex as an AI collaborator |
| 6 | **charmbracelet/crush** | 编码智能体 | +706★/7d · 爆发 2.56% | C 31 | Go | 2026-09-26 | Glamourous agentic coding for all 💘 |
| 7 | **obra/superpowers** | 其他（未归类） | +6,124★/7d · 爆发 2.14% | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 8 | **alirezarezvani/claude-skills** | 其他（未归类） | +510★/7d · 爆发 1.96% | C 36 | Python | 2026-08-30 | 380 Claude Code skills & agent skills & plugins (30+ Agents, 70+ custo |
| 9 | **badlogic/pi-mono** | 编码智能体 | +2,107★/7d · 爆发 1.96% | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 10 | **Wei-Shaw/sub2api** | 其他（未归类） | +790★/7d · 爆发 1.88% | C 46 | Go | 2026-09-26 | Sub2API 一站式开源中转服务，让 Claude、Openai 、Gemini、Grok订阅统一接入，支持拼车共享，更高效分摊成本，原生 |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | 其他（未归类） | +15,792★ | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **obra/superpowers** | 其他（未归类） | +6,124★ | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 3 | **badlogic/pi-mono** | 编码智能体 | +2,107★ | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 4 | **nextlevelbuilder/ui-ux-pro-max-skill** | 其他（未归类） | +1,970★ | D 28 | Python | 2026-09-21 | An AI skill that provides design intelligence for building professiona |
| 5 | **anomalyco/opencode** | 编码智能体 | +1,850★ | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 6 | **openai/codex** | 编码智能体 | +1,469★ | C 38 | Rust | 2026-09-26 | Lightweight coding agent that runs in your terminal |
| 7 | **msitarzewski/agency-agents** | 其他（未归类） | +1,447★ | C 34 | Shell | 2026-09-22 | A complete AI agency at your fingertips - From frontend wizards to Red |
| 8 | **K-Dense-AI/scientific-agent-skills** | 其他（未归类） | +1,322★ | C 39 | Python | 2026-09-21 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library fo |
| 9 | **anthropics/claude-code** | 编码智能体 | +1,272★ | C 49 | TypeScript | 2026-09-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 10 | **666ghj/MiroFish** | 其他（未归类） | +1,232★ | C 37 | Python | 2026-09-16 | A Simple and Universal Swarm Intelligence Engine, Predicting Anything. |

### C 综合活跃（近 30 天）

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | 其他（未归类） | 17303c/95p/20a (bot 5/100) ⚠截断 | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **manaflow-ai/cmux** | 其他（未归类） | 5701c/100p/4a ⚠截断 | C 31 ⚠关注比异常 | Swift | 2026-09-26 | Open source Ghostty-based macOS terminal with vertical tabs and notifi |
| 3 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 5735c/0p/0a | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **awesome-dsh-plugin/awesome-dsh-plugin** | 其他（未归类） | 4313c/100p/81a ⚠截断 | C 45 ⚠新仓无发版 | JavaScript | 2026-09-26 | A curated list of plugins for DeepSeek Harness (dsh) · DeepSeek Harnes |
| 5 | **lidge-jun/opencodex** | 其他（未归类） | 3923c/97p/26a (bot 3/100) ⚠截断 | C 36 ⚠关注比异常 | TypeScript | 2026-09-26 | Universal provider proxy for OpenAI Codex & Claude Code — use any LLM  |
| 6 | **code-yeongyu/oh-my-openagent** | 其他（未归类） | 3814c/100p/12a ⚠截断 | C 34 | TypeScript | 2026-09-26 | OmO: Just type "mass ulw" keyword with your prompt. Now you are the ma |
| 7 | **stablyai/orca** | 其他（未归类） | 2518c/100p/11a ⚠截断 | D 25 ⚠关注比异常 | TypeScript | 2026-09-26 | Orca is the ADE for working with a fleet of parallel agents. Run any c |
| 8 | **pingdotgg/t3code** | 其他（未归类） | 1654c/99p/26a (bot 1/100) ⚠截断 | B 60 | TypeScript | 2026-09-26 |  |
| 9 | **sgl-project/sglang** | LLM 推理引擎 | 1674c/100p/61a ⚠截断 | B 59 | Python | 2026-09-26 | SGLang is a high-performance serving framework for large language mode |
| 10 | **vllm-project/vllm** | LLM 推理引擎 | 1553c/100p/73a ⚠截断 | B 58 | Python | 2026-09-26 | A high-throughput and memory-efficient inference and serving engine fo |

### A 累计星数

| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | 其他（未归类） | 390,547★ | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **obra/superpowers** | 其他（未归类） | 291,787★ | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 3 | **mattpocock/skills** | 其他（未归类） | 269,901★ | D 16 | Shell | 2026-09-24 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **deepseek-ai/deepseek-harness** | 其他（未归类） | 236,352★ | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 5 | **multica-ai/andrej-karpathy-skills** | 其他（未归类） | 215,219★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 6 | **anomalyco/opencode** | 编码智能体 | 210,105★ | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 7 | **ultraworkers/claw-code** | 其他（未归类） | 195,286★ | B 55 | Rust | 2026-08-16 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **Significant-Gravitas/AutoGPT** | AI Agent 框架 | 187,564★ | B 63 | Python | 2026-09-26 | AutoGPT is the vision of accessible AI for everyone, to use and to bui |
| 9 | **ollama/ollama** | LLM 推理引擎 | 181,744★ | C 36 | Go | 2026-09-25 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, G |
| 10 | **AUTOMATIC1111/stable-diffusion-webui** | AI 图像生成 | 165,132★ | C 40 | Python | 2026-03-02 | Stable Diffusion web UI |

## 编码智能体 · Coding Agents

*分类清单 20 个成熟项目 ｜ D 榜另有 53 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **career-ops-hq/career-ops** | 72,836★ · 175d | B 52 | JavaScript | 2026-09-25 | Open-source AI job search: scan job portals, evaluate listings into a  |
| 2 | **Panniantong/Agent-Reach** | 85,493★ · 214d | D 22 | Python | 2026-09-15 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 3 | **ZhuLinsen/daily_stock_analysis** | 65,664★ · 259d | B 58 | Python | 2026-09-19 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 4 | **esengine/DeepSeek-Reasonix** | 35,709★ · 158d | C 34 | Go | 2026-09-26 | DeepSeek-native AI coding agent for your terminal. Engineered around p |
| 5 | **HKUDS/nanobot** | 48,581★ · 237d | C 44 | Python | 2026-09-26 | Ultra-lightweight, open-source, self-hosted personal AI agent framewor |
| 6 | **hugohe3/ppt-master** | 56,437★ · 290d | C 38 | Python | 2026-09-23 | AI turns documents or topics into real, native PowerPoint decks—with n |
| 7 | **HKUDS/Vibe-Trading** | 34,051★ · 178d | C 44 | Python | 2026-09-25 | "Vibe-Trading: Your Personal Trading Agent" |
| 8 | **Gitlawb/openclaude** | 33,534★ · 178d | B 60 | TypeScript | 2026-09-22 | runs anywhere. uses anything |
| 9 | **op7418/guizang-ppt-skill** | 26,961★ · 156d | D 10 | HTML | 2026-08-07 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 10 | **agentscope-ai/QwenPaw** | 35,267★ · 214d | C 36 | TypeScript | 2026-09-24 | Your Personal AI Assistant; easy to install, deploy on your own machin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **charmbracelet/crush** | +706★/7d · 爆发 2.56% | C 31 | Go | 2026-09-26 | Glamourous agentic coding for all 💘 |
| 2 | **badlogic/pi-mono** | +2,107★/7d · 爆发 1.96% | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **openai/codex** | +1,469★/7d · 爆发 1.17% | C 38 | Rust | 2026-09-26 | Lightweight coding agent that runs in your terminal |
| 4 | **anomalyco/opencode** | +1,850★/7d · 爆发 0.89% | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 5 | **anthropics/claude-code** | +1,272★/7d · 爆发 0.87% | C 49 | TypeScript | 2026-09-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 6 | **All-Hands-AI/OpenHands** | +683★/7d · 爆发 0.77% | C 44 | TypeScript | 2026-09-26 | 🙌 OpenHands: AI-Driven Development |
| 7 | **cline/cline** | +489★/7d · 爆发 0.71% | C 39 | TypeScript | 2026-09-26 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 8 | **Codium-ai/pr-agent** | +90★/7d · 爆发 0.69% | C 48 | Python | 2026-09-26 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 9 | **block/goose** | +360★/7d · 爆发 0.66% | C 42 | Rust | 2026-09-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **google-gemini/gemini-cli** | +532★/7d · 爆发 0.50% | C 46 | TypeScript | 2026-09-26 | An open-source AI agent that brings the power of Gemini directly into  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **badlogic/pi-mono** | +2,107★ | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 2 | **anomalyco/opencode** | +1,850★ | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 3 | **openai/codex** | +1,469★ | C 38 | Rust | 2026-09-26 | Lightweight coding agent that runs in your terminal |
| 4 | **anthropics/claude-code** | +1,272★ | C 49 | TypeScript | 2026-09-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 5 | **charmbracelet/crush** | +706★ | C 31 | Go | 2026-09-26 | Glamourous agentic coding for all 💘 |
| 6 | **All-Hands-AI/OpenHands** | +683★ | C 44 | TypeScript | 2026-09-26 | 🙌 OpenHands: AI-Driven Development |
| 7 | **google-gemini/gemini-cli** | +532★ | C 46 | TypeScript | 2026-09-26 | An open-source AI agent that brings the power of Gemini directly into  |
| 8 | **cline/cline** | +489★ | C 39 | TypeScript | 2026-09-26 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | +360★ | C 42 | Rust | 2026-09-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **zed-industries/zed** | +319★ | C 42 | Rust | 2026-09-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **openai/codex** | 1560c/0p/0a (bot 100/100) ⚠截断 | C 38 | Rust | 2026-09-26 | Lightweight coding agent that runs in your terminal |
| 2 | **badlogic/pi-mono** | 423c/100p/69a ⚠截断 | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 3 | **Codium-ai/pr-agent** | 491c/98p/21a (bot 2/100) ⚠截断 | C 48 | Python | 2026-09-26 | 🚀 PR Agent: The Original Open-Source PR Reviewer. This project is not  |
| 4 | **zed-industries/zed** | 423c/82p/51a (bot 18/100) ⚠截断 | C 42 | Rust | 2026-09-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 5 | **cline/cline** | 315c/98p/27a (bot 2/100) ⚠截断 | C 39 | TypeScript | 2026-09-26 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 6 | **All-Hands-AI/OpenHands** | 241c/95p/44a (bot 5/100) ⚠截断 | C 44 | TypeScript | 2026-09-26 | 🙌 OpenHands: AI-Driven Development |
| 7 | **anomalyco/opencode** | 215c/87p/50a (bot 13/100) ⚠截断 | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 8 | **charmbracelet/crush** | 166c/100p/40a ⚠截断 | C 31 | Go | 2026-09-26 | Glamourous agentic coding for all 💘 |
| 9 | **google-gemini/gemini-cli** | 53c/98p/37a (bot 2/100) ⚠截断 | C 46 | TypeScript | 2026-09-26 | An open-source AI agent that brings the power of Gemini directly into  |
| 10 | **block/goose** | 196c/80p/40a (bot 20/100) ⚠截断 | C 42 | Rust | 2026-09-25 | an open source, extensible AI agent that goes beyond code suggestions  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **anomalyco/opencode** | 210,105★ | C 43 | TypeScript | 2026-09-26 | The open source coding agent. |
| 2 | **anthropics/claude-code** | 148,140★ | C 49 | TypeScript | 2026-09-26 | Claude Code is an agentic coding tool that lives in your terminal, und |
| 3 | **openai/codex** | 126,520★ | C 38 | Rust | 2026-09-26 | Lightweight coding agent that runs in your terminal |
| 4 | **badlogic/pi-mono** | 109,434★ | C 45 | TypeScript | 2026-09-26 | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI |
| 5 | **google-gemini/gemini-cli** | 107,165★ | C 46 | TypeScript | 2026-09-26 | An open-source AI agent that brings the power of Gemini directly into  |
| 6 | **zed-industries/zed** | 90,910★ | C 42 | Rust | 2026-09-26 | Code at the speed of thought – Zed is a high-performance, multiplayer  |
| 7 | **All-Hands-AI/OpenHands** | 89,180★ | C 44 | TypeScript | 2026-09-26 | 🙌 OpenHands: AI-Driven Development |
| 8 | **cline/cline** | 69,347★ | C 39 | TypeScript | 2026-09-26 | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. |
| 9 | **block/goose** | 54,662★ | C 42 | Rust | 2026-09-25 | an open source, extensible AI agent that goes beyond code suggestions  |
| 10 | **paul-gauthier/aider** | 49,193★ | D 25 | Python | 2026-05-22 | aider is AI pair programming in your terminal |

## AI Agent 框架 · AI Agent Frameworks

*分类清单 17 个成熟项目 ｜ D 榜另有 120 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **career-ops-hq/career-ops** | 72,836★ · 175d | B 52 | JavaScript | 2026-09-25 | Open-source AI job search: scan job portals, evaluate listings into a  |
| 2 | **Panniantong/Agent-Reach** | 85,493★ · 214d | D 22 | Python | 2026-09-15 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 3 | **ZhuLinsen/daily_stock_analysis** | 65,664★ · 259d | B 58 | Python | 2026-09-19 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。  LLM-powered multi-m |
| 4 | **esengine/DeepSeek-Reasonix** | 35,709★ · 158d | C 34 | Go | 2026-09-26 | DeepSeek-native AI coding agent for your terminal. Engineered around p |
| 5 | **HKUDS/nanobot** | 48,581★ · 237d | C 44 | Python | 2026-09-26 | Ultra-lightweight, open-source, self-hosted personal AI agent framewor |
| 6 | **hugohe3/ppt-master** | 56,436★ · 290d | C 38 | Python | 2026-09-23 | AI turns documents or topics into real, native PowerPoint decks—with n |
| 7 | **HKUDS/Vibe-Trading** | 34,052★ · 178d | C 44 | Python | 2026-09-25 | "Vibe-Trading: Your Personal Trading Agent" |
| 8 | **Gitlawb/openclaude** | 33,534★ · 178d | B 60 | TypeScript | 2026-09-22 | runs anywhere. uses anything |
| 9 | **op7418/guizang-ppt-skill** | 26,961★ · 156d | D 10 | HTML | 2026-08-07 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 10 | **agentscope-ai/QwenPaw** | 35,267★ · 214d | C 36 | TypeScript | 2026-09-24 | Your Personal AI Assistant; easy to install, deploy on your own machin |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **VoltAgent/voltagent** | +94★/7d · 爆发 0.89% | C 40 | TypeScript | 2026-08-27 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 2 | **openai/openai-agents-python** | +202★/7d · 爆发 0.68% | B 51 | Python | 2026-09-25 | A lightweight, powerful framework for multi-agent workflows |
| 3 | **pydantic/pydantic-ai** | +136★/7d · 爆发 0.68% | C 43 | Python | 2026-09-26 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 4 | **ag2ai/ag2** | +33★/7d · 爆发 0.67% | C 49 | Python | 2026-09-25 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 5 | **mastra-ai/mastra** | +164★/7d · 爆发 0.58% | C 40 | TypeScript | 2026-09-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 6 | **crewAIInc/crewAI** | +306★/7d · 爆发 0.52% | C 47 | Python | 2026-09-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **microsoft/autogen** | +228★/7d · 爆发 0.37% | C 36 | Python | 2026-04-15 | A programming framework for agentic AI |
| 8 | **langchain-ai/langchain** | +444★/7d · 爆发 0.30% | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 9 | **agno-agi/agno** | +114★/7d · 爆发 0.27% | C 43 | Python | 2026-09-25 | Build, run, and manage agent platforms. |
| 10 | **camel-ai/camel** | +37★/7d · 爆发 0.21% | C 38 | Python | 2026-09-20 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langchain-ai/langchain** | +444★ | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 2 | **crewAIInc/crewAI** | +306★ | C 47 | Python | 2026-09-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 3 | **microsoft/autogen** | +228★ | C 36 | Python | 2026-04-15 | A programming framework for agentic AI |
| 4 | **openai/openai-agents-python** | +202★ | B 51 | Python | 2026-09-25 | A lightweight, powerful framework for multi-agent workflows |
| 5 | **mastra-ai/mastra** | +164★ | C 40 | TypeScript | 2026-09-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 6 | **pydantic/pydantic-ai** | +136★ | C 43 | Python | 2026-09-26 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 7 | **FoundationAgents/MetaGPT** | +116★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 8 | **agno-agi/agno** | +114★ | C 43 | Python | 2026-09-25 | Build, run, and manage agent platforms. |
| 9 | **VoltAgent/voltagent** | +94★ | C 40 | TypeScript | 2026-08-27 | AI Agent Engineering Platform built on an Open Source TypeScript AI Ag |
| 10 | **camel-ai/camel** | +37★ | C 38 | Python | 2026-09-20 | 🐫 CAMEL: The first and the best multi-agent framework. Finding the Sca |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mastra-ai/mastra** | 1509c/69p/23a (bot 31/100) ⚠截断 | C 40 | TypeScript | 2026-09-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 2 | **pydantic/pydantic-ai** | 576c/95p/20a (bot 5/100) ⚠截断 | C 43 | Python | 2026-09-26 | How Python does AI. Agents, realtime voice, image generation, embeddin |
| 3 | **Significant-Gravitas/AutoGPT** | 415c/93p/11a (bot 7/100) ⚠截断 | B 63 | Python | 2026-09-26 | AutoGPT is the vision of accessible AI for everyone, to use and to bui |
| 4 | **langchain-ai/langchain** | 190c/91p/37a (bot 9/100) ⚠截断 | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 5 | **agno-agi/agno** | 138c/100p/46a ⚠截断 | C 43 | Python | 2026-09-25 | Build, run, and manage agent platforms. |
| 6 | **crewAIInc/crewAI** | 120c/100p/55a ⚠截断 | C 47 | Python | 2026-09-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 7 | **openai/openai-agents-python** | 181c/89p/22a (bot 11/100) ⚠截断 | B 51 | Python | 2026-09-25 | A lightweight, powerful framework for multi-agent workflows |
| 8 | **microsoft/autogen** | 0c/100p/38a ⚠截断 | C 36 | Python | 2026-04-15 | A programming framework for agentic AI |
| 9 | **ag2ai/ag2** | 66c/60p/15a (bot 7/67) | C 49 | Python | 2026-09-25 | AG2 (formerly AutoGen): The Open-Source AgentOS.Join us at: https://di |
| 10 | **langroid/langroid** | 34c/34p/13a | C 38 | Python | 2026-09-23 | Harness LLMs with Multi-Agent Programming |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Significant-Gravitas/AutoGPT** | 187,564★ | B 63 | Python | 2026-09-26 | AutoGPT is the vision of accessible AI for everyone, to use and to bui |
| 2 | **langchain-ai/langchain** | 147,077★ | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 3 | **FoundationAgents/MetaGPT** | 70,617★ | C 36 | Python | 2026-01-21 | 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natura |
| 4 | **microsoft/autogen** | 61,171★ | C 36 | Python | 2026-04-15 | A programming framework for agentic AI |
| 5 | **crewAIInc/crewAI** | 59,038★ | C 47 | Python | 2026-09-26 | Framework for orchestrating role-playing, autonomous AI agents. By fos |
| 6 | **agno-agi/agno** | 42,344★ | C 43 | Python | 2026-09-25 | Build, run, and manage agent platforms. |
| 7 | **openai/openai-agents-python** | 29,703★ | B 51 | Python | 2026-09-25 | A lightweight, powerful framework for multi-agent workflows |
| 8 | **mastra-ai/mastra** | 28,338★ | C 40 | TypeScript | 2026-09-26 | Mastra is the modern TypeScript framework for AI-powered applications  |
| 9 | **microsoft/JARVIS** | 25,335★ | D 13 | Python | 2025-07-29 | JARVIS, a system to connect LLMs with ML community. Paper: https://arx |
| 10 | **yoheinakajima/babyagi** | 22,363★ | C 34 | Python | 2026-01-31 |  |

## MCP 服务 · MCP Servers

*分类清单 20 个成熟项目 ｜ D 榜另有 120 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **affaan-m/ECC** | 267,641★ · 251d | C 44 | JavaScript | 2026-09-24 | The agent harness performance optimization system. Skills, instincts,  |
| 2 | **Graphify-Labs/graphify** | 121,509★ · 176d | C 33 | Python | 2026-09-25 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 3 | **Panniantong/Agent-Reach** | 85,494★ · 214d | D 22 | Python | 2026-09-15 | Give your AI agent eyes to see the entire internet. Read & search Twit |
| 4 | **MemPalace/mempalace** | 59,283★ · 174d | C 34 | Python | 2026-09-25 | The best-benchmarked open-source AI memory system. And it's free. |
| 5 | **koala73/worldmonitor** | 87,397★ · 261d | C 37 | TypeScript | 2026-09-26 | Real-time global intelligence dashboard. AI-powered news aggregation,  |
| 6 | **diegosouzapw/OmniRoute** | 70,298★ · 225d | C 37 | TypeScript | 2026-09-25 | Never stop coding. Free MIT AI gateway: one endpoint, 359 providers (1 |
| 7 | **rohitg00/ai-engineering-from-scratch** | 57,771★ · 192d | C 43 | Python | 2026-09-26 | Learn it. Build it. Ship it for others. |
| 8 | **headroomlabs-ai/headroom** | 73,831★ · 262d | C 33 | Python | 2026-09-25 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 9 | **heygen-com/hyperframes** | 53,134★ · 200d | C 38 | TypeScript | 2026-09-26 | Write HTML. Render video. Built for agents. |
| 10 | **XiaoDuoYa/codex-with-chatgpt** | 6,680★ · 29d | C 37 ⚠关注比异常 | TypeScript | 2026-09-13 | ChatGPT thinks. Codex works. Use ChatGPT as the planning brain while k |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **github/github-mcp-server** | +524★/7d · 爆发 1.60% | C 47 | Go | 2026-09-25 | GitHub's official MCP Server |
| 2 | **mcp-use/mcp-use** | +148★/7d · 爆发 1.41% | C 46 | TypeScript | 2026-09-25 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 3 | **upstash/context7** | +717★/7d · 爆发 1.16% | C 33 | TypeScript | 2026-09-26 | Context7 Platform -- Up-to-date code documentation for LLMs and AI cod |
| 4 | **hangwin/mcp-chrome** | +112★/7d · 爆发 0.91% | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 5 | **supabase-community/supabase-mcp** | +23★/7d · 爆发 0.79% | C 37 | TypeScript | 2026-09-26 | Connect Supabase to your AI assistants |
| 6 | **LaurieWired/GhidraMCP** | +79★/7d · 爆发 0.78% | D 20 | Java | 2025-06-23 | MCP Server for Ghidra |
| 7 | **modelcontextprotocol/inspector** | +83★/7d · 爆发 0.76% | C 47 | TypeScript | 2026-09-26 | Visual testing tool for MCP servers |
| 8 | **executeautomation/mcp-playwright** | +36★/7d · 爆发 0.64% | D 26 | TypeScript | 2025-12-13 | Playwright Model Context Protocol Server - Tool to automate Browsers a |
| 9 | **microsoft/playwright-mcp** | +230★/7d · 爆发 0.62% | C 39 | TypeScript | 2026-09-25 | Playwright MCP server |
| 10 | **modelcontextprotocol/servers** | +515★/7d · 爆发 0.57% | C 35 | TypeScript | 2026-09-22 | Model Context Protocol Servers |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **upstash/context7** | +717★ | C 33 | TypeScript | 2026-09-26 | Context7 Platform -- Up-to-date code documentation for LLMs and AI cod |
| 2 | **github/github-mcp-server** | +524★ | C 47 | Go | 2026-09-25 | GitHub's official MCP Server |
| 3 | **modelcontextprotocol/servers** | +515★ | C 35 | TypeScript | 2026-09-22 | Model Context Protocol Servers |
| 4 | **microsoft/playwright-mcp** | +230★ | C 39 | TypeScript | 2026-09-25 | Playwright MCP server |
| 5 | **mcp-use/mcp-use** | +148★ | C 46 | TypeScript | 2026-09-25 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 6 | **hangwin/mcp-chrome** | +112★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |
| 7 | **activepieces/activepieces** | +84★ | C 50 | TypeScript | 2026-09-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 8 | **modelcontextprotocol/inspector** | +83★ | C 47 | TypeScript | 2026-09-26 | Visual testing tool for MCP servers |
| 9 | **LaurieWired/GhidraMCP** | +79★ | D 20 | Java | 2025-06-23 | MCP Server for Ghidra |
| 10 | **GLips/Figma-Context-MCP** | +54★ | D 27 | TypeScript | 2026-09-18 | MCP server to provide Figma layout information to AI coding agents lik |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/inspector** | 713c/100p/3a ⚠截断 | C 47 | TypeScript | 2026-09-26 | Visual testing tool for MCP servers |
| 2 | **activepieces/activepieces** | 358c/95p/26a (bot 5/100) ⚠截断 | C 50 | TypeScript | 2026-09-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 3 | **mcp-use/mcp-use** | 59c/94p/22a (bot 6/100) ⚠截断 | C 46 | TypeScript | 2026-09-25 | The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & |
| 4 | **PrefectHQ/fastmcp** | 127c/90p/29a (bot 10/100) ⚠截断 | C 36 | Python | 2026-09-26 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 5 | **googleapis/genai-toolbox** | 99c/91p/27a (bot 9/100) ⚠截断 | C 38 | Go | 2026-09-26 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 6 | **modelcontextprotocol/servers** | 28c/98p/62a | C 35 | TypeScript | 2026-09-22 | Model Context Protocol Servers |
| 7 | **awslabs/mcp** | 53c/78p/52a (bot 22/100) ⚠截断 | C 49 | Python | 2026-09-25 | Open source MCP Servers for AWS |
| 8 | **upstash/context7** | 49c/64p/13a (bot 30/94) | C 33 | TypeScript | 2026-09-26 | Context7 Platform -- Up-to-date code documentation for LLMs and AI cod |
| 9 | **github/github-mcp-server** | 27c/70p/37a (bot 12/82) | C 47 | Go | 2026-09-25 | GitHub's official MCP Server |
| 10 | **supabase-community/supabase-mcp** | 27c/36p/11a (bot 15/51) | C 37 | TypeScript | 2026-09-26 | Connect Supabase to your AI assistants |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **modelcontextprotocol/servers** | 90,603★ | C 35 | TypeScript | 2026-09-22 | Model Context Protocol Servers |
| 2 | **upstash/context7** | 62,433★ | C 33 | TypeScript | 2026-09-26 | Context7 Platform -- Up-to-date code documentation for LLMs and AI cod |
| 3 | **microsoft/playwright-mcp** | 37,576★ | C 39 | TypeScript | 2026-09-25 | Playwright MCP server |
| 4 | **github/github-mcp-server** | 33,210★ | C 47 | Go | 2026-09-25 | GitHub's official MCP Server |
| 5 | **PrefectHQ/fastmcp** | 27,901★ | C 36 | Python | 2026-09-26 | 🚀 The fast, Pythonic way to build MCP servers and clients. |
| 6 | **activepieces/activepieces** | 24,732★ | C 50 | TypeScript | 2026-09-26 | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI a |
| 7 | **anthropics/anthropic-quickstarts** | 17,738★ | C 32 | TypeScript | 2026-09-24 | A collection of projects designed to help developers quickly get start |
| 8 | **googleapis/genai-toolbox** | 16,491★ | C 38 | Go | 2026-09-26 | MCP Toolbox for Databases is an open source MCP server for databases. |
| 9 | **GLips/Figma-Context-MCP** | 15,915★ | D 27 | TypeScript | 2026-09-18 | MCP server to provide Figma layout information to AI coding agents lik |
| 10 | **hangwin/mcp-chrome** | 12,453★ | D 15 | TypeScript | 2026-01-06 | Chrome MCP Server is a Chrome extension-based Model Context Protocol ( |

## RAG 框架 · RAG Frameworks

*分类清单 15 个成熟项目 ｜ D 榜另有 65 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Graphify-Labs/graphify** | 121,510★ · 176d | C 33 | Python | 2026-09-25 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into |
| 2 | **headroomlabs-ai/headroom** | 73,831★ · 262d | C 33 | Python | 2026-09-25 | Compress tool outputs, logs, files, and RAG chunks before they reach t |
| 3 | **virgiliojr94/book-to-skill** | 32,473★ · 148d | D 28 | Python | 2026-09-22 | Turn any technical book PDF into a Claude Code skill — ready to study, |
| 4 | **deeplethe/utopia** | 7,845★ · 50d | B 53 | Rust | 2026-09-26 | World's first open-source enterprise world model. |
| 5 | **HKUDS/DeepTutor** | 40,312★ · 272d | C 42 | Python | 2026-09-24 | DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/. |
| 6 | **RyanCodrai/turbovec** | 17,244★ · 184d | D 28 | Rust | 2026-09-13 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 7 | **StarTrail-org/PixelRAG** | 10,096★ · 120d | D 25 | Python | 2026-09-24 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginnin |
| 8 | **ConardLi/garden-skills** | 12,625★ · 158d | D 25 | CSS | 2026-07-12 | ConardLi's open-source Skills collection, featuring web design, knowle |
| 9 | **alibaba/zvec** | 16,005★ · 295d | D 22 | C++ | 2026-09-26 | A lightweight, lightning-fast, in-process vector database |
| 10 | **SenteLabsAI/OpenExecutive** | 5,303★ · 107d | C 40 | Python | 2026-09-26 | AI-powered virtual executive team — a single coherent executive person |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **infiniflow/ragflow** | +458★/7d · 爆发 0.50% | C 41 | Go | 2026-09-26 | RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG)  |
| 2 | **OSU-NLP-Group/HippoRAG** | +19★/7d · 爆发 0.47% | C 31 | Python | 2026-09-03 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 3 | **langgenius/dify** | +723★/7d · 爆发 0.46% | C 43 | TypeScript | 2026-09-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 4 | **Mintplex-Labs/anything-llm** | +286★/7d · 爆发 0.43% | C 38 | JavaScript | 2026-09-26 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **langchain-ai/langchain** | +444★/7d · 爆发 0.30% | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 6 | **deepset-ai/haystack** | +58★/7d · 爆发 0.22% | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | +723★ | C 43 | TypeScript | 2026-09-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **infiniflow/ragflow** | +458★ | C 41 | Go | 2026-09-26 | RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG)  |
| 3 | **langchain-ai/langchain** | +444★ | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 4 | **Mintplex-Labs/anything-llm** | +286★ | C 38 | JavaScript | 2026-09-26 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **deepset-ai/haystack** | +58★ | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 6 | **OSU-NLP-Group/HippoRAG** | +19★ | C 31 | Python | 2026-09-03 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 7 | **ragapp/ragapp** | +1★ | D 23 | TypeScript | 2025-01-22 | The easiest way to use Agentic RAG in any enterprise |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **infiniflow/ragflow** | 961c/100p/37a ⚠截断 | C 41 | Go | 2026-09-26 | RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG)  |
| 2 | **langgenius/dify** | 754c/99p/32a (bot 1/100) ⚠截断 | C 43 | TypeScript | 2026-09-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 3 | **langchain-ai/langchain** | 190c/91p/37a (bot 9/100) ⚠截断 | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 4 | **deepset-ai/haystack** | 257c/89p/40a (bot 11/100) ⚠截断 | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **Mintplex-Labs/anything-llm** | 122c/100p/34a ⚠截断 | C 38 | JavaScript | 2026-09-26 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 6 | **run-llama/llama_index** | 45c/94p/55a (bot 6/100) ⚠截断 | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 7 | **HKUDS/RAG-Anything** | 18c/23p/9a | D 28 | Python | 2026-09-15 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **OSU-NLP-Group/HippoRAG** | 5c/3p/3a | C 31 | Python | 2026-09-03 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 9 | **gomate-community/TrustRAG** | 0c/2p/2a | D 29 | Python | 2026-01-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |
| 10 | **ragapp/ragapp** | 0c/1p/1a | D 23 | TypeScript | 2025-01-22 | The easiest way to use Agentic RAG in any enterprise |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **langgenius/dify** | 157,238★ | C 43 | TypeScript | 2026-09-26 | Build Agentic workflows, RAG pipelines, with rich AI model and tool su |
| 2 | **langchain-ai/langchain** | 147,077★ | B 51 | Python | 2026-09-25 | The agent engineering platform. |
| 3 | **infiniflow/ragflow** | 91,314★ | C 41 | Go | 2026-09-26 | RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG)  |
| 4 | **Mintplex-Labs/anything-llm** | 66,479★ | C 38 | JavaScript | 2026-09-26 | Stop renting your intelligence. Own it with AnythingLLM. Everything yo |
| 5 | **run-llama/llama_index** | 52,321★ | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 6 | **deepset-ai/haystack** | 26,605★ | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 7 | **HKUDS/RAG-Anything** | 23,423★ | D 28 | Python | 2026-09-15 | "RAG-Anything: All-in-One RAG Framework" |
| 8 | **ragapp/ragapp** | 4,441★ | D 23 | TypeScript | 2025-01-22 | The easiest way to use Agentic RAG in any enterprise |
| 9 | **OSU-NLP-Group/HippoRAG** | 4,024★ | C 31 | Python | 2026-09-03 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long- |
| 10 | **gomate-community/TrustRAG** | 1,279★ | D 29 | Python | 2026-01-07 | TrustRAG：The RAG Framework within Reliable input,Trusted output |

## LLM 推理引擎 · LLM Inference Engines

*分类清单 15 个成熟项目 ｜ D 榜另有 48 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **pallavi-shekhar/ai-engineering-interview-questions-company-wise** | 1,253★ · 7d | D 29 ⚠新仓无发版 | Markdown | 2026-09-19 | Your Cheat Sheet For AI Engineering Interviews at Top AI Companies - Q |
| 2 | **FareedKhan-dev/kimi-k3-in-c** | 8,663★ · 56d | C 37 ⚠新仓无发版 | C | 2026-09-22 | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in |
| 3 | **bojieli/ai-infra-book** | 5,320★ · 35d | C 37 | Python | 2026-09-26 | 《深入理解 AI Infra：量化分析与系统设计》（李博杰 著）开源书稿：从硬件约束和模型架构出发，量化推导 LLM 推理与训练系统设计。含 |
| 4 | **incoai/splash** | 826★ · 8d | C 35 | Python | 2026-09-25 | A local inference engine for Apple silicon, built around the model. |
| 5 | **drumih/turbo-fieldfare** | 6,824★ · 71d | D 29 | Swift | 2026-09-22 | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |
| 6 | **datawhalechina/zero-to-sglang** | 1,292★ · 30d | D 12 ⚠新仓无发版 | Python | 2026-09-20 | Official SGLang x Datawhale course on LLM inference: understand infere |
| 7 | **syv-ai/HyperQwen** | 1,701★ · 42d | C 32 ⚠新仓无发版 | Python | 2026-09-23 | Serve large Qwen models fast on the GPUs you actually own. Qwen3.8-27B |
| 8 | **peonist-ai/halogen-flash-server** | 706★ · 31d | D 29 ⚠新仓无发版 | Shell | 2026-09-26 | The fastest way to run Qwen3.8-Flash-Next on Strix Halo (gfx1151) |
| 9 | **ARahim3/kaggle-tpu-lab** | 533★ · 26d | D 20 ⚠新仓无发版 | Python | 2026-09-15 | Frontier-class open models on a free Kaggle TPU v5e-8: GLM-5.3-Flash 3 |
| 10 | **patchy631/time-to-first-token** | 960★ · 55d | D 23 ⚠新仓无发版 | HTML | 2026-08-14 | A 10-week, 30-minutes-a-day roadmap for LLM inference serving and opti |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | +512★/7d · 爆发 1.43% | B 59 | Python | 2026-09-26 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | +557★/7d · 爆发 0.60% | B 58 | Python | 2026-09-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **open-webui/open-webui** | +631★/7d · 爆发 0.41% | C 48 | Python | 2026-09-26 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 4 | **nomic-ai/gpt4all** | +304★/7d · 爆发 0.39% | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 5 | **ggml-org/llama.cpp** | +499★/7d · 爆发 0.39% | B 53 | C++ | 2026-09-26 | LLM inference in C/C++ |
| 6 | **Mozilla-Ocho/llamafile** | +100★/7d · 爆发 0.39% | D 22 | C++ | 2026-09-25 | Distribute and run LLMs with a single file. |
| 7 | **jmorganca/ollama-js** | +16★/7d · 爆发 0.37% | D 23 | TypeScript | 2026-02-18 | Ollama JavaScript library |
| 8 | **mlc-ai/web-llm** | +66★/7d · 爆发 0.35% | D 24 | TypeScript | 2026-09-15 | High-performance In-browser LLM Inference Engine |
| 9 | **ollama/ollama** | +559★/7d · 爆发 0.31% | C 36 | Go | 2026-09-25 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, G |
| 10 | **mudler/LocalAI** | +146★/7d · 爆发 0.30% | C 32 | Go | 2026-09-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **open-webui/open-webui** | +631★ | C 48 | Python | 2026-09-26 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 2 | **ollama/ollama** | +559★ | C 36 | Go | 2026-09-25 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, G |
| 3 | **vllm-project/vllm** | +557★ | B 58 | Python | 2026-09-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 4 | **sgl-project/sglang** | +512★ | B 59 | Python | 2026-09-26 | SGLang is a high-performance serving framework for large language mode |
| 5 | **ggml-org/llama.cpp** | +499★ | B 53 | C++ | 2026-09-26 | LLM inference in C/C++ |
| 6 | **nomic-ai/gpt4all** | +304★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 7 | **mudler/LocalAI** | +146★ | C 32 | Go | 2026-09-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 8 | **Mozilla-Ocho/llamafile** | +100★ | D 22 | C++ | 2026-09-25 | Distribute and run LLMs with a single file. |
| 9 | **mlc-ai/web-llm** | +66★ | D 24 | TypeScript | 2026-09-15 | High-performance In-browser LLM Inference Engine |
| 10 | **kvcache-ai/ktransformers** | +50★ | D 28 | Python | 2026-09-23 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **sgl-project/sglang** | 1674c/100p/61a ⚠截断 | B 59 | Python | 2026-09-26 | SGLang is a high-performance serving framework for large language mode |
| 2 | **vllm-project/vllm** | 1553c/100p/73a ⚠截断 | B 58 | Python | 2026-09-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 3 | **ggml-org/llama.cpp** | 557c/100p/67a ⚠截断 | B 53 | C++ | 2026-09-26 | LLM inference in C/C++ |
| 4 | **open-webui/open-webui** | 435c/100p/9a ⚠截断 | C 48 | Python | 2026-09-26 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 5 | **mudler/LocalAI** | 430c/97p/9a (bot 3/100) ⚠截断 | C 32 | Go | 2026-09-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 6 | **ollama/ollama** | 103c/100p/53a ⚠截断 | C 36 | Go | 2026-09-25 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, G |
| 7 | **EricLBuehler/mistral.rs** | 37c/38p/13a | D 30 | Rust | 2026-09-25 | Fast, flexible LLM inference |
| 8 | **kvcache-ai/ktransformers** | 27c/32p/7a | D 28 | Python | 2026-09-23 | A Flexible Framework for Experiencing Heterogeneous LLM Inference/Fine |
| 9 | **mlc-ai/web-llm** | 10c/9p/5a | D 24 | TypeScript | 2026-09-15 | High-performance In-browser LLM Inference Engine |
| 10 | **Mozilla-Ocho/llamafile** | 8c/7p/2a (bot 1/8) | D 22 | C++ | 2026-09-25 | Distribute and run LLMs with a single file. |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ollama/ollama** | 181,744★ | C 36 | Go | 2026-09-25 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, G |
| 2 | **open-webui/open-webui** | 153,211★ | C 48 | Python | 2026-09-26 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
| 3 | **ggml-org/llama.cpp** | 129,545★ | B 53 | C++ | 2026-09-26 | LLM inference in C/C++ |
| 4 | **vllm-project/vllm** | 92,699★ | B 58 | Python | 2026-09-26 | A high-throughput and memory-efficient inference and serving engine fo |
| 5 | **nomic-ai/gpt4all** | 77,381★ | D 26 | C++ | 2025-05-27 | GPT4All: Run Local LLMs on Any Device. Open-source and available for c |
| 6 | **mudler/LocalAI** | 49,270★ | C 32 | Go | 2026-09-26 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, vo |
| 7 | **oobabooga/text-generation-webui** | 47,716★ | C 31 | Python | 2026-08-17 | Open-source desktop app for local LLMs. Text, vision, tool-calling, Op |
| 8 | **lm-sys/FastChat** | 39,552★ | D 25 | Python | 2026-05-01 | An open platform for training, serving, and evaluating large language  |
| 9 | **sgl-project/sglang** | 36,441★ | B 59 | Python | 2026-09-26 | SGLang is a high-performance serving framework for large language mode |
| 10 | **Mozilla-Ocho/llamafile** | 26,066★ | D 22 | C++ | 2026-09-25 | Distribute and run LLMs with a single file. |

## AI Agent 记忆 · AI Agent Memory

*分类清单 8 个成熟项目 ｜ D 榜另有 77 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Egonex-AI/Understand-Anything** | 84,238★ · 195d | D 20 | TypeScript | 2026-09-12 | Graphs that teach > graphs that impress. Turn any code into an interac |
| 2 | **MemPalace/mempalace** | 59,284★ · 174d | C 34 | Python | 2026-09-25 | The best-benchmarked open-source AI memory system. And it's free. |
| 3 | **TencentCloud/TencentDB-Agent-Memory** | 27,285★ · 172d | D 28 | TypeScript | 2026-09-25 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 4 | **rohitg00/agentmemory** | 28,864★ · 213d | D 18 | TypeScript | 2026-09-26 | #1 Persistent memory for AI coding agents based on real-world benchmar |
| 5 | **vectorize-io/hindsight** | 30,319★ · 331d | C 38 | Python | 2026-09-25 | Hindsight: Agent Memory That Learns |
| 6 | **StarTrail-org/PixelRAG** | 10,096★ · 120d | D 25 | Python | 2026-09-24 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginnin |
| 7 | **NxcoreAI/EverRoom** | 2,936★ · 43d | B 51 | TypeScript | 2026-09-25 | EverRoom - A workspace that remembers your projects, decisions, and so |
| 8 | **chaitanyagiri/munder-difflin** | 7,963★ · 118d | C 36 | TypeScript | 2026-09-25 | A local multi-agent harness that works with your existing Claude Code, |
| 9 | **TencentCloud/Octop** | 4,992★ · 80d | C 30 | Python | 2026-09-25 | A smarter, self-hosted AI assistant — multi-user, multi-agent. |
| 10 | **holaboss-ai/holaOS** | 11,404★ · 188d | D 23 | TypeScript | 2026-08-21 | Open-source agentic workspace enterprises can make their own. Connect  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +380★/7d · 爆发 0.58% | C 41 | Python | 2026-09-25 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **letta-ai/letta** | +98★/7d · 爆发 0.40% | C 32 | - | 2026-09-10 | Platform for stateful agents: AI with advanced memory that can learn a |
| 3 | **run-llama/llama_index** | +136★/7d · 爆发 0.26% | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 4 | **deepset-ai/haystack** | +58★/7d · 爆发 0.22% | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **memvid/memvid** | +25★/7d · 爆发 0.15% | D 26 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 6 | **pingcap/tidb** | +21★/7d · 爆发 0.05% | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | +380★ | C 41 | Python | 2026-09-25 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | +136★ | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 3 | **letta-ai/letta** | +98★ | C 32 | - | 2026-09-10 | Platform for stateful agents: AI with advanced memory that can learn a |
| 4 | **deepset-ai/haystack** | +58★ | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **memvid/memvid** | +25★ | D 26 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 6 | **pingcap/tidb** | +21★ | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 7 | **langchain-ai/langmem** | +13★ | D 21 | Python | 2026-09-09 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepset-ai/haystack** | 257c/89p/40a (bot 11/100) ⚠截断 | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 2 | **mem0ai/mem0** | 52c/92p/48a (bot 8/100) ⚠截断 | C 41 | Python | 2026-09-25 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 3 | **pingcap/tidb** | 166c/99p/21a (bot 1/100) ⚠截断 | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **run-llama/llama_index** | 45c/94p/55a (bot 6/100) ⚠截断 | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 5 | **langchain-ai/langmem** | 6c/5p/3a (bot 1/6) | D 21 | Python | 2026-09-09 |  |
| 6 | **getzep/zep-python** | 3c/2p/2a (bot 2/4) | C 44 | Python | 2026-09-24 | Build Agents That Recall What Matters.  Systematically engineer releva |
| 7 | **letta-ai/letta** | 2c/1p/1a (bot 1/2) | C 32 | - | 2026-09-10 | Platform for stateful agents: AI with advanced memory that can learn a |
| 8 | **memvid/memvid** | 0c/0p/0a | D 26 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **mem0ai/mem0** | 66,005★ | C 41 | Python | 2026-09-25 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI  |
| 2 | **run-llama/llama_index** | 52,321★ | C 43 | Python | 2026-09-25 | LlamaIndex is the document processing platform for AI |
| 3 | **pingcap/tidb** | 40,589★ | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 4 | **deepset-ai/haystack** | 26,605★ | C 44 | Python | 2026-09-25 | Open-source AI orchestration framework for building context-engineered |
| 5 | **letta-ai/letta** | 24,892★ | C 32 | - | 2026-09-10 | Platform for stateful agents: AI with advanced memory that can learn a |
| 6 | **memvid/memvid** | 16,557★ | D 26 | Rust | 2026-07-14 | Memory layer for AI Agents. Replace complex RAG pipelines with a serve |
| 7 | **langchain-ai/langmem** | 1,684★ | D 21 | Python | 2026-09-09 |  |
| 8 | **getzep/zep-python** | 208★ | C 44 | Python | 2026-09-24 | Build Agents That Recall What Matters.  Systematically engineer releva |

## 向量数据库 · Vector Database & Vector Store

*分类清单 11 个成熟项目 ｜ D 榜另有 79 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **TencentCloud/TencentDB-Agent-Memory** | 27,285★ · 172d | D 28 | TypeScript | 2026-09-25 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turn |
| 2 | **RyanCodrai/turbovec** | 17,244★ · 184d | D 28 | Rust | 2026-09-13 | A vector index built on TurboQuant, written in Rust with Python bindin |
| 3 | **alibaba/zvec** | 16,005★ · 295d | D 22 | C++ | 2026-09-26 | A lightweight, lightning-fast, in-process vector database |
| 4 | **zvec-ai/zvec-grep** | 3,783★ · 78d | D 14 ⚠新仓无发版 | Rust | 2026-09-24 | Local-first search across your workspace, built for humans and AI agen |
| 5 | **MinishLab/semble** | 6,143★ · 173d | C 32 | Python | 2026-09-25 | Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than g |
| 6 | **xerj-org/xerj** | 2,486★ · 88d | C 40 | Rust | 2026-09-25 | XERJ is the new way for AI to search data. Its autoindex capability ac |
| 7 | **FlowElement-xinliuyuansu/m_flow** | 4,508★ · 179d | D 27 | Python | 2026-09-01 | A bio-inspired cognitive memory engine — a new paradigm for Graph RAG. |
| 8 | **Ontos-AI/knowhere** | 3,512★ · 149d | C 38 | Python | 2026-09-23 | Knowhere extracts, parses, and outputs structured chunks ready for AI  |
| 9 | **giancarloerra/SocratiCode** | 3,318★ · 212d | C 45 | TypeScript | 2026-09-24 | Enterprise-grade (40m+ LOC) codebase intelligence, zero-setup, local & |
| 10 | **EverMind-AI/SkillCorpus** | 667★ · 46d | B 59 | Python | 2026-09-24 | Open-source infrastructure that turns scattered SKILL.md files into cu |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +140★/7d · 爆发 0.40% | D 26 | Rust | 2026-09-25 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **pgvector/pgvector** | +73★/7d · 爆发 0.32% | D 24 | C | 2026-09-26 | Open-source vector similarity search for Postgres |
| 3 | **chroma-core/chroma** | +90★/7d · 爆发 0.31% | D 28 | Rust | 2026-09-26 | Search infrastructure for AI |
| 4 | **opensearch-project/OpenSearch** | +35★/7d · 爆发 0.25% | C 44 | Java | 2026-09-25 | 🔎 Open source distributed and RESTful search engine. |
| 5 | **milvus-io/milvus** | +84★/7d · 爆发 0.18% | C 39 | Go | 2026-09-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 6 | **weaviate/weaviate** | +26★/7d · 爆发 0.15% | C 35 | Go | 2026-09-26 | Weaviate is an open-source vector database that stores both objects an |
| 7 | **pingcap/tidb** | +21★/7d · 爆发 0.05% | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 8 | **elastic/elasticsearch** | +23★/7d · 爆发 0.03% | B 69 | Java | 2026-09-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 9 | **redis/redis** | +20★/7d · 爆发 0.03% | B 64 | C | 2026-09-24 | For developers, who are building real-time data-driven applications, R |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **qdrant/qdrant** | +140★ | D 26 | Rust | 2026-09-25 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 2 | **chroma-core/chroma** | +90★ | D 28 | Rust | 2026-09-26 | Search infrastructure for AI |
| 3 | **milvus-io/milvus** | +84★ | C 39 | Go | 2026-09-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pgvector/pgvector** | +73★ | D 24 | C | 2026-09-26 | Open-source vector similarity search for Postgres |
| 5 | **opensearch-project/OpenSearch** | +35★ | C 44 | Java | 2026-09-25 | 🔎 Open source distributed and RESTful search engine. |
| 6 | **weaviate/weaviate** | +26★ | C 35 | Go | 2026-09-26 | Weaviate is an open-source vector database that stores both objects an |
| 7 | **elastic/elasticsearch** | +23★ | B 69 | Java | 2026-09-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 8 | **pingcap/tidb** | +21★ | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 9 | **redis/redis** | +20★ | B 64 | C | 2026-09-24 | For developers, who are building real-time data-driven applications, R |
| 10 | **mongodb/mongo** | +0★ | C 46 | C++ | 2026-09-25 | The MongoDB Database |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 1349c/99p/49a (bot 1/100) ⚠截断 | B 69 | Java | 2026-09-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **weaviate/weaviate** | 1343c/99p/20a (bot 1/100) ⚠截断 | C 35 | Go | 2026-09-26 | Weaviate is an open-source vector database that stores both objects an |
| 3 | **milvus-io/milvus** | 231c/100p/35a ⚠截断 | C 39 | Go | 2026-09-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **qdrant/qdrant** | 220c/84p/24a (bot 16/100) ⚠截断 | D 26 | Rust | 2026-09-25 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 5 | **pingcap/tidb** | 166c/99p/21a (bot 1/100) ⚠截断 | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 6 | **mongodb/mongo** | 461c/6p/4a | C 46 | C++ | 2026-09-25 | The MongoDB Database |
| 7 | **opensearch-project/OpenSearch** | 120c/91p/46a (bot 9/100) ⚠截断 | C 44 | Java | 2026-09-25 | 🔎 Open source distributed and RESTful search engine. |
| 8 | **redis/redis** | 39c/98p/44a (bot 2/100) ⚠截断 | B 64 | C | 2026-09-24 | For developers, who are building real-time data-driven applications, R |
| 9 | **chroma-core/chroma** | 38c/100p/43a ⚠截断 | D 28 | Rust | 2026-09-26 | Search infrastructure for AI |
| 10 | **pgvector/pgvector** | 2c/7p/7a | D 24 | C | 2026-09-26 | Open-source vector similarity search for Postgres |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **elastic/elasticsearch** | 77,994★ | B 69 | Java | 2026-09-26 | Free and Open Source, Distributed, RESTful Search Engine |
| 2 | **redis/redis** | 76,484★ | B 64 | C | 2026-09-24 | For developers, who are building real-time data-driven applications, R |
| 3 | **milvus-io/milvus** | 46,253★ | C 39 | Go | 2026-09-26 | Milvus is a high-performance, cloud-native vector database built for s |
| 4 | **pingcap/tidb** | 40,589★ | C 47 | Go | 2026-09-26 | TiDB is built for agentic workloads that grow unpredictably, with ACID |
| 5 | **qdrant/qdrant** | 34,831★ | D 26 | Rust | 2026-09-25 | Qdrant - High-performance, massive-scale Vector Database and Vector Se |
| 6 | **chroma-core/chroma** | 29,383★ | D 28 | Rust | 2026-09-26 | Search infrastructure for AI |
| 7 | **mongodb/mongo** | 28,590★ | C 46 | C++ | 2026-09-25 | The MongoDB Database |
| 8 | **pgvector/pgvector** | 23,161★ | D 24 | C | 2026-09-26 | Open-source vector similarity search for Postgres |
| 9 | **weaviate/weaviate** | 16,848★ | C 35 | Go | 2026-09-26 | Weaviate is an open-source vector database that stores both objects an |
| 10 | **opensearch-project/OpenSearch** | 13,776★ | C 44 | Java | 2026-09-25 | 🔎 Open source distributed and RESTful search engine. |

## AI 图像生成 · AI Image Generation

*分类清单 14 个成熟项目 ｜ D 榜另有 77 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **calesthio/OpenMontage** | 61,328★ · 181d | D 23 | Python | 2026-09-06 | World's first open-source, agentic video production system. 12 product |
| 2 | **op7418/guizang-ppt-skill** | 26,961★ · 156d | D 10 | HTML | 2026-08-07 | AI-agent Skill for generating polished HTML slide decks: editorial mag |
| 3 | **s1dashu/ip-as-logo-skill** | 5,535★ · 39d | D 3 ⚠关注比异常/新仓无发版 | - | 2026-08-22 | A compact Agent Skill for highly simplified, rounded, subtly neo-skeuo |
| 4 | **EvoLinkAI/awesome-gpt-image-2-API-and-Prompts** | 17,246★ · 161d | D 28 | Python | 2026-07-18 | GPT-Image-2 API and Prompts |
| 5 | **helloianneo/ian-xiaohei-illustrations** | 12,104★ · 122d | D 14 ⚠关注比异常 | - | 2026-09-24 | 中文小黑怪诞正文配图生成 Skill | 16:9 白底手绘 | 少量红橙蓝批注 | Codex Skill |
| 6 | **ATH-MaaS/Pixelle-Video** | 28,422★ · 323d | D 23 | Python | 2026-06-14 | 🚀 AI 全自动短视频引擎 | AI Fully Automated Short Video Engine |
| 7 | **yanliudesign/mono-color-skill** | 3,271★ · 38d | D 0 ⚠新仓无发版 | Python | 2026-09-02 | One-ink editorial print image skill — warm paper, halftone photography |
| 8 | **HBAI-Ltd/Toonflow-app** | 16,041★ · 240d | B 50 | TypeScript | 2026-09-25 | Toonflow 是开源 AI 创作平台，融合无限画布、AI Agent 与可视化工作流，支持图像生成、视频生成、智能分镜及短剧创作。支持本 |
| 9 | **YouMind-OpenLab/awesome-gpt-image-2** | 9,951★ · 163d | D 29 | TypeScript | 2026-09-26 | 🚀 World's largest GPT Image 2 prompt library, updated daily — 2000+ cu |
| 10 | **op7418/guizang-social-card-skill** | 7,252★ · 122d | D 8 ⚠关注比异常 | HTML | 2026-07-01 | 🪧 Claude Code / Codex skill — generate Xiaohongshu carousels & WeChat  |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +968★/7d · 爆发 0.72% | C 35 | Python | 2026-09-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | +138★/7d · 爆发 0.49% | C 34 | Python | 2026-09-25 | Invoke is a leading creative engine for Stable Diffusion models, empow |
| 3 | **mcmonkeyprojects/SwarmUI** | +22★/7d · 爆发 0.48% | D 28 | C# | 2026-09-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 4 | **black-forest-labs/flux** | +66★/7d · 爆发 0.25% | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 5 | **InstantID/InstantID** | +22★/7d · 爆发 0.18% | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |
| 6 | **huggingface/diffusers** | +44★/7d · 爆发 0.13% | C 46 | Python | 2026-09-26 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 7 | **lllyasviel/ControlNet** | +42★/7d · 爆发 0.12% | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 8 | **Stability-AI/generative-models** | +25★/7d · 爆发 0.09% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **CompVis/stable-diffusion** | +40★/7d · 爆发 0.05% | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | +968★ | C 35 | Python | 2026-09-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **invoke-ai/InvokeAI** | +138★ | C 34 | Python | 2026-09-25 | Invoke is a leading creative engine for Stable Diffusion models, empow |
| 3 | **black-forest-labs/flux** | +66★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 4 | **huggingface/diffusers** | +44★ | C 46 | Python | 2026-09-26 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 5 | **lllyasviel/ControlNet** | +42★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 6 | **CompVis/stable-diffusion** | +40★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 7 | **Stability-AI/generative-models** | +25★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 8 | **mcmonkeyprojects/SwarmUI** | +22★ | D 28 | C# | 2026-09-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 9 | **InstantID/InstantID** | +22★ | D 13 | Python | 2024-07-18 | InstantID: Zero-shot Identity-Preserving Generation in Seconds 🔥 |
| 10 | **XLabs-AI/x-flux** | +4★ | D 12 | Python | 2024-11-08 |  |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **comfyanonymous/ComfyUI** | 195c/99p/36a (bot 1/100) ⚠截断 | C 35 | Python | 2026-09-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 2 | **huggingface/diffusers** | 87c/81p/52a (bot 19/100) ⚠截断 | C 46 | Python | 2026-09-26 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 3 | **mcmonkeyprojects/SwarmUI** | 133c/14p/5a | D 28 | C# | 2026-09-24 | SwarmUI (formerly StableSwarmUI), A Modular Stable Diffusion Web-User- |
| 4 | **invoke-ai/InvokeAI** | 29c/27p/13a | C 34 | Python | 2026-09-25 | Invoke is a leading creative engine for Stable Diffusion models, empow |
| 5 | **AUTOMATIC1111/stable-diffusion-webui** | 0c/8p/6a | C 40 | Python | 2026-03-02 | Stable Diffusion web UI |
| 6 | **lllyasviel/stable-diffusion-webui-forge** | 0c/2p/1a | D 25 | Python | 2025-07-31 |  |
| 7 | **lllyasviel/Fooocus** | 0c/1p/1a | C 38 | Python | 2025-12-01 | Focus on prompting and generating |
| 8 | **Stability-AI/StableCascade** | 0c/0p/0a | D 12 | Jupyter Notebook | 2024-07-25 | Official Code for Stable Cascade |
| 9 | **CompVis/stable-diffusion** | 0c/0p/0a | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 10 | **XLabs-AI/x-flux** | 0c/0p/0a | D 12 | Python | 2024-11-08 |  |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **AUTOMATIC1111/stable-diffusion-webui** | 165,132★ | C 40 | Python | 2026-03-02 | Stable Diffusion web UI |
| 2 | **comfyanonymous/ComfyUI** | 135,017★ | C 35 | Python | 2026-09-26 | The most powerful and modular diffusion model GUI, api and backend wit |
| 3 | **CompVis/stable-diffusion** | 73,480★ | D 24 | Jupyter Notebook | 2024-06-18 | A latent text-to-image diffusion model |
| 4 | **lllyasviel/Fooocus** | 53,182★ | C 38 | Python | 2025-12-01 | Focus on prompting and generating |
| 5 | **huggingface/diffusers** | 34,607★ | C 46 | Python | 2026-09-26 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and a |
| 6 | **lllyasviel/ControlNet** | 34,124★ | D 14 | Python | 2024-02-25 | Let us control diffusion models! |
| 7 | **invoke-ai/InvokeAI** | 28,297★ | C 34 | Python | 2026-09-25 | Invoke is a leading creative engine for Stable Diffusion models, empow |
| 8 | **Stability-AI/generative-models** | 27,299★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 9 | **black-forest-labs/flux** | 25,980★ | D 12 | Python | 2025-07-31 | Official inference repo for FLUX.1 models |
| 10 | **lllyasviel/stable-diffusion-webui-forge** | 13,032★ | D 25 | Python | 2025-07-31 |  |

## AI 视频生成 · AI Video Generation

*分类清单 8 个成熟项目 ｜ D 榜另有 76 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **calesthio/OpenMontage** | 61,328★ · 181d | D 23 | Python | 2026-09-06 | World's first open-source, agentic video production system. 12 product |
| 2 | **hypit-ai/hypit** | 16,129★ · 59d | C 42 ⚠关注比异常 | TypeScript | 2026-09-25 | Clone any viral video with AI agents. Not just a script, the whole wor |
| 3 | **Vincentwei1021/video-shotcraft** | 9,589★ · 69d | D 29 ⚠关注比异常 | TypeScript | 2026-09-23 | AI video skill for Claude Code & Codex — cinematic product videos with |
| 4 | **Vincentwei1021/anything2explainer** | 2,071★ · 18d | C 30 ⚠新仓无发版 | TypeScript | 2026-09-18 | Topic in, narrated explainer video out. A Claude Code / Codex skill th |
| 5 | **ATH-MaaS/Pixelle-Video** | 28,422★ · 323d | D 23 | Python | 2026-06-14 | 🚀 AI 全自动短视频引擎 | AI Fully Automated Short Video Engine |
| 6 | **HBAI-Ltd/Toonflow-app** | 16,041★ · 240d | B 50 | TypeScript | 2026-09-25 | Toonflow 是开源 AI 创作平台，融合无限画布、AI Agent 与可视化工作流，支持图像生成、视频生成、智能分镜及短剧创作。支持本 |
| 7 | **waooAI/waoowaoo** | 14,287★ · 247d | C 37 | TypeScript | 2026-09-21 | 首家工业级全流程 AI 影视生产平台。Industry-first professional AI Agent platform for c |
| 8 | **LearnPrompt/awesome-seedance** | 1,414★ · 31d | C 38 | JavaScript | 2026-09-26 | 🎬 Evidence-led Seedance 2.5 / 2.0 prompt library: 463 cases traced to  |
| 9 | **nexu-io/html-video** | 4,616★ · 122d | D 19 | HTML | 2026-06-21 | Programmatic video for coding agents — HTML to video on your laptop. T |
| 10 | **dramaclaw/dramaclaw** | 6,527★ · 183d | C 42 | Python | 2026-09-24 | A general-purpose AIGC video engine: script to finished film in one pi |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +113★/7d · 爆发 0.96% | D 24 | Jupyter Notebook | 2026-09-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +95★/7d · 爆发 0.56% | C 36 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **hpcaitech/Open-Sora** | +60★/7d · 爆发 0.20% | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 4 | **Stability-AI/generative-models** | +25★/7d · 爆发 0.09% | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | +113★ | D 24 | Jupyter Notebook | 2026-09-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **Wan-Video/Wan2.1** | +95★ | C 36 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 3 | **hpcaitech/Open-Sora** | +60★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 4 | **Stability-AI/generative-models** | +25★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 5 | **aigc-apps/VideoX-Fun** | +9★ | D 22 | Python | 2026-09-24 | 📹 A more flexible framework that can generate videos at any resolution |
| 6 | **PKU-YuanGroup/Open-Sora-Plan** | +8★ | D 16 | Python | 2026-03-08 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 7 | **AILab-CVC/VideoCrafter** | +8★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **zai-org/CogVideo** | +0★ | D 28 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **NVIDIA/Cosmos** | 15c/28p/14a | D 24 | Jupyter Notebook | 2026-09-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 2 | **aigc-apps/VideoX-Fun** | 5c/6p/4a | D 22 | Python | 2026-09-24 | 📹 A more flexible framework that can generate videos at any resolution |
| 3 | **hpcaitech/Open-Sora** | 0c/1p/1a | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 4 | **Wan-Video/Wan2.1** | 0c/1p/1a | C 36 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 5 | **PKU-YuanGroup/Open-Sora-Plan** | 0c/0p/0a | D 16 | Python | 2026-03-08 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 6 | **zai-org/CogVideo** | 0c/0p/0a | D 28 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 7 | **Stability-AI/generative-models** | 0c/0p/0a | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 8 | **AILab-CVC/VideoCrafter** | 0c/0p/0a | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **hpcaitech/Open-Sora** | 29,837★ | C 32 | Python | 2026-04-09 | Open-Sora: Democratizing Efficient Video Production for All |
| 2 | **Stability-AI/generative-models** | 27,299★ | D 17 | Python | 2025-12-16 | Generative Models by Stability AI |
| 3 | **Wan-Video/Wan2.1** | 17,047★ | C 36 | Python | 2026-03-05 | Wan: Open and Advanced Large-Scale Video Generative Models |
| 4 | **zai-org/CogVideo** | 13,041★ | D 28 | Python | 2025-11-04 | text and image to video generation: CogVideoX (2024) and CogVideo (ICL |
| 5 | **PKU-YuanGroup/Open-Sora-Plan** | 12,209★ | D 16 | Python | 2026-03-08 | This project aim to reproduce Sora (Open AI T2V model), we wish the op |
| 6 | **NVIDIA/Cosmos** | 11,912★ | D 24 | Jupyter Notebook | 2026-09-23 | NVIDIA Cosmos is an open platform of world models, datasets, and tools |
| 7 | **AILab-CVC/VideoCrafter** | 5,082★ | D 13 | Python | 2026-01-09 | VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diff |
| 8 | **aigc-apps/VideoX-Fun** | 2,258★ | D 22 | Python | 2026-09-24 | 📹 A more flexible framework that can generate videos at any resolution |

## 文档生成 · Documentation Generator

*分类清单 22 个成熟项目 ｜ D 榜另有 37 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **leter/zh-tech-writing** | 239★ · 2d | D 12 ⚠新仓无发版 | - | 2026-09-24 | 写中文技术文档的 Agent Skill，基于阮一峰《中文技术文档的写作规范》：短句、平实、没有 AI 腔 |
| 2 | **yusufkaraaslan/Skill_Seekers** | 15,034★ · 344d | D 28 | Python | 2026-09-20 | Convert documentation websites, GitHub repositories, and PDFs into Cla |
| 3 | **repowise-dev/repowise** | 7,041★ · 187d | C 38 | Python | 2026-09-26 | Codebase intelligence for AI and humans: code health scores, auto-gene |
| 4 | **agent0ai/dox** | 1,466★ · 117d | D 29 | - | 2026-09-01 | Self-documenting AGENTS.md |
| 5 | **oh-my-mermaid/oh-my-mermaid** | 2,271★ · 188d | D 12 | TypeScript | 2026-04-07 | Turn complex codebases into clear, navigable architecture diagrams wit |
| 6 | **CHENG-LIANG1/real-company-interview-ai-coding-projects** | 351★ · 31d | D 16 ⚠新仓无发版 | - | 2026-08-26 | 三个匿名化真实 AI Coding 面试项目题与一套通用解题方法 |
| 7 | **mex-memory/mex** | 1,731★ · 189d | C 32 | TypeScript | 2026-09-25 | Team memory for engineers and their AI agents. Lives in your repo. Sha |
| 8 | **openedclaude/claude-reviews-claude** | 1,620★ · 179d | C 37 | - | 2026-04-01 | Claude reads its own source code — 17-chapter architectural deep-dive  |
| 9 | **westpoint-io/mimik** | 1,279★ · 190d | C 36 | TypeScript | 2026-09-25 | 🪄 A browser extension that captures your workflow as you click and tur |
| 10 | **imxv/Pretty-mermaid-skills** | 1,478★ · 239d | D 13 | JavaScript | 2026-08-22 | AI Agent Skill to generate and render beautiful Mermaid diagrams as SV |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +75★/7d · 爆发 0.57% | C 34 ⚠关注比异常 | TypeScript | 2026-09-25 | The beautiful & flexible React.js docs framework. |
| 2 | **vuejs/vitepress** | +26★/7d · 爆发 0.14% | C 41 | TypeScript | 2026-09-24 | Vite & Vue powered static site generator. |
| 3 | **squidfunk/mkdocs-material** | +32★/7d · 爆发 0.12% | C 39 | Python | 2026-09-15 | Documentation that simply works |
| 4 | **getzola/zola** | +18★/7d · 爆发 0.10% | C 31 | Rust | 2026-09-25 | A fast static site generator in a single binary with everything built- |
| 5 | **docsifyjs/docsify** | +31★/7d · 爆发 0.10% | C 44 | JavaScript | 2026-09-20 | 🃏 A magical documentation site generator. |
| 6 | **11ty/eleventy** | +18★/7d · 爆发 0.09% | D 19 ⚠高星低采用 | JavaScript | 2026-09-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 7 | **GitbookIO/gitbook** | +22★/7d · 爆发 0.08% | C 40 | TypeScript | 2026-09-25 | The open source frontend for GitBook doc sites |
| 8 | **mkdocs/mkdocs** | +17★/7d · 爆发 0.08% | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | +75★ | C 34 ⚠关注比异常 | TypeScript | 2026-09-25 | The beautiful & flexible React.js docs framework. |
| 2 | **squidfunk/mkdocs-material** | +32★ | C 39 | Python | 2026-09-15 | Documentation that simply works |
| 3 | **docsifyjs/docsify** | +31★ | C 44 | JavaScript | 2026-09-20 | 🃏 A magical documentation site generator. |
| 4 | **vuejs/vitepress** | +26★ | C 41 | TypeScript | 2026-09-24 | Vite & Vue powered static site generator. |
| 5 | **GitbookIO/gitbook** | +22★ | C 40 | TypeScript | 2026-09-25 | The open source frontend for GitBook doc sites |
| 6 | **getzola/zola** | +18★ | C 31 | Rust | 2026-09-25 | A fast static site generator in a single binary with everything built- |
| 7 | **11ty/eleventy** | +18★ | D 19 ⚠高星低采用 | JavaScript | 2026-09-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 8 | **mkdocs/mkdocs** | +17★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 9 | **hexojs/hexo** | +14★ | D 22 ⚠高星低采用 | TypeScript | 2026-08-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 10 | **vuejs/vuepress** | +13★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **fuma-nama/fumadocs** | 110c/40p/8a (bot 16/56) | C 34 ⚠关注比异常 | TypeScript | 2026-09-25 | The beautiful & flexible React.js docs framework. |
| 2 | **facebook/docusaurus** | 79c/83p/21a (bot 17/100) ⚠截断 | C 38 | TypeScript | 2026-09-25 | Easy to maintain open source documentation websites. |
| 3 | **GitbookIO/gitbook** | 67c/76p/14a | C 40 | TypeScript | 2026-09-25 | The open source frontend for GitBook doc sites |
| 4 | **google/docsy** | 56c/63p/4a (bot 5/68) | B 56 | JavaScript | 2026-09-24 | Hugo theme for open source documentation |
| 5 | **readthedocs/readthedocs.org** | 43c/53p/12a (bot 4/57) | B 69 | Python | 2026-09-25 | The source code that powers readthedocs.org |
| 6 | **vuejs/vitepress** | 46c/50p/16a (bot 1/51) | C 41 | TypeScript | 2026-09-24 | Vite & Vue powered static site generator. |
| 7 | **doxygen/doxygen** | 75c/34p/9a | C 47 | C++ | 2026-09-25 | Official doxygen git repository |
| 8 | **sphinx-doc/sphinx** | 1c/40p/29a | B 55 | Python | 2026-09-21 | The Sphinx documentation generator |
| 9 | **rust-lang/mdBook** | 48c/15p/9a (bot 4/19) | D 22 | Rust | 2026-09-18 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 10 | **getzola/zola** | 21c/10p/5a | C 31 | Rust | 2026-09-25 | A fast static site generator in a single binary with everything built- |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **facebook/docusaurus** | 66,343★ | C 38 | TypeScript | 2026-09-25 | Easy to maintain open source documentation websites. |
| 2 | **hexojs/hexo** | 41,781★ | D 22 ⚠高星低采用 | TypeScript | 2026-08-29 | A fast, simple & powerful blog framework, powered by Node.js. |
| 3 | **docsifyjs/docsify** | 31,528★ | C 44 | JavaScript | 2026-09-20 | 🃏 A magical documentation site generator. |
| 4 | **GitbookIO/gitbook** | 29,043★ | C 40 | TypeScript | 2026-09-25 | The open source frontend for GitBook doc sites |
| 5 | **squidfunk/mkdocs-material** | 27,504★ | C 39 | Python | 2026-09-15 | Documentation that simply works |
| 6 | **vuejs/vuepress** | 22,727★ | C 42 | JavaScript | 2024-08-07 | 📝 Minimalistic Vue-powered static site generator |
| 7 | **mkdocs/mkdocs** | 22,469★ | C 33 | Python | 2025-10-20 | Project documentation with Markdown. |
| 8 | **rust-lang/mdBook** | 22,175★ | D 22 | Rust | 2026-09-18 | Create book from markdown files. Like Gitbook but implemented in Rust |
| 9 | **11ty/eleventy** | 19,934★ | D 19 ⚠高星低采用 | JavaScript | 2026-09-25 | A simpler site generator. Transforms a directory of templates (of vary |
| 10 | **vuejs/vitepress** | 18,349★ | C 41 | TypeScript | 2026-09-24 | Vite & Vue powered static site generator. |

## 游戏引擎 · Game Engine

*分类清单 50 个成熟项目 ｜ D 榜另有 40 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **Donchitos/Claude-Code-Game-Studios** | 25,444★ · 226d | C 32 | Shell | 2026-09-24 | Turn Claude Code into a full game dev studio — 49 AI agents, 72 workfl |
| 2 | **Facepunch/sbox-public** | 6,474★ · 306d | D 28 | C# | 2026-09-25 | s&box is a modern game engine, built on Valve's Source 2 and the lates |
| 3 | **Junchao-cs/SolarWM** | 712★ · 36d | D 18 ⚠新仓无发版 | Python | 2026-09-22 | Open data and scalable training for long-horizon video world models. |
| 4 | **aldegad/sprite-gen** | 1,873★ · 137d | C 34 | Python | 2026-09-26 | Generate clean 2D game sprites & animation atlases — component-row pip |
| 5 | **gamedev-skills/awesome-gamedev-agent-skills** | 1,161★ · 94d | D 29 | Python | 2026-09-25 | 73 game-dev skills for AI coding agents — Godot, Unity, Unreal, Phaser |
| 6 | **iamlukethedev/Claw3D** | 2,256★ · 195d | C 46 | TypeScript | 2026-08-21 | Claw3D is an open source 3D engine built on OpenClaw for creating game |
| 7 | **scenario-labs/skills** | 516★ · 45d | C 34 | Python | 2026-09-26 | Get production-ready images, video, audio, and 3D from any AI agent: s |
| 8 | **zenstory-ai/novel-to-game** | 801★ · 70d | D 24 | Markdown | 2026-09-21 | Agent skills for source-grounded novel-to-game adaptation (小说改编游戏 / st |
| 9 | **iamlukethedev/Hermes3D** | 422★ · 40d | D 24 ⚠新仓无发版 | TypeScript | 2026-08-29 | Hermes3D is an open source 3D engine built on Hermes Agents for creati |
| 10 | **Hugo-Dz/spritefusion-pixel-snapper** | 3,202★ · 306d | D 25 | Rust | 2026-07-16 | A tool to snap pixels to a perfect grid. Designed to fix messy and inc |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **4ian/GDevelop** | +126★/7d · 爆发 0.47% | D 29 | JavaScript | 2026-09-25 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 2 | **playcanvas/engine** | +43★/7d · 爆发 0.25% | C 44 | JavaScript | 2026-09-26 | Powerful web graphics runtime built on WebGL, WebGPU, WebXR and glTF |
| 3 | **o3de/o3de** | +23★/7d · 爆发 0.24% | C 48 | C++ | 2026-09-26 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 4 | **love2d/love** | +20★/7d · 爆发 0.23% | D 26 | C++ | 2026-09-20 | LÖVE is an awesome 2D game framework for Lua. |
| 5 | **godotengine/godot** | +147★/7d · 爆发 0.12% | C 48 | C++ | 2026-09-25 | Godot Engine – Multi-platform 2D and 3D game engine |
| 6 | **raysan5/raylib** | +40★/7d · 爆发 0.11% | C 30 | C | 2026-09-25 | A simple and easy-to-use library to enjoy videogames programming |
| 7 | **BabylonJS/Babylon.js** | +17★/7d · 爆发 0.07% | B 50 | TypeScript | 2026-09-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 8 | **pixijs/pixijs** | +26★/7d · 爆发 0.05% | C 37 | TypeScript | 2026-09-25 | The HTML5 Creation Engine: Create beautiful digital content with the f |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | +147★ | C 48 | C++ | 2026-09-25 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **4ian/GDevelop** | +126★ | D 29 | JavaScript | 2026-09-25 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 3 | **playcanvas/engine** | +43★ | C 44 | JavaScript | 2026-09-26 | Powerful web graphics runtime built on WebGL, WebGPU, WebXR and glTF |
| 4 | **raysan5/raylib** | +40★ | C 30 | C | 2026-09-25 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **pixijs/pixijs** | +26★ | C 37 | TypeScript | 2026-09-25 | The HTML5 Creation Engine: Create beautiful digital content with the f |
| 6 | **o3de/o3de** | +23★ | C 48 | C++ | 2026-09-26 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 7 | **love2d/love** | +20★ | D 26 | C++ | 2026-09-20 | LÖVE is an awesome 2D game framework for Lua. |
| 8 | **BabylonJS/Babylon.js** | +17★ | B 50 | TypeScript | 2026-09-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 9 | **SFTtech/openage** | +12★ | D 28 | Python | 2026-09-26 | Clone of the Age of Empires II engine 🚀 |
| 10 | **libgdx/libgdx** | +11★ | B 62 | Java | 2026-09-24 | Desktop/Android/HTML5/iOS Java game development framework |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 669c/100p/60a ⚠截断 | C 48 | C++ | 2026-09-25 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **hajimehoshi/ebiten** | 504c/100p/6a ⚠截断 | C 33 | Go | 2026-09-26 | A dead simple 2D game engine for Go |
| 3 | **stride3d/stride** | 366c/79p/16a | C 44 | C# | 2026-09-25 | Stride (formerly Xenko), a free and open-source cross-platform C# game |
| 4 | **playcanvas/engine** | 297c/100p/8a ⚠截断 | C 44 | JavaScript | 2026-09-26 | Powerful web graphics runtime built on WebGL, WebGPU, WebXR and glTF |
| 5 | **bevyengine/bevy** | 243c/90p/38a (bot 10/100) ⚠截断 | C 31 | Rust | 2026-09-25 | A refreshingly simple data-driven game engine built in Rust |
| 6 | **OpenRCT2/OpenRCT2** | 165c/100p/30a ⚠截断 | C 36 | C++ | 2026-09-25 | An open source re-implementation of RollerCoaster Tycoon 2 🎢 |
| 7 | **BabylonJS/Babylon.js** | 97c/88p/23a (bot 9/97) | B 50 | TypeScript | 2026-09-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 8 | **o3de/o3de** | 85c/94p/21a | C 48 | C++ | 2026-09-26 | Open 3D Engine (O3DE) is an Apache 2.0-licensed multi-platform 3D engi |
| 9 | **raysan5/raylib** | 87c/74p/47a | C 30 | C | 2026-09-25 | A simple and easy-to-use library to enjoy videogames programming |
| 10 | **4ian/GDevelop** | 98c/84p/7a (bot 16/100) ⚠截断 | D 29 | JavaScript | 2026-09-25 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **godotengine/godot** | 117,792★ | C 48 | C++ | 2026-09-25 | Godot Engine – Multi-platform 2D and 3D game engine |
| 2 | **bevyengine/bevy** | 48,385★ | C 31 | Rust | 2026-09-25 | A refreshingly simple data-driven game engine built in Rust |
| 3 | **pixijs/pixijs** | 48,228★ | C 37 | TypeScript | 2026-09-25 | The HTML5 Creation Engine: Create beautiful digital content with the f |
| 4 | **raysan5/raylib** | 34,872★ | C 30 | C | 2026-09-25 | A simple and easy-to-use library to enjoy videogames programming |
| 5 | **4ian/GDevelop** | 26,870★ | D 29 | JavaScript | 2026-09-25 | 🎮 Open-source, cross-platform 2D/3D/multiplayer game engine designed f |
| 6 | **BabylonJS/Babylon.js** | 26,113★ | B 50 | TypeScript | 2026-09-26 | Babylon.js is a powerful, beautiful, simple, and open game and renderi |
| 7 | **libgdx/libgdx** | 25,410★ | B 62 | Java | 2026-09-24 | Desktop/Android/HTML5/iOS Java game development framework |
| 8 | **cocos2d/cocos2d-x** | 19,193★ | B 59 | C++ | 2025-05-09 | Cocos2d-x is a suite of open-source, cross-platform, game-development  |
| 9 | **OpenRA/OpenRA** | 17,438★ | C 43 | C# | 2026-09-25 | Open Source real-time strategy game engine for early Westwood games su |
| 10 | **playcanvas/engine** | 16,928★ | C 44 | JavaScript | 2026-09-26 | Powerful web graphics runtime built on WebGL, WebGPU, WebXR and glTF |

## Web 框架 · Web Framework

*分类清单 50 个成熟项目 ｜ D 榜另有 4 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **ultimo-rs/ultimo** | 775★ · 309d | D 22 | Rust | 2026-09-22 | Rust web framework with automatic TypeScript client generation |
| 2 | **justrach/merjs** | 354★ · 207d | D 18 | Zig | 2026-08-26 | A Zig-native web framework. File-based routing, SSR, type-safe APIs, W |
| 3 | **ziex-dev/ziex** | 350★ · 332d | D 21 | Zig | 2026-09-25 | Full-stack web framework for Zig. HTML syntax within Zig code, just li |
| 4 | **nelthaarion/breeze** | 213★ · 332d | C 44 | Go | 2026-09-17 | Breeze — High-Performance Golang Web Framework |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **tokio-rs/axum** | +58★/7d · 爆发 0.21% | D 23 | Rust | 2026-09-25 | HTTP routing and request-handling library for Rust that focuses on erg |
| 2 | **go-chi/chi** | +23★/7d · 爆发 0.10% | D 28 | Go | 2026-09-18 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 3 | **laravel/laravel** | +62★/7d · 爆发 0.07% | B 55 | Blade | 2026-08-25 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **nestjs/nest** | +52★/7d · 爆发 0.07% | C 43 | TypeScript | 2026-09-25 | A progressive Node.js framework for building efficient, scalable, and  |
| 5 | **django/django** | +53★/7d · 爆发 0.06% | C 49 | Python | 2026-09-26 | The Web framework for perfectionists with deadlines. |
| 6 | **strapi/strapi** | +41★/7d · 爆发 0.06% | C 46 | TypeScript | 2026-09-25 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **dotnet/aspnetcore** | +20★/7d · 爆发 0.05% | B 60 | C# | 2026-09-26 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 8 | **gin-gonic/gin** | +44★/7d · 爆发 0.05% | D 27 | Go | 2026-09-25 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 9 | **labstack/echo** | +15★/7d · 爆发 0.05% | C 33 | Go | 2026-09-21 | High performance, minimalist Go web framework |
| 10 | **spring-projects/spring-boot** | +33★/7d · 爆发 0.04% | B 66 | Java | 2026-09-26 | Spring Boot helps you to create Spring-powered, production-grade appli |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **laravel/laravel** | +62★ | B 55 | Blade | 2026-08-25 | Laravel is a web application framework with expressive, elegant syntax |
| 2 | **tokio-rs/axum** | +58★ | D 23 | Rust | 2026-09-25 | HTTP routing and request-handling library for Rust that focuses on erg |
| 3 | **django/django** | +53★ | C 49 | Python | 2026-09-26 | The Web framework for perfectionists with deadlines. |
| 4 | **nestjs/nest** | +52★ | C 43 | TypeScript | 2026-09-25 | A progressive Node.js framework for building efficient, scalable, and  |
| 5 | **gin-gonic/gin** | +44★ | D 27 | Go | 2026-09-25 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 6 | **strapi/strapi** | +41★ | C 46 | TypeScript | 2026-09-25 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 7 | **spring-projects/spring-boot** | +33★ | B 66 | Java | 2026-09-26 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 8 | **expressjs/express** | +26★ | B 62 | JavaScript | 2026-09-15 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **go-chi/chi** | +23★ | D 28 | Go | 2026-09-18 | lightweight, idiomatic and composable router for building Go HTTP serv |
| 10 | **dotnet/aspnetcore** | +20★ | B 60 | C# | 2026-09-26 | ASP.NET Core is a cross-platform .NET framework for building modern cl |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **symfony/symfony** | 1438c/99p/22a (bot 1/100) ⚠截断 | A 71 | PHP | 2026-09-26 | The Symfony PHP framework |
| 2 | **spring-projects/spring-boot** | 482c/88p/49a (bot 11/99) | B 66 | Java | 2026-09-26 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 3 | **rails/rails** | 303c/100p/54a ⚠截断 | B 69 | Ruby | 2026-09-25 | Ruby on Rails |
| 4 | **spring-projects/spring-framework** | 225c/83p/35a | B 68 | Java | 2026-09-25 | Spring Framework |
| 5 | **strapi/strapi** | 153c/97p/23a (bot 3/100) ⚠截断 | C 46 | TypeScript | 2026-09-25 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 6 | **dotnet/aspnetcore** | 293c/49p/17a (bot 51/100) ⚠截断 | B 60 | C# | 2026-09-26 | ASP.NET Core is a cross-platform .NET framework for building modern cl |
| 7 | **django/django** | 66c/100p/52a ⚠截断 | C 49 | Python | 2026-09-26 | The Web framework for perfectionists with deadlines. |
| 8 | **nestjs/nest** | 217c/53p/20a (bot 47/100) ⚠截断 | C 43 | TypeScript | 2026-09-25 | A progressive Node.js framework for building efficient, scalable, and  |
| 9 | **meteor/meteor** | 73c/66p/15a (bot 2/68) | C 43 | JavaScript | 2026-09-25 | Meteor, the JavaScript App Platform |
| 10 | **fastify/fastify** | 22c/51p/37a (bot 6/57) | C 38 | JavaScript | 2026-09-26 | Fast and low overhead web framework, for Node.js |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **django/django** | 91,187★ | C 49 | Python | 2026-09-26 | The Web framework for perfectionists with deadlines. |
| 2 | **gin-gonic/gin** | 89,259★ | D 27 | Go | 2026-09-25 | Gin is a high-performance HTTP web framework written in Go. It provide |
| 3 | **laravel/laravel** | 85,014★ | B 55 | Blade | 2026-08-25 | Laravel is a web application framework with expressive, elegant syntax |
| 4 | **spring-projects/spring-boot** | 81,501★ | B 66 | Java | 2026-09-26 | Spring Boot helps you to create Spring-powered, production-grade appli |
| 5 | **nestjs/nest** | 76,733★ | C 43 | TypeScript | 2026-09-25 | A progressive Node.js framework for building efficient, scalable, and  |
| 6 | **pallets/flask** | 74,781★ | B 56 | Python | 2026-09-08 | The Python micro framework for building web applications. |
| 7 | **strapi/strapi** | 73,237★ | C 46 | TypeScript | 2026-09-25 | 🚀 Strapi is the leading open-source headless CMS. It’s 100% JavaScript |
| 8 | **expressjs/express** | 69,479★ | B 62 | JavaScript | 2026-09-15 | Fast, unopinionated, minimalist web framework for node. |
| 9 | **spring-projects/spring-framework** | 60,257★ | B 68 | Java | 2026-09-25 | Spring Framework |
| 10 | **rails/rails** | 58,784★ | B 69 | Ruby | 2026-09-25 | Ruby on Rails |

## 其他（未归类） · Other / Uncategorized

*分类清单 200 个成熟项目 ｜ D 榜另有 200 个建仓 <12月的新仓库（GitHub Search 发现）*

### ⭐ D 新秀榜（默认，建仓 <12月）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **deepseek-ai/deepseek-harness** | 236,352★ · 44d | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 2 | **NandhaKishorM/laya** | 25,030★ · 8d | C 32 | Python | 2026-09-25 | Non-autoregressive System 1 decision engine. Typed choice, score and y |
| 3 | **browser-use/jev-ultrafast** | 20,357★ · 10d | D 6 ⚠新仓无发版 | Python | 2026-09-25 | Fastest and cheapest web agent |
| 4 | **DietrichGebert/ponytail** | 146,147★ · 106d | D 20 | JavaScript | 2026-09-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 5 | **openclaw/openclaw** | 390,547★ · 306d | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 6 | **mattpocock/skills** | 269,901★ · 235d | D 16 | Shell | 2026-09-24 | Skills for Real Engineers. Straight from my .agents directory. |
| 7 | **ultraworkers/claw-code** | 195,286★ · 179d | B 55 | Rust | 2026-08-16 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 8 | **multica-ai/andrej-karpathy-skills** | 215,219★ · 242d | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 9 | **eternity4719/HowToLiveBetter** | 16,801★ · 19d | D 24 | HTML | 2026-09-25 | 按性价比排序的循证生活指南：长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条 |
| 10 | **obra/superpowers** | 291,787★ · 352d | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |

### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **getpaseo/paseo** | +824★/7d · 爆发 4.64% | C 38 | TypeScript | 2026-09-26 | Orchestrate multiple coding agents from desktop and mobile |
| 2 | **openclaw/openclaw** | +15,792★/7d · 爆发 4.21% | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 3 | **K-Dense-AI/scientific-agent-skills** | +1,322★/7d · 爆发 2.91% | C 39 | Python | 2026-09-21 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library fo |
| 4 | **lbjlaq/Antigravity-Manager** | +884★/7d · 爆发 2.86% | D 27 | Rust | 2026-09-26 | Professional Antigravity Account Manager & Switcher. One-click seamles |
| 5 | **YishenTu/claudian** | +407★/7d · 爆发 2.70% | C 35 | TypeScript | 2026-09-26 | An Obsidian plugin that embeds Claude Code/Codex as an AI collaborator |
| 6 | **obra/superpowers** | +6,124★/7d · 爆发 2.14% | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 7 | **alirezarezvani/claude-skills** | +510★/7d · 爆发 1.96% | C 36 | Python | 2026-08-30 | 380 Claude Code skills & agent skills & plugins (30+ Agents, 70+ custo |
| 8 | **Wei-Shaw/sub2api** | +790★/7d · 爆发 1.88% | C 46 | Go | 2026-09-26 | Sub2API 一站式开源中转服务，让 Claude、Openai 、Gemini、Grok订阅统一接入，支持拼车共享，更高效分摊成本，原生 |
| 9 | **steipete/CodexBar** | +380★/7d · 爆发 1.76% | C 38 | Swift | 2026-09-26 | Show usage stats for OpenAI Codex and Claude Code, without having to l |
| 10 | **tobi/qmd** | +514★/7d · 爆发 1.74% | D 21 | TypeScript | 2026-09-09 | mini cli search engine for your docs, knowledge bases, meeting notes,  |

### B 近 30 天增长（30 天新增 ★）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | +15,792★ | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **obra/superpowers** | +6,124★ | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 3 | **nextlevelbuilder/ui-ux-pro-max-skill** | +1,970★ | D 28 | Python | 2026-09-21 | An AI skill that provides design intelligence for building professiona |
| 4 | **msitarzewski/agency-agents** | +1,447★ | C 34 | Shell | 2026-09-22 | A complete AI agency at your fingertips - From frontend wizards to Red |
| 5 | **K-Dense-AI/scientific-agent-skills** | +1,322★ | C 39 | Python | 2026-09-21 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library fo |
| 6 | **666ghj/MiroFish** | +1,232★ | C 37 | Python | 2026-09-16 | A Simple and Universal Swarm Intelligence Engine, Predicting Anything. |
| 7 | **shanraisshan/claude-code-best-practice** | +1,097★ | D 29 | HTML | 2026-09-26 | from vibe coding to agentic engineering - practice makes claude perfec |
| 8 | **lbjlaq/Antigravity-Manager** | +884★ | D 27 | Rust | 2026-09-26 | Professional Antigravity Account Manager & Switcher. One-click seamles |
| 9 | **getpaseo/paseo** | +824★ | C 38 | TypeScript | 2026-09-26 | Orchestrate multiple coding agents from desktop and mobile |
| 10 | **Wei-Shaw/sub2api** | +790★ | C 46 | Go | 2026-09-26 | Sub2API 一站式开源中转服务，让 Claude、Openai 、Gemini、Grok订阅统一接入，支持拼车共享，更高效分摊成本，原生 |

### C 综合活跃（近 30 天）

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | 17303c/95p/20a (bot 5/100) ⚠截断 | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **manaflow-ai/cmux** | 5701c/100p/4a ⚠截断 | C 31 ⚠关注比异常 | Swift | 2026-09-26 | Open source Ghostty-based macOS terminal with vertical tabs and notifi |
| 3 | **deepseek-ai/deepseek-harness** | 5735c/0p/0a | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 4 | **awesome-dsh-plugin/awesome-dsh-plugin** | 4313c/100p/81a ⚠截断 | C 45 ⚠新仓无发版 | JavaScript | 2026-09-26 | A curated list of plugins for DeepSeek Harness (dsh) · DeepSeek Harnes |
| 5 | **lidge-jun/opencodex** | 3923c/97p/26a (bot 3/100) ⚠截断 | C 36 ⚠关注比异常 | TypeScript | 2026-09-26 | Universal provider proxy for OpenAI Codex & Claude Code — use any LLM  |
| 6 | **code-yeongyu/oh-my-openagent** | 3814c/100p/12a ⚠截断 | C 34 | TypeScript | 2026-09-26 | OmO: Just type "mass ulw" keyword with your prompt. Now you are the ma |
| 7 | **stablyai/orca** | 2518c/100p/11a ⚠截断 | D 25 ⚠关注比异常 | TypeScript | 2026-09-26 | Orca is the ADE for working with a fleet of parallel agents. Run any c |
| 8 | **pingdotgg/t3code** | 1654c/99p/26a (bot 1/100) ⚠截断 | B 60 | TypeScript | 2026-09-26 |  |
| 9 | **debpalash/VoiceStudio** | 1488c/100p/13a ⚠截断 | C 44 | Python | 2026-09-25 | VoiceStudio is the open-source, fully-local ElevenLabs alternative — v |
| 10 | **floci-io/floci** | 1276c/100p/25a ⚠截断 | C 42 | Java | 2026-09-26 | Light, fluffy, and always free - The AWS Local Emulator alternative |

### A 累计星数

| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |
|---:|---|---|---|---|---|---|
| 1 | **openclaw/openclaw** | 390,547★ | B 57 | TypeScript | 2026-09-26 | The AI that really does things. Any OS. Any Platform. The lobster way. |
| 2 | **obra/superpowers** | 291,787★ | C 33 | Shell | 2026-09-25 | An agentic skills framework & software development methodology that wo |
| 3 | **mattpocock/skills** | 269,901★ | D 16 | Shell | 2026-09-24 | Skills for Real Engineers. Straight from my .agents directory. |
| 4 | **deepseek-ai/deepseek-harness** | 236,352★ | C 34 | TypeScript | 2026-09-24 | DeepSeek Harness: Everything is a Plugin. |
| 5 | **multica-ai/andrej-karpathy-skills** | 215,219★ | D 21 | - | 2026-04-20 | A single CLAUDE.md file to improve Claude Code behavior, derived from  |
| 6 | **ultraworkers/claw-code** | 195,286★ | B 55 | Rust | 2026-08-16 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyC |
| 7 | **msitarzewski/agency-agents** | 154,668★ | C 34 | Shell | 2026-09-22 | A complete AI agency at your fingertips - From frontend wizards to Red |
| 8 | **DietrichGebert/ponytail** | 146,147★ | D 20 | JavaScript | 2026-09-14 | Makes your AI agent think like the laziest senior dev in the room. The |
| 9 | **garrytan/gstack** | 134,230★ | C 31 | TypeScript | 2026-09-26 | Use Garry Tan's exact Claude Code setup: 23 opinionated tools that ser |
| 10 | **nextlevelbuilder/ui-ux-pro-max-skill** | 130,713★ | D 28 | Python | 2026-09-21 | An AI skill that provides design intelligence for building professiona |