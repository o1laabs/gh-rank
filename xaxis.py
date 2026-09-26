#!/usr/bin/env python3
"""
从 star-history SVG 的坐标轴标签反推「像素 -> 日期」映射。

star-history 的轴标签有两种形态（实测）:
  A) 纯年份标签（长跨度仓库）:
       linux: 2012(16) 2014(109) 2016(202) ... 2026(667)
     -> 年份标签直接就是 (px, YYYY-01-01) 锚点
  B) 年份 + 季度混合（跨度 ~2 年内的仓库）:
       goose:  October(36) 2025(120) April(203) July(286) October(371) 2026(455) April(538) July(621)
       opencode: July(84) October(210) 2026(336) April(459) July(583)
     -> 年份标签 Y 位于「该年第一个季度标签」的左侧，语义是
        「它右边那个月份标签开始，进入 Y 年」。

统一解法: 把年份标签转换成「(px_of_next_month_label, YYYY-01-01)」锚点，
          再与季度标签一起线性插值。这样两种形态走同一条代码路径。
"""
import re
import datetime

MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"])}

MONTH_ABBR = {m[:3]: i + 1 for m, i in MONTHS.items()}


def _month_of(t):
    t = t.strip()
    if t in MONTHS:
        return MONTHS[t]
    if len(t) == 3 and t in MONTH_ABBR:
        return MONTH_ABBR[t]
    return None


def build_time_axis(labels):
    """
    labels: [(px, text), ...] 来自 SVG 的 <text> 标签（x 轴那一行）
    返回:   [(px, date), ...] 按 px 升序，可直接用于线性插值
    """
    if not labels:
        return []

    year_labels = [(px, int(t.strip())) for px, t in labels
                   if re.fullmatch(r'\d{4}', t.strip())]
    month_labels = [(px, _month_of(t)) for px, t in labels if _month_of(t)]
    month_labels.sort(key=lambda r: r[0])

    # ---------- 形态 A: 全是年份标签，没有月份标签 ----------
    if not month_labels:
        return [(px, datetime.date(y, 1, 1)) for px, y in sorted(year_labels)]

    # ---------- 形态 B: 有月份标签 ----------
    # 1) 把年份标签转成「锚点日期」: 找到它右边第一个月份标签的 px，
    #    语义 = 从那里开始进入该年。若右边没有月份标签，就锚在自身 px。
    anchors = []
    for ypx, y in year_labels:
        right = [ml for ml in month_labels if ml[0] > ypx]
        ax = right[0][0] if right else ypx
        anchors.append((ax, datetime.date(y, 1, 1)))

    # 2) 每个月份标签的年份: 由「它左边最近的年份标签」决定；
    #    若在所有年份标签左侧，则用第一个年份标签 - 1。
    pts = []
    for mpx, m in month_labels:
        left = [yl for yl in year_labels if yl[0] <= mpx]
        if left:
            y = left[-1][1]
        elif year_labels:
            y = year_labels[0][1] - 1
        else:
            continue
        pts.append((mpx, datetime.date(y, m, 1)))

    # 3) 合并锚点与月份点，按 px 排序
    allpts = sorted(anchors + pts, key=lambda r: r[0])

    # 4) 去重（同一 px 保留月份点更精确）
    dedup = []
    for px, d in allpts:
        if dedup and abs(dedup[-1][0] - px) < 1e-6:
            # 同 px: 优先保留非 1 月 1 日的（月份标签更精确）
            if d.month != 1 or d.day != 1:
                dedup[-1] = (px, d)
            continue
        dedup.append((px, d))

    # 5) 单调化: 日期必须随 px 严格递增；违反则说明年份推错，顺延一年
    fixed = []
    for px, d in dedup:
        if fixed:
            pd = fixed[-1][1]
            if d <= pd:
                y = pd.year + (1 if d.month <= pd.month else 0)
                d = datetime.date(y, d.month, 1)
        fixed.append((px, d))
    return fixed


def make_px2date(axis_pts):
    """返回 px -> date 的线性插值函数（基于首尾锚点外推）。"""
    if len(axis_pts) < 2:
        return None
    (p1, d1), (p2, d2) = axis_pts[0], axis_pts[-1]
    if p2 == p1:
        return None
    e = datetime.date(1970, 1, 1)
    t1, t2 = (d1 - e).days, (d2 - e).days

    def f(px):
        frac = (px - p1) / (p2 - p1)
        return e + datetime.timedelta(days=t1 + frac * (t2 - t1))
    return f


def stars_at(series_pts, px2date, target):
    """在曲线上取 target 日期当天的星数（线性插值）。"""
    if not series_pts or px2date is None:
        return None
    e = datetime.date(1970, 1, 1)
    tgt = (target - e).days
    prev = None
    for px, stars in series_pts:
        dn = (px2date(px) - e).days
        if dn >= tgt:
            if prev is None:
                return stars
            pp, ps = prev
            pdn = (px2date(pp) - e).days
            if dn == pdn:
                return stars
            frac = (tgt - pdn) / (dn - pdn)
            return ps + frac * (stars - ps)
        prev = (px, stars)
    return series_pts[-1][1]
