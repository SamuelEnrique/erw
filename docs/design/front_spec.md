# The front page: the spec

Samuel's spec of 24 December 2026, saved word for word by chain 1001 before anything was drawn, so that other chains can read it. The page is built on `wip/c1001-front` at `site/app/design/front`. Nothing lands without his pick.

**What binds.** On that branch the design rules of `docs/brand.md` of 12 October 2026 (a white page, one accent, six sizes) do not bind; this spec does. It follows the look of Samuel's own Energy Intelligence thesis. He is reviewing a mockup of it made in chat; where his word on the mockup differs from this file, his word wins and this file is changed.

**Why.** Samuel's word on the last round, 22 and 23 December 2026: the three home pages were "amateurish" in overall look. "Improve this, take it as far as it can possibly go." Beautiful, interactive, engaging, informative, authoritative, and not something that looks made by Claude.

## Idea

The home page is the front page of a newspaper of record for the US energy system. White paper, ink hairline rules, columns. No cards, no rounded corners, no shadows, no gradients, no grid of icons in circles.

## Type

- Source Serif 4 for display (600 to 700, optical sizing on, tracking about -0.02em, line height 1.0 to 1.1) and for decks.
- IBM Plex Sans for text.
- IBM Plex Mono for figures and table names.
- Kickers in small caps, cardinal, 16px, 600.

## Color

| Name | Value | Use |
|---|---|---|
| paper | `#FFFFFF` | the page |
| ink | `#2E2D29` | text, rules, the one dark picture panel |
| cardinal | `#8C1515` | the accent |
| fog | `#F7F3EA` | bands |
| rule grey | `#D9D3C5` | hairlines |
| teal | `#175E54` | from the thesis |
| plum | `#620059` | from the thesis |
| poppy | `#E98300` | from the thesis |
| sky | `#6FB1C9` | from the thesis |

One dark picture panel, in ink.

## Order

1. **Edition strip.** The three-bar mark, the date, tables and rows from `tables.json`, "Every number has a source".
2. **Masthead.** "Energy Research Warehouse" centered in cardinal serif, `clamp(34px, 5.6vw, 82px)`; an italic one-line description on the left; an Ask box on the right; a 3px and a 1px rule; the sections centered under them.
3. **Lead.** On the left third: a kicker, a 50px headline that states a finding computed from last week's data, a 19px serif deck with numbered note marks, and the six largest exchanges ranked with thin bars, the first in cardinal. On the right two thirds, an ink panel: the map, each exchange a line of moving dots along an arc whose width follows megawatts, a filled dot for a region sending more than it takes and a ring for the reverse, and under it the week's demand line as a scrubber with a playhead, a readout and play or pause.
4. **A fog band.** The fourteen price board series in a ruled grid: name, where, value in 26px serif, unit, a sparkline ending in a cardinal dot, the weekly move with a plain triangle in ink, the date.
5. **Two features split by a column rule.** A year of hourly prices at three hubs as calendar strips, 365 columns by 24 rows, below zero in teal then fog, sand, orange, cardinal, ink, with a hover readout; and one day's generation as stacked areas beside a table of GWh and shares.
6. **"Inside the warehouse".** The tools as a newspaper index in four groups, serif names, one plain line each.
7. **A fog colophon with a cardinal band under it.** Numbered sources and methods, one confession in ERW's voice, a corrections line, the ERW one-line description, a place for the designer's character.

## Rules

- A chart's title says plainly what the reader is looking at. A headline states a finding with its number.
- Every number is computed from files, none typed.
- Held grids are never shown.
- Up and down are never colored good or bad.
- Motion only where it is the data; with reduced motion the finished picture shows.
- It works at 390px.
