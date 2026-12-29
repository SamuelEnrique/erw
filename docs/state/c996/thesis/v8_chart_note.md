# The figures of version 8: the chart maker's note (chain 996, 29 December 2026, clock read 10:33 UTC before writing)

`figures.py` run whole, twice, the second time after the last change to the program: exit 0 both times, its own exit code read (`runs/c996/chart8/full1.out`, `full2.out`). 25 figures drawn; the 23 figure lines of `geothermal_thesis_v8.md` each name a PNG drawn on its page. No headline is typed in the program any more: each is read from its page at run time, so every headline is its page's word for word by construction. Of the 23 named: 18 changed, 5 byte for byte version 7's. Two are new and have no line yet. No figure was dropped and no file deleted; version 7's pictures and program stand untouched under `thesis/figures_v7/`. Every PNG that changed was opened and read; none is taller than 2,000 px at 1,600 wide. No em dash, no commit, no web request.

| Page | Figure | Data file (`charts/geothermal_2026_`) | Against version 7 | Height, px |
|---|---|---|---|---|
| 1 | `scope_counts` | `scope_counts.csv` | changed: 68 names put to the tests and 29 left out, both read from the file; the annex's words under the strip shortened so they clear the 29 | 1,755 |
| 3 | `scope_boxes` | `scope_boxes.csv` | same bytes | 1,738 |
| 4 | `additions_annual` | `additions_annual.csv` | changed: the headline | 1,200 |
| 5 | `wells_tests` | `wells_tests.csv` | changed: the headline | 1,947 |
| 6 | `committee_page` | `committee_page.csv` | changed: the weakest cover is 0.72 on USD 4,800 in year 1 with Coso's operating cost, as the file's cells now have it (it was 1,826) | 1,990 |
| 7 | `fervo_value` | `fervo_value.csv` | changed: the headline | 1,321 |
| 8 | `capital_category` | `capital_category.csv` | changed: the headline; the subtitle says it is the first of the page's figures | 1,891 |
| 8 | `fervo_funding` | `fervo_funding.csv` | changed: the cash against "our sum, on one assumption" (1,401.3, the cash 515.2 over) and against "a bound, kept to show the span" (2,378.7, the cash 462.2 short, drawn as a pale band); the loan and the supplier commitments hatched, in no sum | 1,565 |
| 8 | `sources_uses` | `sources_uses.csv` | new, no line yet: the cash at the end of each quarter to June 2028 at USD 5,500 and USD 7,000 a kilowatt for Phase II, the last quarter in cardinal (75.5 and -524.5), the uses under it, the sources that fall in no quarter hatched | 1,973 |
| 9 | `unit_financing` | `unit_financing.csv` | changed: the headline; nothing is cardinal, since the headline's 0.72 is not in this file, and the subtitle says where it stands; the size, the debts and the operating cost are read from the file | 1,480 |
| 9 | `unit_downside` | `unit_downside.csv` | new, no line yet: the cover in the weakest year of the six downside rows on USD 4,300 and USD 4,800, lines at 1.00 and 1.40, the headline's 0.72 in cardinal, a cover below zero written and not drawn | 1,656 |
| 10 | `plant_sales` | `plant_sales.csv` | changed: sale by sale, three sales on five bases, Blue Mountain at 4,435 and 4,032; the file's two gas-plant rows are no longer drawn (with them it was 2,176) | 1,864 |
| 11 | `contracts_buyers` | `contracts_buyers.csv` | changed: the headline; the subtitle says neither figure of the headline is a bar of this file; Google's contract of 2026 (396 MW) is the cardinal bar | 1,954 |
| 12 | `impair_dated` | `impair_dated.csv` | changed: the headline | 1,950 |
| 13 | `scope_year` | `scope_year.csv` | changed: the headline; "the latest year" is the file's last year, 2026 | 1,568 |
| 14 | `investors_scope` | `investors_scope.csv` | changed: the headline (it now has its line) | 1,925 |
| 16 | `origins_place` | `origins_place.csv` | changed: the headline and the key's words | 971 |
| 17 | `fleet_operators` | `fleet_operators.csv` | same bytes | 1,874 |
| 18 | `suppliers_proofs` | `suppliers_proofs.csv` | changed: the headline | 1,856 |
| 19 | `firstcheck_table` | `firstcheck_table.csv` | same bytes: what version 8 changed in the file (the months, an award's wording, three columns ending _v8) is in no column the figure draws; its marks and sums agree with page 19's table | 1,674 |
| 20 | `tools_meets` | `tools_meets.csv` | changed: the headline | 1,813 |
| 20 | `tools_meets_ratings` | `tools_meets.csv` | changed: the headline (it now has its line) | 1,374 |
| 21 | `toolmakers_rows` | `toolmakers_rows.csv` | same bytes | 1,988 |
| 23 | `conditions_kind` | `conditions_sums.csv` | changed: the median Series B stands at 97.0 of five rounds, with a broken line at 63.5 without the one round the file names; the headline | 1,583 |
| 24 | `open_dates` | `open_dates.csv` | same bytes | 1,864 |

**Lines to set.** No line of the thesis needs changing. Two are to add, and the run prints both until they stand:

- Page 8, after the table of sources and uses by quarter: `![Cape Station's sources and uses by quarter to the end of June 2028, at two costs a kilowatt for Phase II: a sum of ours](figures/geothermal_2026_sources_uses.png)`
- Page 9, after the table of downside rows: `![Every downside row carried through the loan: cover of the payment in the weakest year, on two debts](figures/geothermal_2026_unit_downside.png)`

**Where a file and its page do not agree (nothing mended).**

1. Page 11: the headline's 511 MW, 336 MW and 80.4% are in no row of `contracts_buyers.csv`, which keeps Google's 396 MW and one row of 658 MW for six buyers. No figure of this file can draw the headline. The file also keeps `in_niche_sum` yes on the planned 100 MW.
2. Page 9: the headline's 0.72 is in `unit_downside.csv`, not in the figure line's file `unit_financing.csv`, whose lowest cover is 1.10. The page still says "the figure draws USD 4,300 only"; the figure draws both debts, as in version 7.
3. Page 9: `unit_downside.csv` says "negative" for the owner's return with Coso's cost where the page says "none positive", and its rows stand in another order than the page's table (the figure follows the file).
4. Page 8: `fervo_funding.csv` still calls its rows "our first sum" and "our second sum"; the page calls them a bound and our sum. The figure uses the page's words and the file's numbers.
5. Page 10: `plant_sales.csv` labels the first row "Blue Mountain, Nevada, to Ormat" where the page adds ": on the facility". `committee_page.csv` still says "2,519 to 4,435 on four bases"; the file has five.
6. Page 23: the 63.5 stands only inside the words of the `how` column of `conditions_sums.csv`, from which the program parses it; a column of its own would be safer.
7. `investors_scope.csv` cites 13 ids the References lack (S219, S226, S234, S248, S249, R1, R5, R6, R8, R9, R14, R19, R20; R6, R19 and R20 in rows drawn). The figure's lines cite none.
8. `scope_counts.csv`: a head comment gives the range as page 12; it is page 13.

**What I could not do.** Draw page 11's headline (item 1). Draw the returns after tax of page 9 (`unit_aftertax.csv`), page 10's eight costs of other plant (`comparables_outside.csv`, where the gas plants now stand) or page 17's cheque beside the last round: each would be a third new figure. Three figures stand within 30 px of 2,000 (`committee_page`, `toolmakers_rows`, `sources_uses`): one more row or a longer headline puts them over.

**Lapses.** One shell command held an empty here-document, against the rule; it wrote nothing and was not repeated. I read several data files whole where a few rows would have done. The whole run came late: until then each figure was run alone, so the check of the lines was first exercised near the end (it passed).

Scratch is under `runs/c996/chart8/` (not in git): `each.sh`, `full.sh`, `reg8.py`, `patch_a.py` to `patch_d.py`, `new_figs.py` (all applied once), `heights8.py`, `heads8.py`.
