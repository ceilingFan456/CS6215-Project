#!/usr/bin/env python3
"""Browser oracle (WS4): ground-truth border boxes of every id'd element at 201 widths.

Usage:
    env/venv/bin/python scripts/oracle.py p10582_v1 [p9656_v1 ...]
    env/venv/bin/python scripts/oracle.py --all [-j 6] [--force]
    env/venv/bin/python scripts/oracle.py --html baseline/testpages/sidebar.html --out /tmp/x.json

Rendering (interfaces.md §5, pitfall P9): the page is loaded inside an <iframe> whose
width is the target layout width; headless Firefox floors the *window* width at 500 px,
so the window width is never used as the layout width. The iframe is 3000 px tall with
scrolling="no", so the layout viewport width VW = iframe width = the iframe document's
documentElement.clientWidth (recorded as `vw`). The page is loaded once and the iframe
width is changed in JS for each width (each read forces a synchronous reflow, which
also re-evaluates media queries).

Outputs: data/oracle/<page_id>.json (§5) and data/pages/<page_id>/dom.json (§2).
"""
import argparse
import json
import os
import sys
import tempfile
import time
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = os.path.join(ROOT, "env")
os.environ["PATH"] = os.pathsep.join(
    [os.path.join(ENV, "bin"), os.path.join(ENV, "firefox"), os.environ.get("PATH", "")])

PAGES_DIR = os.path.join(ROOT, "data", "pages")
ORACLE_DIR = os.path.join(ROOT, "data", "oracle")
WIDTHS = list(range(320, 1921, 8))  # 201 widths
IFRAME_HEIGHT = 3000

HOST_HTML = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
html, body { margin: 0; padding: 0; background: #fff; }
#oracle-frame { display: block; border: 0; margin: 0; padding: 0; overflow: hidden; }
</style></head><body>
<iframe id="oracle-frame" scrolling="no" style="width: %dpx; height: %dpx" src="%s"></iframe>
</body></html>
"""

# Shared JS helpers (installed into the host window).
JS_HELPERS = r"""
window.__oracle = {
  frame: function() { return document.getElementById('oracle-frame'); },
  setWidth: function(w, h) {
    var f = this.frame();
    f.style.width = w + 'px';
    if (h) f.style.height = h + 'px';
    var d = f.contentDocument;
    // force synchronous style + layout flush (re-evaluates media queries)
    void d.documentElement.offsetWidth;
    void d.documentElement.getBoundingClientRect();
    return d.documentElement.clientWidth;
  },
  elems: function() {
    return Array.prototype.slice.call(this.frame().contentDocument.querySelectorAll('[id]'));
  },
  boxes: function() {
    var f = this.frame(), win = f.contentWindow, d = f.contentDocument;
    var sx = win.scrollX, sy = win.scrollY, out = {};
    var r2 = function(x) { return Math.round(x * 100) / 100; };
    this.elems().forEach(function(e) {
      if (e.getClientRects().length === 0) { out[e.id] = null; return; }  // no layout box
      var r = e.getBoundingClientRect();
      out[e.id] = [r2(r.left + sx), r2(r.top + sy), r2(r.right + sx), r2(r.bottom + sy)];
    });
    return {vw: d.documentElement.clientWidth, sx: sx, sy: sy, boxes: out};
  },
  dom: function() {
    var win = this.frame().contentWindow;
    return this.elems().map(function(e) {
      var p = e.parentElement;
      while (p && !p.id) p = p.parentElement;
      var cs = win.getComputedStyle(e);
      return {id: e.id, tag: e.tagName.toLowerCase(), parent_id: p ? p.id : null,
              display: cs.display, float: cs.cssFloat, position: cs.position,
              n_client_rects: e.getClientRects().length};
    });
  },
  contentHeight: function() {
    var d = this.frame().contentDocument, win = this.frame().contentWindow, h = 0;
    var all = d.body ? d.body.querySelectorAll('*') : [];
    for (var i = 0; i < all.length; i++) {
      var r = all[i].getBoundingClientRect();
      if (r.width > 0 || r.height > 0) h = Math.max(h, r.bottom + win.scrollY);
    }
    if (d.body) {
      var br = d.body.getBoundingClientRect();
      var mb = parseFloat(win.getComputedStyle(d.body).marginBottom) || 0;
      h = Math.max(h, br.bottom + win.scrollY + mb);
    }
    return Math.ceil(h);
  }
};
"""

JS_ALL_WIDTHS = r"""
var widths = arguments[0], O = window.__oracle, res = {};
for (var i = 0; i < widths.length; i++) {
  O.setWidth(widths[i]);
  res[widths[i]] = O.boxes();
}
return res;
"""


def page_html_path(page_id):
    return os.path.join(PAGES_DIR, page_id, "page.html")


def make_driver(win_w=1400, win_h=1000):
    import selenium.webdriver
    from selenium.webdriver.firefox.options import Options
    profile = selenium.webdriver.FirefoxProfile()
    profile.set_preference("layout.css.devPixelsPerPx", "1.0")
    # host page (temp dir) and the page (data/pages/...) are both file:// URLs; let the
    # host access the iframe's document.
    profile.set_preference("security.fileuri.strict_origin_policy", False)
    profile.set_preference("security.mixed_content.block_active_content", False)
    profile.set_preference("security.mixed_content.block_display_content", False)
    opts = Options()
    opts.add_argument("-headless")
    opts.profile = profile
    fx = os.path.join(ENV, "firefox", "firefox")
    if os.path.exists(fx):
        opts.binary_location = fx
    drv = selenium.webdriver.Firefox(options=opts)
    drv.set_window_size(win_w, win_h)
    drv.set_page_load_timeout(60)
    drv.set_script_timeout(600)
    return drv


class FramedPage:
    """A page loaded inside a width-controlled iframe in a host document."""

    def __init__(self, driver, html_path, width=1280, height=IFRAME_HEIGHT):
        self.driver = driver
        self.html_path = os.path.abspath(html_path)
        self._tmpdir = tempfile.mkdtemp(prefix="oracle_host_")
        host = os.path.join(self._tmpdir, "host.html")
        with open(host, "w") as f:
            f.write(HOST_HTML % (width, height, "file://" + self.html_path))
        driver.get("file://" + host)  # waits for load of host incl. iframe subresources
        driver.execute_script(JS_HELPERS)
        # wait until the iframe document has loaded (images etc.) and fonts are ready
        t0 = time.time()
        while True:
            st = driver.execute_script(
                "var d = document.getElementById('oracle-frame').contentDocument;"
                "return d && d.URL !== 'about:blank' ? d.readyState : 'none';")
            if st == "complete" or time.time() - t0 > 30:
                break
            time.sleep(0.05)
        driver.execute_async_script(
            "var cb = arguments[arguments.length-1];"
            "var d = document.getElementById('oracle-frame').contentDocument;"
            "(d.fonts ? d.fonts.ready : Promise.resolve()).then(function(){cb(1)}, function(){cb(0)});")

    def set_width(self, w, h=None):
        return self.driver.execute_script("return window.__oracle.setWidth(arguments[0], arguments[1]);", w, h)

    def boxes(self):
        return self.driver.execute_script("return window.__oracle.boxes();")

    def all_widths(self, widths=WIDTHS):
        return self.driver.execute_script(JS_ALL_WIDTHS, widths)

    def dom(self):
        return self.driver.execute_script("return window.__oracle.dom();")

    def content_height(self):
        return self.driver.execute_script("return window.__oracle.contentHeight();")

    def close(self):
        try:
            os.remove(os.path.join(self._tmpdir, "host.html"))
            os.rmdir(self._tmpdir)
        except OSError:
            pass


def oracle_for_html(driver, html_path, page_id, widths=WIDTHS):
    """Compute (oracle_dict, dom_list, warnings) for an HTML file."""
    fp = FramedPage(driver, html_path, width=widths[0])
    try:
        res = fp.all_widths(widths)
        fp.set_width(1280)
        dom = fp.dom()
    finally:
        fp.close()
    warnings = []
    vw = {}
    boxes = {d["id"]: {} for d in dom}
    for w in widths:
        r = res[str(w)] if str(w) in res else res[w]
        vw[str(w)] = r["vw"]
        if r["vw"] != w:
            warnings.append("vw=%s != iframe width %d" % (r["vw"], w))
        if r["sx"] or r["sy"]:
            warnings.append("nonzero scroll offset at %d: %s,%s" % (w, r["sx"], r["sy"]))
        for eid, b in r["boxes"].items():
            boxes.setdefault(eid, {})[str(w)] = b
    ids = [d["id"] for d in dom]
    if len(ids) != len(set(ids)):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        warnings.append("duplicate ids (first occurrence's box used by querySelectorAll order is ambiguous): %s" % dup)
    b1280 = {}
    for d in dom:
        b = boxes.get(d["id"], {}).get("1280")
        if 1280 not in widths:
            b = None
        b1280[d["id"]] = b
    dom_out = []
    for d in dom:
        if d["n_client_rects"] > 1:
            warnings.append("element #%s has %d client rects at 1280 (inline spanning lines?)" % (d["id"], d["n_client_rects"]))
        dom_out.append({"id": d["id"], "tag": d["tag"], "parent_id": d["parent_id"], "display": d["display"],
                        "float": d["float"], "position": d["position"], "box_1280": b1280[d["id"]]})
    oracle = {"page_id": page_id, "widths": list(widths), "vw": vw, "boxes": boxes}
    return oracle, dom_out, warnings


def _write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, separators=(",", ":"))
    os.replace(tmp, path)


def process_page(driver, page_id):
    t0 = time.time()
    oracle, dom, warns = oracle_for_html(driver, page_html_path(page_id), page_id)
    _write_json(os.path.join(PAGES_DIR, page_id, "dom.json"), dom)
    _write_json(os.path.join(ORACLE_DIR, page_id + ".json"), oracle)  # written last = "done" marker
    return page_id, time.time() - t0, len(dom), warns


_DRIVER = None


def _worker_init():
    global _DRIVER
    _DRIVER = make_driver()
    from multiprocessing import util
    util.Finalize(_DRIVER, _DRIVER.quit, exitpriority=10)  # runs when the worker exits after pool.close()/join()


def _worker(page_id):
    try:
        return process_page(_DRIVER, page_id)
    except Exception as e:  # keep the pool alive
        return page_id, -1.0, 0, ["ERROR: %r" % e]


def pending_pages(force=False):
    out = []
    for pid in sorted(os.listdir(PAGES_DIR)):
        if not os.path.exists(page_html_path(pid)):
            continue
        ofile = os.path.join(ORACLE_DIR, pid + ".json")
        # skip if done, unless page.html was regenerated after the oracle was computed
        if not force and os.path.exists(ofile) and os.path.getmtime(ofile) >= os.path.getmtime(page_html_path(pid)):
            continue
        out.append(pid)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page_ids", nargs="*")
    ap.add_argument("--all", action="store_true", help="all pages with page.html and no oracle file yet")
    ap.add_argument("--force", action="store_true", help="with --all: recompute existing oracle files")
    ap.add_argument("-j", type=int, default=4, help="parallel browsers (max 6)")
    ap.add_argument("--html", help="compute oracle for an arbitrary HTML file (no dom.json written)")
    ap.add_argument("--out", help="output JSON for --html")
    a = ap.parse_args()
    if a.html:
        drv = make_driver()
        try:
            t0 = time.time()
            pid = os.path.splitext(os.path.basename(a.html))[0]
            oracle, dom, warns = oracle_for_html(drv, a.html, pid)
            out = a.out or os.path.join(tempfile.gettempdir(), pid + ".oracle.json")
            _write_json(out, oracle)
            print("%s: %d elements, %.1fs -> %s" % (pid, len(dom), time.time() - t0, out))
            for w in warns:
                print("  warn:", w)
        finally:
            drv.quit()
        return
    pids = list(a.page_ids)
    if a.all:
        pids += [p for p in pending_pages(a.force) if p not in pids]
    for p in pids:
        if not os.path.exists(page_html_path(p)):
            sys.exit("no page.html for %s" % p)
    if not pids:
        print("nothing to do")
        return
    j = max(1, min(a.j, 6, len(pids)))
    t0 = time.time()
    n_err = 0
    pool = Pool(j, initializer=_worker_init)
    try:
        for pid, secs, n, warns in pool.imap_unordered(_worker, pids):
            if secs < 0:
                n_err += 1
            print("%s: %d elements, %.1fs" % (pid, n, secs), flush=True)
            for w in warns[:10]:
                print("  warn:", w, flush=True)
    finally:
        pool.close()
        pool.join()
    print("done %d pages (%d errors) in %.1fs" % (len(pids), n_err, time.time() - t0))


if __name__ == "__main__":
    main()
