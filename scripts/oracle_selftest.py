#!/usr/bin/env python3
"""Oracle self-tests.

    env/venv/bin/python scripts/oracle_selftest.py

1. baseline/testpages/sidebar.html: #side (float, 300px) / #main (margin-left: 40%):
   non_overlap(side, main) must be violated exactly for VW < 750 -> [[320, 744]].
2. vw == iframe width at every sampled width (incl. < 500 px, pitfall P9).
3. Media queries are re-evaluated when the iframe is resized in place: boxes from the
   single-load/resize sweep equal boxes from a fresh load at that width.
4. check() raises a clear error for a missing element id; interval merging.

P9 sanity check (iframe vs real window), appends nothing, prints a markdown table:
    env/venv/bin/python scripts/oracle_selftest.py --sanity <page_id|path.html> ... [--widths 640,1024,1280]
For each page/width the real Firefox window is resized until the top-level
documentElement.clientWidth == target (and innerHeight ~= 3000, to match vh), the
border boxes of all id'd elements are read, and compared with the iframe oracle.
"""
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle import ROOT, FramedPage, make_driver, oracle_for_html  # noqa: E402
from oracle_check import OracleError, check, merge  # noqa: E402

MQ_PAGE = """<!DOCTYPE html><html><head><style>
body { margin: 0 }
#a { float: left; width: 50%; height: 100px }
#b { float: left; width: 50%; height: 100px }
@media (max-width: 799px) { #a, #b { float: none; width: auto } }
@media (min-width: 1200px) { #a { width: 30% } }
</style></head><body><div id="a">A</div><div id="b">B</div>
<span id="s">inline text that will wrap at narrow widths, inline text that will wrap</span></body></html>"""


JS_REAL_BOXES = r"""
var out = {}, sx = window.scrollX, sy = window.scrollY;
Array.prototype.forEach.call(document.querySelectorAll('[id]'), function(e) {
  if (e.getClientRects().length === 0) { out[e.id] = null; return; }
  var r = e.getBoundingClientRect();
  out[e.id] = [r.left + sx, r.top + sy, r.right + sx, r.bottom + sy];
});
return {vw: document.documentElement.clientWidth, ih: window.innerHeight, boxes: out};
"""


def real_window_boxes(drv, html_path, target, inner_h=3000):
    drv.get("file://" + os.path.abspath(html_path))
    ww, wh = target, inner_h
    for _ in range(8):
        drv.set_window_size(ww, wh)
        m = drv.execute_script("return [document.documentElement.clientWidth, window.innerHeight];")
        if m[0] == target and abs(m[1] - inner_h) <= 1:
            break
        ww += target - m[0]
        wh += inner_h - m[1]
    res = drv.execute_script(JS_REAL_BOXES)
    return res


def sanity(pages, widths):
    from oracle import page_html_path
    drv = make_driver()
    rows = []
    try:
        for page in pages:
            path = page if page.endswith(".html") else page_html_path(page)
            t0 = time.time()
            oracle, _, _ = oracle_for_html(drv, path, page)
            t_oracle = time.time() - t0
            page_max, worst = 0.0, None
            for w in widths:
                t1 = time.time()
                real = real_window_boxes(drv, path, w)
                t_real = time.time() - t1
                if real["vw"] != w:
                    print("WARN %s: real window clientWidth %s != %d" % (page, real["vw"], w))
                n, mx, arg = 0, 0.0, None
                for eid, b in real["boxes"].items():
                    o = oracle["boxes"][eid][str(w)]
                    if (b is None) != (o is None):
                        mx, arg = float("inf"), eid
                        continue
                    if b is None:
                        continue
                    n += 1
                    dd = max(abs(x - y) for x, y in zip(b, o))
                    if dd > mx:
                        mx, arg = dd, eid
                rows.append((page, w, real["vw"], real["ih"], n, mx, arg, t_real))
                if mx >= page_max:
                    page_max, worst = mx, (w, arg)
            print("%s: oracle sweep (201 widths) %.2fs; max |iframe - window| = %.3f px (at %s)"
                  % (page, t_oracle, page_max, worst), flush=True)
    finally:
        drv.quit()
    print()
    print("| page | width | real clientWidth | real innerHeight | #boxes | max abs diff (px) | worst id | real-window s |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print("| %s | %d | %s | %s | %d | %.3f | %s | %.2f |" % (r[0], r[1], r[2], r[3], r[4], r[5], r[6] if r[5] else "-", r[7]))
    return rows


def main():
    if "--sanity" in sys.argv:
        args = [a for a in sys.argv[1:] if a != "--sanity"]
        widths = [640, 800, 1024, 1280, 1920]
        if "--widths" in args:
            i = args.index("--widths")
            widths = [int(x) for x in args[i + 1].split(",")]
            del args[i:i + 2]
        rows = sanity(args, widths)
        sys.exit(0 if all(r[5] <= 0.5 for r in rows) else 1)
    fails = []

    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            fails.append(msg)

    drv = make_driver()
    try:
        # 1 + 2: sidebar
        sb = os.path.join(ROOT, "baseline", "testpages", "sidebar.html")
        oracle, dom, warns = oracle_for_html(drv, sb, "sidebar")
        ok(all(oracle["vw"][str(w)] == w for w in oracle["widths"]) and len(oracle["widths"]) == 201,
           "vw == iframe width at all 201 widths (320..1920)")
        iv = check({"type": "non_overlap", "elements": ["side", "main"]}, oracle)
        ok(iv == [[320, 744]], "sidebar non_overlap(side, main) violated on %s (expected [[320, 744]])" % iv)
        ok(check({"type": "non_overlap", "elements": ["main", "side"]}, oracle) == iv, "non_overlap symmetric")
        ok(check({"type": "left_of", "elements": ["side", "main"]}, oracle) == [], "left_of(side, main) holds 1024-1920")
        ok(check({"type": "in_viewport", "elements": ["side"]}, oracle) == [], "in_viewport(side) holds")
        # 3: media queries under in-place resize vs fresh load
        d = tempfile.mkdtemp(prefix="oracle_selftest_")
        mq = os.path.join(d, "mq.html")
        with open(mq, "w") as f:
            f.write(MQ_PAGE)
        o2, _, _ = oracle_for_html(drv, mq, "mq")
        maxdiff = 0.0
        for w in (320, 496, 792, 800, 1192, 1200, 1920):
            fp = FramedPage(drv, mq, width=w)
            fresh = fp.boxes()["boxes"]
            fp.close()
            for eid, b in fresh.items():
                maxdiff = max(maxdiff, max(abs(x - y) for x, y in zip(b, o2["boxes"][eid][str(w)])))
        ok(maxdiff == 0.0, "resize sweep == fresh load at 7 widths (max diff %.2f px)" % maxdiff)
        ok(check({"type": "same_row", "elements": ["a", "b"]}, o2) == [], "mq: same_row(a,b) holds on desktop range")
        ok(check({"type": "above", "elements": ["a", "b"]}, o2) == [[800, 1920]], "mq: above(a,b) violated exactly for VW>=800: %s"
           % check({"type": "above", "elements": ["a", "b"]}, o2))
        ok(check({"type": "equal_width", "elements": ["a", "b"]}, o2) == [[1200, 1920]],
           "mq: equal_width(a,b) violated exactly for VW>=1200: %s" % check({"type": "equal_width", "elements": ["a", "b"]}, o2))
        os.remove(mq)
        os.rmdir(d)
    finally:
        drv.quit()
    # 4: errors and merging
    try:
        check({"type": "above", "elements": ["side", "nope"]}, oracle)
        ok(False, "missing id raises")
    except OracleError as e:
        ok("nope" in str(e), "missing id raises OracleError: %s" % e)
    ok(merge([320, 328, 344, 1920], list(range(320, 1921, 8))) == [[320, 328], [344, 344], [1920, 1920]], "interval merging")
    print("SELFTEST %s (%d failures)" % ("OK" if not fails else "FAILED", len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
