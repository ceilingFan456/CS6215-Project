"""Collect case-study candidates: per page and method, every report with its TP/FP/dup status (and oracle
violation intervals), every missed GT bug (FN), plus M4 refinement traces. -> results/case_candidates.json"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import eval as E
from oracle_check import check, load_oracle

split = json.load(open(os.path.join(ROOT, "configs/split.json")))
pages = split["dev"] + split["test"]
out = {}
for pid in pages:
    gt = json.load(open(os.path.join(ROOT, "data/ground_truth", f"{pid}.json")))
    oracle = load_oracle(pid)
    P = {"split": "dev" if pid in split["dev"] else "test", "category": split["categories"][pid], "gt": gt, "methods": {}}
    for m in ["M1", "M2", "M3", "M4", "M4nr"]:
        f = os.path.join(ROOT, "results", m, pid, "bugs.json")
        if not os.path.exists(f):
            continue
        reps = json.load(open(f))
        mt = E.match_page(gt, reps, pid)
        rows = []
        for r, st in zip(reps, mt["status"]):
            try:
                iv = check(r, oracle)
            except Exception as e:
                iv = f"error: {e}"
            rows.append({**r, "status": st, "oracle_violation": iv})
        fns = [g for g, i in zip(gt, mt["gt_match"]) if i is None]
        P["methods"][m] = {"reports": rows, "fn": fns, "tp": mt["tp"], "fp": mt["fp"]}
    tf = os.path.join(ROOT, "results", "M4", pid, "trace.json")
    if os.path.exists(tf):
        t = json.load(open(tf))
        P["m4_trace"] = {"dropped": t["dropped"], "judgments": [
            {k: j.get(k) for k in ("assertion", "cex_width", "witness_width", "verdict", "explanation", "revised", "cex_boxes", "browser_boxes")}
            for r in t["rounds"] for j in r["judgments"]]}
    out[pid] = P
json.dump(out, open(os.path.join(ROOT, "results", "case_candidates.json"), "w"), indent=1)
for pid, P in out.items():
    print(pid, P["split"], {m: (v["tp"], v["fp"], len(v["fn"])) for m, v in P["methods"].items()})
