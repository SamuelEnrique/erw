# Version 4 chart note (chain 996, chart maker, 24 December 2026, 20:23 UTC)

`figures.py` exits 0: 18 figures drawn (SVG and PNG, names `figures/geothermal_2026_<name>`), and it checks on every full run that the 17 figure lines of `geothermal_thesis_v4.md` each name a PNG drawn in that run. The thesis and `sums.py` were not touched. Every PNG was opened and read after the last run.

## Figures drawn (page, name, form, what is marked)

- 1 `niche_scoreboard`: ranked bars, mended to 14 core of 36. Cardinal: Fervo's part of the core bar.
- 3 `map_boxes`: seven boxes, now with every company's name. Core: filled ink square, heavier type; edge: open grey square, grey type. Cardinal: Build and run the wells (67.8%).
- 4 `additions_annual`, 5 `wells_tests`, 6 `fervo_value`, 7 `capital_category`, 12 `origins_place`, 14 `fleet_operators`, 16 `contracts_buyers`, 20 `open_dates` (page 19 in version 3): drawn again from version 4's files, form as in version 3.
- 8 `rounds_year`: columns by year stacked by who (Fervo blue, other core grey, edge light grey); reported tier outlined. No red bar: 2026 is marked by its label and tick in cardinal.
- 9 `investors_multi`: three groups; the two public funders (the US Department of Energy and ARPA-E) apart from investors, in blue, the 16 broken at the investors' scale and written. Cardinal: Nabors.
- 10 `firstcheck_table`: the page's blocks A and B, a matrix of four marks a row (round on an open page, sum in USD, reported round, public award), bars for first tier (cardinal), reported (outlined) and awards (thin blue). No row is only words.
- 11 `tools_ratings` (new): ceilings. Ink line at 175 C; a stated rating is a line from 175 C up to a thick cap, a design aim dashed; wells measured (228 to 238 C) as cardinal dots on a fog band.
- 15 `plant_sales`: price a kW of the five sales, with price over EBITDA now under each name. Cardinal: lowest and highest.
- 17 `unit_model`: dot plot of the six cases, from version 4's file. Cardinal: the two returns of the headline.
- 19 `conditions_kind` (new): three panels of wells a year by five price lines, bars nested by share won. Cardinal: the headline's 5.3 and 84.4.
- 7 `fervo_gap` (drawn as an extra; page 7's second figure line since the mend): cash against three whole costs of the 466 MW, the cost left, and the loan and supplier commitments hatched. Cardinal: the cash, with a line down through the costs.

## Where a file and its page disagree, or a column is missing

1. Page 3, `map_boxes.csv`: no column of names (the page's table has "Which (e = edge)"). Names are read from `map_segments.csv`, a second file for one figure, checked box by box; `MAP_NAMES = False` turns them off. `map_segments` rows add to 1,528.9 for Build and run the wells; `map_boxes` and the page say 1,528.8.
2. Page 7, `capital_category.csv` (the page's "Data:" line): nothing of "its cash covers 58.8% to 74.8%"; that is in `fervo_gap.csv`, named only in the text. The page's figure keeps its subject, the capital of twelve months.
3. Page 8, `rounds_year.csv`: `with_the_reported_tier_usd_million` is on the older basis, 121.3 (2021), 280.0 (2022), 39.7 (undated), where the page's table says 123.3, 282.6, 35.2; no whole-row reported column. The outline is drawn only for the years whose two bases agree. The yearly rows add to 2,255.8 and 1,875.9 against the headline's 2,255.9 and 1,876.0 (rounded apart).
4. Page 9, `investors_multi.csv`: no flag for a public funder (read from the words of `kind_of_money`); the "106 names" are in `rounds_investor.csv`, so the figure's headline keeps the 12 and the four.
5. Page 11, `tools_ratings.csv`: 15 rows where the page's table has 11; GA Drilling has no `temperature_c` and is drawn as words.
6. Page 15, `plant_sales.csv`: no row for "the listed incumbent's business at USD 5.84 million a megawatt and 12.3 times its EBITDA" (in `ormat_fervo.csv`). Not drawn; the figure is not on enterprise value.
7. Page 17, `unit_model.csv`: no loan rate (5.545% and 6.944% are in `unit_cover.csv`). No rate line drawn.
8. Page 19: the figure line and "Data:" line name `conditions_kind`, whose file holds beliefs in words; the grid is in `conditions_sums.csv`, from which the figure is drawn under the thesis's name. That file has no `source` column, five price lines where the page's table has four, and not the three sizes (13.6, 29.2, 47.9; in `rounds_stage.csv` and `tool_purchases.csv`), so no reference marks. Its lowest all-won row is 1.05 (logging, 21 wells), under the headline's "USD 5.3 million".

## What the brand asks that the proofs do not do

- Source Serif 4 and IBM Plex are not on this machine: DejaVu Serif and Segoe UI stand in.
- "Grid lines horizontal only": vertical reference lines on pages 11, 17, 19 and on `fervo_gap`.
- One thing in cardinal: pages 6, 12, 15, 17 and 19 mark two or three, as their headlines name them.
- No hover card, no keyboard path, no table under the chart, no redraw for a phone; pages 10, 11 and 14 are tall.

## After the editor's mend (20:34 UTC)

- `figures.py` exits 0 on the mended files: 18 figures, 18 figure lines checked. The section above is the first pass; its items 1, 2, 3, 4 (the flag), 6, 7 and 8 are mended in the files. Redrawn in a new form: `conditions_kind` (the page's four lines by `in_the_page_table`; cardinal on 1.1 and 84.4; the sizes 13.6, 29.2 and 47.9 as blue lines in each panel, named under the chart), `plant_sales` (the five sales solid; the two rows that are not sales hatched under their own heading, the incumbent's with "USD 5.84 million a megawatt; value over EBITDA: 12.3 times"), `unit_model` (5.545% solid and 6.944% dashed, blue, named on each panel), `rounds_year` (the outline for every year from `whole_row_with_the_reported_tier_usd_million`). On the new columns, look unchanged: `map_boxes` (`company_names`, one file again), `investors_multi` (`public_funder`), `tools_ratings` (all 15 rows drawn, the 4 not in the page's table named so). `fervo_gap` is now registered on page 7.
- Still at odds, none of it a wrong number: page 9's "106 names" is not in `investors_multi.csv`, so that figure's headline keeps the 12 and the four; page 8's yearly labels add to 2,255.8 and 1,875.9 against 2,255.9 and 1,876.0 (the file's head says why); page 19's figure is named `conditions_kind` and drawn from `conditions_sums.csv`, and its headline's second half (USD 9,129 to 10,629 a kilowatt), though in that file, is not drawn; page 7's first figure carries only the first half of its headline, the second half is `fervo_gap`.
