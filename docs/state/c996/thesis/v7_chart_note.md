# The figures of version 7: the chart maker's note (chain 996, 25 December 2026, about 05:30 UTC)

`figures.py` run whole: exit 0, its own exit code read. 23 figures drawn; the 22 figure lines of `geothermal_thesis_v7.md` each name a PNG drawn on its page; every headline is its page's word for word (the run fails where one is not). Of the 22 named: 2 new, 14 changed, 6 byte for byte version 6's; a 23rd, `tools_meets_ratings`, is new and has no line yet. Version 6's pictures and program are kept under `thesis/figures_v6/`. Every PNG that changed was opened and read; none is taller than 2,000 px at 1,600 wide. No em dash, no commit.

| Page | Figure | Data file (`charts/geothermal_2026_`) | Against version 6 | Height, px |
|---|---|---|---|---|
| 1 | `scope_counts` | `scope_counts.csv` | same bytes: the floor's bar (1,898.0) is the first tier, without Eavor's round; the band is "range of ours"; 1,054 MW under contract | 1,755 |
| 3 | `scope_boxes` | `scope_boxes.csv` | same bytes | 1,738 |
| 4 | `additions_annual` | `additions_annual.csv` | same bytes: the cardinal bar is 1,054 MW under contract | 1,200 |
| 5 | `wells_tests` | `wells_tests.csv` | changed: the 6,200 hours come from `hours_in_operation_v7`, as words on a row with no bar ("by the company") | 1,947 |
| 6 | `committee_page` | `committee_page.csv` | new: a table, three questions of three numbers; the number, the headline case, the worst case a page gives (the marked column), the page | 1,826 |
| 7 | `fervo_value` | `fervo_value.csv` | same bytes | 1,321 |
| 8 | `capital_category` | `capital_category.csv` | changed: the headline | 1,855 |
| 8 | `fervo_funding` | `fervo_funding.csv` | changed: the headline; the subtitle says Phase II is at the company's about USD 2.2 billion and the USD 7,000 a kilowatt case is not drawn | 1,531 |
| 9 | `unit_financing` | `unit_financing.csv` | changed: the headline's 1.10 alone is cardinal (checked as the file's lowest cover); the subtitle says the return after tax is not drawn | 1,505 |
| 10 | `plant_sales` | `plant_sales.csv` | changed: the headline; "not a price for the geothermal megawatts alone" said once a sale; closer rows (it was 2,473) | 1,985 |
| 11 | `contracts_buyers` | `contracts_buyers.csv` | changed: the headline; 396 of 1,054 MW checked as 37.6%; the 100 MW planned apart, in no sum under contract | 1,928 |
| 12 | `impair_dated` | `impair_dated.csv` | same bytes: the catalogue's 14 events, the three of 3.0 or more marked, no cause drawn | 1,950 |
| 13 | `scope_year` | `scope_year.csv` | same bytes: each year a floor | 1,621 |
| 14 | `investors_scope` | `investors_scope.csv` | changed: the Department of Energy at 14; its lines cite only ids the references list; closer rows (it was 2,228) | 1,979 |
| 16 | `origins_place` | `origins_place.csv` | changed: the source line's page of the cards (15) | 1,024 |
| 17 | `fleet_operators` | `fleet_operators.csv` | changed: the headline; the subtitle no longer names the old field's price | 1,874 |
| 18 | `suppliers_proofs` | `suppliers_proofs.csv` | new: ten suppliers by four proofs, a mark for each part of a cell by its first words; the one reported run outlined, [R32]; counts at the foot | 1,909 |
| 19 | `firstcheck_table` | `firstcheck_table.csv` | changed: 400C Energy's award, blank in the file, is drawn "not readable by us" from `public_awards_note_v7`, never as zero | 1,674 |
| 20 | `tools_meets` | `tools_meets.csv` | changed: the file's 8 wells alone (with the ratings it was 2,852) | 1,920 |
| 20 | `tools_meets_ratings` | `tools_meets.csv` | new, with no line in the thesis: the file's other 11 rows on the wells' scale; Ozark as its cell has it, "200 C and beyond; its older page: from -180 to 800 C" | 1,481 |
| 21 | `toolmakers_rows` | `toolmakers_rows.csv` | changed: a cell that begins "no page says" shows its words; closer rows (it was 2,136) | 1,988 |
| 23 | `conditions_kind` | `conditions_sums.csv` | changed: the median Series B line stands at 63.5 (it was 29.2) | 1,582 |
| 24 | `open_dates` | `open_dates.csv` | changed: 13 dates, one marked reported [R32] | 1,864 |

**What the references lack.** `investors_scope.csv` cites 14 ids that the References of version 7 do not list: R6, R15, R19 and R20 in rows the figure draws, and R1, R5, R8, R9, R14, S219, S226, S234, S248 and S249 in rows it does not. The figure's lines now cite none of them, and each company a paper adds on it keeps a listed paper behind it (R2, R3, R4, R16, R17, R21). `source()` in `figures.py` stops the run on any id the references lack; every other figure passes. For the editor: list the 14, or take them out of the file.

**Still at odds.**

1. Page 20 has no figure line for the second figure. It needs: `![What makers state for their tools: each rating a ceiling, on the scale of the wells' figure](figures/geothermal_2026_tools_meets_ratings.png)`. Until it stands, the page's figure is the wells alone and the 11 ratings are in no figure a reader sees.
2. The range (pages 1 and 13): Eavor's round (132.2, and 2,382.9 with every step) is a row of `range_steps.csv`, the file of neither figure, so no figure draws it; it stands as the labelled line of page 13's table. No figure calls a sum an estimate.
3. Page 8: the page's one "Data:" line names `capital_category.csv`; its second figure is drawn from `fervo_funding.csv`, which holds the USD 2.2 billion (USD 5,500 a kilowatt) case only. The other case is in `funding_bridge.csv`.
4. Page 9: the headline's second half (7.6% to 11.2% after tax) is in `unit_aftertax.csv`, not the figure's file.
5. Page 11: `contracts_buyers.csv` keeps `in_niche_sum` yes on the planned 100 MW; the figure sets the row apart by its terms ("planned"), not by that column.
6. Page 23: the figure's name differs from its file's, as before; the leader's cost a kilowatt, the headline's second half, is not drawn.
7. Three figures stand within 25 px of 2,000 (`toolmakers_rows`, `plant_sales`, `investors_scope`): a longer headline or one more row puts them over.

Scratch is under `runs/c996/chart7/` (not in git): `pages7.py`, `reg7.py`, `each.sh`, `heights7.py` (sizes and bytes against `figures_v6`; the check of ids is the program's, not that script's).
