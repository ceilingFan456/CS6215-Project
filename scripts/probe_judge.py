"""Judge probe (D22): can M4's LLM judge reject a WRONG assertion at all?  (RQ2 component analysis)

On every page, take relations that M4 synthesized and VizAssert VERIFIED (they hold), and reverse their element order
(left_of(A,B)->left_of(B,A), above(A,B)->above(B,A), contained(A,P)->contained(P,A)). Such a reversed relation
contradicts the reference design, so a correct judge must answer `wrong_assertion`. The reversed relations are
verified by VizAssert (they get real counterexamples), witness-validated in Firefox, and then judged with the frozen
M4 judge prompt and code (method/m4/run_m4.py::judge). M4's own results are untouched.
Output: results/probe_judge/<page_id>.json and results/tables/probe_judge.json
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "scripts"))
from method.m4 import run_m4 as M
from baseline.verify import verify_one

PER_PAGE = 4
split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
summary = {"probes": 0, "cex": 0, "spurious": 0, "wrong_assertion": 0, "real_bug": 0, "pages": {}}
for pid in split["dev"] + split["test"]:
    rels = {r["id"]: r for r in json.load(open(os.path.join(ROOT, "results", "M4", pid, "assertions.json")))}
    held = []
    for line in open(os.path.join(ROOT, "results", "M4", pid, "verify.jsonl")):
        v = json.loads(line)
        r = rels.get(v["assertion_id"])
        if r and v["result"] == "holds" and r["type"] in ("left_of", "above", "contained") and "revised_from" not in r:
            held.append(r)
    # deterministic, type-diverse choice: round-robin over types in id order
    by_t = {}
    for r in sorted(held, key=lambda r: r["id"]):
        by_t.setdefault(r["type"], []).append(r)
    chosen = []
    while len(chosen) < PER_PAGE and any(by_t.values()):
        for t in ("left_of", "above", "contained"):
            if by_t.get(t) and len(chosen) < PER_PAGE:
                chosen.append(by_t[t].pop(0))
    _, ids, b1280 = M.dom_summary(pid)
    browser = M.Browser(pid)
    out = []
    try:
        for r in chosen:
            probe = {"type": r["type"], "elements": list(reversed(r["elements"])), "page_id": pid,
                     "id": r["id"] + ":probe", "rationale": "(none given)", "probe_of": r["id"]}
            rec = verify_one(pid, probe)
            ent = {"original": {k: r[k] for k in ("type", "elements")}, "probe": probe["elements"], "solver": rec["result"],
                   "cex_width": rec.get("cex_width")}
            if rec["result"] == "cex":
                tr = []
                verdict, revised, usage = M.judge(pid, probe, rec, browser, ids, b1280, tr)
                ent.update(verdict=verdict, revised=revised, explanation=tr[-1].get("explanation") if tr else "")
                summary["cex"] += 1
                summary[verdict] = summary.get(verdict, 0) + 1
            out.append(ent)
            summary["probes"] += 1
    finally:
        browser.close()
    os.makedirs(os.path.join(ROOT, "results", "probe_judge"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "results", "probe_judge", f"{pid}.json"), "w"), indent=1)
    summary["pages"][pid] = [(e["original"]["type"], e.get("verdict", e["solver"])) for e in out]
    print(pid, summary["pages"][pid], flush=True)
rev = restored = 0
for pid in split["dev"] + split["test"]:
    for e in json.load(open(os.path.join(ROOT, "results", "probe_judge", f"{pid}.json"))):
        if e.get("verdict") == "wrong_assertion" and e.get("revised"):
            rev += 1
            restored += e["revised"]["type"] == e["original"]["type"] and e["revised"]["elements"] == e["original"]["elements"]
summary["revisions_proposed"], summary["revisions_restore_original"] = rev, restored
judged = summary["wrong_assertion"] + summary["real_bug"]
summary["rejection_rate"] = round(summary["wrong_assertion"] / judged, 3) if judged else None
json.dump(summary, open(os.path.join(ROOT, "results", "tables", "probe_judge.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in summary.items() if k != "pages"}))
