"""Review aid only (NOT part of the evaluation): build side-by-side "wrong vs. corrected" screenshots for every
ground-truth bug of the test pages.

1. The LLM (same client/cache as the study) rewrites each generated page into a responsive version under the same
   CSS 2.1 constraints, keeping every id and the 1280 px appearance  -> review/fixed/<page_id>.html
2. For each ground-truth bug (gold relation violated at width w), render the original and the fixed page at the same
   width w (iframe trick), draw the two elements' border boxes, check the relation on the fixed page in Firefox,
   and save review/bugshots/<page_id>_<i>_w<w>_compare.png (left: generated page = wrong; right: fixed = correct).
"""
import io, json, os, re, sys
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "scripts"))
from method.llm_client import chat, text, extract_block
from oracle_check import holds
import oracle

PROMPT = """Below is an HTML page that was designed for a 1280 px wide window. It breaks on narrower windows: fixed widths and
absolutely positioned elements make content stick out of the window or out of its container.

Rewrite it so that it works at every window width from 320 px to 1920 px: no horizontal overflow, every element stays
inside the container it is drawn in, nothing overlaps. Keep it looking the same as before at 1280 px and wider.
Constraints (same as the original): one <style> element, no JavaScript; units px and % only; display block / inline /
inline-block / none; float/clear; position static / relative / absolute; max-width / min-width allowed; NO flexbox,
grid, media queries, calc(), vw/vh/em/rem, transforms. Keep every id and the text; you may change any CSS.
Return the complete HTML in one ```html block.

```html
{html}
```"""
COL = ["#e53935", "#1e88e5"]


def fix_page(pid):
    out = os.path.join(ROOT, "review", "fixed", f"{pid}.html")
    if os.path.exists(out):
        return out
    html = open(os.path.join(ROOT, "data", "pages", pid, "page.html")).read()
    r = chat([{"role": "user", "content": [text(PROMPT.replace("{html}", html))]}], tag=f"review-fix:{pid}")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(extract_block(r["text"], "html"))
    return out


def shot(drv, html_path, w, elements, title):
    fp = oracle.FramedPage(drv, html_path, width=w)
    try:
        fp.set_width(w, oracle.IFRAME_HEIGHT)
        r = fp.boxes()
        h = min(max(1, fp.content_height()), 1400)
        png = drv.get_full_page_screenshot_as_png()
    finally:
        fp.close()
    boxes = {k: v for k, v in r["boxes"].items() if v}
    im = Image.open(io.BytesIO(png)).convert("RGB").crop((0, 0, w, h))
    right = max([w] + [int(boxes[e][2]) + 20 for e in elements if e in boxes])
    canvas = Image.new("RGB", (right, h + 40), "#f2f2f2"); canvas.paste(im, (0, 40))
    dr = ImageDraw.Draw(canvas)
    dr.rectangle([0, 0, right, 38], fill="#222"); dr.text((8, 12), title, fill="white")
    dr.line([(w, 40), (w, h + 40)], fill="#000", width=2)
    for e, c in zip(elements, COL):
        if e in boxes:
            b = boxes[e]
            dr.rectangle([b[0], b[1] + 40, b[2], b[3] + 40], outline=c, width=4)
            dr.rectangle([b[0], b[1] + 40, b[0] + 8 * len(e) + 8, b[1] + 56], fill=c)
            dr.text((b[0] + 4, b[1] + 42), e, fill="white")
    return canvas, boxes, r["vw"]


def main():
    split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
    drv = oracle.make_driver(2400, 1600)
    summary = {}
    try:
        for pid in split["test"]:
            fixed = fix_page(pid)
            orig = oracle.page_html_path(pid)
            for g in json.load(open(os.path.join(ROOT, "data", "ground_truth", f"{pid}.json"))):
                i = int(g["id"].rsplit(":", 1)[1])
                lo, hi = g["widths"][0]
                w = int(min(hi, max(lo, (lo + hi) // 2))); w -= w % 8
                a, _, _ = shot(drv, orig, w, g["elements"], f"WRONG: generated page at {w}px  ({g['type']}({', '.join(g['elements'])}) violated)")
                b, bx, vw = shot(drv, fixed, w, g["elements"], f"FIXED (illustration) at {w}px")
                ok = all(e in bx for e in g["elements"]) and holds(g["type"], [bx[e] for e in g["elements"]], vw)
                if not ok:
                    dr = ImageDraw.Draw(b); dr.rectangle([0, 0, b.width, 38], fill="#b26a00")
                    dr.text((8, 12), f"FIX ATTEMPT at {w}px - relation still violated (illustration failed)", fill="white")
                comp = Image.new("RGB", (a.width + b.width + 20, max(a.height, b.height)), "white")
                comp.paste(a, (0, 0)); comp.paste(b, (a.width + 20, 0))
                comp.save(os.path.join(ROOT, "review", "bugshots", f"{pid}_{i}_w{w}_compare.png"))
                summary[f"{pid}:{i}"] = {"width": w, "fixed_holds": bool(ok)}
                print(pid, i, w, "fixed holds" if ok else "fix FAILED", flush=True)
    finally:
        drv.quit()
    json.dump(summary, open(os.path.join(ROOT, "review", "fixed", "summary.json"), "w"), indent=1)
    print(sum(v["fixed_holds"] for v in summary.values()), "/", len(summary), "relations hold in the fixed pages")


if __name__ == "__main__":
    main()
