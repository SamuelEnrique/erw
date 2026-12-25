# Version 7 in composed pages: note (chain 996, 25 December 2026)

Check (exit 0): `geothermal_thesis_v7.pages.json: 24 top-level keys (5 new: ['conditions', 'impair', 'toolmakers', 'committee', 'suppliers']), 3537 texts, 183 ids cited, 0 fails`
Built only by `runs/c996/pages7/build_pages7.py`: it loads version 6's pages file and writes again, key by key, what version 7 says otherwise (nothing under `runs/c996/pages6/` changed). Run: `bash runs/c996/pages7/run_check.sh` (outputs `build.out`, `check.out` beside it). The thesis read is the one of commit bc0185a7bd. No file names a page of the thesis by number.

## Key by key: the pages of version 7 it says, and what changed against version 6's file
- `about`: version 7, the day, the two new keys. `title`, `full`: unchanged. `sources`: 222 sources.
- `niche` (pages 1 and 2): `deck[2]` gives the range as version 7 words it (reported in part); `inside` has 19 entries, `committee` before `exit` and `suppliers` before `first`.
- `map` (page 3): `years.text[0]` (the other boxing: 94.6%; 66.3% and 19.0%), `years.none`, `tests.text[0]` and `[1]`, `shows.text[0]` and `[1]` (the lines of the modelled well; the run in the paper's voice).
- `trends` (page 4): `joined` head, text, two rows and `wires` (36, 466 and 550 make 1,052, two short of 1,054; 552 or 555); new `account`, the megawatts by contract, block and wire (7 columns, 8 rows, and `planned` for the 100 MW apart); `contracts[3]` is empty.
- `wells` (page 5): head and source in the blank's wording; `two.rows` has three rows (the row on tremors is not on the page); new `plant`, the plant the pilot feeds by month of 2025 (12 rows).
- `committee` (page 6, new): see below. `exit.committee` holds the same nine rows.
- `exit` (pages 7 and 17): `insiders.text[0]`, `developer.text`, `exits.note`; new `votes` (awards outside the shares, Class B's votes).
- `capital` (pages 8 and 13): `gap` head and texts on both costs of Phase II; new `bridge` (4 columns, 13 rows); `range` has 8 rows, the seventh a labelled line in no total and the eighth printed once and no floor; two rows of `layers` (sums not drawn).
- `cost` (pages 8, 20 and 23): deck, `said[1]` and `said[2]` (no short seller's USD 5,000; the two routes to a well's cost).
- `return` (page 9): head and deck (1.10 times; 7.6% to 11.2% after tax); `loan`, `preferred`, `tax`, `downside` reworded; new `aftertax` (3 rows, 4 returns each).
- `compare` (page 10): head, deck, `ways.rows[1]`; `rows[2][3]` is the text "317.5 and 219.5"; new `developer.nabors`.
- `buyers` (pages 11 and 17): head, deck (37.6% of 1,054 MW under contract; 34.3% of the table's 1,154), `says[0]`, `terms`, `floor`, `risk`; `says[3]` is empty.
- `impair` (page 12): the three earthquake rows carry no depth or bearing; `text[0]` as the page says it.
- `investors` (page 14): the Department at 14 of the 27 (deck, `kinds`, `rows[0]`, `text[3]`); Nabors's holding in the exhibit's words; new `public` (the 14 by who names them) and a fifth pair of `text` (17 of 30 rows name an investor).
- `startups` (pages 15 and 16): cards of Sage and Eden, `last` for Hephae and GA Drilling, `shortNote`, two cells of `from.of`, `cols[3]`.
- `suppliers` (page 18, new): see below. `first.proofs` holds the same ten rows.
- `first` (pages 19 and 20): deck (USD 9.8 million of awards and selections); new `public` and `people` (4 columns, 10 rows); `heat` draws Ozark at 200; `wells.text`, `leads.text`, `months.text`.
- `toolmakers` (page 21): head, four cells, the three texts. `believe` (page 22): `D3`, `V1`, `V2`. `conditions` (page 23): rows 2, 3, 7 and 8, `supplier.text[3]`, `allin.text[1]`, `close`.
- `unknown` (page 24): 14 dates in `of` (13 of the thesis and our own count; two new, the workshop and the 18 tools, both `decision`); `gave.none` is the page's own list of 24; `shut.text[2]`.

## New keys
- `committee`, modelled on `conditions`: `head`, `deck` (2), `title`, `unit`, `legend` (ink, red-line), `cols` (5), `rows` (9), `text` (one pair), `source`, `close`. The last column names composed pages by their label in `niche.inside`.
- `suppliers`, modelled on `toolmakers`: `head`, `deck` (2), `title`, `unit`, `legend` (ink, red-line, line, dash), `cols` (5), `rows` (10), `text` (four pairs), `source`, `close`.
- New sub-keys, each in the shape of the table beside it: `trends.account` (on `trends.joined`), `wells.plant`, `capital.bridge` (on `capital.gap`), `return.aftertax` (on `return.cases`), `investors.public`, `first.people` and `first.public` (on `first.teams`), `exit.votes`, `compare.developer.nabors`.

## What chain 1002's drawings must change
- Draw two more pages, from `committee` and `suppliers`, and list them from `niche.inside`; `exit.committee` and `first.proofs` stay, so nothing drawn from them breaks.
- Megawatts: 1,054 under contract and 100 planned are drawn apart. The fourth contract's bar and label go: `trends.contracts[3]` and `buyers.says[3]` are empty.
- `investors`: the Department's bar is 14. `first.heat`: Ozark's mark is at 200°C. `wells.two`: three rows. `capital.range`: the seventh row is no step (its cells are "no part of it" and "no share"). `compare.rows[2][3]` is text, not a number. `unknown.of`: 14 dates.
- The new tables are theirs to draw or to leave: `trends.account`, `wells.plant` (12 bars), `capital.bridge`, `return.aftertax`, `investors.public`, `first.people`.

## At odds, and choices made unattended
- The thesis's megawatts: 36, 466 and 550 make 1,052 against 1,054, as it says itself; the file repeats it and reconciles nothing.
- `charts/geothermal_2026_ormat_fervo.csv` keeps 536.9 for the leader's debt and preferred interests; the thesis prints only its parts, 317.5 and 219.5, so the cell gives the parts.
- By `thesis/v7_chart_note.md` the figure of page 8 draws Phase II at USD 5,500 a kilowatt only (`fervo_funding.csv`); the page's table has both costs, and `capital.bridge` holds both columns, `capital.gap.lines` the drawn one.
- Three card texts held words that stand in neither the thesis nor the cards file (a founder's earlier company, an earlier employer and its rocket): removed. "DIG4GEO" and "Boston" stand in the cards and companies files and not in the thesis's text: kept, as version 6 had them.
- Version 6's 50 MW of Quaise's for Google is nowhere in version 7: the two cells are left empty, not worded as a blank, since the thesis says nothing of it.
- Nine texts I wrote run past 95 words (the longest 115); each is the thesis's sentence and was not cut further.
- The check passes a figure that stands anywhere in the thesis, so it cannot tell a figure moved to another sense; each text above was read against its page, and the reading list is `runs/c996/pages7/sweep.out`.
