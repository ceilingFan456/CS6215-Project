"""Appendix table: what M4 wrote and decided on one test page (p14268_v1) -> report/figs/m4_example.tex"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pid = "p14268_v1"
d = os.path.join(ROOT, "results", "M4", pid)
rels = {r["id"]: r for r in json.load(open(os.path.join(d, "assertions.json")))}
ver = [json.loads(l) for l in open(os.path.join(d, "verify.jsonl"))]
trace = json.load(open(os.path.join(d, "trace.json")))
verdict = {j["assertion"]["id"]: j for r in trace["rounds"] for j in r["judgments"]}
gt = {(g["type"], tuple(g["elements"])) for g in json.load(open(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json")))}
rows = []
cex = [v for v in ver if v["result"] == "cex"]
holds = [v for v in ver if v["result"] == "holds"][:4]
for v in cex + holds:
    r = rels[v["assertion_id"]]
    rule = f'{r["type"]}({", ".join(r["elements"])})'.replace("_", r"\_")
    if v["result"] == "holds":
        sol, fin = "proved for all widths", "--"
    else:
        sol = f'counterexample at {v["cex_width"]:.0f}\\,px'
        j = verdict.get(r["id"], {})
        fin = {"real_bug": "reported as bug", "spurious": "dropped (not in Firefox)", "wrong_assertion": "rule fixed/dropped"}.get(j.get("verdict"), "?")
    tag = r" $\checkmark$" if (r["type"], tuple(r["elements"])) in gt else ""
    rows.append(f"\\texttt{{{rule}}} & {sol} & {fin}{tag} \\\\")
n_hold = sum(v["result"] == "holds" for v in ver)
tex = [r"\begin{tabular}{@{}lll@{}}", r"\toprule", r"Rule written by the LLM & VizAssert & Final \\", r"\midrule"] + rows + [
    r"\midrule", f"\\multicolumn{{3}}{{@{{}}l}}{{\\dots\\ and {n_hold - len(holds)} more rules proved for all widths ({len(ver)} rules in total)}} \\\\",
    r"\bottomrule", r"\end{tabular}"]
open(os.path.join(ROOT, "report", "figs", "m4_example.tex"), "w").write("\n".join(tex) + "\n")
print("\n".join(rows)); print(len(ver), "rules,", n_hold, "hold")
