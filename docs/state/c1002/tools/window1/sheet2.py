# sheet2.py <out> <desk prefix> <phone prefix>: a desk page at 760 px and its phone page at 300 px, cut at 3200
import sys, glob, re
from PIL import Image
def page(n, w):
    ps = [Image.open(p).convert("RGB") for p in sorted(glob.glob(n + "_*.jpg"), key=lambda p: int(re.findall(r"_(\d+)\.jpg$", p)[0]))]
    im = Image.new("RGB", (ps[0].width, sum(p.height for p in ps)), "white"); y = 0
    for p in ps: im.paste(p, (0, y)); y += p.height
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
a, b = page(sys.argv[2], 760), page(sys.argv[3], 300)
s = Image.new("RGB", (1076, min(max(a.height, b.height), 3200)), (125, 125, 125)); s.paste(a, (0, 0)); s.paste(b, (776, 0)); s.save(sys.argv[1], quality=80)
