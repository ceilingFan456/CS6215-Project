#!/usr/bin/env python3
"""Screenshot a page at an exact layout width via the iframe rendering of scripts/oracle.py.

    env/venv/bin/python scripts/render.py <page_id|path.html> <width> <out.png>
    env/venv/bin/python scripts/render.py --m3 <page_id> [<page_id> ...]
        -> data/renders/<page_id>/w{320,768,1280,1920}.png

The iframe is laid out at width x 3000 px (same as the oracle, so vh units match), then
the image is cropped to the content height (max element bottom, <= max_height).
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle import ROOT, IFRAME_HEIGHT, FramedPage, make_driver, page_html_path  # noqa: E402

M3_WIDTHS = (320, 768, 1280, 1920)
RENDER_DIR = os.path.join(ROOT, "data", "renders")


def _resolve(page):
    if page.endswith(".html") or os.path.sep in page:
        return page
    return page_html_path(page)


def _render_with(driver, html_path, widths_outs, max_height=IFRAME_HEIGHT):
    from PIL import Image
    fp = FramedPage(driver, html_path, width=widths_outs[0][0], height=IFRAME_HEIGHT)
    try:
        for width, out_png in widths_outs:
            vw = fp.set_width(width, IFRAME_HEIGHT)
            if vw != width:
                raise RuntimeError("layout width %s != requested %d" % (vw, width))
            h = max(1, min(fp.content_height(), max_height, IFRAME_HEIGHT))
            png = driver.get_full_page_screenshot_as_png()
            img = Image.open(io.BytesIO(png))
            if img.width < width or img.height < h:
                raise RuntimeError("screenshot %dx%d smaller than %dx%d" % (img.width, img.height, width, h))
            os.makedirs(os.path.dirname(os.path.abspath(out_png)), exist_ok=True)
            img.crop((0, 0, width, h)).convert("RGB").save(out_png)
    finally:
        fp.close()


def render(page_id, width, out_png, max_height=3000, driver=None):
    """page_id may also be a path to an .html file."""
    own = driver is None
    drv = driver or make_driver()
    try:
        _render_with(drv, _resolve(page_id), [(int(width), out_png)], max_height)
    finally:
        if own:
            drv.quit()
    return out_png


def render_m3(page_id, driver=None, widths=M3_WIDTHS):
    own = driver is None
    drv = driver or make_driver()
    outs = [(w, os.path.join(RENDER_DIR, page_id, "w%d.png" % w)) for w in widths]
    try:
        _render_with(drv, _resolve(page_id), outs)
    finally:
        if own:
            drv.quit()
    return [o for _, o in outs]


def main():
    args = sys.argv[1:]
    if args and args[0] == "--m3":
        if len(args) < 2:
            sys.exit(__doc__)
        drv = make_driver()
        try:
            for pid in args[1:]:
                for o in render_m3(pid, driver=drv):
                    print(o)
        finally:
            drv.quit()
        return
    if len(args) != 3:
        sys.exit(__doc__)
    print(render(args[0], int(args[1]), args[2]))


if __name__ == "__main__":
    main()
