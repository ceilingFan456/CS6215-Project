"""Batch VizAssert verifier for typed relations (interfaces §4).

    python baseline/verify.py <page_id> <assertions.json> --out <verify.jsonl> [-j N]

Library use: `verify_relations([(page_id, relation), ...], jobs=N)` -> list of verifier records in input order.
Each relation is compiled with method/vizassert_compile.py and checked over its type's width range.
Results are cached in cache/solver/ (keyed by assertion text + page capture hash + range).
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from baseline import cassius
from method import vizassert_compile as vc

ROOT = cassius.ROOT
DEFAULT_JOBS = int(os.environ.get("VERIFY_JOBS", "16"))


def page_rkt(page_id):
    return os.path.join(ROOT, "data", "pages", page_id, f"{page_id}.rkt")


def verify_one(page_id, rel, rkt=None, problem=None):
    name, text = vc.compile(rel, "t")
    rng = vc.wrange(rel)
    r = cassius.verify(text, name, rkt or page_rkt(page_id), problem or page_id, wrange=rng)
    res = {"holds": "holds", "verified": "holds", "counterexample": "cex"}.get(r["status"], r["status"])
    return {"assertion_id": rel.get("id"), "result": res, "cex_width": r["layout_width"],
            "view_width": r["view_width"], "cex_boxes": r.get("cex_boxes", {}), "seconds": r["seconds"], "range": list(rng), "cached": r["cached"],
            "solver_output_tail": r["output"][-2500:] if res in ("cex", "error") else ""}


def verify_relations(items, jobs=DEFAULT_JOBS):
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(lambda it: verify_one(*it), items))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("page_id")
    ap.add_argument("assertions")
    ap.add_argument("--out", required=True)
    ap.add_argument("-j", type=int, default=DEFAULT_JOBS)
    ap.add_argument("--rkt", help="override capture file (default data/pages/<id>/<id>.rkt)")
    ap.add_argument("--problem", help="override Cassius problem name (default page_id)")
    a = ap.parse_args()
    rels = json.load(open(a.assertions))
    with ThreadPoolExecutor(max_workers=a.j) as ex:
        recs = list(ex.map(lambda r: verify_one(a.page_id, r, a.rkt, a.problem), rels))
    with open(a.out, "w") as f:
        for rec in recs:
            f.write(json.dumps(rec) + "\n")
    for rel, rec in zip(rels, recs):
        print(f"{rec['result']:8s} {rec['cex_width'] or '':>10} {rec['seconds']:6.1f}s  {rel['type']} {rel['elements']}")
