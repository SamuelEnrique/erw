"""Energy Research Warehouse (ERW), chain 810, session 12601 (4 December 2026): the mark's files, written from its numbers.

Samuel's ruling of 30 November 2026: the mark is the three bars from the character's chest, with no circle and no
square around it. The proportions are the ones he approved on the poster and the pitch deck, as chain 810's file
states them. This script writes every SVG of the mark from those numbers, so no file is drawn by hand:

    docs/brand/ and site/public/brand/
        erw-mark-bars.svg              the mark, cardinal, no ground
        erw-mark-bars-ink.svg          the mark in ink, for one-color use
        erw-mark-bars-on-cardinal.svg  the mark in white on a cardinal ground
        erw-lockup.svg                 the bars and "ERW", the word in ink
        erw-lockup-on-cardinal.svg     the bars and the word in white on a cardinal ground
        erw-favicon.svg                white bars on a cardinal tile, the tile's radius the old icon's (3 of 32)
    docs/brand/mark-2026-12-04/letters.json   the three letters' outlines, for site/components/Wordmark.tsx

The word is Source Serif 4 at weight 600, drawn as outlines from the font file the repository already bundles
(site/public/fonts/SourceSerif4-Variable.ttf, SIL Open Font License), at the file's default optical size, with the
font's own kerning. No file depends on a font being installed.

    python docs/brand/mark-2026-12-04/build_mark.py            # write the files
    python docs/brand/mark-2026-12-04/build_mark.py --check    # exit 1 if a file on disk differs from what is built
"""
import json
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parents[3]
FONT = ROOT / "site" / "public" / "fonts" / "SourceSerif4-Variable.ttf"
OUT = [ROOT / "docs" / "brand", ROOT / "site" / "public" / "brand"]
HERE = Path(__file__).resolve().parent

CARDINAL, INK, WHITE = "#8C1515", "#2E2D29", "#FFFFFF"

# The mark, in a 100 by 100 box (chain 810, part B).
BOX = 100
X = 10
BARS = [(13, 80), (41.5, 56), (70, 80)]      # top, width
H = 17
RX = 2.72
BARS_WIDTH = 80
GAP = BARS_WIDTH / 4                          # the lockup: a gap of one quarter of the bars' width
TOP, BOTTOM = BARS[0][0], BARS[-1][0] + H     # 13 and 87: the bars' own height, 74
TILE_RX = round(3 / 32 * BOX, 3)              # the old icon's radius, 3 of 32, in this box: 9.375
WORD = "ERW"
WEIGHT = 600


def num(v):
    """A number as the files write it: at most two decimals, no trailing zero."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def bars(fill, dx=0.0, dy=0.0):
    return "".join(f'<rect x="{num(X + dx)}" y="{num(y + dy)}" width="{num(w)}" height="{num(H)}" rx="{num(RX)}" fill="{fill}"/>' for y, w in BARS)


def kerning(font, left, right):
    """The font's own pair adjustment between two glyphs (GPOS, feature kern), in font units."""
    if "GPOS" not in font:
        return 0
    gpos = font["GPOS"].table
    wanted = {i for f in gpos.FeatureList.FeatureRecord if f.FeatureTag == "kern" for i in f.Feature.LookupListIndex}
    total = 0
    for i in sorted(wanted):
        lookup = gpos.LookupList.Lookup[i]
        for sub in lookup.SubTable:
            if lookup.LookupType == 9:
                sub = sub.ExtSubTable
            if getattr(sub, "LookupType", lookup.LookupType) != 2 and lookup.LookupType != 2 and not hasattr(sub, "Coverage"):
                continue
            if not hasattr(sub, "Coverage") or left not in sub.Coverage.glyphs:
                continue
            if sub.Format == 1:
                pairs = sub.PairSet[sub.Coverage.glyphs.index(left)].PairValueRecord
                hit = [p for p in pairs if p.SecondGlyph == right]
                if hit:
                    total += getattr(hit[0].Value1, "XAdvance", 0) or 0
                    break
            elif sub.Format == 2:
                c1 = sub.ClassDef1.classDefs.get(left, 0)
                c2 = sub.ClassDef2.classDefs.get(right, 0)
                v = sub.Class1Record[c1].Class2Record[c2].Value1
                adv = getattr(v, "XAdvance", 0) or 0 if v is not None else 0
                if adv or c2:
                    total += adv
                    break
    return total


def letters():
    """The word's outlines in the mark's units: cap height the bars' height, baseline the lowest bar's lower edge, the
    first letter's ink starting at x = 0. Returns the paths, the ink's width and what was read from the font."""
    var = TTFont(str(FONT))
    axes = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in var["fvar"].axes}
    opsz = axes["opsz"][1]
    font = instancer.instantiateVariableFont(var, {"wght": WEIGHT, "opsz": opsz}, inplace=False)
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    names = [cmap[ord(c)] for c in WORD]
    # the capital's own height: the flat top of the E
    bp = BoundsPen(glyphs)
    glyphs[names[0]].draw(bp)
    e_left, _, _, e_top = bp.bounds
    scale = (BOTTOM - TOP) / e_top
    out, x, kerns = [], -e_left, []
    right_edge = 0.0
    for i, name in enumerate(names):
        if i:
            k = kerning(font, names[i - 1], name)
            kerns.append(k)
            x += k
        pen = SVGPathPen(glyphs, ntos=lambda v: num(v))
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x * scale, 0)))
        b = BoundsPen(glyphs)
        glyphs[name].draw(b)
        right_edge = (x + b.bounds[2]) * scale
        out.append(pen.getCommands())
        x += glyphs[name].width
    read = {"font": FONT.name, "weight": WEIGHT, "optical_size": opsz, "units_per_em": font["head"].unitsPerEm,
            "cap_height_font_units": e_top, "kerning_font_units": kerns, "scale": round(scale, 6),
            "font_size_in_mark_units": round(scale * font["head"].unitsPerEm, 3)}
    return out, right_edge, read


def svg(view, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-label="ERW"><title>{title}</title>{body}</svg>\n')


def build():
    paths, width, read = letters()
    word_x = X + BARS_WIDTH + GAP                       # 110: the first letter's ink begins a quarter of the bars' width after them
    lock_w = num(word_x + width + X)                    # the same 10 units of clear space on the right as on the left

    def word(fill):
        return f'<g transform="translate({num(word_x)} {num(BOTTOM)})" fill="{fill}">' + "".join(f'<path d="{d}"/>' for d in paths) + "</g>"

    files = {
        "erw-mark-bars.svg": svg(f"0 0 {BOX} {BOX}", bars(CARDINAL), "ERW"),
        "erw-mark-bars-ink.svg": svg(f"0 0 {BOX} {BOX}", bars(INK), "ERW"),
        "erw-mark-bars-on-cardinal.svg": svg(f"0 0 {BOX} {BOX}", f'<rect width="{BOX}" height="{BOX}" fill="{CARDINAL}"/>' + bars(WHITE), "ERW"),
        "erw-lockup.svg": svg(f"0 0 {lock_w} {BOX}", bars(CARDINAL) + word(INK), "ERW"),
        "erw-lockup-on-cardinal.svg": svg(f"0 0 {lock_w} {BOX}", f'<rect width="{lock_w}" height="{BOX}" fill="{CARDINAL}"/>' + bars(WHITE) + word(WHITE), "ERW"),
        # the tile's radius is written whole (9.375): it is the old icon's 3 of 32, not a rounded figure
        "erw-favicon.svg": svg(f"0 0 {BOX} {BOX}", f'<rect width="{BOX}" height="{BOX}" rx="{TILE_RX}" fill="{CARDINAL}"/>' + bars(WHITE), "ERW"),
    }
    record = {"box": BOX, "x": X, "bars": [{"y": y, "width": w, "height": H, "rx": RX} for y, w in BARS], "gap": GAP,
              "word_x": word_x, "baseline": BOTTOM, "cap_height": BOTTOM - TOP, "word_ink_width": round(width, 2),
              "lockup_width": float(lock_w), "tile_rx": TILE_RX, "paths": paths, "read_from_the_font": read}
    return files, record


def main():
    files, record = build()
    letters_file = HERE / "letters.json"
    letters_text = json.dumps(record, indent=1) + "\n"
    if "--check" in sys.argv:
        bad = [str(d / n) for d in OUT for n, s in files.items() if not (d / n).exists() or (d / n).read_text(encoding="utf-8") != s]
        if not letters_file.exists() or letters_file.read_text(encoding="utf-8") != letters_text:
            bad.append(str(letters_file))
        print("differs: " + ", ".join(bad) if bad else f"{len(files) * len(OUT) + 1} files are as built")
        sys.exit(1 if bad else 0)
    for d in OUT:
        d.mkdir(parents=True, exist_ok=True)
        for n, s in files.items():
            (d / n).write_text(s, encoding="utf-8", newline="\n")
    letters_file.write_text(letters_text, encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in record.items() if k != "paths"}, indent=1))
    for n, s in files.items():
        print(n, len(s), "bytes")


if __name__ == "__main__":
    main()
