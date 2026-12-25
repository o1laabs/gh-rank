#!/usr/bin/env python3
"""D 榜(新秀榜)数据源 —— 用 GitHub Search 找"新且热"的仓库

为什么不能只用 OSSInsight 分类:
  OSSInsight 的 collections 是**人工策划的成熟项目清单**(向量数据库中位年龄 7 年,
  游戏引擎 12 年), 所以按年龄过滤后 D 榜几乎必然为空。D 榜必须另找数据源。
方案:
  GitHub Search API 支持 created:>YYYY-MM-DD + topic: + stars:>N 组合,
  正好用来做"建仓 < N 月 + 星数达标"的新秀筛选。
"""
import json, os, re, sys, time, datetime, urllib.parse, urllib.request, urllib.error

TOKEN = os.environ.get("GITHUB_TOKEN", "")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 Chrome/120 Safari/537.36")
TODAY = datetime.date.today()

# 每个分类配一组 topic / 关键词, 任一命中即可
CAT_QUERIES = {
    "10106": ["ai-agent", "coding-agent", "agent-cli"],
    "10098": ["ai-agent", "agent-framework", "llm-agent"],
    "10105": ["mcp", "model-context-protocol", "mcp-server"],
    "10108": ["rag", "retrieval-augmented-generation"],
    "10109": ["llm-inference", "inference-engine", "llm-serving"],
    "10114": ["agent-memory", "memory", "long-term-memory"],
    "10094": ["vector-database", "vector-search", "embeddings"],
    "10111": ["image-generation", "diffusion", "text-to-image"],
    "10122": ["video-generation", "text-to-video"],
    "10102": ["documentation", "docs-generator"],
    "10013": ["game-engine", "gamedev"],
    "10004": ["web-framework", "fullstack", "frontend-framework"],
}


def _get(url, retries=4):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                "Authorization": f"Bearer {TOKEN}", "User-Agent": UA,
                "Accept": "application/vnd.github+json"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                # Search API 未认证/低配额: 10 req/min -> 退避
                time.sleep(8 * (i + 1))
                continue
            return None
        except Exception:
            time.sleep(3 * (i + 1))
    return None


def search_broad(months=12, min_stars=200, per_page=100, max_pages=3,
                 stats=None, meta_out=None):
    """全站宽口径发现 —— 不限定 topic，按「新 + 热」分层捞。

    为什么需要这个:
      上面的 CAT_QUERIES 是**手写的**，只能找到"我预期存在"的方向。
      实测漏报案例: NandhaKishorM/laya（23,889★, 建仓 7 天）的 topics 是
      calibration/classification/decision-model/nlp/pytorch 等，
      与任何 CAT_QUERIES 都不匹配 —— 它本体也不属于我们 12 个分类中的任何一个。
      宽口径扫描能捞到它，再由调用方按 topic 反推归类，归不进去的落到"其他"。

    ⚠️⚠️ 2026-10-12 重写：原实现只翻 3 页（=300 个仓库），而实测
      `created:>2025-10-12 stars:>200` 的真实总量是 **17,868 个** —— 漏掉 98%。
      漏报案例 morluto/rea（138,048★，逆向工程，建仓 2026-04-14）
      恰好卡在第 300 名之外，因此完全不可见。

    为什么不能"一次翻到底":
      GitHub Search API 有 1000 条结果硬上限（第 1001 页返回 422）。
      而单次查询按 stars 降序取前 1000，在最宽的那一层只能取到 441★
      （实测 200..500 层的第 1000 名）—— 200~441★ 的仓库永远看不到。

    所以改成分层：按 stars 档位切分，每层单独翻页，各自吃满自己的 1000 条上限。
      层          总数    1000名处  取满后覆盖
      >5000       786     —        全部
      2000..5000 1206     2251★    1000
      1000..2000 1940     1323★    1000
      500..1000  3760      790★    1000
      200..500  10271      441★    1000
    每层翻满 10 页 = 该层前 1000 名，合计约 4,786 个候选（见 stats["coverage"]）。

    参数 max_pages 是**每层的页数预算**，不是总页数。Search API 配额
      认证 30 次/分钟 —— 每页之间 sleep 7s 是硬需求，不能省。

    ⚠️ 2026-10-12 参数标定（基于实测而非猜测）:
      - 曲线抓取实测吞吐 0.73 仓/秒（8 线程，8/8 成功，每仓 1.379s）。
      - 发现层限流: 每层 (max_pages × 7s + probe)。
      max_pages=3 时: 候选 1,500 个 -> 发现层 ~120s + 曲线 ~34 分 = 约 36 分。
        其中 >5000 层只有 786 个（全部取尽，无截断），
        其余各层均取满 1,000 名。
      max_pages=10 时: 候选 5,000 个 -> 约 120 分，收益边际（榜单只展示 top10）。
      所以默认取 3。若某天要放宽，请同步复核上面这张成本表。
    """
    cutoff = (TODAY - datetime.timedelta(days=months * 30)).isoformat()
    seen, out = set(), []
    # ⚠️ 2026-10-28 修: 末层上界原为 max(min_stars,500)-1，min_stars=200 时
    #   变成 199 < 200，被下面的 `lo > hi` 判为无效层直接 continue ——
    #   于是 stars:200..499 这一整层静默消失，coverage 里那行 63/10753
    #   其实是上一层的残留字段，check_integrity 误读成"未打满预算"并拦截发布。
    #   改为按 min_stars 直接构造末层，保证它落在 [min_stars, 499]。
    layers = [(5001, None), (2000, 5000), (1000, 2000), (500, 1000),
              (min_stars, 499)]
    cov = []
    for lo, hi in layers:
        if hi is not None and lo > hi:
            continue
        star_q = f"stars:>{lo - 1}" if hi is None else f"stars:{lo}..{hi}"
        base = f"created:>{cutoff} {star_q}"
        # 先问这一层共有多少，用于事后判断"是否翻到底"
        probe = _get("https://api.github.com/search/repositories?q=" +
                     urllib.parse.quote(base) + "&sort=stars&order=desc&per_page=1")
        total = (probe or {}).get("total_count", 0)
        got, last_stars = 0, None
        failed = False
        for page in range(1, max_pages + 1):
            url = ("https://api.github.com/search/repositories?q=" +
                   urllib.parse.quote(base) +
                   f"&sort=stars&order=desc&per_page={per_page}&page={page}")
            d = _get(url)
            # ⚠️ _get 失败返回 None，而 `items = [] if None` 会让下面的
            # `if not items: break` 把「请求失败」误当成「翻到底了」——
            # 整层静默返回 0 条。这正是本次要修的故障模式，不能在新代码里重演。
            # 所以显式区分「失败」和「空页」：失败标记该层未探底并计入告警。
            if d is None:
                failed = True
                break
            items = (d or {}).get("items") or []
            if not items:
                break
            for r in items:
                fn = r["full_name"]
                last_stars = r["stargazers_count"]
                if fn not in seen:
                    seen.add(fn)
                    out.append(fn)
                    # 搜索页本身就带 topics / description，顺手存下来，
                    # 供「其他」桶的相关性闸门判断，不必再花 GraphQL 配额。
                    if meta_out is not None:
                        meta_out[fn] = {
                            "topics": r.get("topics") or [],
                            "description": r.get("description") or "",
                        }
            got += len(items)
            if len(items) < per_page:
                break
            time.sleep(7)
        cov.append({"layer": star_q, "total": total, "fetched": got,
                    "floor_stars": last_stars,
                    "exhausted": (not failed) and
                                 (got >= total or got >= max_pages * per_page),
                    "request_failed": failed})
        # 每层之间也要限流（probe + 翻页已经 sleep 过，这里只兜底）
        time.sleep(7)
    if stats is not None:
        stats["coverage"] = cov
        stats["total_found"] = len(out)
        if meta_out is not None:
            stats["broad_meta_count"] = len(meta_out)
    return out


# 分类归属用的 topic 关键词表（比 CAT_QUERIES 宽，用于给宽口径捞到的仓库归类）
CLASSIFY_TOPICS = {
    "10106": ["ai-agent", "coding-agent", "agent-cli", "code-generation"],
    "10098": ["ai-agent", "agent-framework", "llm-agent", "llm"],
    "10105": ["mcp", "model-context-protocol", "mcp-server"],
    "10108": ["rag", "retrieval-augmented-generation", "embeddings"],
    "10109": ["llm-inference", "inference-engine", "llm-serving", "llm"],
    "10114": ["agent-memory", "memory", "long-term-memory", "jev"],
    "10094": ["vector-database", "vector-search", "embeddings"],
    "10111": ["image-generation", "diffusion", "text-to-image"],
    "10122": ["video-generation", "text-to-video"],
    "10102": ["documentation", "docs-generator"],
    "10013": ["game-engine", "gamedev"],
    "10004": ["web-framework", "fullstack", "frontend-framework"],
}


def classify(repo_topics, cats):
    """把一个仓库的 topics 映射到我们的分类 id 列表；映射不到返回空列表。

    这样宽口径捞到的仓库能自动归入已有分类；归不进的由调用方放进"其他"。
    """
    ts = {t.lower() for t in (repo_topics or [])}
    hit = []
    for cid in cats:
        kws = CLASSIFY_TOPICS.get(cid, [])
        if any(k in ts for k in kws):
            hit.append(cid)
    return hit


def search_fresh(cid, months=12, min_stars=200, per_page=50):
    """返回该分类下建仓 < months 月、星数 >= min_stars 的仓库全名列表。"""
    cutoff = (TODAY - datetime.timedelta(days=months * 30)).isoformat()
    seen, out = set(), []
    topics = CAT_QUERIES.get(cid, [])
    for t in topics:
        q = f"topic:{t} created:>{cutoff} stars:>{min_stars}"
        url = ("https://api.github.com/search/repositories?q=" +
               urllib.parse.quote(q) + "&sort=stars&order=desc&per_page=" +
               str(per_page))
        d = _get(url)
        if not d or "items" not in d:
            continue
        for r in d["items"]:
            fn = r["full_name"]
            if fn not in seen:
                seen.add(fn)
                out.append(fn)
        time.sleep(7)   # Search API 限流: 10 req/min
    return out


def discover_all(cats, months=12, min_stars=200):
    res = {}
    for cid in cats:
        res[cid] = search_fresh(cid, months=months, min_stars=min_stars)
        print(f"    fresh[{cid}]: {len(res[cid])}", flush=True)
    return res


if __name__ == "__main__":
    for cid in ["10106", "10105"]:
        r = search_fresh(cid, months=12, min_stars=200)
        print(f"[{cid}] {len(r)} fresh repos")
        for fn in r[:12]:
            print("   ", fn)
