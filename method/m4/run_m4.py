"""M4 (ours): LLM-written page-specific assertions + VizAssert + counterexample-guided refinement.

    python method/m4/run_m4.py --split dev|test|all [--pages ...] [--no-refine]   (--no-refine = M4nr ablation)

Pipeline per page (see report §Approach):
 1. SYNTHESIZE  vision LLM(reference screenshot, generated page @1280, DOM summary from the Cassius capture)
                -> typed relations (configs/interfaces.md §3). Invalid output is fed back (<= 2 retries).
 2. VERIFY      each relation with VizAssert over its width range (baseline/verify.py; compiler method/vizassert_compile.py).
 3. REFINE      for each counterexample width w (max 2 rounds):
                  - witness validation: render the page in Firefox at w and evaluate the relation on the real boxes.
                    If it holds there, the counterexample is SPURIOUS (formal model != browser) -> dropped.
                  - otherwise LLM(reference, rendering at w, relation, solver + browser geometry) decides
                    real_bug -> reported | wrong_assertion -> revised relation re-verified next round, or dropped.
 4. REPORT      only relations with a VizAssert counterexample confirmed as real_bug (invariant: no bug without a
                solver counterexample).
M4nr reports every counterexample of step 2 directly.
Outputs results/<M4|M4nr>/<page_id>/{assertions.json, verify.jsonl, bugs.json, cost.json, trace.json}.
"""
import argparse, json, os, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from method.llm_client import chat, text, image, extract_json
from method import vizassert_compile as vc
from method.capture_parse import capture_boxes
from method.dom_static import page_structure
from baseline.verify import verify_one
from baseline.runner import split_pages

SYN = open(os.path.join(ROOT, "prompts", "m4_synthesize.md")).read()
REF = open(os.path.join(ROOT, "prompts", "m4_refine.md")).read()
MAX_SYNTH_RETRIES = 2
MAX_ROUNDS = 2
MEANING = {
    "non_overlap": "A and B do not overlap", "contained": "A lies inside container P",
    "in_viewport": "A does not stick out of the window horizontally", "above": "A ends above where B starts",
    "left_of": "A ends left of where B starts", "same_row": "A and B share a row (vertical extents overlap)",
    "equal_width": "A and B are equally wide"}
SOLVER_POOL = ThreadPoolExecutor(max_workers=int(os.environ.get("VERIFY_JOBS", "14")))
_browser_lock = threading.Lock()


def ref_png(pid):
    return os.path.join(ROOT, "data", "reference", pid[1:].split("_v")[0] + ".png")


def dom_summary(pid):
    st = page_structure(pid)
    boxes = capture_boxes(os.path.join(ROOT, "data", "pages", pid, f"{pid}.rkt"))
    lines = []
    for e in st:
        b = boxes.get(e["id"], {}).get("box")
        lines.append(f'{e["id"]} | {e["tag"]} | parent={e["parent_id"]} | box={b} | "{e["text"][:40]}"')
    return "\n".join(lines), {e["id"] for e in st}, {k: v["box"] for k, v in boxes.items()}


class Browser:
    """One Firefox per page thread for witness validation and renderings (iframe trick, P9)."""

    def __init__(self, pid):
        import oracle
        self.oracle = oracle
        self.pid = pid
        self.drv = None
        self.fp = None

    def _ensure(self):
        if self.drv is None:
            with _browser_lock:  # geckodriver start-up is not thread-safe enough
                self.drv = self.oracle.make_driver()
            self.fp = self.oracle.FramedPage(self.drv, self.oracle.page_html_path(self.pid), width=1280)

    def _retry(self, fn):
        """Browser commands can time out under heavy machine load (Selenium read timeout 120 s):
        restart Firefox and retry, up to 3 attempts (infrastructure robustness only)."""
        for attempt in range(3):
            try:
                self._ensure()
                return fn()
            except Exception as e:  # WebDriverException, urllib3 ReadTimeoutError, ...
                print(f"[browser] {self.pid}: {type(e).__name__} -> restarting Firefox (attempt {attempt + 1})", flush=True)
                try:
                    self.drv.quit()
                except Exception:
                    pass
                self.drv = None
                if attempt == 2:
                    raise

    def boxes_at(self, w):
        def go():
            self.fp.set_width(int(w), self.oracle.IFRAME_HEIGHT)
            r = self.fp.boxes()
            return {k: v for k, v in r["boxes"].items() if v is not None}, r["vw"]
        return self._retry(go)

    def render(self, w, out_png):
        import render as R
        def go():
            R._render_with(self.drv, self.oracle.page_html_path(self.pid), [(int(w), out_png)], max_height=2000)
            self.fp = self.oracle.FramedPage(self.drv, self.oracle.page_html_path(self.pid), width=1280)
        return self._retry(go)

    def close(self):
        if self.drv:
            self.drv.quit()


def holds_concretely(rel, boxes, vw):
    from oracle_check import holds
    bx = [boxes.get(e) for e in rel["elements"]]
    if any(b is None for b in bx):
        return None
    return holds(rel["type"], bx, vw)


def synthesize(pid, trace):
    dom_txt, ids, _ = dom_summary(pid)
    w1280 = os.path.join(ROOT, "data", "renders", pid, "w1280.png")
    msgs = [{"role": "user", "content": [text(SYN.replace("{dom}", dom_txt)), image(ref_png(pid)), image(w1280)]}]
    usage = []
    for attempt in range(MAX_SYNTH_RETRIES + 1):
        r = chat(msgs, tag=f"m4:synth:{pid}:{attempt}", role="m4")
        usage.append(r["usage"])
        problems, rels = [], []
        try:
            raw = extract_json(r["text"])
            if isinstance(raw, dict):
                raw = raw.get("relations", [])
            for k, x in enumerate(raw):
                p = vc.validate(x, ids)
                if p:
                    problems.append(f"relation #{k} {json.dumps(x)[:160]}: {'; '.join(p)}")
                else:
                    rels.append(x)
        except Exception as e:
            problems.append(f"could not parse a JSON list of relations: {e}")
        trace["synthesis"].append({"attempt": attempt, "cache_key": r["key"], "n_valid": len(rels), "problems": problems})
        if not problems:
            break
        msgs = msgs + [{"role": "assistant", "content": r["text"]},
                       {"role": "user", "content": "Some relations are invalid:\n" + "\n".join(problems) +
                        "\nReturn the complete corrected list in one ```json block."}]
    # keep valid relations of the last attempt, drop duplicates (canonical key)
    seen, out = set(), []
    for x in rels:
        key = vc.canonical(x)
        if key not in seen:
            seen.add(key)
            out.append(x)
    return out, usage, ids


def judge(pid, rel, rec, browser, ids, b1280, trace_round):
    """Witness validation + LLM verdict for one counterexample. Returns (verdict, revised|None, usage|None)."""
    w = rec["cex_width"]
    # Witness validation at the solver's (real-valued) width: the browser lays out integer widths, so check
    # floor(w) and ceil(w); the witness is confirmed if the relation is violated at either (v3 fix, see
    # logs/m4_iterations.md: rounding 444.7 -> 445 had hidden a real violation behind the 1-px tolerance).
    import math
    wit = []
    for wi in sorted({math.floor(w), math.ceil(w)}):
        bx, vwi = browser.boxes_at(wi)
        wit.append((wi, bx, vwi, holds_concretely(rel, bx, vwi)))
    viol = [x for x in wit if x[3] is False]
    wi, boxes, vw, hc = viol[0] if viol else wit[0]
    w_render = wi
    entry = {"assertion": rel, "cex_width": w, "cex_boxes": rec.get("cex_boxes"), "browser_vw": vw,
             "browser_boxes": {e: boxes.get(e) for e in rel["elements"]}, "holds_in_browser": hc}
    if hc:
        entry.update(verdict="spurious", explanation="relation holds in the real browser at the counterexample width")
        trace_round.append(entry)
        return "spurious", None, None
    entry["witness_width"] = w_render
    out_png = os.path.join(ROOT, "results", "M4", pid, "renders", f"w{w_render}.png")
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    if not os.path.exists(out_png):
        browser.render(w_render, out_png)
    cex = {("A" if i == 0 else "B"): rec.get("cex_boxes", {}).get(f"b{i + 1}") for i in range(len(rel["elements"]))}
    prompt = (REF.replace("{width}", f"{w_render}")
              .replace("{relation}", f'{rel["type"]}({", ".join(rel["elements"])})')
              .replace("{rationale}", rel.get("rationale", ""))
              .replace("{meaning}", MEANING[rel["type"]].replace("A", rel["elements"][0]).replace(
                  "B", rel["elements"][-1]).replace("container P", rel["elements"][-1]))
              .replace("{range}", "{}–{} px".format(*vc.wrange(rel)))
              .replace("{cex_boxes}", json.dumps({e: cex.get("A" if i == 0 else "B") for i, e in enumerate(rel["elements"])}))
              .replace("{browser_boxes}", json.dumps({e: [round(v, 1) for v in boxes[e]] for e in rel["elements"]}))
              .replace("{boxes_1280}", json.dumps({e: b1280.get(e) for e in rel["elements"]}))
              .replace("{ids}", ", ".join(sorted(ids))))
    msgs = [{"role": "user", "content": [text(prompt), image(ref_png(pid)), image(out_png)]}]
    r = chat(msgs, tag=f"m4:refine:{pid}:{rel.get('id')}", role="m4")
    try:
        j = extract_json(r["text"])
        verdict = j.get("verdict")
        revised = j.get("revised")
    except Exception as e:
        verdict, revised, j = "real_bug", None, {"explanation": f"unparseable judge output ({e}); kept as bug"}
    if verdict not in ("real_bug", "wrong_assertion"):
        verdict = "real_bug"
    if revised is not None and (not isinstance(revised, dict) or vc.validate(revised, ids)):
        entry["invalid_revision"] = revised
        revised = None
    entry.update(verdict=verdict, explanation=j.get("explanation", ""), revised=revised, cache_key=r["key"])
    trace_round.append(entry)
    return verdict, revised, r["usage"]


def run_page(pid, refine=True):
    method = "M4" if refine else "M4nr"
    d = os.path.join(ROOT, "results", method, pid)
    os.makedirs(d, exist_ok=True)
    t0 = time.time()
    trace = {"page_id": pid, "method": method, "synthesis": [], "rounds": [], "dropped": []}
    rels, usage, ids = synthesize(pid, trace)
    _, _, b1280 = dom_summary(pid)
    for i, x in enumerate(rels):
        x.update(id=f"{pid}:{method}:{i:03d}", page_id=pid, source=method)
    all_assertions = list(rels)
    verify_recs, bugs = [], []
    current = rels
    browser = Browser(pid) if refine else None
    stats = {"assertions_initial": len(rels), "revised": 0, "dropped": 0, "spurious": 0, "confirmed_bugs": 0,
             "rounds_used": 0, "verdicts": {}}
    try:
        for rnd in range(1, MAX_ROUNDS + 1):
            if not current:
                break
            stats["rounds_used"] = rnd
            recs = list(SOLVER_POOL.map(lambda x: verify_one(pid, x), current))
            for x, rec in zip(current, recs):
                rec["round"] = rnd
                verify_recs.append(rec)
            cex = [(x, rec) for x, rec in zip(current, recs) if rec["result"] == "cex"]
            if not refine:
                for x, rec in cex:
                    bugs.append(_bug(pid, x, rec, method, "VizAssert counterexample (no refinement)"))
                break
            trace_round = []
            nxt = []
            with ThreadPoolExecutor(max_workers=1) as ex:  # browser is single-threaded per page
                results = list(ex.map(lambda xr: judge(pid, xr[0], xr[1], browser, ids, b1280, trace_round), cex))
            for (x, rec), (verdict, revised, u) in zip(cex, results):
                if u:
                    usage.append(u)
                stats["verdicts"].setdefault(f"round{rnd}", {}).setdefault(verdict, 0)
                stats["verdicts"][f"round{rnd}"][verdict] += 1
                if verdict == "real_bug":
                    ent = next(e for e in trace_round if e["assertion"] is x)
                    bugs.append(_bug(pid, x, rec, method, ent.get("explanation", "")))
                else:
                    stats["spurious" if verdict == "spurious" else "dropped"] += 1
                    trace["dropped"].append({**x, "verdict": verdict, "cex_width": rec["cex_width"], "round": rnd,
                                             "revised_to": revised})
                    if revised and rnd < MAX_ROUNDS:
                        rv = {**revised, "id": f"{x['id']}r{rnd}", "page_id": pid, "source": method, "revised_from": x["id"]}
                        if vc.canonical(rv) not in {vc.canonical(a) for a in all_assertions}:
                            nxt.append(rv)
                            all_assertions.append(rv)
                            stats["revised"] += 1
            trace["rounds"].append({"round": rnd, "verified": len(current), "cex": len(cex), "judgments": trace_round})
            current = nxt
    finally:
        if browser:
            browser.close()
    stats["confirmed_bugs"] = len(bugs)
    json.dump(all_assertions, open(os.path.join(d, "assertions.json"), "w"), indent=1)
    with open(os.path.join(d, "verify.jsonl"), "w") as f:
        for rec in verify_recs:
            f.write(json.dumps(rec) + "\n")
    json.dump(bugs, open(os.path.join(d, "bugs.json"), "w"), indent=1)
    json.dump(trace, open(os.path.join(d, "trace.json"), "w"), indent=1)
    llm_secs = sum(u.get("seconds", 0) for u in usage)
    solver_secs = sum(r["seconds"] for r in verify_recs)
    cost = {"method": method, "page_id": pid, "wall_seconds": round(llm_secs + solver_secs, 1),
            "measured_wall_seconds": round(time.time() - t0, 1),
            "solver_calls": len(verify_recs), "solver_seconds": round(solver_secs, 1),
            "llm_calls": len(usage), "llm_seconds": round(llm_secs, 1),
            "input_tokens": sum(u["input_tokens"] for u in usage), "output_tokens": sum(u["output_tokens"] for u in usage),
            "extra": stats}
    json.dump(cost, open(os.path.join(d, "cost.json"), "w"), indent=1)
    print(f"{method} {pid}: {len(rels)} assertions, {sum(r['result'] == 'cex' for r in verify_recs)} cex, "
          f"{len(bugs)} bugs, stats={stats}", flush=True)
    return pid, len(bugs)


def _bug(pid, x, rec, method, why):
    return {"page_id": pid, "type": x["type"], "elements": x["elements"], "widths": [rec["cex_width"], rec["cex_width"]],
            "method": method, "evidence": f"VizAssert cex at {rec['cex_width']:.1f}px; {why}", "assertion_id": x["id"]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    ap.add_argument("--pages", nargs="*")
    ap.add_argument("--no-refine", action="store_true")
    a = ap.parse_args()
    pages = a.pages or split_pages(a.split)
    with ThreadPoolExecutor(max_workers=len(pages)) as ex:
        for pid, n in ex.map(lambda p: run_page(p, refine=not a.no_refine), pages):
            pass
