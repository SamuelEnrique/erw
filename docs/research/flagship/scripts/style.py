"""The look of the flagship's charts (chain 1004), after docs/brand.md: a white page, no frame, pale horizontal rules, ink for the zero line,
cardinal for the one thing a chart is about and nothing else, names written beside the marks instead of a legend, the source under the chart.

Titles are Source Serif 4 at weight 600, cut from the site's own variable font; the rest is Segoe UI, the brand's fallback for a picture
made off the site. Energy Research Warehouse (ERW)."""

import os
import tempfile
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
INK, CARDINAL, BLUE, GREY, LIGHT = "#2E2D29", "#8C1515", "#3C6E9E", "#6B675F", "#8F8A80"
RULE, PALE, PAGE = "#E3DED1", "#C9C3B4", "#FFFFFF"


def _serif():
    """Source Serif 4 at weight 600, as a file matplotlib can read; Georgia bold when the site's font is not on this machine."""
    src = os.path.join(REPO, "site", "public", "fonts", "SourceSerif4-Variable.ttf")
    out = os.path.join(tempfile.gettempdir(), "erw_source_serif_4_600.ttf")
    if os.path.exists(src):
        if not os.path.exists(out):
            from fontTools import ttLib
            from fontTools.varLib import instancer
            f = ttLib.TTFont(src)
            axes = {a.axisTag for a in f["fvar"].axes}
            pin = {"wght": 600}
            if "opsz" in axes:
                pin["opsz"] = 24
            instancer.instantiateVariableFont(f, pin, inplace=True)
            f.save(out)
        return fm.FontProperties(fname=out)
    return fm.FontProperties(family=["Georgia", "DejaVu Serif"], weight="bold")


SERIF = _serif()
plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 10.5, "text.color": INK, "axes.edgecolor": RULE, "axes.labelcolor": GREY,
    "xtick.color": GREY, "ytick.color": GREY, "axes.facecolor": PAGE, "figure.facecolor": PAGE, "savefig.facecolor": PAGE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.spines.bottom": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True, "hatch.linewidth": 0.8, "svg.fonttype": "none",
})


def figure(title, sub, source, size=(8.4, 5.2), left=0.08, right=0.97, bottom=0.14, wrap=74, panels=1, top_gap=0.0, **kw):
    """A page with the title and the line under it at the top left, the source at the bottom left, and `panels` axes between."""
    fig = plt.figure(figsize=size, dpi=200)
    h = size[1]
    lines = textwrap.wrap(title, wrap)
    y = 1 - 0.16 / h
    x0 = 0.02
    for ln in lines:
        fig.text(x0, y, ln, fontproperties=SERIF, fontsize=15.5, va="top", ha="left", color=INK)
        y -= 0.285 / h
    y -= 0.03 / h
    for ln in textwrap.wrap(sub, int(wrap * 1.62)):
        fig.text(x0, y, ln, fontsize=9.8, va="top", ha="left", color=GREY)
        y -= 0.19 / h
    src = textwrap.wrap(source, int(wrap * 1.86))
    ys = 0.07 / h + 0.155 / h * (len(src) - 1)
    for ln in src:
        fig.text(x0, ys, ln, fontsize=8, va="bottom", ha="left", color=GREY)
        ys -= 0.155 / h
    top = y - (0.12 + top_gap) / h
    gs = fig.add_gridspec(1, panels, left=left, right=right, top=top, bottom=bottom, **kw)
    ax = [fig.add_subplot(gs[0, i]) for i in range(panels)]
    return fig, (ax[0] if panels == 1 else ax)


def rules(ax, axis="y"):
    """Pale rules along one axis, and an ink line at zero."""
    ax.grid(axis=axis, color=RULE, lw=0.8)
    (ax.axhline if axis == "y" else ax.axvline)(0, color=INK, lw=0.9, zorder=3)


def save(fig, name):
    """Writes charts/<name>.png and says its size."""
    d = os.path.abspath(os.path.join(HERE, "..", "charts"))
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + ".png")
    fig.savefig(p, dpi=200)
    plt.close(fig)
    print("wrote", os.path.relpath(p, REPO).replace("\\", "/"), os.path.getsize(p), "bytes")
