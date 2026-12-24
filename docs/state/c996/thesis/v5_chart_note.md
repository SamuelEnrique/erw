# Version 5 chart note (chain 996, chart maker, 24 December 2026, 22:39 UTC)

`figures.py` exits 0: 20 figures drawn (SVG and PNG, `figures/geothermal_2026_<name>`), and on every full run it checks that the 20 figure lines of `geothermal_thesis_v5.md` each name a PNG drawn in that run, on its page, and that each such page's "Data:" file is there. The thesis, `sums.py` and the data files were not touched. Every PNG was opened and read after the run that last changed it. Version 4's figures are at commit 5424f92dc3: the folder was 7.7 MB, over 3 MB, so there is no `figures_v4/`. Six of its figures are no longer drawn (`niche_scoreboard`, `map_boxes`, `fervo_gap`, `rounds_year`, `tools_ratings`, `unit_model`); their files stay, and their functions stay in `figures.py`, unregistered.

## Figures drawn (page, name, form, what is marked)

- 1 `scope_counts` (new): a strip of the 61 names in four parts, four money bars, three megawatt bars. Cardinal: Fervo's part of the in-scope bar.
- 3 `scope_boxes` (new): four boxes with every name; the annex in a dashed frame beneath. Three marks by form: filled ink square (core), open grey square (in scope, not proven), open grey diamond (annex). Cardinal: Build and run the wells.
- 7 `capital_category` (redrawn): the 10 rows in the total, then the two named and not added, hatched. Cardinal: Fervo's two rows.
- 7 `fervo_funding` (new): the cash against both bounds of the cost left; the loan's first part and supplier commitments hatched. Cardinal: the cash, with a line down.
- 8 `unit_financing` (new): upright dot plot of three cases, year 1 a filled circle, year 15 an open square; the 1.40 an ink line named on the chart. Cardinal: the two year-1 covers of the headline.
- 11 `impair_dated` (new): time line of 1 September to 24 December 2026 in three lanes; the three events of 3.0 or more as dots on their day (cardinal), the 14 as a band over their span, the paper as an open diamond, three deadlines as ink squares (June 2028 past a break, not to scale). No cause drawn or written.
- 12 `scope_year` (new): columns by year, Fervo blue and the others grey, the reported tier outlined; the annex in its own hatched panel beneath. 2026 marked by label and tick, no red bar.
- 13 `investors_multi`, 15 `origins_place`, 17 `firstcheck_table`, 9 `plant_sales` (redrawn: new words, counts or headline; form as in version 4).
- 18 `tools_meets` (new): one row a well, the rock at rest a circle and what the tool met a diamond, joined; one mark and "no page gives what the tool met" where no page gives it; the makers' ratings beneath, each a line ending in a cap. Cardinal: the two tool figures of the headline.
- 19 `toolmakers_rows` (new): matrix of 10 companies by 4 cells; filled square (a page says it), open circle (no page says), crossed square (not readable by us). Cardinal: the price column's head and count.
- 4 `additions_annual`, 5 `wells_tests`, 6 `fervo_value`, 10 `contracts_buyers`, 16 `fleet_operators`, 21 `conditions_kind`, 22 `open_dates`: drawn again, byte for byte as in version 4.

## Where a file and its page disagree, or a column is missing

1. Page 1, `scope_counts.csv`: no row for the 22 "left out" (drawn as 61 less 28 less 11). Its rows 1,012.6 and 1,898.0 give 53.35%; the page says 53.3%, so the share stands only in the headline.
2. Page 3, `scope_boxes.csv`: no annex row, names or sum ("the annex is in no row"), though the figure line says "the annex apart". Read from `map_segments.csv` behind `ANNEX_ON_MAP`. In that file `on_the_map` is "no" for Oriah Geothermal, Exceed Geo Energy and Invenergy Geothermal Development, which `scope_boxes.csv` and the page count in a box.
3. Page 7, `capital_category.csv`: `in_the_page_table` is yes for 12 rows (its head: "the 12 rows of page 7's table"); the page's table has 11, Bedrock Energy being in a sentence only. The page's "Data:" line names this file alone; its second figure is drawn from `fervo_funding.csv`.
4. Page 8, `unit_financing.csv`: no column of own money a kilowatt and not the headline's "79.5%" (both in `unit_loan.csv`). Neither is drawn.
5. Page 11, `impair_dated.csv`: day and magnitude for 3 of the 14 events only; no row for the loan ("a loan that has not closed"; 30 September 2027 is in the text). The loan is not drawn.
6. Page 12, `scope_year.csv`: no core column ("USD 1,876.0 million in the core") and not "58 rows" (`rows_counted` adds to 30). The figure's headline keeps 1,898.0 and 562.5.
7. Page 18, `tools_meets.csv`: no rating column, and temperatures are words, read by pattern. Ratings come from `tools_ratings.csv` behind `RATINGS_BESIDE`.
8. Page 15, `origins_place.csv`: no column marks the 25 in scope (`scope` is "edge" for the annex too). Status is read from `map_segments.csv` behind `ORIGINS_STATUS`.
9. Page 13, `investors_multi.csv`: not the "108 names" (in `rounds_investor.csv`).
10. Page 9, `plant_sales.csv`: no row for "a new gas plant at USD 1,032 to 1,086 per kW". Not drawn.
11. Page 10, `contracts_buyers.csv`: not the "floors of USD 90.3 and USD 83.3 per MWh" (in `contracts_floor.csv`). Not drawn.
12. Page 16, `fleet_operators.csv`: not "USD 2,519 to 3,238 per kW" (in `plant_sales.csv`).
13. Page 21: the figure is named `conditions_kind` and drawn from `conditions_sums.csv`; the headline's "USD 7,713 to 9,213 a kilowatt" is not drawn.
14. Page 5: the headline's "6,200 hours" is words under a row with no bar. Page 17, `firstcheck_table.csv`: a cell still says "ratings on page 11" (now page 18); not drawn.

## What the brand asks that the proofs do not do

- Source Serif 4 and IBM Plex are not on this machine: DejaVu Serif and Segoe UI stand in.
- "Grid lines horizontal only": vertical reference lines on `fervo_funding` (the cash), `impair_dated` (the day of writing) and `conditions_kind`.
- One thing in cardinal: pages 6, 8, 11, 15, 18 and 21 mark two or three, as their headlines name them. Fervo is cardinal on pages 1 and 7 and blue on page 12.
- One data file a figure: three figures read a second file, each behind a switch (items 2, 7 and 8).
- No hover card, no keyboard path, no table under the chart, no redraw for a phone; `tools_meets` is 3,700 pixels tall.
## After the mend (24 December 2026, 23:17 UTC)
`figures.py` exits 0 on the editor's mended thesis and files (20 figures, 20 figure lines), and every figure reads one file: the three switches are off. Twelve PNGs changed and each was opened and read: `scope_counts`, `scope_boxes`, `capital_category`, `fervo_funding`, `unit_financing`, `plant_sales`, `impair_dated`, `scope_year`, `investors_multi`, `origins_place`, `tools_meets`, `toolmakers_rows`; `firstcheck_table` came out byte for byte the same (its two changed cells are not drawn). Items 1, 2, 5, 6, 7 and 8 above and item 3's twelfth row are mended by the editor's columns and no longer stand. What is new on the page: 27 in scope and the 28th (Endurance Energy) as an open ink circle with "reported, in no count" on pages 1 and 3; page 7's two sums on Cape Station's 499 MW; page 11's 14 events each on its day and magnitude, the three of 3.0 or more in cardinal, and the loan's date as an open square, no cause drawn or written; page 12's core apart from the not proven; page 18 from the numeric columns, 2,852 pixels tall (from 3,700). Safe answers chosen: a sale is one day and one price, so `plant_sales.csv`'s five rows are four sales, two not closed; a cell that starts "not readable by us" is counted apart from "no page says" on page 19.
Still at odds: (a) page 1, `scope_counts.csv`: its reported row does not say that 2,032.3 takes in the 28th company, and 1,969.3 for the 27 is in no row; the label follows the page's table as it stood in the working tree at 23:13 UTC, where another session was still editing the thesis. (b) Page 8, `unit_financing.csv` has no column of own money a kilowatt (it is in `unit_loan.csv`): not drawn. (c) Page 13, `investors_multi.csv` holds neither the 108 names nor the 36 companies of its basis: the subtitle takes "24 in scope, the 28th and the annex's 11" from the page. (d) Page 18: at 1,600 by 2,852 pixels `tools_meets` fills one page only at about three quarters of the text's width. (e) Page 19, `toolmakers_rows.csv` has no column of state: a mark is read from its cell's first words. (f) Page 12: the core's grey and the not proven's grey differ by tone alone. Items 9 to 14 above stand as written (the gas plant of page 9, the floors of page 10, page 16, page 21's second half, page 5).
