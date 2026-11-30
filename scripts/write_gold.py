"""Turn the gold-drafting workflow result (logs/gold_drafting/workflow_result_v1.json) into
data/gold_assertions/<page_id>.json and human-readable review/<page_id>.md (no method outputs in review/)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from method import vizassert_compile as vc
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "logs/gold_drafting/workflow_result_v1.json")))["result"]
split = json.load(open(os.path.join(ROOT, "configs/split.json")))
for page in res:
    pid = page["pid"]
    ids = {e["id"] for e in json.load(open(os.path.join(ROOT, "data/pages", pid, "dom.json")))}
    seen, out, bad = set(), [], []
    for r in page["final"]["relations"]:
        r = {"type": r["type"], "elements": r["elements"], "rationale": r["rationale"]}
        p = vc.validate(r, ids)
        k = vc.canonical(r)
        if p:
            bad.append((r, p)); continue
        if k in seen:
            continue
        seen.add(k)
        out.append({"id": f"{pid}:gold:{len(out):03d}", "page_id": pid, **r, "source": "gold", "drafted_by": "agent",
                    "reviewed_by_human": False})
    json.dump(out, open(os.path.join(ROOT, "data/gold_assertions", f"{pid}.json"), "w"), indent=1)
    if pid in split["test"]:
        ref = pid[1:].split("_v")[0]
        L = [f"# Gold relations for {pid} (TEST page, category: {split['categories'][pid]}) — DRAFT, LLM-written, to be reviewed",
             "", f"- Reference screenshot (the design intent): `data/reference/{ref}.png`",
             f"- Generated page at 1280 px (to identify ids): `data/renders/{pid}/w1280.png`; element list: `data/pages/{pid}/dom.json`",
             f"- Machine-readable file: `data/gold_assertions/{pid}.json` (edit there, or mark lines below and run scripts/apply_review.py)",
             "- Semantics: `configs/interfaces.md` §3; drafting rules: `configs/gold_guidelines.md`.",
             "- Review: put `[x]` = delete, or write a correction after `->`. Add missing relations at the end.", "",
             f"Drafters proposed {page['drafts']} relations; the reviewing step kept/added {len(out)}.", "",
             "| # | keep? | relation | rationale (what the reference shows) |", "|---|---|---|---|"]
        for i, r in enumerate(out):
            L.append(f"| {i} | [ ] | `{r['type']}({', '.join(r['elements'])})` | {r['rationale'].replace('|', '/')} |")
        L += ["", "## Missing relations (add here)", "", "- "]
        open(os.path.join(ROOT, "review", f"{pid}.md"), "w").write("\n".join(L) + "\n")
    print(pid, len(out), "relations", ("INVALID dropped: %s" % bad) if bad else "")
