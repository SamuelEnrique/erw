# Version 3 of the geothermal thesis: the editor's note (chain 996, 24 December 2026)

Files: `geothermal_thesis_v3.md` (19 pages, references with S, T and R ids, the appendix of sums; no annex), 48 data files under `charts/` (13 new, 21 of version 2 rewritten under the same names), `sums.py` (`--write` rebuilds every file; a plain run prints every worked figure and exits 0), `v3_added.md` (1 row). Version 2 and its annex are not changed. 36 companies (15 core, 21 edge), 153 sources cited, 21 papers of the reported tier.

## The faults named, and what was done

| Fault (directions, parts 2 to 5) | Named by | Kind | Done | What version 3 does |
|---|---|---|---|---|
| the press tier apart, "do not quote its totals" | all three, both passes | form | in full | the reported tier stands in marked columns, rows and sentences with R ids; every headline and † figure is first tier; beside each figure a reader would quote stands the same with the reported tier (all 2,345.5; 2026 687.9; Fervo 52.4% of the core); page 2 says it in two sentences; no rate of exchange, said once on page 8 |
| page 10 has no leads and hides the small | seed | facts | in full | a seed list of 16 at or before a Series A, least money first: last round on an open page beside the paper's report and its lead, awards, the status line's date; GA Drilling left out with the reason; a table of who led two or more |
| no engineer's table | seed | argument | in part | page 11: each tool's rating against each developer's temperature, depth and days a well; rig-days worked out; Sawtooth 7 at 238 C against Hephae's 210 C and TerraFerno's 300 C. No page gives a tool's price or unit of sale, and the page says so |
| the supplier's chain stops at "suppliers" | seed | argument | in full | six kinds of supplier, each with the belief it rests on (V1 to V5), what Fervo's filings say the leader buys or builds, and who the second customer would be |
| who raised again | seed | facts | in full | 13 companies first dated 2020 to 2023, 7 with a later dated round, median 21 months, with its caveat |
| companies expected and absent | seed | facts | in full | GTO Technologies (core, USD 5.0 million), Birch Geothermal (edge), Critical Energy's raise (reported), Endurance Energy on the map by report only |
| 50 MW against 33 MW; USD 18.2 against 23.7 million | seed | form | in full | reconciled on pages 11 and 9 |
| page 5 stops in 2024 | growth | facts | in part | brought to December 2026: the company's dated words beside the short seller's claims (who, when, its short position), each as a claim, and set against D1 and D2 on page 18; page 1 reworded. The state's record itself was not read (below) |
| a yield, not a return | growth | argument | in full | page 17: internal rates of return at USD 7,000 and 5,500, 15 and 30 years, with and without the credits; cases of decline (assumed 2% a year), of a quarter of the cost spent again in year 10, and of Coso's actual operating cost; the loan's cover at its margin over the 10-year Treasury yield [T6]; "expected" for USD 7,000; the first block's cost in service with its caveat |
| the funding gap | growth | argument | in full | page 7: the cost of 466 MW at both costs a kilowatt less cash, and the quarters of spending the cash buys |
| comparables | growth | facts | in part | page 15: five sales of operating plant (Coso on output and on net capacity, with the batteries and leases named), Ormat beside Fervo, three ways in. Ormat's debt is not given (below) |
| page 6's wording and first day | growth | form | in full | the offering price is the underwriters'; the range is of closes from 14 October 2026; the first day stands as reported |
| against its own files | growth | form | in full | Rodatherm's own date beside the EIA's January 2028; why Controlled Thermal Resources' notes are outside the total; the planned units on pages 4 and 19 |
| core and edge mixed | map | argument | in full | every headline core first; the title's sum is the core's; three tests stated, the third at four years; Criterion at the edge by it |
| one box a company | map | argument | in full | a primary and a second box, four lines of sensitivity (developers 56.9% to 81.2%, toolmakers 4.1% to 16.3%), incumbents and oilfield majors in each box |
| undated rounds | map | facts | in full | Fervo's Forms D placed by their dates of first sale; Quaise's Forms D of 2020 to 2022 dated, the one of 2023 not added to the USD 21 million round; GA Drilling dated in the reported column |
| a company's own stated total | map | facts | in full | a column on page 13, beside both tiers |
| one rule for a headline; converted SAFEs | map | form | in full | page 8's three rules: XGS Energy's USD 13 million and Zanskar's USD 12 million enter; GA Drilling is counted at USD 24.7 million of fresh money; Nabors's cheque of 2022 on page 9 |
| shares as ratios of unequal floors | map | argument | in full | said on page 1 where the share is printed, with the share under the reported tier |
| the files | map | form | in part | `sources_list` gains the day read and where each title comes from; `rounds_investor` gains the tier and an oil and gas flag; `rounds_stage` gives rounds by stage and year with medians; `sums.py` is in the folder. Titles of S201 to S315 are still made from the address |
| a folder named charts with no chart | all three | form | for the chart maker | each page has one "Data:" line naming the file its figure is drawn from; nothing is drawn here |
| Darcy Solutions | `v2_added_marks.md` | facts | in full | Darcy Geothermal everywhere, the old name once on its row |

## What could not be mended, and why

- The state's monthly record of Project Red: the Division's open data host asks 60 seconds between requests, the reader refused it, and nothing was fetched another way. Page 5 names the host and permits 1506 and 1505.
- Ormat's debt, so no value of its whole business, and the Dixie Valley and Beowawe sale: rows J45, J46 and J34 were refused at the check and are not used. J47 is not used either.
- A tool's price or unit of sale, the split of a well's cost, and a count of rigs: on no checked row.
- Fervo's closes before 14 October 2026: the price file starts there; the first day is reported only.
- The last ninety days of the five companies the directions name were not searched: 0 of the 20 searches were used, and no page was opened by the editor.
- Length: six edge companies' cards became rows, and the tables of the stack, the floors, the market, the box by year matrix and the origins left the page (their files remain), to stay under 14,500 words.

## Checks, with results

- Words before the references: 14,496 at hand-over, 14,491 after the chart maker's six (limit 14,500), by `runs/c996/editor3/assemble3.py` and `check3.py`.
- `sums.py --write`: exit 0, 48 files. Plain `sums.py`: exit 0, every worked figure printed. `assemble3.py`: exit 0, no id unresolved, no card over 140 words.
- `check3.py`: exit 0. Ids cited and listed 153 and 153, R ids 21 and 21, both as lines 2 and 3 say; 48 data files load and every id in them resolves; 206 † figures in the body, all in the appendix; no em dash, no barred word, no figure of a barred grid; no reported figure outside a marked column, row or sentence; 19 pages, each with one "Data:" line; the table's 36 names, the map's 36, the 15 cards and 21 edge rows agree; the first tier's totals are those `sums.py` prints (43 rows; core 1,876.0; edge 334.9; all 2,210.9); the 14 † figures of page 1 all stand below.
- Not checked by a script: that each sentence says what its cited row says. That rests on the editor's reading.

## The rules for reading pages

No lapse: no page on the web was opened in this run, by the reader or otherwise, and no search was made. The one added fact is a row of an ERW table (`v3_added.md`, A1).

## What only the press or a closed host tells, and what no page gives

## After the chart maker (six places where a file and its page disagreed; 13:20 to 13:25 UTC, no web)
- Files, all through `sums.py`, columns added and none renamed: `investors_multi` holds page 9's 16 rows in its order (`two_or_more_in_the_first_tier` yes for the headline's 12; `companies_with_the_reported_tier`, `added_by_report`, `reported_sources`, `oil_and_gas_name`); `capital_category` gains `in_the_page_table` (12 yes, 4 no); `rounds_year` gains `first_tier_usd_million_to_three_decimals` (adds to 2,210.865) and `in_the_page_table` (no for 2012 and 2016); `wells_tests` gains `one_of_the_five_flow_tests`; `tools_wells` gains `rating_the_headline_reads_c` (210 to 800 for the four tools); `additions_annual` gains `under_contract_to_named_buyers_mw` (1,204 on every row) and `under_contract_sources`.
- The page: page 7 names the four rows outside its table, page 8 says two rounds of 2012 and 2016 are in the file only and labels its last row "rows rounded apart"; to pay for the words, Coso's financing agreement of 2020 left page 15. The 16 figure lines are kept exactly. Words: 14,491.
- Rerun: `sums.py --write` exit 0, plain `sums.py` exit 0, `assemble3.py` exit 0, `check3.py` exit 0 (FAILS 0), no em dash in 52 files. `figures.py` was not run or changed: its check of 12 rows in `investors_multi` must now read the new column.

Only the press (marked reported): the names, leads and investors of Quaise's rounds; the investors of Hephae's, GA Drilling's, TerraFerno's and TerraWave's; the leads of Fervo's rounds before its Series E; Sage's Series A; two rounds of XGS Energy; Critical Energy's raise; all of Endurance Energy; Fervo's first day of trading. Mazama's and Critical Energy's earlier rounds are on papers closed to our reader, and are named without a figure. No page gives: a reservoir's output over years, a contract's price, a private round's valuation, what has been spent on the megawatts under construction, Fervo's measured output after December 2025.
