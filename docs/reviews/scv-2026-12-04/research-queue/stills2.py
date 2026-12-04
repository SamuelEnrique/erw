"""Energy Research Warehouse (ERW), chain 810 (session 12610, portable-laptop, 4 December 2026): the last frame of each
of the second seven daily findings (findings2.json, written by build_queue2.py beside this file) as a PNG picture,
drawn without a browser and without a build.

The frame around the chart (the header, the title, the rule and the source line) is laid out to the same measures as
site/scripts/research-daily-stills.mjs lays out the first fourteen. The seven chart forms here (scatter, waterfall,
ring, range bars, rank lines, year lines, band) are not parts of the page's motion frame yet: each is drawn here from
the finding's own figures and from nothing else, so a still shows what the finding would say, not the page's code.
The pictures are set in this machine's faces (Georgia, Segoe UI, Consolas) where the page's are not installed.

    python docs/reviews/scv-2026-12-04/research-queue/stills2.py <folder for the PNG files> [<folder for the SVG files>]

Writes <id>_wide.png (1200 px) and <id>_tall.png (358 px, at twice its size) for every finding in findings2.json.
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = {"fog": "#F7F3EA", "rule": "#E3DED1", "cap": "#6B675F", "ink": "#2E2D29", "card": "#8C1515", "mark": "#9a958c", "soft": "#d8d2c4"}
GREYS = ["#2E2D29", "#55524c", "#7b776f", "#9a958c", "#b4afa4", "#c9c4b8"]
SERIF = "'Source Serif 4', Georgia, 'Times New Roman', serif"
SANS = "'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif"
MONO = "'IBM Plex Mono', Consolas, monospace"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(text, chars):
    lines = []
    for word in text.split(" "):
        if lines and len(lines[-1] + " " + word) <= chars:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def T(x, y, s, size, fill=None, anchor="start", mono=False, bold=False, halo=False):
    extra = f' paint-order="stroke" stroke="{C["fog"]}" stroke-width="4"' if halo else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" fill="{fill or C["ink"]}" text-anchor="{anchor}"'
            f'{" font-weight=" + chr(34) + "600" + chr(34) if bold else ""}{extra}>{esc(s)}</text>')


def L(x1, y1, x2, y2, stroke=None, width=1.0, dash=None):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["rule"]}" stroke-width="{width}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'


def num(v, fmt, decimals=None, sign=False):
    d = fmt.get("decimals", 0) if decimals is None else decimals
    return f"{fmt.get('prefix', '')}{v:{'+' if sign else ''},.{d}f}{fmt.get('suffix', '')}"


def step_for(span, most):
    """A round step that gives at most `most` ticks over the span."""
    for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000):
        if span / s <= most:
            return s
    return span


# ---- the seven chart forms -------------------------------------------------------------------------------------------
def scatter(c, w, h, tall):
    fs = 12 if tall else 15
    ml, mr, mt, mb = (40, 12, 24, 40) if tall else (58, 30, 28, 48)
    pts = c["points"]
    xmax = math.ceil(max(p["x"] for p in pts) / 10) * 10
    ymax = math.ceil(max(p["y"] for p in pts) / 10) * 10
    X = lambda v: ml + (w - ml - mr) * v / xmax          # noqa: E731
    Y = lambda v: mt + (h - mt - mb) * (1 - v / ymax)    # noqa: E731
    o = []
    for v in range(0, ymax + 1, 20 if tall else 10):
        o.append(L(ml, Y(v), w - mr, Y(v)))
        o.append(T(ml - 6, Y(v) + fs * 0.35, num(v, c["fmt"]), fs - 1, C["cap"], "end", mono=True))
    for v in range(0, xmax + 1, 10):
        o.append(L(X(v), mt, X(v), h - mb))
        o.append(T(X(v), h - mb + fs + 4, num(v, c["fmt"]), fs - 1, C["cap"], "middle", mono=True))
    o.append(L(ml, h - mb, w - mr, h - mb, C["ink"], 1.2))
    o.append(T(ml, mt - 10, c["yname"], fs, C["cap"]))
    o.append(T(w - mr, h - 4, c["xname"], fs, C["cap"], "end"))
    m = min(xmax, ymax)
    o.append(L(X(0), Y(0), X(m), Y(m), C["cap"], 1.2, "5 4"))
    o.append(T(X(m * 0.84) + 8, Y(m * 0.84) + fs + 2, c["line"], fs - 1, C["cap"]))
    rad = 3.6 if tall else 5.5
    for p in pts:
        if p["label"] not in c["named"]:
            o.append(f'<circle cx="{X(p["x"]):.1f}" cy="{Y(p["y"]):.1f}" r="{rad}" fill="{C["mark"]}" stroke="{C["fog"]}" stroke-width="1"/>')
    for p in pts:
        if p["label"] in c["named"]:
            marked = p["label"] == c["mark"]
            x, y = X(p["x"]), Y(p["y"])
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad + (1.8 if marked else 0.6)}" fill="{C["card"] if marked else C["ink"]}" stroke="{C["fog"]}" stroke-width="1"/>')
            if marked:
                o.append(T(x - 10, y - (16 if tall else 15), f'{p["label"]} {num(p["y"], c["fmt"], 1)}', fs, C["card"], bold=True, halo=True))
            elif x > w - mr - (70 if tall else 110):
                o.append(T(x - rad - 6, y + fs * 0.35, p["label"], fs, C["ink"], "end", halo=True))
            else:
                o.append(T(x + rad + 6, y + fs * 0.35, p["label"], fs, C["ink"], halo=True))
    return "".join(o)


def waterfall(c, w, h, tall):
    fs = 12 if tall else 15
    ml, mr, mt, mb = (4, 4, 26, 44) if tall else (30, 30, 32, 38)
    steps = c["steps"]
    levels, run = [], 0.0
    for s in steps:
        if s["kind"] == "total":
            levels.append((0.0, s["value"]))
            run = s["value"]
        else:
            levels.append((run, run + s["value"]))
            run += s["value"]
    top = max(max(a, b) for a, b in levels) * 1.04
    Y = lambda v: mt + (h - mt - mb) * (1 - v / top)   # noqa: E731
    slot = (w - ml - mr) / len(steps)
    bw = slot * 0.56
    o = [L(ml, Y(0), w - mr, Y(0), C["ink"], 1.2)]
    for i, (s, (a, b)) in enumerate(zip(steps, levels)):
        x = ml + slot * i + (slot - bw) / 2
        marked = s["label"] == c.get("mark")
        fill = C["ink"] if s["kind"] == "total" else (C["card"] if marked else C["mark"])
        y1, y2 = Y(max(a, b)), Y(min(a, b))
        o.append(f'<rect x="{x:.1f}" y="{y1:.1f}" width="{bw:.1f}" height="{max(y2 - y1, 2):.1f}" fill="{fill}"/>')
        if i + 1 < len(steps):
            o.append(L(x + bw, Y(b), x + slot, Y(b), C["cap"], 1, "3 3"))
        words = num(s["value"], c["fmt"]) if s["kind"] == "total" else num(s["value"], {"decimals": c["fmt"]["decimals"]}, sign=True)
        o.append(T(x + bw / 2, y1 - 7, words, fs, C["card"] if marked else C["ink"], "middle", mono=True, bold=marked or s["kind"] == "total"))
        down = 14 if (tall and i % 2 == 1) else 0
        o.append(T(x + bw / 2, Y(0) + fs + 6 + down, s["label"], fs, C["card"] if marked else C["cap"], "middle", bold=marked))
    return "".join(o)


def ring(c, w, h, tall):
    fs = 12.5 if tall else 17
    rows = c["rows"]
    if tall:
        R = 76
        cx, cy = w / 2, R + 2
        lx, ly, lw, rh = 2, 2 * R + 36, w - 4, 21
    else:
        R = h * 0.46
        cx, cy = R + 20, h / 2
        lx, ly, lw, rh = cx + R + 90, h / 2 - (len(rows) * 46) / 2 + 22, w - (cx + R + 90) - 40, 46
    r_in = R * 0.58
    total = sum(q["value"] for q in rows)
    o, ang, k = [], -math.pi / 2, 0
    colours = []
    for q in rows:
        if q["label"] == c["mark"]:
            colours.append(C["card"])
        elif q["label"].startswith("Other"):
            colours.append(C["soft"])
        else:
            colours.append(GREYS[min(k, len(GREYS) - 1)])
            k += 1
    for q, col in zip(rows, colours):
        a2 = ang + 2 * math.pi * q["value"] / total
        big = 1 if a2 - ang > math.pi else 0
        p = lambda rr, t: f"{cx + rr * math.cos(t):.2f} {cy + rr * math.sin(t):.2f}"   # noqa: E731
        o.append(f'<path d="M {p(R, ang)} A {R} {R} 0 {big} 1 {p(R, a2)} L {p(r_in, a2)} A {r_in:.2f} {r_in:.2f} 0 {big} 0 {p(r_in, ang)} Z" fill="{col}" stroke="{C["fog"]}" stroke-width="{1.5 if tall else 2.5}"/>')
        ang = a2
    big_fs = 22 if tall else 44
    o.append(T(cx, cy + big_fs * 0.1, f'{c["total"]:,.0f}', big_fs, C["ink"], "middle", mono=True, bold=True))
    unit = c["unit"].split(" ", 1)
    o.append(T(cx, cy + big_fs * 0.1 + fs * 1.25, unit[0], fs - 1, C["cap"], "middle"))
    if len(unit) > 1:
        o.append(T(cx, cy + big_fs * 0.1 + fs * 2.35, unit[1], fs - 1, C["cap"], "middle"))
    v_at, s_at = lx + lw * (0.74 if tall else 0.72), lx + lw
    o.append(T(v_at, ly - rh * 0.95, c["unit"], fs - 2, C["cap"], "end"))
    o.append(T(s_at, ly - rh * 0.95, "share", fs - 2, C["cap"], "end"))
    for i, (q, col) in enumerate(zip(rows, colours)):
        y = ly + rh * i
        marked = q["label"] == c["mark"]
        sw = fs * 0.8
        o.append(f'<rect x="{lx:.1f}" y="{y - sw + 1:.1f}" width="{sw:.1f}" height="{sw:.1f}" fill="{col}"/>')
        o.append(T(lx + sw + 8, y, q["label"], fs, C["card"] if marked else C["ink"], bold=marked))
        o.append(T(v_at, y, f'{q["value"]:,.0f}', fs, C["card"] if marked else C["ink"], "end", mono=True, bold=marked))
        o.append(T(s_at, y, num(q["share"], c["fmt"], 1), fs, C["card"] if marked else C["ink"], "end", mono=True, bold=marked))
    return "".join(o)


def range_bars(c, w, h, tall):
    fs = 11.5 if tall else 15
    ml, mr, mt, mb = (30, 4, 52, 26) if tall else (50, 20, 62, 34)
    rows = c["rows"]
    lo = min(0.0, math.floor(min(q["low"] for q in rows) / 10) * 10)
    hi = math.ceil(max(q["high"] for q in rows) / 10) * 10
    Y = lambda v: mt + (h - mt - mb) * (1 - (v - lo) / (hi - lo))   # noqa: E731
    o = [T(0, fs, c["unit"], fs, C["cap"]), T(0, fs * 2.35, c["note"], fs, C["cap"])]
    st = step_for(hi - lo, 6)
    v = lo
    while v <= hi + 1e-9:
        o.append(L(ml, Y(v), w - mr, Y(v), C["ink"] if abs(v) < 1e-9 else C["rule"], 1.2 if abs(v) < 1e-9 else 1))
        o.append(T(ml - 6, Y(v) + fs * 0.35, f"{v:,.0f}", fs - 0.5, C["cap"], "end", mono=True))
        v += st
    slot = (w - ml - mr) / len(rows)
    bw = slot * (0.5 if tall else 0.46)
    for i, q in enumerate(rows):
        x = ml + slot * i + (slot - bw) / 2
        marked = q["label"] == c["mark"]
        o.append(f'<rect x="{x:.1f}" y="{Y(q["high"]):.1f}" width="{bw:.1f}" height="{Y(q["low"]) - Y(q["high"]):.1f}" fill="{C["card"] if marked else GREYS[1]}"/>')
        o.append(T(x + bw / 2, Y(q["high"]) - 6, f'{q["note"]:.0f}%', fs - (1.5 if tall else 0), C["card"] if marked else C["ink"], "middle", mono=True, bold=marked))
        if not tall or i % 2 == 0:
            o.append(T(x + bw / 2, h - mb + fs + 6, q["label"], fs, C["card"] if marked else C["cap"], "middle", bold=marked))
        if marked or i == 0:
            for key in ("high", "low"):
                inside = Y(q[key]) + (fs + 2 if key == "high" else -5)
                if Y(q["low"]) - Y(q["high"]) > 2.6 * fs and not tall:
                    o.append(T(x + bw / 2, inside, f'{q[key]:,.0f}', fs - 2, C["fog"], "middle", mono=True))
    return "".join(o)


def ranks(c, w, h, tall):
    fs = 12 if tall else 15.5
    ml, mr, mt, mb = (20, 116, 12, 26) if tall else (200, 210, 14, 32)
    xs, series = c["x"], c["series"]
    n = len(series)
    X = lambda i: ml + (w - ml - mr) * i / (len(xs) - 1)      # noqa: E731
    Y = lambda rk: mt + (h - mt - mb) * (rk - 1) / (n - 1)    # noqa: E731
    o = []
    for i, x in enumerate(xs):
        if i in (0, len(xs) - 1) or (int(x) % 5 == 0 and 2 < i < len(xs) - 3):
            o.append(L(X(i), mt - 6, X(i), h - mb + 4))
            o.append(T(X(i), h - mb + fs + 8, x, fs - 1, C["cap"], "middle", mono=True))
    dec = 0 if tall else 1
    order = sorted(series, key=lambda q: q["name"] == c["mark"])        # the marked line is drawn last, on top
    for q in order:
        marked = q["name"] == c["mark"]
        col = C["card"] if marked else GREYS[min(1 + q["ranks"][-1] // 2, len(GREYS) - 2)]
        pts = " ".join(f"{X(i):.1f},{Y(rk):.1f}" for i, rk in enumerate(q["ranks"]))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{C["fog"]}" stroke-width="{(5 if tall else 7) if marked else (4 if tall else 5.5)}" stroke-linejoin="round"/>')
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{(2.8 if tall else 4) if marked else (1.8 if tall else 2.4)}" stroke-linejoin="round" stroke-linecap="round"/>')
        for i in (0, len(xs) - 1):
            o.append(f'<circle cx="{X(i):.1f}" cy="{Y(q["ranks"][i]):.1f}" r="{(3.4 if tall else 5) if marked else (2.6 if tall else 4)}" fill="{col}"/>')
        y0, y1 = Y(q["ranks"][0]) + fs * 0.35, Y(q["ranks"][-1]) + fs * 0.35
        if tall:
            o.append(T(ml - 9, y0, str(q["ranks"][0]), fs, C["cap"], "end", mono=True))
        else:
            o.append(T(ml - 14, y0, f'{q["name"]} {num(q["first"], c["fmt"], dec)}', fs, C["card"] if marked else C["ink"], "end", bold=marked))
        o.append(T(w - mr + (9 if tall else 14), y1, f'{q["name"]} {num(q["last"], c["fmt"], dec)}', fs, C["card"] if marked else C["ink"], bold=marked))
    return "".join(o)


def yearlines(c, w, h, tall):
    fs = 12 if tall else 15
    ml, mr, mt, mb = (36, 40, 12, 26) if tall else (54, 64, 14, 34)
    lines, xs = c["lines"], c["x"]
    ymax = math.ceil(max(max(q["values"]) for q in lines) / 10) * 10
    X = lambda i: ml + (w - ml - mr) * i / (len(xs) - 1)   # noqa: E731
    Y = lambda v: mt + (h - mt - mb) * (1 - v / ymax)      # noqa: E731
    o = []
    for v in range(0, ymax + 1, step_for(ymax, 6)):
        o.append(L(ml, Y(v), w - mr, Y(v), C["ink"] if v == 0 else C["rule"], 1.2 if v == 0 else 1))
        o.append(T(ml - 6, Y(v) + fs * 0.35, num(v, c["fmt"]), fs - 1, C["cap"], "end", mono=True))
    for i, x in enumerate(xs):
        o.append(T(X(i), h - mb + fs + 6, x[0] if tall else x, fs - 1, C["cap"], "middle"))
    ends = []
    for q in sorted(lines, key=lambda q: (q["name"] == c["mark"]) * 2 + (q["name"] == c["base"])):
        marked, base = q["name"] == c["mark"], q["name"] == c["base"]
        col = C["card"] if marked else (C["ink"] if base else C["mark"])
        wd = (3.2 if marked else 2.4 if base else 1.2) * (0.8 if tall else 1)
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(q["values"]))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{wd:.1f}" stroke-linejoin="round" stroke-linecap="round" opacity="{1 if marked or base else 0.75}"/>')
        if marked or base:
            ends.append([Y(q["values"][-1]) + fs * 0.35, q["name"], col])
    ends.sort()
    for a, b in zip(ends, ends[1:]):
        if b[0] - a[0] < fs + 1:
            b[0] = a[0] + fs + 1
    for y, name, col in ends:
        o.append(T(w - mr + 8, y, name, fs, col, mono=True, bold=True))
    return "".join(o)


def band(c, w, h, tall):
    fs = 12 if tall else 15
    ml, mr, mt, mb = (46, 10, 34, 26) if tall else (72, 24, 40, 34)
    xs, line, low, high = c["x"], c["line"]["values"], c["low"], c["high"]
    st = 10000
    lo = math.floor(min(low + line) / st) * st
    hi = math.ceil(max(high + line) / st) * st
    X = lambda i: ml + (w - ml - mr) * i / (len(xs) - 1)           # noqa: E731
    Y = lambda v: mt + (h - mt - mb) * (1 - (v - lo) / (hi - lo))  # noqa: E731
    o = []
    v = lo
    while v <= hi:
        o.append(L(ml, Y(v), w - mr, Y(v)))
        o.append(T(ml - 6, Y(v) + fs * 0.35, f"{v:,.0f}", fs - 1, C["cap"], "end", mono=True))
        v += st
    poly = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(high)) + " " + " ".join(f"{X(i):.1f},{Y(low[i]):.1f}" for i in range(len(xs) - 1, -1, -1))
    o.append(f'<polygon points="{poly}" fill="{C["soft"]}"/>')
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(line))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{C["card"]}" stroke-width="{2.6 if tall else 3.6}" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, v in enumerate(line):
        o.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="{2.6 if tall else 4}" fill="{C["card"]}"/>')
    k = max(range(len(line)), key=lambda i: line[i])
    o.append(T(X(k) + (8 if tall else 12), Y(line[k]) - 4, num(line[k], c["fmt"]), fs, C["card"], mono=True, bold=True, halo=True))
    for i, x in enumerate(xs):
        if not tall or i % 2 == 0:
            o.append(T(X(i), h - mb + fs + 6, x, fs - 1, C["cap"], "end" if (tall and i == len(xs) - 1) else "middle"))
    o.append(T(ml - 6, mt - 9, "MW", fs - 1, C["cap"], "end"))
    o.append(L(0, fs * 0.65, 18, fs * 0.65, C["card"], 3))
    o.append(T(24, fs, c["line"]["name"], fs, C["card"], bold=True))
    kx = 24 + len(c["line"]["name"]) * fs * 0.62 + 14
    o.append(f'<rect x="{kx:.1f}" y="{fs * 0.15:.1f}" width="18" height="{fs * 0.9:.1f}" fill="{C["soft"]}"/>')
    o.append(T(kx + 24, fs, c["band"], fs, C["cap"]))
    return "".join(o)


CHART = {"scatter": scatter, "waterfall": waterfall, "ring": ring, "range": range_bars, "ranks": ranks, "yearlines": yearlines, "band": band}


# ---- the frame, to the measures of site/scripts/research-daily-stills.mjs --------------------------------------------
def frame(f, W, tall):
    pad = W * (0.0667 if tall else 0.0375)
    kicker = max(13, W * (0.0315 if tall else 0.0177))
    title = max(18 if tall else 22, W * (0.0574 if tall else 0.0323))
    source = max(12, W * (0.0195 if tall else 0.0109))
    inner = W - 2 * pad
    cw, ch = round(inner), round(inner * 1.02 if tall else inner / 2.55)
    title_lines = wrap(f["title"], int(inner // (title * 0.55)) - (0 if tall else 1))   # the first set's 0.5 let a line of capitals run past the frame
    source_lines = wrap(f["source"], int(inner // (source * 0.5)))
    if len(title_lines) > 2:
        raise SystemExit(f"{f['id']}: the title takes {len(title_lines)} lines in the {'tall' if tall else 'wide'} frame; two is the most")
    y = pad + kicker
    o = [f'<text x="{pad}" y="{y}" font-size="{kicker}"><tspan font-family="{SERIF}" font-weight="600" fill="{C["card"]}">ERW</tspan>'
         f'<tspan font-family="{SANS}" fill="{C["ink"]}" dx="{kicker * 0.3}" font-size="{kicker * 0.956}">Research</tspan></text>']
    y += W * (0.026 if tall else 0.0125)
    for line in title_lines:
        y += title * 1.1
        o.append(f'<text x="{pad}" y="{y - title * 0.18}" font-family="{SERIF}" font-weight="600" font-size="{title}" fill="{C["ink"]}">{esc(line)}</text>')
    y += W * (0.04 if tall else 0.02)
    o.append(f'<g transform="translate({pad} {y})">{CHART[f["chart"]["type"]](f["chart"], cw, ch, tall)}</g>')
    y += ch + W * (0.04 if tall else 0.016)
    o.append(f'<rect x="{pad}" y="{y}" width="{inner}" height="2" fill="{C["rule"]}"/>')
    y += 2 + W * (0.028 if tall else 0.012)
    for line in source_lines:
        y += source * 1.42
        o.append(f'<text x="{pad}" y="{y - source * 0.35}" font-family="{SANS}" font-size="{source}" fill="{C["cap"]}">{esc(line)}</text>')
    H = math.ceil(y + pad)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{C["fog"]}"/>{"".join(o)}</svg>'
    return svg, len(title_lines), len(source_lines), H


def main():
    if len(sys.argv) < 2:
        raise SystemExit("give a folder for the PNG files")
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    svgs = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(tempfile.mkdtemp())
    svgs.mkdir(parents=True, exist_ok=True)
    findings = json.loads((HERE / "findings2.json").read_text(encoding="utf-8"))
    args = []
    for f in findings:
        for name, W, tall, density in (("wide", 1200, False, 72), ("tall", 358, True, 144)):
            svg, tl, sl, H = frame(f, W, tall)
            p = svgs / f"{f['id']}_{name}.svg"
            p.write_text(svg, encoding="utf-8")
            args += [str(p), str(out / f"{f['id']}_{name}.png"), str(density)]
            print(f"{f['date']} {f['id']} {name}: {W} x {H} (title {tl} lines, source {sl})")
    done = subprocess.run(["node", str(HERE / "raster2.mjs"), *args], capture_output=True, text=True)
    print(done.stdout.strip())
    if done.returncode != 0:
        raise SystemExit(f"the PNG files were not written: {done.stderr[-800:]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
