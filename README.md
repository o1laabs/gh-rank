# gh-rank · GitHub 热度排行榜

按 **12 个分类 × 5 个口径** 出各类 top10，附带**信源质量评分**。

## 订阅地址

| 用途 | 地址 |
|---|---|
| 网页（手机可直接打开） | https://o1laabs.github.io/gh-rank/ |
| RSS 订阅（每日 07:00 一条汇总） | https://o1laabs.github.io/gh-rank/feed.xml |
| 纯 Markdown 全文 | https://o1laabs.github.io/gh-rank/RANKING.md |
| 原始数据 JSON | https://o1laabs.github.io/gh-rank/data.json |

预览：[`index.html`](index.html)（手机端暗色主题，14 个 tab，可切口径）

---

## 五个口径

| 口径 | 回答的问题 | 排序依据 |
|---|---|---|
| **D 新秀** ⭐默认 | 谁蹿得最快 | 建仓 <12 月，按 **日均涨星 = ★÷年龄** |
| **E 爆发** | 谁在冒头 | **7天新增 ÷ 7天前总星数** |
| **B 近30天** | 当下真实热度 | 近 30 天新增 ★ |
| **C 活跃** | 项目是否真在动 | commit×1 + PR×3 + 贡献者×2 + release×5（**已剔除 bot PR**） |
| **A 累计** | 格局 | 历史总星数 |

视图：`全部`（跨分类去重，每行标注所属分类）+ 12 个分类 + `其他（未归类）`。

---

## 为什么不用现成的开源项目

搜了 6785 个命中，头部项目（`bonfy/github-trending` 1163★、`huchenme/github-trending-api` 834★、
`hedyhli/starcli` 581★、`mshibanami/GitHubTrendingRSS` 366★ 等）**全部建立在「爬
`github.com/trending` 的 HTML」这个前提上**。

而本环境里 **`github.com` 整个域名在 curl 与浏览器两层都不可达**（`api.github.com`
和 `raw.githubusercontent.com` 正常）。所以那条技术路线直接归零。

本项目的替代路线：

| 环节 | 来源 | 说明 |
|---|---|---|
| 分类清单 | OSSInsight `/v1/collections/` | 138 个分类 |
| A/B/C 指标 | GitHub GraphQL | 批量查询，一次 20-30 仓 |
| B/E 增长 | **api.star-history.com SVG 反解** | 官方 API 无星标时间序列 |
| D/E 新仓发现 | GitHub Search | 宽口径 + 按分类 topic |

> ⚠️ OSSInsight 自己的 trending 端点（`/q/trending-repos`）**已废** ——
> 其 `data_quality` 字段自曝 2026-03-01 起抓取率跌到基线 0.3%，排序已成噪音。
> 但它 `collections` 的成员列表仍准，所以「成员来自 OSSInsight，指标来自 GraphQL」是唯一靠谱组合。

---

## 文件

| 文件 | 作用 |
|---|---|
| `ghrank.py` | 核心：分类、GraphQL 批量元数据、活跃度、星标增长 |
| `starhistory.py` | **star-history SVG 反解**（路径解析、坐标还原） |
| `xaxis.py` | SVG 时间轴还原（月份/年份标签 → 真实日期） |
| `fresh.py` | 新仓发现：分类 topic 查询 + 全站宽口径扫描 + 归类 |
| `quality.py` | 信源质量评分（采用度信号 → 0~100 分 + A/B/C/D + 可疑标记） |
| `report.py` | 主流程：抓取 → 排名 → Markdown 报告 |
| `build_html.py` | 生成单文件交互式 HTML |
| `refresh.sh` | 自动刷新入口（带锁 + CPU 避让） |
| `keep-crond.sh` | crond 存活守护 |

---

## 用这份榜单前必须知道的四件事

### 1. B/E 榜是逆向解析出来的，不是官方数据

GitHub 官方**彻底不提供星标时间序列** —— `stargazers` 端点 404，
GraphQL `stargazers(first:N)` 对任何仓库都返回 `totalCount: 0`。

所以增长数据是从 `api.star-history.com` 渲染出的 **SVG 里反解坐标**得到。
已用 6 个仓库的 `created_at` 交叉验证：**曲线起点与建仓日逐日吻合、终点等于今日、
总星数误差 <0.15%**。但它是曲线插值，**看趋势可以，别当审计数字**。

反解踩过的坑：轴标签用 `transform="translate(x y)"` 而非 `x`/`y` 属性；
**必须处理 `a`（椭圆弧）命令**，否则路径解析中途崩掉（只能解析出 5 个点，实际 20 个）；
刻度标签带单位（`50K`）才是星数，**纯数字是年份/月份**。

年份归属规则（由实测反推）：**年份标签标记「从它右边第一个月份标签开始进入该年」**。

### 2. C 榜已剔除 bot PR

实测头部项目（如 `openai/codex`）近 30 天 **100 个 PR 全部来自 bot**，人类 PR 为 0，
但 commit 1550、release 30。**只数 PR 总数会把自动化流水线误判成「社区活跃」。**

表内 `bot n/m` 显示被剔除比例。PR 数受 `first:100` 上限约束，
满 100 且窗口未结束的标 `⚠截断`，**真实值只会更高，不可当精确值比较**。

### 3. D 榜与 A/B/C 榜数据源不同，不可横向比较

A/B/C 的候选池来自 OSSInsight 的 138 个分类清单，那些是**人工策展的成熟项目**
（实测中位年龄 900~2000 天，1 年内新仓基本为 0）。若只从该池筛「建仓 <12 月」，
**14 个 tab 里有 11 个会是空的**。

所以 D 榜改用 GitHub Search 独立发现新仓库。
**D 榜回答「这个领域最近冒出了什么」，A/B/C 回答「这个领域的老牌选手谁更强」。**

### 4. E 榜是「爆发度」榜，不是「增量」榜

实测直接按「7 天新增星数」排序，**12/12 个分类的 top10 与 30 天榜完全相同**
（189 个仓库的 7d/30d 比值中位 0.179、标准差仅 0.045，分布过窄）。

中间还试过「升温倍数」（7天日均÷30天日均），区分度也差（σ/中位 仅 0.24）。

最终用 **爆发度 = 7天新增 ÷ 7天前总星数**，σ/中位 = 2.30（区分度约为前者 10 倍），
**且基数小的新项目能自然浮上来**。代价是它奖励小基数项目 ——
**不能据此认为小项目比大项目更重要**，只能说明它相对自身基数涨得快。

门槛：总星数 ≥800 且 7 天新增 ≥15，滤掉「3 星涨到 6 星」的小样本噪音。

---

## 为什么不用现成的 trending 项目

调研了 GitHub 上所有相关开源项目（6785 个命中，头部逐一核查），**没有一个能直接用**：

| 项目 | ★ | 最后推送 | 为什么不行 |
|---|---|---|---|
| [bonfy/github-trending](https://github.com/bonfy/github-trending) | 1163 | 活跃 | 只覆盖 4 种语言，只存 md 快照 |
| [huchenme/github-trending-api](https://github.com/huchenme/github-trending-api) | 834 | **2023-01** | 停更 3 年 |
| [hedyhli/starcli](https://github.com/hedyhli/starcli) | 581 | 2024-08 | 停更 2 年 |
| [mshibanami/GitHubTrendingRSS](https://github.com/mshibanami/GitHubTrendingRSS) | 366 | 活跃 | 无分类无排名 |
| [star-history/star-history](https://github.com/star-history/star-history) | 9530 | 活跃 | 是「看单个仓趋势」，不是分类榜单 |

**根本原因：它们全都建立在「爬 `github.com/trending` 的 HTML」这个前提上**，
而该域名在部分网络环境下**浏览器与 curl 双双不可达**（连接被切断，非 DNS 问题）。

本项目改用 **OSSInsight 公开 API 取分类成员 + GitHub GraphQL 取指标**，
是当前网络条件下唯一可行的组合。

> ⚠️ 顺带发现：OSSInsight 自己的 trending 端点（`/q/trending-repos`）**已失效** ——
> 它依赖 GitHub 公共事件流，其 `data_quality` 字段自曝 **2026-03-01 起抓取率跌到基线 0.3%**，
> 排序已成噪音。但它 collections 的成员列表仍然准确。

---

## 已知限制

- **GitHub Search API 限流**：未认证 10 req/min，认证后 30 req/min。
  12 个分类 × 每类 1 次搜索需分批，全量刷新约 25 分钟。
- **`gql_batch` 曾有静默丢数据 bug**：原实现 `if not d: continue`，
  一个 chunk 失败就丢 20 个仓库（实测导致某分类 D 榜只剩 3 条）。
  已改为退避重试 3 次 + 逐仓降级查询。
- **分类体系偏窄**：抽样 200 个全站新热仓库，**约 2/3 归不进现有 12 个分类**，
  故设「其他（未归类）」tab 用于暴露分类体系的缺口。
- **CPU 避让**：`refresh.sh` 检测到 ≥4 个 `whisper-cli` 进程时会等待，
  因为满核跑 whisper 会拖死整个沙箱。

---

## 数据来源

- [GitHub GraphQL API](https://docs.github.com/en/graphql) — 星数/fork/贡献者/issue/发版
- [OSSInsight](https://ossinsight.io) — 138 个分类的成员清单（`api.ossinsight.io`）
- [star-history](https://star-history.com) — 星标时间曲线（SVG 反解）
- GitHub Search API — 新仓发现

## License

私有仓库，未附许可证。

