

def derive(stars, forks, open_i, closed_i, releases, watchers):
    """由原始计数派生出质量信号。返回 dict。"""
    fs = forks / stars if stars else 0.0
    tot_i = open_i + closed_i
    ir = open_i / tot_i if tot_i else None
    ws = watchers / stars if stars else 0.0
    return {
        "fork_star": round(fs, 4),
        "issue_ratio": round(ir, 3) if ir is not None else None,
        "watch_star": round(ws, 4),
        "releases": releases,
    }


def flags(d, stars, age_days, is_fork=False, is_archived=False):
    """产出风险标记列表（给人看的，不参与排序）。

    设计原则: 只标"需要人工留意"的，不标"好"的 —— 榜单里全是好项目，
    标优点等于没标；标疑点才有信息量。
    """
    out = []
    if is_archived:
        out.append("已归档")
    if is_fork:
        out.append("是 fork")

    fs = d.get("fork_star", 0)
    # 高星低 fork: 典型"收藏了但没用起来"
    if stars >= 5000 and fs < 0.03:
        out.append("高星低采用")

    ws = d.get("watch_star", 0)
    # ⚠️ watch/star 在本数据集里普遍极低(实测 linux 0.034、codex 0.005、laya 0.004),
    # 用 0.008 会命中几乎全部项目 -> 改成只标真正离群的极低值。
    if stars >= 5000 and ws < 0.002:
        out.append("关注比异常")

    ir = d.get("issue_ratio")
    if ir is not None and ir > 0.85 and (d.get("_tot_issues") or 0) >= 50:
        out.append("issue 积压")

    # 新仓库无 release: 尚未交付可用版本
    if age_days <= 90 and d.get("releases", 0) == 0:
        out.append("新仓无发版")
    return out


def score(d, stars, age_days, contributors=0, is_fork=False, is_archived=False):
    """0~100 信源质量分。用于给榜单加一列，不替代原排序。

    权重依据（都是本项目实测出来的判据，不是拍脑袋）:
      fork/star 采用率  35%  —— 最能区分"真在用"和"只是点星"
      贡献者数          25%  —— 单人项目再热也脆弱
      issue 处理        20%  —— 有维护响应才叫活项目
      发版              10%  —— 有 release 说明交付过
      watcher/star      10%  —— 订阅者比 star 难刷
    """
    if is_archived:
        return 0
    if is_fork:
        return 0

    # 采用率: 0.03 以下给 0 分, 0.25 以上给满分, 中间线性
    fs = d.get("fork_star", 0)
    s_fork = max(0.0, min(1.0, (fs - 0.03) / (0.25 - 0.03)))

    # 贡献者: 1 人 0 分, 30 人满分（对数尺度，避免大项目碾压）
    import math
    s_contrib = max(0.0, min(1.0, math.log(max(contributors, 1)) / math.log(30)))

    # issue 处理: 积压率越低越好; 无 issue 数据给中性 0.5
    ir = d.get("issue_ratio")
    s_issue = 0.5 if ir is None else max(0.0, min(1.0, 1.0 - ir))

    # 发版: 有 >=3 个 release 满分
    s_rel = min(1.0, d.get("releases", 0) / 3.0)

    # watcher: 0.01 以下 0 分, 0.05 以上满分
    ws = d.get("watch_star", 0)
    s_watch = max(0.0, min(1.0, (ws - 0.01) / (0.05 - 0.01)))

    total = (s_fork * 0.35 + s_contrib * 0.25 + s_issue * 0.20 +
             s_rel * 0.10 + s_watch * 0.10)
    return round(total * 100, 1)


def grade(sc):
    """把分数转成 A/B/C/D 等级，便于一眼扫。"""
    if sc >= 70:
        return "A"
    if sc >= 50:
        return "B"
    if sc >= 30:
        return "C"
    return "D"