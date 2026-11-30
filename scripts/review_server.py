"""Local web UI for the human gold review.

    env/venv/bin/python scripts/review_server.py [--port 8777]
    then open http://localhost:8777  (VS Code / ssh port-forward the port if the repo is on a remote machine)

Shows, per TEST page: the reference screenshot (design intent), the generated page with element ids drawn on it, and
the agent-drafted gold relations (violated ones = ground-truth bugs are marked). For each relation: keep / delete /
correct; plus "add missing relation". Saving writes review/<page_id>.md in the markup scripts/apply_review.py reads
(and review/<page_id>.state.json to restore the UI). Shows NO method outputs. The "Apply & regenerate" button runs
scripts/regen_after_review.sh in the background and streams its log.
"""
import argparse, html, json, os, re, subprocess, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = ["non_overlap", "contained", "in_viewport", "above", "left_of", "same_row", "equal_width"]
ARITY = {k: (1 if k == "in_viewport" else 2) for k in KINDS}
SPLIT = json.load(open(os.path.join(ROOT, "configs", "split.json")))
REGEN = {"proc": None, "log": os.path.join(ROOT, "logs", "jobs", "regen_after_review.log")}


def base_gold(pid):
    a = os.path.join(ROOT, "archive", "gold_before_review", f"{pid}.json")  # original drafts if review was applied
    return json.load(open(a if os.path.exists(a) else os.path.join(ROOT, "data", "gold_assertions", f"{pid}.json")))


def page_data(pid):
    gold = base_gold(pid)
    gt = {g["id"] for g in json.load(open(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json")))} \
        if os.path.exists(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json")) else set()
    gtw = {g["id"]: g["widths"] for g in json.load(open(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json")))}
    ids = [e["id"] for e in json.load(open(os.path.join(ROOT, "data", "pages", pid, "dom.json")))]
    sp = os.path.join(ROOT, "review", f"{pid}.state.json")
    state = json.load(open(sp)) if os.path.exists(sp) else {}
    import glob as _g
    shots = {}
    for f in _g.glob(os.path.join(ROOT, "review", "bugshots", f"{pid}_*_w*.png")):
        m = re.search(r"_(\d+)_w(\d+)\.png$", f)
        if not m:  # skip *_compare.png
            continue
        cmp = f[:-4] + "_compare.png"
        shots[int(m.group(1))] = {"src": "review/bugshots/" + os.path.basename(f), "w": int(m.group(2)),
                                  "cmp": ("review/bugshots/" + os.path.basename(cmp)) if os.path.exists(cmp) else None}
    rels = [{"i": int(g["id"].rsplit(":", 1)[1]), "type": g["type"], "elements": g["elements"],
             "rationale": g.get("rationale", ""), "violated": g["id"] in gt, "widths": gtw.get(g["id"]),
             "shot": shots.get(int(g["id"].rsplit(":", 1)[1])) if g["id"] in gt else None} for g in gold]
    return {"pid": pid, "ref": pid[1:].split("_v")[0], "category": SPLIT["categories"].get(pid), "rels": rels,
            "ids": ids, "state": state}


def write_md(pid, state):
    gold = base_gold(pid)
    ref = pid[1:].split("_v")[0]
    L = [f"# Gold relations for {pid} (TEST page) — reviewed in the web UI (scripts/review_server.py)", "",
         f"- Reference screenshot: `data/reference/{ref}.png`; id overlay: `review/{pid}_ids.png`", "",
         "| # | keep? | relation | rationale (what the reference shows) |", "|---|---|---|---|"]
    dec = state.get("decisions", {})
    for g in gold:
        i = int(g["id"].rsplit(":", 1)[1])
        d = dec.get(str(i), {})
        mark = "x" if d.get("action") == "delete" else " "
        rel = f"`{g['type']}({', '.join(g['elements'])})`"
        if d.get("action") == "correct" and d.get("type") and d.get("elements"):
            rel += f" -> {d['type']}({', '.join(d['elements'])})"
        note = (" [reviewer: " + d["note"].replace("|", "/") + "]") if d.get("note") else ""
        L.append(f"| {i} | [{mark}] | {rel} | {g.get('rationale', '').replace('|', '/')}{note} |")
    L += ["", "## Missing relations (add here)", ""]
    for a in state.get("added", []):
        L.append(f"- {a['type']}({', '.join(a['elements'])})" + (f"  <!-- {a.get('note', '')} -->" if a.get("note") else ""))
    L.append("")
    open(os.path.join(ROOT, "review", f"{pid}.md"), "w").write("\n".join(L))
    json.dump(state, open(os.path.join(ROOT, "review", f"{pid}.state.json"), "w"), indent=1)


PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gold 关系审核</title><style>
:root{--bg:#fafafa;--fg:#1d1d1f;--mut:#6b6b70;--line:#ddd;--card:#fff;--acc:#1f6feb;--bad:#c62828;--ok:#2e7d32;--warn:#b26a00}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--fg)}
header{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--line);padding:8px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
header button.tab{border:1px solid var(--line);background:#fff;padding:5px 10px;border-radius:6px;cursor:pointer}
header button.tab.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.badge{font-size:11px;padding:1px 6px;border-radius:9px;background:#eee;color:var(--mut)}
main{display:grid;grid-template-columns:minmax(300px,42%) 1fr;gap:12px;padding:12px 16px}
@media (max-width:900px){main{grid-template-columns:1fr}}
.imgs{position:sticky;top:56px;align-self:start;max-height:calc(100vh - 70px);overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px}
.imgs img{width:100%;display:block;border:1px solid var(--line);margin-bottom:8px}
.imgs h3{margin:6px 0 4px;font-size:13px}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:8px}
th,td{padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
th{font-size:12px;color:var(--mut);position:sticky;top:48px;background:#f3f3f3}
tr.viol td:first-child{border-left:4px solid var(--bad)}
tr.del td{opacity:.45;text-decoration:line-through}tr.kept td{background:#eef8ee}.done{font-size:12px;color:#2e7d32;font-weight:600}
tr.cor td.rel{color:var(--warn)}
code{font:12.5px ui-monospace,Menlo,monospace}
.vtag{color:var(--bad);font-size:11px;font-weight:600}
select,input{font:13px system-ui;padding:3px 4px}
.acts button{border:1px solid var(--line);background:#fff;border-radius:5px;padding:2px 7px;cursor:pointer;margin:1px}
.acts button.on.keep{background:var(--ok);color:#fff}.acts button.on.del{background:var(--bad);color:#fff}.acts button.on.cor{background:var(--warn);color:#fff}
.bar{display:flex;gap:8px;align-items:center;margin:10px 0;flex-wrap:wrap}
.primary{background:var(--acc);color:#fff;border:0;border-radius:6px;padding:7px 12px;cursor:pointer}
.secondary{background:#fff;border:1px solid var(--line);border-radius:6px;padding:7px 12px;cursor:pointer}
pre{background:#111;color:#ddd;padding:8px;border-radius:6px;max-height:260px;overflow:auto;font-size:12px}
.help{color:var(--mut);font-size:13px;margin:4px 0 8px}
.guide{background:#fff8e1;border:1px solid #f0d58a;border-radius:8px;padding:10px 12px;margin-bottom:8px;font-size:13.5px}.guide ol{margin:6px 0 6px 18px;padding:0}
.zh{color:#444;font-size:12.5px;margin-top:2px}
</style></head><body>
<header><b>Gold 关系审核</b> <span id="tabs"></span> <span class="badge" id="saved">未保存</span></header>
<main><div class="imgs" id="imgs"></div><div>
<div class="guide"><b>你要判断的只有一件事：参考设计（左上图）是否明确想要这条布局关系？</b>
和生成的页面现在对不对<b>无关</b>（对不对由浏览器自动检测）。每条关系按下面三步看：
<ol><li><b>元素对得上吗？</b> 在左下图（生成页面，已标 id）找到关系里的 id，看它是否对应参考图里的同一块区域。对不上 → <b>修改</b>成正确的 id，或<b>删除</b>。</li>
<li><b>参考图里看得出这个关系吗？</b> 例如 contained(logo, header)：参考图里 logo 确实画在页眉那条带子里？看得出 → <b>保留</b>；看不出或明显相反 → <b>删除</b>。</li>
<li><b>是有意义的设计关系吗？</b> 两个相距很远、不可能碰到的元素写 non_overlap 没有意义，可删除（删不删对结果影响很小）。</li></ol>
本研究的缺陷定义：<b>任何窗口宽度（320–1920 px）出现横向溢出 / 元素重叠 / 子元素跑出所在容器都算 bug</b>；左右并排、同一行、等宽这三类只在桌面宽度（≥1024 px）检查。所以 in_viewport（不超出窗口）对页面里正常的内容块基本都应保留。<br>
红框关系旁有「查看截图」链接：显示窗口变窄到出错宽度时的页面，红框 = 第一个元素，蓝框 = 第二个元素，黑竖线 = 窗口右边缘。「对比」图左边是生成页面（错误），右边是让模型改成自适应布局后的修复示意（同一宽度、同样标注，仅供理解，不参与评测；若修复示意本身没修好，顶部会显示橙色提示）。<b>注意：截图只是帮你理解为什么会被标成 bug；你判断的仍然是“参考设计是否想要这条关系”。</b><br>
<b>时间紧：</b>勾选下面「只看被违反的关系」，只审红框的那些（共 33 条，它们就是真实 bug，决定指标）。漏掉的重要关系可在最下面补充。</div>
<div class="bar"><label><input type="checkbox" id="onlyviol"> 只看被违反的关系（= 真实 bug，最重要）</label>
<span class="badge" id="counts"></span></div>
<table><thead><tr><th>#</th><th>关系（及中文含义）</th><th>起草者给的理由（参考图中看到了什么）</th><th>决定</th></tr></thead><tbody id="rows"></tbody></table>
<h3>补充遗漏的关系</h3><div class="bar" id="addbar"></div><div id="added"></div>
<div class="bar"><button class="primary" id="save">立即保存本页（每次点击也会自动保存）</button>
<button class="secondary" id="regen">应用全部审核并重新生成结果</button>
<span class="help">保存会写入 review/&lt;页面&gt;.md；重新生成会运行 scripts/regen_after_review.sh（约 10 分钟），只采用你保存过的页面。</span></div>
<pre id="log" style="display:none"></pre></div></main>
<script>
const KINDS=%KINDS%, PAGES=%PAGES%;
let cur=null, data=null, st=null;
const $=s=>document.querySelector(s);
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function load(pid){cur=pid;data=await (await fetch('/api/page/'+pid)).json();st=data.state||{};st.decisions=st.decisions||{};st.added=st.added||[];
 $('#tabs').innerHTML=PAGES.map(p=>`<button class="tab ${p==pid?'on':''}" onclick="load('${p}')">${p}</button>`).join(' ');
 $('#imgs').innerHTML=`<h3>参考设计（规格 / 设计意图）</h3><img src="/file/data/reference/${data.ref}.png"><h3>生成的页面（1280 px），已标出元素 id</h3><img src="/file/review/${pid}_ids.png">`;
 $('#saved').textContent=Object.keys(st.decisions).length||st.added.length?'已载入上次保存的审核':'未保存'; render();}
function zh(t,e){const A=e[0],B=e[1];return {non_overlap:`${A} 与 ${B} 不应重叠`,contained:`${A} 应完全位于 ${B} 内部`,in_viewport:`${A} 不应超出窗口宽度（不应出现横向滚动）`,above:`${A} 应在 ${B} 的上方`,left_of:`${A} 应在 ${B} 的左边（桌面宽度 ≥1024 px）`,same_row:`${A} 与 ${B} 应在同一行（桌面宽度 ≥1024 px）`,equal_width:`${A} 与 ${B} 应等宽（桌面宽度 ≥1024 px）`}[t]}
function sel(name,opts,v,on){return `<select data-k="${name}" onchange="${on}">`+opts.map(o=>`<option ${o==v?'selected':''}>${esc(o)}</option>`).join('')+'</select>'}
function render(){const only=$('#onlyviol').checked;let nv=0,nd=0,nc=0;
 $('#rows').innerHTML=data.rels.filter(r=>!only||r.violated).map(r=>{const d=st.decisions[r.i]||{action:'keep'};
  if(d.action=='delete')nd++;if(d.action=='correct')nc++;
  const cls=(r.violated?'viol ':'')+(d.action=='delete'?'del':d.action=='correct'?'cor':(st.decisions[r.i]&&st.decisions[r.i].action=='keep'?'kept':''));
  let cor='';if(d.action=='correct'){const t=d.type||r.type,e=d.elements||r.elements.slice();
   cor='<div>'+sel('t',KINDS,t,`setc(${r.i},this,'type')`)+' '+[0,1].slice(0,t=='in_viewport'?1:2).map(j=>sel('e'+j,data.ids,e[j]||data.ids[0],`setc(${r.i},this,${j})`)).join(' ')+'</div>';}
  return `<tr class="${cls}"><td>${r.i}</td><td class="rel"><code>${r.type}(${r.elements.join(', ')})</code><div class="zh">${esc(zh(r.type,r.elements))}</div>${r.violated?`<div class="vtag">被违反（真实 bug），宽度区间 ${esc(JSON.stringify(r.widths))} px</div>${r.shot?`<div><a href="/file/${r.shot.src}" target="_blank">查看窗口 ${r.shot.w} px 时的截图</a>${r.shot.cmp?` · <a href="/file/${r.shot.cmp}" target="_blank"><b>对比：错误 vs 修复示意</b></a>`:''}</div>`:''}`:''}${cor}</td>
  <td>${esc(r.rationale)}<div><input placeholder="备注（可选）" value="${esc(d.note||'')}" oninput="note(${r.i},this.value)" style="width:100%"></div></td>
  <td class="acts">${st.decisions[r.i]?`<div class="done">✓ 已${d.action=='keep'?'确认保留':d.action=='delete'?'删除':'修改'}</div>`:''}<button class="keep ${d.action=='keep'&&st.decisions[r.i]?'on':''}" onclick="act(${r.i},'keep')">保留</button><button class="del ${d.action=='delete'?'on':''}" onclick="act(${r.i},'delete')">删除</button><button class="cor ${d.action=='correct'?'on':''}" onclick="act(${r.i},'correct')">修改</button></td></tr>`}).join('');
 nv=data.rels.filter(r=>r.violated).length;
 const nvd=data.rels.filter(r=>r.violated&&st.decisions[r.i]).length;
 $('#counts').textContent=`共 ${data.rels.length} 条关系，其中 ${nv} 条被违反（已审 ${nvd}/${nv}） · 已删除 ${nd} · 已修改 ${nc} · 已补充 ${st.added.length}`;
 const k=$('#addbar').dataset.k||'non_overlap';
 $('#addbar').innerHTML=sel('ak',KINDS,k,"$('#addbar').dataset.k=this.value;render()")+' '+[0,1].slice(0,k=='in_viewport'?1:2).map(j=>sel('ae'+j,data.ids,data.ids[0],'')).join(' ')+' <input id="anote" placeholder="理由（可选）"> <button class="secondary" onclick="add()">添加</button>';
 $('#added').innerHTML=st.added.map((a,j)=>`<div><code>${a.type}(${a.elements.join(', ')})</code> ${esc(a.note||'')} <button class="secondary" onclick="st.added.splice(${j},1);dirty();render()">移除</button></div>`).join('');}
let _t=null;function dirty(){$('#saved').textContent='保存中…';$('#saved').style.background='#eee';clearTimeout(_t);_t=setTimeout(save,500)}
async function save(){try{const r=await fetch('/api/save/'+cur,{method:'POST',body:JSON.stringify(st)});
 if(!r.ok)throw new Error(await r.text());$('#saved').textContent='已自动保存 ✓ '+new Date().toLocaleTimeString();$('#saved').style.background='#c8e6c9'}
 catch(e){$('#saved').textContent='保存失败！请截图告诉我：'+e;$('#saved').style.background='#ffcdd2'}}
function act(i,a){const r=data.rels.find(x=>x.i==i);st.decisions[i]=Object.assign(st.decisions[i]||{},{action:a});
 if(a=='correct'&&!st.decisions[i].type){st.decisions[i].type=r.type;st.decisions[i].elements=r.elements.slice()}
 dirty();render()}
function setc(i,el,what){const d=st.decisions[i];if(what=='type'){d.type=el.value;d.elements=d.elements.slice(0,el.value=='in_viewport'?1:2);while(d.elements.length<(el.value=='in_viewport'?1:2))d.elements.push(data.ids[0])}else d.elements[what]=el.value;dirty();render()}
function note(i,v){st.decisions[i]=Object.assign(st.decisions[i]||{action:'keep'},{note:v});clearTimeout(_t);_t=setTimeout(save,1200);$('#saved').textContent='保存中…'}
function add(){const k=$('#addbar').dataset.k||'non_overlap';const els=[...document.querySelectorAll('#addbar select[data-k^=ae]')].map(s=>s.value);
 if(els.length==2&&els[0]==els[1]){alert('请选择两个不同的元素');return}
 st.added.push({type:k,elements:els,note:$('#anote').value});dirty();render()}
$('#onlyviol').onchange=render;
$('#save').onclick=save;
$('#regen').onclick=async()=>{if(!confirm('应用所有已保存页面的审核，并重新生成 ground truth、M2、表格、图和 PDF（约 10 分钟）？'))return;
 await fetch('/api/regen',{method:'POST'});$('#log').style.display='block';poll()};
async function poll(){const j=await (await fetch('/api/regen')).json();$('#log').textContent=j.log;$('#log').scrollTop=1e9;if(j.running)setTimeout(poll,3000)}
load(PAGES[0]);
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/":
            return self._send(200, PAGE.replace("%KINDS%", json.dumps(KINDS)).replace("%PAGES%", json.dumps(SPLIT["test"])),
                              "text/html; charset=utf-8")
        m = re.fullmatch(r"/api/page/(p\d+_v\d+)", path)
        if m and m.group(1) in SPLIT["test"]:
            return self._send(200, json.dumps(page_data(m.group(1))))
        m = re.fullmatch(r"/file/((?:data/reference|review|review/bugshots)/[\w.\-]+\.png)", path)
        if m:
            f = os.path.join(ROOT, m.group(1))
            if os.path.exists(f):
                return self._send(200, open(f, "rb").read(), "image/png")
        if path == "/api/regen":
            p = REGEN["proc"]
            log = open(REGEN["log"]).read()[-8000:] if os.path.exists(REGEN["log"]) else ""
            return self._send(200, json.dumps({"running": bool(p and p.poll() is None), "log": log}))
        self._send(404, "{}")

    def do_POST(self):
        path = urlparse(self.path).path
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b"{}"
        m = re.fullmatch(r"/api/save/(p\d+_v\d+)", path)
        if m and m.group(1) in SPLIT["test"]:
            state = json.loads(body)
            ids = {e["id"] for e in json.load(open(os.path.join(ROOT, "data", "pages", m.group(1), "dom.json")))}
            for a in state.get("added", []) + [d for d in state.get("decisions", {}).values() if d.get("action") == "correct"]:
                if a.get("type") not in KINDS or len(a.get("elements", [])) != ARITY[a["type"]] or not set(a["elements"]) <= ids:
                    return self._send(400, json.dumps({"error": f"invalid relation {a}"}))
            write_md(m.group(1), state)
            print(f"saved {m.group(1)}: {len(state.get('decisions', {}))} decisions, {len(state.get('added', []))} added", flush=True)
            return self._send(200, "{}")
        if path == "/api/regen":
            p = REGEN["proc"]
            if not (p and p.poll() is None):
                os.makedirs(os.path.dirname(REGEN["log"]), exist_ok=True)
                REGEN["proc"] = subprocess.Popen(["bash", os.path.join(ROOT, "scripts", "regen_after_review.sh")], cwd=ROOT,
                                                 stdout=open(REGEN["log"], "w"), stderr=subprocess.STDOUT)
            return self._send(200, "{}")
        self._send(404, "{}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8777)
    ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    print(f"Gold review UI: http://localhost:{a.port}   (Ctrl-C to stop)", flush=True)
    ThreadingHTTPServer((a.host, a.port), H).serve_forever()
