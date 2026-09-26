#!/usr/bin/env python3
"""用 GitHub Contents API 逐文件推送（本沙箱 git push 不可用）。"""
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request

TOKEN = os.environ["GITHUB_TOKEN"]
OWNER = "o1laabs"
REPO = "gh-rank"
BRANCH = "main"
ROOT = "/var/minis/workspace/gh-rank"

SKIP = {"probe.py", "crond.log", "refresh.log", ".refresh.lock"}
SKIP_DIRS = {"cache", "__pycache__", ".git"}

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"export\s+[A-Z_]*(TOKEN|KEY|SECRET)\s*="),
]


def api(path, method="GET", body=None):
    url = "https://api.github.com" + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "gh-rank-push")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "_body": e.read().decode()[:300]}


def scan(text):
    return [p.pattern for p in SECRET_PATTERNS if p.search(text)]


def collect():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in SKIP or fn.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, fn)
            out.append((os.path.relpath(full, ROOT), full))
    return sorted(out)


def main():
    r = api("/repos/%s/%s" % (OWNER, REPO))
    if r.get("_error") == 404:
        print("仓库不存在，创建中...")
        r = api("/user/repos", "POST", {
            "name": REPO, "private": True,
            "description": "GitHub 热度排行榜 · 12 分类 x 5 口径 · 信源质量评分"})
        if r.get("_error"):
            print("创建失败:", r)
            sys.exit(1)
    print("仓库: %s (private=%s)" % (r.get("full_name"), r.get("private")))

    files = collect()
    print("待推送 %d 个文件\n" % len(files))

    ok, skipped, failed = 0, [], []
    for rel, full in files:
        with open(full, "rb") as f:
            raw = f.read()

        # 凭据闸门：只扫文本文件
        if not rel.endswith((".png", ".jpg", ".gif")):
            hits = scan(raw.decode("utf-8", "replace"))
            if hits:
                skipped.append((rel, "含凭据指纹 %s" % hits))
                continue

        cur = api("/repos/%s/%s/contents/%s?ref=%s" % (OWNER, REPO, rel, BRANCH))
        sha = cur.get("sha") if isinstance(cur, dict) else None

        body = {
            "message": "chore: sync %s" % rel,
            "content": base64.b64encode(raw).decode(),
            "branch": BRANCH,
        }
        if sha:
            body["sha"] = sha

        res = api("/repos/%s/%s/contents/%s" % (OWNER, REPO, rel), "PUT", body)
        if res.get("_error"):
            failed.append((rel, res.get("_error"), str(res.get("_body"))[:120]))
            print("  x %-20s %s" % (rel, res.get("_error")))
        else:
            ok += 1
            print("  + %-20s %6d B" % (rel, len(raw)))

    print("\n成功 %d | 跳过 %d | 失败 %d" % (ok, len(skipped), len(failed)))
    for rel, why in skipped:
        print("  跳过 %s: %s" % (rel, why))
    for rel, code, msg in failed:
        print("  失败 %s: %s %s" % (rel, code, msg))


if __name__ == "__main__":
    main()
