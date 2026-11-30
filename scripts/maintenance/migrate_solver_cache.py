"""One-off maintenance (2026-11-30): make solver-cache keys independent of the local checkout path.

Before: page_hash = sha256(raw .rkt bytes); the capture files contain the absolute local path in their :url lines.
After:  page_hash = sha256(.rkt text with the repository root replaced by "<REPO>")  (baseline/cassius.py::page_hash).
For every relation that any run verified (results/*/assertions.json, results/dev_iterations, archive), recompute the
old and new cache keys and rename the cache files. Must run BEFORE the .rkt files are sanitized.
"""
import glob, hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from method import vizassert_compile as vc
C = os.path.join(ROOT, "cache", "solver")

def key(text, name, ph, problem, rng):
    return hashlib.sha256(json.dumps([text, name, ph, problem, list(rng)]).encode()).hexdigest()

rels = {}
for f in glob.glob(os.path.join(ROOT, "results", "**", "assertions.json"), recursive=True) + \
         glob.glob(os.path.join(ROOT, "archive", "**", "assertions.json"), recursive=True) + \
         glob.glob(os.path.join(ROOT, "data", "gold_assertions", "*.json")):
    for r in json.load(open(f)):
        pid = r.get("page_id") or os.path.basename(f)[:-5]
        rels[(pid,) + vc.canonical({**r, "page_id": None})[1:] + (json.dumps(r["elements"]),)] = (pid, r)
moved = missing = 0
hashes = {}
for (pid, r) in rels.values():
    rkt = os.path.join(ROOT, "data", "pages", pid, f"{pid}.rkt")
    if pid not in hashes:
        raw = open(rkt, "rb").read()
        hashes[pid] = (hashlib.sha256(raw).hexdigest()[:16],
                       hashlib.sha256(raw.decode().replace(ROOT, "<REPO>").encode()).hexdigest()[:16])
    old, new = hashes[pid]
    name, text = vc.compile(r, "t")
    rng = vc.wrange(r)
    ko, kn = key(text, name, old, pid, rng), key(text, name, new, pid, rng)
    for ext in (".json", ".vizassert"):
        src, dst = os.path.join(C, ko + ext), os.path.join(C, kn + ext)
        if os.path.exists(src) and not os.path.exists(dst):
            os.rename(src, dst); moved += ext == ".json"
        elif not os.path.exists(dst) and ext == ".json":
            missing += 1
print(f"relations {len(rels)}, cache entries moved {moved}, not found {missing}")
