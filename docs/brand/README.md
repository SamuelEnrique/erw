# The ERW mark

**Since 4 December 2026 (chain 810, session 12601): the mark is the three bars.** Samuel's ruling of 30 November 2026: the three bars from the character's chest, with no circle and no square around it, in the proportions he approved on the poster and the pitch deck. The rules are in `docs/brand.md`, section 8; the sheet, and every place the old E is still drawn, are in `docs/brand/mark-2026-12-04.md`.

In a 100 by 100 box: three bars, left edges at x = 10, tops at y = 13, 41.5 and 70, each 17 high, widths 80, 56 and 80, corner radius 2.72. Cardinal (#8C1515) on white or fog; white on cardinal; ink (#2E2D29) for one-color use. The lockup sets "ERW" in Source Serif 4 at weight 600, in ink, a quarter of the bars' width after them. All are plain SVG with no external assets (the word is outlines), written by `docs/brand/mark-2026-12-04/build_mark.py`.

| File | Use |
|---|---|
| `erw-mark-bars.svg` | The mark alone, cardinal, no ground (`motion/src/Frame.tsx` draws the same geometry) |
| `erw-mark-bars-ink.svg` | The mark in ink, for one-color use |
| `erw-mark-bars-on-cardinal.svg` | The mark in white on a cardinal ground |
| `erw-lockup.svg` | The bars and "ERW": the site header (`site/components/Wordmark.tsx` inlines the same geometry and outlines) |
| `erw-lockup-on-cardinal.svg` | The lockup in white on a cardinal ground |
| `erw-favicon.svg` | White bars on a cardinal tile: the site's favicon (`site/app/icon.svg` is this file) |

## Retired on 4 December 2026, kept

Session 25. An original mark, drawn for the ERW: a cardinal (#8C1515) square whose white stem and three bars of 14, 11 and 17 units form an E that is also a small bar chart, the warehouse's two jobs in one letter. The wordmark sets "ERW" in Georgia beside it. Both are plain SVG with no external assets.

| File | Use until 4 December 2026 |
|---|---|
| `erw-mark.svg` (retired) | The mark alone: the site's favicon (`site/app/icon.svg`), the chart corner mark (`warehouse/analysis/style.py` draws the same geometry) |
| `erw-wordmark.svg` (retired) | The mark and "ERW": the site header (`site/components/Wordmark.tsx` inlined the same SVG) |

Emails draw the same geometry in HTML (`warehouse/news/email_digest.py`, `WORDMARK_HTML`), because mail clients strip inline SVG. The emails and the weekly charts still draw the retired E: they are listed in `docs/brand/mark-2026-12-04.md` for a later landing.
