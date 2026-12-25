# contact.py <out.jpg> <column width> <files...>: whole pages side by side, the slices of one page joined, for the record
import sys, re, glob
from pathlib import Path
from PIL import Image
out, w, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
cols = []
for n in names:
    parts = [Image.open(p).convert("RGB") for p in sorted(glob.glob(n + "_*.jpg"), key=lambda p: int(re.findall(r"_(\d+)\.jpg$", p)[0]))]
    H = sum(p.height for p in parts); im = Image.new("RGB", (parts[0].width, H), "white"); y = 0
    for p in parts: im.paste(p, (0, y)); y += p.height
    cols.append(im.resize((w, round(H * w / im.width)), Image.LANCZOS))
top = min(max(c.height for c in cols), 3200)
sheet = Image.new("RGB", (len(cols) * (w + 16) - 16, top), (125, 125, 125))
for i, c in enumerate(cols): sheet.paste(c, (i * (w + 16), 0))
Path(out).parent.mkdir(parents=True, exist_ok=True); sheet.save(out, quality=80); print(out, sheet.size)
