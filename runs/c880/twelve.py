"""Chain 880: twelve frames of a film, one every 0.9 seconds from 0, as one sheet (4 by 3) with the time on each.

usage: python twelve.py <film.mp4> <out.png>
Uses the ffmpeg that Remotion ships (motion/node_modules/@remotion/compositor-win32-x64-msvc).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

FF = Path(__file__).resolve().parents[2] / "motion" / "node_modules" / "@remotion" / "compositor-win32-x64-msvc" / "ffmpeg.exe"


def main():
    film, out = Path(sys.argv[1]), Path(sys.argv[2])
    times = [round(0.9 * i, 1) for i in range(12)]
    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(times):
            p = Path(tmp) / f"f{i:02d}.png"
            r = subprocess.run([str(FF), "-v", "error", "-ss", str(t), "-i", str(film), "-frames:v", "1",
                                "-vf", "scale=540:-1", str(p)], capture_output=True)
            if r.returncode != 0 or not p.exists():
                print("frame failed at", t, r.stderr.decode(errors="replace")[:300])
                sys.exit(1)
            frames.append(Image.open(p).convert("RGB"))
        w, h = frames[0].size
        sheet = Image.new("RGB", (w * 4, (h + 28) * 3), "white")
        d = ImageDraw.Draw(sheet)
        for i, (t, im) in enumerate(zip(times, frames)):
            x, y = (i % 4) * w, (i // 4) * (h + 28)
            d.text((x + 8, y + 6), f"{t:.1f} s", fill="black")
            sheet.paste(im, (x, y + 28))
        sheet.save(out)
    print("wrote", out, sheet.size)


if __name__ == "__main__":
    main()
