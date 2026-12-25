# Version 6 in composed pages: note (chain 996, 25 December 2026, after the editor's second mend)

Check (exit 0): `geothermal_thesis_v6.pages.json: 22 top-level keys (3 new: ['conditions', 'impair', 'toolmakers']), 3016 texts, 166 ids cited, 0 fails`
Built only by `runs/c996/pages6/build_pages6.py` (a copy of pages5's script with a version 6 block and a second-mend block after it; nothing under `runs/c996/pages5/` changed). Run: `bash runs/c996/pages6/run_check.sh` (outputs `build.out`, `check.out` beside it). The thesis read is the one of commit efa864d781.

## Key by key, against version 5's file
- `about`: version 6, written 24 December 2026, pages composed 25 December 2026. `title`, `full`: unchanged.
- `niche`: head and deck call the money a floor; 91.3% of 1,154 MW; the range USD 1,898.0 to 2,250.7 million and 49.3% to 57.5%; `one.source` without 1,104 and 50.2; `sides[2]` (the drilling days as the laboratory's table gives them), `words[5]`.
- `map`: `years.text[1]` (three toolmakers that stopped, Mantle's seed reported), `tests.text` (Critical Energy, 400C Energy, the annex), boxes row 3; new `shows` (empty boxes, shared customers in the voice of who said it, what the rule does not reach, incumbents by box).
- `wells`: two cells of `two.rows`; `ladder.head` and `ladder.text[0]` (71 days for the first well, 20.1 for the sixth).
- `trends`: deck and `source` without the 50 MW ([S144] gone); `contracts[3]` reworded; `joined.rows[1]`, `[3]`; new `joined.wires`.
- `cost`: `said[0]` (USD 15,585 and 11,960 a kW; what the sum holds); the drilling days in one more text.
- `capital`: `out[0]`, `rounds.text`, `rounds.cols[6]`; new `range` (six steps, the rule for rounding shares) and `layers` (five rows, the USD 187.4 million gap).
- `investors`: rewritten on the 27 (78 names, 8 in two or more, 12 of 27 for the Department); `kinds` holds the 11 names; new `cols` and `rows`.
- `startups`: `gaps.rows` in version 6's words; `from.of[2]` (Teverra) as page 15 gives it.
- `buyers`: head, deck (the new contract alone is 34.3%; the 50 MW in one sentence, in no figure), unit, `says[0]`, `[1]`, `[3]`, `floor.text[1]` (USD 92.6), `terms.of[4]` ("approximately 1,000 MW", the filing's words); new `risk` (559 MW or more).
- `believe`: D2, D3, D7, V2, V4 and two lines of `settle` (D2: eight blocks, four sub-tranches of 99 MW). `unknown`: deck, `gave.none` (18), `shut.text` (seven sites), `of` (12 dates: the thesis's eleven and our one; Quaise's is out). `sources.deck`: 205 and 22.
- `exit`: `text[0]` (four earlier series), `source` (2.26 and reported 4.74 to one), `exits.rows` cut to the 4 rows page 16 prints, with a new `exits.note`; new `committee` (nine rows), `developer` (USD 3,640 a kW only), `insiders`.
- `first`: head, `strip`, `wells.text[0]`, `days` (the cooling pause, a third row), `buys`, `kinds.rows`; new `proofs` (ten rows of five) and `months` (Critical Energy's by its own home page [S381]).
- `return`: head, deck, `loan` (both debts, an eighth column, the guarantee, the rate as our assumption in `source`), `year.text[0]` and `none.of[0]` (approximately USD 4.7 billion, by our subtraction), `own.text`, `preferred.text`; new `downside` (six rows of seven; USD 1,750 and 1,375 respent).
- `compare`: head, deck, `note`, `sales` (three sales on four bases, Enel apart, Coso an upper bound), `ways.rows[1]`, `basis.rows[0]`, `outside` (the cooperative's budget, [S407]); new `developer`.
- `conditions`: rows 3, 4 and 8, `supplier.text` (purchases since 2019). `impair`: "may be on its site", two maturity rows (11 rows), the paper's headline against its body. `toolmakers`: head, unit, four rows, three texts, source ([S262] gone, [R32] in).

## Where the thesis disagrees with itself
The four places of the first note (page 9's lead-in, Coso's 135 MW on page 16, the drilling row of page 18, D2's parts) and the appendix's cover line are mended in the thesis as it stands. Two small ones remain:
1. The reported run: page 3 says the tool "was deployed there" and "has been used there again since"; pages 19 and 21 say "its tool ran" and "again since". The quoted words are the same on all three. The pages follow each page's own wording.
2. The revenue added: page 8 says "approximately USD 4.7 billion, by our subtraction"; page 10 says "The Google contract added USD 4.7 billion" with a dagger and "if the whole sum added is this contract's", without "approximately".

## Choices
- No further top-level key: the committee's table sits under `exit`, the proofs under `first`, the layers under `capital`. New parts are sub-keys, as version 5 added them.
- A dagger is written `[a]`, as chain 1002's file writes our calculations; a reported figure keeps "reported" and its R id and takes no `[a]`.
- The 50 MW: `trends.contracts[3]` and `buyers.says[3]` keep their place in their lists, because the drawing reads those lists by position, and now say what page 10 says (listed in the ERW's market report, the paper not readable by us, in no figure). The drawing's own bar for them is chain 1002's to remove. The dated line for them in `unknown.of` is removed.
- The count "three name a customer" is dropped from `first`: version 6 prints the names and no count.
- `exit.exits.rows` follows the 4 rows printed; the file's other 3 are named in `exits.note`, so the wording "price not read for this thesis" is gone.
- The words "about 20" for the drilling days stand on no page now; every text that had them gives 71 days and 20.1 by the laboratory's table [S365], and the company's "under 20" keeps [S323, S38].
- Left as version 5 had them, from data files and not printed in the thesis: the cards' texts under `startups` (Vesta Energy, SpaceX, DIG4GEO, Boston), `unknown.gave.rows`, `compare.rows[10]` (USD 3,780.2 million, in the appendix only).
- Long texts kept from version 5 (`niche.why.text`, `trends.joined.text`); new texts over 90 words were split.
- No thesis file, data file, `site/` or `warehouse/` file changed; no commit, no push.
