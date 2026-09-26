#!/usr/bin/env python3
"""从 api.star-history.com 的 SVG 反解星标时间序列。

SVG 坐标:
  刻度文本用 transform="translate(X Y)" 定位
  plot 区域 x: 0..700, y: 0..423.333 (y 向下 = 星数越小)
"""
import re, urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 Chrome/120 Safari/537.36")
API = "https://api.star-history.com/svg"


def fetch_svg(repos, typ="Date"):
    url = f"{API}?repos={','.join(repos)}&type={typ}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def num_from_label(t):
    """星数刻度: '50K' -> 50000。年份/月份等纯数字标签返回 None。"""
    t = (t or "").strip().replace(",", "")
    if not t:
        return None
    mult = 1
    if t.endswith("K"):
        mult, t = 1_000, t[:-1]
    elif t.endswith("M"):
        mult, t = 1_000_000, t[:-1]
    else:
        # 不带单位的纯数字 = 年份/月份刻度，不是星数
        return None
    try:
        return float(t) * mult
    except ValueError:
        return None


def parse_texts(svg):
    """返回 [(tx, ty, text)] —— 用 transform=translate 定位。"""
    out = []
    for m in re.finditer(r'<text([^>]*)>([^<]*)</text>', svg):
        attrs, txt = m.group(1), m.group(2)
        tm = re.search(r'translate\(\s*([\d.\-]+)[ ,]+([\d.\-]+)', attrs)
        if not tm:
            continue
        out.append((float(tm.group(1)), float(tm.group(2)), txt))
    return out


def svg_path_to_points(d):
    """SVG path d -> [(x,y)]，处理 M/m L/l H/h V/v C/c Q/q Z。"""
    toks = re.findall(r'[MmLlHhVvCcQqAaSsTtZz]|-?\d*\.?\d+(?:e-?\d+)?', d)
    pts, i = [], 0
    cx = cy = sx = sy = 0.0
    cmd = None

    def nxt():
        nonlocal i
        v = float(toks[i]); i += 1
        return v

    def take(n):
        """取 n 个数字，中途遇到命令字母则停止（隐式重复时的保护）。"""
        nonlocal i
        vals = []
        while len(vals) < n and i < len(toks) and not re.match(r'[A-Za-z]', toks[i]):
            vals.append(float(toks[i])); i += 1
        return vals

    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
            if cmd in "Zz":
                cx, cy = sx, sy
                continue
        # 每个命令开始前检查是否还有足够参数，不足则退出
        if cmd and cmd not in "Zz" and i < len(toks) and re.match(r'[A-Za-z]', toks[i]):
            continue
        if cmd in "Mm":
            v = take(2)
            if len(v) < 2: break
            x, y = v
            if cmd == "m": x, y = cx + x, cy + y
            cx, cy = x, y; sx, sy = x, y; pts.append((cx, cy))
            cmd = "L" if cmd == "M" else "l"
        elif cmd in "Ll":
            v = take(2)
            if len(v) < 2: break
            x, y = v
            if cmd == "l": x, y = cx + x, cy + y
            cx, cy = x, y; pts.append((cx, cy))
        elif cmd in "Hh":
            v = take(1)
            if not v: break
            x = v[0]
            if cmd == "h": x = cx + x
            cx = x; pts.append((cx, cy))
        elif cmd in "Vv":
            v = take(1)
            if not v: break
            y = v[0]
            if cmd == "v": y = cy + y
            cy = y; pts.append((cx, cy))
        elif cmd in "Cc":
            v = take(6)
            if len(v) < 6: break
            x1, y1, x2, y2, x, y = v
            if cmd == "c":
                x1, y1 = cx + x1, cy + y1
                x2, y2 = cx + x2, cy + y2
                x, y = cx + x, cy + y
            pts.append((x, y)); cx, cy = x, y
        elif cmd in "Qq":
            v = take(4)
            if len(v) < 4: break
            x1, y1, x, y = v
            if cmd == "q":
                x1, y1 = cx + x1, cy + y1
                x, y = cx + x, cy + y
            pts.append((x, y)); cx, cy = x, y
        elif cmd in "Aa":
            # 椭圆弧: rx ry rot large-arc sweep x y  (7 参数, 终点取最后两个)
            v = take(7)
            if len(v) < 7: break
            x, y = v[5], v[6]
            if cmd == "a": x, y = cx + x, cy + y
            pts.append((x, y)); cx, cy = x, y
        else:
            i += 1
    return pts


def parse_star_history(repos, typ="Date"):
    svg = fetch_svg(repos, typ)
    texts = parse_texts(svg)

    # ---- y 轴: 星数刻度 ----
    yl = [(ty, num_from_label(t)) for (tx, ty, t) in texts if num_from_label(t) is not None]
    if len(yl) < 2:
        return {"error": "no y labels", "svg_len": len(svg)}
    yl.sort(key=lambda r: r[0])                 # 像素 y 升序
    (py1, v1), (py2, v2) = yl[0], yl[-1]        # py1 小 => 星数大
    def py2stars(py):
        return v1 + (py - py1) * (v2 - v1) / (py2 - py1)

    # ---- x 轴: 时间刻度 ----
    xl = sorted([(tx, t) for (tx, ty, t) in texts
                 if num_from_label(t) is None and t.strip() and tx > 0],
                key=lambda r: r[0])
    ymax_px = max(ty for (tx, ty, _) in texts if num_from_label(_) is not None) \
        if False else max(r[0] for r in yl)

    # ---- 曲线 ----
    paths = [p for p in re.findall(r'<path[^>]*\bd="([^"]+)"', svg) if len(p) > 150]
    series = []
    for p in paths:
        pts = svg_path_to_points(p)
        if len(pts) < 5:
            continue
        series.append([(x, py2stars(y)) for (x, y) in pts])

    return {"svg_len": len(svg), "y_axis": yl, "x_labels": xl,
            "series": series, "n_paths": len(paths)}


if __name__ == "__main__":
    r = parse_star_history(["torvalds/linux"])
    print("y_axis:", r["y_axis"])
    print("x_labels:", r["x_labels"])
    print("series:", len(r["series"]))
    s = r["series"][0]
    print("points:", len(s), "first:", s[0], "last:", s[-1])
    print("curve max stars:", round(max(v for _, v in s)))
