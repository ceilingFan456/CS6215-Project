"""Draw every id'd element's border box (from the oracle at 1280 px) with its id onto the 1280-px rendering of each
TEST page -> review/<page_id>_ids.png, to help the reviewer map relation ids to page regions. No method outputs used."""
import json, os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLORS = ["#d62728", "#1f77b4", "#2ca02c", "#9467bd", "#ff7f0e", "#17becf", "#e377c2", "#8c564b"]
split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
for pid in split["test"]:
    o = json.load(open(os.path.join(ROOT, "data", "oracle", f"{pid}.json")))
    dom = json.load(open(os.path.join(ROOT, "data", "pages", pid, "dom.json")))
    depth = {}
    for e in dom:
        depth[e["id"]] = 0 if not e["parent_id"] else depth.get(e["parent_id"], 0) + 1
    im = Image.open(os.path.join(ROOT, "data", "renders", pid, "w1280.png")).convert("RGB")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    for e in dom:
        b = o["boxes"].get(e["id"], {}).get("1280")
        if not b or b[2] - b[0] < 1 or b[3] - b[1] < 1:
            continue
        c = COLORS[depth[e["id"]] % len(COLORS)]
        dr.rectangle(b, outline=c, width=2)
        tw = 7 * len(e["id"]) + 6
        dr.rectangle([b[0], b[1], b[0] + tw, b[1] + 13], fill=c)
        dr.text((b[0] + 3, b[1] + 1), e["id"], fill="white")
    out = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out.save(os.path.join(ROOT, "review", f"{pid}_ids.png"))
    print("wrote review/%s_ids.png" % pid)
