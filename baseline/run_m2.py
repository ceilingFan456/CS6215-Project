"""M2 — fairness control: VizAssert + the gold page-specific relations (data/gold_assertions/<page_id>.json).

Same solver, same compiler, same width ranges as M1/M4; only the assertion set differs.

    python baseline/run_m2.py --split all|dev|test  [--pages ...]
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from baseline.runner import run_assertion_method, split_pages, ROOT


def gold(page_id):
    rels = json.load(open(os.path.join(ROOT, "data", "gold_assertions", f"{page_id}.json")))
    out = []
    for i, r in enumerate(rels):
        out.append({"id": f"{page_id}:M2:{i:03d}", "page_id": page_id, "type": r["type"],
                    "elements": r["elements"], "source": "M2", "gold_id": r.get("id")})
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="all")
    ap.add_argument("--pages", nargs="*")
    ap.add_argument("-j", type=int, default=16)
    a = ap.parse_args()
    pages = a.pages or split_pages(a.split)
    run_assertion_method("M2", {p: gold(p) for p in pages}, jobs=a.j)
