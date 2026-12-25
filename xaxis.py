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

TODAY = datetime.date.today()

MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"])}

# ⚠️ 2026-10-12 修复: 原写法是 `{m[:3]: i + 1 for m, i in MONTHS.items()}`。
#   MONTHS 的值**已经是**月份号（enumerate 里 +1 过了），所以再 +1 会让
#   每个缩写整体偏移一个月（Jan->2, Feb->3, ..., Dec->13 越界）。
#   诊断路径: deepseek-harness 的轴标签是 "Aug 16"/"Sep 13"，
#   _month_of("Aug") 必须返回 8；原实现返回 9，导致后续年份回绕判断全错。
MONTH_ABBR = {m[:3]: i for m, i in MONTHS.items()}


def _month_of(t):
    t = t.strip()
    if t in MONTHS:
        return MONTHS[t]
    if len(t) == 3 and t in MONTH_ABBR:
        return MONTH_ABBR[t]
    return None


def _month_day_of(t):
    """解析带"日"的标签: "Oct 04" / "Sep 13" / "Sat 03"。

    返回 (month, day) 或 None。

    ⚠️ 2026-10-12 新增: star-history 对"近 2~3 个月"的活跃仓库会输出
    这种标签（日期精度到天，而不是月份），例如:
      deepseek-harness: Aug 16 / Aug 23 / ... / Oct 11
      photocraft:       October / Sat 03 / Mon 05 / Wed 07 / Fri 09 / Oct 11
    原实现只认"纯月份名"，于是这类标签全部解析失败 -> 轴为空 -> 增长数据 None。
    而这恰恰是**最新锐的仓库**（建仓仅数周），漏掉它们等于让榜单失去意义。
    """
    t = t.strip()
    m = re.match(r'^([A-Za-z]{3,9})\s+(\d{1,2})$', t)
    if m:
        mon = _month_of(m.group(1))
        if mon:
            return mon, int(m.group(2))
    # "Sat 03" 这类 weekday 前缀 —— 只保留了日，月份需由相邻标签推断，
    # 这里返回 (None, day) 交给上层用邻近月份补齐。
    m = re.match(r'^[A-Z][a-z]{2}\s+(\d{1,2})$', t)
    if m:
        return None, int(m.group(1))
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
    # ⚠️ 2026-10-12: 必须加 year_labels 判空。否则当标签是"月+日"形态
    #   （"Aug 16"/"Sep 13"，_month_of 解析不到月份 -> month_labels 为空）
    #   而 year_labels 也为空时，这里会直接 return []，
    #   把下面的"形态 C"分支整个短路掉，最终表现为轴为空、增长数据 None。
    if not month_labels and year_labels:
        return [(px, datetime.date(y, 1, 1)) for px, y in sorted(year_labels)]

    # ---------- 形态 C: 只有月份标签，没有任何年份标签 ----------
    # ⚠️ 2026-10-12 修复: 原实现在 year_labels 为空时，下面的 elif 分支
    #    `elif year_labels:` 同样为假，于是走到 `continue` —— 每个月标签都被跳过，
    #    pts 为空 -> axis 为空 -> make_px2date 返回 None -> 增长数据静默为 None。
    #    受影响的正是"建仓时间短、跨度不足一年"的仓库（如 morluto/rea，
    #    其轴标签只有 August/September/October），而这类仓库恰恰是新锐项目，
    #    丢掉它们的增长数据等于让榜单失效。
    #    对策: 用"距今天最近的月份标签"反推年份 —— 最后一个月份标签必然属于
    #    当前年或去年，据此把整条轴锚定到绝对年份上。
    day_only = [md for px, t in labels if (md := _month_day_of(t))]
    if not year_labels and (month_labels or day_only):
        cur_m = TODAY.month
        # ⚠️ 不能直接取 month_labels[-1]：纯"月+日"标签（如 "Aug 16"/"Sep 13"）
        #    的 month_labels 是空的，索引会抛 IndexError，被调用方吞掉后返回 []，
        #    表现和"轴解析失败"一模一样。改为从可用的月份信息里挑最后一个。
        _ms = [m for _, m in month_labels] + [md[0] for md in day_only if md[0]]
        last_m = _ms[-1] if _ms else cur_m
        # 最后一个标签若是未来月份，说明它属于去年（跨年回绕）
        base_year = TODAY.year if last_m <= cur_m else TODAY.year - 1
        # 带"日"的标签（"Oct 04" / "Sat 03"）精度到天，必须一并采用，
        # 否则这些点会被丢弃、曲线在近端出现空洞。
        day_labels = [(px, md) for px, t in labels
                      for md in [_month_day_of(t)] if md]
        merged = [(px, m, 1) for px, m in month_labels]
        for px, (mm, dd) in day_labels:
            merged.append((px, mm, dd))
        merged.sort(key=lambda r: r[0])
        pts = []
        y, prev_m = base_year, None
        for px, mm, dd in merged:
            m = mm if mm else prev_m          # "Sat 03" 无月份 -> 沿用上一个
            if m is None:
                continue
            if prev_m is not None and m < prev_m:
                y += 1                        # 月份回绕 => 进入下一年
            pts.append((px, datetime.date(y, m, min(dd, 28))))
            prev_m = m
        # 去重同一 px，保持 px 单调（make_px2date 依赖单调性）
        dedup = {}
        for px, d in pts:
            dedup[px] = d
        return sorted(dedup.items())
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
