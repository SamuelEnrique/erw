# Version 2 of the geothermal thesis: the editor's note (chain 996, 24 December 2026)

Files: `geothermal_thesis_v2.md` (17 pages, references, appendix of sums), `geothermal_thesis_v2_annex_reported.md`, 35 data files under `charts/` (34 of the thesis, 1 of the annex), `sums.py` (`--write` rebuilds every file; a plain run prints every worked figure), `v2_added.md`. Version 1's file is untouched.

## The faults named, and what was done

| Fault (directions, part 2) | Done | What version 2 does |
|---|---|---|
| a. the rounds file cannot be quoted | in full | 75 rows in seven classes, each class defined in one line; one rule for a corporate's cheque (a sum in USD on the page: venture equity, counted; none: strategic investment, in no total); a first tier of 35 rows, USD 2,130.2 million, each dollar once, 4 rows kept out and named; undated money (USD 241.4 million) in its own row; the toolmakers' share argued as part classing, part real |
| b. the investors' table is inconsistent | in full | one rule with two doors, and the table says which door: 101 names, 12 in two or more companies; the Department of Energy 16 (6 and 10), Nabors 4, Underground Ventures 4; the two drilling contractors in their own words |
| c. the map is not a map a client can use | in full | one scope rule on pages 1 and 3; Zanskar's megawatts marked wherever summed (1,204 MW, 1,104 without); a count and a sum in every box; segment by year matrix (page and file); 18 names looked at and left out; buyers as in the contracts table |
| d. the argument stops short | in part | Fervo's value at eight dates and each series' multiple; enterprise value a contracted megawatt; one kilowatt worked at USD 7,000 and 5,500 with both credits and the federal loan a kilowatt; floors for both contract books; the stack in one table; Coso on its whole consideration; seven exits by kind; Google joined in one place. Not done: the facility drawn and undrawn (commitments only) |
| e. no page for a seed investor | in part | page 10: 14 companies, what each sells and to whom, the supplier's market in wells and dollars with the two public figures that do not meet, who the leader buys from today; a supplier's chain of five beliefs, the contractor on the cap table argued both ways. The lead, the status date and grants as a share are in the file, not on the page |
| f. the cards are half the document | in part | one table of 33 rows; 20 full cards (none over 140 words), 13 of three lines; a line counting which cards lack which field. To hold 13,000 words the page's table has six columns (segment, place, lead and status date are in `companies_table.csv`) and the cards leave the problem and the US work to `startups_card.csv` |
| g. "no page gives" where our reading is the cause | in full | page 5 sets out seven published tests with who reports each; "on the pages read" throughout; the closed hosts named on page 17 |
| h. form | in full | page 2 by kind of reader; 830.3, 994.8, 1,022.9, 1,012.6 and "about 1.2 billion" reconciled on page 7; 4.3 against 4.8 billion from the two primary pages; v1's slips gone with the rebuild |
| i. the files must load alone | in full | `sources_list`, `companies_key`, `rounds_investor` added; every id in every file resolves (checked by script) |
| the four facts of version 1 not marked right | in full | split "effected the same day in connection with the offering"; Centaurus: notice 28 April, exercise 13 May 2026, no warrants remain; offering completed 14 May 2026 under a prospectus dated 12 May 2026; USD 7.79 as the lowest close of the period a data vendor's page shows |
| what the gatherers found | in full | the lawsuit page and "no material legal proceedings" both dated; the project money as 175.0 + 145.6; no measured output yet (the monthly table ends in December 2025); 43 MW of nameplate against 33 MW |

## What my own reading found and mended

- Two well depths I had typed from memory: removed. A phrase and a place not on a cited page ("Milford" for the federal site): removed; the site is "in Utah", and Milford is said only of Cape Station and Rodatherm's pilot, where a page bears it.
- Belief ids S1 to S5 collided with source ids: now V1 to V5. A belief with an unsupported reason (D2) and one with an uncited claim (V2, V5) were rewritten on cited facts.
- Wrong counts caught by reading: "four of seven show awards only" (two do); "four dates" inside the quarter (three); an "All" row summed from rounded cells (now from the rows, with a line on rounding).
- Quaise's last round showed a kept-out row; a company's origin taken from a page that did not say it (Criterion): both corrected.
- The annex's first version called three rounds "no sum on an open page" where the first tier holds them inside another row; each now says what the tier holds.

## What only the press or a closed host tells (all in the annex, none in the thesis)

The name, lead and investors of Quaise's Series B; the investors of Hephae's, GA Drilling's, TerraFerno's and TerraWave's rounds and TerraFerno's sum; the leads of Fervo's rounds before the Series E; Google as a Fervo shareholder; XGS Energy's round of 2025. (The first day of trading of Fervo's share stands only in a press row, P21, and is in neither file.) With the reported sums the first tier would be USD 2,152.1 million, and USD 184.9 million would move from "undated" into 2022 and 2026.

## What no page read gives

A reservoir's output over years; any contract price; the split of a well's cost; the federal loan's rate; any private valuation; headcount (18 of 20 full cards); Fervo's measured output; a page that places the federal test site at Milford; a page that says Quaise's Form D offering is its Series B.

## Checks run (script `runs/c996/editor2/check.py`, exit 0, 0 fails)

Ids both ways (144 cited, 144 listed, all in the sources file, line 2 says 144); every id in all 35 files resolves; every figure marked † is in the appendix and `sums.py` prints it (exit 0); no em dash in any file; no machinery word, no barred grid, no press figure or press-only name outside the annex; 17 pages each with headline figure, table, data line, "For someone deciding" and sources; map boxes, company table and cards hold the same 33 names (20 + 13); 75 rounds, 12 investors, 14 first-check rows as the headlines say; page 1's figures found on the pages below.

## Word count

12,971 words before the references (tokens with a letter or a digit; source brackets and table rules not counted). The annex is apart.

## Unfinished, and what another hour would do

- No web search and one page opened (the data vendor's): the time went to the rebuild. An hour more: the Department's page for the federal test site (does it name Milford), the prospectus's passage on the USD 1.2 billion, and the SEC's full-text search for Forms D of the 15 companies with no counted row.
- Founders' earlier work is missing on 6 of the 20 full cards and the total a company states on 16.
- The wells table prints "0.7" beside "0.88" per cent (0.70); `sums.py` shows both.
- The first-check and company tables would get their cut columns back if the cap were 14,000 words.
