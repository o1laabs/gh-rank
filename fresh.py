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
    "10004": ["web-framework"],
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


def search_broad(months=12, min_stars=200, per_page=100):
    """全站宽口径发现 —— 不限定 topic，只按"新 + 热"捞。

    为什么需要这个:
      上面的 CAT_QUERIES 是**手写的**，只能找到"我预期存在"的方向。
      实测漏报案例: NandhaKishorM/laya（23,889★, 建仓 7 天）的 topics 是
      calibration/classification/decision-model/nlp/pytorch 等，
      与任何 CAT_QUERIES 都不匹配 —— 它本体也不属于我们 12 个分类中的任何一个。
      宽口径扫描能捞到它，再由调用方按 topic 反推归类，归不进去的落到"其他"。
    """
    cutoff = (TODAY - datetime.timedelta(days=months * 30)).isoformat()
    seen, out = set(), []
    # 不限 topic，只按星数阈值排序取前 N；分页多取几页覆盖更广
    for page in range(1, 4):
        q = f"created:>{cutoff} stars:>{min_stars}"
        url = ("https://api.github.com/search/repositories?q=" +
               urllib.parse.quote(q) + "&sort=stars&order=desc&per_page=" +
               str(per_page) + f"&page={page}")
        d = _get(url)
        if not d or "items" not in d:
            break
        for r in d["items"]:
            fn = r["full_name"]
            if fn not in seen:
                seen.add(fn)
                out.append(fn)
        if len(d["items"]) < per_page:
            break
        time.sleep(7)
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
    "10004": ["web-framework"],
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
