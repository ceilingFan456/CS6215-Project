"""M1 — symbolic baseline: VizAssert + GENERIC assertions (no page-specific knowledge).

The generic properties (same spirit as VizAssert's bundled `no-horizontal-scroll` / `overlapping-text`,
but with our separating-axis non-overlap, P5) are instantiated mechanically over every element with an id:
  * in_viewport(E)               for every element E
  * contained(E, P)              for every element E whose nearest id'd ancestor is P
  * non_overlap(A, B)            for every pair of siblings A, B (same nearest id'd ancestor)

    python baseline/run_m1.py --split all|dev|test  [--pages p1 p2 ...]
"""
import argparse, itertools, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from baseline.runner import run_assertion_method, split_pages
from method.dom_static import page_structure


def generic_assertions(page_id):
    els = page_structure(page_id)
    rels = []
    for e in els:
        rels.append({"type": "in_viewport", "elements": [e["id"]]})
    for e in els:
        if e["parent_id"]:
            rels.append({"type": "contained", "elements": [e["id"], e["parent_id"]]})
    groups = {}
    for e in els:
        groups.setdefault(e["parent_id"], []).append(e["id"])
    for _, kids in groups.items():
        for a, b in itertools.combinations(kids, 2):
            rels.append({"type": "non_overlap", "elements": [a, b]})
    for i, r in enumerate(rels):
        r.update(id=f"{page_id}:M1:{i:03d}", page_id=page_id, source="M1")
    return rels


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="all")
    ap.add_argument("--pages", nargs="*")
    ap.add_argument("-j", type=int, default=16)
    a = ap.parse_args()
    pages = a.pages or split_pages(a.split)
    run_assertion_method("M1", {p: generic_assertions(p) for p in pages}, jobs=a.j)
