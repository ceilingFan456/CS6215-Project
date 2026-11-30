#!/usr/bin/env python3
"""Oracle relation checker (interfaces.md §3, §5, §6).

    check(relation, oracle) -> [[lo, hi], ...]   violating width intervals (sampled widths)

CLI:
    env/venv/bin/python scripts/oracle_check.py <oracle.json> <assertions.json>
    env/venv/bin/python scripts/oracle_check.py --ground-truth <page_id> | --all

Elements with no layout box at a width (display:none, recorded as null by the oracle)
cannot violate anything: the relation is counted as holding at that width.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORACLE_DIR = os.path.join(ROOT, "data", "oracle")
GOLD_DIR = os.path.join(ROOT, "data", "gold_assertions")
GT_DIR = os.path.join(ROOT, "data", "ground_truth")

TOL = 1.0
FULL = (320, 1920)
DESKTOP = (1024, 1920)
ARITY = {"non_overlap": 2, "contained": 2, "in_viewport": 1, "above": 2,
         "left_of": 2, "same_row": 2, "equal_width": 2}
RANGE = {"non_overlap": FULL, "contained": FULL, "in_viewport": FULL, "above": FULL,
         "left_of": DESKTOP, "same_row": DESKTOP, "equal_width": DESKTOP}


class OracleError(Exception):
    pass


def holds(rtype, boxes, vw):
    """boxes = list of [L,T,R,B] (one per element), vw = layout viewport width."""
    if rtype == "non_overlap":
        (la, ta, ra, ba), (lb, tb, rb, bb) = boxes
        return ra <= lb + TOL or rb <= la + TOL or ba <= tb + TOL or bb <= ta + TOL
    if rtype == "contained":
        (la, ta, ra, ba), (lp, tp, rp, bp) = boxes
        return la >= lp - TOL and ta >= tp - TOL and ra <= rp + TOL and ba <= bp + TOL
    if rtype == "in_viewport":
        (la, ta, ra, ba), = boxes
        return la >= -TOL and ra <= vw + TOL
    if rtype == "above":
        (la, ta, ra, ba), (lb, tb, rb, bb) = boxes
        return ba <= tb + TOL
    if rtype == "left_of":
        (la, ta, ra, ba), (lb, tb, rb, bb) = boxes
        return ra <= lb + TOL
    if rtype == "same_row":
        (la, ta, ra, ba), (lb, tb, rb, bb) = boxes
        return ta < bb - TOL and tb < ba - TOL
    if rtype == "equal_width":
        (la, ta, ra, ba), (lb, tb, rb, bb) = boxes
        return abs((ra - la) - (rb - lb)) <= TOL
    raise OracleError("unknown relation type %r" % rtype)


def violating_widths(relation, oracle):
    rtype = relation["type"]
    if rtype not in ARITY:
        raise OracleError("unknown relation type %r in %s" % (rtype, relation.get("id")))
    elems = list(relation["elements"])
    if len(elems) != ARITY[rtype]:
        raise OracleError("%s expects %d elements, got %r (%s)" % (rtype, ARITY[rtype], elems, relation.get("id")))
    missing = [e for e in elems if e not in oracle["boxes"]]
    if missing:
        raise OracleError("element id(s) %s not found in oracle for page %s (relation %s)"
                          % (missing, oracle.get("page_id"), relation.get("id", relation)))
    lo, hi = RANGE[rtype]
    bad = []
    for w in oracle["widths"]:
        if w < lo or w > hi:
            continue
        k = str(w)
        bs = [oracle["boxes"][e].get(k) for e in elems]
        if any(b is None for b in bs):
            continue  # element has no layout box (display:none) at this width
        if not holds(rtype, bs, oracle["vw"][k]):
            bad.append(w)
    return bad


def merge(widths_bad, all_widths):
    """Merge violating sample widths that are consecutive in the sample grid."""
    idx = {w: i for i, w in enumerate(all_widths)}
    out = []
    for w in widths_bad:
        if out and idx[w] == idx[out[-1][1]] + 1:
            out[-1][1] = w
        else:
            out.append([w, w])
    return out


def check(relation, oracle):
    return merge(violating_widths(relation, oracle), sorted(oracle["widths"]))


def load_oracle(page_id):
    p = os.path.join(ORACLE_DIR, page_id + ".json")
    if not os.path.exists(p):
        raise OracleError("no oracle file %s (run scripts/oracle.py %s)" % (p, page_id))
    with open(p) as f:
        return json.load(f)


def ground_truth(page_id):
    """Write data/ground_truth/<page_id>.json = gold relations with a non-empty violation."""
    with open(os.path.join(GOLD_DIR, page_id + ".json")) as f:
        gold = json.load(f)
    oracle = load_oracle(page_id)
    out = []
    for rel in gold:
        if rel.get("page_id", page_id) != page_id:
            raise OracleError("gold relation %s belongs to page %s" % (rel.get("id"), rel.get("page_id")))
        iv = check(rel, oracle)
        if iv:
            r = dict(rel)
            r["widths"] = iv
            out.append(r)
    os.makedirs(GT_DIR, exist_ok=True)
    with open(os.path.join(GT_DIR, page_id + ".json"), "w") as f:
        json.dump(out, f, indent=1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("oracle", nargs="?")
    ap.add_argument("assertions", nargs="?")
    ap.add_argument("--ground-truth", metavar="PAGE_ID|--all", nargs="?", const="__all__")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    if a.ground_truth is not None or a.all:
        if a.all or a.ground_truth == "__all__":
            pids = sorted(f[:-5] for f in os.listdir(GOLD_DIR) if f.endswith(".json")) if os.path.isdir(GOLD_DIR) else []
        else:
            pids = [a.ground_truth]
        for pid in pids:
            try:
                gt = ground_truth(pid)
                n = len(json.load(open(os.path.join(GOLD_DIR, pid + ".json"))))
                print("%s: %d/%d gold relations violated" % (pid, len(gt), n))
            except OracleError as e:
                print("%s: ERROR %s" % (pid, e), file=sys.stderr)
        return
    if not (a.oracle and a.assertions):
        ap.error("need <oracle.json> <assertions.json>, or --ground-truth")
    oracle = json.load(open(a.oracle))
    rels = json.load(open(a.assertions))
    if isinstance(rels, dict):
        rels = [rels]
    for rel in rels:
        try:
            iv = check(rel, oracle)
            status = "VIOLATED " + json.dumps(iv) if iv else "holds"
        except OracleError as e:
            status = "ERROR " + str(e)
        print("%-28s %-12s %-40s %s" % (rel.get("id", ""), rel["type"], ",".join(rel["elements"]), status))


if __name__ == "__main__":
    main()
