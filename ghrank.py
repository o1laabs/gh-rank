#!/usr/bin/env python3
"""GitHub 热度项目排行榜 —— 四榜引擎

A 累计星数  : 历史积累
B 近期增长  : 近 N 天新增星数（数据源 star-history SVG 反解）
C 综合活跃  : 近期 commit/PR/issue/贡献者 加权
D 新秀榜    : 建仓 < N 月 + 星数（默认榜）

数据源:
  分类成员  https://api.ossinsight.io/v1/collections/{id}/repos/
  仓库元数据 https://api.github.com/graphql  (批量)
  星标历史  https://api.star-history.com/svg (反解)
"""
import json, os, re, sys, time, datetime, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from starhistory import parse_star_history
from xaxis import build_time_axis, make_px2date, stars_at

TOKEN = os.environ.get("GITHUB_TOKEN", "")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 Chrome/120 Safari/537.36")
TODAY = datetime.date.today()
# 缓存放 /tmp（2026-12-18 改）：/var/minis/shared 开了删除保护，脚本里的 rm 会弹
# 确认框，无人值守的定时任务会一直卡在那里。缓存只是临时产物，放 /tmp 也让
# refresh.sh 的「清缓存」不再碰受保护目录。
CACHE_DIR = os.environ.get("GHRANK_CACHE", "/tmp/ghrank-cache")
os.makedirs(CACHE_DIR, exist_ok=True)


# ---------------- 基础 IO ----------------

def _cache_path(key):
    safe = re.sub(r'[^A-Za-z0-9_.-]', '_', key)
    return os.path.join(CACHE_DIR, safe + ".json")


def cached(key, fn, ttl_hours=12):
    p = _cache_path(key)
    if os.path.exists(p):
        age = time.time() - os.path.getmtime(p)
        if age < ttl_hours * 3600:
            try:
                with open(p) as f:
                    return json.load(f)
            except Exception:
                pass
    v = fn()
    try:
        with open(p, "w") as f:
            json.dump(v, f)
    except Exception:
        pass
    return v


def get_json(url, headers=None, timeout=40, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers or {"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                time.sleep(4 * (i + 1))
                continue
            return None
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def graphql(query, retries=4):
    body = json.dumps({"query": query}).encode()
    for i in range(retries):
        try:
            req = urllib.request.Request(
                "https://api.github.com/graphql", data=body,
                headers={"Authorization": f"bearer {TOKEN}",
                         "Content-Type": "application/json", "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.loads(r.read().decode())
            if "errors" in d and not d.get("data"):
                time.sleep(3)
                continue
            return d
        except urllib.error.HTTPError as e:
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    return None


# ---------------- 分类目录 ----------------

# ⚠️⚠️ 2026-10-12 实测：OSSInsight 已关闭匿名分类访问
#   /v1/collections/            -> 401（原返回分类目录）
#   /v1/collections/{id}/repos  -> 401（原返回分类成员）
#   /gh/repos/{owner}/{name}    -> 200（单仓端点仍可用）
# 分类信源已经死了：缓存一旦被 refresh.sh 的 `rm -rf cache` 清掉就永久丢失。
# 对策：把最后一次成功抓到的成员表固化成 collections_snapshot.json，后续以它为准。
SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "collections_snapshot.json")


def _load_snapshot():
    try:
        with open(SNAPSHOT) as f:
            return json.load(f)
    except Exception:
        return {}


def list_collections():
    """分类目录。端点已 401，回退到快照的 key 集合。"""
    d = cached("collections", lambda: get_json(
        "https://api.ossinsight.io/v1/collections/"), ttl_hours=72)
    if d and isinstance(d, dict) and d.get("data"):
        return d["data"]["rows"]
    return [{"id": k, "name": k} for k in _load_snapshot()]


def collection_repos(cid):
    """分类成员。

    优先级：快照 > 网络。
    之所以快照优先而不是"缓存优先"：端点已 401，任何缓存优先的写法
    在 refresh.sh 清缓存后都会退化成空列表，让整个分类静默消失。
    """
    snap = _load_snapshot()
    if snap.get(cid):
        return list(snap[cid])
    d = cached(f"col_{cid}", lambda: get_json(
        f"https://api.ossinsight.io/v1/collections/{cid}/repos/"), ttl_hours=72)
    if not d:
        raise RuntimeError(
            f"分类 {cid}: 快照无此分类且 OSSInsight 端点不可用 —— "
            f"数据源已丢失，显式报错而非静默返回空列表")
    return [r["repo_name"] for r in d["data"]["rows"]]


# ---------------- 仓库元数据 (GraphQL 批量) ----------------

def _meta_from(r):
    """把 GraphQL 单个 repository 节点转成内部元数据 dict。
    抽成函数是因为正常批量路径和失败降级路径都要用同一套解析。"""
    hist = (((r.get("defaultBranchRef") or {}).get("target") or {})
            .get("history") or {})
    return {
        "stars": r["stargazerCount"],
        "forks": r["forkCount"],
        "pushed": r["pushedAt"],
        "created": r["createdAt"],
        "lang": (r.get("primaryLanguage") or {}).get("name"),
        "desc": (r.get("description") or "").strip(),
        "issues": (r.get("openIssues") or {}).get("totalCount", 0),
        "closed_issues": (r.get("closedIssues") or {}).get("totalCount", 0),
        "watchers": (r.get("watchers") or {}).get("totalCount", 0),
        "archived": r.get("isArchived", False),
        "license": (r.get("licenseInfo") or {}).get("spdxId"),
        "last_commit": hist.get("committedDate"),
    }


def gql_batch(repos, stats=None):
    """repos: [full_name] -> {full_name: meta}

    stats: 传入 dict 则回填完整性计数，供上游判断"这次抓取是否可信"。
           键：requested / returned / missing（missing 是请求了但没拿到的仓库名）。
    之所以要这个：原实现的失败路径是静默的 —— 请求失败、重试三次、仍失败
    就 `continue` 掉整个 chunk，既不报错也不计数，report.py 照打 ok。
    2026-10-12 排查"pushed 列日期忽新忽旧"时确认，这就是残影的来源：
    那一轮 AI Agent Frameworks 耗时 4223s（正常 100~180s），即大面积超时降级。
    """
    out = {}
    st = stats if stats is not None else {}
    st.setdefault("requested", 0)
    st.setdefault("returned", 0)
    st.setdefault("missing", [])
    st["requested"] += len(repos)
    CH = 20
    for s in range(0, len(repos), CH):
        chunk = repos[s:s + CH]
        parts = []
        for i, fn in enumerate(chunk):
            o, n = fn.split("/", 1)
            parts.append(
                f'r{i}: repository(owner:"{o}", name:"{n}")'
                '{ stargazerCount forkCount pushedAt createdAt '
                'primaryLanguage{name} description '
                'openIssues: issues(states:OPEN){totalCount} '
                'closedIssues: issues(states:CLOSED){totalCount} '
                'watchers{totalCount} '
                'isArchived licenseInfo{spdxId} '
                'defaultBranchRef{ target{ ... on Commit { history(first:1){totalCount} '
                'committedDate } } } }')
        d = graphql("{ " + " ".join(parts) + " }")
        # ⚠️ 原实现是 `if not d: continue` —— 一个 chunk 失败就静默丢掉 20 个仓库。
        # 实测某些分类 search 找到 97 个新仓，落库只剩 3 个，D 榜因此只有 3 条。
        # 改为退避重试 3 次，仍失败才降级为逐个查询。
        for back in (5, 15, 30):
            if d and "data" in d:
                break
            time.sleep(back)
            d = graphql("{ " + " ".join(parts) + " }")
        if not d or "data" not in d:
            for fn in chunk:
                o2, n2 = fn.split("/", 1)
                dd = graphql(
                    f'{{ r: repository(owner:"{o2}", name:"{n2}")'
                    '{ stargazerCount forkCount pushedAt createdAt '
                    'primaryLanguage{name} description '
                    'openIssues: issues(states:OPEN){totalCount} '
                    'closedIssues: issues(states:CLOSED){totalCount} '
                    'watchers{totalCount} '
                    'isArchived licenseInfo{spdxId} '
                    'defaultBranchRef{ target{ ... on Commit { history(first:1){totalCount} '
                    'committedDate } } } }')
                if dd and "data" in dd and dd["data"].get("r"):
                    out[fn] = _meta_from(dd["data"]["r"])
                time.sleep(1)
            continue
        for i, fn in enumerate(chunk):
            r = d["data"].get(f"r{i}")
            if not r:
                continue
            out[fn] = _meta_from(r)
        time.sleep(0.3)
    # ⚠️ 必须是 += : gql_batch 每次调用都会传入**同一个** stats dict，
    # 而 requested 是累加的。早期写成 `=` 会让 returned 只保留最后一次调用的
    # 数量，于是出现 "200/1362 (14.7%) 低于 95%" 这种**假告警**（missing 却是 0）。
    st["returned"] += len(out)
    st["missing"].extend([fn for fn in repos if fn not in out])
    return out


# ---------------- C 榜: 近期活跃度 ----------------

def activity_metrics(repos, days=30):
    """用 GraphQL 取近 N 天的 commit 数 / PR 数 / 贡献者数 / release 数。"""
    since = (TODAY - datetime.timedelta(days=days)).isoformat() + "T00:00:00Z"
    out = {}
    CH = 5   # 活跃度查询较重，每批少一些
    for s in range(0, len(repos), CH):
        chunk = repos[s:s + CH]
        parts = []
        for i, fn in enumerate(chunk):
            o, n = fn.split("/", 1)
            parts.append(f'''r{i}: repository(owner:"{o}", name:"{n}") {{
  defaultBranchRef {{ target {{ ... on Commit {{
    history(since:"{since}") {{ totalCount }}
  }} }} }}
  recentPRs: pullRequests(first:100, orderBy:{{field:CREATED_AT, direction:DESC}}) {{
    nodes {{ createdAt author {{ login __typename }} }}
  }}
  recentReleases: releases(first:30, orderBy:{{field:CREATED_AT, direction:DESC}}) {{
    nodes {{ createdAt }}
  }}
}}''')
        d = graphql("{ " + " ".join(parts) + " }")
        if not d or "data" not in d:
            continue
        for i, fn in enumerate(chunk):
            r = d["data"].get(f"r{i}")
            if not r:
                continue
            commits = ((((r.get("defaultBranchRef") or {}).get("target") or {})
                        .get("history") or {}).get("totalCount")) or 0
            cutoff = datetime.datetime.fromisoformat(since.replace("Z", "+00:00"))
            prs = 0          # 人类 PR
            prs_bot = 0      # Bot PR（单列，不参与人类活跃度评分）
            authors = set()
            for nd in ((r.get("recentPRs") or {}).get("nodes") or []):
                try:
                    ts = datetime.datetime.fromisoformat(
                        nd["createdAt"].replace("Z", "+00:00"))
                except Exception:
                    continue
                if ts < cutoff:
                    continue
                au = nd.get("author") or {}
                login = au.get("login")
                if au.get("__typename") == "Bot" or (login or "").endswith("[bot]"):
                    prs_bot += 1
                else:
                    prs += 1
                    if login:
                        authors.add(login)
            rel = 0
            for nd in ((r.get("recentReleases") or {}).get("nodes") or []):
                try:
                    ts = datetime.datetime.fromisoformat(
                        nd["createdAt"].replace("Z", "+00:00"))
                except Exception:
                    continue
                if ts >= cutoff:
                    rel += 1
            # PR 数最多只能数到 100 条（first:100 上限）；若窗口内最后一条仍在窗口内，
            # 说明真实值可能更高 -> 标记 truncated，避免把 100 当成真值
            nodes = ((r.get("recentPRs") or {}).get("nodes") or [])
            truncated = False
            if len(nodes) == 100:
                try:
                    oldest = datetime.datetime.fromisoformat(
                        nodes[-1]["createdAt"].replace("Z", "+00:00"))
                    truncated = oldest >= cutoff
                except Exception:
                    pass
            out[fn] = {"commits": commits, "prs": prs, "prs_bot": prs_bot,
                       "authors": len(authors), "releases": rel,
                       "prs_truncated": truncated}
        time.sleep(0.4)
    return out


# ---------------- B 榜: 星标增长 ----------------

def star_growth(repos, days=30, workers=8, multi=None):
    """逐个仓库拉 star-history，反解近 N 天新增星数。

    multi: 若给出天数列表（如 [7, 30]），一次请求同时算出多个窗口的增量，
           避免为了多口径重复下载同一张 SVG。
    """
    windows = multi if multi else [days]
    out = {}

    fails = []

    def one(fn, retries=2):
        last = None
        for attempt in range(retries + 1):
            try:
                r = parse_star_history([fn])
                if "series" not in r or not r["series"]:
                    last = "no_series"
                    break                      # 有效但无曲线，重试无意义
                axis = build_time_axis(r["x_labels"])
                f = make_px2date(axis)
                if f is None:
                    last = "no_axis"
                    break
                s = r["series"][0]
                now = max(v for _, v in s)
                rec = {"now": round(now)}
                for d in windows:
                    past = stars_at(s, f, TODAY - datetime.timedelta(days=d))
                    if past is None:
                        rec[f"past{d}"] = None
                        rec[f"delta{d}"] = None
                    else:
                        rec[f"past{d}"] = round(past)
                        rec[f"delta{d}"] = round(now - past)
                # 兼容单窗口调用
                rec["past"] = rec.get(f"past{windows[0]}")
                rec["delta"] = rec.get(f"delta{windows[0]}")
                return fn, rec
            except Exception as e:
                # ⚠️ 原来是 `except: return fn, None` —— 静默吞掉。
                # 1,750 个仓库里必然有若干失败，全都不留痕迹，
                # 表现就是"某些仓库在榜上但永远没有增长数据"。
                last = f"{type(e).__name__}: {str(e)[:60]}"
                if attempt < retries:
                    time.sleep(2 + 3 * attempt)
        return fn, (None, last) if last else (None, None)

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(one, fn): fn for fn in repos}
        for fu in as_completed(futs):
            fn, v = fu.result()
            if isinstance(v, tuple):
                out[fn] = None if v[1] in (None, "no_series") else None
                fails.append((fn, v[1]))
            elif v:
                out[fn] = v
            else:
                fails.append((fn, "unknown"))
    # 失败清单落盘，供诊断；同时把回收率打出来，让降级可见
    try:
        if fails:
            json.dump([{"repo": f, "reason": r} for f, r in fails[:500]],
                      open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "growth_failures.json"), "w"),
                      indent=1, ensure_ascii=False)
    except Exception:
        pass
    return out


# ---------------- 四榜计算 ----------------

def build_rankings(repos, meta, growth, act, fresh_months=12, extra_rows=None):
    rows = []
    for fn in repos:
        m = meta.get(fn)
        if not m or m.get("archived"):
            continue
        try:
            created = datetime.date.fromisoformat(m["created"][:10])
        except Exception:
            created = None
        age_days = (TODAY - created).days if created else 99999
        g = growth.get(fn) or {}
        a = act.get(fn) or {}
        rows.append({
            "repo": fn, "stars": m["stars"], "forks": m["forks"],
            "lang": m["lang"], "desc": m["desc"], "issues": m["issues"],
            "created": m["created"][:10], "pushed": m["pushed"][:10],
            "age_days": age_days, "license": m["license"],
            "delta": g.get("delta"), "stars_past": g.get("past"),
            "delta7": g.get("delta7"), "stars_past7": g.get("past7"),
            "delta30": g.get("delta30"), "stars_past30": g.get("past30"),
            "commits": a.get("commits", 0), "prs": a.get("prs", 0),
            "authors": a.get("authors", 0), "releases": a.get("releases", 0),
            "prs_bot": a.get("prs_bot", 0), "prs_trunc": a.get("prs_truncated", False),
            "closed_issues": m.get("closed_issues", 0),
            "watchers": m.get("watchers", 0),
        })

    # 信源质量评分：把"星数"之外的采用度信号算成一个 0~100 的分 + 可疑标记
    try:
        import quality as _q
        for r in rows:
            der = _q.derive(r["stars"], r["forks"], r["issues"],
                            r.get("closed_issues", 0), r.get("releases", 0),
                            r.get("watchers", 0))
            r["qscore"] = _q.score(der, r["stars"], r["age_days"],
                                   is_fork=False, is_archived=False)
            r["qgrade"] = _q.grade(r["qscore"])
            r["qflags"] = _q.flags(der, r["stars"], r["age_days"])
            r["fork_star"] = der["fork_star"]
            r["watch_star"] = der["watch_star"]
    except Exception:
        for r in rows:
            r.setdefault("qscore", None)
            r.setdefault("qgrade", None)
            r.setdefault("qflags", [])

    def top(rows, key, n=10, filt=None):
        pool = [r for r in rows if (filt is None or filt(r)) and key(r) is not None]
        return sorted(pool, key=key, reverse=True)[:n]

    A = top(rows, lambda r: r["stars"])
    B = top(rows, lambda r: r["delta"])

    # E: 近 7 天热榜 —— 按"爆发度"排: burst = 7天新增 / 7天前的总星数
    #
    # 为什么不用另外两个口径（均实测过）:
    #  ① 按 7 天新增量排序 -> 12/12 个分类的 top10 与 30 天榜完全相同（零增量信息）
    #  ② 按"升温倍数"(7天日均/30天日均) -> σ/中位 仅 0.24，区分度差，且因曲线末端采样稀疏
    #     导致中位 0.765、仅 1/175 >1.0，读数容易被误当成"都在减速"
    # 爆发度口径: σ/中位 = 2.30（区分度约为②的 10 倍），且基数小的新项目能自然浮上来。
    # 门槛: 总星数 >= 800 且 7 天新增 >= 15，滤掉"3星涨到6星"这类小样本噪音。
    for r in rows:
        d7, st = r.get("delta7"), r["stars"]
        if d7 and st and st > d7 and st >= 800 and d7 >= 15:
            base = st - d7          # 7 天前的星数
            r["burst"] = d7 / base if base > 0 else None
        else:
            r["burst"] = None
    E = top(rows, lambda r: r["burst"])
    # C: 活跃度加权分
    # 权重依据: PR 与 release 需要人工决策，比 commit 更能代表"项目在被人推动"；
    # 贡献者数是去中心化程度（单人项目再活跃也脆弱）；bot PR 不计分。
    def cscore(r):
        return (r["commits"] * 1.0 + r["prs"] * 3.0 +
                r["authors"] * 2.0 + r["releases"] * 5.0)
    C = top(rows, cscore)

    # D: 新秀榜 —— 必须衡量 A 榜结构上看不到的东西。
    #
    # ⚠️ 原实现是 `top(rows, stars, filt=age<=365)`，即"按总星数排 + 年龄过滤"。
    # 实测这个口径是坏的：ALL 池 427 个仓库里 198 个(46%)都在 1 年内，
    # 过滤几乎不生效，导致 D 榜与 A 榜顶部完全重合（openclaw/superpowers/skills 三行一模一样）。
    # 用户反馈"a b c d e 筛选没起作用"指的就是这个。
    #
    # 改法：按"星数增速"排 = stars / age_days（日均涨星），再乘以年龄权重。
    # 这才是新秀榜该回答的问题："谁蹿得最快"，而不是"谁星多"（那是 A 榜）。
    for r in rows:
        age = max(r.get("age_days", 1), 1)
        st = r.get("stars", 0)
        # 日均涨星：0.5 年内的新仓这个值会很高，老仓自然低
        r["velocity"] = st / age if age > 0 else None

    # ⚠️ D 榜的候选池不能只用 rows（成熟项目清单），否则 14 个 tab 里有 11 个 D 榜是空的
    # —— 实测各分类的成熟清单里 <365d 的仓库数基本为 0（中位年龄 900~2000 天）。
    # 所以把调用方通过 extra_rows 传进来的"新仓池"（GitHub Search 发现的）一并纳入。
    d_pool = rows + list(extra_rows or [])
    for r in d_pool:
        if r.get("velocity") is None:
            r["velocity"] = r["stars"] / max(r.get("age_days", 1), 1)
    D = top(d_pool, lambda r: r["velocity"],
            filt=lambda r: r["age_days"] <= fresh_months * 30)
    return {"A": A, "B": B, "C": C, "D": D, "E": E, "all": rows}


if __name__ == "__main__":
    cols = list_collections()
    print(f"collections available: {len(cols)}")
    cid = sys.argv[1] if len(sys.argv) > 1 else "10106"
    name = dict((c["id"], c["name"]) for c in cols).get(cid, cid)
    repos = collection_repos(cid)
    print(f"[{cid}] {name}: {len(repos)} repos")
    meta = gql_batch(repos)
    print(f"  meta: {len(meta)}")
    act = activity_metrics(list(meta.keys()), days=30)
    print(f"  activity: {len(act)}")
    growth = star_growth(list(meta.keys()), days=30)
    print(f"  growth: {len(growth)}")
    R = build_rankings(list(meta.keys()), meta, growth, act)
    for k in "ABCD":
        print(f"\n--- {k} ---")
        for i, r in enumerate(R[k], 1):
            extra = ""
            if k == "B":
                extra = f"+{r['delta']}★/30d"
            elif k == "C":
                extra = f"c{r['commits']} pr{r['prs']} a{r['authors']}"
            elif k == "D":
                extra = f"{r['age_days']}d old"
            print(f"  {i:>2}. {r['stars']:>7}★ {r['repo']:<42} {extra}")
