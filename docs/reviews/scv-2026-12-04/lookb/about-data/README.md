# Look B on About and Data and methods (5 December 2026)

Chain 800, window 1, sessions 13050 to 13055, branch `wip/c800-about` (from `wip/w2-c800-L20` with window 2's row 36,
`87127e13d`, then L20's newer head merged). Built locally under `scripts/buildlock.py` and read as a reviewer (the
reviewer link on, a local test token, no internal cookie) on port 3897. Production was not opened. Not landed.

## What to look at

| Page | Before (the branch's base, `88e4e26e0`) | After |
|---|---|---|
| `/about` | `about_1280_before.png`, `about_390_before.png`, `_full` | `about_1280_after.png`, `about_390_after.png`, `_full` |
| `/data` | `data_1280_before.png`, `data_390_before.png`, `_full` | `data_1280_after.png`, `data_390_after.png`, `_full` |
| A method page (`/data/methods/cost_of_power`) | `data_methods_cost_of_power_*_before*.png` | `data_methods_cost_of_power_*_after*.png` |

- **The before pictures were built without the database** (the worktree had no `site/.env.local` for the first build;
  the build allowance was three). So on the before `/about` the four counts and the lineage map read "no data", and on
  the before `/data` the Tables list reads "no data" and the Sources list has no table counts or days. Every other part
  is drawn as it was. The after pictures read the live catalogue.

## About, what changed

- The bordered frame round the page is gone (`data-about` kept).
- The four boxed counts are one line in ink, the same four expressions and window 2's labels: "92 tables with public
  rows, 20,206,241 rows, 11 publishers and 50 source reports." The counted line and its tip under it unchanged.
- Before and After: each grid's rows and the ERW's table are CostTables (one ink rule under the header, rule-colored
  lines between rows, figures right-aligned in mono, the first column bold). The cardinal edge of the After table is
  gone. A published cell (a code, a stamp) stays on one line. Before above After, each the full width, so the After
  table's unit column and ERCOT's price are no longer cut at 1280 px; on a phone each table scrolls in its own box.
- How data gets in: one numbered list in ink, the verb in weight, in place of five columns under cardinal rules.
- The lineage map's table names are unboxed; the marked ones cardinal on fog, underlined.
- Not changed: every word (window 2's rows 33 and 36), the glossary, the tool buttons of the lineage map.

## Data and methods, what changed

- The page opens on the method notes and the tables; the publishers follow the tables (the brand read's change 1).
  The index above lists the sections in that order, same words.
- Sources: the 35 publishers with a table in the list are a CostTable, the publisher bold in ink, the reports and the
  day in grey, a license written only where not every license is public (header "License, where not public"; a mix
  is written whole). The other publishers are in a Fold, "Other publishers: 171, with no table in the list above",
  with the same columns but the count and the day. Both counts come from the one list the aside counts.
- The Tables list, Access, the Python, Stata and R panels and the dictionary are unchanged.

## Method pages, what changed

- The frame: the codebook's tables under "Variables" are drawn as CostTable draws a table (no cell edges, no header
  band, the name the one bold column). The Values header keeps its hover. The note's own text was already in the
  brand (`app/tokens.css`) and is unchanged.

## Visible words (innerText of `main`: closed Folds and tips not counted; CostTable's screen-reader captions counted)

| Page | Before | After |
|---|---|---|
| `/about` | 650 measured without the database; about 733 with it (650, less the two "no data" lines, 31, plus the counts as boxes, 11, the counted line, 11, the lineage map, 64, and the kinds line, 28, measured on the after build) | 749 (18 of them the four tables' screen-reader captions; the step numbers are list markers now, not text) |
| `/data` | 4,228 measured without the database; about 6,180 with it (plus the Tables list, 1,971 words, less its "no data" line) | 3,449 |
| `/data`, the Sources section | about 3,230 (206 rows on the face) | 494 (35 rows; 171 in the closed Fold) |
| `/data/methods/cost_of_power` | 3,577 | 3,577 |

No figure changed and no count is typed: every count on these pages is computed as before.
