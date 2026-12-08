# -*- coding: utf-8 -*-
"""Builds the Next-10 Gwalior shoot plan: an HTML page + assets/ (key frames as files, lazy-loaded)."""
import json, os, html, sys, shutil
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan_data2 import CONCEPTS, BACKUPS, NEEDS, SETTINGS, SCHEDULE, WEATHER_RULE, ORDER, LOCATIONS

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else ROOT
OUTNAME = sys.argv[2] if len(sys.argv) > 2 else "index.html"
ASSETS = os.path.join(OUTDIR, "assets"); os.makedirs(ASSETS, exist_ok=True)
top = json.load(open(os.path.join(HERE, "short120.json"), encoding="utf-8"))
refmap = json.load(open(os.path.join(HERE, "refmap.json"), encoding="utf-8"))
sun = json.load(open(os.path.join(HERE, "sun.json")))
E = html.escape


def save(img, name, w, q=80):
    h = int(img.shape[0] * w / img.shape[1])
    cv2.imwrite(os.path.join(ASSETS, name), cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, q])
    return "assets/" + name


def frames_at(i, times):
    cap = cv2.VideoCapture(top[i]["file"]); fps = cap.get(5) or 30; out = []
    for t in times:
        cap.set(1, int(t * fps)); ok, f = cap.read()
        if ok: out.append((t, f))
    return out


def ana(i):
    return json.load(open(os.path.join(HERE, "ana", f"{i}.json"), encoding="utf-8"))


def board(i, k=9):
    a = ana(i); d = a["dur"]
    if a["n_shots"] <= 3 or i == 70:
        return [(f"{t:.1f}s", f) for t, f in frames_at(i, list(np.linspace(0.3, d - 0.4, k)))]
    sh = [x for x in a["shots"] if x["dur"] >= 0.2]; res = []
    for p in np.unique(np.linspace(0, len(sh) - 1, min(k, len(sh))).astype(int)):
        s = sh[p]; fr = frames_at(i, [(s["t0"] + s["t1"]) / 2])
        if fr: res.append((f"{s['t0']:.1f}s · {s['dur']:.1f}s", fr[0][1]))
    return res


def fmt(n):
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.0f}K"


def stats(i):
    r = top[i]; a = ana(i); bpm = a["audio"].get("bpm")
    return f"{fmt(r['likes'])} likes" + (f" · {fmt(r['plays'])} plays" if r["plays"] else "") + f" · {r['dur']:.1f}s · {a['n_shots']} shots" + (f" · ≈{bpm:.0f} BPM" if bpm else "")


def refcard(i, small=False):
    r = top[i]; rel = refmap[str(i)].replace("\\", "/")
    poster = save(frames_at(i, [r["dur"] * 0.45])[0][1], f"poster_{i}.jpg", 360 if not small else 240)
    url = r.get("url") or ""
    return f"""<div class="ref{' small' if small else ''}"><div class="vwrap"><video src="{E(rel)}" poster="{poster}" controls muted loop playsinline preload="none" data-url="{E(url)}"></video></div>
<div class="rmeta"><b>@{E(r['who'])}</b><span>{E(stats(i))}</span><span class="links"><a href="{E(rel)}" target="_blank">local file</a> · <a href="{E(url)}" target="_blank" rel="noopener">on Instagram ↗</a></span></div></div>"""


CSS = r"""
:root{--bg:#0d0d0f;--pan:#16161a;--pan2:#1d1d23;--pan3:#25252d;--ink:#ece9e4;--mut:#9f9a92;--acc:#e3a457;--acc2:#7fb6d9;--ok:#8fc98a;--line:#2a2a32;--bar:56px}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:calc(var(--bar) + 14px)}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 "Segoe UI",system-ui,-apple-system,sans-serif}
a{color:var(--acc2)}code{background:var(--pan3);padding:1px 5px;border-radius:4px;font-size:13px}
/* top bar */
.bar{position:sticky;top:0;z-index:50;height:var(--bar);display:flex;align-items:center;gap:14px;padding:0 18px;background:rgba(13,13,15,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.brand{font:800 16px Georgia,serif;white-space:nowrap;color:var(--ink);text-decoration:none}.brand em{color:var(--acc);font-style:normal}
.chips{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;flex:1;min-width:0}.chips::-webkit-scrollbar{display:none}
.chip{flex:0 0 auto;min-width:32px;height:32px;padding:0 10px;display:flex;align-items:center;justify-content:center;border-radius:16px;background:var(--pan2);border:1px solid var(--line);color:var(--ink);text-decoration:none;font:600 13px "Segoe UI";position:relative}
.chip:hover{border-color:var(--acc)}.chip.on{background:var(--acc);color:#111;border-color:var(--acc)}
.chip.done:after{content:"";position:absolute;right:-1px;top:-1px;width:8px;height:8px;border-radius:50%;background:var(--ok)}
.chip.sec{font-weight:500;color:var(--mut)}.chip.sec.on{color:#111}
.sep{width:1px;height:22px;background:var(--line);flex:0 0 auto}
.prog{white-space:nowrap;font-size:12.5px;color:var(--mut)}.prog b{color:var(--ok)}
.kbd{border:1px solid var(--line);border-radius:6px;padding:3px 8px;font-size:12px;color:var(--mut);background:var(--pan2);cursor:pointer}
main{max-width:1200px;margin:0 auto;padding:28px 22px 140px}
h1{font:800 44px/1.05 Georgia,serif;margin:6px 0 8px;letter-spacing:-.5px}h1 em{color:var(--acc);font-style:normal}
h2{font:700 27px/1.2 Georgia,serif;margin:0 0 14px}
h3{font:700 12.5px/1.3 "Segoe UI";text-transform:uppercase;letter-spacing:1.3px;color:var(--acc);margin:22px 0 8px}
.block{margin-top:56px;padding-top:20px;border-top:1px solid var(--line)}
p{margin:6px 0}.mut{color:var(--mut)}.lede{font-size:17.5px;color:#d8d3cb;max-width:860px}
.batchh{display:flex;align-items:baseline;gap:12px;margin:44px 0 6px}.batchh h2{margin:0}.batchh span{color:var(--mut);font-size:13.5px}.bsub{font:700 12px 'Segoe UI';letter-spacing:1.3px;text-transform:uppercase;color:var(--acc2);margin:18px 0 8px}.hook{background:var(--pan3);border-radius:8px;padding:9px 13px;margin:12px 0 0;font-size:14px}.hook b{color:var(--acc);margin-right:6px}.locs td.id{white-space:normal;width:38%}.chip.b2{border-style:dashed}.kpis{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}.kpi{flex:1 1 150px}.kpi{background:var(--pan);border:1px solid var(--line);border-radius:10px;padding:9px 14px}
.kpi b{display:block;font:800 22px Georgia,serif;color:var(--acc)}.kpi span{color:var(--mut);font-size:12.5px}
.howto{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--mut);margin:8px 0 0}.howto span b{color:var(--ink)}
/* board of boards */
.boards{display:flex;flex-direction:column;gap:10px}
.brow{display:grid;grid-template-columns:230px 1fr auto;gap:14px;align-items:center;background:var(--pan);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.brow:hover{border-color:#3a3a44}.brow>*,.two>*,.cols>*,.grid2>*,.bt>div{min-width:0}.bigboard,.panel,.day,details{min-width:0;overflow-x:auto}main{overflow-x:clip}
.bt{display:flex;gap:10px;align-items:center;min-width:0}.bt b{font-size:14.5px;line-height:1.25}.bt small{display:block;color:var(--mut);font-size:12px;margin-top:2px}
.strip{display:flex;gap:5px;overflow-x:auto;scrollbar-width:thin;padding:2px 0}
.strip button{flex:0 0 auto;padding:0;border:0;background:none;cursor:zoom-in;border-radius:6px;overflow:hidden;position:relative}
.strip img{height:118px;width:auto;display:block;border-radius:6px;transition:transform .15s}.strip button:hover img{transform:scale(1.04)}
.strip figcaption{position:absolute;left:0;right:0;bottom:0;font-size:10px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.75));padding:8px 4px 2px;text-align:center}
.go{white-space:nowrap;text-decoration:none;font-weight:600;font-size:13px;padding:7px 12px;border-radius:8px;background:var(--pan3);color:var(--ink)}.go:hover{background:var(--acc);color:#111}
.num{display:inline-flex;align-items:center;justify-content:center;min-width:26px;height:26px;background:var(--acc);color:#111;font:800 13px "Segoe UI";border-radius:7px;flex:0 0 auto}
.pbar{height:4px;background:var(--pan3);border-radius:2px;overflow:hidden;margin-top:6px}.pbar i{display:block;height:100%;background:var(--ok);width:0;transition:width .2s}
/* concept */
section.concept{background:var(--pan);border:1px solid var(--line);border-radius:16px;padding:24px 26px;margin:28px 0}
.chead{display:flex;gap:14px;align-items:flex-start;justify-content:space-between;flex-wrap:wrap}
.chead h2{margin:0;font-size:29px;display:flex;gap:12px;align-items:center}.tag{color:var(--acc2);font-size:13.5px;margin-top:4px}
.nav2{display:flex;gap:6px}.nav2 a{font-size:13px;text-decoration:none;padding:6px 10px;border-radius:8px;background:var(--pan3);color:var(--ink)}.nav2 a:hover{background:var(--acc);color:#111}
.facts{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:14px 0}.facts div{background:var(--pan2);border-radius:8px;padding:8px 11px;font-size:13px}.facts b{display:block;color:var(--mut);font-size:10.5px;text-transform:uppercase;letter-spacing:1px}
.bigboard{background:var(--pan2);border-radius:12px;padding:10px 12px;margin:8px 0 4px}.bigboard .strip img{height:190px}
.bigboard .bh{display:flex;justify-content:space-between;align-items:center;font-size:12.5px;color:var(--mut);margin-bottom:6px}
.two{display:grid;grid-template-columns:270px 1fr;gap:22px;align-items:start;margin-top:14px}
.ref{background:var(--pan2);border-radius:10px;overflow:hidden}.vwrap{background:#000}.ref video{width:100%;display:block;max-height:440px;background:#000}
.rmeta{padding:8px 10px;font-size:12.5px;display:flex;flex-direction:column;gap:2px}.rmeta span{color:var(--mut)}.rmeta .links{color:var(--mut)}
.igpost{display:block;position:relative;text-decoration:none}.igpost img{width:100%;display:block;max-height:440px;object-fit:cover}
.igpost span{position:absolute;left:50%;bottom:12px;transform:translateX(-50%);white-space:nowrap;background:rgba(0,0,0,.72);color:#fff;font-size:12.5px;font-weight:600;padding:6px 11px;border-radius:16px}.igpost:hover span{background:var(--acc);color:#111}
.ref.small{width:180px;flex:0 0 auto}.ref.small video{max-height:280px}
.why{background:#221c14;border-left:3px solid var(--acc);padding:10px 14px;border-radius:6px;margin:0 0 10px}
ul{margin:6px 0;padding-left:20px}li{margin:3px 0}
details{background:var(--pan2);border-radius:10px;margin:10px 0;border:1px solid transparent}details[open]{border-color:var(--line)}
summary{cursor:pointer;list-style:none;padding:11px 14px;font:700 12.5px "Segoe UI";text-transform:uppercase;letter-spacing:1.3px;color:var(--acc);display:flex;justify-content:space-between;align-items:center}
summary::-webkit-details-marker{display:none}summary:after{content:"＋";color:var(--mut)}details[open] summary:after{content:"－"}
details>.in{padding:0 14px 14px}
.supports{display:flex;gap:10px;flex-wrap:wrap}
table{width:100%;border-collapse:collapse;font-size:13.5px}th{text-align:left;color:var(--mut);font-weight:600;font-size:11.5px;text-transform:uppercase;letter-spacing:.6px;background:var(--pan3)}
th,td{padding:8px 9px;border-bottom:1px solid var(--line);vertical-align:top}td.id{font-weight:700;color:var(--acc);white-space:nowrap}
tr.shot{cursor:pointer}tr.shot:hover td{background:#22222a}tr.shot td.ck{width:30px}
.box{width:18px;height:18px;border:2px solid #555;border-radius:5px;display:inline-block;vertical-align:middle;position:relative}
.done .box,li.done:before{background:var(--ok);border-color:var(--ok)}.done .box:after{content:"✓";position:absolute;left:2px;top:-3px;color:#111;font-weight:800;font-size:13px}
tr.shot.done td:not(.ck){color:#6f6b66;text-decoration:line-through;text-decoration-color:#55524e}
.shotlist-h{display:flex;justify-content:space-between;align-items:center}.shotlist-h span{font-size:12.5px;color:var(--mut)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:12px}
ul.chk{list-style:none;padding-left:0}ul.chk li{cursor:pointer;padding:4px 0 4px 28px;position:relative;border-radius:6px}ul.chk li:hover{background:#22222a}
ul.chk li:before{content:"";position:absolute;left:4px;top:7px;width:14px;height:14px;border:2px solid #555;border-radius:4px}
ul.chk li.done{color:#6f6b66;text-decoration:line-through}ul.chk li.done:after{content:"✓";position:absolute;left:7px;top:3px;color:#111;font-weight:800;font-size:12px}
.risk{color:#f0b9a6;font-size:13.5px;margin-top:10px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.panel{background:var(--pan);border:1px solid var(--line);border-radius:12px;padding:14px 18px}.panel h3{margin-top:2px}
.day{background:var(--pan);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
.vlink{display:inline-block;background:var(--pan3);border-radius:5px;padding:0 6px;margin:1px 2px;font-size:12px;text-decoration:none;color:var(--acc)}
.note{background:#14202a;border-left:3px solid var(--acc2);padding:10px 14px;border-radius:6px;margin-bottom:10px}
.backs{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.back{display:flex;gap:12px;background:var(--pan);border:1px solid var(--line);border-radius:12px;padding:10px}
.back .ref.small{width:130px}.back .ref.small video{max-height:200px}.back p{font-size:13px}
footer{color:var(--mut);font-size:12.5px;margin-top:60px}
.top{position:fixed;right:18px;bottom:18px;z-index:40;width:42px;height:42px;border-radius:50%;background:var(--acc);color:#111;display:flex;align-items:center;justify-content:center;text-decoration:none;font-weight:800;box-shadow:0 4px 18px rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .2s}.top.show{opacity:1;pointer-events:auto}
/* lightbox */
.lb{position:fixed;inset:0;z-index:100;background:rgba(5,5,7,.97);display:none;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:20px}.lb.open{display:flex}
.lb img.big{max-height:74vh;max-width:100%;object-fit:contain;border-radius:10px;box-shadow:0 10px 50px rgba(0,0,0,.6)}
.lb .cap{color:var(--ink);font-size:14px;text-align:center}.lb .cap small{display:block;color:var(--mut)}
.lb button{background:var(--pan3);color:var(--ink);border:0;border-radius:50%;width:46px;height:46px;font-size:22px;cursor:pointer;position:absolute;top:50%;transform:translateY(-50%)}
.lb .prev{left:18px}.lb .next{right:18px}.lb .x{top:18px;right:18px;transform:none}.lb button:hover{background:var(--acc);color:#111}
.lb .thumbs{display:flex;gap:4px;max-width:92vw;overflow-x:auto}.lb .thumbs img{height:54px;border-radius:4px;opacity:.45;cursor:pointer;box-shadow:none}.lb .thumbs img.on{opacity:1;outline:2px solid var(--acc)}
.help{position:fixed;inset:0;z-index:101;background:rgba(5,5,7,.8);display:none;align-items:center;justify-content:center}.help.open{display:flex}
.help div{background:var(--pan);border:1px solid var(--line);border-radius:14px;padding:20px 26px;font-size:14px;line-height:2}.help kbd{background:var(--pan3);border-radius:5px;padding:2px 8px;margin-right:8px;font-family:inherit}
@media(max-width:960px){.lb button.prev,.lb button.next{top:auto;bottom:90px;transform:none}.lb{padding:60px 12px 20px}.brand{font-size:14px}main{padding:20px 14px 120px}.chead .nav2{width:100%}.facts{grid-template-columns:1fr 1fr}.two,.cols,.grid2{grid-template-columns:1fr}.brow{grid-template-columns:1fr}.backs{grid-template-columns:1fr}
 .bigboard .strip img{height:150px}h1{font-size:32px}.prog,.kbd{display:none}section.concept{padding:18px 14px}
 table.shots thead{display:none}table.shots tr{display:grid;grid-template-columns:30px 40px 1fr;padding:8px 0;border-bottom:1px solid var(--line)}table.shots td{border:0;padding:2px 6px}
 table.shots td.d{grid-column:3}table.shots td.w{grid-column:3;color:var(--mut);font-size:12.5px}table.shots td.x{grid-column:3;font-size:12px;color:var(--mut)}}
@media print{.bar,.top,.lb,video{display:none}details{display:block}body{background:#fff;color:#000}section.concept{break-inside:avoid-page}}
"""

JS = r"""
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const KEY='gwalior-next10-v1';let st={};try{st=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const saveSt=()=>localStorage.setItem(KEY,JSON.stringify(st));
function paint(){
  $$('[data-ck]').forEach(el=>el.classList.toggle('done',!!st[el.dataset.ck]));
  let all=0,dn=0;
  $$('section.concept').forEach(sec=>{const rows=$$('tr.shot',sec),d=rows.filter(r=>st[r.dataset.ck]).length;all+=rows.length;dn+=d;
    const pct=rows.length?Math.round(d*100/rows.length):0;$$(`[data-prog="${sec.id}"]`).forEach(p=>p.style.width=pct+'%');
    $$(`[data-count="${sec.id}"]`).forEach(c=>c.textContent=`${d}/${rows.length} shots done`);
    const chip=$(`.chip[href="#${sec.id}"]`);if(chip)chip.classList.toggle('done',rows.length&&d===rows.length);});
  $('#progAll').innerHTML=`<b>${dn}</b>/${all} shots done`;
}
document.addEventListener('click',e=>{const el=e.target.closest('[data-ck]');if(!el||e.target.closest('a,video,button'))return;
  st[el.dataset.ck]=!st[el.dataset.ck];if(!st[el.dataset.ck])delete st[el.dataset.ck];saveSt();paint();});
$('#reset').addEventListener('click',()=>{if(confirm('Clear all ticks?')){st={};saveSt();paint();}});
paint();
// scroll spy
const chips=$$('.chips .chip'),targets=chips.map(c=>$(c.getAttribute('href'))).filter(Boolean);
const chipBox=$('.chips');let curId=null,ticking=false;
// never call scrollIntoView here: from inside the sticky bar it scrolls the whole page back up
function hscroll(box,el,center){const b=box.getBoundingClientRect(),r=el.getBoundingClientRect();
  if(center){box.scrollLeft+=(r.left+r.width/2)-(b.left+b.width/2);return}
  if(r.left<b.left)box.scrollLeft-=b.left-r.left+8;else if(r.right>b.right)box.scrollLeft+=r.right-b.right+8;}
const spy=()=>{ticking=false;let cur=null;const y=scrollY+innerHeight*0.3;targets.forEach(t=>{if(t.offsetTop<=y)cur=t});
  const id=cur?cur.id:null;
  if(id!==curId){curId=id;chips.forEach(c=>c.classList.toggle('on',!!id&&c.getAttribute('href')==='#'+id));const on=$('.chips .chip.on');if(on)hscroll(chipBox,on,false);}
  $('.top').classList.toggle('show',scrollY>900);};
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(spy)}},{passive:true});spy();
// lightbox
const lb=$('.lb'),lbImg=$('img.big',lb),lbCap=$('.cap',lb),lbTh=$('.thumbs',lb);let set=[],idx=0;
function show(i){idx=(i+set.length)%set.length;const b=set[idx];lbImg.src=b.dataset.full;
  lbCap.innerHTML=`${b.dataset.title}<small>frame ${idx+1} of ${set.length} · ${b.dataset.t} · ← → to move, Esc to close</small>`;
  $$('img',lbTh).forEach((t,k)=>t.classList.toggle('on',k===idx));const on=$$('img',lbTh)[idx];if(on)hscroll(lbTh,on,true);}
function openSet(btn){set=$$('button',btn.closest('.strip'));lbTh.innerHTML=set.map((b,k)=>`<img src="${b.querySelector('img').src}" data-k="${k}">`).join('');
  lb.classList.add('open');document.body.style.overflow='hidden';show(set.indexOf(btn));}
function closeLb(){lb.classList.remove('open');document.body.style.overflow='';}
$$('.strip button').forEach(b=>b.addEventListener('click',()=>openSet(b)));
$('.prev',lb).onclick=()=>show(idx-1);$('.next',lb).onclick=()=>show(idx+1);$('.x',lb).onclick=closeLb;
lb.addEventListener('click',e=>{if(e.target===lb)closeLb();const t=e.target.closest('.thumbs img');if(t)show(+t.dataset.k)});
let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(idx+(dx<0?1:-1));sx=null});
// keyboard
const help=$('.help');
document.addEventListener('keydown',e=>{if(e.target.matches('input,textarea'))return;
  if(lb.classList.contains('open')){if(e.key==='ArrowRight')show(idx+1);else if(e.key==='ArrowLeft')show(idx-1);else if(e.key==='Escape')closeLb();return;}
  if(e.key==='Escape'){help.classList.remove('open');return}
  if(e.key==='?'){help.classList.toggle('open');return}
  if(/^Digit[0-9]$/.test(e.code)&&!e.ctrlKey&&!e.metaKey&&!e.altKey){let n=+e.code.slice(5);if(n===0)n=10;if(e.shiftKey)n+=10;location.hash='#v'+n;return}
  if(e.key==='b')location.hash='#boards';if(e.key==='s')location.hash='#schedule';if(e.key==='n')location.hash='#needs';if(e.key==='p')location.hash='#places';
  if(e.key==='j'||e.key==='k'){const secs=$$('section.concept');const y=scrollY+innerHeight*0.3;let cur=secs.findIndex(s=>s.offsetTop>y)-1;if(cur<-1)cur=secs.length-1;
    const nx=e.key==='j'?Math.min(cur+1,secs.length-1):Math.max(cur-1,0);secs[nx].scrollIntoView();}
});
$('.kbd').onclick=()=>help.classList.add('open');help.onclick=()=>help.classList.remove('open');
// videos missing (e.g. hosted without refs/): fall back to poster linking to Instagram
function toLink(v){if(!v.isConnected)return;const a=document.createElement('a');a.href=v.dataset.url;a.target='_blank';a.rel='noopener';a.className='igpost';
  a.innerHTML=`<img src="${v.poster}" alt="" loading="lazy"><span>▶ Watch on Instagram</span>`;v.replaceWith(a);}
$$('video').forEach(v=>v.addEventListener('error',()=>toLink(v),true));
// online the refs/ folder isn't deployed (third-party reels): check once, then swap every player for an Instagram link
if(location.protocol!=='file:'){const v0=$('video');if(v0)fetch(v0.getAttribute('src'),{method:'HEAD'}).then(r=>{if(!r.ok)$$('video').forEach(toLink)}).catch(()=>$$('video').forEach(toLink));}
$$('video').forEach(v=>v.addEventListener('play',()=>$$('video').forEach(o=>{if(o!==v)o.pause()})));
"""


def strip_html(i, title, frames, big=False, key=""):
    items = []
    for k, (lab, f) in enumerate(frames):
        th = save(f, f"b{i}_{k}_s.jpg", 260 if big else 160, 78)
        full = save(f, f"b{i}_{k}_l.jpg", 720, 84)
        items.append(f"<button type='button' data-full='{full}' data-t='{E(lab)}' data-title='{E(title)}'><img loading='lazy' src='{th}' alt=''><figcaption>{E(lab)}</figcaption></button>")
    return "<div class='strip'>" + "".join(items) + "</div>"


def vlinks(text):
    import re
    return re.sub(r"[Vv]ideos? (\d+(?:(?:, | and )\d+)*)", lambda m: m.group(0)[: m.group(0).find(m.group(1))] +
                  re.sub(r"(\d+)", r"<a class='vlink' href='#v\1'>\1</a>", m.group(1)), E(text))


def loclinks(text):
    import re
    return re.sub(r"(^|· )(\d+)", lambda m: m.group(1) + f"<a class='vlink' href='#v{m.group(2)}'>{m.group(2)}</a>", E(text))


boards = {c["n"]: board(c["ref"]) for c in CONCEPTS}
o = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Next 20 — Gwalior Shoot Plan</title><style>{CSS}</style></head><body>"]
# top bar
o.append("<nav class='bar'><a class='brand' href='#top'>Next 20 · <em>Gwalior</em></a><div class='chips'>"
         "<a class='chip sec' href='#boards'>Boards</a>" + "".join(("<span class='sep'></span>" if c['n'] == 11 else '') + f"<a class='chip{' b2' if c['batch']==2 else ''}' href='#v{c['n']}' title='{E(c['title'])}'>{c['n']}</a>" for c in CONCEPTS) +
         "<span class='sep'></span><a class='chip sec' href='#places'>Places</a><a class='chip sec' href='#needs'>Needs</a><a class='chip sec' href='#settings'>Settings</a><a class='chip sec' href='#light'>Light</a>"
         "<a class='chip sec' href='#schedule'>Schedule</a><a class='chip sec' href='#order'>Posting</a><a class='chip sec' href='#backups'>Backups</a></div>"
         "<span class='prog' id='progAll'></span><span class='kbd' title='Keyboard shortcuts'>?</span></nav>")
o.append("<main id='top'>")
o.append("""<p class="mut">Pre-production · 8 Dec 2026 · Himanshu reel series</p><h1>Next 20 — the <em>Gwalior</em> shoot plan</h1>
<p class="lede">Twenty videos in two batches, each with a different format, light and location, so no two look alike. Every one is matched to a proven reference from your library, measured shot by shot, and planned as real footage shot in Gwalior. We shoot first and edit second.</p>
<div class="kpis"><div class="kpi"><b>20</b><span>videos, 20 different formats</span></div><div class="kpi"><b>5 + 1</b><span>shoot days + a scout (batch 2 rides along on days 1–4)</span></div>
<div class="kpi"><b>1</b><span>helper every day (+1 photographer friend for one evening)</span></div><div class="kpi"><b>0</b><span>drones, green screens or AI</span></div></div>
<div class="howto"><span><b>Tap any frame</b> to open the storyboard full size</span><span><b>Tap a shot row</b> to tick it done on set (saved on this device)</span><span><b>Keys</b>: 1–0 videos · Shift+1–0 videos 11–20 · P places · B boards · S schedule · J/K next/prev · ?</span></div>""")

# board of boards
o.append("<div class='block' id='boards'><h2>Storyboards — all 20 at a glance</h2><p class='mut' style='margin-bottom:12px'>The reference's key frames for each video; the time under each frame is where its shot starts and how long it lasts. Tap a frame to step through the board.</p><div class='boards'>")
for c in CONCEPTS:
    if c['n'] in (1, 11):
        o.append(f"<div class='bsub'>{'Batch 1 · the Gwalior city shoot (1–10)' if c['n']==1 else 'Batch 2 · the next ten (11–20)'}</div>")
    o.append(f"<div class='brow'><div class='bt'><span class='num'>{c['n']}</span><div><b>{E(c['title'])}</b><small>{E(c['tag'])}</small><small>{E(stats(c['ref']))}</small>"
             f"<div class='pbar'><i data-prog='v{c['n']}'></i></div></div></div>{strip_html(c['ref'], c['title'], boards[c['n']])}<a class='go' href='#v{c['n']}'>Open plan →</a></div>")
o.append("</div></div>")

# concepts
N = len(CONCEPTS)
for k, c in enumerate(CONCEPTS):
    print("concept", c["n"], flush=True)
    prev_n = CONCEPTS[k - 1]["n"] if k > 0 else None; next_n = CONCEPTS[k + 1]["n"] if k < N - 1 else None
    nav = "<div class='nav2'>" + (f"<a href='#v{prev_n}'>← {prev_n}</a>" if prev_n else "") + "<a href='#boards'>Boards</a>" + (f"<a href='#v{next_n}'>{next_n} →</a>" if next_n else "") + "</div>"
    if c['n'] == 1:
        o.append("<div class='batchh'><h2>Batch 1 · videos 1–10</h2><span>the Gwalior city shoot</span></div>")
    if c['n'] == 11:
        o.append("<div class='batchh' id='batch2'><h2>Batch 2 · videos 11–20</h2><span>most shots ride along on days 1–4; one extra day for business + home</span></div>")
    o.append(f"<section class='concept' id='v{c['n']}'><div class='chead'><div><h2><span class='num'>{c['n']}</span>{E(c['title'])}</h2><div class='tag'>{E(c['tag'])}</div></div>{nav}</div>")
    o.append(f"<div class='facts'><div><b>When</b>{E(c['when'])}</div><div><b>Where</b>{E(c['where'])}</div><div><b>Difficulty</b>{E(c['diff'])}</div><div><b>You</b>{E(c['you'])}</div><div><b>Shoot time</b>{E(c['time'])}</div></div><div class='hook'><b>Hook (first second)</b>{E(c['hook'])}</div>")
    o.append(f"<div class='bigboard'><div class='bh'><span>REFERENCE STORYBOARD · tap to enlarge</span><span data-count='v{c['n']}'></span></div>{strip_html(c['ref'], c['title'], boards[c['n']], big=True)}<div class='pbar'><i data-prog='v{c['n']}'></i></div></div>")
    o.append(f"<div class='two'><div>{refcard(c['ref'])}</div><div><div class='why'><b>Why this one:</b> {E(c['why'])}</div>")
    o.append(f"<h3>The Gwalior version</h3><p>{c['adapt']}</p>")
    o.append("<details><summary>Reference breakdown (measured)</summary><div class='in'><ul>" + "".join(f"<li>{m}</li>" for m in c["measured"]) + "</ul></div></details>")
    if c["support"]:
        o.append("<details><summary>Support references</summary><div class='in supports'>" + "".join(refcard(s, True) for s in c["support"]) + "</div></details>")
    o.append("</div></div>")
    rows = "".join(f"<tr class='shot' data-ck='v{c['n']}-{E(s[0])}'><td class='ck'><span class='box'></span></td><td class='id'>{E(s[0])}</td><td class='d'>{E(s[1])}</td><td class='w'>{E(s[2])}</td>"
                   f"<td class='x'>{E(s[3])}</td><td class='x'>{E(s[4])}</td><td class='x'>{E(s[5])}</td><td class='x'>{E(s[6])}</td></tr>" for s in c["shots"])
    o.append(f"<details open><summary>Shot list — tap a row when it's in the can</summary><div class='in'><table class='shots'><thead><tr><th></th><th>#</th><th>Shot</th><th>Where</th><th>Lens / framing</th><th>Move</th><th>FPS</th><th>Record</th></tr></thead><tbody>{rows}</tbody></table></div></details>")
    o.append("<div class='cols'><details open><summary>Needed from you</summary><div class='in'><ul class='chk'>" +
             "".join(f"<li data-ck='v{c['n']}-need-{j}'>{E(x)}</li>" for j, x in enumerate(c["need"])) + "</ul></div></details>")
    o.append("<details><summary>Edit recipe (after the shoot)</summary><div class='in'><ul>" + "".join(f"<li>{E(x)}</li>" for x in c["edit"]) + "</ul></div></details></div>")
    o.append(f"<p class='risk'>⚠ {E(c['risk'])}</p></section>")

o.append("<div class='block' id='places'><h2>Where to shoot what</h2><p class='mut' style='margin-bottom:10px'>On set, find where you are and shoot everything listed: one trip, many videos.</p><div class='panel'><table class='locs'><thead><tr><th>Location</th><th>Videos (shots)</th></tr></thead><tbody>" +
         "".join(f"<tr><td class='id'>{E(a)}</td><td>{loclinks(b)}</td></tr>" for a, b in LOCATIONS) + "</tbody></table></div></div>")
o.append("<div class='block' id='needs'><h2>Everything needed from you</h2><p class='mut' style='margin-bottom:10px'>Tap to tick; ticks stay on this device.</p><div class='grid2'>")
for k, v in NEEDS.items():
    o.append(f"<div class='panel'><h3>{E(k)}</h3><ul class='chk'>" + "".join(f"<li data-ck='need-{E(k)}-{j}'>{vlinks(x)}</li>" for j, x in enumerate(v)) + "</ul></div>")
o.append("</div></div>")

o.append("<div class='block' id='settings'><h2>Camera settings & on-set rules</h2><div class='panel'><table><thead><tr><th>Topic</th><th>Setting / rule</th></tr></thead><tbody>" +
         "".join(f"<tr><td class='id'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in SETTINGS) + "</tbody></table></div></div>")

o.append("<div class='block' id='light'><h2>Gwalior light</h2><p class='mut'>IST, computed for 26.22° N, 78.18° E.</p><div class='panel'><table><thead><tr><th>Date</th><th>Blue AM</th><th>Sunrise</th><th>Golden AM</th><th>Golden PM</th><th>Sunset</th><th>Blue PM</th></tr></thead><tbody>")
for d, s in sun.items():
    o.append(f"<tr><td class='id'>{d}</td><td>{s['blue_am']}</td><td>{s['sunrise']}</td><td>{s['gold_am']}</td><td>{s['gold_pm']}</td><td>{s['sunset']}</td><td>{s['blue_pm']}</td></tr>")
o.append("</tbody></table></div><p class='mut'>Sun azimuth: rises ≈118° (ESE) and sets ≈243° (WSW) in mid-December. The fort's east faces (Man Mandir / Hathi Pol side) take the morning light and the west faces take the evening light, which decides where <a class='vlink' href='#v6'>6</a>'s camera stands. Confirm on the scout.</p></div>")

o.append("<div class='block' id='schedule'><h2>Shoot schedule</h2><p class='note'>" + vlinks(WEATHER_RULE) + "</p>")
for day, rows in SCHEDULE:
    o.append(f"<div class='day'><h3>{E(day)}</h3><table><thead><tr><th>Time</th><th>Location</th><th>Shots</th></tr></thead><tbody>" +
             "".join(f"<tr><td class='id'>{E(a)}</td><td>{E(b)}</td><td>{vlinks(c)}</td></tr>" for a, b, c in rows) + "</tbody></table></div>")
o.append("</div>")

o.append("<div class='block' id='order'><h2>Suggested posting order</h2><div class='panel'><ol>" + "".join(
    f"<li><a class='vlink' href='#v{n}'>{n}</a> <b>{E(next(c['title'] for c in CONCEPTS if c['n']==n))}</b>: {E(w)}</li>" for n, w in ORDER) + "</ol></div></div>")

o.append("<div class='block' id='backups'><h2>Backups (if a day or condition fails)</h2><div class='backs'>")
for i, t, w in BACKUPS:
    o.append(f"<div class='back'>{refcard(i, True)}<p><b>{E(t)}</b><br><span class='mut'>{E(w)}</span></p></div>")
o.append("</div></div>")

o.append("""<div class='block'><h2>After the shoot</h2><ol><li>Copy the originals by cable into <code>Photo Shoots/Gwalior Shoot/Day N/</code>, one folder per day.</li>
<li>Tell me which videos are complete. I sort the clips by shot ID, check focus and exposure, and list any pick-ups.</li>
<li>Each edit is cut to its reference's measured timing and music, graded to the measured target, and checked frame by frame before you see it.</li></ol>
<p class='mut'><button id='reset' class='kbd' type='button'>Clear all ticks</button></p>
<footer>Reference files play from the <code>refs/</code> folder next to this page when it is opened locally; elsewhere the posters link to the originals on Instagram.</footer></div></main>""")
o.append("<a class='top' href='#top' title='Back to top'>↑</a>")
o.append("<div class='lb'><button class='x' type='button' aria-label='Close'>×</button><button class='prev' type='button' aria-label='Previous'>‹</button><img class='big' alt=''><div class='cap'></div><div class='thumbs'></div><button class='next' type='button' aria-label='Next'>›</button></div>")
o.append("<div class='help'><div><b>Keyboard</b><br><kbd>1</kbd>…<kbd>0</kbd> videos 1–10 · <kbd>Shift</kbd>+<kbd>1</kbd>…<kbd>0</kbd> videos 11–20<br><kbd>P</kbd> places · <kbd>B</kbd> storyboards · <kbd>S</kbd> schedule · <kbd>N</kbd> needs<br><kbd>J</kbd>/<kbd>K</kbd> next / previous video<br><kbd>←</kbd><kbd>→</kbd> step frames · <kbd>Esc</kbd> close</div></div>")
o.append(f"<script>{JS}</script></body></html>")

p = os.path.join(OUTDIR, OUTNAME)
open(p, "w", encoding="utf-8").write("".join(o))
print(p, round(os.path.getsize(p) / 1e3), "KB; assets", len(os.listdir(ASSETS)))
