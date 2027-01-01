"""Chain 1017: still pictures out of a pass's film, so that a reader who cannot play a film can see the page move.

    python docs/state/c1017/tools/frames.py docs/state/c1017/pass-01 [count]

Writes film-frames.png beside the film: `count` pictures (six when none is given) taken at even steps through film.gif, set side by
side in rows of three, each with its second of the film under it. Pillow only. Nothing else is read or written."""
import os
import sys

from PIL import Image, ImageDraw, ImageSequence


def main():
    folder = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    film = Image.open(os.path.join(folder, "film.gif"))
    frames, at, t = [], [], 0
    for f in ImageSequence.Iterator(film):
        frames.append(f.convert("RGB"))
        at.append(t / 1000.0)
        t += f.info.get("duration", 80)
    picks = [round(i * (len(frames) - 1) / (count - 1)) for i in range(count)]
    w, h = frames[0].size
    cols, gap, foot = 3, 12, 26
    rows = (count + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * (h + foot) + (rows + 1) * gap), "#FFFFFF")
    pen = ImageDraw.Draw(sheet)
    for n, k in enumerate(picks):
        x, y = gap + (n % cols) * (w + gap), gap + (n // cols) * (h + foot + gap)
        sheet.paste(frames[k], (x, y))
        pen.text((x + 2, y + h + 6), "%.1f s" % at[k], fill="#2E2D29")
    out = os.path.join(folder, "film-frames.png")
    sheet.save(out, optimize=True)
    print("%s  %d pictures of %d, %d KB" % (out.replace("\\", "/"), count, len(frames), os.path.getsize(out) // 1024))


if __name__ == "__main__":
    main()
