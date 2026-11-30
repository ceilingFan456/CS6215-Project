"""Fidelity of the formal model: VizAssert verdict vs. browser oracle, for every relation any VizAssert-based
method verified (M1, M2, M4, M4nr; de-duplicated by (page, canonical relation)).

  solver cex   & oracle violated  -> agree (true alarm)
  solver cex   & oracle holds     -> solver false alarm (model mismatch, or violation only between 8-px samples)
  solver holds & oracle violated  -> solver miss
  solver holds & oracle holds     -> agree

Also: is the counterexample width inside (±16 px) an oracle-violating interval?
Writes results/tables/fidelity.{md,json}.
"""
import glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from oracle_check import check, load_oracle
from method import vizassert_compile as vc

rows = {}
for m in ["M1", "M2", "M4", "M4nr"]:
    for d in sorted(glob.glob(os.path.join(ROOT, "results", m, "p*"))):
        pid = os.path.basename(d)
        if not os.path.exists(os.path.join(d, "verify.jsonl")):
            continue
        rels = {r["id"]: r for r in json.load(open(os.path.join(d, "assertions.json")))}
        for line in open(os.path.join(d, "verify.jsonl")):
            v = json.loads(line)
            r = rels.get(v["assertion_id"])
            if r is None or v["result"] not in ("holds", "cex"):
                continue
            key = (pid,) + vc.canonical({**r, "page_id": None})[1:]
            rows.setdefault(key, {"page": pid, "rel": r, "solver": v["result"], "cex_width": v["cex_width"], "methods": set()})
            rows[key]["methods"].add(m)
oracles = {}
cm = {"cex/violated": 0, "cex/holds": 0, "holds/violated": 0, "holds/holds": 0}
width_ok, width_n, examples = 0, 0, {"cex/holds": [], "holds/violated": []}
for key, row in rows.items():
    pid = row["page"]
    if pid not in oracles:
        oracles[pid] = load_oracle(pid)
    iv = check(row["rel"], oracles[pid])
    o = "violated" if iv else "holds"
    k = f"{row['solver']}/{o}"
    cm[k] += 1
    if row["solver"] == "cex" and iv:
        width_n += 1
        w = row["cex_width"]
        width_ok += any(lo - 16 <= w <= hi + 16 for lo, hi in iv)
    if k in examples and len(examples[k]) < 15:
        examples[k].append({"page": pid, "type": row["rel"]["type"], "elements": row["rel"]["elements"],
                            "cex_width": row["cex_width"], "oracle_intervals": iv, "methods": sorted(row["methods"])})
n = sum(cm.values())
res = {"relations": n, "confusion": cm,
       "agreement": round((cm["cex/violated"] + cm["holds/holds"]) / max(1, n), 4),
       "solver_alarm_precision": round(cm["cex/violated"] / max(1, cm["cex/violated"] + cm["cex/holds"]), 4),
       "solver_recall": round(cm["cex/violated"] / max(1, cm["cex/violated"] + cm["holds/violated"]), 4),
       "cex_width_inside_oracle_interval": [width_ok, width_n], "examples": examples}
os.makedirs(os.path.join(ROOT, "results", "tables"), exist_ok=True)
json.dump(res, open(os.path.join(ROOT, "results", "tables", "fidelity.json"), "w"), indent=1)
md = ["| | oracle: violated | oracle: holds |", "|---|---|---|",
      f"| VizAssert: counterexample | {cm['cex/violated']} | {cm['cex/holds']} |",
      f"| VizAssert: verified | {cm['holds/violated']} | {cm['holds/holds']} |", "",
      f"{n} distinct relations; agreement {res['agreement']:.3f}; cex width inside an oracle-violating interval (±16 px): {width_ok}/{width_n}"]
open(os.path.join(ROOT, "results", "tables", "fidelity.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md))
for k, ex in examples.items():
    print(k, json.dumps(ex[:6]))
