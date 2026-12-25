# Version 6 in composed pages: note (chain 996, 25 December 2026)

Check (exit 0): `geothermal_thesis_v6.pages.json: 22 top-level keys (3 new: ['conditions', 'impair', 'toolmakers']), 3026 texts, 167 ids cited, 0 fails`
Built only by `runs/c996/pages6/build_pages6.py` (a copy of pages5's script with a version 6 block after it; nothing under `runs/c996/pages5/` changed). Run: `bash runs/c996/pages6/run_check.sh` (outputs `build.out`, `check.out` beside it).

## Key by key, against version 5's file
- `about`: version 6, written 24 December 2026, pages composed 25 December 2026. `title`, `full`: unchanged.
- `niche`: head and deck call the money a floor; 91.3% of 1,154 MW, 1,204 with the 50 MW (reported [R33]); the range USD 1,898.0 to 2,250.7 million and 49.3% to 57.5%; `one.source` without 1,104 and 50.2; `sides[2]`, `words[5]`.
- `map`: `years.text[1]` (three toolmakers that stopped, Mantle's seed reported), `tests.text` (Critical Energy, 400C Energy, the annex), boxes row 3; new `shows` (empty boxes, shared customers, what the rule does not reach, incumbents by box).
- `wells`: two cells of `two.rows` (a blank reworded; the seismicity cell).
- `trends`: deck, `contracts[3]` and `source` (Quaise's 50 MW reported, [S144] gone); `joined.rows[1]`, `[3]`; new `joined.wires`.
- `cost`: `said[0]` (USD 15,585 and 11,960 a kW; what the sum holds).
- `capital`: `out[0]`, `rounds.text`, `rounds.cols[6]`; new `range` (six steps) and `layers` (five rows, the USD 187.4 million gap).
- `investors`: rewritten on the 27 (78 names, 8 in two or more, 12 of 27 for the Department); `kinds` holds the 11 names; new `cols` and `rows`.
- `startups`: `gaps.rows` in version 6's words; `from.of[2]` (Teverra) as page 15 gives it.
- `buyers`: head, deck, unit, `says[1]`, `says[3]`, `floor.text[1]` (USD 92.6), `terms.of[4]` (1,000 MW); new `risk`.
- `believe`: D2, D3, D7, V2, V4 and two lines of `settle`. `unknown`: `gave.none` (18), `shut.text` (seven sites), `of[11]`. `sources.deck`: 205 and 23.
- `exit`: `text[0]` (four earlier series), `source` (2.26 and reported 4.74 to one), `exits.rows` cut to the 4 rows page 16 prints, with a new `exits.note`; new `committee` (nine rows), `developer`, `insiders`.
- `first`: head, `strip`, `wells.text[0]`, `days` (the cooling pause, a third row), `buys`, `kinds.rows`; new `proofs` (ten rows of five) and `months`.
- `return`: head, deck, `loan` (both debts, an eighth column, the guarantee), `own.text`, `preferred.text`; new `downside` (six rows of seven).
- `compare`: head, deck, `note`, `sales` (three sales on four bases, Enel apart, Coso an upper bound), `ways.rows[1]`, `basis.rows[0]`, `outside` (the cooperative's budget, [S407]); new `developer`.
- `conditions`: rows 3, 4 and 8, `supplier.text` (purchases since 2019). `impair`: "may be on its site", two maturity rows (11 rows), the paper's headline against its body. `toolmakers`: head, unit, four rows, three texts, source ([S262] gone, [R32] in).

## Where the thesis disagrees with itself
1. Page 9: the lead-in to the table says "the file's five sales"; the headline and the deciding line say "three sales of operating geothermal plant on four bases" with "a mixed portfolio apart". The pages follow the headline.
2. Page 16 says Coso's "net capacity is 135 MW by their buyer"; page 9's table says "by the seller's annual report for 2023" [S351]. The pages follow page 9.
3. Page 18, six-kinds table, the drilling row: one cell says "drilling days cut from 71 to under 20 with the oilfield's own bits [S323, S38]", the next "its days fell from 71 to about 20 on contractors' rigs [S365]"; the appendix works with 20.1. Both are kept, each with its sources.
4. Not joined: page 20, D2, "four parts of 99 MW from 2028"; page 10 "in eight blocks" and page 20, V1, "the eight blocks".
5. Appendix, cover line: "in year 15 with revenue 2% a year lower each year ... = 1.02; on 4,800, 1.32" reads as that case's cover on USD 4,800; page 8's downside table gives 0.91 for it, and 1.32 is the flat case.

## Choices
- No further top-level key: the committee's table sits under `exit`, the proofs under `first`, the layers under `capital`. New parts are sub-keys, as version 5 added them.
- A dagger is written `[a]`, as chain 1002's file writes our calculations; a reported figure keeps "reported" and its R id and takes no `[a]`.
- Quaise's 50 MW stays a fourth contract line, marked reported and outside the 1,154 MW.
- The count "three name a customer" is dropped from `first`: version 6 prints the names and no count.
- `exit.exits.rows` follows the 4 rows printed; the file's other 3 are named in `exits.note`, so the wording "price not read for this thesis" is gone.
- Left as version 5 had them, from data files and not printed in the thesis: the cards' texts under `startups` (Vesta Energy, SpaceX, DIG4GEO, Boston), `unknown.gave.rows`, `compare.rows[10]` (USD 3,780.2 million, in the appendix only).
- Long texts kept from version 5 (`niche.why.text`, `trends.joined.text`); new texts over 90 words were split.
- No thesis file, data file, `site/` or `warehouse/` file changed; no commit, no push.
