#!/usr/bin/env python
"""The figures of the geothermal thesis (chain 996, part D).

Reads the data files under charts/ beside this file and writes one figure a page
under figures/, each as SVG and as PNG (1600 pixels wide, white ground), the name
matching its data file's. Each figure is drawn from exactly one data file. No
number is invented: a label is a value of the file, rounded for the label, or a
sum, a share or a count of the file's own rows. A headline is the page's own,
shortened, and each is checked against the file before the figure is drawn.

    python figures.py            draw every figure, then check that every figure line
                                 of geothermal_thesis_v7.md names a PNG drawn here
    python figures.py <name>     draw the named figures only (no check of the lines)

Version 7 (25 December 2026, later the same day): 24 pages, 22 figure lines and 23
figures. Two figures are new: committee_page (page 6, a table of nine numbers under
three questions) and suppliers_proofs (page 18, ten suppliers against four proofs).
A source line may cite only ids the References of the thesis list: source() stops the
run on any other, and investors_scope, whose file cites ids the references lack, cites
the listed ones and prints the rest. Page 20's tools_meets is two figures from the one
file tools_meets.csv, so that neither is taller than a page: the wells (the line the
thesis has) and tools_meets_ratings (DATA_OF below names its file; the thesis has no
line for it yet, WANTED, and the run prints the line it needs). A blank the file marks
"not readable by us" is drawn as that and never as zero (page 19's award). Version 6's
PNG, SVG and program are kept beside this file under figures_v6/.

Version 6 (25 December 2026): 22 pages, 19 figure lines and 20 figures. Every figure's
headline is now its page's headline word for word (the dagger of a worked figure left
out), and each run checks that against the thesis before it draws. Page 13 is drawn
again as investors_scope, on the 27 companies in scope, from the file its "Data:" line
names; the thesis has no figure line for it yet (WANTED below, and the run prints the
line it needs). investors_multi, which counted on 36 companies, is no longer drawn: its
function stays without a place in the register and its PNG and SVG stay under figures/.
Page 8 draws the cover on both debts, page 9 the three sales on four bases with the
mixed portfolio apart, page 11 the two maturities, page 17 one list with no blocks,
page 19 what a paper reported, marked reported. Page 7 has two figures and both carry
the page's headline. Two things a figure draws only when its file holds them (page 1's
range, page 8's column of the cover on USD 4,800): OPTIONAL below.

Version 5 (24 December 2026, later the same day): 22 pages in a new order and 20
figure lines. Eight figures are new (scope_counts, scope_boxes, fervo_funding,
unit_financing, impair_dated, scope_year, tools_meets, toolmakers_rows); the others
are drawn again from version 5's files with version 5's headline and page. Version
4's figures that no line of version 5 names (niche_scoreboard, map_boxes, fervo_gap,
rounds_year, tools_ratings, unit_model) are no longer drawn: their functions stay
below without a place in the register, and their PNG and SVG stay under figures/ as
commit 5424f92dc3 has them. Since the editor's mend after the proof every figure
reads one file: the three switches below (ANNEX_ON_MAP, RATINGS_BESIDE,
ORIGINS_STATUS) are off, and on, a switch only checks the figure's file against a
second file. The counts are 27 in scope (15 core, 12 not proven), a 28th known by
report only and drawn with its own mark, and 24 in scope with a card. The full run
also checks that every "Data:" line of a page with a figure names a file that is there.

Version 4 (24 December 2026): the figure lines of the thesis are its editor's and
are not written from here (--set, which wrote version 3's, is refused). A figure's
file name is the one its line in the thesis gives; one differs from its data
file's: page 19's conditions_kind is drawn from conditions_sums.csv, the file the
page's "Data:" line names. After the editor's mend of the same day every figure
is drawn from one file again: page 3's names are in map_boxes.csv (MAP_NAMES
below turns them off), and page 7 has two figure lines, capital_category and
fervo_gap.

Exit code: 0 drawn; 1 a file, a column or a row is missing, a file no longer
gives the figure its headline states, or a figure line of the thesis names a PNG
that was not drawn.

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
THESIS = os.path.join(HERE, "geothermal_thesis_v7.md")
PRE = "geothermal_2026_"
MAP_NAMES = True  # version 4's map_boxes: the companies' names in each box, from its company_names
# Version 5 as first drawn read three second files, each behind a switch. Since the editor's mend
# each figure's own file holds what it draws, so all three are off: one file a figure. On, a
# switch only checks the figure's file against the second file; it draws nothing from it.
ANNEX_ON_MAP = False  # page 3: scope_boxes.csv now holds the annex's names and sum
RATINGS_BESIDE = False  # page 18: tools_meets.csv now holds each maker's rating (rating_c)
ORIGINS_STATUS = False  # page 15: origins_place.csv now marks each company's status (status_v5)
# Version 6. A figure drawn here for a page whose thesis has no figure line yet: the full run
# accepts the page with or without the line, and prints the line the thesis needs.
WANTED = {"investors_scope": "The investors of the 27 companies in scope: the names in two or more companies, "
                             "first tier and reported",
          # Version 7: page 20's second figure, the ratings of the file whose wells the page's figure draws.
          "tools_meets_ratings": "What makers state for their tools: each rating a ceiling, on the scale of the "
                                 "wells' figure"}
# Version 7. A figure whose name is not its data file's: the second picture of one file.
DATA_OF = {"tools_meets_ratings": "tools_meets"}
# Version 6. What a figure draws only when its own file holds it (the file does not yet; the
# chart note asks the editor for it, with these words). Nothing is read from a second file.
OPTIONAL = {
    # page 1, scope_counts.csv: three rows, unit USD million, per cent, per cent
    "range_top": "range of ours beside the floor: in scope, the highest step",
    "share_low": "range of ours beside the floor: the leader's share, the lowest step",
    "share_high": "range of ours beside the floor: the leader's share, the highest step",
    # page 8, unit_financing.csv: one column
    "cover_4800": "cover_year_1_on_usd_4800_of_debt_times",
}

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


def maybe(rows, col, start):
    """The row whose column begins so, or None: for what a file may come to hold (OPTIONAL)."""
    for r in rows:
        if r[col].startswith(start):
            return r
    return None


def ids(texts):
    """The source ids (S, T, R and a number) in the given texts, each once, in order."""
    found = []
    for t in texts:
        for m in re.findall(r"\b[STR]\d+\b", t or ""):
            if m not in found:
                found.append(m)
    found.sort(key=lambda s: ("STR".index(s[0]), int(s[1:])))
    return found


_REFS = set()


def refs():
    """Version 7: the ids that the references of the thesis list (S, T and R with a number),
    read once from the thesis. A figure's source line cites no other id."""
    if not _REFS:
        if not os.path.isfile(THESIS):
            fail("missing thesis " + THESIS)
        with open(THESIS, encoding="utf-8") as f:
            text = f.read()
        if "\n## References" not in text:
            fail("the thesis has no References")
        part = text.split("\n## References", 1)[1].split("\n## Appendix", 1)[0]
        _REFS.update(re.findall(r"^- \*\*([STR]\d+)\*\* ", part, re.M))
        if not _REFS:
            fail("no id read from the references of the thesis")
    return _REFS


def listed(texts):
    """The ids in the given texts that the references list, in order, and those they lack."""
    found = ids(texts)
    return [i for i in found if i in refs()], [i for i in found if i not in refs()]


def page_of(start):
    """The number of the page whose headline begins so, as the thesis has it: a figure names
    another page by its headline's first words, so a page that moves is still named rightly."""
    for p, h in sorted(page_heads().items()):
        if h.startswith(start):
            return p
    fail("no page of the thesis has a headline that begins %r" % start)


def source(what, name):
    lacking = listed([what])[1]
    if lacking:
        fail("the source line of %s cites %s, which the references of the thesis do not list"
             % (name, ", ".join(lacking)))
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
    if kind == "blank":  # room left before a range that does not start at zero
        return dict(facecolor="none", edgecolor="none", linewidth=0)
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
            if mark in ("cap", "aim"):  # a ceiling: a line that ends in a cap at its upper end
                fig.add_artist(Line2D([x / W, (x + 0.2) / W], [y / H, y / H], color=COL[col], lw=1.5,
                                      linestyle="-" if mark == "cap" else (0, (3, 2)), transform=fig.transFigure))
                fig.add_artist(Line2D([(x + 0.2) / W] * 2, [(y - 0.07) / H, (y + 0.07) / H], color=COL[col],
                                      lw=3.2 if mark == "cap" else 1.5, transform=fig.transFigure))
                return
            if mark == "dot":
                fig.add_artist(Line2D([(x + 0.11) / W], [y / H], marker="o", color=COL[col], markersize=3.2,
                                      linestyle="", transform=fig.transFigure))
                return
            if mark == "xsq":  # an open square with a cross in it: not readable by us
                for mk, ms, mew in (("s", 8, 1.1), ("x", 4.5, 1.1)):
                    fig.add_artist(Line2D([(x + 0.11) / W], [y / H], marker=mk, color=COL[col], markersize=ms,
                                          linestyle="", markerfacecolor="white", markeredgewidth=mew,
                                          transform=fig.transFigure))
                return
            open_ = mark.startswith("o")
            fig.add_artist(Line2D([(x + 0.11) / W], [y / H],
                                  marker={"sq": "s", "circ": "o", "diam": "D", "tri": "^"}[
                                      mark.lstrip("o") if open_ else mark],
                                  color=COL[col], markersize=7.5 if open_ else 8, linestyle="",
                                  markerfacecolor="white" if open_ else COL[col], markeredgewidth=1.3,
                                  transform=fig.transFigure))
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

def rows_height(rows, pitch=0.37, head=0.50):
    h = 0.06
    for r in rows:
        if r.get("header"):
            h += head
        else:
            extra = len(r["label"]) - 1 + len(r.get("sub", []))
            h += pitch + 0.215 * extra + (0.05 if extra else 0)
    return h


def draw_hbars(F, ax, rows, xmax, label_in=M, bar_h=0.20, top=0.0, pitch=0.37, head=0.50):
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
            ax.text(label_in / W, y - head + 0.17, r["header"], transform=tr, va="center",
                    fontsize=TEXT, fontweight="bold", color=INK, clip_on=False)
            y -= head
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
        if r.get("under"):  # a second, thin bar under the row's own: another kind of money
            uv, ukind = r["under"]
            if uv and uv > 0:
                ax.barh(yc - 0.15, uv, height=0.07, zorder=2, **style(ukind))
        if r.get("broken"):  # a value off the scale: the bar is broken and the value written
            for dx in (0.045, 0.075):
                ax.plot([x * (1 - dx) - x * 0.008, x * (1 - dx) + x * 0.008], [yc - 0.14, yc + 0.14],
                        color="white", lw=2.6, zorder=3, solid_capstyle="butt")
        if r.get("text"):
            ax.annotate(r["text"], (x, yc), xytext=(6, 0), textcoords="offset points",
                        va="center", fontsize=TEXT, color=r.get("text_color", INK),
                        annotation_clip=False)
        extra = k - 1
        y -= pitch + 0.215 * extra + (0.05 if extra else 0)
    if first_bar is not None:
        ax.plot([0, 0], [last_bar - 0.16, first_bar + 0.16], color=INK, lw=0.8, zorder=4)


def centers(rows, top_y):
    """The y of each row's bar as draw_hbars sets it, for marks laid beside the bars."""
    out, y = [], top_y
    for r in rows:
        if r.get("header"):
            y -= 0.50
            continue
        out.append((r, y - 0.19))
        extra = len(r["label"]) - 1 + len(r.get("sub", []))
        y -= 0.37 + 0.215 * extra + (0.05 if extra else 0)
    return out


FIGS = []


def figure(page, name, headline):
    """Register a figure: the page of the thesis, the figure's file name (the name its
    line in the thesis gives) and its headline."""
    def deco(fn):
        FIGS.append((page, name, headline, fn))
        return fn
    return deco


# ---------------------------------------------------------------- the three marks of scope

def scope_mark(ax, x, y, status, size=5.5, **kw):
    """Core, in scope and not proven, and the annex, told apart by form: a filled square,
    an open square and an open diamond. The same three on page 1 and on the map."""
    if status == "core":
        ax.plot([x], [y], marker="s", markersize=size, linestyle="", color=INK, markerfacecolor=INK,
                markeredgewidth=1.1, **kw)
    elif status == "not proven":
        ax.plot([x], [y], marker="s", markersize=size, linestyle="", color=GREY, markerfacecolor="white",
                markeredgewidth=1.1, **kw)
    elif status == "reported":  # since the mend: a name known by report only, in no count
        ax.plot([x], [y], marker="o", markersize=size + 0.3, linestyle="", color=INK, markerfacecolor="white",
                markeredgewidth=1.1, **kw)
    else:
        ax.plot([x], [y], marker="D", markersize=size - 0.7, linestyle="", color=GREY, markerfacecolor="white",
                markeredgewidth=1.1, **kw)


SCOPE_KEY = [("sq:ink", "core"), ("osq:grey", "in scope, not proven"),
             ("odiam:grey", "annex: another business, in no count or total")]
REPORTED_KEY = ("ocirc:ink", "known by report only (reported), in no count")


# ---------------------------------------------------------------- page 1

@figure(1, "scope_counts",
        "The niche on one page: 27 companies in scope, USD 1,898.0 million of private money, and one company "
        "holds 53.3% of it")
def scope_counts(name, headline):
    rows, _ = read(name, ["what", "value", "unit", "source", "tier"])
    scope_row = one(rows, "what", "companies in scope")
    n_scope = int(num(scope_row, "value"))
    n_out = int(num(one(rows, "what", "names looked at and left out"), "value"))
    share = num(one(rows, "what", "Fervo Energy's share of it"), "value")
    n_core = int(num(one(rows, "what", "of them core"), "value"))
    n_edge = int(num(one(rows, "what", "of them in scope, not proven"), "value"))
    n_annex = int(num(one(rows, "what", "companies of the annex"), "value"))
    n_all = int(num(one(rows, "what", "names put to the tests"), "value"))
    scope = one(rows, "what", "private money of the companies in scope")
    core = one(rows, "what", "of it the core companies'")
    fervo = one(rows, "what", "of it Fervo Energy's")
    annex = one(rows, "what", "the annex, shown apart")
    # After the mend the file has two rows of the reported tier: the 27 companies alone, which the
    # figure draws, and the 27 with the 28th company, whose money stands apart in words.
    rep = one(rows, "what", "in scope, with the reported tier, the 27 companies alone")
    rep28 = one(rows, "what", "in scope, with the reported tier and the 28th company")
    s, c, f, a, p = (num(r, "value") for r in (scope, core, fervo, annex, rep))
    p28 = num(rep28, "value")
    check(rep["tier"] == "reported" and rep28["tier"] == "reported" and scope["tier"] == "first" and s < p < p28,
          "the tiers of the rows, and the 28th company's money above the 27's")
    check(any("every sum of private money in this file is a floor" in ln for ln in _),
          "the file says every sum is a floor")
    # Since the mend the file has a row for the share, worked on the sums before rounding (its two
    # rounded rows give 53.35%), and a row for the names left out. The 61 names are the 27 in
    # scope, the annex's 11, the 22 left out and one more, known by report only and in no count.
    n_rep = n_all - n_scope - n_annex - n_out
    check((n_scope, n_core, n_edge, n_annex, n_out, n_all) == (27, 15, 12, 11, 22, 61) and n_core + n_edge == n_scope
          and n_rep == 1 and "a 28th is known by report only" in scope_row["what"]
          and s == 1898.0 and share == 53.3 and abs(100 * f / s - share) < 0.1,
          "27 in scope (15 and 12), a 28th by report only, 11 in the annex, 22 left out, 61 names; 53.3% of 1,898.0")
    mw = [one(rows, "what", "under contract to named buyers"),
          one(rows, "what", "geothermal units started in the United States"),
          one(rows, "what", "in operation at Fervo Energy")]
    check(all(r["unit"].startswith("MW") for r in mw), "the three rows of megawatts")
    # Version 6: the page calls every sum a floor and sets a range of ours beside it. The floor is
    # said in the panel's title. The range (the page's USD 2,250.7 million, 49.3% and 57.5%) is in
    # no row of this file: it is drawn only when the file holds the three rows OPTIONAL names.
    rng = [maybe(rows, "what", OPTIONAL[k]) for k in ("range_top", "share_low", "share_high")]
    money_rows = [
        {"header": "Their private money, first tier, USD million, all years: every sum is a floor"},
        {"label": ["The %d companies in scope" % n_scope],
         "segs": [(f, "card", "Fervo Energy %s" % money(f)), (s - f, "grey", "the others in scope")],
         "text": "%s, %s%% of it Fervo's" % (money(s), share)},
    ]
    top_of_range = p
    if all(rng):
        hi, sl, sh = (num(r, "value") for r in rng)
        check(hi > s and sl <= share <= sh and rng[0]["unit"] == "USD million"
              and rng[0]["tier"] == "reported", "the range's rows: above the floor, around its share, and its "
              "highest step marked reported")
        top_of_range = max(p, hi)
        money_rows.append({"label": ["A range of ours beside the floor"],
                           "sub": ["the leader's share %s%% to %s%%; the" % (sl, sh),
                                   "upper steps rest in part on what", "papers reported (reported in part)"],
                           "segs": [(s, "blank"), (hi - s, "band")], "text": "%s to %s" % (money(s), money(hi)),
                           "text_color": CAP})
    money_rows += [
        {"label": ["of it the %d core companies'" % n_core], "segs": [(c, "grey")], "text": money(c)},
        {"label": ["The %d with the reported tier" % n_scope],
         "sub": ["apart, with the 28th company, known", "by report only: %s (reported)" % money(p28)],
         "segs": [(p, "reported")], "text": money(p) + " (reported)", "text_color": CAP},
        {"label": ["The annex's %d companies, apart" % n_annex], "segs": [(a, "hatch")],
         "text": money(a) + ", in no total", "text_color": CAP},
    ]
    mw_rows = [{"header": "The megawatts"}]
    for r in mw:
        v = num(r, "value")
        mw_rows.append({"label": wrapc(r["what"][0].upper() + r["what"][1:], 38), "segs": [(v, "blue")],
                        "text": ("{:,.1f}".format(v) if v != int(v) else "{:,.0f}".format(v)) + " MW"})
    top = 1.9
    h1, h2 = rows_height(money_rows), rows_height(mw_rows)
    files = []
    drawn = [one(rows, "what", "names put to the tests"), scope, core, fervo, annex, rep, rep28] + mw \
        + [r for r in rng if r]  # the rows the figure draws
    for r in drawn:
        b = os.path.basename(r["source"])
        if b.endswith(".csv") and b not in files:
            files.append(b)
    F = Fig(name, headline,
            "How the %d names put to the tests fall, count; the private rounds and offerings of the companies in scope, "
            "USD million, all years to December 2026, each a floor: what a round's own page or a filing gives; and "
            "three counts of megawatts" % n_all,
            source("the thesis's files %s, and %s" % (", ".join(files), ", ".join(ids(r["source"] for r in drawn))), name),
            top + h1 + h2,
            key=[("card", "Fervo Energy, first tier"), ("grey", "other companies in scope, first tier"),
                 ("reported", "with what named papers reported"), ("hatch", "the annex: shown and in no total"),
                 ("blue", "megawatts")] + SCOPE_KEY + [REPORTED_KEY])
    # The strip of counts: one bar of the 61 names, each part with its mark and its words.
    ax = F.axes(bottom=h1 + h2)
    full = W - 2 * M
    ax.set_xlim(0, full)
    ax.set_ylim(0, top)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(0, top - 0.17, "The %d names put to the tests" % n_all, fontsize=TEXT, fontweight="bold", va="center")
    parts = [(n_core, "core", "ink", ["core"]), (n_edge, "not proven", "lgrey", ["in scope,", "not proven"]),
             (n_rep, "reported", "reported", None),
             (n_annex, "annex", "hatch", ["annex: another", "business, in no", "count or total"]),
             (n_out, None, "band", ["looked at and left out"])]
    x, yb = 0.0, top - 0.98
    for n, status, kind, words in parts:
        w = full * n / n_all
        ax.add_patch(Rectangle((x, yb), w, 0.3, zorder=2, **style(kind)))
        if words is None:  # the one name by report only: too narrow for words under it, so they stand above
            ax.plot([x + w / 2, x + w / 2], [yb + 0.3, yb + 0.5], color=INK, lw=0.8)
            scope_mark(ax, x + w / 2 + 0.13, yb + 0.55, status, size=6.5)
            ax.text(x + w / 2 + 0.26, yb + 0.55, "%d known by report only (reported), in no count" % n, fontsize=SMALL,
                    color=CAP, va="center")
            x += w
            continue
        ax.text(x + 0.02, yb - 0.2, str(n), fontfamily=SERIF, fontsize=17, fontweight="bold", va="center")
        tx = x + 0.02 + (0.34 if n < 100 else 0.5)
        if status:
            scope_mark(ax, tx + 0.07, yb - 0.2, status, size=6.5)
            tx += 0.2
        for k, ln in enumerate(words):
            ax.text(tx, yb - 0.2 - 0.2 * k, ln, fontsize=SMALL, color=INK if status == "core" else CAP, va="center")
        x += w
    wi = full * n_scope / n_all
    ax.plot([0.01, wi - 0.03], [yb + 0.4, yb + 0.4], color=INK, lw=1.0)
    for xe in (0.01, wi - 0.03):
        ax.plot([xe, xe], [yb + 0.34, yb + 0.4], color=INK, lw=1.0)
    ax.text(0.01, yb + 0.55, "%d in scope" % n_scope, fontsize=TEXT, fontweight="bold", va="center")
    axn = F.axes(left=3.55, right=2.45, top=top, bottom=h2)
    axn.set_ylim(0, h1)
    draw_hbars(F, axn, money_rows, top_of_range)
    axm = F.axes(left=3.55, right=2.45, top=top + h1)
    axm.set_ylim(0, h2)
    draw_hbars(F, axm, mw_rows, max(num(r, "value") for r in mw))
    F.save()


# Version 4's figure of page 1. Version 5's thesis names scope_counts in its place, so this one is
# no longer drawn; its PNG and SVG of version 4 stay under figures/.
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
    check(round(100 * f / c, 1) == 54.0 and c == 1876.0 and int(num(n_core, "value")) == 14
          and int(num(n_all, "value")) == 36, "36 companies, 54.0% of 1,876.0 in 14")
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

@figure(3, "scope_boxes",
        "The map: 27 companies in scope in 4 boxes, and 80.6% of their private money sits with those that build "
        "and run the wells")
def scope_boxes(name, headline):
    cols = ["segment", "core", "in_scope_not_proven", "companies_in_scope", "first_tier_usd_million",
            "share_of_the_in_scope_first_tier_percent", "with_the_reported_tier_usd_million", "core_names",
            "not_proven_names", "names_outside_every_count"]
    every, comments = read(name, cols)
    # Since the mend the file's last row is the annex, with its names and its sum, and a name known
    # by report only stands in names_outside_every_count of its box: one file for this figure.
    rows = [r for r in every if not r["segment"].startswith("Annex")]
    arow = one(every, "segment", "Annex")

    def split(cell):
        return [n.strip() for n in cell.split(";") if n.strip()]

    top = one(rows, "segment", "Build and run the wells")
    annex = [{"company": n} for n in split(arow["names_outside_every_count"])]
    annex_sum = num(arow, "first_tier_usd_million")
    by_report = sum(len(split(r["names_outside_every_count"])) for r in rows)
    check(len(rows) == 4 and sum(int(num(r, "companies_in_scope")) for r in rows) == 27
          and sum(int(num(r, "core")) for r in rows) == 15 and sum(int(num(r, "in_scope_not_proven")) for r in rows) == 12
          and num(top, "share_of_the_in_scope_first_tier_percent") == 80.6 and by_report == 1
          and len(annex) == 11 and annex_sum == 357.9,
          "27 in scope in 4 boxes, 15 core and 12 not proven, 80.6%; one name by report only; an annex of 11, 357.9")
    names = {}
    for r in rows:
        core = split(r["core_names"])
        edge = split(r["not_proven_names"])
        check(len(core) == int(num(r, "core")) and len(edge) == int(num(r, "in_scope_not_proven"))
              and len(core) + len(edge) == int(num(r, "companies_in_scope")),
              "the names of the box %s are as many as its counts" % r["segment"])
        names[r["segment"]] = ([(n, "core") for n in core] + [(n, "not proven") for n in edge]
                               + [(n + " (reported, in no count)", "reported")
                                  for n in split(r["names_outside_every_count"])])
    if ANNEX_ON_MAP:  # off since the mend; on, it checks the boxes' names against map_segments.csv
        segs, _ = read("map_segments", ["company", "status_v5"])
        inscope = {r["company"]: ("core" if r["status_v5"] == "core" else "not proven") for r in segs
                   if r["status_v5"] in ("core", "in scope, not proven")}
        boxed = {n: s for box in names.values() for n, s in box if s != "reported"}
        check(inscope == boxed, "the same 27 names with the same status in map_segments.csv as in the boxes")
    bw, head, gap, step = (W - 2 * M - 3 * 0.15) / 4, 2.38, 0.22, 0.205
    NAME = dict(fontsize=SMALL)
    probe = plt.figure(figsize=(W, 2), dpi=DPI)
    lines = {}
    for r in rows:  # a name wider than its box is set on two lines
        lines[r["segment"]] = [(wrap_px(probe, n, bw - 0.48, dict(NAME, fontweight="semibold" if s == "core" else "normal")), s)
                               for n, s in names[r["segment"]]]
    plt.close(probe)
    bh = max(head + 0.12 + step * sum(len(w) for w, _ in lines[r["segment"]]) + 0.1 for r in rows)
    per = 4  # the annex's names, four across
    ah = (0.78 + step * ((len(annex) + per - 1) // per) + 0.12) if annex else 0.0
    body = bh + (gap + ah if annex else 0.0)
    F = Fig(name, headline,
            "Boxes in the order of the chain. Each: its companies in scope and their private money in USD million, all "
            "years; the bar inside is on one scale for all four. A company stands in its primary box"
            + (". The annex is in no box, no count and no total" if annex else "")
            + (". A box's reported-tier sum takes in the name known by report only"
               if any("only that column's reported sum holds it" in c for c in comments) else ""),
            source("the rounds' own pages and filings by company, and named papers for the reported tier", name), body,
            key=[("card", "the box of the headline, first tier"), ("grey", "first tier"),
                 ("reported", "with the reported tier (what named papers reported)")]
            + (SCOPE_KEY if annex else SCOPE_KEY[:2]) + [REPORTED_KEY])
    ax = F.axes(left=M - 0.03, right=M - 0.03, top=-0.03, bottom=-0.03)
    ax.set_xlim(-0.03, W - 2 * M + 0.03)
    ax.set_ylim(-0.03, body + 0.03)
    ax.set_xticks([])
    ax.set_yticks([])
    scale = (bw - 0.3) / max(num(r, "with_the_reported_tier_usd_million") for r in rows)
    for i, r in enumerate(rows):
        x0, yt = i * (bw + 0.15), body
        ax.add_patch(Rectangle((x0, yt - bh), bw, bh, facecolor="white", edgecolor=RULE, linewidth=1.2))
        ax.plot([x0 + 0.15, x0 + bw - 0.15], [yt - head, yt - head], color=RULE, lw=0.8)
        yn = yt - head - 0.12 - step / 2
        for words, status in lines[r["segment"]]:
            scope_mark(ax, x0 + 0.21, yn, status)
            for ln in words:
                ax.text(x0 + 0.36, yn, ln, va="center", color=INK if status == "core" else CAP,
                        fontweight="semibold" if status == "core" else "normal", **NAME)
                yn -= step
        first = num(r, "first_tier_usd_million")
        rep = num(r, "with_the_reported_tier_usd_million")
        hot = r is top
        tx = x0 + 0.15
        for k, ln in enumerate(wrapc(r["segment"], 24)):
            ax.text(tx, yt - 0.24 - 0.21 * k, ln, fontsize=TEXT, fontweight="bold", color=INK, va="center")
        ax.text(tx, yt - 0.74, "%d companies in scope" % num(r, "companies_in_scope"), fontsize=SMALL, color=CAP,
                va="center")
        ax.text(tx, yt - 0.94, "%d core, %d not proven" % (num(r, "core"), num(r, "in_scope_not_proven")),
                fontsize=SMALL, color=CAP, va="center")
        ax.text(tx, yt - 1.27, money(first), fontfamily=SERIF, fontsize=17, fontweight="bold",
                color=CARD if hot else INK, va="center")
        ax.text(tx, yt - 1.58, "first tier, %s%% of the whole" % r["share_of_the_in_scope_first_tier_percent"],
                fontsize=SMALL, color=CAP, va="center")
        yb = yt - 1.92
        if rep > first:
            ax.add_patch(Rectangle((tx, yb), rep * scale, 0.15, **style("reported")))
            ax.text(tx, yt - 2.14, "reported tier: %s" % money(rep), fontsize=SMALL, color=CAP, va="center")
        ax.add_patch(Rectangle((tx, yb), first * scale, 0.15, **style("card" if hot else "grey")))
        ax.plot([tx, tx], [yb - 0.03, yb + 0.18], color=INK, lw=0.8)
    if annex:  # apart, under the chain: a dashed frame, an open diamond a name
        full = W - 2 * M
        ax.add_patch(Rectangle((0, 0), full, ah, facecolor="white", edgecolor=LGREY, linewidth=1.0,
                               linestyle=(0, (4, 3))))
        ax.text(0.15, ah - 0.24, "Annex: another business, in no count or total", fontsize=TEXT, fontweight="bold",
                va="center")
        ax.text(0.15, ah - 0.5, "%d companies; first tier USD %s million, shown apart (USD %s million with the reported "
                "tier)" % (len(annex), money(annex_sum), money(num(arow, "with_the_reported_tier_usd_million"))),
                fontsize=SMALL, color=CAP, va="center")
        for k, r in enumerate(annex):
            xa = 0.21 + (k % per) * (full / per)
            ya = ah - 0.78 - step * (k // per)
            scope_mark(ax, xa, ya, "annex")
            ax.text(xa + 0.15, ya, r["company"], va="center", color=CAP, **NAME)
    F.save()


# Version 4's figure of page 3. Version 5's thesis names scope_boxes in its place, so this one is
# no longer drawn; its PNG and SVG of version 4 stay under figures/.
def map_boxes(name, headline):
    cols = ["segment", "companies", "of_them_core", "first_tier_core_usd_million", "first_tier_all_usd_million",
            "with_the_reported_tier_usd_million", "share_of_first_tier_percent", "source", "company_names"]
    rows, _ = read(name, cols)
    top = one(rows, "segment", "Build and run the wells")
    check(num(top, "share_of_first_tier_percent") == 67.8 and len(rows) == 7
          and sum(int(num(r, "companies")) for r in rows) == 36, "67.8%, seven boxes, 36 companies")
    # The names: since the editor's mend they are in this file (company_names, each marked core
    # or edge), so the map is drawn from one file; each box's two counts are checked on them.
    names = {}
    if MAP_NAMES:
        for r in rows:
            got = []
            for part in r["company_names"].split(";"):
                m = re.match(r"\s*(.+?)\s*\((core|edge)\)\s*$", part)
                check(m is not None, "a name marked core or edge in the box %s" % r["segment"])
                got.append((m.group(1), m.group(2) == "core"))
            check(len(got) == int(num(r, "companies")) and sum(1 for _, c in got if c) == int(num(r, "of_them_core")),
                  "company_names counts the box %s as its two counts do" % r["segment"])
            names[r["segment"]] = [g for g in got if g[1]] + [g for g in got if not g[1]]  # core first
    bw, head, gap, step = (W - 2 * M - 3 * 0.15) / 4, 2.2, 0.2, 0.205
    NAME = dict(fontsize=SMALL)
    probe = plt.figure(figsize=(W, 2), dpi=DPI)
    lines = {}
    for r in rows:  # a name wider than its box is set on two lines
        lines[r["segment"]] = [(wrap_px(probe, n, bw - 0.48, dict(NAME, fontweight="semibold" if c else "normal")), c)
                               for n, c in names.get(r["segment"], [])]
    plt.close(probe)

    def tall(r):
        k = sum(len(w) for w, _ in lines[r["segment"]])
        return head + (0.12 + step * k + 0.1 if k else 0)

    bhs = [max(tall(r) for r in rows[:4]), max(tall(r) for r in rows[4:])]
    body = sum(bhs) + gap
    key = [("card", "the box of the headline, first tier"), ("grey", "first tier"),
           ("reported", "with the reported tier (what named papers reported)")]
    if MAP_NAMES:
        key += [("sq:ink", "a core company"), ("osq:grey", "a company at the edge")]
    F = Fig(name, headline,
            "Boxes in the order of the chain. Each: its companies, and their private money in USD million, all years; "
            "the bar inside is on one scale for all seven. A company stands in its primary box",
            source(", ".join(ids(r["source"] for r in rows)) + " and the rounds' own pages", name), body, key=key)
    ax = F.axes(left=M - 0.03, right=M - 0.03, top=-0.03, bottom=-0.03)
    ax.set_xlim(-0.03, W - 2 * M + 0.03)
    ax.set_ylim(-0.03, body + 0.03)
    ax.set_xticks([])
    ax.set_yticks([])
    scale =(bw - 0.3) / max(num(r, "with_the_reported_tier_usd_million") for r in rows)
    for i, r in enumerate(rows):
        row, col = (0, i) if i < 4 else (1, i - 4)
        bh = bhs[row]
        x0 = col * (bw + 0.15)
        yt = body - row * (bhs[0] + gap)
        ax.add_patch(Rectangle((x0, yt - bh), bw, bh, facecolor="white", edgecolor=RULE, linewidth=1.2))
        if lines[r["segment"]]:
            ax.plot([x0 + 0.15, x0 + bw - 0.15], [yt - head, yt - head], color=RULE, lw=0.8)
            yn = yt - head - 0.12 - step / 2
            for words, is_core in lines[r["segment"]]:
                ax.plot([x0 + 0.21], [yn], marker="s", markersize=5.5, linestyle="", color=INK if is_core else GREY,
                        markerfacecolor=INK if is_core else "white", markeredgewidth=1.1)
                for ln in words:
                    ax.text(x0 + 0.36, yn, ln, va="center", color=INK if is_core else CAP,
                            fontweight="semibold" if is_core else "normal", **NAME)
                    yn -= step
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
        "Contracts run ahead of plant: 1,054 MW under contract against 1,453.2 MW started in the 25 years to 2025")
def additions_annual(name, headline):
    rows, comments = read(name, ["year", "added_nameplate_mw", "units", "table",
                                 "under_contract_to_named_buyers_mw", "under_contract_sources"])
    full = [r for r in rows if r["year"].strip().isdigit()]
    part = [r for r in rows if not r["year"].strip().isdigit()]
    total = sum(num(r, "added_nameplate_mw") for r in full)
    units = sum(int(num(r, "units")) for r in full)
    best = max(full, key=lambda r: num(r, "added_nameplate_mw"))
    contract = {num(r, "under_contract_to_named_buyers_mw") for r in rows}
    check(round(total, 1) == 1453.2 and len(full) == 25 and contract == {1054.0}, "1,054 against 1,453.2 MW in 25 years")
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

@figure(5, "wells_tests",
        "The wells have begun to report: five published flow tests, the longest 37 days, and two accounts of the "
        "one plant that has run 6,200 hours")
def wells_tests(name, headline):
    rows, _ = read(name, ["site", "who_ran_and_reports_it", "when", "days", "flow", "temperature", "result", "source",
                          "one_of_the_five_flow_tests", "hours_in_operation_v7"])
    five = [r for r in rows if r["one_of_the_five_flow_tests"] == "yes"]
    rest = [r for r in rows if r["one_of_the_five_flow_tests"] != "yes"]
    check(len(five) == 5, "five flow tests")
    # Version 7: the file holds the headline's 6,200 hours, on the row of the one plant in operation.
    ran = [r for r in rows if r["hours_in_operation_v7"].strip()]
    check(len(ran) == 1 and num(ran[0], "hours_in_operation_v7") == 6200.0 and ran[0] in rest
          and "in operation" in ran[0]["site"], "6,200 hours, on the one row of a plant in operation")
    rows = five + rest
    parsed = []
    for r in rows:
        d = r["days"].strip()
        if r is ran[0]:  # hours in operation, the company's own figure: written, and no bar of days
            parsed.append((None, "{:,.0f} hours in operation, by the company".format(num(r, "hours_in_operation_v7"))))
        elif d == "":
            parsed.append((None, "days: no page says"))  # version 6: the page's wording of a blank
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
        flow = "flow: no page says" if r["flow"].strip() == "not given" else r["flow"]
        temp = "temperature: no page says" if r["temperature"].strip() == "not given" else r["temperature"]
        said = "; ".join(x for x in (flow, temp, r["result"]) if x.strip())
        bars.append({"label": wrapc(r["site"], 56),
                     "sub": wrapc("%s; %s" % (r["who_ran_and_reports_it"], r["when"]), 66) + wrapc(said, 66),
                     "segs": [(v, "card" if v == longest else "grey")] if v else [],
                     "text": label, "text_color": INK if v else CAP})
    F = Fig(name, headline,
            "Days of flow in each published test of an engineered well in the United States, 2023 to 2026, with who reports "
            "it. A row with no count of days on its page has no bar: the plant of the headline is one, with the hours "
            "its company gives, and its two accounts are a table of the page",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "the longest test"), ("grey", "another test with a count of days")])
    draw_hbars(F, F.axes(left=5.95, right=1.25), bars, 37.0)
    F.save()


# ---------------------------------------------------------------- page 6

@figure(7, "fervo_value",
        "The one exit: Fervo's shares were worth USD 286.2 million at the start of 2024, USD 7,939.7 million at "
        "the offering price and USD 5,204.2 million on 23 December 2026")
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



@figure(8, "capital_category",
        "The capital of twelve months: USD 3,197.4 million, 81.2% of it Fervo's, and whether its cash covers Cape "
        "Station's 499 MW turns on two sums of ours")
def capital_category(name, headline):
    rows, _ = read(name, ["category", "who", "usd_million", "date", "source", "in_scope_total_v5", "in_the_page_table"])
    # Version 5: the total is the rows with in_scope_total_v5 yes (a company in scope). Beside them
    # stands the one row the file marks in_the_page_table and keeps out of the total: the federal
    # commitment. Since the mend Bedrock Energy of the annex is no row of the page's table.
    inn = [r for r in rows if r["in_scope_total_v5"] == "yes"]
    out = [r for r in rows if r["in_scope_total_v5"] != "yes" and r["in_the_page_table"] == "yes"]
    total = sum(num(r, "usd_million") for r in inn)
    fervo = sum(num(r, "usd_million") for r in inn if r["who"].startswith("Fervo Energy"))
    check(len(inn) == 10 and round(total, 1) == 3197.4 and round(100 * fervo / total, 1) == 81.2
          and len(out) == 1 and out[0]["category"].startswith("federal commitment"), "3,197.4 in 10 rows and 81.2%; "
          "the federal commitment, and no other row, beside them")
    bars = [{"header": "In the total of USD %s million: raised or committed by a company in scope" % money(total)}]
    for r in inn:
        bars.append({"label": wrapc(r["who"], 50), "sub": ["%s, %s" % (r["category"], r["date"])],
                     "segs": [(num(r, "usd_million"), "card" if r["who"].startswith("Fervo Energy") else "grey")],
                     "text": money(num(r, "usd_million"))})
    bars.append({"header": "In the page's table, not in the total"})
    for r in out:
        bars.append({"label": wrapc(r["who"], 50), "sub": ["%s, %s" % (r["category"], r["date"])],
                     "segs": [(num(r, "usd_million"), "hatch")], "text": money(num(r, "usd_million")),
                     "text_color": CAP})
    F = Fig(name, headline,
            "The first of the page's two figures, the headline's first half: money raised or committed from 24 December "
            "2025 to 24 December 2026, USD million, each sum as its page gives it. The cash against what is left to "
            "cost is the second figure",
            source(", ".join(ids(r["source"] for r in inn + out)), name), rows_height(bars),
            key=[("card", "Fervo Energy, in the total"), ("grey", "another company in scope, in the total"),
                 ("hatch", "not in the total: a commitment not closed")])
    draw_hbars(F, F.axes(left=4.85, right=0.85), bars, max(num(r, "usd_million") for r in inn + out))
    F.save()


# ---------------------------------------------------------------- page 7, its second figure

@figure(8, "fervo_funding",
        "The capital of twelve months: USD 3,197.4 million, 81.2% of it Fervo's, and whether its cash covers Cape "
        "Station's 499 MW turns on two sums of ours")
def fervo_funding(name, headline):
    # Page 7's "Data:" line names capital_category.csv; this is the page's second figure line, drawn
    # from the file of its own name, which page 2 lists and whose lines are the page's second table.
    # Since the mend the sum is on one basis, Cape Station's 499 MW, and is called ours.
    rows, comments = read(name, ["line", "value", "unit", "how"])
    cash = one(rows, "line", "cash and equivalents")
    p1 = one(rows, "line", "Phase I left")
    p2 = one(rows, "line", "Phase II")
    b1 = one(rows, "line", "left to spend on Cape Station's 499 MW")
    short = one(rows, "line", "cash short of it")
    plant = one(rows, "line", "plant, net of depreciation")
    b2 = one(rows, "line", "left to spend on the same 499 MW")
    over = one(rows, "line", "cash over it")
    loan = one(rows, "line", "federal loan")
    owed = one(rows, "line", "supplier commitments")
    whole = one(rows, "line", "Phase I whole")
    placed = one(rows, "line", "of it placed in service")
    used = (cash, whole, placed, p1, p2, b1, short, plant, b2, over, loan, owed)
    check(all(r["unit"] == "USD million" for r in used), "the lines of money are in USD million")
    c, v1, v2 = num(cash, "value"), num(b1, "value"), num(b2, "value")
    check(round(num(whole, "value") - num(placed, "value"), 1) == num(p1, "value")
          and round(v1 - c, 1) == num(short, "value") == 462.2
          and round(c - v2, 1) == num(over, "value") == 515.2
          and round(num(p1, "value") + num(p2, "value"), 1) == v1 and round(v1 - num(plant, "value"), 1) == v2
          and "499 MW" in b1["line"] and "499 MW" in b2["line"] and any("No page makes this sum" in x for x in comments),
          "462.2 short on our first sum and 515.2 over on our second, both on Cape Station's 499 MW")
    bars = [{"header": "The cash"},
            {"label": wrapc(cash["line"], 46), "segs": [(c, "card")], "text": money(c), "text_color": CARD},
            {"header": "What Cape Station's 499 MW have left to cost, on our two sums"},
            {"label": wrapc("Our first sum: %s" % b1["how"].split(": ")[-1], 46),
             "sub": wrapc("; ".join(r["line"] + (" " if r["line"].endswith("about") else ": ") + money(num(r, "value"))
                                    for r in (p1, p2)), 60),
             "segs": [(num(p1, "value"), "grey"), (num(p2, "value"), "grey")],
             "text": "%s: the cash is %s short" % (money(v1), money(num(short, "value")))},
            {"label": wrapc("Our second sum: %s" % b2["how"], 46),
             "sub": wrapc("the first sum less the %s of %s" % (money(num(plant, "value")), plant["line"]), 60),
             "segs": [(v2, "grey")], "text": ""},
            {"header": "Beside them, and not cash in hand"},
            {"label": wrapc(loan["line"], 46), "segs": [(num(loan, "value"), "hatch")],
             "text": money(num(loan, "value")), "text_color": CAP},
            {"label": wrapc(owed["line"], 46), "segs": [(num(owed, "value"), "hatch")],
             "text": money(num(owed, "value")), "text_color": CAP}]
    F = Fig(name, headline,
            "The second of the page's two figures, the headline's second half. "
            "Fervo Energy, USD million, 30 September 2026: cash against what Cape Station's 499 MW (99 MW of Phase I, "
            "33 of them operating, and 400 MW of Phase II) have left to cost on the company's own approximate figures. "
            "No page makes this sum: it is a subtraction of ours and not a forecast. Our two sums differ in how much of "
            "the net plant on the balance sheet is taken as already spent on these megawatts; the cardinal line is "
            "the cash. Phase II is at the company's about USD 2.2 billion; the page's table also sets it at USD 7,000 "
            "a kilowatt, from another file, and that case is not drawn",
            source(", ".join(ids(r["how"] for r in used)) + " and the sums in the file's last column", name),
            rows_height(bars),
            key=[("card", "cash and equivalents"), ("grey", "left to cost, on one of our two sums"),
                 ("hatch", "shown and not added: a loan not closed, and what is owed to suppliers")])
    ax = F.axes(left=4.75, right=2.6)
    draw_hbars(F, ax, bars, max(v1, c, num(loan, "value")))
    ys = [yc for r, yc in centers(bars, F.body)]
    ax.plot([c, c], [ys[2] - 0.22, ys[0] + 0.1], color=CARD, lw=1.3, zorder=5)
    ax.annotate("%s: the cash is %s over" % (money(v2), money(num(over, "value"))), (c, ys[2]), xytext=(8, 0),
                textcoords="offset points", va="center", fontsize=TEXT, color=INK)
    F.save()


# Version 4's second figure of page 7. Version 5's thesis names fervo_funding in its place, so this
# one is no longer drawn; its PNG and SVG of version 4 stay under figures/.
def fervo_gap(name, headline):
    # Page 7's "Data:" line names capital_category.csv, so the page's first figure stays the capital
    # of twelve months. This is the funding gap of the second half of the page's headline, drawn
    # from the file the page's text names for it; since the editor's mend the page has a line for it.
    rows, _ = read(name, ["line", "usd_million", "how"])
    cash = one(rows, "line", "cash and equivalents")
    low = one(rows, "line", "whole cost of the 466 MW under construction at USD 5,500")
    high = one(rows, "line", "the same at USD 7,000")
    mixed = one(rows, "line", "the same with 66 MW")
    short = one(rows, "line", "whole cost less cash")
    left = one(rows, "line", "whole cost less that")
    over = one(rows, "line", "cash over that")
    loan = one(rows, "line", "federal loan")
    owed = one(rows, "line", "supplier commitments")
    c = num(cash, "usd_million")
    share = [round(100 * c / num(r, "usd_million"), 1) for r in (high, low)]
    check(share == [58.8, 74.8] and round(num(mixed, "usd_million") - c, 1) == num(short, "usd_million")
          and round(c - num(left, "usd_million"), 1) == num(over, "usd_million"), "58.8% to 74.8%; 745.5 short, 231.9 over")

    def row(r, kind, text, color=INK):
        return {"label": wrapc(r["line"], 50), "segs": [(num(r, "usd_million"), kind)],
                "text": money(num(r, "usd_million")) + text, "text_color": color}

    last = row(left, "grey", "")
    last["text"] = ""  # written to the right of the cash line, below
    bars = [{"header": "The cash"}, row(cash, "card", "", CARD),
            {"header": "Their whole cost, nothing counted as spent"},
            row(low, "grey", ": the cash is %.1f%% of it" % share[1]),
            row(high, "grey", ": the cash is %.1f%% of it" % share[0]),
            row(mixed, "grey", ": %s more than the cash" % money(num(short, "usd_million"))),
            {"header": "The cost left if the plant not in service is theirs (assumed)"},
            last,
            {"header": "Beside them, and not cash in hand"},
            row(loan, "hatch", "", CAP), row(owed, "hatch", "", CAP)]
    F = Fig(name, headline,
            "Fervo Energy, USD million, 30 September 2026: cash against the cost of the megawatts under construction, "
            "at the two costs a kilowatt the company expects and a mix of them. A subtraction, not a forecast; the "
            "cardinal line is the cash",
            source(", ".join(ids(r["how"] for r in rows)) + " and the sums in the file's third column", name),
            rows_height(bars),
            key=[("card", "cash and equivalents"), ("grey", "a cost of the megawatts under construction"),
                 ("hatch", "shown and not added: a loan not closed, and what is owed to suppliers")])
    ax = F.axes(left=4.75, right=2.55)
    draw_hbars(F, ax, bars, max(num(r, "usd_million") for r in (cash, low, high, mixed, left, loan, owed)))
    ys = [yc for r, yc in centers(bars, F.body)]
    ax.plot([c, c], [ys[4] - 0.2, ys[0] + 0.1], color=CARD, lw=1.3, zorder=5)
    ax.annotate("%s: the cash is %s over it" % (money(num(left, "usd_million")), money(num(over, "usd_million"))),
                (c, ys[4]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=TEXT, color=INK)
    F.save()


# ---------------------------------------------------------------- page 8

@figure(9, "unit_financing",
        "One kilowatt financed: by our sum the federal loan's payment is covered 1.10 times in the weakest first "
        "year, and a kilowatt returns 7.6% to 11.2% after tax over 15 years, the credit sold at USD 0.90")
def unit_financing(name, headline):
    cols = ["case", "revenue_year_1_usd_per_kw", "revenue_year_15_usd_per_kw", "cover_year_1_times",
            "cover_year_15_times", "first_year_cover_reaches_1_40", "debt_a_kw_at_cover_1_40_in_year_1_usd"]
    rows, comments = read(name, cols)
    flat = one(rows, "case", "revenue, flat")
    two = one(rows, "case", "revenue, rising 2% a year")
    said = " ".join(comments)
    size = 1.40  # the cover at which the loan is sized: the file's own columns are named for it
    d1, d2 = 4300.0, 4800.0  # the two debts a kilowatt of the headline; the file's head names the first

    def on(r, debt):
        """Year 1's cover on a debt: the level payment is in proportion to the debt, so it is
        1.40 times the debt that year 1 carries at 1.40 (the file's column) over that debt."""
        return size * num(r, "debt_a_kw_at_cover_1_40_in_year_1_usd") / debt

    # Version 6: both debts. The file has no column of the cover on USD 4,800 (the page's table
    # has one), so it is worked here from the file's own column, and the same sum is checked to
    # give the file's cover on USD 4,300 in every row. When the file holds the column
    # OPTIONAL names, the figure reads it and checks it against the same sum.
    col48 = OPTIONAL["cover_4800"]
    has = col48 in rows[0]
    c48 = {id(r): (num(r, col48) if has else round(on(r, d2), 2)) for r in rows}
    check(len(rows) == 3 and num(flat, "cover_year_1_times") == 1.47 and num(two, "cover_year_1_times") == 1.22
          and c48[id(flat)] == 1.32 and c48[id(two)] == 1.10
          and min(list(c48.values()) + [num(r, "cover_year_1_times") for r in rows]) == c48[id(two)]
          and all(round(on(r, d1), 2) == num(r, "cover_year_1_times") for r in rows)
          and all(abs(on(r, d2) - c48[id(r)]) < 0.0051 for r in rows)
          and "USD 4,300 of federal debt" in said and "USD 160 of operating cost" in said
          and "our sum" in said and "not a test on this revenue" in said and "not a first year" in said,
          "1.47 and 1.32 on the fifteen-year average, 1.22 and 1.10 in year 1 at 2% a year; our sum; the debt, the "
          "operating cost and what the 1.40 is in the file's head")
    body, low = 6.0, 2.2
    F = Fig(name, headline,
            "Our sum: cover of the federal loan's level payment, times, after USD 160 of operating cost, for the same "
            "fifteen-year revenue set out three ways: on USD 4,300 of debt a kilowatt in year 1 and in year 15 of the "
            "contract, and on USD 4,800 in year 1. The flat line is the fifteen-year average, not a first year; the "
            "escalator is an assumption at two values, and no contract price is published. The return after tax, "
            "the headline's second half, is worked in another file and is not drawn"
            + ("" if has else ". The cover on USD 4,800 is worked here from the file's column of the debt that year 1 "
                              "carries at 1.40"),
            source(", ".join(ids(comments)) + " and the assumptions in the file's head", name), body,
            key=[("diam:card", "the weakest first year, the cover of the headline: USD 4,800 of debt, the price rising 2%"),
                 ("diam:ink", "year 1 on USD 4,800 of debt, another case"),
                 ("circ:ink", "year 1 on USD 4,300 of debt"), ("osq:grey", "year 15 on USD 4,300")])
    ax = F.axes(left=0.95, right=0.45, top=0.25, bottom=low)
    ticks = [1.0, 1.2, 1.4, 1.6, 1.8]
    for t in ticks:
        if t != size:
            ax.axhline(t, color=RULE, lw=0.8, zorder=0)
    ax.axhline(size, color=INK, lw=1.3, zorder=1)
    ax.text(3.18, size + 0.018, "1.40: the cover at which the\nloan is sized, on a forecast of\ngeneration; not a test "
            "on this\nrevenue", ha="right", va="bottom", fontsize=SMALL, color=INK, linespacing=1.15)
    tr = mtrans.blended_transform_factory(ax.transData, F.fig.transFigure)
    yl = (F.foot + low - 0.22) / F.H
    off = 0.25  # the two debts stand side by side under each case
    for i, r in enumerate(rows):
        a, b, c = num(r, "cover_year_1_times"), num(r, "cover_year_15_times"), c48[id(r)]
        # Version 7: the headline names one cover, the weakest first year (1.10: USD 4,800 of debt,
        # the price rising 2% a year). That mark alone is cardinal; the cover on USD 4,300 is in ink.
        hot = r is two
        col = INK
        colc = CARD if hot else INK
        year = int(num(r, "first_year_cover_reaches_1_40"))
        weight = "bold" if hot else "normal"
        for x, word in ((i - off, "on USD 4,300"), (i + off, "on USD 4,800")):  # the debt a kilowatt
            ax.text(x, 1.93, word, ha="center", va="center", fontsize=SMALL, color=CAP)
        if a == b:  # the flat case: the same cover in every year, so no year is named
            ax.plot([i - off], [a], marker="o", markersize=10, color=col, zorder=3)
            ax.annotate("%.2f on the average" % a, (i - off, a), xytext=(11, 0), textcoords="offset points",
                        va="center", fontsize=TEXT, color=col)
            ax.plot([i + off], [c], marker="D", markersize=8.5, color=colc, zorder=3)
            ax.annotate("%.2f on the average" % c, (i + off, c), xytext=(0, -17), textcoords="offset points",
                        ha="center", va="center", fontsize=TEXT, color=colc, fontweight=weight)
        else:
            ax.plot([i - off, i - off], [a, b], color=LGREY, lw=1.5, zorder=2)
            ax.plot([i - off], [b], marker="s", markersize=8.5, color=GREY, markerfacecolor="white",
                    markeredgewidth=1.3, zorder=3)
            ax.plot([i - off], [a], marker="o", markersize=10, color=col, zorder=3)
            ax.annotate("%.2f in year 1" % a, (i - off, a), xytext=(11, 0), textcoords="offset points", va="center",
                        fontsize=TEXT, color=col)
            ax.annotate("%.2f in year 15" % b, (i - off, b), xytext=(11, 0), textcoords="offset points", va="center",
                        fontsize=TEXT, color=CAP)
            ax.plot([i + off], [c], marker="D", markersize=8.5, color=colc, zorder=3)
            ax.annotate("%.2f in year 1" % c, (i + off, c), xytext=(0, -17), textcoords="offset points",
                        ha="center", va="center", fontsize=TEXT, color=colc, fontweight=weight)
        words = wrapc(r["case"], 28)
        under = ["on USD 4,300 the cover first reaches 1.40 in year %d" % year,
                 "revenue a kW: USD %s in year 1, %s in year 15" % (r["revenue_year_1_usd_per_kw"],
                                                                  r["revenue_year_15_usd_per_kw"]),
                 "debt a kW that year 1 carries at 1.40: USD {:,.0f}".format(
                     num(r, "debt_a_kw_at_cover_1_40_in_year_1_usd"))]
        k = 0
        for ln in words:
            ax.text(i, yl - 0.215 * k / F.H, ln, transform=tr, ha="center", va="center", fontsize=TEXT, clip_on=False)
            k += 1
        for ln in under:
            for part in wrapc(ln, 32):
                ax.text(i, yl - (0.215 * k + 0.04) / F.H, part, transform=tr, ha="center", va="center",
                        fontsize=SMALL, color=CAP, clip_on=False)
                k += 1
    ax.set_xticks([])
    ax.set_yticks(ticks)
    ax.set_yticklabels(["%.1f times" % t if t == ticks[-1] else "%.1f" % t for t in ticks])
    ax.set_xlim(-0.5, 3.2)
    ax.set_ylim(0.95, 1.98)
    F.save()


# Version 4's figure of its page 8. Version 5's thesis names scope_year in its place (page 12), so
# this one is no longer drawn; its PNG and SVG of version 4 stay under figures/.
def rounds_year(name, headline):
    cols = ["year", "first_tier_usd_million", "whole_row_with_the_reported_tier_usd_million",
            "first_tier_usd_million_to_three_decimals", "in_the_page_table", "whole_row_first_tier_usd_million",
            "whole_row_fervo_usd_million", "whole_row_core_usd_million", "whole_row_core_without_fervo_usd_million"]
    rows, _ = read(name, cols)
    total = sum(num(r, "first_tier_usd_million_to_three_decimals") for r in rows)
    core = sum(num(r, "whole_row_core_usd_million") for r in rows)
    y26 = one(rows, "year", "2026")
    # The years' rows are rounded apart: the core's add to 1,875.9 where the page's total is 1,876.0.
    check(num(y26, "whole_row_first_tier_usd_million") == 586.5 and round(total, 1) == 2255.9
          and abs(core - 1876.0) < 0.15, "586.5 in 2026 of 2,255.9; 1,876.0 in the core")
    drawn = [r for r in rows if r["in_the_page_table"] == "yes"]
    years = [r for r in drawn if r["year"].strip().isdigit()]
    # Since the editor's mend the file gives the reported tier on the whole-row basis too (the
    # column the page's table prints), so the outline is drawn for every year.
    F = Fig(name, headline,
            "Venture equity rounds and Form D offerings with a sum in US dollars, USD million by year, %s to %s, and the "
            "rounds with no date; each row whole in one year, both tiers on that basis. A year's figure is a floor"
            % (years[0]["year"], years[-1]["year"]),
            source("the rounds' own pages and filings (first tier) and named papers (reported tier), row by row in "
                   "%srounds_reported.csv" % PRE, name), 4.3,
            key=[("blue", "Fervo Energy (core), first tier"), ("grey", "the other core companies, first tier"),
                 ("lgrey", "companies at the edge, first tier"),
                 ("reported", "the year with the reported tier (what named papers reported)")])
    ax = F.axes(left=0.85, right=0.45, bottom=0.45, top=0.3)
    ticks = [0, 200, 400, 600]
    for t in ticks:
        ax.axhline(t, color=INK if t == 0 else RULE, lw=0.8, zorder=3 if t == 0 else 0)
    xs, labels = [], []
    for i, r in enumerate(drawn):
        x = i + (0.0 if r["year"].strip().isdigit() else 0.5)
        first = num(r, "whole_row_first_tier_usd_million")
        f, c = num(r, "whole_row_fervo_usd_million"), num(r, "whole_row_core_without_fervo_usd_million")
        e = max(first - num(r, "whole_row_core_usd_million"), 0.0)
        rep = num(r, "whole_row_with_the_reported_tier_usd_million")
        hot = r is y26
        bottom = 0.0
        for v, kind in ((f, "blue"), (c, "grey"), (e, "lgrey")):  # one meaning a color, in every year
            if v > 0:
                ax.bar(x - 0.14, v, bottom=bottom, width=0.5, zorder=2, **style(kind))
                bottom += v
        ax.annotate(money(first) + ("\nin 2026" if hot else ""), (x + 0.11 if hot else x - 0.14, first),
                    xytext=(0, 3), textcoords="offset points", ha="right" if hot else "center",
                    fontsize=TEXT if hot else SMALL, linespacing=1.0,
                    fontweight="bold" if hot else "normal", color=CARD if hot else INK)
        if True:
            ax.bar(x + 0.27, rep, width=0.2, zorder=2, **style("reported"))
            if rep < first - 0.05:  # the outline is the lower: its figure stands on it
                ax.annotate(money(rep), (x + 0.17, rep), xytext=(0, 3), textcoords="offset points", ha="left",
                            fontsize=SMALL, color=CAP)
            elif abs(rep - first) >= 0.05:
                ax.annotate(money(rep) + ("\nreported" if hot else ""), (x + 0.27, max(rep, first)),
                            xytext=(0, 3 if hot else 17), textcoords="offset points",
                            ha="center", fontsize=SMALL, color=CAP, linespacing=1.0)
        xs.append(x)
        labels.append(r["year"])
    ax.set_xticks(xs)
    ax.set_xticklabels(labels)
    for lab, r in zip(ax.get_xticklabels(), drawn):
        if r is y26:
            lab.set_color(CARD)
            lab.set_fontweight("bold")
    ax.set_yticks(ticks)
    ax.set_yticklabels(["USD %d m" % t if t == ticks[-1] else str(t) for t in ticks])
    ax.set_xlim(-0.7, xs[-1] + 0.7)
    ax.set_ylim(0, 790)
    F.save()


# ---------------------------------------------------------------- page 9

@figure(14, "investors_scope",
        "The investors: 78 names in the first tier of the 27 companies in scope, 8 of them in two or more, 7 of "
        "those private, and a drilling contractor in four")
def investors_scope(name, headline):
    """Version 6: the investors counted on the 27 companies in scope, from the file page 13's
    "Data:" line names. After the mend the file holds each count's sources, the ids of the papers
    behind a reported count and what a name is: the figure reads all three."""
    cols = ["investor", "companies_in_scope_first_tier", "companies_in_scope_with_the_reported_tier",
            "which_first_tier", "added_by_report", "public_funder", "two_or_more_in_the_first_tier",
            "sources", "reported_sources", "what_the_name_is_v6"]
    rows, comments = read(name, cols)

    def n1(r):
        return int(num(r, "companies_in_scope_first_tier"))

    def n2(r):
        return int(num(r, "companies_in_scope_with_the_reported_tier"))

    def public(r):
        return r["public_funder"] == "yes"

    nabors = one(rows, "investor", "Nabors Industries")
    names = [r for r in rows if n1(r) >= 1]  # the headline's names: the first tier
    first = [r for r in rows if r["two_or_more_in_the_first_tier"] == "yes"]
    private = [r for r in first if not public(r)]
    funders = [r for r in first if public(r)]
    later = [r for r in rows if r not in first and n2(r) >= 2]  # two companies only with what papers reported
    said = " ".join(comments)
    check(len(names) == 78 and len(first) == 8 and all((n1(r) >= 2) == (r in first) for r in rows)
          and len(private) == 7 and len(funders) == 1 and n1(nabors) == 4 and nabors in private
          and nabors["what_the_name_is_v6"] == "a drilling contractor"
          and all(r["reported_sources"].strip() for r in rows if n2(r) > n1(r))
          and all(r["public_funder"] in ("yes", "no") for r in rows) and all(n2(r) >= n1(r) for r in rows)
          and all((n2(r) > n1(r)) == bool(r["added_by_report"].strip()) for r in rows)
          and "27 companies in scope" in said and "annex" in said,
          "78 names in the first tier of the 27, 8 in two or more, 7 of them private, Nabors Industries in four; "
          "a count above the first tier's only where a paper added a company")
    ones = [r for r in names if r not in first and r not in later]
    press = [r for r in rows if n1(r) == 0 and r not in later]
    xmax = max(n2(r) for r in private + later) + 0.6
    bars = [{"header": "In two or more companies in the first tier: the %d private names of the headline's %d"
                       % (len(private), len(first))}]
    lacked = []  # version 7: ids of the file's rows drawn that the references of the thesis lack
    for r in private + funders + later:
        if r is funders[0]:
            bars.append({"header": "The public funder among the %d" % len(first)})
        if later and r is later[0]:
            bars.append({"header": "In two or more only with what named papers reported (reported): %d names"
                                   % len(later)})
        a, b = n1(r), n2(r)
        hot = r is nabors
        which = r["which_first_tier"].replace(";", ",")
        sub = (wrapc(which, 66) if 0 < a <= 4 else
               ["%d companies, each in the file" % a] if a else ["none in scope in the first tier"])
        if r["added_by_report"].strip():
            # Version 7: a line of the figure cites only papers the references list. The file's
            # column also holds papers that repeat a first-tier company and that the references
            # lack; each company a paper added must keep a paper that is listed, or the run stops.
            kept, gone = listed([r["reported_sources"]])
            check(bool(kept), "a paper the references list stands behind what a paper added for " + r["investor"])
            lacked.extend(i for i in gone if i not in lacked)
            sub += wrapc("reported [%s]: also %s" % (", ".join(kept), r["added_by_report"].replace(";", ",")), 66)
        what = r["what_the_name_is_v6"].strip()  # after the mend: a drilling contractor, a public funder
        row = {"label": [r["investor"] + (", " + what if what else "")], "sub": sub}
        if public(r):  # one mark for public money; a count off the investors' scale is broken and written
            row.update(segs=[(min(a, xmax), "blue")], broken=a > xmax, text_color=BLUE, text=str(a))
        else:
            row.update(segs=[(a, "card" if hot else "grey"), (b - a, "reported")],
                       text=str(a) + ("; %d reported" % b if b > a else ""), text_color=CARD if hot else INK)
        bars.append(row)
    F = Fig(name, headline,
            "Companies in scope, of the 27, in which each investor or funder is named, count: the %d names in two or "
            "more in the first tier and the %d that reach two only with what named papers reported. A company of the "
            "annex adds no name and no company. The public funder's bar is broken, off the scale. Not drawn: %d more "
            "first-tier names and %d that only a paper reported, each in one company"
            % (len(first), len(later), len(ones), len(press)),
            source(", ".join(listed([r["sources"] for r in private + funders + later]
                                    + [r["reported_sources"] for r in private + funders + later
                                       if r["added_by_report"].strip()])[0]), name),
            rows_height(bars, pitch=0.29, head=0.44),  # version 7: closer rows, to stand on one page
            key=[("card", "the drilling contractor of the headline, first tier"),
                 ("grey", "another investor, first tier"),
                 ("reported", "added by what named papers reported (reported)"),
                 ("blue", "the public funder, first tier")])
    ax = F.axes(left=5.1, right=1.45)
    draw_hbars(F, ax, bars, xmax, pitch=0.29, head=0.44)
    F.save()
    every = listed([r["sources"] for r in rows] + [r["reported_sources"] for r in rows])[1]
    if every:
        print("investors_scope: the file cites %s, which the references of the thesis do not list (%s of them in "
              "the rows drawn); the figure's lines cite none of them"
              % (", ".join(every), ", ".join(i for i in every if i in lacked) or "none"))


# Version 5's figure of page 13, which counted on 36 companies (the 24 in scope with a card, the
# 28th and the annex's 11). Version 6's page counts on the 27 in scope and names another file, so
# this one is no longer drawn; its PNG and SVG of version 5 stay under figures/.


def investors_multi(name, headline):
    cols = ["investor", "companies", "of_them_by_a_round_page", "of_them_by_its_own_list", "which_companies",
            "kind_of_money", "sources", "two_or_more_in_the_first_tier", "companies_with_the_reported_tier",
            "added_by_report", "reported_sources", "oil_and_gas_name", "public_funder"]
    rows, _ = read(name, cols)
    nabors = one(rows, "investor", "Nabors Industries")
    first = [r for r in rows if r["two_or_more_in_the_first_tier"] == "yes"]
    later = [r for r in rows if r["two_or_more_in_the_first_tier"] != "yes"]
    check(int(num(nabors, "companies")) == 4 and len(first) == 12 and nabors["oil_and_gas_name"] == "yes"
          and nabors["kind_of_money"].startswith("a drilling contractor"), "12 names; Nabors Industries in four")
    # A public funder is told apart from an investor by the file's own flag (public_funder,
    # since the editor's mend).
    check(all(r["public_funder"] in ("yes", "no") for r in rows), "public_funder is yes or no in every row")

    def public(r):
        return r["public_funder"] == "yes"

    funders = [r for r in first if public(r)]
    check(len(funders) == 2 and not any(public(r) for r in later), "two public funders among the 12")
    private = [r for r in first if not public(r)]
    xmax = max(int(num(r, "companies_with_the_reported_tier")) for r in private + later) + 0.6
    bars = [{"header": "Investors in two or more companies in the first tier: %d of the headline's %d names"
                       % (len(private), len(first))}]
    for r in private + funders + later:
        if r is funders[0]:
            bars.append({"header": "Public funders among the %d: %s" % (len(first), " and ".join(
                [k["kind_of_money"].split(" for ")[0] for k in funders]))})
        if later and r is later[0]:
            bars.append({"header": "In two or more only with the reported tier: %d names" % len(later)})
        n = int(num(r, "companies"))
        rep = int(num(r, "companies_with_the_reported_tier"))
        hot = r is nabors
        sub = wrapc(r["which_companies"].replace(";", ","), 60) if n <= 4 else ["%d companies, each in the file" % n]
        if r["added_by_report"].strip():
            sub += wrapc("reported: also %s [%s]" % (r["added_by_report"].replace(";", ","), r["reported_sources"]), 60)
        oil = r["oil_and_gas_name"] == "yes"
        row = {"label": [r["investor"] + (", an oil and gas name" if oil else "")], "sub": sub, "oil": oil}
        if public(r):  # one mark for public money; a count off the investors' scale is broken and written
            if n > 4:
                row["sub"] = wrapc("%d companies, each in the file: %d named on a round's own page, %d on its own "
                                   "list or in a company's filing" % (n, num(r, "of_them_by_a_round_page"),
                                                                     num(r, "of_them_by_its_own_list")), 60)
            row.update(segs=[(min(n, xmax), "blue")], broken=n > xmax, text_color=BLUE, text=str(n))
        else:
            row.update(segs=[(num(r, "of_them_by_a_round_page"), "card" if hot else "grey"),
                             (num(r, "of_them_by_its_own_list"), "lgrey"), (max(rep - n, 0), "reported")],
                       text=str(n) + (", %d reported" % rep if rep > n else ""), text_color=CARD if hot else INK)
        bars.append(row)
    F = Fig(name, headline,
            "Companies with a card (36 on this page alone: the 24 in scope, the 28th, which is known by report only, "
            "and the annex's 11) in which each investor or "
            "funder is named, count. Public funders stand apart from "
            "the investors; a bar that is broken runs off the investors' scale and its count is written",
            source(", ".join(ids([r["sources"] for r in rows] + [r["reported_sources"] for r in rows])), name),
            rows_height(bars),
            key=[("card", "the drilling contractor of the headline"), ("grey", "an investor, first tier: named on a round's own page"),
                 ("lgrey", "an investor, first tier: on its own portfolio page"),
                 ("reported", "added by what named papers reported"), ("blue", "a public funder, first tier"),
                 ("diam:ink", "an oil and gas name")])
    ax = F.axes(left=5.1, right=1.2)
    draw_hbars(F, ax, bars, xmax)
    for r, yc in centers(bars, F.body):
        if r["oil"]:
            ax.plot([-0.026 * xmax], [yc], marker="D", markersize=7, color=INK, clip_on=False, zorder=5)
    F.save()


# ---------------------------------------------------------------- page 10

@figure(19, "firstcheck_table",
        "The seed list: 17 companies at or before a Series A, least money first, USD 141.1 million of private "
        "money among 7 of them")
def firstcheck_table(name, headline):
    cols = ["order", "company", "core_or_edge", "block", "last_round_sum", "private_money_usd_million",
            "private_money_with_the_reported_tier_usd_million", "public_awards_usd_million", "reported_source",
            "edge_kind", "public_awards_note_v7"]
    rows, comments = read(name, cols)
    firsts = [num(r, "private_money_usd_million") for r in rows]
    check(len(rows) == 17 and round(sum(firsts), 1) == 141.1 and sum(1 for v in firsts if v > 0) == 7,
          "17 companies, 141.1 among 7")
    # Version 5: every company of the list is in scope; one the file calls edge is in scope and
    # not proven (edge_kind), and none is of the annex.
    check(all(r["edge_kind"] == "in scope, not proven" for r in rows if r["core_or_edge"] == "edge")
          and all(r["core_or_edge"] in ("core", "edge") for r in rows), "an edge row of the list is in scope, not proven")
    # Version 6: the page's table is one list, least money first, and has no blocks (the file keeps
    # its block column, which is no longer read). The order is the file's: least first-tier private money first.
    group = sorted(rows, key=lambda r: num(r, "order"))
    both = [num(r, "private_money_usd_million") for r in group]  # after the mend: the first tier, as the headline
    check([int(num(r, "order")) for r in group] == list(range(1, len(rows) + 1)) and both == sorted(both),
          "the list runs from 1 to 17, least money first")
    bars, marks = [], {}
    bars.append({"header": "The %d companies in the page's order, least money first: USD %s million in the first "
                           "tier among %d" % (len(group), money(sum(firsts)), sum(1 for v in firsts if v > 0))})
    for r in group:
        first = num(r, "private_money_usd_million")
        rep = num(r, "private_money_with_the_reported_tier_usd_million")
        aw = num(r, "public_awards_usd_million", blank_ok=True)
        # Version 7: a blank award is a sum on a page our reader may not open; the file's note says so,
        # and the figure draws no bar for it and marks it as not readable by us.
        shut = aw is None
        check(shut == r["public_awards_note_v7"].strip().startswith("not readable by us"),
              "a blank award is one the file's note calls not readable by us")
        aw = aw or 0.0
        text = [money(first) if first else "0"]
        if rep > first:
            text.append("%s reported [%s]" % (money(rep), r["reported_source"]))
        if aw:
            text.append("awards %s" % money(aw))
        if shut:
            text.append("award: sum not readable by us")
        row = {"label": [r["company"] + (" (n)" if r["core_or_edge"] == "edge" else "")],
               "segs": [(first, "card"), (max(rep - first, 0), "reported")], "under": (aw, "blue"),
               "text": "; ".join(text), "text_color": INK if first else CAP}
        bars.append(row)
        marks[id(row)] = (not r["last_round_sum"].startswith("none"), first > 0,
                          bool(r["reported_source"].strip()), "shut" if shut else aw > 0)
    heads = [["round on", "an open", "page"], ["sum in", "USD"], ["round a", "paper", "reported"],
             ["public", "award"]]
    top = 0.72
    F = Fig(name, headline,
            "What a page gives for each company, and its money in USD million, all years; least money first, by the "
            "first-tier private money, as the page lists them. (n) is a company in scope and not proven",
            source("the cards on page %d and the papers %s"
                   % (page_of("The companies:"), ", ".join(ids(r["reported_source"] for r in rows))), name),
            rows_height(bars) + top,
            key=[("card", "private money, first tier: a sum on the round's own page or a filing"),
                 ("reported", "reported tier: what a named paper reported"),
                 ("blue", "public awards, which are not private money and not added to it"),
                 ("sq:ink", "on a page read"), ("osq:ink", "by a named paper only"), ("dot:lgrey", "not on a page read"),
                 ("xsq:grey", "an award whose sum is not readable by us")])
    ax = F.axes(left=5.5, right=2.25)
    ax.set_ylim(0, F.body)
    draw_hbars(F, ax, bars, max(num(r, "private_money_with_the_reported_tier_usd_million") for r in rows), top=top)
    tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
    xcol = [2.95, 3.6, 4.25, 4.9]
    for x, words_ in zip(xcol, heads):
        for k, ln in enumerate(words_):
            ax.text(x / W, F.body - 0.12 - 0.19 * (k + 3 - len(words_)), ln, transform=tr, ha="center", va="center",
                    fontsize=SMALL, color=CAP, clip_on=False)
    for r, yc in centers(bars, F.body - top):
        for j, (x, yes) in enumerate(zip(xcol, marks[id(r)])):
            if yes == "shut":  # an award whose sum is on a page not readable by us
                ax.plot([x / W], [yc], transform=tr, marker="s", markersize=8, color=GREY, markerfacecolor="white",
                        markeredgewidth=1.1, clip_on=False)
                ax.plot([x / W], [yc], transform=tr, marker="x", markersize=4.5, color=GREY, markeredgewidth=1.1,
                        clip_on=False)
            elif not yes:
                ax.plot([x / W], [yc], transform=tr, marker="o", markersize=3.2, color=LGREY, clip_on=False)
            elif j == 2:  # the reported tier keeps its form: outlined
                ax.plot([x / W], [yc], transform=tr, marker="s", markersize=7.5, color=INK, markerfacecolor="white",
                        markeredgewidth=1.3, clip_on=False)
            else:
                ax.plot([x / W], [yc], transform=tr, marker="s", markersize=8, color=BLUE if j == 3 else INK,
                        clip_on=False)
    F.save()


# ---------------------------------------------------------------- page 11

@figure(12, "impair_dated",
        "What could impair it, dated: 14 earthquakes of magnitude 2.5 or more near Milford in three months, three "
        "contract deadlines, and a loan that has not closed")
def impair_dated(name, headline):
    rows, comments = read(name, ["day", "what", "figure", "source", "tier", "kind"])
    D = datetime.date.fromisoformat
    span = [r for r in rows if r["kind"] == "count"]
    quakes = [r for r in rows if r["kind"].startswith("event of magnitude")]  # since the mend, each of the 14
    big = [r for r in quakes if r["kind"] == "event of magnitude 3.0 or more"]
    paper = [r for r in rows if r["kind"] == "paper"]
    dead = sorted((r for r in rows if r["kind"] in ("deadline", "loan", "maturity of a loan")),
                  key=lambda r: r["day"])
    matur = [r for r in dead if r["kind"] == "maturity of a loan"]  # version 6: two debts a filing dates
    check(len(span) == 1 and int(num(span[0], "figure")) == len(quakes) == 14 and len(big) == 3
          and all((num(r, "figure") >= 3.0) == (r in big) and num(r, "figure") >= 2.5 for r in quakes)
          and len(paper) == 1 and paper[0]["tier"] == "reported"
          and sum(1 for r in dead if r["kind"] == "deadline") == 3 and sum(1 for r in dead if r["kind"] == "loan") == 1
          and "has not closed" in one(rows, "kind", "loan")["what"]
          and len(matur) == 2 and all(r["what"].startswith("maturity of") for r in matur)
          and len(span) + len(quakes) + len(paper) + len(dead) == len(rows)
          and any("names no cause" in c for c in comments),
          "14 events each by day, three of 3.0 or more, one paper, three deadlines, one date of a loan that has not "
          "closed, two maturities, no cause named")
    try:
        s0, s1 = [D(x.strip()) for x in span[0]["day"].split(" to ")]
        qd = [D(r["day"].strip()) for r in quakes]
        pd_ = D(paper[0]["day"].strip())
        dd = [D(r["day"].strip()) for r in dead]
    except ValueError:
        fail("impair_dated: a day that is not a date")
    d0, dw = datetime.date(2026, 9, 1), datetime.date(2026, 12, 24)  # the catalogue query's span [S399], and the day of writing
    far = sorted(d for d in dd if (d - dw).days > 31)  # days far beyond the line: set after a break, not to scale
    check(len(far) <= 4 and all(d >= d0 for d in dd + qd + [pd_, s0]) and min(qd) == s0 and max(qd) == s1,
          "the days stand on or after 1 September 2026, and the events run from the first day of the span to its last")
    full = W - 2 * M
    xa, per = 2.45, 4.75 / (dw - d0).days
    xfar = ({1: [8.62], 2: [8.15, 8.9]}.get(len(far))
            or [8.0 + 1.15 * k / (len(far) - 1) for k in range(len(far))])  # version 6: four days after the break

    def xof(d):
        return xfar[far.index(d)] if d in far else xa + per * (d - d0).days

    pitch = 0.72
    body = 4.91 + pitch * (len(dead) - 1)
    F = Fig(name, headline,
            "By day, 1 September to 24 December 2026: each earthquake of magnitude 2.5 or more in the public catalogue "
            "within 30 km of a point near Milford, Utah, by its magnitude, the three of 3.0 or more marked; what a "
            "paper reported; the deadlines of the leader's contracts, the one date of its federal loan and the "
            "maturities of two of its debts. The "
            "catalogue names no cause for any event, and none is drawn",
            source(", ".join(ids(r["source"] for r in rows)), name), body,
            key=[("circ:card", "an event of magnitude 3.0 or more, on its day"),
                 ("circ:grey", "an event of magnitude 2.5 to 2.99, on its day"),
                 ("odiam:grey", "what a paper reported (reported)"), ("sq:ink", "a deadline of a contract"),
                 ("osq:ink", "the loan's one date: a commitment, not closed"),
                 ("tri:ink", "the maturity of a debt")])
    ax = F.axes()
    ax.set_xlim(0, full)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    yT = body - 0.5
    y25, h1 = yT - 2.3, 2.05

    def yof(m):
        return y25 + h1 * (m - 2.5) / 0.85

    yP = y25 - 0.62
    yD = [yP - 0.85 - pitch * k for k in range(len(dead))]
    ybot = yD[-1] - 0.48
    # the months, and the day of writing
    month = d0
    ax.plot([xa, xof(datetime.date(2027, 1, 1))], [yT + 0.08, yT + 0.08], color=INK, lw=0.8, zorder=1)
    while month <= datetime.date(2027, 1, 1):  # a tick a month: no rule runs down through the lanes
        x = xof(month)
        ax.plot([x, x], [yT + 0.02, yT + 0.08], color=INK, lw=0.8, zorder=1)
        last = month.year == 2027
        ax.text(x - 0.04 if last else x + 0.04, yT + 0.25,
                month.strftime("%b %Y") if month.month in (9, 1) else month.strftime("%b"),
                ha="right" if last else "left", fontsize=SMALL, color=CAP, va="center")
        month = datetime.date(month.year + month.month // 12, month.month % 12 + 1, 1)
    xw = xof(dw)
    ax.plot([xw, xw], [ybot, yT + 0.08], color=INK, lw=0.8, zorder=1)
    ax.text(xw - 0.06, ybot - 0.02, "24 Dec 2026, the day of writing", ha="right", va="bottom", fontsize=SMALL, color=CAP)
    if far:
        ax.text(xof(datetime.date(2027, 1, 1)) + 0.16, yT + 0.25, "/ /", ha="center", va="center",
                fontsize=SMALL, color=CAP)
        for d in far:
            xf = xof(d)
            ax.plot([xf, xf], [yT + 0.02, yT + 0.08], color=INK, lw=0.8, zorder=1)
            if len(far) > 2:  # four days stand close after the break: the month over the year
                ax.text(xf, yT + 0.37, d.strftime("%b"), ha="center", fontsize=SMALL, color=CAP, va="center")
                ax.text(xf, yT + 0.19, str(d.year), ha="center", fontsize=SMALL, color=CAP, va="center")
            else:
                ax.text(xf, yT + 0.25, "%s %d" % (d.strftime("%b"), d.year), ha="center", fontsize=SMALL,
                        color=CAP, va="center")
        ax.text(sum(xfar) / len(xfar), ybot - 0.02, "after the break: not to scale", ha="center", va="bottom",
                fontsize=SMALL, color=CAP)

    def lane(y, title, small):
        k = 0
        for ln in wrapc(title, 24):
            ax.text(0, y - 0.215 * k, ln, fontsize=TEXT, fontweight="bold", va="center")
            k += 1
        for ln in small:
            ax.text(0, y - 0.215 * k - 0.02, ln, fontsize=SMALL, color=CAP, va="center")
            k += 1

    # the catalogue: each of the 14 on its day at its magnitude; the three of 3.0 or more marked and named
    lane(yT - 0.12, "Earthquakes in the public catalogue",
         ["magnitude, by day [%s]" % span[0]["source"], "%d events of 2.5 or more," % len(quakes),
          "%d %s to %d %s" % (s0.day, s0.strftime("%b"), s1.day, s1.strftime("%b"))])
    for m in (2.5, 3.0):
        ax.plot([xa, xw], [yof(m), yof(m)], color=INK if m == 2.5 else LGREY, lw=0.8, zorder=1)
        ax.text(xa - 0.1, yof(m), "magnitude %.1f" % m, ha="right", va="center", fontsize=SMALL, color=CAP)
    order = [i for i in sorted(range(len(quakes)), key=lambda i: qd[i]) if quakes[i] in big]
    for i in range(len(quakes)):
        if quakes[i] not in big:
            ax.plot([xof(qd[i])], [yof(num(quakes[i], "figure"))], marker="o", markersize=6.5, color=GREY,
                    markeredgecolor="white", markeredgewidth=0.6, zorder=3, clip_on=False)
    for n, i in enumerate(order):
        x, y = xof(qd[i]), yof(num(quakes[i], "figure"))
        ax.plot([x], [y], marker="o", markersize=9, color=CARD, zorder=4)
        ha, dx = ("center", 0.0) if n in (0, len(order) - 1) else ("right", 0.08)
        ax.text(x + dx, y + 0.21, "%s on %d %s" % (quakes[i]["figure"], qd[i].day, qd[i].strftime("%b")), ha=ha,
                va="center", fontsize=TEXT, color=CARD, fontweight="bold")
    # what a paper reported: outlined, and marked reported
    lane(yP + 0.1, "A paper reported", ["(reported) [%s]" % paper[0]["source"]])
    xp = xof(pd_)
    ax.plot([xp], [yP], marker="D", markersize=8, color=GREY, markerfacecolor="white", markeredgewidth=1.3, zorder=3)
    words = wrapc("%d %s: %s (reported)" % (pd_.day, pd_.strftime("%b"), paper[0]["what"]), 46)
    for k, ln in enumerate(words):
        ax.text(xp - 0.16, yP + 0.1075 * (len(words) - 1) - 0.215 * k, ln, ha="right", va="center", fontsize=SMALL,
                color=CAP)
    # the deadlines, one row each
    lane(yD[0] + 0.1, "Deadlines of the contracts, the loan's one date and two debts' maturities",
         ["[%s]" % ", ".join(ids(r["source"] for r in dead))])
    for r, d, y in zip(dead, dd, yD):
        x = xof(d)
        ax.plot([xa, x], [y, y], color=RULE, lw=0.8, zorder=1)
        ax.plot([x], [y], marker="^" if r in matur else "s", markersize=9 if r in matur else 8, color=INK,
                markerfacecolor="white" if r["kind"] == "loan" else INK, markeredgewidth=1.3, zorder=3)
        right = x < xa + 2.0
        words = wrapc("%d %s %d: %s" % (d.day, d.strftime("%b"), d.year, r["what"]), 50 if right else 62)
        for k, ln in enumerate(words):  # a label left of its mark ends before the line of the day of writing
            ax.text(x + 0.16 if right else min(x, xw) - 0.16, y + 0.1075 * (len(words) - 1) - 0.215 * k, ln,
                    ha="left" if right else "right", va="center", fontsize=SMALL, color=INK,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1.0), zorder=2)
    F.save()


# Version 4's figure of its page 11. Version 5's thesis names tools_meets in its place (page 18), so
# this one is no longer drawn; its PNG and SVG of version 4 stay under figures/.
def tools_ratings(name, headline):
    cols = ["kind", "who", "item", "temperature_c", "what_the_figure_is", "source", "in_the_page_table"]
    rows, comments = read(name, cols)
    # Every row of the file is drawn; the rows that page 11's table does not print are named so.
    extra = [r for r in rows if r["in_the_page_table"] != "yes"]
    check(len(rows) - len(extra) == 11, "11 rows in the page's table")
    for r in extra:
        if r["kind"] != "benchmark":
            r["item"] += " (in the file, not in the page's table)"
    bench = [r for r in rows if r["kind"] == "benchmark"]
    wells = [r for r in rows if r["kind"] == "well"]
    std = {num(r, "temperature_c") for r in bench}
    w_lo, w_hi = min(num(r, "temperature_c") for r in wells), max(num(r, "temperature_c") for r in wells)
    check(std == {175.0} and (w_lo, w_hi) == (228.0, 238.0)
          and any("none of the startups' rows has a run in a geothermal well" in c for c in comments),
          "standard tools at 175 C, wells measured at 228 to 238 C, no startup's run in a well")
    std = std.pop()
    groups = [("incumbent", "Incumbents"),
              ("federal ask", "The federal test site: what it asked makers for"),
              ("startup", "Toolmakers of this thesis: none has a run in a geothermal well on a page open to us"),
              ("well", "Wells, as measured")]
    known = {k for k, _ in groups} | {"benchmark"}
    check(all(r["kind"] in known for r in rows), "the five kinds of row")
    band = 0.80  # the strip at the top: the standard's line named, and the scale
    laid, body = [], band
    for kind, title in groups:
        group = [r for r in rows if r["kind"] == kind]
        if not group:
            continue
        laid.append((title, None, None, None))
        body += 0.46
        for r in group:
            who, item = wrapc(r["who"], 46), wrapc(r["item"], 52)
            h = 0.30 + 0.215 * (len(who) - 1 + len(item)) + 0.12
            laid.append((None, r, who, item))
            body += h
    body += 0.1
    F = Fig(name, headline,
            "Temperature in degrees Celsius. A rating is drawn as a ceiling: a line from the %d C of standard tools up "
            "to the figure its maker states, with a cap at that upper end. A well is a dot at the temperature measured "
            "in it" % std,
            source(", ".join(ids(r["source"] for r in rows)), name), body,
            key=[("circ:card", "measured in a well"), ("cap:ink", "a ceiling a maker states, or the test site asked for"),
                 ("aim:ink", "a design aim, not yet a rating"),
                 ("band", "the wells measured, %d to %d C" % (w_lo, w_hi))])
    ax = F.axes(left=4.45, right=0.3)
    x0, x1 = 150, 710
    ax.set_xlim(x0, x1)
    ax.set_ylim(0, body)
    ax.set_yticks([])
    ax.set_xticks([])
    tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
    ax.add_patch(Rectangle((w_lo, 0.05), w_hi - w_lo, body - band + 0.09, zorder=0, **style("band")))
    for t in (300, 400, 500, 600):
        ax.plot([t, t], [0.05, body - band + 0.14], color=RULE, lw=0.8, zorder=1)
        ax.text(t, body - band + 0.28, "%d C" % t, ha="center", va="center", fontsize=SMALL, color=CAP)
    ax.plot([std, std], [0.05, body - 0.26], color=INK, lw=1.2, zorder=2)
    ax.text(std + 5, body - 0.14, "%d C: %s" % (std, bench[0]["what_the_figure_is"]), ha="left", va="center",
            fontsize=TEXT, color=INK)
    ax.text(M / W, body - 0.14, "Standard tools", transform=tr, va="center", fontsize=TEXT, fontweight="bold",
            clip_on=False)
    for k, ln in enumerate(wrapc("; ".join(r["who"] for r in bench), 52)):
        ax.text(M / W, body - 0.37 - 0.215 * k, ln, transform=tr, va="center", fontsize=SMALL, color=CAP,
                clip_on=False)
    y = body - band
    for title, r, who, item in laid:
        if title:
            ax.text(M / W, y - 0.26, title, transform=tr, va="center", fontsize=TEXT, fontweight="bold",
                    clip_on=False, bbox=dict(facecolor="white", edgecolor="none", pad=2.0), zorder=5)
            y -= 0.46
            continue
        yc = y - 0.17
        k = 0
        for ln in who:
            ax.text(M / W, yc - 0.215 * k, ln, transform=tr, va="center", fontsize=TEXT, clip_on=False)
            k += 1
        for ln in item:
            ax.text(M / W, yc - 0.215 * k - 0.02, ln, transform=tr, va="center", fontsize=SMALL, color=CAP,
                    clip_on=False)
            k += 1
        t = num(r, "temperature_c", blank_ok=True)
        white = dict(facecolor="white", edgecolor="none", pad=1.2)
        if t is None:  # the page gives no temperature: the row says so in the file's own words
            ax.text(std + 6, yc, r["what_the_figure_is"], va="center", fontsize=SMALL, color=CAP, bbox=white, zorder=4)
        elif r["kind"] == "well":
            ax.plot([t], [yc], marker="o", markersize=9, color=CARD, zorder=4)
            ax.annotate("%d C, %s" % (t, r["what_the_figure_is"]), (t, yc), xytext=(9, 0), textcoords="offset points",
                        va="center", fontsize=TEXT, color=CARD, bbox=white, zorder=3)
        else:
            aim = r["what_the_figure_is"].startswith("a design aim")
            ax.plot([std, t], [yc, yc], color=INK, lw=1.5, zorder=3, linestyle=(0, (3, 2)) if aim else "-",
                    solid_capstyle="butt")
            ax.plot([t, t], [yc - 0.085, yc + 0.085], color=INK, lw=1.5 if aim else 3.2, zorder=4,
                    solid_capstyle="butt")
            said = "aim: %d C" % t if aim else ("asked for: up to %d C" % t if r["kind"] == "federal ask"
                                                else "up to %d C" % t)
            ax.annotate(said, (t, yc), xytext=(7, 0), textcoords="offset points", va="center", fontsize=TEXT,
                        color=INK, bbox=white, zorder=3)
        y -= 0.30 + 0.215 * (len(who) - 1 + len(item)) + 0.12
    F.save()


# Version 3's figure of page 11. Version 4's thesis names tools_ratings in its place, so this one
# is no longer drawn; its PNG and SVG of version 3 stay under figures/.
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

@figure(16, "origins_place",
        "Where the companies come from: 5 of the 24 in scope with a card give a Texas address, and oil and gas is "
        "the earlier trade of 5 of the 11 whose origin a page gives")
def origins_place(name, headline):
    rows, _ = read(name, ["company", "place_group", "origin_group", "source_of_origin", "status_v5"])
    # Version 5 counts the companies in scope with a card. Since the mend the file marks each
    # company's status (status_v5), so the figure reads this one file.
    if ORIGINS_STATUS:  # off since the mend; on, it checks the file's status against map_segments.csv
        segs, _ = read("map_segments", ["company", "status_v5"])
        theirs = {r["company"]: r["status_v5"] for r in segs}
        check(all(theirs.get(r["company"]) == r["status_v5"] for r in rows), "the status of each company is the "
              "same in origins_place.csv as in map_segments.csv")
    rows = [r for r in rows if r["status_v5"] in ("core", "in scope, not proven")]
    last = ["one company in the state", "outside the US", "two countries", "not given"]
    places, trades, with_origin = {}, {}, 0
    for r in rows:
        places[r["place_group"]] = places.get(r["place_group"], 0) + 1
        groups = [g.strip() for g in r["origin_group"].split(";") if g.strip()]
        with_origin += 0 if groups == ["not given"] else 1
        for g in groups:  # a company that came out of two things stands in both rows, as in the page's table
            trades[g] = trades.get(g, 0) + 1
    none = trades.pop("not given", 0)
    states = {k: v for k, v in places.items() if k not in last}
    check(len(rows) == 24 and max(states, key=states.get) == "Texas" and states["Texas"] == 5 and with_origin == 11
          and max(trades, key=trades.get) == "oil and gas" and trades["oil and gas"] == 5
          and none == len(rows) - with_origin, "5 of 24 in Texas; oil and gas 5 of the 11 with an origin")
    left = [{"header": "Head office, the %d in scope with a card" % len(rows)}]
    for k, v in sorted(states.items(), key=lambda kv: -kv[1]):
        left.append({"label": [k], "segs": [(v, "card" if k == "Texas" else "grey")], "text": str(v)})
    words = {"one company in the state": "another state, one company each", "outside the US": "outside the United States",
             "not given": "no page says"}
    for k in last:
        if k in places:
            left.append({"label": [words.get(k, k)], "segs": [(places[k], "lgrey")], "text": str(places[k]),
                         "text_color": CAP})
    right = [{"header": "Earlier trade, the %d whose origin a page gives" % with_origin}]
    for k, v in sorted(trades.items(), key=lambda kv: (kv[0] == "other", -kv[1])):
        right.append({"label": [k], "segs": [(v, "card" if k == "oil and gas" else "grey")], "text": str(v)})
    right.append({"label": ["no page says"], "segs": [(none, "lgrey")], "text": str(none), "text_color": CAP})
    body = max(rows_height(left), rows_height(right))
    F = Fig(name, headline,
            "The %d companies in scope with a card, count, by the place group and the origin group of the file; a "
            "company that came out of two things stands in both rows of the right-hand chart, so its rows add to one "
            "more than the %d" % (len(rows), with_origin),
            source(", ".join(ids(r["source_of_origin"] for r in rows))
                   + " and the cards on page %d" % page_of("The companies:"), name), body,
            key=[("card", "the two counts of the headline"), ("grey", "another state or trade"),
                 ("lgrey", "not one state, or no page says")])
    draw_hbars(F, F.axes(left=3.05, right=5.05), left, 14.0)
    draw_hbars(F, F.axes(left=7.3, right=0.8), right, 14.0, label_in=5.45)
    F.save()


# ---------------------------------------------------------------- page 16

@figure(17, "fleet_operators",
        "The incumbents' fleet: four operators hold 70.4% of the 2,713.9 MW in 164 units")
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
            rows_height(bars, pitch=0.31),
            key=[("card", "the four largest operator names"), ("grey", "the other %d" % (len(rows) - 4))])
    draw_hbars(F, F.axes(left=3.55, right=2.6), bars, num(rows[0], "net_summer_mw"), bar_h=0.19, pitch=0.31)
    F.save()


# ---------------------------------------------------------------- page 9

# The page's headline ends on a new gas plant at USD 1,032 to 1,086 per kW and USD 2,316 by one
# cooperative's budget. After the mend the page's file holds them in two rows marked as no
# sale: they are drawn last, in blue, a group of their own.
# A sale is one day and one price. Version 6: the file's five rows of sales are three sales of
# geothermal plant on four bases (Coso stands on two) and, apart, one mixed portfolio, which is
# in no range (what_the_price_buys_v6 says which).
@figure(10, "plant_sales",
        "Comparables in and outside the niche: operating geothermal plant sold or agreed at USD 2,519 to 4,435 "
        "per kW, and the listed incumbent at USD 5.84 million a megawatt")
def plant_sales(name, headline):
    cols = ["sale", "when", "status", "price_usd_million", "mw", "usd_per_kw", "price_over_ebitda",
            "basis_of_the_mw", "note", "source", "kind_of_row", "what_the_price_buys_v6",
            "geothermal_megawatts_alone_v6"]
    rows, _ = read(name, cols)
    every = [r for r in rows if r["kind_of_row"] == "a sale"]
    apart = [r for r in every if "a mixed portfolio" in r["what_the_price_buys_v6"]]
    sales = sorted([r for r in every if r not in apart], key=lambda r: -num(r, "usd_per_kw"))
    listed = [r for r in rows if r["kind_of_row"].startswith("a listed company")]  # a business: not a sale
    gas = [r for r in rows if r["kind_of_row"].startswith("not a sale: what other plant costs")]
    ends = [[float(x) for x in r["usd_per_kw"].split(" to ")] for r in gas]
    lo, hi = num(sales[-1], "usd_per_kw"), num(sales[0], "usd_per_kw")
    ormat = one(listed, "sale", "Ormat Technologies, the listed incumbent")
    deals = set((r["when"], r["price_usd_million"]) for r in sales)
    opened = set((r["when"], r["price_usd_million"]) for r in sales if r["status"].startswith("not closed"))
    check(len(sales) == 4 and len(deals) == 3 and len(opened) == 2 and len(apart) == 1
          and apart[0]["geothermal_megawatts_alone_v6"].startswith("no")
          and all(r["status"].startswith(("not closed", "closed")) for r in every)
          and all(r["geothermal_megawatts_alone_v6"].startswith(("yes", "no")) for r in every)
          and (lo, hi) == (2519.0, 4435.0) and len(listed) == 2 and ends == [[1032.0, 1086.0], [2316.0]]
          and len(every) + len(listed) + len(gas) == len(rows)
          and all("not a sale" in r["kind_of_row"] for r in listed)
          and round(num(ormat, "usd_per_kw") / 1000, 2) == 5.84 and num(ormat, "price_over_ebitda") == 12.3,
          "three sales on four bases, two of them not closed, 2,519 to 4,435; one mixed portfolio apart; the "
          "incumbent's business at 5.84 million a megawatt and 12.3 times")

    def row(r, kind, word):
        v = num(r, "usd_per_kw")
        times = num(r, "price_over_ebitda", blank_ok=True)
        last = ("%s over EBITDA: %s times" % (word, r["price_over_ebitda"]) if times is not None
                else "%s over EBITDA: no page says" % word)
        if word == "value":
            last = "USD %.2f million a megawatt; %s" % (v / 1000, last)
        said = "%s%s; USD %s million over %s MW: %s. %s" % (
            r["when"], ", " + r["status"] if r["status"].startswith("not closed") else "",
            "{:,.1f}".format(num(r, "price_usd_million")), "{:,.1f}".format(num(r, "mw")), r["basis_of_the_mw"],
            last[0].upper() + last[1:])
        alone = r["geothermal_megawatts_alone_v6"]
        if alone.startswith("no: "):  # what else the price buys: the file's own words
            # Version 7: said once a sale. The second basis of the same sale points to the row above.
            again = (r["when"], r["price_usd_million"], alone) in told
            told.add((r["when"], r["price_usd_million"], alone))
            if again:  # the same sale on its second basis: the megawatts and their basis, the rest above
                said = ("USD %s million over %s MW: %s. The day, the price over EBITDA and what else the price "
                        "buys: as the row above" % ("{:,.1f}".format(num(r, "price_usd_million")),
                                                    "{:,.1f}".format(num(r, "mw")), r["basis_of_the_mw"]))
            else:
                said += ". Not a price for the geothermal megawatts alone: " + alone[4:]
        return {"label": wrapc(r["sale"], 74), "sub": fit(said), "segs": [(v, kind)],
                "text": "{:,.0f}".format(v)}

    told = set()
    probe = plt.figure(figsize=(W, 2), dpi=DPI)

    def fit(text):
        """Second lines as wide as the room before the bars allows, measured and not counted in letters."""
        return wrap_px(probe, text, 7.35 - M - 0.22, dict(fontsize=SMALL))


    bars = [{"header": "The three sales on four bases: the price over the megawatts its row names"}]
    bars += [row(r, "card" if num(r, "usd_per_kw") in (lo, hi) else "grey", "price") for r in sales]
    bars += [{"header": "Apart, a mixed portfolio and in no range"}]
    bars += [row(r, "lgrey", "price") for r in apart]
    bars += [{"header": "Not sales: a listed company's whole business (shares plus debt less cash) over its megawatts"}]
    bars += [row(r, "hatch", "value") for r in listed]
    bars += [{"header": "Not sales and not geothermal: what a new gas plant costs to build, by two sources"}]
    for r, e in zip(gas, ends):
        said = "%s; %s. %s" % (r["when"], r["status"], r["note"][0].upper() + r["note"][1:])
        bars.append({"label": wrapc(r["sale"].split(":")[0], 74), "sub": fit(said),
                     "segs": [(e[0], "blue")] + ([(e[1] - e[0], "band")] if len(e) == 2 else []),
                     "text": " to ".join("{:,.0f}".format(v) for v in e), "text_color": BLUE})
    plt.close(probe)
    # Version 7: closer rows and a key of two lines, so that the proof stands on one page (2,000 pixels).
    F = Fig(name, headline,
            "USD per kW, each on the basis its row names, 2024 to 2026: read the basis before comparing two rows. "
            "Every sale has Ormat Technologies as buyer. The hatched rows are worked out in the thesis and are no "
            "one's stated price; the blue rows are what a new gas plant costs to build",
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars, pitch=0.28, head=0.42),
            key=[("card", "the lowest and the highest of the four bases"), ("grey", "the two between"),
                 ("lgrey", "apart: sold with solar, in no range"),
                 ("hatch", "not a sale: a listed company's business"),
                 ("blue", "not a sale, not geothermal: a new gas plant's cost to build")])
    draw_hbars(F, F.axes(left=7.35, right=0.75), bars, max(num(r, "usd_per_kw") for r in every + listed),
               pitch=0.28, head=0.42)
    F.save()


# ---------------------------------------------------------------- page 10

@figure(11, "contracts_buyers",
        "Buyers and terms: Google's 396 MW are 37.6% of the megawatts under contract, and 100 MW more are "
        "planned, by their buyer")
def contracts_buyers(name, headline):
    rows, _ = read(name, ["seller", "buyer", "mw", "what_it_is", "where_it_stands", "source", "in_niche_sum"])
    inn = [r for r in rows if r["in_niche_sum"] == "yes"]
    total = sum(num(r, "mw") for r in inn)
    google = sum(num(r, "mw") for r in inn if r["buyer"] == "Google")
    # After the second mend: the file holds no contract known from a paper only (the one such row
    # is out of it, its page not readable by us), and the figure draws none: a row whose sources
    # hold an R id stops the run.
    press = [r for r in rows if any(i.startswith("R") for i in ids([r["source"]]))]
    rest = [r for r in rows if r not in inn]
    # After the third reading: megawatts a buyer says it is working to add, planned, for which no
    # page read states a contract, are in the headline's wider sum and not under contract. The
    # file's own words mark the row: it stands apart, in a lighter grey, and is labelled planned.
    planned = [r for r in inn if "no page read states a contract" in r["what_it_is"]]
    signed = [r for r in inn if r not in planned]
    under = sum(num(r, "mw") for r in signed)
    check((total, google, under) == (1154.0, 396.0, 1054.0) and not press and len(planned) == 1
          and all("planned" in r["what_it_is"] for r in planned) and "%.1f" % (100.0 * google / under) == "37.6"
          and sum(num(r, "mw") for r in planned) == 100.0,
          "396 MW are 37.6% of the 1,054 under contract, and 100 planned; no row known from a paper only")
    bars = [{"header": "Under contract to named buyers: %s MW" % "{:,.0f}".format(under)}]
    for r in signed + planned + rest:
        v = num(r, "mw", blank_ok=True)
        yes = r in signed
        kind = ("card" if r["buyer"] == "Google" else "grey") if yes else "lgrey" if r in planned else "hatch"
        text = "%d MW" % v if v else "megawatts: no page says"
        if r in planned:
            text = "%d MW, planned" % v
            bars.append({"header": "Apart: planned, by the buyer's own page; no page read states a contract. "
                                   "With them the page's table sums to %s MW" % "{:,.0f}".format(total)})
        if rest and r is rest[0]:
            bars.append({"header": "Shown and not added"})
        bars.append({"label": wrapc("%s to %s" % (r["seller"], r["buyer"]), 60), "sub": wrapc(r["what_it_is"], 72),
                     "segs": [(v, kind)] if v else [], "text": text, "text_color": INK if yes else CAP})
    F = Fig(name, headline,
            "Megawatts of each contract, agreement or option between a company of the thesis and a named buyer, "
            "as its page gives them, to December 2026. Google's %d MW are %.1f%% of the %s MW under contract; the %d MW "
            "that one buyer says it is working to add are planned, drawn apart and in no sum of megawatts under contract"
            % (google, 100.0 * google / under, "{:,.0f}".format(under), sum(num(r, "mw") for r in planned)),
            source(", ".join(ids(r["source"] for r in rows)), name), rows_height(bars),
            key=[("card", "Google, under contract"), ("grey", "other buyers, under contract"),
                 ("lgrey", "planned, by the buyer's own page: not a contract"),
                 ("hatch", "shown and not added: an agreement to develop, a partnership, an offer, a memorandum")])
    draw_hbars(F, F.axes(left=5.4, right=1.0), bars, max(num(r, "mw", True) or 0 for r in rows))
    F.save()


# Version 4's figure of its page 17. Version 5's thesis names unit_financing on that page (now page
# 8), so this one is no longer drawn; its PNG and SVG of version 4 stay under figures/.
def unit_model(name, headline):
    rows, comments = read(name, ["case", "years", "cost_usd_per_kw", "internal_rate_of_return_percent",
                                 "federal_loan_rate_percent", "project_loan_rate_percent"])
    fed = {num(r, "federal_loan_rate_percent") for r in rows}
    proj = {num(r, "project_loan_rate_percent") for r in rows}
    check(fed == {5.545} and proj == {6.944}, "the two loan rates, 5.545% and 6.944%, the same in every row")
    fed, proj = fed.pop(), proj.pop()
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
            "A worked illustration under stated assumptions, not a forecast. The two blue lines are rates of debt, "
            "not returns: the federal loan's rate as worked on the page (%.3f%%, solid) and the rate of Fervo's one "
            "project loan once SOFR is swapped (%.3f%%, dashed)" % (fed, proj),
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
        ax.text(-8.5, body - 0.16, "Over %d years" % yr, fontsize=TEXT, fontweight="bold", va="center")
        ax.plot([fed, fed], [0.32, body - 0.47], color=BLUE, lw=1.3, zorder=1)
        ax.plot([proj, proj], [0.32, body - 0.47], color=BLUE, lw=1.3, linestyle=(0, (3, 2)), zorder=1)
        ax.text(fed - 0.5, body - 0.39, "federal loan %.3f%%" % fed, ha="right", va="center", fontsize=SMALL, color=BLUE)
        ax.text(proj + 0.5, body - 0.39, "%.3f%% project loan" % proj, ha="left", va="center", fontsize=SMALL,
                color=BLUE)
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


# ---------------------------------------------------------------- page 21

@figure(23, "conditions_kind",
        "The conditions as numbers: a supplier's line is USD 1.1 million to USD 84.4 million a year with every "
        "well won, and the leader's business costs USD 7,713 to 9,213 a kilowatt with the cost still to be spent")
def conditions_kind(name, headline):
    # The thesis names this figure conditions_kind; the grid it draws (the page's second table)
    # is in conditions_sums.csv, the file the page's "Data:" line names and the one it is drawn from.
    data = "conditions_sums"
    cols = ["kind_of_company", "line", "wells_a_year", "price_line_or_basis", "usd_a_well_or_usd_per_kw_or_usd_million",
            "share_percent", "result", "in_the_page_table", "source"]
    every, _ = read(data, cols)
    rows = [r for r in every if r["kind_of_company"] == "supplier"]
    sizes = [(num(r, "result"), r["line"]) for r in every if r["kind_of_company"].startswith("size set beside")]
    # Version 7: the median Series B is of the 27 companies in scope, 63.5 (it was 29.2 on a wider count).
    check([v for v, _ in sizes] == [13.6, 63.5, 47.9], "the three sizes set beside the grid: 13.6, 63.5, 47.9")
    paged = {r["price_line_or_basis"] for r in rows if r["in_the_page_table"] == "yes"}
    check(len(paged) == 4, "four price lines in the page's table")
    cited = [r["source"] for r in every if r["kind_of_company"] == "supplier" or r["kind_of_company"].startswith("size")]
    rows = [r for r in rows if r["price_line_or_basis"] in paged]  # the page's four lines; a fifth is in the file only
    wells, prices, shares, val = [], [], [], {}
    for r in rows:
        w, s = num(r, "wells_a_year"), int(num(r, "share_percent"))
        p = (r["price_line_or_basis"], num(r, "usd_a_well_or_usd_per_kw_or_usd_million"))
        if (w, r["line"]) not in wells:
            wells.append((w, r["line"]))
        if p not in prices:
            prices.append(p)
        if s not in shares:
            shares.append(s)
        val[(w, p[0], s)] = num(r, "result")
    shares.sort()
    check(shares == [10, 30, 100] and len(val) == len(wells) * len(prices) * 3, "the grid of wells, prices and shares")
    lo = min((k for k in val if k[2] == 100), key=lambda k: val[k])
    hi = max((k for k in val if k[2] == 100), key=lambda k: val[k])
    check([w for w, _ in wells] == [21.0, 40.0, 105.5] and money(val[lo]) == "1.1" and money(val[hi]) == "84.4",
          "1.1 at 21 wells a year and 84.4 at 105.5, every well won")
    pitch, top, foot = 0.98, 1.0, 1.3
    body = top + pitch * len(prices) + foot
    F = Fig(name, headline,
            "A supplier's revenue, USD million a year, as a product of three numbers: wells drilled a year (across), "
            "what one well pays the line (down, the page's four lines) and the share of the wells won (inside each "
            "bar). Every count of wells but 21 and every share are assumptions; no row is a forecast. The blue lines "
            "are three sizes the page sets beside it, named under the chart. The leader's cost a kilowatt, the "
            "headline's second half, is not drawn",
            source(", ".join(ids(cited)) + " and, for the two medians, %srounds_stage.csv" % PRE, data), body,
            key=[("card", "the two ends of the headline, every well won"), ("lgrey", "every well won"),
                 ("grey", "30% of the wells won"), ("ink", "10% won")])
    left = 3.55
    pw = (W - left - M - 2 * 0.25) / 3
    xmax = val[hi] * 1.42  # room for the label after the longest bar
    tr = None
    for j, (w, line) in enumerate(wells):
        ax = F.axes(left=left + j * (pw + 0.25), right=W - (left + j * (pw + 0.25) + pw))
        ax.set_xlim(0, xmax)
        ax.set_ylim(0, body)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.text(0, body - 0.14, "%s wells a year" % ("%g" % w), fontsize=TEXT, fontweight="bold", va="center")
        for k, ln in enumerate(wrapc(line, 26)):
            ax.text(0, body - 0.37 - 0.2 * k, ln, fontsize=SMALL, color=CAP, va="center")
        ax.plot([0, 0], [foot + 0.2, body - top + 0.05], color=INK, lw=0.8, zorder=4)
        for k, (v, _) in enumerate(sizes):  # the three sizes, as reference lines in every panel, named under the chart
            drop = 0.2 * (k % 2)  # the middle figure a step lower, so the three do not touch
            ax.plot([v, v], [foot + 0.2 - drop, body - top + 0.05], color=BLUE, lw=1.0, zorder=1)
            ax.text(v, foot + 0.07 - drop, money(v), ha="center", va="center", fontsize=SMALL, color=BLUE)
        if j == 0:
            tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
            ax.text(M / W, foot - 0.46, "The three sizes set beside it (the blue lines), USD million", transform=tr,
                    va="center", fontsize=TEXT, fontweight="bold", clip_on=False)
            for k, (v, what) in enumerate(sizes):
                ax.text(M / W, foot - 0.71 - 0.225 * k, "%s: %s" % (money(v), what), transform=tr, va="center",
                        fontsize=SMALL, color=CAP, clip_on=False)
        for i, (p, usd) in enumerate(prices):
            yc = body - top - pitch * i - 0.2
            white = dict(facecolor="white", edgecolor="none", pad=1.2)
            if j == 0:
                words = wrapc(p, 40)
                for k, ln in enumerate(words):
                    ax.text(M / W, yc - 0.215 * k, ln, transform=tr, va="center", fontsize=TEXT, clip_on=False)
                ax.text(M / W, yc - 0.215 * len(words) - 0.02, "USD {:,.0f} a well".format(usd), transform=tr,
                        va="center", fontsize=SMALL, color=CAP, clip_on=False)
            v10, v30, v100 = val[(w, p, 10)], val[(w, p, 30)], val[(w, p, 100)]
            hot = (w, p, 100) in (lo, hi)
            x = 0.0
            for v, kind in ((v10, "ink"), (v30 - v10, "grey"), (v100 - v30, "card" if hot else "lgrey")):
                ax.barh(yc, v, left=x, height=0.2, zorder=2, **style(kind))
                x += v
            ax.annotate(money(v100), (v100, yc), xytext=(5, 0), textcoords="offset points", va="center",
                        fontsize=TEXT, color=CARD if hot else INK, fontweight="bold" if hot else "normal",
                        bbox=white, zorder=5)
            ax.annotate("%s at 30%%, %s at 10%%" % (money(v30), money(v10)), (0, yc - 0.27), xytext=(5, 0),
                        textcoords="offset points", va="center", fontsize=SMALL, color=CAP, bbox=white, zorder=5)
    F.save()


# ---------------------------------------------------------------- page 22

@figure(24, "open_dates", "What is not known, and the 13 dated questions that will tell")
def open_dates(name, headline):
    rows, _ = read(name, ["date", "question", "source"])
    check(len(rows) == 13, "13 dates")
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


# ---------------------------------------------------------------- page 12

# Since the mend scope_year.csv has a row "all" with the page's totals, the core's part of each
# year and the count of rows of every class, so the figure carries the page's headline whole.
@figure(13, "scope_year",
        "Private rounds: 58 rows of the companies in scope, USD 1,898.0 million in the first tier (USD 1,876.0 "
        "million in the core), USD 562.5 million of it in 2026")
def scope_year(name, headline):
    S, FV, WO, NS, RP, AN, CO = ("in_scope_first_tier_usd_million", "of_which_fervo_usd_million",
                                 "without_fervo_usd_million", "venture_rounds_with_no_usd_sum",
                                 "with_the_reported_tier_usd_million", "annex_first_tier_usd_million",
                                 "of_which_core_usd_million")
    rows, _ = read(name, ["year", S, FV, WO, NS, RP, AN, CO, "rows_of_every_class_in_scope"])
    alls = one(rows, "year", "all")
    rows = [r for r in rows if r is not alls]
    y26 = one(rows, "year", "2026")
    tot = {c: num(alls, c) for c in (S, FV, WO, NS, RP, AN, CO)}
    # The years' rows are rounded apart, so a column can differ from the row "all" by 0.1.
    check(tot[S] == 1898.0 and tot[CO] == 1876.0 and int(num(alls, "rows_of_every_class_in_scope")) == 58
          and num(y26, S) == 562.5 and tot[FV] == 1012.6 and tot[AN] == 357.9 and tot[RP] == 2032.3
          and int(tot[NS]) == 8 and all(abs(sum(num(r, c) for r in rows) - tot[c]) < 0.15 for c in tot)
          and sum(int(num(r, "rows_of_every_class_in_scope")) for r in rows) == 58
          and all(num(r, FV) <= num(r, CO) + 0.05 <= num(r, S) + 0.1 for r in rows),
          "58 rows; 1,898.0 in scope, 1,876.0 of it in the core, 562.5 of it in 2026, 1,012.6 Fervo's; the annex "
          "357.9; 2,032.3 reported; 8 rounds with no sum")
    years = [r for r in rows if r["year"].strip().isdigit()]
    early = []
    for r in years:  # the years before the first money in scope stand as one column, as in the page's table
        if num(r, S) > 0:
            break
        early.append(r)
    cols = ([("%s to %s" % (early[0]["year"], early[-1]["year"]), early)] if len(early) > 1 else [(r["year"], [r]) for r in early])
    cols += [(r["year"], [r]) for r in rows if r not in early]
    check(cols[0][0] == "2012 to 2019", "the first column is 2012 to 2019, as in the page's table")
    h1, strip, h2 = 3.3, 0.95, 1.05
    body = 0.3 + h1 + strip + 0.42 + h2 + 0.42
    F = Fig(name, headline,
            "Venture equity rounds and Form D offerings with a sum in US dollars, USD million by year, 2012 to 2026, and "
            "the rounds with no date; each row whole in one year. A year's figure is a floor. The annex stands apart, "
            "below, on the same scale, and is in no total",
            source("the rounds' own pages and filings (first tier) and named papers (reported tier), row by row in "
                   "%srounds_class.csv and %srounds_reported.csv" % (PRE, PRE), name), body,
            key=[("blue", "Fervo Energy, first tier"), ("grey", "the other core companies, first tier"),
                 ("lgrey", "in scope, not proven, first tier (USD %s million, all of it in 2026)"
                  % money(round(tot[S] - tot[CO], 1))),
                 ("reported", "the year with the reported tier (what named papers reported, the 28th company with it)"),
                 ("hatch", "the annex, first tier: apart, in no total")])
    check(all(round(num(r, S) - num(r, CO), 1) == 0 for r in rows if r is not y26), "the money in scope and not "
          "proven is all in 2026")
    left = 1.75
    ax = F.axes(left=left, right=0.45, top=0.3, bottom=strip + 0.42 + h2 + 0.42)
    axb = F.axes(left=left, right=0.45, top=0.3 + h1 + strip + 0.42, bottom=0.42)
    ymax = 790.0
    ticks = [0, 200, 400, 600]
    for t in ticks:
        ax.axhline(t, color=INK if t == 0 else RULE, lw=0.8, zorder=3 if t == 0 else 0)
    axb.axhline(0, color=INK, lw=0.8, zorder=3)
    tr = mtrans.blended_transform_factory(ax.transData, F.fig.transFigure)
    ybase = F.foot + strip + 0.42 + h2 + 0.42  # the foot of the upper chart, inches
    xs = []
    for i, (label, group) in enumerate(cols):
        x = i + (0.0 if label[0].isdigit() else 0.5)
        v = {c: sum(num(r, c) for r in group) for c in (S, FV, WO, NS, RP, AN, CO)}
        hot = group[0] is y26
        bottom = 0.0
        # one meaning a color, in every year: Fervo, the rest of the core, and in scope and not proven
        for val, kind in ((v[FV], "blue"), (round(v[CO] - v[FV], 1), "grey"), (round(v[S] - v[CO], 1), "lgrey")):
            if val > 0:
                ax.bar(x - 0.14, val, bottom=bottom, width=0.5, zorder=2, **style(kind))
                if kind == "blue" and val > 100:
                    ax.text(x - 0.14, bottom + val / 2, money(val), color="white", ha="center", va="center",
                            fontsize=SMALL, zorder=3)
                bottom += val
        ax.annotate(money(v[S]) + ("\nin 2026" if hot else ""), (x + 0.11 if hot else x - 0.14, v[S]),
                    xytext=(0, 3), textcoords="offset points", ha="right" if hot else "center",
                    fontsize=TEXT if hot else SMALL, linespacing=1.0,
                    fontweight="bold" if hot else "normal", color=CARD if hot else INK)
        ax.bar(x + 0.27, v[RP], width=0.2, zorder=2, **style("reported"))
        if v[RP] < v[S] - 0.05:  # the outline is the lower: its figure stands on it
            ax.annotate(money(v[RP]), (x + 0.17, v[RP]), xytext=(0, 3), textcoords="offset points", ha="left",
                        fontsize=SMALL, color=CAP)
        elif abs(v[RP] - v[S]) >= 0.05:
            ax.annotate(money(v[RP]) + ("\nreported" if hot else ""), (x + 0.27, max(v[RP], v[S])),
                        xytext=(0, 3 if hot else 17), textcoords="offset points", ha="center", fontsize=SMALL,
                        color=CAP, linespacing=1.0)
        # under the year: what the other companies raised, and the rounds with no sum in US dollars
        for k, (said, col, bold) in enumerate(((label, CARD if hot else CAP, hot), (money(v[WO]), INK, False),
                                               ("%d" % v[NS], CAP, False))):
            ax.text(x - 0.02, (ybase - 0.2 - 0.26 * k) / F.H, said, transform=tr, ha="center", va="center",
                    fontsize=SMALL, color=col, fontweight="bold" if bold else "normal", clip_on=False)
        axb.bar(x - 0.02, v[AN], width=0.5, zorder=2, **style("hatch"))
        axb.annotate(money(v[AN]), (x - 0.02, v[AN]), xytext=(0, 3), textcoords="offset points", ha="center",
                     fontsize=SMALL, color=CAP)
        xs.append(x)
    for k, said in enumerate(("year", "without Fervo", "rounds, no USD sum")):
        F.fig.text(M / W, (ybase - 0.2 - 0.26 * k) / F.H, said, va="center", fontsize=SMALL, color=CAP)
    F.fig.text(M / W, (F.foot + 0.42 + h2 + 0.24) / F.H, "The annex, apart: USD %s million in all, in no total"
               % money(tot[AN]), va="center", fontsize=TEXT, fontweight="bold", color=INK)
    for a in (ax, axb):
        a.set_xticks([])
        a.set_xlim(-0.7, xs[-1] + 0.7)
    axb.set_xticks([x - 0.02 for x in xs])
    axb.set_xticklabels([c[0] for c in cols])
    ax.set_yticks(ticks)
    ax.set_yticklabels(["USD %d m" % t if t == ticks[-1] else str(t) for t in ticks])
    ax.set_ylim(0, ymax)
    axb.set_yticks([0, 100])
    axb.axhline(100, color=RULE, lw=0.8, zorder=0)
    axb.set_ylim(0, ymax * h2 / h1)
    F.save()


# ---------------------------------------------------------------- page 18

@figure(20, "tools_meets",
        "Tools against wells: at one field the highest rock temperature of three wells was 376\xb0F and the sensor "
        "in one of them never read over 250\xb0F, and at one hotter site tools ran more than 120 hours above 300\xb0C")
def tools_meets(name, headline):
    _tools(name, headline, "wells")


@figure(20, "tools_meets_ratings",
        "Tools against wells: at one field the highest rock temperature of three wells was 376\xb0F and the sensor "
        "in one of them never read over 250\xb0F, and at one hotter site tools ran more than 120 hours above 300\xb0C")
def tools_meets_ratings(name, headline):
    _tools(name, headline, "ratings")


def _tools(name, headline, part):
    # Since the mend the file holds numbers: the rock at rest and the temperature at the sensor in
    # both scales, what the sensor's figure is, and each maker's rating. Every mark is placed and
    # labelled from those columns; nothing is read out of a worded cell but which scale its page uses.
    # Version 7: one file, two pictures, so that neither is taller than a page carries. The first,
    # the one the page names, is the file's wells (the page's table); the second is the file's
    # other rows, the makers' ratings (WANTED: the thesis has no line for it yet).
    data = "tools_meets"
    cols = ["where", "rock_at_rest", "at_the_tool_while_drilling", "what_the_page_reports_of_tools", "source",
            "whose_account", "rock_at_rest_f", "rock_at_rest_c", "at_the_sensor_f", "at_the_sensor_c",
            "what_the_sensor_figure_is", "rating_c", "kind"]
    rows, _ = read(data, cols)
    wells = [r for r in rows if r["kind"] == "well"]
    ratings = [r for r in rows if r["kind"] == "maker's rating or benchmark"]
    check(len(wells) + len(ratings) == len(rows) and all(r["where"].startswith("rating: ") for r in ratings)
          and all(num(r, "rating_c", blank_ok=True) is not None for r in ratings),
          "every row is a well or a maker's rating, and every rating has its figure")

    def pair(r, what):
        f, c = num(r, what + "_f", blank_ok=True), num(r, what + "_c", blank_ok=True)
        if (f is None) != (c is None):
            fail("tools_meets: %s of %r is in one scale only" % (what, r["where"]))
        return None if c is None else (f, c)

    def said(fc, cell):
        """The figure in its page's own scale, the other beside it."""
        f, c = fc
        return "%d F (%d C)" % (f, c) if re.search(r"\d F \(", cell) else "%d C (%d F)" % (c, f)

    def sensor_words(r, fc):
        w, t = r["what_the_sensor_figure_is"], said(fc, r["at_the_tool_while_drilling"])
        for lead in ("ceiling: ", "floor: "):
            if w.startswith(lead):
                first, _, rest = w[len(lead):].partition(", ")
                return "%s %s%s" % (first, t, ", " + rest if rest else "")
        return "%s, %s" % (t, w) if w else t

    parsed = []
    for r in wells:
        rock, tool = pair(r, "rock_at_rest"), pair(r, "at_the_sensor")
        if rock is None and tool is None:
            fail("tools_meets: the row %r gives no temperature" % r["where"])
        parsed.append((r, r["what_the_page_reports_of_tools"].startswith("not a well"), rock, tool,
                       "projected" in r["rock_at_rest"]))
    both = [p for p in parsed if p[2] and p[3] and not p[1]]
    field = [p for p in both if p[2][0] == 376 and p[3][0] == 250
             and p[0]["what_the_sensor_figure_is"].startswith("ceiling: never over") and "three wells" in p[0]["where"]]
    hotter = [p for p in both if p[3][1] == 300 and "more than 120 hours" in p[0]["what_the_sensor_figure_is"]]
    check(len(field) == 1 and len(hotter) == 1 and hotter[0][2][1] > field[0][2][1],
          "376 F on three wells and never over 250 F at the sensor of one; more than 120 hours above 300 C at a "
          "hotter site")
    groups = [("Both on a page: the rock at rest and the temperature at the sensor", both, True),
              ("The sensor only: no figure at rest on a page read", [p for p in parsed if p[3] and not p[2] and not p[1]],
               False),
              ("At rest only: no page gives what the tool met", [p for p in parsed if p[2] and not p[3] and not p[1]],
               False),
              ("Not a well: a calculation a federal laboratory cites", [p for p in parsed if p[1]], False)]
    check(sum(len(g) for _, g, _ in groups) == len(wells), "every well of the file falls in one group")
    n_wells, n_ratings = len(wells), len(ratings)
    if part == "wells":  # version 7: the wells in the page's figure, the ratings in a second one
        ratings, drawn = [], wells
    else:
        groups, drawn = [], ratings
    laid, body = [], 0.55
    for title, group, big in groups:
        if not group:
            continue
        laid.append(("head", title, None))
        body += 0.46
        for p in group:
            r = p[0]
            by = "by %s [%s]" % (r["whose_account"], r["source"])
            if big:
                label, sub = wrapc(r["where"], 42), wrapc(by, 50)
                if p[1]:  # the calculation: its cell whole, for it holds a second figure the columns do not
                    sub += wrapc(r["at_the_tool_while_drilling"], 50)
                h = max(0.78, 0.3 + 0.215 * (len(label) - 1 + len(sub)) + 0.16)
            else:  # the shorter blocks: a few small lines a well, its marks on the first
                label, sub = wrapc("%s, %s%s" % (r["where"], by, ": " + r["at_the_tool_while_drilling"] if p[1] else ""),
                                   54), []
                h = 0.19 * len(label) + 0.16
            laid.append(("well" if big else "short", p, (label, sub, h)))
            body += h
    if ratings:
        laid.append(("head", "The file's %d ratings and benchmarks: each a ceiling its maker states, not a record "
                             "of service" % n_ratings, None))
        body += 0.46
        for r in ratings:
            label = wrapc(r["where"][len("rating: "):] + " [%s]" % r["source"], 54)
            h = 0.19 * len(label) + 0.1
            laid.append(("rating", r, (label, h)))
            body += h
    body += 0.1
    x0, x1 = 40.0, 400.0
    left, right = 4.3, 0.35
    per = (W - left - right) / (x1 - x0)  # inches a degree
    if part == "wells":
        subtitle = ("The first of the page's two figures: the file's %d wells. Temperature in degrees Celsius across; "
                    "each mark is labelled in its page's own scale with the other beside it. A circle is the rock at "
                    "rest, a diamond the temperature at the sensor while mud circulated, and a line joins the two where "
                    "a page gives both. The makers' ratings of the same file are the second figure" % n_wells)
        key = [("diam:card", "at the sensor, a figure of the headline"), ("diam:blue", "at the sensor, another well"),
               ("circ:ink", "the rock at rest"), ("ocirc:ink", "the rock at rest, projected"),
               ("odiam:blue", "calculated, not measured")]
    else:
        subtitle = ("The second of the page's two figures: the file's other %d rows, set beside the wells of the "
                    "first. Temperature in degrees Celsius across, on the first figure's scale. A rating is a line that "
                    "ends in a cap at the figure its maker states; it is to be set against the temperature at the "
                    "sensor while mud circulates, not against the rock at rest" % n_ratings)
        key = [("cap:ink", "a ceiling a maker states"), ("aim:ink", "a design aim, not yet a rating")]
    F = Fig(name, headline, subtitle, source(", ".join(ids(r["source"] for r in drawn)), data), body, key=key)
    ax = F.axes(left=left, right=right)
    ax.set_xlim(x0, x1)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    tr = mtrans.blended_transform_factory(F.fig.transFigure, ax.transData)
    for t in (100, 200, 300, 400):
        ax.plot([t, t], [body - 0.34, body - 0.26], color=INK, lw=0.8)
        ax.text(t, body - 0.13, "%d C" % t, ha="right" if t == x1 else "center", va="center", fontsize=SMALL, color=CAP)
    ax.plot([x0, x1], [body - 0.34, body - 0.34], color=INK, lw=0.8)
    hot = {id(field[0][0]), id(hotter[0][0])}
    white = dict(facecolor="white", edgecolor="none", pad=1.0)

    def mark(r, calc, projected, t, what, ym):
        if what == "rock":
            ax.plot([t], [ym], marker="o", markersize=9, color=INK, markerfacecolor="white" if projected else INK,
                    markeredgewidth=1.3, zorder=3)
        else:
            col = CARD if id(r) in hot else BLUE
            ax.plot([t], [ym], marker="D", markersize=8, color=col, markerfacecolor="white" if calc else col,
                    markeredgewidth=1.3, zorder=3)

    y = body - 0.55
    for kind, item, extra in laid:
        if kind == "head":
            ax.text(M / W, y - 0.26, item, transform=tr, va="center", fontsize=TEXT, fontweight="bold", clip_on=False)
            y -= 0.46
            continue
        if kind == "rating":
            r = item
            label, h = extra
            yc = y - 0.14
            for k, ln in enumerate(label):
                ax.text(M / W, yc - 0.19 * k, ln, transform=tr, va="center", fontsize=SMALL, clip_on=False)
            t, nature = num(r, "rating_c"), r["whose_account"]
            aim = nature.startswith("a design aim")
            ax.plot([x0, min(t, x1)], [yc, yc], color=INK, lw=1.5, zorder=3, linestyle=(0, (3, 2)) if aim else "-",
                    solid_capstyle="butt")
            words = ("aim: %d C" % t if aim else "asked for: up to %d C" % t if nature.startswith("what the test site asked")
                     else "%d C: %s" % (t, nature) if "level" in nature.split(";")[0] else "up to %d C" % t)
            cell = r["what_the_page_reports_of_tools"].strip()
            both_said = "built for %d C and beyond; " % t
            if cell.startswith(both_said):  # version 7: a maker's two ratings side by side, each on its own page
                words = cell[len("built for "):]
            if t > x1:  # beyond the scale: the line runs off, broken, and the figure is written
                for dx in (8, 14):
                    ax.plot([x1 - dx - 2, x1 - dx + 2], [yc - 0.08, yc + 0.08], color="white", lw=2.6, zorder=4,
                            solid_capstyle="butt")
                ax.text(x1 - 20, yc, words + ", beyond this scale", ha="right", va="center", fontsize=SMALL,
                        color=INK, bbox=white, zorder=5)
            else:
                ax.plot([t, t], [yc - 0.085, yc + 0.085], color=INK, lw=1.5 if aim else 3.2, zorder=4,
                        solid_capstyle="butt")
                for k, ln in enumerate(wrapc(words, 34 if cell.startswith(both_said) else 46)):
                    ax.text(t + 0.09 / per, yc - 0.19 * k, ln, va="center", fontsize=SMALL, color=INK)
            y -= h
            continue
        r, calc, rock, tool, projected = item
        label, sub, h = extra
        if kind == "short":  # one mark on the line of the name, and the words for the figure no page gives
            ym = y - 0.16
            for k, ln in enumerate(label):
                ax.text(M / W, y - 0.16 - 0.19 * k, ln, transform=tr, va="center", fontsize=SMALL, clip_on=False)
            marks = []
            if tool:
                marks.append((tool[1], sensor_words(r, tool), "tool"))
            if rock:
                marks.append((rock[1], said(rock, r["rock_at_rest"]) + (", projected" if projected else ""), "rock"))
            marks.sort()
            if len(marks) > 1:  # two marks: the line sits lower, one is named above it and one below
                ym = y - 0.36
                ax.plot([marks[0][0], marks[-1][0]], [ym, ym], color=LGREY, lw=1.5, zorder=2)
            for n, (t, words, what) in enumerate(marks):
                mark(r, calc, projected, t, what, ym)
                col = INK if what == "rock" else BLUE
                if len(marks) == 1:
                    ax.text(t + 0.14 / per, ym, words, ha="left", va="center", fontsize=SMALL, color=col)
                elif n == 0:
                    ax.text(t - 0.07 / per, ym + 0.2, words, ha="left", va="center", fontsize=SMALL, color=col)
                else:
                    ax.text(t + 0.07 / per, ym - 0.2, words, ha="right", va="center", fontsize=SMALL, color=col)
            if len(marks) == 1 and marks[0][2] == "rock":
                ax.text(rock[1] - 0.14 / per, ym, "no page gives what the tool met", ha="right", va="center",
                        fontsize=SMALL, color=CAP)
            y -= h
            continue
        k = 0
        for ln in label:
            ax.text(M / W, y - 0.17 - 0.215 * k, ln, transform=tr, va="center", fontsize=TEXT, clip_on=False)
            k += 1
        for ln in sub:
            ax.text(M / W, y - 0.19 - 0.215 * k, ln, transform=tr, va="center", fontsize=SMALL, color=CAP,
                    clip_on=False)
            k += 1
        ym, yl = y - 0.42, y - 0.17
        marks = []
        if tool:
            marks.append((tool[1], sensor_words(r, tool), "tool"))
        if rock:
            marks.append((rock[1], said(rock, r["rock_at_rest"]) + (", projected" if projected else "")
                          + (", the highest of three wells" if "three wells" in r["where"] else ""), "rock"))
        marks.sort()
        if len(marks) > 1:
            ax.plot([marks[0][0], marks[-1][0]], [ym, ym], color=LGREY, lw=1.5, zorder=2)
        for n, (t, words, what) in enumerate(marks):
            mark(r, calc, projected, t, what, ym)
            if len(marks) > 1 and n == 0:
                ha, dx = "right", 0.07 / per
            else:
                ha, dx = "left", -0.07 / per
            ax.text(t + dx, yl, words, ha=ha, va="center", fontsize=SMALL, bbox=white,
                    color=INK if what == "rock" else (CARD if id(r) in hot else BLUE))
        if len(marks) == 1:  # the sensor alone: the words for the figure at rest
            ax.text(marks[0][0] + 0.16 / per, ym, "no figure at rest on a page read", ha="left", va="center",
                    fontsize=SMALL, color=CAP)
        y -= h
    F.save()


# ---------------------------------------------------------------- page 19

@figure(21, "toolmakers_rows",
        "Runs, customers, prices and people, row by row: 10 companies, one run reported, and no price on any page")
def toolmakers_rows(name, headline):
    cells = ["a_run_in_a_geothermal_well", "a_named_customer", "a_price_or_unit_of_sale", "people"]
    heads = ["A run in a geothermal well", "A named customer", "A price or unit of sale", "People named, on a filing or a page"]
    rcols = ["reported_run_v6", "reported_customer_v6", "reported_price_v6"]  # after the mend: by question
    rows, comments = read(name, ["company", "sources"] + rcols + cells)

    def state(cell):
        """(a page says it, part of the answer is on a host not readable by us), by the cell's own words."""
        c = cell.strip()
        says = not (c.startswith("no page says") or c.startswith("the page reports no run")
                    or c.startswith("not a downhole product") or c.startswith("not readable by us")
                    or c.startswith("no price")
                    or "none named" in c)
        whole = c.startswith("not readable by us")  # since the mend: the cell's own answer, not a part of it
        return says, "not readable by us" in c and not whole, whole

    def tag(cell, says):
        """A few of the cell's own words beside its mark: who or what a page names, or what stands
        in place of an answer. Nothing where the cell says only that no page says."""
        c = re.sub(r"\s*\[[^\]]*\]", "", cell).strip()
        if says:
            first = c.split(",")[0].split(";")[0]
            if len(first) > 60 and " says " in first:
                first = first.split(" says ")[0]
            return first if len(first) <= 60 else ""
        if c.startswith("not readable by us: "):  # which page is shut
            return c[len("not readable by us: "):].split(" (")[0]
        if c.startswith("no page says"):
            rest = c[len("no page says"):]
            if rest.startswith(": "):
                first = re.split(r"[,;]", rest[2:])[0]
                return first if len(first) <= 40 else ""
            if rest.strip():  # version 7: "no page says a price; ...", "no page says a run in a well: ..."
                return c if len(c) <= 80 else re.split(r"[:;]", c)[0]
            return ""
        if c.startswith("no price") and len(c) <= 70:  # what stands beside "no price": the cell's own words
            return c
        return re.split(r"[:;]", c)[0]

    grid = [[state(r[c]) for c in cells] for r in rows]
    count = [sum(1 for g in grid if g[j][0]) for j in range(4)]
    closed = [sum(1 for g in grid if g[j][1]) for j in range(4)]
    n_shut = [sum(1 for g in grid if g[j][2]) for j in range(4)]
    check(len(rows) == 10 and count[2] == 0 and count[0] == 1 and count[1] == 2
          and all(not g[j][0] for g in grid for j in range(4) if g[j][1] or g[j][2])
          and any("not readable by us" in c for c in comments), "10 companies; no price on any page, one run, two "
          "named customers; a cell not readable by us gives no answer")
    full = W - 2 * M
    cx, cw = 2.12, (full - 2.12) / 4  # version 7: a narrower first column, so the cells' words take fewer lines
    probe = plt.figure(figsize=(W, 2), dpi=DPI)
    tags = []
    for r, g in zip(rows, grid):
        line = []
        for j, c in enumerate(cells):
            t = tag(r[c], g[j][0])
            line.append(wrap_px(probe, t, cw - (0.56 if g[j][1] else 0.34) - 0.06, dict(fontsize=SMALL)) if t else [])
        tags.append(line)
    def short(t):
        """What a paper reported, for a cell: its id, then its first clause, cut at a word where long."""
        m = re.match(r"reported \((R\d+)\): (.*)$", t, re.S)
        check(m is not None, "a cell of what a paper reported begins 'reported (R..): '")
        said = m.group(2).split(";")[0]
        if len(said) > 56:
            said = said[:56].rsplit(" ", 1)[0] + " ..."
        return "reported [%s]: %s" % (m.group(1), said)

    press = []  # after the mend: what a named paper reported, under the cell it answers, marked reported
    for r in rows:
        cut = []
        for c in rcols:
            t = r[c].strip()
            cut.append(wrap_px(probe, short(t), cw - 0.34 - 0.06, dict(fontsize=SMALL)) if t else [])
        press.append(cut + [[]])
    plt.close(probe)
    n_press = [sum(1 for p in press if p[j]) for j in range(4)]
    check(n_press[0] == 1, "one run that a named paper reported")
    deep = [max(max(len(t), 1) + len(p) for t, p in zip(line, pl)) for line, pl in zip(tags, press)]
    # Version 7: closer rows (0.40 at least, 0.20 around the words), so that the proof stands on one page.
    hb = [max(0.40, 0.2 * d + 0.18 + (0.06 if any(pl) else 0)) for d, pl in zip(deep, press)]
    hs = list(hb)
    top, foot = 0.70, 0.98
    body = top + sum(hs) + foot
    F = Fig(name, headline,
            "For each company of the seed list that sells a tool, a service or a unit: what a page read gives on four "
            "questions, in a few of the cell's own words. What a named paper reported stands under the cell it "
            "answers, cut short where long and in no count; the page's table has each cell whole",
            source(", ".join(ids([r["sources"] for r in rows] + [r[c] for r in rows for c in cells]
                                 + [r[c] for r in rows for c in rcols])), name), body,
            key=[("sq:ink", "a page says it"), ("ocirc:grey", "no page says"),
                 ("osq:ink", "what a named paper reported (reported)"),
                 ("band", "the column of the headline: a price"),
                 ("xsq:grey", "not readable by us: the page that would say it is on a host our reader may not open "
                              "(beside a circle: a part of the answer)")])
    ax = F.axes()
    ax.set_xlim(0, full)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    hot = 2  # the price: the column the headline is about
    ax.add_patch(Rectangle((cx + hot * cw - 0.06, 0.04), cw, body - 0.08, zorder=0, **style("band")))
    for j, hd in enumerate(heads):
        for k, ln in enumerate(wrapc(hd, 18)):
            ax.text(cx + j * cw + 0.04, body - 0.17 - 0.21 * k, ln, fontsize=TEXT, fontweight="bold", va="center",
                    color=CARD if j == hot else INK)
    ax.text(0, body - 0.17, "Company", fontsize=TEXT, fontweight="bold", va="center")
    y = body - top
    ax.plot([0, full], [y, y], color=INK, lw=0.8, zorder=1)
    for r, g, line, h, h0, pl in zip(rows, grid, tags, hs, hb, press):
        yc = y - 0.2
        ax.text(0, yc, r["company"], fontsize=TEXT, va="center")
        for j in range(4):
            xm = cx + j * cw + 0.12
            says, shut, whole = g[j]
            if says:
                ax.plot([xm], [yc], marker="s", markersize=8, color=INK, zorder=3)
            elif not whole:
                ax.plot([xm], [yc], marker="o", markersize=7, color=GREY, markerfacecolor="white", markeredgewidth=1.3,
                        zorder=3)
            if shut or whole:  # alone where the cell's answer is "not readable by us"; beside the circle where a part is
                xs_ = xm if whole else xm + 0.22
                ax.plot([xs_], [yc], marker="s", markersize=8, color=GREY, markerfacecolor="white",
                        markeredgewidth=1.1, zorder=3)
                ax.plot([xs_], [yc], marker="x", markersize=4.5, color=GREY, markeredgewidth=1.1, zorder=4)
            for k, ln in enumerate(line[j]):
                ax.text(xm + (0.44 if shut else 0.22), yc - 0.2 * k, ln, fontsize=SMALL, va="center",
                        color=INK if says else CAP)
        for j in range(4):  # the reported tier keeps its form: outlined, and its words in the captions grey
            if not pl[j]:
                continue
            xm = cx + j * cw + 0.12
            yp = yc - 0.2 * max(len(line[j]), 1) - 0.06
            ax.plot([xm], [yp], marker="s", markersize=7.5, color=INK, markerfacecolor="white",
                    markeredgewidth=1.3, zorder=3)
            for k, ln in enumerate(pl[j]):
                ax.text(xm + 0.22, yp - 0.2 * k, ln, fontsize=SMALL, va="center", color=CAP)
        y -= h
        ax.plot([0, full], [y, y], color=RULE, lw=0.8, zorder=1)
    ax.plot([0, full], [y, y], color=INK, lw=0.8, zorder=2)
    ax.text(0, y - 0.22, "Of the %d companies" % len(rows), fontsize=TEXT, fontweight="bold", va="center")
    for k, ln in enumerate(["what a named paper reported", "stands under the cell it",
                            "answers, in no count of a page"]):
        ax.text(0, y - 0.22 - 0.21 * (k + 1), ln, fontsize=SMALL, va="center", color=CAP)
    for j in range(4):
        said = ["a page says: %d" % count[j], "no page says: %d" % (len(rows) - count[j] - n_shut[j])]
        if n_shut[j]:
            said.append("not readable by us: %d" % n_shut[j])
        if closed[j]:
            said.append("part not readable: %d" % closed[j])
        if n_press[j]:
            said.append("a paper reported: %d" % n_press[j])
        for k, ln in enumerate(said):
            ax.text(cx + j * cw + 0.04, y - 0.22 - 0.21 * k, ln, fontsize=SMALL, va="center",
                    color=CARD if (j == hot and k == 0) else CAP if ln.startswith("a paper reported") else INK,
                    fontweight="bold" if (j == hot and k == 0) else "normal")
    F.save()


# ---------------------------------------------------------------- version 7: page 6

@figure(6, "committee_page",
        "The committee's table: 3 questions, 9 numbers, before tax and with no credit, each beside the worst case "
        "a page gives")
def committee_page(name, headline):
    """Version 7: the committee's table, drawn as a table. Three questions, three numbers each:
    the headline case beside the worst case that stands on a page, with that page. Words and no
    bars: most cells hold a range, two figures or a condition, and no one scale holds them."""
    keys = ("number", "headline_case", "worst_case_on_a_page")
    rows, comments = read(name, ["question", "page"] + list(keys))
    said = " ".join(comments)
    groups = []
    for r in rows:
        if not groups or groups[-1][0] != r["question"]:
            groups.append((r["question"], []))
        groups[-1][1].append(r)
    last = max(page_heads())
    check(len(groups) == 3 and all(len(g) == 3 for _, g in groups) and len(rows) == 9
          and "before tax and takes no credit" in said and "none is a forecast" in said
          and all(r[k].strip() for r in rows for k in keys)
          and all(re.fullmatch(r"\d+(, \d+)*", r["page"].strip()) for r in rows)
          and all(1 <= int(p) <= last for r in rows for p in re.findall(r"\d+", r["page"])),
          "3 questions, 9 numbers, each with a headline case, a worst case and its page; before tax, no credit")
    full = W - 2 * M
    xs = [0.0, 2.5, 5.82, 8.78]  # the number, the headline case, the worst case, the page
    ws = [2.35, 3.15, 2.8]
    kws = [dict(fontsize=TEXT), dict(fontsize=SMALL), dict(fontsize=SMALL)]
    probe = plt.figure(figsize=(W, 2), dpi=DPI)
    cells = [[wrap_px(probe, r[k], w - 0.06, kw) for k, w, kw in zip(keys, ws, kws)] for r in rows]
    plt.close(probe)
    lh = 0.205
    hs = [max(len(c) for c in cs) * lh + 0.2 for cs in cells]
    top, gh = 0.46, 0.46
    body = top + gh * len(groups) + sum(hs) + 0.08
    F = Fig(name, headline,
            "Three questions a committee asks and three numbers for each: the headline case beside the worst case that "
            "stands on a page of this thesis, and the page where each stands with its source or its sum. Every return "
            "is before tax and takes no credit; no number is a forecast. No bars: the cells hold ranges and conditions "
            "that no one scale holds",
            source("the pages named in the last column, where each number stands with its source or its sum", name),
            body, key=[("band", "the column of the headline: the worst case a page gives")])
    ax = F.axes()
    ax.set_xlim(0, full)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    hot = 2
    ax.add_patch(Rectangle((xs[hot] - 0.1, 0.04), ws[hot] + 0.1, body - 0.08, zorder=0, **style("band")))
    for j, hd in enumerate(["The number", "The headline case", "The worst case a page gives", "Page"]):
        ax.text(xs[j], body - 0.2, hd, fontsize=TEXT, fontweight="bold", va="center", color=CARD if j == hot else INK)
    y = body - top
    ax.plot([0, full], [y, y], color=INK, lw=0.8, zorder=2)
    i = 0
    for q, grp in groups:
        ax.text(0, y - gh / 2 - 0.03, q[0].upper() + q[1:], fontsize=TEXT, fontweight="bold", va="center")
        y -= gh
        for r in grp:
            yc = y - 0.02
            for j, lines in enumerate(cells[i]):
                for k, ln in enumerate(lines):
                    ax.text(xs[j], yc - lh * k, ln, fontsize=TEXT if j == 0 else SMALL, va="center", color=INK)
            ax.text(xs[3], yc, r["page"].strip(), fontsize=SMALL, va="center", color=CAP)
            y -= hs[i]
            i += 1
            ax.plot([0, full], [y + 0.1, y + 0.1], color=INK if r is grp[-1] else RULE, lw=0.8, zorder=1)
    F.save()


# ---------------------------------------------------------------- version 7: page 18

@figure(18, "suppliers_proofs",
        "Ten suppliers against four proofs: 1 of 10 has a run that a paper reports, and none shows hours, a price "
        "or a second customer in a geothermal well")
def suppliers_proofs(name, headline):
    """Version 7: ten suppliers against four proofs. A cell of the file has one part or several,
    each begun with its own word: 'shown' (a page of the first tier), 'reported' (a named paper),
    'not readable by us', 'no page says'. Each part is drawn with its mark and a few of its words."""
    cols = ["a_named_run", "hours_at_circulating_temperature", "a_price_a_day_against_the_incumbents_rental",
            "a_second_customer"]
    heads = ["A named run", "Hours at circulating temperature", "A price a day against the incumbent's rental",
             "A second customer"]
    rows, comments = read(name, ["company"] + cols)
    said = " ".join(comments)

    def bare(t):
        return re.sub(r"\s*\((?:[STR]\d+(?:, )?)+\)", "", t).strip()

    def parts(cell):
        """(kind, words, whole) for each part of a cell, in the cell's order."""
        out = []
        for p in re.split(r";\s+(?=(?:shown|reported|not readable by us|no page says)\b)", cell.strip()):
            if p.startswith("no page says"):
                rest = p[len("no page says"):]
                words = bare(rest[2:]) if rest.startswith(": ") else bare(p) if rest.strip() else ""
                out.append(("none", words, p))
            elif p.startswith("not a downhole product"):
                out.append(("none", bare(p), p))
            elif p.startswith("shown"):
                out.append(("shown", bare(re.sub(r"^shown[:,]\s*", "", p)), p))
            elif p.startswith("reported: "):
                got = ids([p])
                check(len(got) == 1 and got[0].startswith("R"), "a reported part names its one paper")
                words = bare(p[len("reported: "):])
                if len(words) > 56:
                    words = words[:56].rsplit(" ", 1)[0] + " ..."
                out.append(("reported", "reported [%s]: %s" % (got[0], words), p))
            elif p.startswith("not readable by us"):
                out.append(("shut", bare(p[len("not readable by us"):].lstrip(": ")), p))
            else:
                fail("suppliers_proofs: a cell's part begins with none of the file's four words: %r" % p[:60])
        return out

    grid = [[parts(r[c]) for c in cols] for r in rows]

    def n(j, kind, alone=False):
        return sum(1 for g in grid if (all(k == kind for k, _, _ in g[j]) if alone else any(k == kind for k, _, _ in g[j])))

    # The headline: one run that a paper reports; and no page shows the proof itself. A part
    # 'shown' is, by the cell's own words, short of the proof: not a well, not a geothermal well,
    # or set after 'no page says' or 'reported' in its cell.
    short = all(w.startswith(("shown, not a well", "shown, neither a geothermal well")) or i > 0
                for g in grid for cell in g for i, (k, _, w) in enumerate(cell) if k == "shown")
    check(len(rows) == 10 and n(0, "reported") == 1 and short and "in no order of merit" in said
          and all(not any(k == "shown" for k, _, _ in g[j]) for g in grid for j in (1, 2)),
          "10 suppliers, one run that a paper reports, and no hours, price or second customer shown in a geothermal well")
    full = W - 2 * M
    cx, cw = 2.1, (full - 2.1) / 4
    lh = 0.2
    probe = plt.figure(figsize=(W, 2), dpi=DPI)
    lines = [[[(k, wrap_px(probe, w, cw - 0.36, dict(fontsize=SMALL)) if w else []) for k, w, _ in cell]
              for cell in g] for g in grid]
    plt.close(probe)

    def deep(cell):
        return sum(max(len(ws), 1) for _, ws in cell) * lh + 0.07 * (len(cell) - 1)

    hs = [max(0.4, max(deep(cell) for cell in g) + 0.2) for g in lines]
    top, foot = 0.86, 0.95
    body = top + sum(hs) + foot
    F = Fig(name, headline,
            "The ten companies of the seed list that sell a tool, a service or a unit, in the seed list's order (least "
            "private money first, no order of merit), against four proofs a buyer would ask for. Each part of a cell "
            "has its mark and a few of its own words; what a named paper reported is marked reported and cut short "
            "where long. The page's table has each cell whole",
            source(", ".join(ids(r[c] for r in rows for c in cols)), name), body,
            key=[("sq:grey", "a page shows something short of the proof: the words beside it say what"),
                 ("osq:ink", "what a named paper reported (reported)"),
                 ("xsq:grey", "not readable by us: on a host our reader may not open"),
                 ("ocirc:grey", "no page says")])
    ax = F.axes()
    ax.set_xlim(0, full)
    ax.set_ylim(0, body)
    ax.set_xticks([])
    ax.set_yticks([])
    for j, hd in enumerate(heads):
        for k, ln in enumerate(wrapc(hd, 20)):
            ax.text(cx + j * cw + 0.04, body - 0.17 - 0.21 * k, ln, fontsize=TEXT, fontweight="bold", va="center")
    ax.text(0, body - 0.17, "Company", fontsize=TEXT, fontweight="bold", va="center")
    y = body - top
    ax.plot([0, full], [y, y], color=INK, lw=0.8, zorder=1)
    for r, g, h in zip(rows, lines, hs):
        ax.text(0, y - 0.2, r["company"], fontsize=TEXT, va="center")
        for j, cell in enumerate(g):
            xm, yc = cx + j * cw + 0.12, y - 0.2
            for kind, ws_ in cell:
                if kind == "shown":
                    ax.plot([xm], [yc], marker="s", markersize=8, color=GREY, zorder=3)
                elif kind == "reported":  # the reported tier keeps its form: outlined
                    ax.plot([xm], [yc], marker="s", markersize=7.5, color=INK, markerfacecolor="white",
                            markeredgewidth=1.3, zorder=3)
                elif kind == "shut":
                    ax.plot([xm], [yc], marker="s", markersize=8, color=GREY, markerfacecolor="white",
                            markeredgewidth=1.1, zorder=3)
                    ax.plot([xm], [yc], marker="x", markersize=4.5, color=GREY, markeredgewidth=1.1, zorder=4)
                else:
                    ax.plot([xm], [yc], marker="o", markersize=7, color=GREY, markerfacecolor="white",
                            markeredgewidth=1.3, zorder=3)
                for k, ln in enumerate(ws_):
                    ax.text(xm + 0.22, yc - lh * k, ln, fontsize=SMALL, va="center",
                            color=INK if kind == "shown" else CAP)
                yc -= max(len(ws_), 1) * lh + 0.07
        y -= h
        ax.plot([0, full], [y, y], color=RULE, lw=0.8, zorder=1)
    ax.plot([0, full], [y, y], color=INK, lw=0.8, zorder=2)
    ax.text(0, y - 0.22, "Of the %d suppliers" % len(rows), fontsize=TEXT, fontweight="bold", va="center")
    for k, ln in enumerate(["a cell with two parts is", "counted under each"]):
        ax.text(0, y - 0.22 - 0.21 * (k + 1), ln, fontsize=SMALL, va="center", color=CAP)
    for j in range(4):
        tally = [("a paper reports: %d" % n(j, "reported"), n(j, "reported")),
                 ("shown, short of it: %d" % n(j, "shown"), n(j, "shown")),
                 ("not readable by us: %d" % n(j, "shut"), n(j, "shut")),
                 ("no page says, alone: %d" % n(j, "none", alone=True), 1)]
        k = 0
        for ln, count in tally:
            if not count:
                continue
            first = j == 0 and ln.startswith("a paper reports")  # the headline's one run
            ax.text(cx + j * cw + 0.04, y - 0.22 - 0.21 * k, ln, fontsize=SMALL, va="center",
                    color=CARD if first else INK, fontweight="bold" if first else "normal")
            k += 1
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


def page_heads():
    """The headline of each page of the thesis, as the thesis has it, without the dagger
    that marks a figure worked out there. The thesis is read, never written."""
    if not os.path.isfile(THESIS):
        fail("missing thesis " + THESIS)
    heads = {}
    with open(THESIS, encoding="utf-8") as f:
        for ln in f.read().splitlines():
            m = re.match(r"## Page (\d+)\. (.*)$", ln)
            if m:
                heads[int(m.group(1))] = m.group(2).replace("\u2020", "").strip()
    return heads


def main(argv):
    only = [a for a in argv if not a.startswith("--")]
    done = []
    heads = page_heads()
    for page, name, headline, fn in FIGS:
        if only and name not in only:
            continue
        if "\u2014" in headline:
            fail("an em dash in a headline")
        if page and headline != heads.get(page):  # version 6: the page's headline, word for word
            fail("the headline of %s is not page %d's, word for word.\n  figure: %s\n  page:   %s"
                 % (name, page, headline, heads.get(page)))
        fn(name, headline)
        done.append((page, name, headline))
        print("%s  figures/%s%s.png and .svg" % ("page %2d" % page if page else "no page", PRE, name))
    print("%d figures drawn; serif %s, sans %s" % (len(done), SERIF, SANS))
    if "--set" in argv:
        fail("--set wrote version 3's figure lines; the later versions' are their editor's and are not written from here")
    if not only:
        print("%d figure lines of %s each name a PNG drawn in this run, on its page" % (check_lines(done),
                                                                                       os.path.basename(THESIS)))
    return 0


def check_lines(done):
    """Every figure line of the thesis names a PNG that this run drew, on the page the
    figure is registered for. The thesis is read, never written."""
    if not os.path.isfile(THESIS):
        fail("missing thesis " + THESIS)
    with open(THESIS, encoding="utf-8") as f:
        lines = f.read().splitlines()
    drew = {PRE + name + ".png": page for page, name, _ in done if page}  # page 0: drawn, set on no page
    page, found = None, 0
    data, with_figure = {}, set()
    for ln in lines:
        m = re.match(r"## Page (\d+)\. ", ln)
        if m:
            page = int(m.group(1))
        m = re.match(r"Data: `charts/([^`]+)`", ln)
        if m and page is not None:
            data[page] = m.group(1)
        m = re.match(r"!\[[^\]]*\]\(figures/([^)]+)\)\s*$", ln)
        if not m:
            continue
        png = m.group(1)
        with_figure.add(page)
        if png not in drew:
            fail("page %s of the thesis names figures/%s, which this run did not draw" % (page, png))
        if drew[png] != page:
            fail("figures/%s is drawn for page %d and the thesis has it on page %s" % (png, drew[png], page))
        if not os.path.isfile(os.path.join(OUT, png)) or not os.path.isfile(os.path.join(OUT, png[:-4] + ".svg")):
            fail("figures/%s or its SVG is not on disk" % png)
        found += 1
    named = set()
    for ln in lines:
        m = re.match(r"!\[[^\]]*\]\(figures/([^)]+)\)\s*$", ln)
        if m:
            named.add(m.group(1))
    for page_, name, _ in done:  # a figure drawn and on no line: allowed only where WANTED says so
        png = PRE + name + ".png"
        if page_ and png not in named:
            if name not in WANTED:
                fail("figures/%s is drawn for page %d and no line of the thesis names it" % (png, page_))
            file_ = DATA_OF.get(name, name)
            if data.get(page_) != PRE + file_ + ".csv":  # drawn from the file the page's "Data:" line names
                fail("page %d of the thesis names charts/%s and its figure is drawn from %s%s.csv"
                     % (page_, data.get(page_), PRE, file_))
            print("page %d of the thesis has no figure line for figures/%s; it needs, on that page:\n  ![%s](figures/%s)"
                  % (page_, png, WANTED[name], png))
    for page in sorted(with_figure):  # the file each such page's "Data:" line names is there
        if page not in data:
            fail("page %d of the thesis has a figure line and no \"Data:\" line" % page)
        if not os.path.isfile(os.path.join(CHARTS, data[page])):
            fail("page %d of the thesis names charts/%s, which is not there" % (page, data[page]))
    return found


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
