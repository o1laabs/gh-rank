#!/usr/bin/env python3
"""把 data.json 渲染成可交互的单页 HTML（数据内联，无 fetch 依赖）"""
import json, os, sys, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(OUT, "data.json")))
cats = data["cats"]
stamp = data["stamp"]

# 「全部」汇总池：跨分类去重，每行带 cats 标签，放在最前并作为默认视图
sys.path.insert(0, OUT)
import report as _rep
_all = _rep.build_all(cats)
cats = [_all] + [c for c in cats if c.get("id") != "ALL"]

# 只保留渲染需要的字段，减小体积
slim = []
for c in cats:
    if not c:
        continue
    slim.append({
        "id": c["id"], "en": c["en"], "cn": c["cn"],
        "n": c["n_repos"], "nm": c["n_meta"],
        "A": c["A"], "B": c["B"], "C": c["C"], "D": c["D"], "E": c.get("E", []),
        "all": c.get("id") == "ALL",
        "other": c.get("id") == "OTHER",
        "nf": c.get("n_fresh", 0),
    })

payload = json.dumps({"stamp": stamp, "cats": slim}, ensure_ascii=False)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GitHub 热度排行榜</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --bg:#0d1117; --panel:#161b22; --panel2:#1c2128; --line:#30363d;
  --fg:#e6edf3; --dim:#8b949e; --accent:#58a6ff; --green:#3fb950;
  --orange:#d29922; --purple:#bc8cff; --txt2:#c9d1d9; --txt3:#6e7681; --pink:#ff5c8a;
}
body{background:var(--bg);color:var(--fg);font:14px/1.5 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
  padding:0 0 40px;-webkit-text-size-adjust:100%}
header{padding:20px 16px 14px;border-bottom:1px solid var(--line);position:sticky;top:0;
  background:rgba(13,17,23,.96);backdrop-filter:blur(8px);z-index:20}
h1{font-size:19px;font-weight:600;letter-spacing:-.2px}
h1 .gh{color:var(--dim);font-weight:400}
.sub{color:var(--dim);font-size:12px;margin-top:5px}
.legend{display:flex;gap:6px;margin-top:12px;overflow-x:auto;padding-bottom:2px}
.lg{flex:0 0 auto;font-size:11.5px;padding:4px 9px;border-radius:20px;border:1px solid var(--line);
  color:var(--dim);white-space:nowrap}
.lg b{color:var(--fg);font-weight:600}
.tabs{display:flex;gap:6px;margin-top:12px;overflow-x:auto;padding-bottom:2px}
.tab{flex:0 0 auto;font-size:12.5px;padding:6px 12px;border-radius:8px;border:1px solid var(--line);
  background:var(--panel);color:var(--dim);cursor:pointer;white-space:nowrap;transition:.12s}
.tab:hover{border-color:#4b5563;color:var(--fg)}
.tab.on{background:var(--accent);border-color:var(--accent);color:#0d1117;font-weight:600}
main{padding:16px}
.cat{display:none}.cat.on{display:block}
.cathead{display:flex;align-items:baseline;gap:10px;margin:4px 0 14px;flex-wrap:wrap}
.cathead h2{font-size:16.5px;font-weight:600}
.cathead .meta{font-size:11.5px;color:var(--dim)}
.modes{display:flex;gap:5px;margin-bottom:14px;overflow-x:auto;padding-bottom:2px}
.md{flex:0 0 auto;font-size:12px;padding:5px 11px;border-radius:7px;border:1px solid var(--line);
  background:var(--panel);color:var(--dim);cursor:pointer;white-space:nowrap}
.md.on{background:var(--panel2);color:var(--fg);border-color:#4b5563;font-weight:600}
.md .k{font-weight:700;margin-right:4px}
.md[data-k=D].on .k{color:var(--purple)}
.md[data-k=B].on .k{color:var(--green)}
.md[data-k=C].on .k{color:var(--orange)}
.md[data-k=A].on .k{color:var(--accent)}
.note{font-size:12px;color:var(--dim);padding:10px 12px;background:var(--panel);
  border:1px solid var(--line);border-radius:8px;margin-bottom:12px}
.list{display:flex;flex-direction:column;gap:8px}
.item{display:flex;gap:11px;padding:11px 12px;background:var(--panel);border:1px solid var(--line);
  border-radius:10px;align-items:flex-start}
.item:hover{border-color:#4b5563}
.rk{flex:0 0 26px;font-size:15px;font-weight:700;color:var(--dim);text-align:right;
  font-variant-numeric:tabular-nums;line-height:1.35}
.item:nth-child(1) .rk{color:#ffd33d}.item:nth-child(2) .rk{color:#c9d1d9}
.item:nth-child(3) .rk{color:#d29922}
.body{flex:1;min-width:0}
.nm{font-weight:600;font-size:14px;color:var(--accent);word-break:break-all;
  text-decoration:none;display:inline-block}
.nm:hover{text-decoration:underline}
.mt{font-size:12.5px;margin-top:4px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.v{font-weight:700;font-variant-numeric:tabular-nums}
.v.A{color:var(--accent)}.v.B{color:var(--green)}
.v.C{color:var(--orange)}.v.D{color:var(--purple)}
.v.E{color:var(--pink)}
.mst{display:block;font-size:10.5px;color:var(--txt3);margin-top:2px;white-space:nowrap}
.mst.hot{color:var(--pink);font-weight:600}
.mst.warn{color:#f0b429}
.tab.alltab{background:linear-gradient(135deg,#1f6feb33,#8957e533);border-color:#1f6feb66;font-weight:600}
.chip.catag{background:#8957e526;color:#d2a8ff;border:1px solid #8957e54d}
.chip.q{font-weight:600;border:1px solid transparent}
.chip.qA{background:#2ea04326;color:#3fb950;border-color:#2ea0434d}
.chip.qB{background:#1f6feb26;color:#58a6ff;border-color:#1f6feb4d}
.chip.qC{background:#d2992226;color:#d29922;border-color:#d299224d}
.chip.qD{background:#f8514926;color:#f85149;border-color:#f851494d}
.chip.qwarn{background:#f8514926;color:#ff7b72;border-color:#f851494d}
.chip{font-size:11px;padding:1.5px 7px;border-radius:20px;background:var(--panel2);
  border:1px solid var(--line);color:var(--dim)}
.ds{font-size:12px;color:var(--dim);margin-top:5px;line-height:1.45;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.empty{color:var(--dim);font-size:13px;padding:14px;text-align:center;
  background:var(--panel);border:1px dashed var(--line);border-radius:10px}
footer{padding:20px 16px;color:var(--dim);font-size:11.5px;text-align:center;line-height:1.7}
.caveat{max-width:1080px;margin:14px auto 0;padding:0 14px;font-size:12.5px}
.caveat summary{cursor:pointer;color:#f0b429;font-weight:600;padding:10px 12px;background:#1a1408;border:1px solid #3a2f10;border-radius:10px;list-style:none}
.caveat summary::-webkit-details-marker{display:none}
.caveat ol{margin:10px 0 0;padding:12px 12px 12px 30px;background:var(--card);border:1px solid var(--bd);border-radius:10px;line-height:1.75;color:var(--txt2)}
.caveat li{margin-bottom:9px}
.caveat li:last-child{margin-bottom:0}
.caveat code{background:#000;padding:1px 5px;border-radius:4px;color:#7ee787;font-size:11.5px}
.caveat b{color:var(--txt)}
</style>
</head>
<body>
<header>
  <h1>GitHub 热度排行榜 <span class="gh">/ ranking</span></h1>
  <div class="sub" id="stamp"></div>
  <div class="legend">
    <div class="lg"><b>D 新秀</b> 建仓&lt;12月·日均涨星 ⭐默认</div>
    <div class="lg"><b>E 爆发</b> 7天新增÷总★</div>
    <div class="lg"><b>B 增长</b> 近30天新增★</div>
    <div class="lg"><b>C 活跃</b> commit/PR/贡献者</div>
    <div class="lg"><b>A 累计</b> 总星数</div>
  </div>
  <div class="tabs" id="tabs"></div>
</header>
<details class="caveat">
  <summary>⚠️ 用这份榜单前必须知道的四件事</summary>
  <ol>
    <li><b>B 榜是逆向解析的，不是官方数据。</b>GitHub 官方 API 不提供星标时间序列
      （<code>stargazers</code> 端点与 GraphQL <code>stargazers</code> 均已受限，实测返回 0），
      所以「近 30 天新增」是从 star-history.com 渲染出的 SVG 里<b>反解坐标</b>得到。
      已用 6 个仓库的 <code>created_at</code> 交叉验证：曲线起点与建仓日逐日吻合、终点与今日吻合、
      总星数误差 &lt;0.15%。<b>它是曲线插值，看趋势可以，别当审计数字。</b><br>
      <b>⚠️ 关于 E 榜（近 7 天）的一个实测发现：</b>直接按「7 天新增星数」排序是<b>无效的</b>——
      实测 189 个仓库的 <code>7d/30d</code> 比值中位 0.179、标准差仅 0.045，分布极窄，
      导致 <b>12/12 个分类的 7 天 top10 与 30 天 top10 完全相同</b>。
      故 E 榜改用<b>爆发度</b> <code>7天新增 ÷ 7天前总星数</code> 排序
      （σ/中位 = 2.30，区分度约为「升温倍数」口径的 10 倍）。
      <b>代价是：它奖励小基数项目</b>——总星数 1,684 的 <code>langchain-ai/langmem</code>
      会排在 65,960 星的 <code>mem0ai/mem0</code> 前面。这正是设计意图（找冒头的新东西），
      但<b>不能据此认为前者比后者更重要</b>。门槛：总星数 ≥800 且 7 天新增 ≥15，滤掉小样本噪音。</li>
    <li><b>C 榜已剔除 bot PR。</b>实测头部项目（如 openai/codex）近 30 天 100 个 PR
      <b>全部来自 bot</b>，人类 PR 为 0 —— 只数 PR 总数会把自动化流水线误判成「社区活跃」。
      表内 <code>bot n/m</code> 为被剔除比例。PR 数受 <code>first:100</code> 上限约束，
      满 100 且窗口未结束的标 <code>⚠截断</code>，<b>真实值只会更高，不可当精确值比较</b>。</li>
    <li><b>D 榜与 A/B/C 榜数据源不同，不可横向比较。</b>A/B/C 候选池来自 OSSInsight 的 138 个分类清单，
      那些清单是<b>人工策展的成熟项目</b>（实测中位年龄 900~2000 天，1 年内新仓基本为 0）——
      若只从该池筛「建仓 &lt;12 月」，<b>12 个分类里 11 个会是空的</b>。
      故 D 榜改用 GitHub Search 独立发现新仓库。
      <b>D 榜回答「这个领域最近冒出了什么」，A/B/C 回答「这个领域的老牌选手谁更强」。</b><br>
      <b>⚠️ D 榜已修正过一次：</b>原实现是「按总星数排 + 年龄过滤」，实测 <b>D 榜与 A 榜顶部完全重合</b>
      （池子里 46% 的仓库本就 &lt;1 年，过滤几乎不生效），且<b>14 个 tab 里有 11 个的 D 榜是空的</b>
      （成熟分类清单里 1 年内新仓数为 0）。现改为按 <code>日均涨星 = ★÷年龄</code> 排序，
      并把 GitHub Search 发现的新仓池并入候选，<b>现在每个 tab 的五个口径都能给出不同的榜首</b>。</li>
    <li><b>「质量」列 ≠ 星数，它衡量的是「有没有人真在用」。</b>
      fork/★(35%) + 贡献者(25%) + issue 关闭率(20%) + 发版数(10%) + 关注比(10%)。
      <b>星数可以刷，fork 和 issue 很难刷</b>。标 <code>⚠</code> 的是可疑信号
      （如 <code>高星低采用</code>＝★ 很高但 fork/★ 极低）。<br>
      <b>「其他（未归类）」这个 tab 是刻意加的：</b>实测抽样 200 个全站新热仓库，
      <b>约 2/3 归不进原来那 12 个分类</b>。这正是 <code>NandhaKishorM/laya</code>
      （23,889★，建仓 7 天）此前完全不可见的原因 —— 它不属于任何已有分类。
      该 tab 用宽口径全站扫描发现新仓，再按 topic 反推归类，归不进去的落在这里，
      <b>用来暴露分类体系自己缺了什么</b>。</li>
  </ol>
</details>
<main id="main"></main>
<footer>
  数据源 · GitHub GraphQL / OSSInsight 分类 / api.star-history.com<br>
  生成时间 <span id="stamp2"></span> ｜ B 榜由 star-history SVG 曲线反解差分得到
</footer>
<script>
const DATA = __PAYLOAD__;
const MODES = [
  {k:'D', name:'新秀榜',  desc:'建仓 <12 个月，按「日均涨星 = ★÷年龄」排序 —— 看谁蹿得最快（不是看谁星多，那是 A 榜）'},
  {k:'E', name:'近 7 天爆发榜', desc:'爆发度 = 7天新增 ÷ 7天前总星数。⚠️ 按「7天新增量」直接排会得到与 30 天榜完全相同的结果（实测 12/12 分类重合），故改用比值口径 —— 这样总星数小的新项目也能浮上来'},
  {k:'B', name:'近 30 天增长', desc:'近 30 天新增星数 —— 看当下真实热度'},
  {k:'C', name:'综合活跃', desc:'近 30 天 commit×1 + PR×3 + 贡献者×2 + release×5（已剔除 bot PR）'},
  {k:'A', name:'累计星数', desc:'历史总星数 —— 看格局'}
];
document.getElementById('stamp').textContent = '生成时间 ' + DATA.stamp + ' ｜ ' + DATA.cats.length + ' 个分类';
document.getElementById('stamp2').textContent = DATA.stamp;
let curCat = 0, curMode = 'D';

function num(n){ return (n==null) ? 'n/a' : n.toLocaleString(); }

function renderTabs(){
  const t = document.getElementById('tabs');
  t.innerHTML = DATA.cats.map((c,i)=>
    `<div class="tab${i===curCat?' on':''}${c.all?' alltab':''}" data-i="${i}">${c.cn}</div>`).join('');
  t.querySelectorAll('.tab').forEach(el=>el.onclick=()=>{
    curCat = +el.dataset.i; renderTabs(); renderCat();
  });
}

function metricHtml(r, k){
  if(k==='A') return `<span class="v A">${num(r.stars)}★</span>`;
  if(k==='B') return `<span class="v B">+${num(r.delta)}★</span>`;
  if(k==='E'){
    let s = `<span class="v E">+${num(r.delta7)}★</span>`;
    if(r.burst!=null){
      const hot = r.burst >= 0.01;
      s += `<span class="mst${hot?' hot':''}">爆发 ${(r.burst*100).toFixed(2)}%${hot?' ⚡':''}</span>`;
    }
    s += `<span class="mst">总 ${num(r.stars)}★</span>`;
    return s;
  }
  if(k==='C'){
    let s = `<span class="v C">${r.commits}c · ${r.prs}pr · ${r.authors}a</span>`;
    if(r.prs_bot) s += `<span class="mst">bot ${r.prs_bot}</span>`;
    if(r.prs_trunc) s += `<span class="mst warn">⚠截断</span>`;
    return s;
  }
  return `<span class="v D">${num(r.stars)}★</span>`;
}

function renderCat(){
  const c = DATA.cats[curCat];
  const m = MODES.find(x=>x.k===curMode);
  const rows = c[curMode] || [];
  const html = `
    <div class="cathead">
      <h2>${c.cn}</h2>
      <span class="meta">${c.all
        ? `${c.n} 个唯一仓库（跨分类去重）+ ${c.nf} 个新仓 · 每行标注所属分类`
        : `${c.en} · 分类 ${c.n} 个仓库 / 取到 ${c.nm}`}</span>
    </div>
    <div class="modes">
      ${MODES.map(x=>`<div class="md${x.k===curMode?' on':''}" data-k="${x.k}">
        <span class="k">${x.k}</span>${x.name}</div>`).join('')}
    </div>
    <div class="note"><b>${m.k} ${m.name}</b> — ${m.desc}</div>
    ${ rows.length ? `<div class="list">` + rows.map((r,i)=>`
      <div class="item">
        <div class="rk">${i+1}</div>
        <div class="body">
          <a class="nm" href="https://github.com/${r.repo}" target="_blank" rel="noopener">${r.repo}</a>
          <div class="mt">
            ${metricHtml(r,curMode)}
            ${c.all&&r.cats?`<span class="chip catag">${r.cats.join(' · ')}</span>`:''}
            ${r.qgrade?`<span class="chip q q${r.qgrade}" title="信源质量 ${r.qscore}/100（fork/★ 35% + 贡献者 25% + issue关闭率 20% + 发版 10% + 关注比 10%）">${r.qgrade} ${r.qscore}</span>`:''}
            ${(r.qflags&&r.qflags.length)?`<span class="chip qwarn" title="可疑信号">⚠${r.qflags.join('/')}</span>`:''}
            <span class="chip">${r.lang||'-'}</span>
            <span class="chip">push ${r.pushed}</span>
            ${curMode==='D'?`<span class="chip">${r.age_days}天</span>`:''}
            ${curMode==='A'?`<span class="chip">${num(r.forks)} fork</span>`:''}
          </div>
          ${r.desc?`<div class="ds">${r.desc.replace(/</g,'&lt;')}</div>`:''}
        </div>
      </div>`).join('') + `</div>`
      : `<div class="empty">${curMode==='D'?'本分类没有建仓 12 个月内的仓库':'暂无数据'}</div>` }
  `;
  const main = document.getElementById('main');
  main.innerHTML = html;
  main.querySelectorAll('.md').forEach(el=>el.onclick=()=>{
    curMode = el.dataset.k; renderCat();
  });
}

renderTabs(); renderCat();
</script>
</body>
</html>
"""

html = HTML.replace("__PAYLOAD__", payload)
p = os.path.join(OUT, "index.html")
with open(p, "w") as f:
    f.write(html)
print(f"-> {p} ({len(html):,} chars, {os.path.getsize(p):,} bytes)")
