# Version 4 of the geothermal thesis: the editor's note (24 December 2026)

Files: `geothermal_thesis_v4.md` (20 pages; 16,979 words before the references by the check's count, which leaves out source brackets and table rules); `sums.py` (extended; `--write` rebuilds 55 data files); `v4_added.md` (A1 to A4). Version 3's file and `charts_v3/` are as they were.

## 1. The known faults, in the order of part 2 of the directions (13 mended, 1 in part)

| # | Fault | State | Place and new words |
|---|---|---|---|
| 1 | 210 C read as a floor | mended | Page 11, headline and "Reading it: a rating is a ceiling"; ratings table from the new `tools_ratings.csv`; Hephae worded two ways, once each ([S241]; reported [R4]); window 175 to 210 C against wells at 228, 229 and 238 C; incumbents at 210 to 260 C; mud coolers. Page 10's row and the card no longer say "above 210 C". `tools_wells.csv` keeps its old column and gains two. Figure wanted: `figures/geothermal_2026_tools_ratings.png` |
| 2 | Page 17's closing sentence | mended | Page 17: each cost is set against both loan rates; page 19's break-even table gives the cost a kilowatt each rate bears |
| 3 | Ormat on share value alone | mended | Page 15: value of the business line by line (debt 3,086.1, cash 940.9, 7,929.9; 12.3 times EBITDA; USD 5.84 million a MW), share-value figures second; A1 carries the debt lines |
| 4 | "whole" and "ceiling" on pages 1 and 13 | mended | Pages 1, 7, 13: Fervo's share on both bases, 54.0% and 58.2%; the gap of USD 187.4 million named |
| 5 | 219.5 against 175.0; 3,824.7 against 3,824.6 | mended | Pages 6 and 7: one figure, 3,824.6; the bridge of 44.5, of which 39.5; debt as principal drawn |
| 6 | The seed list's rule, GA Drilling, R22 and R23 | mended | Page 10: "One rule", blocks A and B, GA Drilling and Criterion on, Endurance off with R22 and R23 each cited for its own sum; a table of seven teams outside the 36 (`seedlist_teams.csv` holds eight) |
| 7 | "7 of 13 raised again" | mended | Page 8: said on both tiers (7 of 13, and 8 of 13 with the reported tier), GA Drilling's later round by R3, the median both ways |
| 8 | Critical Energy and Birch on unlike tests | mended | Pages 3 and 13: Critical Energy moved to the edge, "in scope, not proven"; `map_segments.csv` names the failing test of every edge row |
| 9 | Row counts of 2021 and 2022; "same sum" rows | mended | Page 8: each row counted whole in one year (`year_counted_whole_row`); two reported rows now read "differs by 12.0" and "differs by 6.3" |
| 10 | Controlled Thermal Resources' label | mended | Page 13: "venture equity, one cheque" |
| 11 | Dig Energy's status date | in part | Page 13: the date is given as its page writes it (09\|10\|2026) beside its investor's page of 9 September 2025 [S258, S357]; which reading is right no page says |
| 12 | A well's share of a plant, three ways | mended | Page 11, one paragraph; USD 5 million a well in every sum of pages 11 and 19 |
| 13 | Dandelion's Series C | mended | Page 8 and the rounds file: in at USD 40 million [S356], said in our words; Dig Energy's seed in too [S357]; totals recomputed (first tier 2,255.9) |
| 14 | Hephae USD 6.9 million under its stated total | mended | Page 8: one treatment of the two filings, said once |

## 2. Other faults and wants of the three verdicts, and of part 5

| Want | State |
|---|---|
| A page of conditions as numbers | done: page 19, no side, no forecast, no target price, no ranking; eight links, a supplier's grid, break-even cost and decline, the listed developer all in with "this is arithmetic, not a value of the shares"; `conditions_kind.csv`, `conditions_sums.csv` |
| Build period, credit beside the loan, sizing at 10% under | done: page 17, each called an assumption, at two values |
| Tax, and the credit's sale | in part: tax is named as left out; nothing on the credit's sale is on a page read |
| Operating cost, a third point | done: Ormat's USD 386 a kW beside 160 and Coso's, page 17 |
| The funding gap as a figure | done: page 7, two bounds (745.5 short, 231.9 over), supplier commitments, the guidance before and after its cut |
| Structured capital as one table | in part: the multiples of the two preferred interests are in prose and in `fervo_gap.csv`, not a table |
| The company's reply to the short seller | none on a filing [S379]; said once on page 5 |
| Days since the loan's announcement in the price | done: page 6, A4 |
| Edge split in two with the money of each | done: pages 1 and 3 (357.9 and 22.0; 358.2 and 107.0 with reported), each failing test on page 13 |
| Denominators named; "first tier" one meaning | done: pages 1, 8, 11 |
| Core-only columns by year and by box | in the files (`rounds_year.csv`, six new columns); the sentence was cut from page 8 for length |
| What the year table finds | done: page 8, "What the table finds" |
| Memo in other currencies, in no total | in part: `memo_currency.csv` and the appendix hold all five; page 8 gives one; page 13 has no such column |
| A table of leads across all rounds | not done: the flags are in `rounds_investor.csv`; no room on the page |
| Left-out list with money; toolmakers that stopped | done: page 3 and `companies_leftout.csv` (three new columns) |
| Less talk of what could not be read | done: said once on page 2 and once on page 20; elsewhere "not on a page open to us" |

## 3. What my own reading found, and the safe choices made

- Two reported rows were marked "same sum" and were not; page 10's Hephae row still read 210 C as a floor; Fervo's early series stayed undated in the year count until the year column was used.
- Choices: Critical Energy to the edge, not Birch to the core; Ormat's cash includes the December sale's net proceeds of USD 592.9 million (the page states no gross sum); USD 5 million a well throughout; 40 and 105.5 wells a year and 100%, 30%, 10% shares are our assumptions and are called so.
- For the 17,000 words: the kinds table and the memo table live in their files; the supplier's for and against moved into page 19's rows; the cards lost their money line (the table above them holds it) and their product, status and founders lines were cut by hand to words of the same rows; four sources are no longer cited (172 now).
- "works above 210 C" still stands in three data files as the investor's page's own words, attributed.

**4. What only the press or a closed host tells.** Quaise's round names and leads; the investors of Hephae, GA Drilling, TerraFerno and TerraWave; Critical Energy's raise [R24]; Mantle Energy's seed [R28]; all of Endurance Energy; Fervo's first trading day [R25]; the second unit's synchronisation [R26]; Hephae's "up to 210 C" [R4]. The sites of Fervo, Zanskar, Quaise, Mazama, XGS Energy, GreenFire and Hephae bar automated reading and were not opened.

**5. What no page gives.** A reservoir's output over years; the state's well record for Project Red; any contract price; a drilled well's cost by line; a price, unit of sale or paying geothermal customer for any toolmaker; a run of a startup's product in a geothermal well; wells by year for one developer; construction in progress as its own figure; the loan's base rate and closing date; a valuation of any private round; a geothermal tool company bought at a stated price.

## 6. The checks, run last and again after part 7, each with its own exit code

- `sums.py --write`: exit 0. `sums.py`: exit 0, every worked figure printed. Assembly: exit 0; 172 sources and 23 papers, each id cited and listed; no placeholder left. The checker: exit 0, no failure.
- Counts: 36 companies, 14 core, 22 edge (11 and 11); 36 map rows against 14 cards and 22 edge rows; first tier 2,255.9 in the file and in `sums.py`.
- Dagger figures: 303 in the body, none missing from the appendix; page 1's 15 all found below; page 19's 28 all in the appendix.
- Reported figures outside a marked place: 0. Em dashes: 0. Barred words: 0, in the thesis and in every data file.
- Words 16,979 of 17,000; pages 20 of 21; no card over 140 words; every older data file keeps every column in order.
- Figure lines: 18 (15 kept by file name, their words set to this version's headlines; page 11's renamed; page 19's new; the last page's moved; page 7's second added in part 7). Could not do: a table of leads; a table of the structured capital.

## 7. After the chart maker and the pages writer (ten points, all done; no web, no new fact)

- Text changed on pages 6, 7, 15 and 19. Page 6 ends "the loan has not closed" after the cited rise. Page 7 has a second figure line, `figures/geothermal_2026_fervo_gap.png`, under the funding gap, whose paragraph names `fervo_gap.csv`. Page 15's cash row is 940.9, the figure the sum uses, and says it holds the December net proceeds. Page 19's headline is "USD 1.1 million to USD 84.4 million a year with every well won", true of all four lines of its table; its "Data:" line names `conditions_sums.csv` (the grid) and the sentence above the table names `conditions_kind.csv` (one file a "Data:" line, as on every page); its "For someone deciding" gives the 22.6% rise of page 6 in place of the reading.
- Page 8 needed no change: its table is on the whole-row basis, where 123.3, 282.6 and 35.2 are right, and its last row already says "rows rounded apart". `rounds_year.csv` gains `whole_row_with_the_reported_tier_usd_million` with those figures; the old column stays on the older basis (121.3, 280.0, 39.7); both add to 2,390.5 within rounding.
- Other files, each with new columns at the right or new rows, none renamed or removed: `map_boxes.csv` (`company_names`, core and edge marked; it and `map_segments.csv` say "rows rounded apart" for 1,528.8 against 1,528.9); `tools_ratings.csv` (`in_the_page_table`, 11 yes of 15); `conditions_sums.csv` (`in_the_page_table`, `source`, three rows for the sizes 13.6, 29.2 and 47.9); `investors_multi.csv` (`public_funder`); `unit_model.csv` (`federal_loan_rate_percent` 5.545, `project_loan_rate_percent` 6.944); `plant_sales.csv` (`kind_of_row`, and two rows that are not sales: Ormat 7,929.9, USD 5,839 a kW, 12.3 times; Fervo 3,824.6, USD 3,629 a kW under contract); `ormat_fervo.csv` (cash 940.9 with its basis).
- To draw again: `geothermal_2026_conditions_kind.png` (headline, sizes), `geothermal_2026_plant_sales.png` (the two listed rows), `geothermal_2026_unit_model.png` (loan rates), and, if their makers use the new columns, `map_boxes`, `tools_ratings`, `investors_multi` and `rounds_year`.
