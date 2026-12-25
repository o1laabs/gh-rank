#!/usr/bin/env python3
"""生成 GitHub 热度排行榜 —— 多分类 × 四榜 报告"""
import json, os, sys, datetime, time
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ghrank import (list_collections, collection_repos, gql_batch,
                    activity_metrics, star_growth, build_rankings, TODAY)
from fresh import search_fresh, search_broad, classify, CLASSIFY_TOPICS

OUT = os.path.dirname(os.path.abspath(__file__))

# 默认分类: 挑 AI / 基础设施 / 工具 里最值得看的
DEFAULT_CATS = [
    ("10106", "Coding Agents",            "编码智能体"),
    ("10098", "AI Agent Frameworks",      "AI Agent 框架"),
    ("10105", "MCP Servers",              "MCP 服务"),
    ("10108", "RAG Frameworks",           "RAG 框架"),
    ("10109", "LLM Inference Engines",    "LLM 推理引擎"),
    ("10114", "AI Agent Memory",          "AI Agent 记忆"),
    ("10094", "Vector Database & Vector Store", "向量数据库"),
    ("10111", "AI Image Generation",      "AI 图像生成"),
    ("10122", "AI Video Generation",      "AI 视频生成"),
    ("10102", "Documentation Generator",  "文档生成"),
    ("10013", "Game Engine",              "游戏引擎"),
    ("10004", "Web Framework",            "Web 框架"),
]

FRESH_MONTHS = 12
MIN_FRESH_STARS = 200   # D 榜星数门槛
GROWTH_DAYS = 30
GROWTH_WINDOWS = [7, 30]   # 同时算 7 天与 30 天两个增长窗口
ACT_DAYS = 30
TOP = 10   # 每榜取前 N

# 「其他（未归类）」桶的相关性关键词 —— 保守表，见 is_ai_related()
AI_KEYWORDS = (
    "ai", "llm", "gpt", "transformer", "neural", "deep-learning", "machine-learning",
    "ml", "agent", "rag", "embedding", "vector", "inference", "model", "training",
    "diffusion", "vision", "nlp", "dataset", "pytorch", "tensorflow", "cuda",
    "prompt", "token", "llm-", "-llm", "openai", "anthropic", "gemini", "ollama",
    "mcp", "copilot", "chatbot", "fine-tune", "finetune", "quantization",
    "devtool", "developer-tools", "cli", "sdk", "api", "compiler", "runtime",
    "database", "backend", "distributed", "kubernetes", "docker", "observability",
    "parser", "protocol", "security", "sandbox", "browser", "proxy",
)



def process_category(cid, en, cn, stats):
    repos = collection_repos(cid)
    if not repos:
        raise RuntimeError(f"分类 {cid} 成员为空（信源异常）")
    gst = stats.setdefault("gql", {})
    meta = gql_batch(repos, stats=gst)
    if not meta:
        return None
    keys = list(meta.keys())
    act = activity_metrics(keys, days=ACT_DAYS)
    growth = star_growth(keys, multi=GROWTH_WINDOWS)
    # ---- D 榜的新仓池: GitHub Search 发现（成熟分类清单里没有新仓库）----
    # 必须先取到新仓池，再交给 build_rankings 一起排 D 榜，否则各分类的 D 榜会是空的。
    #
    # ⚠️ 2026-10-12: 原来是 `fresh_names[:120]` —— 静默截断，且没有任何记录。
    # 实测 Web 框架 D 榜长期只有 3 条，一直被当成"池子薄所以正常"，
    # 实际是这一刀 + 分类成员被 API limit:50 掐住共同造成的。
    # 现在改为：保留上限（请求量必须可控），但把丢弃数记进 stats 供校验。
    FRESH_CAP = 200
    fresh_names = [fn for fn in search_fresh(cid, months=FRESH_MONTHS,
                                             min_stars=MIN_FRESH_STARS)
                   if fn not in meta]
    dropped = max(0, len(fresh_names) - FRESH_CAP)
    stats.setdefault("fresh_dropped", {})[cid] = dropped
    # 池子只有 3 个时，最终 D 榜 3 条是**上游事实**而不是管线故障 ——
    # 记进 stats，让 check_integrity 能明说（原先日志只写 "D=3"，看不出真相）。
    stats.setdefault("fresh_pool", {})[cid] = len(fresh_names)
    fresh_names = fresh_names[:FRESH_CAP]
    fmeta = gql_batch(fresh_names, stats=gst) if fresh_names else {}
    fresh_rows = []
    if fmeta:
        fkeys = list(fmeta.keys())
        fg = star_growth(fkeys, multi=GROWTH_WINDOWS)
        fa = activity_metrics(fkeys, days=ACT_DAYS)
        FR = build_rankings(fkeys, fmeta, fg, fa, fresh_months=FRESH_MONTHS)
        fresh_rows = FR["all"]

    R = build_rankings(keys, meta, growth, act, fresh_months=FRESH_MONTHS,
                       extra_rows=fresh_rows)
    R["fresh_all"] = fresh_rows
    R["n_fresh"] = len(fmeta)

    return {"id": cid, "en": en, "cn": cn, "n_repos": len(repos),
            "n_meta": len(meta), "n_growth": len(growth), **R}


def fmt_row(i, r, kind, show_cat=False):
    d = r["desc"][:70] if r["desc"] else ""
    if kind == "A":
        metric = f"{r['stars']:,}★"
    elif kind == "B":
        metric = f"+{r['delta']:,}★" if r["delta"] is not None else "n/a"
    elif kind == "E":
        d7 = r.get("delta7")
        metric = f"+{d7:,}★/7d" if d7 is not None else "n/a"
        if r.get("burst") is not None:
            metric += f" · 爆发 {r['burst']*100:.2f}%"
    elif kind == "C":
        metric = f"{r['commits']}c/{r['prs']}p/{r['authors']}a"
        if r.get("prs_bot"):
            tot = r["prs"] + r["prs_bot"]
            metric += f" (bot {r['prs_bot']}/{tot})"
        if r.get("prs_trunc"):
            metric += " ⚠截断"
    else:
        metric = f"{r['stars']:,}★ · {r['age_days']}d"
    qs = ""
    if r.get("qscore") is not None:
        fl = r.get("qflags") or []
        qs = f"{r['qgrade']} {r['qscore']:.0f}"
        if fl:
            qs += f" ⚠{'/'.join(fl)}"
    if show_cat:
        cat = " · ".join(r.get("cats", [])) or "-"
        return (f"| {i} | **{r['repo']}** | {cat} | {metric} | {qs} | {r['lang'] or '-'} "
                f"| {r['pushed']} | {d} |")
    return (f"| {i} | **{r['repo']}** | {metric} | {qs} | {r['lang'] or '-'} "
            f"| {r['pushed']} | {d} |")


def render_md(cats, stamp):
    L = []
    L.append("# GitHub 热度项目排行榜")
    L.append("")
    L.append(f"> 生成时间 **{stamp}** ｜ 数据源 GitHub GraphQL + OSSInsight 分类 + star-history")
    L.append("")
    L.append("## 五榜口径")
    L.append("")
    L.append("| 榜 | 含义 | 指标 | 数据来源 |")
    L.append("|---|---|---|---|")
    L.append("| **A 累计星数** | 历史积累，看格局 | `stargazerCount` | GitHub GraphQL |")
    L.append(f"| **E 近 7 天爆发榜** | 爆发度 = 7天新增 ÷ 7天前总星数 | star-history 曲线差分 | api.star-history.com |")
    L.append(f"| **B 近 30 天增长** | 当下热度，近 {GROWTH_DAYS} 天新增 ★ | star-history 曲线差分 | api.star-history.com |")
    L.append(f"| **C 综合活跃** | 真的在动，近 {ACT_DAYS} 天 | commits×1 + PR×3 + 贡献者×2 + release×5 | GitHub GraphQL |")
    L.append(f"| **D 新秀榜** ⭐默认 | 蹿升最快的新仓 | 建仓 < {FRESH_MONTHS} 月，按 **日均涨星 = ★÷年龄** | GitHub GraphQL |")
    L.append("")
    L.append("**「质量」列**：A/B/C/D 等级 + 0~100 分。由**采用度信号**算出，不只看星数 —— "
             "fork/★(35%) + 贡献者(25%) + issue 关闭率(20%) + 发版数(10%) + 关注比(10%)。"
             "标 ⚠ 的是可疑信号（如 `高星低采用`＝★ 高但 fork/★ 极低、`新仓无发版` 等）。"
             "**星数可以刷，fork 和 issue 很难刷** —— 这是区分「真有人用」和「只是被收藏」的关键。")
    L.append("")
    L.append("**视图**: 「全部」（默认）把 12 个分类合并去重后统一排名，每行标注所属分类；"
             "点分类标签可切到单分类视图。跨分类重复的仓库只保留一次，标签合并（如 `langchain` 同时属「AI Agent 框架」和「RAG 框架」）。")
    L.append("")
    L.append("### ⚠️ 用这份榜单前必须知道的四件事")
    L.append("")
    L.append("1. **B 榜（增长）是逆向解析出来的，不是官方数据。** GitHub 官方 API "
             "**不提供星标时间序列**（`stargazers` 端点与 GraphQL `stargazers` 均已下线/受限，实测返回 0），"
             "所以 B 榜的「近 30 天新增」是从 star-history.com 渲染出的 SVG 里**反解坐标**得到的。"
             "已用 6 个仓库的 `created_at` 交叉验证：曲线起点与建仓日**逐日吻合**，"
             "终点与今日吻合，总星数误差 <0.15%。但它是曲线插值，**不是逐日精确值**，看趋势可以，别当审计数字。")
    L.append("2. **C 榜已剔除 bot PR。** 实测发现头部项目（如 openai/codex）近 30 天 100 个 PR "
             "**全部来自 bot**，人类 PR 为 0 —— 如果只数 PR 总数，会把自动化流水线误判成「社区活跃」。"
             "表内 `bot n/m` 显示被剔除的比例。PR 数受 `first:100` 上限约束，"
             "满 100 且窗口内未结束的标 `⚠截断`，**真实值只会更高，不可当精确值比较**。")
    L.append("3. **E 榜是「爆发度」榜，不是「增量」榜 —— 两者结论完全不同。** "
             "实测直接按「7 天新增星数」排序，**12/12 个分类的 top10 与 30 天榜完全相同**"
             "（189 个仓库的 7d/30d 比值中位 0.179、标准差仅 0.045，分布过窄）。"
             "中间还试过「升温倍数」(7天日均÷30天日均)，区分度也差（σ/中位 仅 0.24），"
             "且因曲线末端采样稀疏导致中位 0.765、仅 1/175 &gt;1.0，容易被误读成「都在减速」。"
             "最终改用**爆发度 = 7天新增 ÷ 7天前总星数**，σ/中位 = 2.30（区分度约为前者 10 倍），"
             "**且基数小的新项目能自然浮上来** —— 例如 AI Agent 记忆 分类榜首 "
             "`langchain-ai/langmem` 总星数仅 1,684，任何按增量排序的榜单都看不到它。"
             "门槛：总星数 ≥800 且 7 天新增 ≥15，滤掉「3 星涨到 6 星」的小样本噪音。")
    L.append("4. **D 榜与 A/B/C 榜的数据源不同，因此不可横向比较。** "
             "A/B/C 的候选池来自 OSSInsight 的 138 个分类清单，那些清单是**人工策展的成熟项目**"
             f"（实测各分类中位年龄 900~2000 天，1 年内新仓基本为 0）；"
             f"若只从该池里筛「建仓 <{FRESH_MONTHS} 月」，**12 个分类里有 11 个会是空的**。"
             "所以 D 榜改用 GitHub Search 独立发现新仓库（topic + 建仓日期 + 星数门槛）。"
             "**D 榜回答「这个领域最近冒出了什么」，A/B/C 回答「这个领域的老牌选手谁更强」。**")
    L.append("")
    L.append("---")
    for c in cats:
        if not c:
            continue
        L.append("")
        if c.get("id") == "ALL":
            L.append(f"## 全部（{c['n_repos']} 个唯一仓库 + {c.get('n_fresh',0)} 个新仓）"
                     f" \u2014 跨分类去重，每行标注所属分类")
        else:
            title = c['cn'] if c['cn'] == c['en'] else f"{c['cn']} · {c['en']}"
            L.append(f"## {title}")
        L.append("")
        L.append(f"*分类清单 {c['n_repos']} 个成熟项目 ｜ D 榜另有 {c.get('n_fresh',0)} 个建仓 <{FRESH_MONTHS}月的新仓库（GitHub Search 发现）*")
        for kind, title in [("D", f"### ⭐ D 新秀榜（默认，建仓 <{FRESH_MONTHS}月）"),
                            ("E", "### E 近 7 天爆发榜（爆发度 = 7天新增 ÷ 7天前总星数）"),
                            ("B", f"### B 近 30 天增长（{GROWTH_DAYS} 天新增 ★）"),
                            ("C", f"### C 综合活跃（近 {ACT_DAYS} 天）"),
                            ("A", "### A 累计星数")]:
            rows = c[kind]
            L.append("")
            L.append(title)
            L.append("")
            if not rows:
                if kind == "D":
                    L.append(f"*本分类无建仓 {FRESH_MONTHS} 个月内的仓库*")
                else:
                    L.append("*无数据*")
                continue
            show_cat = c.get("id") == "ALL"
            if show_cat:
                L.append("| # | 仓库 | 分类 | 指标 | 质量 | 语言 | 最后推送 | 简介 |")
                L.append("|---:|---|---|---|---|---|---|---|")
            else:
                L.append("| # | 仓库 | 指标 | 质量 | 语言 | 最后推送 | 简介 |")
                L.append("|---:|---|---|---|---|---|---|")
            for i, r in enumerate(rows, 1):
                L.append(fmt_row(i, r, kind, show_cat))
    return "\n".join(L)


def build_all(cats):
    """把各分类合并成一个"全部"池, 每个仓库打上它所属分类的标签。

    跨分类重复的仓库(实测 230 个唯一仓库中有 5 个重复出现)只保留一次,
    分类标签合并成列表, 如 langchain 同时属于「AI Agent 框架」「RAG 框架」。
    """
    pool = {}
    for c in cats:
        if not c:
            continue
        for r in c.get("all", []):
            fn = r["repo"]
            if fn in pool:
                if c["cn"] not in pool[fn]["cats"]:
                    pool[fn]["cats"].append(c["cn"])
            else:
                rr = dict(r)
                rr["cats"] = [c["cn"]]
                pool[fn] = rr
    # 把 D 榜专用池（GitHub Search 发现的新仓）也并入, 否则"全部"的 D 榜只剩 1 个条目
    fresh_pool = {}
    for c in cats:
        if not c:
            continue
        for r in c.get("fresh_all", []):
            fn = r["repo"]
            if fn not in pool and fn not in fresh_pool:
                rr = dict(r)
                rr["cats"] = [c["cn"]]
                fresh_pool[fn] = rr
            elif fn in fresh_pool and c["cn"] not in fresh_pool[fn]["cats"]:
                fresh_pool[fn]["cats"].append(c["cn"])

    rows = list(pool.values())
    fresh_rows = list(fresh_pool.values())
    all_rows = rows + fresh_rows

    def top(key):
        vals = [r for r in rows if r.get(key) is not None]
        return sorted(vals, key=lambda r: -r[key])[:TOP]

    return {
        "id": "ALL", "en": "All Categories", "cn": "全部",
        "n_repos": len(rows), "n_meta": len(rows),
        "n_growth": sum(1 for r in rows if r.get("delta") is not None),
        "n_fresh": sum(1 for r in rows if r.get("age_days", 9999) <= 365),
        "A": top("stars"), "B": top("delta"),
        "C": sorted([r for r in rows if r.get("commits") is not None],
                    key=lambda r: -(r["commits"] + r["prs"] * 3
                                    + r["authors"] * 2 + r["releases"] * 5))[:TOP],
        # D 榜必须与 A 榜有实质区别：按"日均涨星"排（stars/age），不是按总星数。
        # 原实现按 stars 排 + 年龄过滤，实测顶部与 A 榜完全重合（46% 的仓库本就 <1 年）。
        "D": sorted([r for r in all_rows
                     if r.get("age_days", 9999) <= FRESH_MONTHS * 30
                     and r.get("stars", 0) >= MIN_FRESH_STARS],
                    key=lambda r: -(r["stars"] / max(r.get("age_days", 1), 1)))[:TOP],
        "E": top("burst"),
        "all": rows,
        "fresh_all": fresh_rows,
        "n_fresh": len(fresh_rows),
    }


def is_ai_related(topics, description=""):
    """仓库是否与 AI / 技术相关 —— 判据保守，宁可漏掉也不放生活号/广告号进来。

    为什么需要：宽口径扫描是**全站**的（不限 topic），减去 12 个 AI 分类后剩下的
    残差集里混着 Android TV 去广告工具、生活指南、照片编辑器。它们星数很高，
    会直接占据「其他」榜头部 —— 而这张榜挂在 AI 热度榜下面。
    星数高 ≠ 有价值；位置错了，星数再高也是噪音。
    """
    t = " ".join(topics).lower()
    d = (description or "").lower()
    for kw in AI_KEYWORDS:
        if kw in t or kw in d:
            return True
    return False


def filter_ai_related(names, topics_map=None, lookup=None):
    """返回 (保留列表, 被过滤数目)。lookup(name) -> (topics, description)。"""
    keep, off = [], 0
    for fn in names:
        topics, desc = [], ""
        if topics_map and fn in topics_map:
            m = topics_map[fn]
            topics, desc = m.get("topics") or [], m.get("description") or ""
        elif lookup is not None:
            topics, desc = lookup(fn)
        if is_ai_related(topics, desc):
            keep.append(fn)
        else:
            off += 1
    return keep, off


def check_integrity(stats, failures_path=None):
    """完整性校验：返回「必须拦发布」的问题列表（空列表 = 放行）。

    抽成独立函数是为了**可测**。原先这段逻辑内联在 main() 里，
    既没法单测、也没法用合成故障回归 —— 而那正是最初一堆
    误报（天天拦）和漏报（`ok` 照打）能长期潜伏的原因。

    判据的核心思想：**只拦"我方管线坏了"，不拦"世界上本来就有的损耗"**。
      - 上游删库 / 转私有 (404)      -> 放行（实测 CRYENGINE、EsenthelEngine）
      - 新仓尚无曲线 (no_series)     -> 放行（仓库太新，star-history 没数据）
      - 轴解析失败 (no_axis)         -> 拦（这是我们代码退化的信号）
      - 层没打满页数预算就停          -> 拦（中途请求挂了）
      - 层打满了我方预算              -> 放行（榜单只展示 top10，按设计截断）
    一个天天都响的告警，最后一定会被人关掉 —— 那就等于没有告警。
    """
    problems = []
    g = stats.get("gql") or {}

    # ---- 1. GraphQL 完整性 ----
    if g.get("requested"):
        cov = g["returned"] / g["requested"]
        line = (f"GraphQL 完整性 {g['returned']}/{g['requested']} "
                f"({cov:.1%})")
        print(f"\n  {line}")
        nmiss = len(g.get("missing", []))
        if cov < 0.95:
            if nmiss < 5:
                print(f"  (缺失 {nmiss} 个，多为上游删库/转私有，不拦截发布)")
            else:
                problems.append(line + f" 低于 95% —— 缺失 {nmiss} 个仓库")

    # ---- 2. 每个分类的候选丢弃 ----
    for cid, n in (stats.get("fresh_dropped") or {}).items():
        if n > 0:
            problems.append(f"分类 {cid}: D 榜候选被上限丢弃 {n} 个")

    # ---- 2b. D 榜候选池枯竭（>0 但不足 10 条） ----
    # 2026-10-30 加。之前这是**静默**的：Web Framework 每天 D=3，日志只写一行
    # "D=3"，没人看得出来是闸门在拦还是本来就只有 3 个。查过原因是上游真的没有
    # ——`topic:web-framework created:>2025-10 stars:>200` 全站就 3 个。
    # 所以这里**只告警不拦发布**：池子小不是管线坏了，是这门手艺不产新星。
    # 真正的管线故障（搜索失败被吞掉）走的是 coverage[request_failed] 那条线。
    for cid, n in (stats.get("fresh_pool") or {}).items():
        if 0 < n < TOP:
            print(f"  ⚠️ D 榜候选不足: 分类 {cid} 只有 {n} 个达标新仓"
                  f"（< {TOP}，属上游事实，不拦截发布）")

    # ---- 3. 宽口径分层覆盖 ----
    for c in (stats.get("coverage") or []):
        hit_budget = c.get("fetched", 0) >= 300      # max_pages=3 × 100
        if c.get("request_failed"):
            problems.append(
                f"宽口径层 {c['layer']} 存在请求失败（结果不完整）")
        elif not c.get("exhausted") and not hit_budget:
            problems.append(
                f"宽口径层 {c['layer']} 未打满预算即停止: "
                f"取 {c['fetched']}/{c['total']}, 下界星数 {c.get('floor_stars')}")
        elif hit_budget and c.get("total", 0) > c.get("fetched", 0):
            print(f"  (层 {c['layer']}: 取满预算 {c['fetched']}/{c['total']}，"
                  f"下界 {c.get('floor_stars')}★ —— 按设计截断)")

    # ---- 4. 「其他」桶的抽样丢弃 ----
    # 宽口径候选实测 1,336 个，全抓 ~30 分钟而榜单只展示 top10，
    # 所以 200 上限是**有意的抽样**。只有丢弃量大到影响代表性才告警。
    if stats.get("other_dropped", 0) > 2000:
        problems.append(
            f"「其他」桶候选丢弃 {stats['other_dropped']} 个（>2000，抽样代表性存疑）")

    # ---- 4b. 「其他」桶被相关性闸门过滤掉的比例 ----
    # 闸门本身不该悄悄吃掉大半候选：若过半都被判"非 AI/非技术"，说明关键词表
    # 或者归类体系已经跟现实脱节了 —— 那是要人看一眼的信号，不是可忽略的损耗。
    off = stats.get("other_offtopic", 0)
    kept = stats.get("other_kept")
    if kept is not None and (off + kept) > 0:
        ratio = off / (off + kept)
        print(f"  (其他桶相关性闸门: 过滤 {off} / 保留 {kept}，剔除率 {ratio:.0%})")
        if ratio > 0.5:
            problems.append(
                f"「其他」桶剔除率 {ratio:.0%}（{off}/{off + kept}）—— "
                f"关键词表或分类体系可能已脱节，需人工复核")

    # ---- 5. 曲线抓取失败 ----
    if failures_path is None:
        failures_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "growth_failures.json")
    try:
        gf = json.load(open(failures_path))
        if gf:
            stats["growth_failures"] = len(gf)
            n_all = g.get("requested", 0) or 1
            n_axis = sum(1 for x in gf if x.get("reason") == "no_axis")
            rate = len(gf) / n_all
            if n_axis >= 5 or rate > 0.10:
                problems.append(
                    f"曲线抓取失败 {len(gf)}/{n_all} ({rate:.0%})，"
                    f"其中轴解析失败 {n_axis} 个 —— 疑似解析退化")
            else:
                print(f"  (曲线失败 {len(gf)}/{n_all} 属正常损耗："
                      f"轴解析失败 {n_axis} 个，不拦截发布)")
    except Exception:
        pass

    return problems


def main():
    want = sys.argv[1:] if len(sys.argv) > 1 else None
    cats_def = DEFAULT_CATS
    if want:
        allc = {c["id"]: c["name"] for c in list_collections()}
        cats_def = [(cid, allc.get(cid, cid), allc.get(cid, cid)) for cid in want]

    print(f"处理 {len(cats_def)} 个分类...", flush=True)
    results = []
    stats = {"gql": {}, "fresh_dropped": {}}
    for cid, en, cn in cats_def:
        t0 = time.time()
        print(f"  [{cid}] {en} ...", end=" ", flush=True)
        r = process_category(cid, en, cn, stats)
        if r:
            results.append(r)
            print(f"ok ({r['n_meta']} repos, {r['n_growth']} growth, "
                  f"D={len(r['D'])}) {time.time()-t0:.0f}s", flush=True)
        else:
            print("FAILED", flush=True)

    # ---- 「其他」桶: 宽口径捞到但归不进 12 个分类的新仓库 ----
    # 动机: 实测抽样 150 个全站新热仓库, 101 个(67%)归不进现有分类 ——
    #       这正是 laya(23,889★/7天) 之前完全不可见的原因: 它不属于任何已有分类。
    try:
        bstats = {}
        broad_meta = {}
        broad = search_broad(months=FRESH_MONTHS, min_stars=MIN_FRESH_STARS,
                             stats=bstats, meta_out=broad_meta)
        stats["coverage"] = bstats.get("coverage")
        known = set()
        for c in results:
            if not c:
                continue
            for r in c.get("all", []):
                known.add(r["repo"])
            for r in c.get("fresh_all", []):
                known.add(r["repo"])
        cand = [f for f in broad if f not in known]
        # ⚠️ 2026-10-30 加相关性闸门。原先这里是**纯残差集**：全站宽口径（不限 topic）
        #    减去 12 个 AI 分类后剩什么就上什么。结果是 Gathin23/cleanyourtv（Android TV
        #    去广告）、eternity4719/HowToLiveBetter（生活指南）这类非 AI 项目直接进了
        #    「其他」榜 —— 而这张榜挂在 AI 热度榜下面，用户读到的暗示是"这些也算 AI"。
        #    现在要求：仓库 topics 或描述必须命中 AI/技术关键词，否则不进桶。
        #    关键词表故意保守（宁可漏掉也不放广告/生活号进来）。
        cand, off = filter_ai_related(cand, topics_map=broad_meta)
        stats["other_offtopic"] = off
        stats["other_kept"] = len(cand)
        if off:
            print(f"  [OTHER] 过滤掉 {off} 个非 AI/非技术仓库，剩余 {len(cand)} 个候选")

        # ⚠️ 原来是 cand[:200]：静默丢弃。现在记录丢弃数供校验。
        OTHER_CAP = 200
        stats["other_dropped"] = max(0, len(cand) - OTHER_CAP)
        if cand:
            meta = gql_batch(cand[:OTHER_CAP], stats=stats["gql"])
            if meta:
                keys = list(meta.keys())
                g = star_growth(keys, multi=GROWTH_WINDOWS)
                a = activity_metrics(keys, days=ACT_DAYS)
                RR = build_rankings(keys, meta, g, a, fresh_months=FRESH_MONTHS)
                others = {"id": "OTHER", "en": "Other / Uncategorized",
                          "cn": "其他（未归类）", "n_repos": len(meta),
                          "n_meta": len(meta), "n_growth": len(g),
                          "n_fresh": len(meta), **RR}
                results.append(others)
                print(f"  [OTHER] 其他（未归类） ... ok ({len(meta)} 个宽口径新仓)")
    except Exception as e:
        print(f"  [OTHER] 跳过: {e}")

    # ---- 完整性校验: 决定"这次抓取能不能发" ----
    # 存在的意义: refresh.sh 早就写好了「失败则保留旧产物」的分支，
    # 但从未有东西会触发它 —— report.py 永远 exit 0，于是残缺数据照发。
    # 2026-10-12 的 AI Agent Frameworks 4223s 静默降级就是这样漏出去的。
    problems = check_integrity(stats)
    stats["problems"] = problems
    g = stats.get("gql") or {}
    try:
        json.dump({k: v for k, v in stats.items() if k != "gql"},
                  open(os.path.join(OUT, "integrity.json"), "w"),
                  indent=1, ensure_ascii=False)
        json.dump({"missing": g.get("missing", []),
                   "requested": g.get("requested", 0),
                   "returned": g.get("returned", 0)},
                  open(os.path.join(OUT, "integrity_gql.json"), "w"),
                  indent=1, ensure_ascii=False)
    except Exception as e:
        print(f"  (integrity.json 写入失败: {e})")
    if problems:
        print("\n  ⚠️ 完整性告警:")
        for p in problems:
            print(f"     - {p}")

    # "全部" 汇总池（跨分类去重 + 每行打分类标签），放在列表最前，作为默认视图
    allc = build_all(results)
    results = [allc] + results

    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    md = render_md(results, stamp)
    p = os.path.join(OUT, "RANKING.md")
    with open(p, "w") as f:
        f.write(md)
    with open(os.path.join(OUT, "data.json"), "w") as f:
        json.dump({"stamp": stamp, "cats": results}, f, ensure_ascii=False, indent=1)
    print(f"\n-> {p} ({len(md)} chars)")
    print(f"-> {os.path.join(OUT,'data.json')}")

    # ---- 完整性决定退出码 ----
    # refresh.sh 的分支是「report.py 非零退出 -> 跳过，保留旧产物」。
    # 只要这里恒为 0，残缺数据就会照发 —— 2026-10-12 之前一直是这个状态。
    if problems:
        print(f"\n[FAIL] 完整性校验未通过（{len(problems)} 项）-- 保留旧产物，不发布")
        sys.exit(2)
    print("\n[OK] 完整性校验通过")


if __name__ == "__main__":
    main()
