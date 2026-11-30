"""Thin Python wrapper around the (patched) Cassius/VizAssert command line.

All three methods that use VizAssert (M1, M2, M4) go through `verify()` here, so they share
one solver configuration: Z3 4.8.8, font size fixed at 16px, window height 800-1080 (Cassius
default), window width given per assertion (default 320-1920 px).
"""
import os, re, subprocess, time, hashlib, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASSIUS = os.path.join(ROOT, "third_party", "Cassius")
ENVD = os.path.join(ROOT, "env")
SOLVER_CACHE = os.path.join(ROOT, "cache", "solver")
os.makedirs(SOLVER_CACHE, exist_ok=True)


def _env(extra=None):
    e = dict(os.environ)
    e["PATH"] = ":".join([f"{ENVD}/bin", f"{ENVD}/racket/bin", f"{ENVD}/firefox",
                          f"{ENVD}/node/node_modules/.bin", f"{ENVD}/venv/bin", e.get("PATH", "")])
    if extra:
        e.update(extra)
    return e


def capture(html_path, out_rkt, timeout=300):
    """Capture a local HTML file with Firefox at 1280px into Cassius format. Problem name = file stem."""
    t0 = time.time()
    p = subprocess.run([f"{ENVD}/venv/bin/python", "capture/capture.py", os.path.abspath(html_path),
                        "--output", os.path.abspath(out_rkt)], cwd=CASSIUS, env=_env(),
                       capture_output=True, text=True, timeout=timeout)
    ok = p.returncode == 0 and "Captured 1/1" in p.stderr
    return ok, (p.stdout + p.stderr)[-3000:], time.time() - t0


def accept(rkt, name, timeout=900):
    t0 = time.time()
    try:
        p = subprocess.run(["racket", "src/run.rkt", "accept", os.path.abspath(rkt), name], cwd=CASSIUS,
                           env=_env(), capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return False, "TIMEOUT", time.time() - t0
    return ("Accepted!" in out), out, time.time() - t0


def _page_hash(rkt):
    """Hash of the capture file with the local checkout path normalized (captures embed file:// URLs), so cache
    keys do not depend on where the repository is cloned (scripts/maintenance/migrate_solver_cache.py)."""
    return hashlib.sha256(open(rkt, "rb").read().decode().replace(ROOT, "<REPO>").encode()).hexdigest()[:16]


VIEW_RE = re.compile(r"\[VIEW[^\]]*?:w ([0-9./e+-]+)")
ROOTBLOCK_RE = re.compile(r"\[BLOCK :elt 0 [^\]]*?:w ([0-9./e+-]+)")


def _num(s):
    if "/" in s:
        a, b = s.split("/")
        return float(a) / float(b)
    return float(s)


def verify(assertion_text, test_name, rkt, problem, wrange=(320, 1920), timeout=int(os.environ.get("SOLVER_TIMEOUT", "300"))):
    """Run `racket src/run.rkt assertion`. Results are cached by content hash (assertion text, page file, range).

    Returns dict(status in {verified, counterexample, error, timeout}, view_width, layout_width, seconds, output).
    `layout_width` is the width of the root <html> block in the counterexample (= window width minus the
    modelled scrollbar); it is the number we report as the counterexample width.
    """
    page_hash = _page_hash(rkt)
    key = hashlib.sha256(json.dumps([assertion_text, test_name, page_hash, problem, list(wrange)]).encode()).hexdigest()
    cpath = os.path.join(SOLVER_CACHE, key + ".json")
    if os.path.exists(cpath):
        r = json.load(open(cpath))
        if not (r["status"] == "counterexample" and "cex_boxes" not in r):  # old entries lack cex geometry
            r["cached"] = True
            return r
    afile = os.path.join(SOLVER_CACHE, key + ".vizassert")
    with open(afile, "w") as f:
        f.write(assertion_text)
    t0 = time.time()
    extra = {"CASSIUS_RANGE_W": f"{wrange[0]} {wrange[1]}", "CASSIUS_RANGE_FS": "16 16"}
    try:
        p = subprocess.run(["racket", "src/run.rkt", "assertion", afile, test_name, os.path.abspath(rkt), problem],
                           cwd=CASSIUS, env=_env(extra), capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        if "Counterexample found" in out:
            status = "counterexample"
        elif "Verified." in out:
            status = "verified"
        else:
            status = "error"
    except subprocess.TimeoutExpired:
        out, status = "TIMEOUT", "timeout"
    secs = time.time() - t0
    vw = VIEW_RE.search(out) if status == "counterexample" else None
    lw = ROOTBLOCK_RE.search(out) if status == "counterexample" else None
    from method.capture_parse import cex_boxes
    r = {"status": status, "seconds": round(secs, 2),
         "cex_boxes": cex_boxes(out) if status == "counterexample" else {},
         "view_width": _num(vw.group(1)) if vw else None,
         "layout_width": _num(lw.group(1)) if lw else None,
         "output": out[-6000:], "range": list(wrange)}
    with open(cpath, "w") as f:
        json.dump(r, f, indent=1)
    r["cached"] = False
    return r


# ---------------------------------------------------------------- CSS whitelist scan (pitfalls P6, P7)
FORBIDDEN = [
    (r"display\s*:\s*(inline-)?(flex|grid)", "display flex/grid is not modelled by Cassius (P6: silently wrong)"),
    (r"display\s*:\s*(inline-)?table", "display table is not supported"),
    (r"\d(\.\d+)?\s*(rem|vh|vw|vmin|vmax|ch|ex|em)\b", "only px and % units are allowed (rem/em/vh/vw/... are not)"),
    (r"position\s*:\s*(sticky|fixed)", "position sticky/fixed is not allowed (use static/relative/absolute)"),
    (r"calc\s*\(", "calc() is not allowed"),
    (r"var\s*\(|--[a-zA-Z]", "CSS variables are not allowed"),
    (r"@media|@import|@font-face|@supports|@keyframes", "at-rules (@media, @import, @font-face, ...) are not allowed"),
    (r"(?<![-\w])(transform|transition|animation)\s*:", "transform/transition/animation are not allowed"),
    (r"<script", "<script> is not allowed"),
    (r"<img|<svg|<video|<iframe|<canvas|<input|<textarea|<select|<button|<table", "replaced/form/table elements are not allowed; use styled <div>s"),
    (r"(column-count|columns)\s*:", "CSS multi-column is not allowed"),
    (r"(min|max)\(|clamp\(", "min()/max()/clamp() are not allowed"),
]


def css_scan(html):
    problems = []
    low = html.lower()
    for pat, msg in FORBIDDEN:
        m = re.search(pat, low)
        if m:
            problems.append(f"{msg} (found `{low[max(0, m.start() - 20):m.end() + 10].strip()}`)")
    return problems
