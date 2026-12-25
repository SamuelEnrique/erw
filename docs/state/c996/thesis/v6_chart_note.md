# Version 6 chart note (chain 996, chart maker, 25 December 2026, 01:00 UTC)

`figures.py` exits 0 on `geothermal_thesis_v6.md`: 20 figures drawn (SVG and PNG, `figures/geothermal_2026_<name>`), 1 new, 13 changed, 6 byte for byte as version 5's. Two checks are new on every run: each figure's headline is its page's headline word for word (the dagger aside), and a figure on no line of the thesis is allowed only where `WANTED` names it, with its page's "Data:" line naming its file. Every figure reads the one file its page names. I changed no thesis file, no file under `charts/`, not `sums.py`. No commit, no push.

## The "Figure:" line the thesis needs

- Page 13 has none. Under its headline: `![The investors of the 27 companies in scope: the names in two or more companies, first tier and reported](figures/geothermal_2026_investors_scope.png)`. The program prints this line on every full run until the page has it; the editor's checker then takes page 13 out of its list of pages that need no figure.
- No other line changes: the 19 lines of version 6 each name a PNG drawn in this run, on its page.

## Figure by figure

- 1 `scope_counts` (changed): the money panel's head and the subtitle now say every sum is a floor. The range (to 2,250.7; the leader's share 49.3% to 57.5%) is not drawn: the file does not hold it. It is drawn, as a fog band after the floor with its sub line marked reported, the day the file holds three rows (below).
- 3, 4, 6, 12, 15, 22 `scope_boxes`, `additions_annual`, `fervo_value`, `scope_year`, `origins_place`, `open_dates`: unchanged, byte for byte.
- 5 `wells_tests`, 10 `contracts_buyers`, 16 `fleet_operators`, 18 `tools_meets`, 21 `conditions_kind` (changed in words only): the headline is the page's whole headline, and the subtitle says which part of it the file does not hold and the figure does not draw. A blank the program words itself is now "no page says".
- 7 `capital_category`, `fervo_funding` (changed in words only): both carry the page's whole headline; each subtitle says which half it draws.
- 8 `unit_financing` (redrawn): each case has two columns, on USD 4,300 (year 1 a filled circle, year 15 an open square, joined) and on USD 4,800 (year 1 a filled diamond). Cardinal: the four covers of the headline, 1.47, 1.32, 1.22, 1.10; the case between is ink (1.34, 1.20). The 1.40 line as before.
- 9 `plant_sales` (redrawn): three groups. The three sales on four bases (cardinal: 2,519 and 4,435; agreed and not closed said in the row); apart, the mixed portfolio, light grey and in no range; the two listed companies hatched, not sales. Each row says what its price buys and why it is not a price for the geothermal megawatts alone, from the two new columns.
- 11 `impair_dated` (changed): the two maturities of debt are rows of the lower lane, each a filled ink triangle (20 November 2027, 31 March 2031), in date order with the deadlines. No cause is drawn for any event.
- 13 `investors_scope` (new; `investors_multi` is no longer drawn, its files stay): 11 names in three groups. The 7 private names in two or more companies in the first tier, solid, Nabors Industries in cardinal at 4; the public funder apart, blue, its bar broken at 12; 3 names that reach two only with the reported tier, outlined. Not drawn, and said in the subtitle: the 68 other first-tier names and the 35 names only a paper reported.
- 17 `firstcheck_table` (changed): no blocks; one list in the page's order, least money first, under one head.
- 19 `toolmakers_rows` (changed): what a named paper reported of Hephae stands whole under its row, an outlined ink square, grey words, marked reported and in no count; the foot says so. The four marks of the row above it are unchanged.

## Where a file lacks what its figure needs, or is at odds with its page (file, column, page)

1. `unit_financing.csv`, page 8: no column of the cover on USD 4,800 (the page's table has it). The figure works it as 1.40 times `debt_a_kw_at_cover_1_40_in_year_1_usd` over 4,800 (1.32, 1.20, 1.10) and fails if 1.32 or 1.10 is not the headline's. Add `cover_year_1_on_usd_4800_of_debt_times`: the program then reads it and drops the working. Year 15 on USD 4,800 is in neither the file nor the figure.
2. `scope_counts.csv`, page 1: no row of the range and no word that a sum is a floor (the figure's "floor" is the page's word). Add three rows, `what` exactly: "range of ours beside the floor: in scope, the highest step" (USD million, tier reported), "range of ours beside the floor: the leader's share, the lowest step" and "... the highest step" (per cent). The 1,969.3 of the 27 is still not in the file.
3. `investors_scope.csv`, page 13: no `sources` column and no id for a reported count (the page prints them), so the source line names `rounds_investor.csv` and no S id; nothing says Nabors Industries is a drilling contractor, so the figure marks it by name and checks its 4.
4. `plant_sales.csv`, page 9: no row of the new gas plant (USD 1,032 to 1,086; it is in `comparables_outside.csv`), so the headline's last clause is not drawn.
5. `toolmakers_rows.csv`, `reported_v6`, page 19: one cell for the whole report, not split by the page's questions (run, customer, price), so it is drawn whole and marks no column; still no column of state.
6. `firstcheck_table.csv`, page 17: `block` is still there and the page has no blocks; "least money first" holds on `private_money_with_the_reported_tier_usd_million`, not on the first-tier column (Critical Energy, 0 in the first tier, stands after Hephae).
7. `contracts_buyers.csv`, page 10: the two floors are in another file; two cells still read "megawatts not given".
8. `fleet_operators.csv`, page 16: no USD 2,519 to 3,238; that price is on page 9's figure.
9. `conditions_sums.csv`, page 21: the leader's USD 7,713 to 9,213 a kilowatt is not in it.
10. `wells_tests.csv`, page 5: the 6,200 hours are words inside one cell; the two accounts are the page's table.
11. `impair_dated.csv`, page 11: the headline names three deadlines and a loan; the file and the figure also hold two maturities. The figure is in date order, whatever the order of the page's table.

## Safe answers chosen

- One file a figure, strictly: where a headline says more than its file holds, the figure draws what the file holds and the subtitle says what is left out. No held grid's figures are drawn; press is marked reported wherever shown; the name known by report only stays apart.
- Page 13's figure is drawn though the page names none (the brief asked); the name `investors_scope` is the file's.
- The two ways to pages 1 and 8 that wait for the editor were tried on scratch copies of the files (`runs/c996/chart6/try_optional.py`, PNGs under `runs/c996/chart6/opt/`): both draw clean. With the column, page 8 is the same picture.
- Each PNG made or changed was opened and read. Mended after reading: a label that touched the next row (page 11), a foot line that ran into the next column (page 19), a year-1 label on a neighbour's mark (page 8).
- Tall for a page at full width (1,600 wide): `tools_meets` 2,852, `plant_sales` 2,284 (its headline alone takes six lines), `investors_scope` 2,262, `fleet_operators` 2,162, `toolmakers_rows` 2,089. None is taller than version 5's tallest; the composed page should set them at a column's width or let them run over.
- Scratch: `runs/c996/chart6/` (the patches, `each.sh`, `heads.py`, `heights.py`, the outputs of every run).
