# Chain 1017: the two jobs capture.mjs gives to Pillow, which the repository's Python already has (nothing is installed).
#
#   python encode.py gif <job.json>        the film's pictures as one looping GIF that fits a size
#   python encode.py png <file.png> ...    each PNG written again without loss, kept only when it comes out smaller
#
# job.json: { "frames": [paths, in order], "fps": 12, "out": path, "max_width": 720, "max_bytes": 4200000 }
# The GIF has one palette for the whole film and no dither, so a part of the page that stands still costs nothing in
# the next frame. When the first try is over the size, the tries go on in the order of LADDER (fewer colours, then
# narrower, then fewer frames a second) and the first that fits is kept; when none fits, the smallest is kept and
# "over" says so. Prints one line of JSON. Exit 0 written, 2 bad input, 3 no Pillow.
import json
import os
import sys

try:
    from PIL import Image
except Exception as e:  # the caller tries another Python
    print(json.dumps({"error": "no Pillow: %s" % e}))
    sys.exit(3)

# (width, colours, every nth frame)
LADDER = [(720, 128, 1), (720, 64, 1), (640, 64, 1), (560, 64, 1), (480, 48, 1), (480, 48, 2), (400, 32, 2), (320, 32, 3)]


def durations(n, fps):
    """GIF delays are whole hundredths of a second: spread them so the film keeps its true length."""
    at = lambda k: int(round(k * 100.0 / fps)) * 10
    return [max(20, at(k + 1) - at(k)) for k in range(n)]


def one_gif(paths, fps, out, width, colours, nth):
    used = paths[::nth]
    frames = []
    for p in used:
        with Image.open(p) as im:
            im = im.convert("RGB")
            if im.width > width:
                im = im.resize((width, max(2, round(im.height * width / im.width))), Image.Resampling.LANCZOS)
            frames.append(im)
    w, h = frames[0].size
    sample = frames[:: max(1, len(frames) // 16)]
    sheet = Image.new("RGB", (w, h * len(sample)))
    for i, im in enumerate(sample):
        sheet.paste(im, (0, i * h))
    palette = sheet.quantize(colors=colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    quantized = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    quantized[0].save(out, format="GIF", save_all=True, append_images=quantized[1:], duration=durations(len(quantized), fps / nth),
                      loop=0, optimize=True, disposal=1)
    return {"width": w, "height": h, "colours": colours, "fps": round(fps / nth, 2), "frames": len(quantized), "bytes": os.path.getsize(out)}


def gif(job_file):
    with open(job_file, encoding="utf-8") as f:
        job = json.load(f)
    paths, fps, out = job["frames"], float(job["fps"]), job["out"]
    max_width, max_bytes = int(job.get("max_width", 720)), int(job.get("max_bytes", 4200000))
    if not paths:
        print(json.dumps({"error": "no frames"}))
        return 2
    best, tries = None, []
    trial = out + ".try"
    for width, colours, nth in LADDER:
        if width > max_width:
            width = max_width
        got = one_gif(paths, fps, trial, width, colours, nth)
        tries.append([got["width"], got["colours"], got["fps"], got["bytes"]])
        if best is None or got["bytes"] < best["bytes"]:
            best = got
            os.replace(trial, out)
        if got["bytes"] <= max_bytes:
            break
    if os.path.exists(trial):
        os.remove(trial)
    best["over"] = best["bytes"] > max_bytes
    best["tries"] = tries
    print(json.dumps(best))
    return 0


def png(files):
    result = {}
    for f in files:
        before = os.path.getsize(f)
        trial = f + ".try"
        with Image.open(f) as im:
            im.load()
            im.save(trial, format="PNG", optimize=True)
        after = os.path.getsize(trial)
        if after < before:
            os.replace(trial, f)
        else:
            os.remove(trial)
        result[os.path.basename(f)] = [before, min(before, after)]
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "gif":
        sys.exit(gif(sys.argv[2]))
    if len(sys.argv) >= 3 and sys.argv[1] == "png":
        sys.exit(png(sys.argv[2:]))
    print(json.dumps({"error": "usage: encode.py gif <job.json> | png <file.png> ..."}))
    sys.exit(2)
