"""Apply the human's gold review (review/<page_id>.md) to data/gold_assertions/<page_id>.json.

Markup understood in review/<page_id>.md:
  * table row with `[x]` (or `[X]`) in the keep? column      -> relation deleted
  * table row containing `-> kind(a, b)` anywhere after the relation -> relation replaced by kind(a, b)
  * lines `- kind(a, b)` / `- kind(a)` under "## Missing relations" -> relation added
The original drafts are archived once to archive/gold_before_review/ and always used as the base (idempotent). Relations get
"reviewed_by_human": true. Run: python scripts/apply_review.py [page_id ...]   (default: all review files)
"""
import glob, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from method import vizassert_compile as vc
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = re.compile(r"(" + "|".join(vc.TYPES) + r")\(\s*([A-Za-z0-9_\-]+)\s*(?:,\s*([A-Za-z0-9_\-]+)\s*)?\)")

def rel_of(m, pid, why):
    els = [m.group(2)] + ([m.group(3)] if m.group(3) else [])
    return {"page_id": pid, "type": m.group(1), "elements": els, "rationale": why}

def apply(pid):
    md = open(os.path.join(ROOT, "review", f"{pid}.md")).read()
    gpath = os.path.join(ROOT, "data", "gold_assertions", f"{pid}.json")
    # Idempotent: row numbers in review/<pid>.md always refer to the ORIGINAL agent drafts, which are archived on the
    # first run; later runs start again from that archive (re-running after further review edits is safe).
    apath = os.path.join(ROOT, "archive", "gold_before_review", f"{pid}.json")
    if not os.path.exists(apath):
        os.makedirs(os.path.dirname(apath), exist_ok=True)
        shutil.copy(gpath, apath)
    gold = json.load(open(apath))
    ids = {e["id"] for e in json.load(open(os.path.join(ROOT, "data", "pages", pid, "dom.json")))}
    by_idx = {int(g["id"].rsplit(":", 1)[1]): g for g in gold}
    # relations the human explicitly decided on in the web UI (None = hand-edited .md: treat all as reviewed)
    sp = os.path.join(ROOT, "review", f"{pid}.state.json")
    explicit = {int(k) for k in json.load(open(sp)).get("decisions", {})} if os.path.exists(sp) else None
    out, log = [], []
    missing_part = md.split("## Missing relations", 1)
    for line in missing_part[0].splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*\[(.)\]\s*\|(.*)", line)
        if not m:
            continue
        i, mark, rest = int(m.group(1)), m.group(2), m.group(3)
        g = by_idx[i]
        if mark.lower() == "x":
            log.append(f"deleted {g['type']}{g['elements']}"); continue
        if "->" in rest:
            mm = REL.search(rest.split("->", 1)[1])
            if mm:
                new = rel_of(mm, pid, f"[human correction of #{i}] " + g["rationale"])
                log.append(f"corrected #{i} {g['type']}{g['elements']} -> {new['type']}{new['elements']}")
                g = {**g, **new}
        out.append({**g, "reviewed_by_human": (i in explicit) if explicit is not None else True})
    if len(missing_part) > 1:
        for line in missing_part[1].splitlines():
            mm = REL.search(line) if line.strip().startswith("-") else None
            if mm:
                out.append({**rel_of(mm, pid, "[added by human reviewer]"), "source": "gold", "drafted_by": "human",
                            "reviewed_by_human": True})
                log.append(f"added {mm.group(0)}")
    final, seen = [], set()
    for g in out:
        p = vc.validate(g, ids)
        if p:
            log.append(f"INVALID (skipped): {g['type']}{g['elements']}: {p}"); continue
        k = vc.canonical(g)
        if k in seen:
            continue
        seen.add(k)
        g["id"] = f"{pid}:gold:{len(final):03d}"
        final.append(g)
    json.dump(final, open(gpath, "w"), indent=1)
    print(pid, f"{len(gold)} -> {len(final)} relations;", "; ".join(log) or "no changes")
    return log

if __name__ == "__main__":
    def reviewed(pid):  # only pages the human actually reviewed (web UI state, or markup in the .md)
        if os.path.exists(os.path.join(ROOT, "review", f"{pid}.state.json")):
            return True
        md = open(os.path.join(ROOT, "review", f"{pid}.md")).read()
        return bool(re.search(r"^\|\s*\d+\s*\|\s*\[[xX]\]", md, re.M) or re.search(r"^\|\s*\d+\s*\|.*->", md, re.M)
                    or REL.search(md.split("## Missing relations", 1)[-1] if "## Missing relations" in md else ""))
    pids = sys.argv[1:] or [p for p in (os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(ROOT, "review", "p*.md"))))
                            if reviewed(p)]
    print("pages with a human review:", pids or "none")
    logs = {p: apply(p) for p in pids}
    json.dump(logs, open(os.path.join(ROOT, "logs", "gold_review_changes.json"), "w"), indent=1)
    # review statistics for the report (results/tables/review.json -> macros)
    stat = {"pages": len(pids), "explicit": 0, "kept": 0, "deleted": 0, "corrected": 0, "added": 0,
            "gt_reviewed": 0, "gt_total": 0}
    for p in pids:
        sp = os.path.join(ROOT, "review", f"{p}.state.json")
        st = json.load(open(sp)) if os.path.exists(sp) else {"decisions": {}, "added": []}
        a = os.path.join(ROOT, "archive", "gold_before_review", f"{p}.json")
        orig = json.load(open(a))
        gtp = os.path.join(ROOT, "data", "ground_truth", f"{p}.json")
        gt_ids = {g["id"] for g in json.load(open(gtp))} if os.path.exists(gtp) else set()
        red = {int(g["id"].rsplit(":", 1)[1]) for g in orig if g["id"] in gt_ids}
        dec = st.get("decisions", {})
        stat["explicit"] += len(dec)
        for d in dec.values():
            stat[{"keep": "kept", "delete": "deleted", "correct": "corrected"}.get(d.get("action"), "kept")] += 1
        stat["added"] += len(st.get("added", []))
        stat["gt_total"] += len(red)
        stat["gt_reviewed"] += len(red & {int(k) for k in dec})
    os.makedirs(os.path.join(ROOT, "results", "tables"), exist_ok=True)
    json.dump(stat, open(os.path.join(ROOT, "results", "tables", "review.json"), "w"), indent=1)
    print("review stats:", stat)
