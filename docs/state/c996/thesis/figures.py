#!/usr/bin/env python
"""The figures of the geothermal thesis (chain 996, part D).

Reads the data files under charts/ beside this file and writes one figure a page
under figures/, each as SVG and as PNG (1600 pixels wide, white ground), the name
matching its data file's. Each figure is drawn from exactly one data file. No
number is invented: a label is a value of the file, rounded for the label, or a
sum, a share or a count of the file's own rows. A headline is the page's own,
shortened, and each is checked against the file before the figure is drawn.

    python figures.py            draw every figure
    python figures.py --set      also set the figure line under each page's headline
                                 in geothermal_thesis_v3.md (one line a page)

Exit code: 0 drawn; 1 a file, a column or a row is missing, or a file no longer
gives the figure its headline states.

Design: docs/brand.md, sections 1, 2 and 6. Source Serif 4 and IBM Plex Sans are
used where the machine has them. Georgia, the serif fallback, is passed over for
DejaVu Serif because its figures are not lining (brand.md, section 1).
"""
import csv
import datetime
import io
import os
import re
import sys
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.transforms as mtrans  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CHARTS = os.path.join(HERE, "charts")
OUT = os.path.join(HERE, "figures")
THESIS = os.path.join(HERE, "geothermal_thesis_v3.md")
PRE = "geothermal_2026_"

W = 10.0  # inches; at 160 dots an inch the PNG is 1600 pixels wide
DPI = 160
M = 0.35  # the left and right margin, inches

INK = "#2E2D29"
CARD = "#8C1515"
BLUE = "#3C6E9E"
GREY = "#6B675F"
LGREY = "#8F8A80"
RULE = "#E3DED1"
FOG = "#F7F3EA"
CAP = "#6B675F"
COL = {"ink": INK, "card": CARD, "blue": BLUE, "grey": GREY, "lgrey": LGREY}

TEXT = 11.5  # points: 12 px of the brand at half the PNG's width
SMALL = 10.8


def fail(msg):
    sys.stderr.write("figures.py: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail("the file no longer agrees with the figure's headline: " + msg)


def pick(names, fallback):
    have = {f.name for f in font_manager.fontManager.ttflist}
    for n in names:
        if n in have:
            return n
    return fallback


SERIF = pick(["Source Serif 4", "Source Serif Pro"], "DejaVu Serif")
SANS = pick(["IBM Plex Sans", "Segoe UI"], "DejaVu Sans")

plt.rcParams.update({
    "font.family": SANS,
    "font.size": TEXT,
    "axes.unicode_minus": False,
    "svg.fonttype": "path",
    "svg.hashsalt": "erw-c996-figures",
    "hatch.linewidth": 0.8,
    "text.color": INK,
})

HEAD = dict(fontfamily=SERIF, fontsize=17, fontweight="bold", color=INK)
SUBT = dict(fontsize=TEXT, color=CAP)
SRC = dict(fontsize=SMALL, color=CAP)


# ---------------------------------------------------------------- reading

def read(name, need):
    """Rows of a data file as dicts, and its comment lines. Comment lines are
    skipped by count from the top, never by a comment character."""
    path = os.path.join(CHARTS, PRE + name + ".csv")
    if not os.path.isfile(path):
        fail("missing data file " + path)
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    pos = 0
    comments = []
    while text.startswith("#", pos):
        end = text.find("\n", pos)
        if end < 0:
            end = len(text)
        comments.append(text[pos:end].rstrip("\r"))
        pos = end + 1
    reader = csv.DictReader(io.StringIO(text[pos:], newline=""))
    rows = list(reader)
    cols = reader.fieldnames or []
    for c in need:
        if c not in cols:
            fail("%s%s.csv has no column %s" % (PRE, name, c))
    if not rows:
        fail("%s%s.csv has no rows" % (PRE, name))
    return rows, comments


def num(row, col, blank_ok=False):
    v = (row[col] or "").strip()
    if v == "" and blank_ok:
        return None
    try:
        return float(v)
    except ValueError:
        fail("column %s holds %r where a number is needed" % (col, v))


def one(rows, col, start):
    for r in rows:
        if r[col].startswith(start):
            return r
    fail("no row whose %s begins %r" % (col, start))


def ids(texts):
    """The source ids (S, T, R and a number) in the given texts, each once, in order."""
    found = []
    for t in texts:
        for m in re.findall(r"\b[STR]\d+\b", t or ""):
            if m not in found:
                found.append(m)
    found.sort(key=lambda s: ("STR".index(s[0]), int(s[1:])))
    return found


def source(what, name):
    return "Source: ERW from %s; data: %s%s.csv" % (what, PRE, name)


def money(v):
    return "{:,.1f}".format(v)


def wrapc(text, n):
    return textwrap.wrap(text, n) or [""]


# ---------------------------------------------------------------- the frame

def wrap_px(fig, text, max_in, kw):
    r = fig.canvas.get_renderer()
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        t = fig.text(0, 0, trial, **kw)
        wide = t.get_window_extent(r).width > max_in * fig.dpi
        t.remove()
        if wide and cur:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def text_in(fig, text, kw):
    t = fig.text(0, 0, text, **kw)
    w = t.get_window_extent(fig.canvas.get_renderer()).width / fig.dpi
    t.remove()
    return w


def style(kind):
    if kind == "reported":
        return dict(facecolor="white", edgecolor=INK, linewidth=1.3)
    if kind == "hatch":
        return dict(facecolor="white", edgecolor=LGREY, linewidth=0.8, hatch="////")
    if kind == "band":
        return dict(facecolor=FOG, edgecolor=RULE, linewidth=0.8)
    return dict(facecolor=COL[kind], edgecolor="white", linewidth=0.8)


class Fig:
    """A figure with its headline, subtitle, key and source line; the body is free."""

    def __init__(self, name, headline, subtitle, src, body, key=None):
        s = plt.figure(figsize=(W, 2), dpi=DPI)
        maxw = W - 2 * M
        hl = wrap_px(s, headline, maxw, HEAD)
        sub = wrap_px(s, subtitle, maxw, SUBT)
        srcl = wrap_px(s, src, maxw, SRC)
        keyl = []
        if key:
            line, x = [], 0.0
            for kind, label in key:
                w = 0.32 + text_in(s, label, SRC) + 0.30
                if line and x + w > maxw:
                    keyl.append(line)
                    line, x = [], 0.0
                line.append((kind, label, x))
                x += w
            keyl.append(line)
        plt.close(s)
        head = 0.26 + 0.335 * len(hl) + 0.05 + 0.225 * len(sub) + 0.27 * len(keyl) + 0.16
        foot = 0.14 + 0.195 * len(srcl) + 0.16
        self.H = H = head + body + foot
        self.name, self.body, self.foot = name, body, foot
        self.fig = fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor="white")
        y = H - 0.26
        for ln in hl:
            fig.text(M / W, y / H, ln, va="top", **HEAD)
            y -= 0.335
        y -= 0.05
        for ln in sub:
            fig.text(M / W, y / H, ln, va="top", **SUBT)
            y -= 0.225
        for line in keyl:
            y -= 0.27
            for kind, label, x in line:
                self._swatch(kind, M + x, y + 0.10)
                fig.text((M + x + 0.32) / W, (y + 0.10) / H, label, va="center", **SRC)
        yb = 0.14
        for ln in reversed(srcl):
            fig.text(M / W, yb / H, ln, va="bottom", **SRC)
            yb += 0.195

    def _swatch(self, kind, x, y):
        fig, H = self.fig, self.H
        if ":" in kind:
            mark, col = kind.split(":")
            fig.add_artist(Line2D([(x + 0.11) / W], [y / H], marker={"sq": "s", "circ": "o", "diam": "D"}[mark],
                                  color=COL[col], markersize=8, linestyle="", transform=fig.transFigure))
        else:
            fig.add_artist(Rectangle((x / W, (y - 0.065) / H), 0.22 / W, 0.13 / H,
                                     transform=fig.transFigure, **style(kind)))

    def axes(self, left=M, right=M, top=0.0, bottom=0.0):
        """Axes inside the body; the four arguments are inches from the figure's left and
        right edges and from the body's top and bottom."""
        ax = self.fig.add_axes([left / W, (self.foot + bottom) / self.H,
                                (W - left - right) / W, (self.body - top - bottom) / self.H])
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.tick_params(length=0, labelsize=SMALL, colors=CAP)
        ax.set_facecolor("none")
        return ax

    def save(self):
        os.makedirs(OUT, exist_ok=True)
        base = os.path.join(OUT, PRE + self.name)
        self.fig.savefig(base + ".png", dpi=DPI, facecolor="white")
        self.fig.savefig(base + ".svg", facecolor="white", metadata={"Date": None})
        plt.close(self.fig)


# ---------------------------------------------------------------- ranked bars

def rows_height(rows):
    h = 0.06
    for r in rows:
        if r.get("header"):
            h += 0.50
        else:
            extra = len(r["label"]) - 1 + len(r.get("sub", []))
            h += 0.37 + 0.215 * extra + (0.05 if extra else 0)
    return h


def draw_hbars(F, ax, rows, xmax, label_in=M, bar_h=0.20, top=0.0):
    """Horizontal bars, one row each, in the order given. A row: label (a list of
    lines), sub (lines in the captions grey), segs ((value, kind) or (value, kind,
    words inside)), text (the value's label), or header (a group's title)."""
    y0, y1 = ax.get_ylim() if ax.get_ylim() != (0.0, 1.0) else (0, F.body)
    ax.set_xlim(0, xmax)
    ax.set_ylim(y0, y1)
    ax.set_xticks([])
    ax.set_yticks([])
    tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
    y = y1 - top
    first_bar, last_bar = None, None
    for r in rows:
        if r.get("header"):
            if first_bar is not None:  # the zero line stops at a group's title
                ax.plot([0, 0], [last_bar - 0.16, first_bar + 0.16], color=INK, lw=0.8, zorder=4)
                first_bar = None
            ax.text(label_in / W, y - 0.33, r["header"], transform=tr, va="center",
                    fontsize=TEXT, fontweight="bold", color=INK, clip_on=False)
            y -= 0.50
            continue
        yc = y - 0.19
        first_bar = yc if first_bar is None else first_bar
        last_bar = yc
        k = 0
        for ln in r["label"]:
            ax.text(label_in / W, yc - 0.215 * k, ln, transform=tr, va="center",
                    fontsize=TEXT, color=r.get("label_color", INK), clip_on=False)
            k += 1
        for ln in r.get("sub", []):
            ax.text(label_in / W, yc - 0.215 * k - 0.02, ln, transform=tr, va="center",
                    fontsize=SMALL, color=CAP, clip_on=False)
            k += 1
        x = 0.0
        for seg in r.get("segs", []):
            v, kind = seg[0], seg[1]
            if v and v > 0:
                ax.barh(yc, v, left=x, height=bar_h, zorder=2, **style(kind))
                if len(seg) > 2 and seg[2]:
                    ax.text(x + v / 2, yc, seg[2], color="white", ha="center", va="center",
                            fontsize=SMALL, zorder=3)
                x += v
        if r.get("text"):
            ax.annotate(r["text"], (x, yc), xytext=(6, 0), textcoords="offset points",
                        va="center", fontsize=TEXT, color=r.get("text_color", INK),
                        annotation_clip=False)
        extra = k - 1
        y -= 0.37 + 0.215 * extra + (0.05 if extra else 0)
    if first_bar is not None:
        ax.plot([0, 0], [last_bar - 0.16, first_bar + 0.16], color=INK, lw=0.8, zorder=4)


FIGS = []


def figure(page, name, headline):
    def deco(fn):
        FIGS.append((page, name, headline, fn))
        return fn
    return deco


# ---------------------------------------------------------------- page 1

@figure(1, "niche_scoreboard",
        "One company holds 54.0% of the USD 1,876.0 million of private money in the 15 core companies")
def niche_scoreboard(name, headline):
    rows, _ = read(name, ["what", "value", "unit", "source", "tier"])
    core = one(rows, "what", "private money of the core companies")
    alls = one(rows, "what", "the same with the edge companies")
    rep = one(rows, "what", "core and edge, with the reported tier")
    fervo = one(rows, "what", "of the core's money, Fervo Energy")
    n_all = one(rows, "what", "companies in the thesis")
    n_core = one(rows, "what", "of them core")
    c, a, p, f = num(core, "value"), num(alls, "value"), num(rep, "value"), num(fervo, "value")
    check(rep["tier"] == "reported" and core["tier"] == "first", "the tiers of the rows")
    check(round(100 * f / c, 1) == 54.0 and c == 1876.0 and int(num(n_core, "value")) == 15, "54.0% of 1,876.0 in 15")
    bars = [
        {"label": ["The %d core companies, first tier" % num(n_core, "value")],
         "segs": [(f, "card", "Fervo Energy %s" % money(f)), (c - f, "grey", "other core companies")],
         "text": money(c)},
        {"label": ["Core and edge, %d companies, first tier" % num(n_all, "value")],
         "segs": [(a, "grey")], "text": money(a)},
        {"label": ["Core and edge with the reported tier"],
         "segs": [(p, "reported")], "text": money(p) + " (reported)", "text_color": CAP},
    ]
    files = []
    for r in (core, alls, rep, fervo):
        b = os.path.basename(r["source"])
        if b not in files:
            files.append(b)
    F = Fig(name, headline,
            "Private rounds and offerings with a sum in US dollars, USD million, all years to December 2026",
            source("the thesis's files " + ", ".join(files), name), rows_height(bars),
            key=[("card", "Fervo Energy, first tier"), ("grey", "other companies, first tier (a round's own page or a filing)"),
                 ("reported", "with what named papers reported")])
    draw_hbars(F, F.axes(left=3.55, right=1.75), bars, p)
    F.save()


# ---------------------------------------------------------------- page 3

@figure(3, "map_boxes",
        "The map: 36 companies in seven boxes, and 69.2% of the private money sits with those that build and run the wells")
def map_boxes(name, headline):
    cols = ["segment", "companies", "of_them_core", "first_tier_core_usd_million", "first_tier_all_usd_million",
            "with_the_reported_tier_usd_million", "share_of_first_tier_percent", "source"]
    rows, _ = read(name, cols)
    top = one(rows, "segment", "Build and run the wells")
    check(num(top, "share_of_first_tier_percent") == 69.2 and len(rows) == 7
          and sum(int(num(r, "companies")) for r in rows) == 36, "69.2%, seven boxes, 36 companies")
    bw, bh, gap = (W - 2 * M - 3 * 0.15) / 4, 2.2, 0.2
    body = 2 * bh + gap
    F = Fig(name, headline,
            "Boxes in the order of the chain. Each: its companies, and their private money in USD million, all years; "
            "the bar inside is on one scale for all seven",
            source(", ".join(ids(r["source"] for r in rows)) + " and the rounds' own pages", name), body,
            key=[("card", "the box of the headline, first tier"), ("grey", "first tier"),
                 ("reported", "with the reported tier (what named papers reported)")])
    ax = F.axes(left=M - 0.03, right=M - 0.03, top=-0.03, bottom=-0.03)
    ax.set_xlim(-0.03, W - 2 * M + 0.03)
    ax.set_ylim(-0.03, body + 0.03)
    ax.set_xticks([])
    ax.set_yticks([])
    scale =(bw - 0.3) / max(num(r, "with_the_reported_tier_usd_million") for r in rows)
    for i, r in enumerate(rows):
        row, col = (0, i) if i < 4 else (1, i - 4)
        x0 = col * (bw + 0.15)
        yt = body - row * (bh + gap)
        ax.add_patch(Rectangle((x0, yt - bh), bw, bh, facecolor="white", edgecolor=RULE, linewidth=1.2))
        alls = num(r, "first_tier_all_usd_million")
        core = num(r, "first_tier_core_usd_million")
        rep = num(r, "with_the_reported_tier_usd_million")
        hot = r is top
        tx = x0 + 0.15
        for k, ln in enumerate(wrapc(r["segment"], 24)):
            ax.text(tx, yt - 0.24 - 0.21 * k, ln, fontsize=TEXT, fontweight="bold", color=INK, va="center")
        ax.text(tx, yt - 0.72, "%d companies, %d core" % (num(r, "companies"), num(r, "of_them_core")),
                fontsize=SMALL, color=CAP, va="center")
        ax.text(tx, yt - 1.05, money(alls) if alls else "0", fontfamily=SERIF, fontsize=17, fontweight="bold",
                color=CARD if hot else INK, va="center")
        ax.text(tx, yt - 1.36, "first tier, %s%% of the whole" % r["share_of_first_tier_percent"],
                fontsize=SMALL, color=CAP, va="center")
        ax.text(tx, yt - 1.57, "of it core: %s" % (money(core) if core else "0"), fontsize=SMALL, color=CAP, va="center")
        yb = yt - 1.86
        if rep > alls:
            ax.add_patch(Rectangle((tx, yb), rep * scale, 0.15, **style("reported")))
            ax.text(tx, yt - 2.04, "reported tier: %s" % money(rep), fontsize=SMALL, color=CAP, va="center")
        if alls:
            ax.add_patch(Rectangle((tx, yb), alls * scale, 0.15, **style("card" if hot else "grey")))
        ax.plot([tx, tx], [yb - 0.03, yb + 0.18], color=INK, lw=0.8)
    F.save()


# ---------------------------------------------------------------- page 4

@figure(4, "additions_annual",
        "Contracts run ahead of plant: 1,204 MW under contract against 1,453.2 MW started in the 25 years to 2025")
def additions_annual(name, headline):
    rows, comments = read(name, ["year", "added_nameplate_mw", "units", "table",
                                 "under_contract_to_named_buyers_mw", "under_contract_sources"])
    full = [r for r in rows if r["year"].strip().isdigit()]
    part = [r for r in rows if not r["year"].strip().isdigit()]
    total = sum(num(r, "added_nameplate_mw") for r in full)
    units = sum(int(num(r, "units")) for r in full)
    best = max(full, key=lambda r: num(r, "added_nameplate_mw"))
    contract = {num(r, "under_contract_to_named_buyers_mw") for r in rows}
    check(round(total, 1) == 1453.2 and len(full) == 25 and contract == {1204.0}, "1,204 against 1,453.2 MW in 25 years")
    under = contract.pop()
    totals = [
        {"label": ["Started in the %d years, %s to %s (%d units)" % (len(full), full[0]["year"], full[-1]["year"], units)],
         "segs": [(total, "grey")], "text": "{:,.1f} MW".format(total)},
        {"label": ["Under contract to named buyers (one sum, not a year's)"],
         "segs": [(under, "card")], "text": "{:,.0f} MW".format(under), "text_color": CARD},
    ]
    strip = rows_height(totals)
    F = Fig(name, headline,
            "Megawatts under contract to named buyers in December 2026, beside the nameplate megawatts of the geothermal "
            "units started in the United States, in all and year by year, %s to %s" % (full[0]["year"], full[-1]["year"]),
            source("ERW tables geothermal_additions_annual and eia860m_operating_generators (%s), from EIA-860M, and for "
                   "the contracts %s" % (", ".join(ids(r["table"] for r in rows)),
                                         ", ".join(ids(r["under_contract_sources"] for r in rows))), name),
            strip + 0.55 + 3.6,
            key=[("card", "under contract to named buyers"), ("grey", "started: the 25 years, or a whole year"),
                 ("hatch", "the year under way: %s" % ", ".join(r["year"] for r in part))])
    axt = F.axes(left=4.75, right=1.35, bottom=F.body - strip)
    axt.set_ylim(0, strip)
    draw_hbars(F, axt, totals, max(total, under))
    ax = F.axes(left=0.85, right=0.45, bottom=0.55, top=strip + 0.55)
    F.fig.text(M / W, (F.foot + F.body - strip - 0.3) / F.H, "The megawatts started, year by year", va="center",
               fontsize=TEXT, fontweight="bold", color=INK)
    ticks = [0, 50, 100, 150, 200]
    for t in ticks:
        ax.axhline(t, color=INK if t == 0 else RULE, lw=0.8, zorder=3 if t == 0 else 0)
    for i, r in enumerate(rows):
        v = num(r, "added_nameplate_mw")
        kind = "hatch" if r in part else "grey"
        ax.bar(i, v, width=0.72, zorder=2, **style(kind))
        if r is best:
            ax.annotate("%s MW in %s, the largest year" % (r["added_nameplate_mw"], r["year"]), (i + 0.36, v),
                        xytext=(0, 5), textcoords="offset points", ha="right", fontsize=TEXT, color=INK)
        else:
            ax.annotate("%.0f" % v, (i, v), xytext=(0, 3), textcoords="offset points", ha="center",
                        fontsize=SMALL, color=CAP)
    ax.set_yticks(ticks)
    ax.set_yticklabels(["%d MW" % t if t == ticks[-1] else str(t) for t in ticks])
    xt = [i for i, r in enumerate(rows) if r in part or i % 2 == 1]
    ax.set_xticks(xt)
    ax.set_xticklabels(["\n".join(wrapc(rows[i]["year"], 8)) for i in xt])
    ax.set_xlim(-0.7, len(rows) - 0.3)
    ax.set_ylim(0, 235)
    F.save()


# ---------------------------------------------------------------- page 5

@figure(5, "wells_tests", "The wells have begun to report: five published flow tests, the longest 37 days")
def wells_tests(name, headline):
    rows, _ = read(name, ["site", "who_ran_and_reports_it", "when", "days", "flow", "temperature", "result", "source",
                          "one_of_the_five_flow_tests"])
    five = [r for r in rows if r["one_of_the_five_flow_tests"] == "yes"]
    rest = [r for r in rows if r["one_of_the_five_flow_tests"] != "yes"]
    check(len(five) == 5, "five flow tests")
    rows = five + rest
    parsed = []
    for r in rows:
        d = r["days"].strip()
        if d == "":
            parsed.append((None, "days not given"))
        elif d.endswith("hours"):
            parsed.append((float(d.split()[0]) / 24.0, d))
        else:
            parsed.append((num(r, "days"), "%s days" % d))
    longest = max(v for v, _ in parsed[:len(five)] if v is not None)
    check(longest == 37.0, "the longest test, 37 days")
    bars = [{"header": "The %d flow tests of the headline: a flow on the page" % len(five)}]
    for r, (v, label) in zip(rows, parsed):
        if rest and r is rest[0]:
            bars.append({"header": "The file's %d other rows: no flow on the page, so not counted as tests" % len(rest)})
        flow = "flow not given" if r["flow"].strip() == "not given" else r["flow"]
        temp = "temperature not given" if r["temperature"].strip() == "not given" else r["temperature"]
        said = "; ".join(x for x in (flow, temp, r["result"]) if x.strip())
        bars.append({"label": wrapc(r["site"], 56),
                     "sub": wrapc("%s; %s" % (r["who_ran_and_reports_it"], r["when"]), 66) + wrapc(said, 66),
                     "segs": [(v, "card" if v == longest else "grey")] if v else [],
                     "text": label, "text_color": INK if v else CAP})
    F = Fig(name, headline,
            "Days of flow in each published test of an engineered well in the United States, 2023 to 2026, with who reports "
            "it. A row with no count of days on its page has no bar",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "the longest test"), ("grey", "another test with a count of days")])
    draw_hbars(F, F.axes(left=5.95, right=1.25), bars, 37.0)
    F.save()


# ---------------------------------------------------------------- page 6

@figure(6, "fervo_value",
        "The one exit: Fervo's shares were worth USD 286.2 million at the start of 2024, USD 7,939.7 million at the "
        "offering price and USD 5,204.2 million on 23 December 2026")
def fervo_value(name, headline):
    rows, _ = read(name, ["when", "shares_thousand", "price_usd", "value_usd_million", "basis", "source"])
    hot = [one(rows, "when", "1 January 2024"), one(rows, "when", "after the offering"), one(rows, "when", "close (")]
    check([num(r, "value_usd_million") for r in hot] == [286.2, 7939.7, 5204.2], "286.2, 7,939.7 and 5,204.2")
    bars = []
    for r in rows:
        v = num(r, "value_usd_million")
        bars.append({"label": wrapc(r["when"], 50),
                     "sub": ["{:,.0f} thousand shares at USD {}".format(num(r, "shares_thousand"), r["price_usd"])],
                     "segs": [(v, "card" if any(r is h for h in hot) else "grey")], "text": money(v)})
    F = Fig(name, headline,
            "All shares outstanding times one price, USD million, in order of time: the latest preferred series' price, "
            "the offering price, then a close. Sums made in the thesis, not valuations anyone stated",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "the three values of the headline"), ("grey", "the other dates of the file")])
    draw_hbars(F, F.axes(left=4.75, right=1.0), bars, max(num(r, "value_usd_million") for r in rows))
    F.save()


# ---------------------------------------------------------------- page 7

@figure(7, "capital_category", "The capital of twelve months: USD 3,221.4 million, 80.6% of it Fervo's")
def capital_category(name, headline):
    rows, _ = read(name, ["category", "who", "usd_million", "date", "source", "in_niche_total", "in_the_page_table"])
    rows = [r for r in rows if r["in_the_page_table"] == "yes"]
    check(len(rows) == 12, "the 12 rows of the page's table")
    inn = [r for r in rows if r["in_niche_total"] == "yes"]
    out = [r for r in rows if r["in_niche_total"] != "yes"]
    total = sum(num(r, "usd_million") for r in inn)
    fervo = sum(num(r, "usd_million") for r in inn if r["who"].startswith("Fervo Energy"))
    check(round(total, 1) == 3221.4 and round(100 * fervo / total, 1) == 80.6, "3,221.4 and 80.6%")
    bars = [{"header": "In the total of USD %s million" % money(total)}]
    for r in inn:
        bars.append({"label": wrapc(r["who"], 50), "sub": ["%s, %s" % (r["category"], r["date"])],
                     "segs": [(num(r, "usd_million"), "card" if r["who"].startswith("Fervo Energy") else "grey")],
                     "text": money(num(r, "usd_million"))})
    bars.append({"header": "On the page, not in the total"})
    for r in out:
        bars.append({"label": wrapc(r["who"], 50), "sub": ["%s, %s" % (r["category"], r["date"])],
                     "segs": [(num(r, "usd_million"), "hatch")], "text": money(num(r, "usd_million")),
                     "text_color": CAP})
    F = Fig(name, headline,
            "Money raised or committed from 24 December 2025 to 24 December 2026, USD million, each sum as its page gives it",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "Fervo Energy, in the total"), ("grey", "another company, in the total"),
                 ("hatch", "not in the total: a commitment not closed")])
    draw_hbars(F, F.axes(left=4.85, right=0.85), bars, max(num(r, "usd_million") for r in rows))
    F.save()


# ---------------------------------------------------------------- page 8

@figure(8, "rounds_year",
        "Private rounds: USD 2,210.9 million in the first tier, USD 586.5 million of it in 2026")
def rounds_year(name, headline):
    cols = ["year", "first_tier_usd_million", "of_which_fervo_usd_million", "without_fervo_usd_million",
            "with_the_reported_tier_usd_million", "first_tier_usd_million_to_three_decimals", "in_the_page_table"]
    rows, _ = read(name, cols)
    total = sum(num(r, "first_tier_usd_million_to_three_decimals") for r in rows)
    y26 = one(rows, "year", "2026")
    check(num(y26, "first_tier_usd_million") == 586.5 and round(total, 1) == 2210.9, "586.5 in 2026 of 2,210.9")
    drawn = [r for r in rows if r["in_the_page_table"] == "yes"]
    years = [r for r in drawn if r["year"].strip().isdigit()]
    F = Fig(name, headline,
            "Venture equity rounds and Form D offerings with a sum in US dollars, USD million by year, %s to %s, and the "
            "rounds with no date. A year's figure is a floor" % (years[0]["year"], years[-1]["year"]),
            source("the rounds' own pages and filings (first tier) and named papers (reported tier), row by row in "
                   "%srounds_reported.csv" % PRE, name), 4.3,
            key=[("card", "2026, first tier"), ("blue", "Fervo Energy, first tier"), ("grey", "other companies, first tier"),
                 ("reported", "the year with the reported tier (what named papers reported)")])
    ax = F.axes(left=0.85, right=0.45, bottom=0.45, top=0.3)
    ticks = [0, 200, 400, 600]
    for t in ticks:
        ax.axhline(t, color=INK if t == 0 else RULE, lw=0.8, zorder=3 if t == 0 else 0)
    xs, labels = [], []
    for i, r in enumerate(drawn):
        x = i + (0.0 if r["year"].strip().isdigit() else 0.5)
        f, o = num(r, "of_which_fervo_usd_million"), num(r, "without_fervo_usd_million")
        first, rep = num(r, "first_tier_usd_million"), num(r, "with_the_reported_tier_usd_million")
        hot = r is y26
        if f:
            ax.bar(x - 0.14, f, width=0.5, zorder=2, **style("blue"))
        ax.bar(x - 0.14, o, bottom=f, width=0.5, zorder=2, **style("card" if hot else "grey"))
        ax.bar(x + 0.27, rep, width=0.2, zorder=2, **style("reported"))
        ax.annotate(money(first), (x - 0.14, first), xytext=(0, 3), textcoords="offset points", ha="center",
                    fontsize=SMALL, color=CARD if hot else INK)
        if abs(rep - first) >= 0.05:
            ax.annotate(money(rep) + ("\nreported" if hot else ""), (x + 0.27, max(rep, first)), xytext=(0, 17),
                        textcoords="offset points", ha="center", fontsize=SMALL, color=CAP, linespacing=1.0)
        xs.append(x)
        labels.append(r["year"])
    ax.set_xticks(xs)
    ax.set_xticklabels(labels)
    ax.set_yticks(ticks)
    ax.set_yticklabels(["USD %d m" % t if t == ticks[-1] else str(t) for t in ticks])
    ax.set_xlim(-0.7, xs[-1] + 0.7)
    ax.set_ylim(0, 790)
    F.save()


# ---------------------------------------------------------------- page 9

@figure(9, "investors_multi",
        "The investors: 12 names in two or more companies in the first tier, and a drilling contractor in four")
def investors_multi(name, headline):
    cols = ["investor", "companies", "of_them_by_a_round_page", "of_them_by_its_own_list", "which_companies",
            "kind_of_money", "sources", "two_or_more_in_the_first_tier", "companies_with_the_reported_tier",
            "added_by_report", "reported_sources", "oil_and_gas_name"]
    rows, _ = read(name, cols)
    nabors = one(rows, "investor", "Nabors Industries")
    first = [r for r in rows if r["two_or_more_in_the_first_tier"] == "yes"]
    later = [r for r in rows if r["two_or_more_in_the_first_tier"] != "yes"]
    check(int(num(nabors, "companies")) == 4 and len(first) == 12 and nabors["oil_and_gas_name"] == "yes"
          and nabors["kind_of_money"].startswith("a drilling contractor"), "12 names; Nabors Industries in four")
    bars = [{"header": "In two or more companies in the first tier: %d names" % len(first)}]
    oil = []
    for r in first + later:
        if later and r is later[0]:
            bars.append({"header": "In two or more only with the reported tier: %d names" % len(later)})
        n = int(num(r, "companies"))
        rep = int(num(r, "companies_with_the_reported_tier"))
        hot = r is nabors
        sub = wrapc(r["which_companies"].replace(";", ","), 60) if n <= 4 else ["%d companies, each in the file" % n]
        if r["added_by_report"].strip():
            sub += wrapc("reported: also %s [%s]" % (r["added_by_report"].replace(";", ","), r["reported_sources"]), 60)
        oil.append(r["oil_and_gas_name"] == "yes")
        bars.append({"label": [r["investor"] + (", an oil and gas name" if oil[-1] else "")], "sub": sub,
                     "segs": [(num(r, "of_them_by_a_round_page"), "card" if hot else "grey"),
                              (num(r, "of_them_by_its_own_list"), "lgrey"), (max(rep - n, 0), "reported")],
                     "text": str(n) + (", %d reported" % rep if rep > n else ""),
                     "text_color": CARD if hot else INK, "oil": oil[-1]})
    F = Fig(name, headline,
            "Companies of the thesis in which each investor or funder is named, count, in the order of the page's table",
            source(", ".join(ids([r["sources"] for r in rows] + [r["reported_sources"] for r in rows])), name),
            rows_height(bars),
            key=[("card", "the drilling contractor of the headline"), ("grey", "first tier: named on a round's own page"),
                 ("lgrey", "first tier: on the investor's own portfolio page or the agency's own list"),
                 ("reported", "added by what named papers reported"), ("diam:ink", "an oil and gas name")])
    ax = F.axes(left=5.1, right=1.2)
    draw_hbars(F, ax, bars, 16.0)
    y = F.body
    for r in bars:
        if r.get("header"):
            y -= 0.50
            continue
        if r["oil"]:
            ax.plot([-0.42], [y - 0.19], marker="D", markersize=7, color=INK, clip_on=False, zorder=5)
        extra = len(r["label"]) - 1 + len(r.get("sub", []))
        y -= 0.37 + 0.215 * extra + (0.05 if extra else 0)
    F.save()


# ---------------------------------------------------------------- page 10

@figure(10, "firstcheck_table",
        "The seed list: 16 companies at or before a Series A, USD 108.4 million of private money among 6 of them")
def firstcheck_table(name, headline):
    cols = ["order", "company", "core_or_edge", "private_money_usd_million",
            "private_money_with_the_reported_tier_usd_million", "public_awards_usd_million", "reported_source"]
    rows, _ = read(name, cols)
    firsts = [num(r, "private_money_usd_million") for r in rows]
    check(len(rows) == 16 and round(sum(firsts), 1) == 108.4 and sum(1 for v in firsts if v > 0) == 6,
          "16 companies, 108.4 among 6")
    bars = []
    for r in sorted(rows, key=lambda r: num(r, "order")):
        first = num(r, "private_money_usd_million")
        rep = num(r, "private_money_with_the_reported_tier_usd_million")
        aw = num(r, "public_awards_usd_million")
        words = [money(first)] if first else []
        if rep > first:
            words.append("%s reported [%s]" % (money(rep), r["reported_source"]))
        if not words:
            words.append("no sum on an open page")
        if aw:
            words.append("public awards %s" % money(aw))
        bars.append({"label": [r["company"] + (" (edge)" if r["core_or_edge"] == "edge" else "")],
                     "segs": [(first, "card"), (max(rep - first, 0), "reported")],
                     "text": "; ".join(words), "text_color": INK if first else CAP})
    F = Fig(name, headline,
            "Private money of each company, USD million, all years, least first as the page lists them. "
            "Public awards are written beside the bar and not drawn",
            source("the cards on page 13 and the papers %s" % ", ".join(ids(r["reported_source"] for r in rows)), name),
            rows_height(bars),
            key=[("card", "first tier: a sum on the round's own page or a filing"),
                 ("reported", "reported tier: what a named paper reported")])
    draw_hbars(F, F.axes(left=3.3, right=2.9), bars,
               max(num(r, "private_money_with_the_reported_tier_usd_million") for r in rows))
    F.save()


# ---------------------------------------------------------------- page 11

@figure(11, "tools_wells",
        "Tools against wells: the developers' wells run from 177 to 400 C, the toolmakers' ratings from 210 to 800 C")
def tools_wells(name, headline):
    cols = ["kind", "company_or_site", "item", "temperature_low_c", "temperature_high_c", "source",
            "rating_the_headline_reads_c"]
    rows, _ = read(name, cols)
    wells = [r for r in rows if r["kind"] == "well"]
    tools = [r for r in rows if r["kind"] == "tool"]
    w_lo = min(num(r, "temperature_low_c") for r in wells)
    w_hi = max(num(r, "temperature_high_c") for r in wells)
    reads = [num(r, "rating_the_headline_reads_c") for r in tools]
    check((w_lo, w_hi, min(reads), max(reads)) == (177.0, 400.0, 210.0, 800.0), "177 to 400 and 210 to 800")
    pitch = 0.56
    body = 0.5 + pitch * len(rows) + 2 * 0.42 + 0.1
    F = Fig(name, headline,
            "Temperature in degrees Celsius: the wells as their pages give them (a range where a page gives one), "
            "and for each tool the rating its page names for a hot well today, on the whole range the page gives",
            source(", ".join(ids(r["source"] for r in rows)), name), body,
            key=[("card", "a well"), ("circ:ink", "a tool's rating, as the headline reads it"),
                 ("lgrey", "the whole range a tool's page gives"),
                 ("band", "the span of the wells, %d to %d C" % (w_lo, w_hi))])
    ax = F.axes(left=3.7, right=0.3)
    ax.set_xlim(-200, 1260)
    ax.set_ylim(0, body)
    ax.set_yticks([])
    ticks = [0, 200, 400, 600, 800]
    ax.set_xticks([])
    tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
    ax.add_patch(Rectangle((w_lo, 0.05), w_hi - w_lo, body - 0.45, zorder=0, **style("band")))
    for t in ticks:
        ax.plot([t, t], [0.05, body - 0.4], color=RULE, lw=0.8, zorder=1)
        ax.text(t, body - 0.2, "%d C" % t, ha="center", va="center", fontsize=SMALL, color=CAP)
    y = body - 0.5
    for title, group, kind in (("Wells of the developers and the federal test site", wells, "card"),
                               ("Ratings the toolmakers give", tools, "ink")):
        ax.text(M / W, y - 0.24, title, transform=tr, va="center", fontsize=TEXT, fontweight="bold", clip_on=False)
        y -= 0.42
        for r in group:
            lo, hi = num(r, "temperature_low_c"), num(r, "temperature_high_c")
            yc = y - 0.2
            ax.text(M / W, yc, r["company_or_site"], transform=tr, va="center", fontsize=TEXT, clip_on=False)
            ax.text(M / W, yc - 0.22, r["item"], transform=tr, va="center", fontsize=SMALL, color=CAP, clip_on=False)
            read_c = num(r, "rating_the_headline_reads_c", blank_ok=True)
            if hi > lo:
                ax.barh(yc, hi - lo, left=lo, height=0.14, zorder=3, edgecolor="white", linewidth=0.8,
                        facecolor=COL[kind] if read_c is None else LGREY)
                label = "%d to %d C" % (lo, hi)
            else:
                ax.plot([lo], [yc], marker="o", markersize=9, color=COL[kind], zorder=3)
                label = "%d C" % lo
            if read_c is not None:
                ax.plot([read_c], [yc], marker="o", markersize=9, color=INK, zorder=4)
                label = "%d C" % read_c + (", of %d to %d" % (lo, hi) if hi > lo else "")
            ax.annotate(label, (max(hi, read_c or hi), yc), xytext=(9, 0), textcoords="offset points", va="center",
                        fontsize=TEXT, color=COL[kind], zorder=4)
            y -= pitch
    F.save()


# ---------------------------------------------------------------- page 12

@figure(12, "origins_place",
        "Where the companies come from: Texas holds more of them than any other state, and oil and gas is the "
        "commonest earlier trade of the 14 whose origin a page gives")
def origins_place(name, headline):
    rows, _ = read(name, ["company", "place_group", "origin_group", "source_of_origin"])
    last = ["one company in the state", "two countries", "outside the US", "not given"]
    places, trades = {}, {}
    for r in rows:
        places[r["place_group"]] = places.get(r["place_group"], 0) + 1
        g = r["origin_group"].split(";")[0].strip()
        trades[g] = trades.get(g, 0) + 1
    none = trades.pop("not given", 0)
    states = {k: v for k, v in places.items() if k not in last}
    check(max(states, key=states.get) == "Texas" and sum(trades.values()) == 14
          and max(trades, key=trades.get) == "oil and gas", "Texas first; oil and gas first among 14")
    left = [{"header": "Head office, %d companies" % len(rows)}]
    for k, v in sorted(states.items(), key=lambda kv: -kv[1]):
        left.append({"label": [k], "segs": [(v, "card" if k == "Texas" else "grey")], "text": str(v)})
    for k in last:
        if k in places:
            left.append({"label": [{"one company in the state": "a state with one company"}.get(k, k)],
                         "segs": [(places[k], "lgrey")], "text": str(places[k]), "text_color": CAP})
    right = [{"header": "Earlier trade, the %d whose origin a page gives" % sum(trades.values())}]
    for k, v in sorted(trades.items(), key=lambda kv: (kv[0] == "other", -kv[1])):
        right.append({"label": [k], "segs": [(v, "card" if k == "oil and gas" else "grey")], "text": str(v)})
    right.append({"label": ["none given"], "text": str(none), "text_color": CAP, "label_color": CAP})
    body = max(rows_height(left), rows_height(right))
    F = Fig(name, headline,
            "Companies of the thesis, count, by the place group and the origin group of the file; "
            "a company that came from oil and gas and a national laboratory is counted with oil and gas",
            source(", ".join(ids(r["source_of_origin"] for r in rows)) + " and the cards on page 13", name), body,
            key=[("card", "the two firsts of the headline"), ("grey", "another state or trade"),
                 ("lgrey", "not one state, or not given")])
    draw_hbars(F, F.axes(left=2.6, right=5.3), left, 10.0)
    draw_hbars(F, F.axes(left=7.3, right=0.6), right, 10.0, label_in=5.3)
    F.save()


# ---------------------------------------------------------------- page 14

@figure(14, "fleet_operators", "Incumbents: four operators hold 70.4% of 2,713.9 MW of operating geothermal plant")
def fleet_operators(name, headline):
    rows, comments = read(name, ["operator", "net_summer_mw", "units"])
    rows = sorted(rows, key=lambda r: -num(r, "net_summer_mw"))
    total = sum(num(r, "net_summer_mw") for r in rows)
    four = sum(num(r, "net_summer_mw") for r in rows[:4])
    check(round(total, 1) == 2713.9 and round(100 * four / total, 1) == 70.4, "70.4% of 2,713.9")
    bars = []
    for i, r in enumerate(rows):
        v = num(r, "net_summer_mw")
        text = money(v) + (" MW, %.1f%% of the fleet" % (100 * v / total) if i < 4 else "")
        bars.append({"label": [r["operator"]], "segs": [(v, "card" if i < 4 else "grey")], "text": text,
                     "text_color": CARD if i < 4 else INK})
    F = Fig(name, headline,
            "Operating geothermal generators in the United States by operator name, net summer MW, as of November 2026: "
            "%d units of %d operators" % (sum(int(num(r, "units")) for r in rows), len(rows)),
            source("ERW table eia860m_operating_generators (%s), EIA-860M" % ", ".join(ids(comments)), name),
            rows_height(bars),
            key=[("card", "the four largest operator names"), ("grey", "the other %d" % (len(rows) - 4))])
    draw_hbars(F, F.axes(left=3.55, right=2.6), bars, num(rows[0], "net_summer_mw"))
    F.save()


# ---------------------------------------------------------------- page 15

@figure(15, "plant_sales", "Comparables: five sales of operating plant at USD 2,519 to 4,435 per kW")
def plant_sales(name, headline):
    cols = ["sale", "when", "status", "price_usd_million", "mw", "usd_per_kw", "basis_of_the_mw", "source"]
    rows, _ = read(name, cols)
    rows = sorted(rows, key=lambda r: -num(r, "usd_per_kw"))
    lo, hi = num(rows[-1], "usd_per_kw"), num(rows[0], "usd_per_kw")
    check(len(rows) == 5 and (lo, hi) == (2519.0, 4435.0), "five sales, 2,519 to 4,435")
    bars = []
    for r in rows:
        v = num(r, "usd_per_kw")
        bars.append({"label": wrapc(r["sale"], 52),
                     "sub": wrapc("%s; USD %s million over %s MW: %s" % (r["when"], r["price_usd_million"], r["mw"],
                                                                         r["basis_of_the_mw"]), 62),
                     "segs": [(v, "card" if v in (lo, hi) else "grey")], "text": "{:,.0f}".format(v)})
    F = Fig(name, headline,
            "Price over megawatts, USD per kW, each on the basis its row names, 2024 to 2026; all five with Ormat "
            "Technologies as buyer. The bases differ: read the basis before comparing two rows",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "the lowest and the highest of the five"), ("grey", "the three between")])
    draw_hbars(F, F.axes(left=5.45, right=0.85), bars, hi)
    F.save()


# ---------------------------------------------------------------- page 16

@figure(16, "contracts_buyers", "Buyers: Google is 446 MW of the 1,204 MW under contract to named buyers")
def contracts_buyers(name, headline):
    rows, _ = read(name, ["seller", "buyer", "mw", "what_it_is", "source", "in_niche_sum"])
    inn = [r for r in rows if r["in_niche_sum"] == "yes"]
    total = sum(num(r, "mw") for r in inn)
    google = sum(num(r, "mw") for r in inn if r["buyer"] == "Google")
    check((total, google) == (1204.0, 446.0), "446 of 1,204")
    bars = []
    for r in rows:
        v = num(r, "mw", blank_ok=True)
        yes = r["in_niche_sum"] == "yes"
        kind = ("card" if r["buyer"] == "Google" else "grey") if yes else "hatch"
        bars.append({"label": wrapc("%s to %s" % (r["seller"], r["buyer"]), 54), "sub": wrapc(r["what_it_is"], 62),
                     "segs": [(v, kind)] if v else [], "text": "%d MW" % v if v else "megawatts not given",
                     "text_color": INK if yes else CAP})
    F = Fig(name, headline,
            "Megawatts of each contract, agreement or option between a company of the thesis and a named buyer, "
            "as its page gives them, to December 2026",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "Google, in the sum of %s MW" % "{:,.0f}".format(total)), ("grey", "another buyer, in the sum"),
                 ("hatch", "shown and not added: an agreement to develop, a partnership, an offer, a memorandum")])
    draw_hbars(F, F.axes(left=5.4, right=1.0), bars, max(num(r, "mw", True) or 0 for r in rows))
    F.save()


# ---------------------------------------------------------------- page 17

@figure(17, "unit_model",
        "One kilowatt as a return: 4.0% over a 15-year contract at USD 7,000 with no credit, 14.2% over 30 years at "
        "USD 5,500 with the production credit")
def unit_model(name, headline):
    rows, comments = read(name, ["case", "years", "cost_usd_per_kw", "internal_rate_of_return_percent"])
    cases, years, costs = [], [], []
    val = {}
    for r in rows:
        c, y, k = r["case"], int(num(r, "years")), int(num(r, "cost_usd_per_kw"))
        if c not in cases:
            cases.append(c)
        if y not in years:
            years.append(y)
        if k not in costs:
            costs.append(k)
        val[(c, y, k)] = num(r, "internal_rate_of_return_percent")
    years.sort()
    costs.sort(reverse=True)
    plain = one(rows, "case", "1 no decline, no credit")["case"]
    credit = one(rows, "case", "1 no decline, production credit")["case"]
    check(len(years) == 2 and len(costs) == 2 and val.get((plain, 15, 7000)) == 4.0
          and val.get((credit, 30, 5500)) == 14.2, "4.0% and 14.2%")
    hot = {(plain, 15, 7000), (credit, 30, 5500)}
    pitch = 0.58
    body = 0.5 + pitch * len(cases) + 0.32
    F = Fig(name, headline,
            "Internal rate of return on the whole cost of one kilowatt, per cent, before debt and tax, in six cases. "
            "A worked illustration under stated assumptions, not a forecast",
            source(", ".join(ids(comments)) + " and the assumptions in the file's head", name), body,
            key=[("sq:grey", "at USD {:,} per kW".format(costs[0])), ("circ:ink", "at USD {:,} per kW".format(costs[1])),
                 ("card", "the two returns of the headline")])
    pw = (W - M - 3.2 - 0.35 - M) / 2
    for p, yr in enumerate(years):
        left = 3.2 + p * (pw + 0.35)
        ax = F.axes(left=left, right=W - left - pw)
        ax.set_xlim(-8.5, 21.5)
        ax.set_ylim(0, body)
        ax.set_yticks([])
        ticks = [0, 5, 10, 15]
        ax.set_xticks([])
        for t in ticks:
            ax.plot([t, t], [0.32, body - 0.5], color=INK if t == 0 else RULE, lw=0.8, zorder=1)
            ax.text(t, 0.14, "%d%%" % t, ha="center", va="center", fontsize=SMALL, color=CAP)
        ax.text(-8.5, body - 0.24, "Over %d years" % yr, fontsize=TEXT, fontweight="bold", va="center")
        tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
        for i, c in enumerate(cases):
            yc = body - 0.5 - pitch * i - 0.27
            if p == 0:
                words = wrapc(re.sub(r"^\d+\s+", "", c), 36)
                for k, ln in enumerate(words):
                    ax.text(M / W, yc + 0.1075 * (len(words) - 1) - 0.215 * k, ln, transform=tr, va="center",
                            fontsize=TEXT, clip_on=False)
            a, b = val[(c, yr, costs[0])], val[(c, yr, costs[1])]
            ax.plot([a, b], [yc, yc], color=LGREY, lw=1.5, zorder=2)
            ca = CARD if (c, yr, costs[0]) in hot else GREY
            cb = CARD if (c, yr, costs[1]) in hot else INK
            ax.plot([a], [yc], marker="s", markersize=8, color=ca, zorder=3)
            ax.plot([b], [yc], marker="o", markersize=8.5, color=cb, zorder=3)
            white = dict(facecolor="white", edgecolor="none", pad=1.5)
            ax.annotate("%.1f%%" % a, (a, yc), xytext=(-10, 0), textcoords="offset points", ha="right", va="center",
                        fontsize=TEXT, color=ca, bbox=white, zorder=2)
            ax.annotate("%.1f%%" % b, (b, yc), xytext=(10, 0), textcoords="offset points", ha="left", va="center",
                        fontsize=TEXT, color=cb, bbox=white, zorder=2)
    F.save()


# ---------------------------------------------------------------- page 19

@figure(19, "open_dates", "What is not known, and the 11 dates that will tell")
def open_dates(name, headline):
    rows, _ = read(name, ["date", "question", "source"])
    check(len(rows) == 11, "11 dates")
    dates = []
    for r in rows:
        try:
            dates.append(datetime.date.fromisoformat(r["date"].strip()))
        except ValueError:
            fail("open_dates: %r is not a date" % r["date"])
    d0 = datetime.date(min(dates).year, 1, 1)
    d1 = datetime.date(max(dates).year + 1, 1, 1)
    texts = [wrapc("%s [%s]" % (r["question"], r["source"]), 64) for r in rows]
    heights = [max(0.5, 0.215 * len(t) + 0.2) for t in texts]
    body = 0.45 + sum(heights)
    F = Fig(name, headline,
            "The open questions of the niche that carry a date, in order of date, %d to %d; each dot stands on its day"
            % (d0.year, d1.year - 1),
            source(", ".join(ids(r["source"] for r in rows)), name), body)
    ax = F.axes()
    full = W - 2 * M
    ax.set_xlim(0, full)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    ra, rb = 1.15, 3.9

    def xof(d):
        return ra + (rb - ra) * (d - d0).days / float((d1 - d0).days)

    for yr in range(d0.year, d1.year + 1):
        x = xof(datetime.date(yr, 1, 1))
        ax.plot([x, x], [0.05, body - 0.4], color=RULE, lw=0.8, zorder=1)
        if yr < d1.year:
            ax.text(x + 0.04, body - 0.22, str(yr), fontsize=SMALL, color=CAP, va="center")
    y = body - 0.45
    for r, d, t, h in zip(rows, dates, texts, heights):
        yc = y - 0.2
        ax.text(0, yc, r["date"], fontsize=TEXT, va="center")
        ax.plot([ra, rb], [yc, yc], color=RULE, lw=0.8, zorder=1)
        ax.plot([xof(d)], [yc], marker="o", markersize=9, color=CARD, zorder=3)
        for k, ln in enumerate(t):
            ax.text(rb + 0.3, yc - 0.215 * k, ln, fontsize=TEXT if k == 0 else TEXT, va="center")
        y -= h
    F.save()


# ---------------------------------------------------------------- the thesis's lines

def set_lines(done):
    """Set one figure line under the headline of each page that has a figure. Nothing
    else in the thesis is changed; an existing figure line under a headline is replaced."""
    if not os.path.isfile(THESIS):
        fail("missing thesis " + THESIS)
    with open(THESIS, encoding="utf-8", newline="") as f:
        text = f.read()
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    by_page = {page: (name, headline) for page, name, headline in done}
    out, i, placed = [], 0, 0
    while i < len(lines):
        ln = lines[i]
        out.append(ln)
        m = re.match(r"## Page (\d+)\. ", ln)
        if m:
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if nxt.startswith("![") and "](figures/" in nxt:
                i += 1  # the old figure line is dropped
            page = int(m.group(1))
            if page in by_page:
                name, headline = by_page[page]
                out.append("![%s](figures/%s%s.png)" % (headline, PRE, name))
                placed += 1
        i += 1
    if placed != len(by_page):
        fail("placed %d figure lines for %d figures: a page's headline was not found" % (placed, len(by_page)))
    with open(THESIS, "w", encoding="utf-8", newline="") as f:
        f.write(nl.join(out))
    return placed


def main(argv):
    only = [a for a in argv if not a.startswith("--")]
    done = []
    for page, name, headline, fn in FIGS:
        if only and name not in only:
            continue
        if "\u2014" in headline:
            fail("an em dash in a headline")
        fn(name, headline)
        done.append((page, name, headline))
        print("page %2d  figures/%s%s.png and .svg" % (page, PRE, name))
    print("%d figures drawn; serif %s, sans %s" % (len(done), SERIF, SANS))
    if "--set" in argv:
        if only:
            fail("--set is for a full run")
        print("%d figure lines set in %s" % (set_lines(done), os.path.basename(THESIS)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
