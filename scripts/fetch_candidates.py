"""Download a deterministic sample of Design2Code reference screenshots (public, ODC-BY) for visual selection."""
import json, random, sys, os, urllib.request
from PIL import Image, ImageDraw
OUT = sys.argv[1] if len(sys.argv) > 1 else "data/candidates"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
os.makedirs(OUT, exist_ok=True)
meta = json.load(urllib.request.urlopen("https://huggingface.co/api/datasets/SALT-NLP/Design2Code"))
ids = sorted({s["rfilename"][:-4] for s in meta["siblings"] if s["rfilename"].endswith(".png")})
random.Random(6215).shuffle(ids)
pick = ids[:N]
for i in pick:
    p = f"{OUT}/{i}.png"
    if not os.path.exists(p):
        urllib.request.urlretrieve(f"https://huggingface.co/datasets/SALT-NLP/Design2Code/resolve/main/{i}.png", p)
# contact sheets of 12 thumbnails each (top 1400px of each page)
for s in range(0, N, 12):
    tw, th = 400, 440
    sheet = Image.new("RGB", (tw * 4, th * 3), "white")
    for k, i in enumerate(pick[s:s + 12]):
        im = Image.open(f"{OUT}/{i}.png").convert("RGB")
        im = im.crop((0, 0, im.width, min(im.height, int(im.width * 1.05))))
        im.thumbnail((tw - 10, th - 30))
        x, y = (k % 4) * tw, (k // 4) * th
        sheet.paste(im, (x + 5, y + 25))
        ImageDraw.Draw(sheet).text((x + 5, y + 5), f"{i}  ({Image.open(f'{OUT}/{i}.png').size})", fill="red")
    sheet.save(f"{OUT}/_sheet_{s // 12}.png")
print(len(ids), "total;", "picked", pick)
