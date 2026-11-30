#!/usr/bin/env python3
"""Energy Research Warehouse (ERW), session 11801 (chain 790): the bands laid on a demo's frames (compose.mjs calls it).

    python motion/demos/composite.py <frames folder> <out folder> A|B

A: the name band on frames 0 to 14, the end band on the last 30; B: every frame, 936 px wide, inside the post's frame.
Needs Pillow. Nothing else is drawn."""

import glob
import json
import os
import sys

from PIL import Image

src, out, option = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
cam = json.load(open(os.path.join(src, "cams.json"))) if os.path.exists(os.path.join(src, "cams.json")) else None
frames = sorted(glob.glob(os.path.join(src, "f[0-9][0-9][0-9][0-9].png")))
band = {k: Image.open(os.path.join(src, f"band_{k}.png")).convert("RGBA") for k in ("name", "end", "frame")}
for i, p in enumerate(frames):
    im = Image.open(p).convert("RGB")
    if option == "A":
        if im.size != (1080, 1080):
            raise SystemExit(f"{p} is {im.size}, not 1080 x 1080")
        b = band["name"] if i < 15 else band["end"] if i >= len(frames) - 30 else None
        if b is not None:
            im.paste(b, (0, 0), b)
    else:
        box = None
        if cam:   # the camera's square of the recording, cut out to a part of a pixel
            x, y, w = (v * cam["dsf"] for v in cam["cams"][i])
            box = (max(0, x), max(0, y), min(im.width, x + w), min(im.height, y + w))
            if box[2] - box[0] < w - 1 or box[3] - box[1] < w - 1:
                raise SystemExit(f"{p}: the camera's square {x:.0f} {y:.0f} {w:.0f} is outside the recording {im.size}")
        im = im.resize((936, 936), Image.LANCZOS, box=box)
        f = band["frame"].convert("RGB").copy()
        f.paste(im, (72, 230))
        im = f
    im.save(os.path.join(out, f"f{i:04d}.png"), compress_level=1)
    if i % 2 == 0:   # the GIF's frames: every second one, 720 px wide, played at 15 a second
        im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS).save(os.path.join(out, f"g{i // 2:04d}.png"), compress_level=1)
print(f"{option}: {len(frames)} frames")
