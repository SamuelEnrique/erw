"""Check a rendered post film against the film grammar (chain 850, 10 December 2026).

The owner's rule: ten seconds, title and axes on screen from frame 0, the chart
already moving, steady pacing across the film, never front-loaded with an idle
tail, then a short hold, then the source. The films of 10 December drew the whole
chart in the first second and stood still for nine. This script reads a rendered
film and fails it for that.

It samples the film every half second and fails it when:

  idle        between 0 and 8 seconds, a stretch longer than 1.5 seconds passes
              with almost no change between samples;
  final hold  the last still stretch of the film (the hold with the source) is
              longer than 2 seconds;
  empty       more than a quarter of the final frame is empty.

How each is measured (docs/methods/research_editor.md, "The film"):

  change      two samples are compared at a long side of 540 pixels, in grey. The
              change is the share of pixels whose grey value moved by more than
              24 of 255. "Almost no change" is a share below 0.02% (STILL_SHARE):
              about 60 pixels of a square frame, less than one drawn digit.
  stretch     N still half-second steps in a row are a stretch of N * 0.5 seconds.
  empty       the final frame is cut into squares a twelfth of its short side
              (144 squares for a square film). The background is the frame's most
              common colour. A pixel is drawn when it differs from the background
              by more than 40 of 255 in some channel, so a faint grid line is not
              "drawn". A square with under 0.4% of its pixels drawn is empty.

It also reports, without failing on it, the share of all the change of seconds
0 to 8 that falls in the first 1.5 seconds ("front load"): a film can pass the
idle rule with a small steady movement and still spend its chart at the start.
With --strict a front load above 50% fails too.

usage:
  python scripts/check_post_film.py film.mp4 [film2.mp4 ...] [--json out.json] [--strict]
  exit 0: every film passes; 1: at least one fails; 2: a film could not be read.

A film made for an app that draws its own controls over the frame (Instagram Reels:
the caption and buttons over the bottom) may leave that band clear. --safe-top and
--safe-bottom give the covered bands as shares of the height; they are left out of
the empty rule only, and the result prints both the share with the bands left out
and the share of the whole frame. Without them the whole frame is judged.

It needs ffmpeg and ffprobe: --ffmpeg-dir, or the environment's ERW_FFMPEG_DIR,
or the PATH, or the copy Remotion installs under motion/node_modules.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEP_S = 0.5            # sample every half second
IDLE_FROM_S = 0.0
IDLE_TO_S = 8.0
IDLE_MAX_S = 1.5        # a still stretch longer than this, between 0 and 8 s, fails
HOLD_MAX_S = 2.0        # a final hold longer than this fails
EMPTY_MAX = 0.25        # more than this share of the final frame empty fails
LONG_SIDE = 540         # frames are compared at this long side
GREY_MOVE = 24          # a pixel changed when its grey value moved by more than this
STILL_SHARE = 0.0002    # under this share of pixels changed: almost no change
INK_MOVE = 40           # a pixel is drawn when it differs from the background by more
CELLS_SHORT = 12        # squares along the short side
CELL_DRAWN = 0.004      # a square with under this share of drawn pixels is empty
FRONT_S = 1.5
FRONT_MAX = 0.5


def find_tools(ffdir=None):
    """The ffmpeg and ffprobe to use, or (None, None)."""
    exe = ".exe" if os.name == "nt" else ""
    dirs = []
    if ffdir:
        dirs.append(ffdir)
    if os.environ.get("ERW_FFMPEG_DIR"):
        dirs.append(os.environ["ERW_FFMPEG_DIR"])
    for d in dirs:
        a, b = os.path.join(d, "ffmpeg" + exe), os.path.join(d, "ffprobe" + exe)
        if os.path.isfile(a) and os.path.isfile(b):
            return a, b
    a, b = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if a and b:
        return a, b
    for d in sorted(glob.glob(os.path.join(ROOT, "motion", "node_modules", "@remotion", "compositor-*"))):
        a, b = os.path.join(d, "ffmpeg" + exe), os.path.join(d, "ffprobe" + exe)
        if os.path.isfile(a) and os.path.isfile(b):
            return a, b
    return None, None


def probe(ffprobe, film):
    out = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height,r_frame_rate,nb_frames,duration", "-of", "json", film],
        capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return {"width": int(s["width"]), "height": int(s["height"]),
            "fps": float(num) / float(den), "duration": float(s["duration"])}


def read_frames(ffmpeg, film, info, tmp):
    """Every frame of the film, small, as files; returns their sorted paths."""
    if info["width"] >= info["height"]:
        scale = "scale=%d:-2" % LONG_SIDE
    else:
        scale = "scale=-2:%d" % LONG_SIDE
    subprocess.run([ffmpeg, "-v", "error", "-y", "-i", film, "-vf", scale,
                    os.path.join(tmp, "f_%05d.png")], check=True)
    return sorted(glob.glob(os.path.join(tmp, "f_*.png")))


def change_share(a, b):
    return float((np.abs(a.astype(np.int16) - b.astype(np.int16)) > GREY_MOVE).mean())


def empty_share(rgb):
    """Share of the frame's squares with nothing drawn in them."""
    h, w, _ = rgb.shape
    q = (rgb // 8).reshape(-1, 3).astype(np.int32)
    keys = q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]
    vals, counts = np.unique(keys, return_counts=True)
    k = int(vals[counts.argmax()])
    bg = np.array([k // 1024, (k // 32) % 32, k % 32]) * 8 + 4
    drawn = (np.abs(rgb.astype(np.int16) - bg).max(axis=2) > INK_MOVE)
    cell = min(h, w) / float(CELLS_SHORT)
    rows, cols = int(round(h / cell)), int(round(w / cell))
    empty = 0
    grid = []
    for r in range(rows):
        line = ""
        for c in range(cols):
            y0, y1 = int(r * h / rows), int((r + 1) * h / rows)
            x0, x1 = int(c * w / cols), int((c + 1) * w / cols)
            if drawn[y0:y1, x0:x1].mean() < CELL_DRAWN:
                empty += 1
                line += "."
            else:
                line += "#"
        grid.append(line)
    return empty / float(rows * cols), grid


def check(film, ffmpeg, ffprobe, strict=False, safe_top=0.0, safe_bottom=0.0):
    info = probe(ffprobe, film)
    tmp = tempfile.mkdtemp(prefix="post_film_")
    try:
        paths = read_frames(ffmpeg, film, info, tmp)
        n = len(paths)
        if n < 2:
            raise RuntimeError("fewer than two frames read")
        fps = info["fps"]
        idx, t = [], 0.0
        while int(round(t * fps)) <= n - 1:
            idx.append(int(round(t * fps)))
            t += STEP_S
        if idx[-1] != n - 1:
            idx.append(n - 1)
        times = [i / fps for i in idx]
        greys = [np.asarray(Image.open(paths[i]).convert("L")) for i in idx]
        final_rgb = np.asarray(Image.open(paths[n - 1]).convert("RGB"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    changes = [change_share(greys[k], greys[k + 1]) for k in range(len(greys) - 1)]
    whole, grid = empty_share(final_rgb)
    empty = whole
    if safe_top > 0 or safe_bottom > 0:
        h = final_rgb.shape[0]
        empty, grid = empty_share(final_rgb[int(round(h * safe_top)):h - int(round(h * safe_bottom))])
    j = judge(times, changes, empty, strict=strict)
    return {
        "film": film, "width": info["width"], "height": info["height"],
        "seconds": round(info["duration"], 2), "frames": n,
        "longest_idle_s": round(j["longest_idle_s"], 2), "idle_from_s": j["idle_from_s"],
        "final_hold_s": round(j["final_hold_s"], 2), "empty_share": round(empty, 3),
        "empty_share_whole_frame": round(whole, 3), "safe_top": safe_top, "safe_bottom": safe_bottom,
        "front_load_share": round(j["front_load_share"], 3),
        "changes": [round(c, 5) for c in changes], "times": [round(t, 3) for t in times],
        "empty_grid": grid, "faults": j["faults"], "passes": not j["faults"],
    }


def judge(times, changes, empty, strict=False):
    """The three rules, from the sample times, the change of each step and the empty share."""
    still = [c < STILL_SHARE for c in changes]

    # idle: the longest still stretch among the steps that lie within 0 to 8 s
    longest, run, run_start, worst_start = 0.0, 0.0, None, None
    for k, s in enumerate(still):
        inside = times[k] >= IDLE_FROM_S - 1e-9 and times[k + 1] <= IDLE_TO_S + 1e-9
        if s and inside:
            if run == 0.0:
                run_start = times[k]
            run += times[k + 1] - times[k]
            if run > longest:
                longest, worst_start = run, run_start
        else:
            run = 0.0

    # final hold: the still stretch that ends at the last frame
    hold, k = 0.0, len(still) - 1
    while k >= 0 and still[k]:
        hold += times[k + 1] - times[k]
        k -= 1

    in_window = [(changes[k], times[k]) for k in range(len(changes)) if times[k + 1] <= IDLE_TO_S + 1e-9]
    total = sum(c for c, _ in in_window)
    front = sum(c for c, t0 in in_window if t0 + STEP_S <= FRONT_S + 1e-9)
    front_share = (front / total) if total > 0 else 1.0

    faults = []
    if longest > IDLE_MAX_S + 1e-9:
        faults.append("idle: %.1f s with almost no change from %.1f s (limit %.1f s between 0 and 8 s)"
                      % (longest, worst_start, IDLE_MAX_S))
    if hold > HOLD_MAX_S + 1e-9:
        faults.append("final hold: the last %.1f s are still (limit %.1f s)" % (hold, HOLD_MAX_S))
    if empty > EMPTY_MAX + 1e-9:
        faults.append("empty: %.0f%% of the final frame is empty (limit %.0f%%)" % (100 * empty, 100 * EMPTY_MAX))
    if strict and front_share > FRONT_MAX + 1e-9:
        faults.append("front load: %.0f%% of the change of 0 to 8 s is in the first %.1f s (limit %.0f%%)"
                      % (100 * front_share, FRONT_S, 100 * FRONT_MAX))
    return {"longest_idle_s": longest, "idle_from_s": worst_start, "final_hold_s": hold,
            "front_load_share": front_share, "faults": faults}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check rendered post films against the film grammar.")
    ap.add_argument("films", nargs="+")
    ap.add_argument("--json", help="write every measure to this file")
    ap.add_argument("--strict", action="store_true", help="a front load above 50%% fails too")
    ap.add_argument("--ffmpeg-dir", help="folder holding ffmpeg and ffprobe")
    ap.add_argument("--grid", action="store_true", help="print the final frame's grid of empty squares")
    ap.add_argument("--safe-top", type=float, default=0.0, help="share of the height an app covers at the top (left out of the empty rule)")
    ap.add_argument("--safe-bottom", type=float, default=0.0, help="share of the height an app covers at the bottom (left out of the empty rule)")
    args = ap.parse_args(argv)

    ffmpeg, ffprobe = find_tools(args.ffmpeg_dir)
    if not ffmpeg:
        print("check_post_film: no ffmpeg and ffprobe found (see --ffmpeg-dir)", file=sys.stderr)
        return 2
    results, bad_read = [], False
    for film in args.films:
        if not os.path.isfile(film):
            print("NOT READ %s: no such file" % film)
            bad_read = True
            continue
        try:
            r = check(film, ffmpeg, ffprobe, strict=args.strict, safe_top=args.safe_top, safe_bottom=args.safe_bottom)
        except Exception as e:  # a film that cannot be read is said, never passed
            print("NOT READ %s: %s" % (film, e))
            bad_read = True
            continue
        results.append(r)
        print("%s %s  idle %.1f s  final hold %.1f s  empty %.0f%%  front load %.0f%%"
              % ("PASS" if r["passes"] else "FAIL", os.path.basename(film), r["longest_idle_s"],
                 r["final_hold_s"], 100 * r["empty_share"], 100 * r["front_load_share"]))
        if r["safe_top"] or r["safe_bottom"]:
            print("     empty is counted without the top %.0f%% and the bottom %.0f%% (the app's own controls); the whole frame is %.0f%% empty"
                  % (100 * r["safe_top"], 100 * r["safe_bottom"], 100 * r["empty_share_whole_frame"]))
        for f in r["faults"]:
            print("     " + f)
        if args.grid:
            for line in r["empty_grid"]:
                print("     " + line)
    failed = sum(1 for r in results if not r["passes"])
    print("%d films read, %d pass, %d fail%s" % (len(results), len(results) - failed, failed,
                                                 ", some not read" if bad_read else ""))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=1)
    if bad_read:
        return 2
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
