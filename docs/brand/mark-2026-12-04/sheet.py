"""Chain 810 (session 12601): the sheet's pictures for Samuel, composed with Pillow from PNGs that sharp rendered from the
mark's SVG files (docs/brand/mark-2026-12-04/render.mjs). No browser. Each small render is shown at its true size and enlarged
pixel for pixel, so what a screen shows at 16 px can be seen.

    python docs/brand/mark-2026-12-04/sheet.py <png dir> <worktree> <out dir>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PNG, TREE, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
WHITE, FOG, RULE, CAPTIONS, INK, CARDINAL = "#FFFFFF", "#F7F3EA", "#E3DED1", "#6B675F", "#2E2D29", "#8C1515"
INTER = str(TREE / "site" / "public" / "fonts" / "Inter-Variable.ttf")


def font(px):
    return ImageFont.truetype(INTER, px)


def load(name):
    return Image.open(PNG / name).convert("RGBA")


def paste(sheet, im, x, y):
    sheet.alpha_composite(im, (int(x), int(y)))


def zoomed(im, k):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def on(im, color, pad=0):
    g = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), color)
    g.alpha_composite(im, (pad, pad))
    return g


def label(d, x, y, text, px=13, fill=CAPTIONS):
    d.text((x, y), text, font=font(px), fill=fill)


# 1. the mark at 200, 64, 32 and 16 px: cardinal on white, cardinal on fog, ink on white, white on cardinal
def sizes():
    rows = [("erw-mark-bars", WHITE, "Cardinal on white"), ("erw-mark-bars", FOG, "Cardinal on fog"),
            ("erw-mark-bars-ink", WHITE, "Ink, one color"), ("erw-mark-bars-on-cardinal", None, "White on cardinal")]
    W, H = 1180, 40 + 250 * len(rows)
    sheet = Image.new("RGBA", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    label(d, 20, 12, "The mark at 200, 64, 32 and 16 px (true size), then 32 and 16 px enlarged pixel for pixel (x5 and x10)", 14, INK)
    for r, (name, ground, words) in enumerate(rows):
        y = 40 + 250 * r
        if ground and ground != WHITE:
            d.rectangle([0, y, W, y + 250], fill=ground)
        label(d, 20, y + 8, words)
        x = 20
        for s in (200, 64, 32, 16):
            im = load(f"{name}_{s}.png")
            paste(sheet, im, x, y + 34 + (200 - s))
            label(d, x, y + 34 + 200 + 2, f"{s} px", 11)
            x += s + 28
        for s, k in ((32, 5), (16, 10)):
            im = zoomed(load(f"{name}_{s}.png"), k)
            if ground:
                im = on(im, ground)
            paste(sheet, im, x + 20, y + 34 + (200 - im.height))
            d.rectangle([x + 19, y + 33 + (200 - im.height), x + 20 + im.width, y + 34 + 200], outline=RULE)
            label(d, x + 20, y + 34 + 200 + 2, f"{s} px, x{k}", 11)
            x += im.width + 48
    sheet.convert("RGB").save(OUT / "mark_sizes.png")


# 2. the favicon as it sits in a browser tab (a drawing of a tab, not a browser's picture), before and after
def tab(d, sheet, x, y, icon, scale, title):
    w, h = 240 * scale, 34 * scale
    d.rounded_rectangle([x, y, x + w, y + h + 8 * scale], radius=8 * scale, fill=WHITE)
    paste(sheet, icon, x + 12 * scale, y + 9 * scale)
    d.text((x + 36 * scale, y + 9 * scale), title, font=font(12 * scale), fill="#1F1F1F")
    d.text((x + w - 22 * scale, y + 8 * scale), "x", font=font(12 * scale), fill="#5F6368")


def favicon():
    W, H = 1180, 560
    sheet = Image.new("RGBA", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    label(d, 20, 12, "The favicon in a browser tab: a drawing of a tab with the real 16 px and 32 px renders (not a browser's picture)", 14, INK)
    for r, (words, old, new, scale, s) in enumerate((("At 16 px (an ordinary screen)", "erw-mark_16.png", "erw-favicon_16.png", 1, 16),
                                                     ("At 32 px (a screen of twice the density)", "erw-mark_32.png", "erw-favicon_32.png", 2, 32))):
        y = 44 + r * 130
        label(d, 20, y, words)
        d.rectangle([20, y + 22, 580, y + 22 + 34 * scale + 14 * scale], fill="#DEE1E6")
        tab(d, sheet, 28, y + 22 + 6 * scale, load(old), scale, "Research | ERW")
        label(d, 28 + 250 * scale, y + 30, "before", 11)
        d.rectangle([600, y + 22, 1160, y + 22 + 34 * scale + 14 * scale], fill="#DEE1E6")
        tab(d, sheet, 608, y + 22 + 6 * scale, load(new), scale, "Research | ERW")
        label(d, 608 + 250 * scale, y + 30, "after", 11)
    y = 330
    label(d, 20, y, "The same renders enlarged pixel for pixel: the old icon and the new at 16 px (x10), then at 32 px (x5)")
    x = 20
    for name, k, words in (("erw-mark_16.png", 10, "old, 16 px"), ("erw-favicon_16.png", 10, "new, 16 px"), ("erw-mark_32.png", 5, "old, 32 px"), ("erw-favicon_32.png", 5, "new, 32 px")):
        im = zoomed(load(name), k)
        paste(sheet, im, x, y + 26)
        label(d, x, y + 26 + im.height + 4, words, 11)
        x += im.width + 40
    sheet.convert("RGB").save(OUT / "favicon_tab.png")


# 3. the lockup on white, fog and cardinal
def lockups():
    a = load("erw-lockup_120.png")
    c = load("erw-lockup-on-cardinal_120.png")
    small = [load("erw-lockup_64.png"), load("erw-lockup_32.png")]
    W = 3 * (a.width + 40) + 40
    H = 60 + a.height + 60 + 64 + 80
    sheet = Image.new("RGBA", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    label(d, 20, 12, "The lockup: the bars, a gap of one quarter of their width, then ERW in Source Serif 4 at weight 600", 14, INK)
    for i, (ground, im, words) in enumerate(((WHITE, a, "On white: cardinal bars, the word in ink"), (FOG, a, "On fog"), (CARDINAL, c, "On cardinal: bars and word in white"))):
        x = 20 + i * (a.width + 40)
        d.rectangle([x, 44, x + a.width + 20, 44 + a.height + 20], fill=ground, outline=RULE)
        paste(sheet, im, x + 10, 54)
        label(d, x, 44 + a.height + 26, words)
    y = 44 + a.height + 60
    label(d, 20, y, "On white at 64 px and at 32 px tall (with its clear space)")
    paste(sheet, small[0], 20, y + 22)
    paste(sheet, small[1], 20 + small[0].width + 40, y + 22 + 32)
    sheet.convert("RGB").save(OUT / "lockup_grounds.png")


# 4. the header's left end, before and after (a drawing from the header's own measures, not a build's picture)
MENUS = ["Economics", "Grid", "Infrastructure", "Analysis", "Games", "About"]


def header(d, sheet, y, ground, mark, scale, words):
    """One strip: its words above it, then the header bar as the layout draws it (16 px side padding, 12 px above and
    under a 26 px row, a 24 px gap before the menu, the menu in 14 px text, a rule under the bar)."""
    W = sheet.width
    label(d, 20, y, words, 12)
    y += 20
    h = (12 + 26 + 12) * scale
    d.rectangle([0, y, W, y + h], fill=ground)
    d.line([0, y + h, W, y + h], fill=RULE, width=scale)
    paste(sheet, mark, 16 * scale, y + (h - mark.height) // 2)
    x = 16 * scale + mark.width + 24 * scale
    f = font(14 * scale)
    for m in MENUS:
        d.text((x, y + (h - 17 * scale) // 2), m, font=f, fill=INK)
        tw = d.textlength(m, font=f)
        tx, ty = x + tw + 5 * scale, y + h // 2 - 1 * scale
        d.polygon([(tx, ty), (tx + 6 * scale, ty), (tx + 3 * scale, ty + 4 * scale)], fill=CAPTIONS)
        x += tw + 5 * scale + 6 * scale + 20 * scale
    return y + h + 14


def headers():
    W, H = 1180, 44 + 4 * 84 + 2 * 134 + 10
    sheet = Image.new("RGBA", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    label(d, 20, 12, "The header's left end, before and after: drawn from the header's own measures (not a build's picture)", 14, INK)
    y = 44
    for ground, name in ((WHITE, "on a white page (the tool pages)"), (FOG, "on a fog page (the home page)")):
        y = header(d, sheet, y, ground, load("old-wordmark_26.png"), 1, f"Before, {name}: the E in the square, 26 px tall, ERW in Georgia in cardinal")
        y = header(d, sheet, y, ground, load("header-wordmark_24.png"), 1, f"After, {name}: the three bars and ERW in Source Serif 4 600 in ink, 24 px tall")
    y = header(d, sheet, y, WHITE, load("old-wordmark_52.png"), 2, "Before, at twice the size")
    y = header(d, sheet, y, WHITE, load("header-wordmark_48.png"), 2, "After, at twice the size")
    sheet.crop((0, 0, W, y)).convert("RGB").save(OUT / "header_before_after.png")


sizes()
favicon()
lockups()
headers()
print("written:", sorted(p.name for p in OUT.glob("*.png")))
