#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 data.json 生成 feed.xml（RSS 2.0，每日一条汇总）。

设计取舍：
  · 每条 = 一天，不是每个仓库 —— 425 个仓库逐条会让阅读器瞬间被刷屏；
  · 正文给三张表：近 30 天增长 / 近 7 天爆发度 / 新秀（建仓 <12 月日均涨星）；
  · guid 用日期，重复跑同一天只更新内容不会产生重复条目。
用法：python3 make_feed.py [--base URL]
"""
import json
import os
import xml.etree.ElementTree as ET
import sys
from datetime import datetime, timezone, timedelta
from xml.sax.saxutils import escape

DIR = os.path.dirname(os.path.abspath(__file__))
BASE = "https://o1laabs.github.io/gh-rank"
for i, a in enumerate(sys.argv):
    if a == "--base" and i + 1 < len(sys.argv):
        BASE = sys.argv[i + 1].rstrip("/")

CST = timezone(timedelta(hours=8))


def fmt_stars(n):
    if n is None:
        return "-"
    if n >= 10000:
        return f"{n/10000:.1f}万"
    return f"{n:,}"


def row(i, r):
    repo = r.get("repo", "")
    url = f"https://github.com/{repo}"
    desc = (r.get("desc") or "").strip()
    if len(desc) > 110:
        desc = desc[:110] + "…"
    cats = "、".join(r.get("cats") or []) or "-"
    d30 = r.get("delta30")
    d7 = r.get("delta7")
    burst = r.get("burst")
    vel = r.get("velocity")
    extra = []
    if d30:
        extra.append(f"+{fmt_stars(d30)}/30d")
    if d7:
        extra.append(f"+{fmt_stars(d7)}/7d")
    if burst:
        extra.append(f"爆发 {burst:.0%}" if burst < 10 else f"爆发 {burst:.0f}x")
    if vel:
        extra.append(f"日均 {fmt_stars(int(vel))}")
    return (
        f'<tr><td style="color:#888">{i}</td>'
        f'<td><a href="{escape(url)}">{escape(repo)}</a><br>'
        f'<span style="color:#666;font-size:92%">{escape(desc)}</span></td>'
        f'<td style="text-align:right;white-space:nowrap">{fmt_stars(r.get("stars"))}<br>'
        f'<span style="color:#2a7;font-size:88%">{" · ".join(extra)}</span></td>'
        f'<td style="color:#888;font-size:88%">{escape(cats)}</td></tr>'
    )


def table(title, rows):
    if not rows:
        return ""
    body = "".join(row(i + 1, r) for i, r in enumerate(rows))
    return (
        f'<h3 style="margin:18px 0 6px">{escape(title)}</h3>'
        '<table style="border-collapse:collapse;width:100%;font-size:14px">'
        '<tr style="color:#888;font-size:12px;text-align:left">'
        "<th>#</th><th>仓库</th><th>星数 / 变化</th><th>分类</th></tr>"
        f"{body}</table>"
    )


def main():
    data = json.load(open(os.path.join(DIR, "data.json"), encoding="utf-8"))
    stamp = data.get("stamp", "")
    try:
        dt = datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=CST)
    except Exception:
        dt = datetime.now(CST)
    cats = {c["id"]: c for c in data.get("cats", [])}
    allcat = cats.get("ALL", {})

    def top(key, n=10):
        return (allcat.get(key) or [])[:n]

    fresh = sorted(
        [r for r in allcat.get("fresh_all", []) if r.get("velocity")],
        key=lambda r: -r["velocity"],
    )[:10] if allcat.get("fresh_all") else top("D")

    sections = (
        table("近 30 天增长 TOP10", top("B"))
        + table("近 7 天爆发度 TOP10", top("E"))
        + table("新秀（建仓 &lt;12 月，日均涨星）TOP10", fresh)
    )
    day = dt.strftime("%Y-%m-%d")
    b0 = top("B", 1)
    head = b0[0]["repo"] if b0 else ""
    title = f"GitHub 热榜 {day}" + (f"｜30天增长榜首 {head}" if head else "")

    desc = (
        f'<div style="font-family:-apple-system,Segoe UI,sans-serif;line-height:1.55">'
        f'<p style="color:#666;font-size:90%">数据 {day} {dt.strftime("%H:%M")} CST ｜ '
        f'{allcat.get("n_repos", 0)} 个成熟项目 + {allcat.get("n_fresh", 0)} 个新仓 ｜ '
        f'<a href="{BASE}/">打开完整榜单</a></p>'
        f"{sections}"
        f'<p style="color:#999;font-size:85%;margin-top:16px">'
        "增长与爆发度为 star-history 曲线差分推算，非 GitHub 官方时间序列；"
        "新秀榜按 GitHub Search 独立发现，与前三表口径不同，勿横向比较。</p></div>"
    )

    rfc822 = dt.strftime("%a, %d %b %Y %H:%M:%S %z")
    rfc822 = rfc822[:-2] + ":" + rfc822[-2:] if len(rfc822) >= 5 else rfc822

    # 保留历史：同一天重跑只更新当天条目，最多留 30 天
    old_items = []
    out_path = os.path.join(DIR, "feed.xml")
    if os.path.exists(out_path):
        try:
            root = ET.parse(out_path).getroot()
            for it in root.find("channel").findall("item"):
                g = it.findtext("guid") or ""
                if g != f"gh-rank-{day}":
                    old_items.append(it)
        except Exception as e:
            print(f"  ! 旧 feed 解析失败，重建：{e}")
    old_items = old_items[:29]
    history = "".join(
        f"<item><title>{escape(it.findtext('title') or '')}</title>"
        f"<link>{escape(it.findtext('link') or BASE + '/')}</link>"
        f'<guid isPermaLink="false">{escape(it.findtext("guid") or "")}</guid>'
        f"<pubDate>{escape(it.findtext('pubDate') or '')}</pubDate>"
        f"<description>{escape(it.findtext('description') or '')}</description></item>"
        for it in old_items
    )

    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>GitHub 热度排行榜 · 每日</title>
  <link>{BASE}/</link>
  <atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>每天 07:00 自动刷新：累计星数、近 30 天增长、7 天爆发度、新秀榜。425 个成熟仓库 + 871 个新仓。</description>
  <language>zh-cn</language>
  <lastBuildDate>{rfc822}</lastBuildDate>
  <generator>gh-rank/make_feed.py</generator>
  <item>
    <title>{escape(title)}</title>
    <link>{BASE}/</link>
    <guid isPermaLink="false">gh-rank-{day}</guid>
    <pubDate>{rfc822}</pubDate>
    <description>{escape(desc)}</description>
  </item>
  {history}
</channel>
</rss>
"""
    out = os.path.join(DIR, "feed.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"-> {out} ({len(xml)} chars, item={day})")


if __name__ == "__main__":
    main()
