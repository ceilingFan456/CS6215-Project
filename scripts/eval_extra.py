"""Extra analyses for the report (D21): solver time distribution, M4 false-negative breakdown, synthesis saturation.
-> results/tables/extra.json (macros are emitted by scripts/make_macros.py)."""
import glob, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "scripts"))
import eval as E
from method import vizassert_compile as vc

split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
res = {}
# 1. solver time over all distinct queries (cache entries = first execution of each query)
secs, status = [], {}
for f in glob.glob(os.path.join(ROOT, "cache", "solver", "*.json")):
    r = json.load(open(f))
    secs.append(r["seconds"]); status[r["status"]] = status.get(r["status"], 0) + 1
secs.sort()
res["solver"] = {"queries": len(secs), "median_s": round(statistics.median(secs), 1), "p90_s": round(secs[int(.9 * len(secs))], 1),
                 "max_s": round(secs[-1], 1), "over_120": sum(s > 120 for s in secs), "status": status,
                 "timeouts": status.get("timeout", 0), "errors": status.get("error", 0)}
# 2. M4 FN breakdown on test pages
dom_parent = {}


def related(pid, a, b):
    """True iff a is an ancestor or descendant of b in the page's id'd DOM tree (granularity mismatch)."""
    if pid not in dom_parent:
        dom_parent[pid] = {e["id"]: e["parent_id"] for e in json.load(open(os.path.join(ROOT, "data", "pages", pid, "dom.json")))}
    P = dom_parent[pid]
    def anc(x):
        out = set()
        while P.get(x):
            x = P[x]; out.add(x)
        return out
    return a in anc(b) or b in anc(a)
fnb = {"coverage": [], "granularity": [], "masked": [], "width_mismatch": []}
sat = 0
for pid in split["test"]:
    gt = json.load(open(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json")))
    reps = json.load(open(os.path.join(ROOT, "results", "M4", pid, "bugs.json")))
    rels = json.load(open(os.path.join(ROOT, "results", "M4", pid, "assertions.json")))
    trace = json.load(open(os.path.join(ROOT, "results", "M4", pid, "trace.json")))
    cost = json.load(open(os.path.join(ROOT, "results", "M4", pid, "cost.json")))
    sat += cost["extra"]["assertions_initial"] >= 40
    mt = E.match_page(gt, reps, pid)
    keys = {vc.canonical({**r, "page_id": None}) for r in rels}
    dropped = {vc.canonical({**r, "page_id": None}): r for r in trace["dropped"]}
    for g, i in zip(gt, mt["gt_match"]):
        if i is not None:
            continue
        k = vc.canonical({**g, "page_id": None})
        item = {"page": pid, "type": g["type"], "elements": g["elements"]}
        if k in dropped:
            fnb["masked"].append(item)
        elif k in keys:
            fnb["width_mismatch"].append(item)
        elif any(r["type"] == g["type"] and len(r["elements"]) == len(g["elements"]) and
                 all(a == b or related(pid, a, b) for a, b in zip(r["elements"], g["elements"])) and
                 r["elements"] != g["elements"] for r in rels):
            fnb["granularity"].append(item)
        else:
            fnb["coverage"].append(item)
res["m4_fn"] = {k: len(v) for k, v in fnb.items()}
res["m4_fn_items"] = fnb
res["m4_synthesis_saturated_pages"] = {"test": sat, "test_pages": len(split["test"])}
# 3. Are there violations invisible at M3's four widths among ALL relations any VizAssert method checked?
from oracle_check import check, load_oracle
S4, seen, viol, off = [320, 768, 1280, 1920], set(), 0, []
for m in ["M1", "M2", "M4"]:
    for pid in split["dev"] + split["test"]:
        o = load_oracle(pid)
        for r in json.load(open(os.path.join(ROOT, "results", m, pid, "assertions.json"))):
            k = (pid,) + vc.canonical({**r, "page_id": None})[1:]
            if k in seen:
                continue
            seen.add(k)
            iv = check(r, o)
            if iv:
                viol += 1
                if not any(lo - 8 <= w <= hi + 8 for lo, hi in iv for w in S4):
                    off.append([pid, r["type"], r["elements"], iv])
res["all_relations"] = {"distinct_checked": len(seen), "violated": viol, "off_sample": len(off), "off_sample_items": off}
json.dump(res, open(os.path.join(ROOT, "results", "tables", "extra.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "m4_fn_items"}, indent=1))
for k, v in fnb.items():
    print(k, [(x["page"], x["type"], x["elements"]) for x in v])
