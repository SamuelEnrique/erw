# several phone slices side by side on one sheet, so they can be read at once: python sheet.py out.jpg a.jpg b.jpg ...
import sys
from PIL import Image
ims = [Image.open(p).convert("RGB") for p in sys.argv[2:]]
W = sum(i.width for i in ims) + 24 * (len(ims) - 1); H = max(i.height for i in ims)
s = Image.new("RGB", (W, H), (120, 120, 120)); x = 0
for i in ims: s.paste(i, (x, 0)); x += i.width + 24
s.save(sys.argv[1], quality=88); print(s.size)
