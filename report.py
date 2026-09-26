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


def process_category(cid, en, cn):
    repos = collection_repos(cid)
    if not repos:
        return None
    meta = gql_batch(repos)
    if not meta:
        return None
    keys = list(meta.keys())
    act = activity_metrics(keys, days=ACT_DAYS)
    growth = star_growth(keys, multi=GROWTH_WINDOWS)
    # ---- D 榜的新仓池: GitHub Search 发现（成熟分类清单里没有新仓库）----
    # 必须先取到新仓池，再交给 build_rankings 一起排 D 榜，否则各分类的 D 榜会是空的。
    fresh_names = [fn for fn in search_fresh(cid, months=FRESH_MONTHS,
                                             min_stars=MIN_FRESH_STARS)
                   if fn not in meta]
    fmeta = gql_batch(fresh_names[:120]) if fresh_names else {}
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


def main():
    want = sys.argv[1:] if len(sys.argv) > 1 else None
    cats_def = DEFAULT_CATS
    if want:
        allc = {c["id"]: c["name"] for c in list_collections()}
        cats_def = [(cid, allc.get(cid, cid), allc.get(cid, cid)) for cid in want]

    print(f"处理 {len(cats_def)} 个分类...", flush=True)
    results = []
    for cid, en, cn in cats_def:
        t0 = time.time()
        print(f"  [{cid}] {en} ...", end=" ", flush=True)
        r = process_category(cid, en, cn)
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
        broad = search_broad(months=FRESH_MONTHS, min_stars=MIN_FRESH_STARS)
        known = set()
        for c in results:
            if not c:
                continue
            for r in c.get("all", []):
                known.add(r["repo"])
            for r in c.get("fresh_all", []):
                known.add(r["repo"])
        cand = [f for f in broad if f not in known]
        if cand:
            meta = gql_batch(cand[:200])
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


if __name__ == "__main__":
    main()
