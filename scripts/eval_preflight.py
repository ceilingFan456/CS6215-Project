"""Preflight statistics of generated pages (P8): pass rate per attempt, failure stages. -> results/tables/preflight.{md,json,tex}"""
import glob, json, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
recs = {os.path.basename(os.path.dirname(f)): json.load(open(f)) for f in sorted(glob.glob(os.path.join(ROOT, "data/pages/*/preflight.json")))}
n = len(recs)
passed_at = collections.Counter()
fails = collections.Counter()
examples = collections.defaultdict(list)
for pid, L in recs.items():
    for r in L:
        if not r["ok"]:
            fails[r["stage"]] += 1
            if len(examples[r["stage"]]) < 3:
                examples[r["stage"]].append({"page": pid, "attempt": r["attempt"], "error": (r.get("errors") or [""])[0][-400:]})
    if L[-1]["ok"]:
        passed_at[L[-1]["attempt"]] += 1
cum, rows = 0, []
for a in (1, 2, 3):
    cum += passed_at[a]
    rows.append((a, passed_at[a], cum, round(cum / n, 3)))
attempts = sum(len(L) for L in recs.values())
res = {"pages_generated": n, "references": len({p.split('_v')[0] for p in recs}), "attempts_total": attempts,
       "passed_by_attempt": rows, "failed_attempts_by_stage": dict(fails), "never_passed": n - cum, "examples": examples}
os.makedirs(os.path.join(ROOT, "results/tables"), exist_ok=True)
json.dump(res, open(os.path.join(ROOT, "results/tables/preflight.json"), "w"), indent=1)
md = [f"{n} generated pages ({res['references']} references x 2 variants), {attempts} generation attempts.", "",
      "| attempt | newly passing | cumulative | cumulative rate |", "|---|---|---|---|"]
md += [f"| {a} | {k} | {c} | {r:.2f} |" for a, k, c, r in rows]
md += ["", "Failed attempts by preflight stage: " + ", ".join(f"{k}: {v}" for k, v in fails.items())]
open(os.path.join(ROOT, "results/tables/preflight.md"), "w").write("\n".join(md) + "\n")
tex = ["\\begin{tabular}{rrrr}", "\\toprule", "Attempt & New passes & Cumulative & Rate \\\\", "\\midrule"]
tex += [f"{a} & {k} & {c} & {r:.2f} \\\\" for a, k, c, r in rows]
tex += ["\\bottomrule", "\\end{tabular}"]
open(os.path.join(ROOT, "results/tables/preflight.tex"), "w").write("\n".join(tex) + "\n")
print("\n".join(md))
for k, v in examples.items():
    print(k, [e["error"][-200:].replace("\n", " | ") for e in v[:2]])
