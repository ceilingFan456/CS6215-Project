"""Shared runner for VizAssert-based methods: verify an assertion set per page, turn counterexamples into bug reports.

Writes results/<method>/<page_id>/{assertions.json, verify.jsonl, bugs.json, cost.json} (interfaces §10).
"""
import json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from baseline.verify import verify_relations, DEFAULT_JOBS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def split_pages(split):
    s = json.load(open(os.path.join(ROOT, "configs", "split.json")))
    return s["dev"] + s["test"] if split == "all" else s[split]


def run_assertion_method(method, page_assertions, jobs=DEFAULT_JOBS, extra=None):
    """page_assertions: {page_id: [relation, ...]} (ids are filled in). Verifies everything in one parallel batch."""
    items = [(pid, rel) for pid, rels in page_assertions.items() for rel in rels]
    t0 = time.time()
    recs = verify_relations(items, jobs=jobs)
    wall = time.time() - t0
    by_page = {}
    for (pid, rel), rec in zip(items, recs):
        by_page.setdefault(pid, []).append((rel, rec))
    for pid, rels in page_assertions.items():
        d = os.path.join(ROOT, "results", method, pid)
        os.makedirs(d, exist_ok=True)
        pairs = by_page.get(pid, [])
        json.dump(rels, open(os.path.join(d, "assertions.json"), "w"), indent=1)
        with open(os.path.join(d, "verify.jsonl"), "w") as f:
            for _, rec in pairs:
                f.write(json.dumps(rec) + "\n")
        bugs = [{"page_id": pid, "type": rel["type"], "elements": rel["elements"],
                 "widths": [rec["cex_width"], rec["cex_width"]], "method": method,
                 "evidence": f"VizAssert counterexample at layout width {rec['cex_width']:.1f}px",
                 "assertion_id": rel["id"]}
                for rel, rec in pairs if rec["result"] == "cex"]
        json.dump(bugs, open(os.path.join(d, "bugs.json"), "w"), indent=1)
        n_err = sum(rec["result"] in ("error", "timeout") for _, rec in pairs)
        cost = {"method": method, "page_id": pid,
                "wall_seconds": round(sum(rec["seconds"] for _, rec in pairs), 1),  # sequential-equivalent time
                "solver_calls": len(pairs), "solver_seconds": round(sum(rec["seconds"] for _, rec in pairs), 1),
                "llm_calls": 0, "input_tokens": 0, "output_tokens": 0,
                "extra": {"assertions": len(rels), "cex": len(bugs), "errors": n_err, **((extra or {}).get(pid, {}))}}
        json.dump(cost, open(os.path.join(d, "cost.json"), "w"), indent=1)
        print(f"{method} {pid}: {len(rels)} assertions, {len(bugs)} cex, {n_err} errors/timeouts")
    print(f"{method}: batch wall time {wall:.0f}s")
    return by_page
