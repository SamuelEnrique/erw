# Version 8 in composed pages: note (chain 996, 29 December 2026)

Check (exit 0): `geothermal_thesis_v8.pages.json: 24 top-level keys (5 new: ['conditions', 'impair', 'toolmakers', 'committee', 'suppliers']), 4027 texts, 201 ids cited, 0 fails`
Built only by `runs/c996/pages8/build_pages8.py`: it loads version 7's pages file and writes again, key by key, what version 8 says otherwise (nothing under `runs/c996/pages7/` changed). Run: `bash runs/c996/pages8/run_check.sh` (outputs `build.out`, `check.out`, `sweep_v8.out`, `changed.out`, `long_v8.out` beside it). Version 7's file against version 8's thesis also exits 0 (`check_v7_on_v8.out`): no figure or id was gone, so the work was wording and additions. No file names a page of the thesis by number.

## Key by key: what changed against version 7's file
- `about`: version 8 and the days. `title`, `full`, `cost` (but one label, "the eight blocks it calls Cape Google 400"): unchanged. `sources`: 235 sources, 26 papers. `niche` (pages 1 and 2): `deck[1]` and `one.source` (two buyers hold 80.4%; each reported round in its year; the 100 MW "planned"); `sides` names the preprint for what it is.
- `map` (page 3): 68 names tested and 29 left out (`unit`, `tests`, `years.text[1]`, `tests.rows[6]`); `source` with the four sources of candidates; `shows.text` has four texts, the last on the candidates.
- `trends` (page 4): `joined` head and text (the stages are the company's, the join to 1,054 MW ours); a third text in `joined.wires` (where the blocks stand); `account` texts and two cells (336 and 124, our subtractions).
- `wells` (page 5): the preprint named; `two.text` has four texts (the two records not read; the press, reported [R34], [R36]); `plant.text` (22.2 MW in January; no annual report cited).
- `committee` (page 6) and `exit.committee`: the loan's cover is 0.72 times in the worst case; the cash row gives both sums of ours at both costs; `text[0]` adds the 5-year class.
- `exit` (pages 7 and 17): `source` (2.26 to one; 4.74 times, reported), `developer.text` (the two figures a kilowatt are not one measure), a last text (one listing shows no second).
- `capital` (pages 8 and 13): head and deck; `gap` and `bridge` relabelled (our sum on one assumption; the bound that cannot hold, kept for the span); `range` has 9 rows (the second new, the converted floor); `layers` (the reported holder's name).
- `return` (page 9): head, deck, `loan`, `downside` (a fifth text; the last row's last cell), `aftertax` (5 rows, 6 texts: the tax class).
- `compare` (page 10): `sales.text` has five texts (Blue Mountain on two bases); `ways.rows[1]`, `developer` in the exhibit's own words.
- `buyers` (page 11): head, deck, `says[1]`. `impair` (page 12): head, `deck[1]`, one sentence gone from `text`.
- `investors` (page 14): `text[0]` (the exhibit's words; the sale of USD 27.1 million), `text[4]` (8 of the 13, reported). `startups` (pages 15 and 16): `from.note`, `whereText`, `last` for GreenFire.
- `suppliers` (page 18): head, deck, `text[0]`, `text[1]`, `close`, `source`. `first` (pages 19 and 20): `heat` head and a fifth text (the incumbents today), `teams.text`, `days.text[2]`, `proofs`, `months` (GreenFire 55, before Criterion 57), `public.text`.
- `toolmakers` (page 21): `unit`, `deck[1]`, one cell of people, two texts, `close`. `believe` (page 22): head, deck, `D1`, `D3`. `conditions` (page 23): head, rows 1 and 7, `supplier.text` has five texts (the median Series B, 97.0).
- `unknown` (page 24): `gave.none` is the page's list of 29; `shut.text` all three.

## New sub-keys (no new top-level key: version 8 has no new page)
- `map.candidates`: `head`, `text` (2), `cols` (4), `rows` (8), `leftCols` (2), `left` (7 rows, counts as numbers), `source`.
- `capital.uses`, on `capital.bridge`: `head`, `text` (4), `title`, `unit`, `cols` (6), `rows` (8 quarters, cells as text, a minus sign for short), `apart` (3 sources in no quarter), `source`.
- `return.ownmoney`, on `return.aftertax`: `head`, `text` (2), `title`, `unit`, `cols` (6), `rows` (2), `source`.
- `buyers.held` (megawatts by buyer: `cols` 4, `rows` 7), `compare.sales.bases` (`cols` 8, `rows` 6), `investors.named` (`cols` 4, `rows` 6), `startups.reported` (`cols` 3, `rows` 2).
- `suppliers.where` (`cols` 4, `rows` 7), `suppliers.call` (`cols` 3, `rows` 7), `first.kinds.counted` (`cols` 4, `rows` 6), `conditions.fleet` (`cols` 3, `rows` 5, `text` 2). There is no key for which version 8 has nothing; the empty cells of version 7 (`trends.contracts[3]`, `buyers.says[3]`) stay empty.

## What chain 1002's drawings must change
- `map.tests`: the left-out count is 29. `capital.range`: 9 rows, the eighth the labelled line in no total. `first.months`: GreenFire's bar is 55 and stands before Criterion's. `return.aftertax`: 5 rows.
- `capital.gap`: the sum that stands is the one on the assumption (1,401.3 left to cost, cash 515.2 over); the bound (2,378.7; 462.2 short) is the pale one. `gap.lines` keeps its 12 rows and numbers; only labels changed.
- `compare.sales.names` keeps Blue Mountain's first basis, 4,435; the second, 4,032, is in `sales.bases` only.
- New tables to draw or to leave: `capital.uses` (two lines of cash by quarter, one passing zero), `buyers.held` (bars), `return.ownmoney`, `conditions.fleet`, and the seven others above.

## At odds, and choices made unattended
- The megawatts: 36, 466 and 550 make 1,052 against 1,054, as the thesis says itself. Its page 24 still counts 13 dated questions; `unknown.of` keeps version 7's 14 dates.
- `buyers.held` is built from page 11: `contracts_buyers.csv` holds 511, 336 and 80.4% in three columns ending `_v8`, each called ours, and in no row of its own. (The three places where `thesis/v8_chart_note.md` found a file at odds with its page were mended with the thesis before this file's last build; that build also took page 3's last wording, "the abstracts submitted for the workshop", by the orchestrating session's hand.)
- The thesis cites no R35 (its note says the paper was left out); none is cited here. The sale of USD 27.1 million stands on pages 17 and 23 of version 8 and no longer on page 14: `investors.text[0]` keeps it with [S330].
- Heads follow version 8's shorter claims where the headline changed (`capital`, `return`, `buyers`, `impair`, `suppliers`, `first.heat`, `conditions`); `first.proofs.head` keeps "hours, a price or a second customer", which the table still shows.
- 24 texts run past 95 words (`long_v8.out`), version 7's among them; each of mine is the thesis's own passage, and the longest were split into two texts. The check passes a figure that stands anywhere in the thesis, so each text written was read against its page: `runs/c996/pages8/read_list.out` (235 phrases, 226 found word for word and 9 read by eye) and `changed.out` (604 paths).
