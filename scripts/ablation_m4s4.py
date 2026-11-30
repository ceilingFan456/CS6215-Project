"""Post-hoc RQ3 ablation M4s4 (D21): M4's own synthesized relations (round-1, before refinement) checked WITHOUT the
solver, only in the browser at M3's four widths (320/768/1280/1920 px, restricted to each kind's range).
A relation violated at any of those widths is reported with the interval spanned by the violating sample widths.
Isolates what the all-width solver adds over sampling the same specification at four widths. No LLM or solver calls.
Output: results/M4s4/<page_id>/{bugs.json, cost.json}"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "scripts"))
from oracle_check import holds, load_oracle
from method import vizassert_compile as vc
SAMPLES = [320, 768, 1280, 1920]
split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
for pid in split["dev"] + split["test"]:
    rels = [r for r in json.load(open(os.path.join(ROOT, "results", "M4", pid, "assertions.json"))) if "revised_from" not in r]
    o = load_oracle(pid)
    bugs = []
    for r in rels:
        lo, hi = vc.wrange(r)
        bad = []
        for w in SAMPLES:
            if lo <= w <= hi:
                bx = [o["boxes"][e].get(str(w)) for e in r["elements"]]
                if all(b is not None for b in bx) and not holds(r["type"], bx, o["vw"][str(w)]):
                    bad.append(w)
        if bad:
            bugs.append({"page_id": pid, "type": r["type"], "elements": r["elements"], "widths": [min(bad), max(bad)],
                         "method": "M4s4", "evidence": f"violated in Firefox at sampled widths {bad}", "assertion_id": r["id"]})
    d = os.path.join(ROOT, "results", "M4s4", pid); os.makedirs(d, exist_ok=True)
    json.dump(bugs, open(os.path.join(d, "bugs.json"), "w"), indent=1)
    json.dump(rels, open(os.path.join(d, "assertions.json"), "w"), indent=1)
    json.dump({"method": "M4s4", "page_id": pid, "wall_seconds": 0, "solver_calls": 0, "solver_seconds": 0, "llm_calls": 0,
               "input_tokens": 0, "output_tokens": 0, "extra": {"assertions": len(rels), "reported": len(bugs),
               "note": "reuses M4 synthesis (LLM cost counted under M4)"}}, open(os.path.join(d, "cost.json"), "w"), indent=1)
    print(pid, len(rels), "relations,", len(bugs), "violated at sampled widths")
