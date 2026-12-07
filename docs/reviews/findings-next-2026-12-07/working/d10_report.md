# D10: a cold read of the open-items file and the reading list

Chain 805, part D, reader 10. Read 7 December 2026, 00:44 to 00:58 UTC. Read only: no table written, no git command, no request, no model call. Scripts and outputs, all in `runs/c805/partd/`: `d10_recount.py` (`d10_recount2.out`; the first run, on the list of 119, is `d10_recount.out`), `d10_nine.py` (`d10_nine.out`), `d10_small.py` (`d10_small.out`).

What was read, and in which state:

- File 1, `docs/reviews/analysis-model-audit-2026-12-07-open-items.md` in `erw-w2d`, as written at 00:42:44 UTC (146 lines, seven items). It had not been rewritten when this report was closed. Line numbers below are of that state.
- File 2, `docs/reviews/findings-next-2026-12-07.md`, as regenerated at 00:52:11 UTC (146 drafts listed), with `all_drafts.csv` and `reading_list.csv` of the same run. By the coordinator's word, part B is on the regenerated list only; the 119 against 146 difference and the flag counts of the older state are not reported.
- The rulings: `docs/reviews/rulings-decided-2026-11-29.md` lines 329 to 340, and `docs/reviews/for-samuel-2026-11-30.md` (Samuel's ten answers of 30 November), which neither file under review cites for finding 2.
- No figure of ISO-NE, MISO, NYISO or SPP is given below: counts of files and rows only.

## In one screen

Most serious first. "F1" is the open-items file, "F2" the reading list.

1. **F1 asks again for rulings that are decided, and does not say so.** Six places, set out under "A2". The two that change what Samuel is asked:
   - F1 line 127: "Whether each draft's card says how many claims its family tested and how many passed. ... Default: not written." The rulings, line 334: "The statistics block on the deep drafts, with the count of claims? Yes, over the whole hunt (2,277 claims over 26 families in chain 502's) ... **Landed.**"
   - F1 line 126: "Whether `tight_solar`, `tight_wind` and `tight_gas` move to hours chosen by demand ..." The rulings, line 335: "Tight hours by demand? No. Step 3: the note defines them by net load. Draft finding 3 stays a draft, shown wrong." F1 may reopen it on the new measurement, but it does not say it is reopening.
2. **F1 treats SPP and EIA's rows as open questions that Samuel answered on 30 November.** F1 line 91: "Which list is right is a ruling, not a measurement"; line 128: "SPP (finding 2). Which list holds ... Default: as it is"; line 94: EIA's rows "would" be held by the weekly hunt's rule. `for-samuel-2026-11-30.md` lines 36 to 41 (answer 4: "Your hold covers those grids' own prices. EIA publishes their demand, generation and carbon free of any license", the machine's yes taken) and lines 43 to 48 (answer 5: SPP's "12 October line holds its tables until the license is answered. The answer since is 'may be public' unless the ERW sells something", the machine's yes taken). `docs/state/landing_request_oldlaptop.md` line 212: row 213, SPP's real-time prices on the trader week, "landed (chain 800, landing 1, `d2c9d8f72`, 11:48 UTC 4 December". So "not closed for SPP" (F1 line 11, line 91) describes as a leak what those answers allow, and the impact study's move to an SPP control was itself a decided change (`d6_report.md` line 55). F1 names none of this.
3. **F1's headline on draft 3 is stronger than its paper.** F1 line 8: "Draft 3 reverses on hours chosen by demand ... it rose from 68.9 to 85.4." `d2_report.md` line 12: both columns share a denominator that is short of the fleet from 2020 on, "so the comparison holds; the level of 'percent of capacity' in the demand hours does not". The comparison that holds is between the two columns of one year. The rise across years does not survive the denominator: `d2_checks.out` line 49 gives the year's highest hour as 87.4 percent of capacity in 2019 and 112.6 in 2025, and the demand-hours share over that highest hour is 0.788 in 2019 and 0.759 in 2025 (`d10_small.out`, my division of `d2_report.md` lines 40 and 46 by `d2_checks.out` line 49). What the evidence carries: on demand hours solar's share does not fall; "rose" is not shown. The caveat is in F1 line 57 only, not in the one-screen line or in the table at line 119 ("measured: 71.1 to 5.0 by net load, 68.9 to 85.4 by demand"). The same line 8 ends "the tables say by how much": the tables give a second measure, not a split of the fall into definition and the rest.
4. **"Closed for the three grids" (F1 lines 11 and 90) is more than was seen.**
   - `d6_report.md` line 66: `docs/analysis/gallery/watch_nyiso_reg/.json`, a license-needed table's 104 plotted points, is "still in the folder and in git". The repository is public (`for-samuel-2026-11-30.md` line 23: "14 page files in the public repository"). The site's 404 does not close a file GitHub serves.
   - `d6_report.md` lines 13 to 15 call each of the three places "changed in part", not closed.
   - `d6_report.md` line 3: the files read are the worktree `erw-w2` on branch `wip/c805-dec6`, not main; line 110: "What the deployed build holds was not seen." F1 line 95 says the proxy was read, not asked; F1 lines 84 to 86 still write "is served to anyone" and "answers 404 on the site" as observed.
   - Samuel's page of 30 November names places F1 does not count: 14 page files and 34 tables (row 218, "NOT BEFORE 1 December", its landing not stated in F1) and `latest_prices`, which "still gives the public key each held grid's newest price" (line 22).
5. **"A floor" is attached to the wrong number, and one range is wrong.**
   - F1 line 117: "2,140 tested and 1,360 passed on 19 November, 7.3 for each draft kept: a floor." The count of claims is a floor. The ratio is not: the missing runs add claims and 34 drafts both (`d1_report.md` line 191: "'tested per draft kept' (6.74) is of the 338 drafts the files name, not of the 364").
   - F1 line 31: "By family the pass rate runs from 5 to 95 percent (`misc502` 5 of 100; `seds502` 243 of 256)". `d1_report.md` lines 25, 41 and 47: `boem502` 3 of 3, `seds502_tariffs` 156 of 156, `worldco2` 89 of 92. The range is 5 to 100 percent.
   - F1 line 9: "it kept 292 drafts": 8 of them are the dry run `the_rest` (`d1_report.md` lines 42, 56, 59); without it 2,122 tested, 284 drafts, 7.47.
   - Not said in F1: the count the ruling put on the cards (2,277 "over 26 families") is this floor, and it holds 137 claims that were not tested by the five tests and the dry run's 18.
6. **F1 line 9: "The weekly hunt tested 96 distinct claims over eleven Saturdays, 50 passed at some time".** Three of the eleven runs are not Saturdays (13, 14 and 19 October: `d10_small.out`), one is a dry run, and the 50 passed "under three tests (to 19 October) and 25 under five (from 24 October)" (`d1_report.md` line 15). Under the five tests 25 pass.
7. **"All forty ... give their sentence's figures again" (F1 lines 7 and 62) includes draft 6, whose script computes what the engine no longer computes.** `docs/findings/prices/cheapest-hour-ercot-hb-north.reproduce.py` line 52 is the plain mean (`s['lhour'].mean()`); the measure is a circular mean since 29 November (rulings line 336, "Landed"; `prices_markets.py` lines 66 to 80). F1 has no line on finding 4.
8. **The scanner: "below every simulated rate" and "below chance" rest on three flags.** F1 line 10: "in the daily tables alone the real rate is 0.47 per 1,000, below every simulated rate"; line 129: "the daily tables flag below chance". `d3_report.md` line 148: 3 flags raised where the audit's independent share gives 4.2. Three against 4.2 is no difference. By rule, the weekly rate (1 flag) is above the simulated independent rate of 0 (`d3_report.md` line 146). The set is "Daily or sub-daily" tables (line 135), the audit simulated daily series. And F1 line 73, "the real monthly rate is below that cell", drops `d3_report.md` line 14: "above the simulated rate in 7 of the 36 cells".
9. **F2, the checks: an event draft is measured as a trend.** Orders 135 and 136 of the regenerated list (`events/cold-2026-fla`, `events/east-heat-2025-car`) claim one event year against the mean of the other years; F2 prints full years, typical yearly moves and a straight line's p for them (lines 369 and 370), and 136 is read as 2019 to 2025 where its sentence names "the other 7 years held, 2019 to 2026" (`d10_nine.out`). Of the 30 event drafts, 20 carry "years do not follow", a test of a line no event draft claims; the sheet's draft 22 is one (F2's table of the forty: "years do not follow", "5, 2018 to 2022", where `d4_report.md` line 59 has it as "not a yearly series", 8 rows, 2018 to 2025).
10. **F2, the held-grid check is uneven.** F2 line 23: "EIA's rows for New York and New England count". EIA's rows for the Midwest (MISO's region) and Central (SPP's) do not: orders 122 (`trade/pair-side-gap-rg-midw-se`) and 133 (`trade/pair-flow-rp-can-midw`) are on the list with their figures (`d10_small.out`, `review.py` lines 67 and 68). Either EIA's rows count for all four regions, or, by Samuel's answer 4 of 30 November, for none. F2 cites neither.
11. **F2 section A: three of the nine I read are not what their sentence suggests, and "new" is uneven.** Hosting jobs in California (definition: the draft's own limit), the median size of wind requests (a median of round sizes; the end year decides), Ohio's coal stocks and the LZ_SOUTH share (one year's move is larger than the whole change). Details under "B2". F2 prints no draft's "Its limits" line anywhere (`d10_small.out`: 0 matches).
12. **F2 line 11: "is passed by 58 percent of series that only wander (the audit's finding 1)".** The audit, line 92: "on a random walk of 11 years the straight-line p is under 0.05 in 58 percent". The list runs from 6 to 53 years. "Of 11 years" is dropped.

## The full list

### A1. File 1 against its working papers

Numbering continues the one-screen list; items 1 to 8 above are not repeated.

| # | F1 line | As written | What the paper says | Kind | Evidence |
|---|---|---|---|---|---|
| 13 | 7, 122 | "the 119 drafts of the new reading list (119 of 119)"; "the 41 of the reading list" | The list is 146 since 00:48 UTC; 27 were not run again. One of the 119 is "same" only by a rule added for it (order 62, a rounding tie) | differs now; caveat dropped | F2 line 9 (regenerated); `d9_report.md` lines 11 and 160 |
| 14 | 34 | "59 rows name ISO-NE, MISO, NYISO or SPP ... 11 of them were drafted" | "11 drafted, 10 of them outside the dry run" | caveat dropped | `d1_report.md` line 84 |
| 15 | 32 | "this is a scale, not a test" | Also: "The audit's simulation ran with `n_floor` 1, so its 'sample large enough' test always passed, where each candidate sets its own floor"; pass rates by span run from 14 of 66 to 215 of 226 | caveat dropped | `d1_report.md` lines 63 and 100 |
| 16 | 53 | "By net load: evenings and winter mornings" | 87 of the 100 hours start 18:00 to 23:00; 76 of the 100 are in July to October; 24 in January and February; 13 start 00:00 to 08:00 | loose: most are summer evenings | `d2_report.md` lines 9 and 86 |
| 17 | 8 | "with the same hours used and the same capacity" | The same capacity rule; the MW differ by set (25,938.5 and 26,507.5 in 2025) | loose | `d2_report.md` line 46 |
| 18 | 57 | "the level near 90 percent in the demand hours is overstated" | "how short, and why ... was not examined. A figure near 90 percent of capacity in the demand hours should be read with that" | stronger than the paper, and applied to the level only (see 3) | `d2_report.md` line 133 |
| 19 | 70 | "19 drafts added to the review list in all" | "added to the review list 19 in all (the log only)"; the log has a line for 40 of the 56 days | caveat dropped: 19 is of the logged days | `d3_report.md` lines 10, 26, 96 |
| 20 | 77 | "None is on a held grid's series" (the six drafts) | True of the drafts. Dropped: among the day's flags, one is on an SPP series of a license-needed table and one on EIA's MISO to SPP pair | caveat dropped | `d3_report.md` lines 20 and 302 |
| 21 | 10, 75 | "which the code keeps fresh until the scan of 8 December" | Read from code, and a statement about a day not yet run; the June step a month earlier supports it | read from code; a forecast | `d3_report.md` line 15 |
| 22 | 78 | "in the run that followed its reload of code that had changed on disk" | The paper's summary gives the import error and the log lines; the reload is not in the lines I read | not found (the rest of `d3_report.md` was grepped, not read) | `d3_report.md` line 304 |
| 23 | 88 | "the daily chart holds NYISO and SPP" | `daily_chart.HELD` names NYISO and SPP, that is, the chart withholds them. "Holds" reads as "contains" | misleading word | `d6_report.md` lines 17 and 87 |
| 24 | 88 | The scanner: "The same" | Also: ISO-NE's and MISO's license-needed tables leave the daily chart through `daily_chart.public_tables`; the audit said "not ISO-NE" | caveat dropped | `d6_report.md` line 45; audit line 104 |
| 25 | 91 | "`license_status.csv` names ISO-NE, MISO and NYISO in 50 rows" | 50 rows in all; 30, 28 and 35 tables name each | differs | `d6_report.md` line 29; `d6_census.out` line 4 |
| 26 | 94 | the weekly hunt's own rule ("whoever published the row") | The note: "whoever published the rows" | misquote | `automated_analysis_findings.md` line 165 |
| 27 | 118 | "the code as it was" | `run.py` and `watch.py` changed; the hunt's and the scanner's did not (F1's own line 11 says this) | F1 against itself | `d6_report.md` lines 21, 64, 72 |
| 28 | 101 | "fewer than eight full years in 17"; "Two are a trend with q under 0.05 on eight or more years" | The counts are the paper's. The eight-year line was ruled to have "no source" (rulings line 337), and the paper calls it one of "the round's own caveats" | uses a threshold ruled out; see C | `d7_report.md` line 8 |
| 29 | 102 | "all 96 claims agree with the numbers their own test words print" | "96 of 96; one rounded figure cannot decide its test" | caveat dropped | `d7_report.md` line 10 |
| 30 | 106 | "53 of the 96 claims carry no yearly values in the run file" | None of the 137 rows carries yearly values; 43 were on hand from the drafts' files and from recomputation | differs | `d7_report.md` lines 10 and 252 |
| 31 | 120 | "a check run over all 549 drafts" | 17 drafts' yearly file does not hold the claim, so no shape check ran on them | stronger | `d10_recount2.out` (flag `no_claim`, 1 and 16) |
| 32 | 121 | "30 to 36 a day on simulated daily series" | The audit's own line 172 also gives 4.5 for independent days; its "In short" says 30 to 36 | the audit's own short form; the low case is dropped | audit lines 17 and 172 |
| 33 | 63 | "For the other 20 the table file is older than the draft, so nothing could have moved" | The same, and it is said. But F1 line 7 says "Nothing moved in a full year" before it says for which drafts anything could | order of caveat | `d4_report.md` line 14 |

Checked in particular and found right: the table of ERCOT solar (32 values, `d2_report.md` lines 40 to 47); "In 2025 not one hour is in both sets" (line 46); wind, gas and CAISO figures of F1 lines 54 and 55; 2,377, 100, 2,277, 1,418, 338, 330, 6.74, 2,140, 1,360, 63.6, 292, 7.33, 137, 58, 46; the audit's shares (11.5 to 15.6, 37.8 to 43.2, 50.3 to 82.8, against the audit's own table, lines 87 to 89) and their products; the scanner's rates by rule; 84.4 percent, 200 of 203, 3 of 6,332, 199 of 37,863; the persistence counts; the finding 2 table's file counts against `d6_report.md` and the audit's 88, 54, 48, 12; the weekly run's 137, 38, 3, 96, 25, 2, 26, 70, 35.7, 8, 14, 13, 17, 43, 14 of 14, 13, 10.25 against 10.75; the five faults; the four Saturdays; each "The audit said" cell of the last table against the audit's text (all six match the audit's "In short" or its findings table). About 180 figures and sentences traced in all (not tallied one by one), of which the 33 items above are the exceptions.

### A2. File 1 against the rulings of 29 November and the answers of 30 November

| Ruling or answer | Where | What F1 does | F1 lines |
|---|---|---|---|
| Count of claims on the deep drafts' cards: yes, landed (`261d194d9`, `whole_hunt.py`) | rulings 334; method note line 178 | Re-asks it with the default "not written"; presents 2,277 as counted now, where the method note already states it | 9, 29, 117, 127 |
| Tight hours by demand: no; draft 3 "stays a draft, shown wrong" | rulings 335 | Re-asks without naming the ruling; never says draft 3 is listed as shown wrong | 8, 119, 126 |
| Cheapest hour by a circular mean: yes, landed (`36eb6ce6f`); "The drafts move when the hunt next runs" | rulings 336 | Silent; counts draft 6 among "40 of 40" on its old script | 7, 62 |
| A floor of eight years: no, "eight has no source" | rulings 337 | Reports "under eight full years in 9" and uses eight to sort the weekly hunt's passing claims, without the ruling | 65, 101, 120 |
| Lags and weekly clusters: no | rulings 338 | Silent on finding 11; nothing contradicts | none |
| Which test against chance: left | rulings 339 | Does not re-ask; "a scale, not a test" agrees | 32 |
| Chance line in the scanner's summary: yes, landed (`21fee98b2`) | rulings 331 | Asks whether it is "computed by grain, or dropped" without saying it stands by a ruling of eight days ago | 74, 129 |
| Statistics block (step or trend) on deep drafts built since | rulings 334; method note 178 | "found again from the tables; and now a check run over all 549": the decided block is not named | 120 |
| Answer 4, 30 November: EIA's own figures for New York, New England and the Midwest are public and are drawn | `for-samuel-2026-11-30.md` 36 to 41 | Treats EIA's rows as a held-grid matter (drafts 8 and 9 withheld; "would hold them") | 66, 87, 94 |
| Answer 5, 30 November: SPP's prices read; row 213 landed 4 December | same, 43 to 48; landing file line 212 | Puts SPP to Samuel as an open conflict of lists | 11, 91, 128 |
| Answer 2, 30 November: 14 public page files and 34 tables out (row 218); `latest_prices` still open | same, 20 to 26 | Not counted; "closed for the three grids" | 11, 90 |
| The impact study's default control moved to SPP's South Hub by request 591 | `d6_report.md` line 55 | Listed as a remaining held-grid place, not as a decided change | 84, 91 |

What the coordinator's list did not have: the three answers of 30 November (rows 9 to 11 of this table), the landed SPP row 213, the statistics block's step-or-trend half, that the card's 2,277 is the floor F1 itself measured, and that F1's weekly section sorts claims by the eight-year line.

### B1. File 2, regenerated: the recount

From `d10_recount2.out`. All agree with the regenerated file:

- 549 drafts; forty: 22 no flag, 18 flagged; other 509: 177 no flag; the builder's two-a-candidate rule re-applied to those 177 gives the same 146 ids in the same order.
- 19 new as far as found, 71 known in part, 56 known; 124 of 146 with p under 0.001; 27 with the few-years note; 66 with one observation a year (230 of all 549).
- The twelve flags' counts, forty and other: all 24 cells.
- Every one of the 146: the sentence equals the draft's own `.md` ("The finding."), the full years equal the draft's `.csv`, the strength and the straight line's p recomputed from the `.csv` equal the list's (0 differences). The 34 "By year" lines equal the `.csv` values in the file's own rounding (0 differences). That covers list numbers 31 and 58 (the former 57) and every other entry, not twelve.
- No listed sentence, slug or region holds ISO-NE, MISO, NYISO, SPP, New York, New England, or a battery or storage word, as words. By region, two do (item 10). PJM is named in 4 entries (65, 74, 108, 114); the method note line 165 says PJM is drafted.
- No em or en dash in the file.

### B2. Section A, the nine read in full (from each draft's files; `d10_nine.out`)

Their numbers on the regenerated list are in brackets. The ten that entered section A at 00:48 UTC (all on seven years) were not read.

| Draft | What its files show | Reading |
|---|---|---|
| Hosting jobs, California (104) | 35.9 percent of the 2012 to 2023 change is the one move into 2023 (18.3 percent in a year; the United States draft moves 10.4 percent the same year). The draft's own limit: "NAICS 518210's definition widened with the 2022 codes", and "the Census Bureau adds noise" | A definition at work, by the draft's own words. F2 does not carry the limit |
| Median size of wind requests, United States (124) | The value is 200 in 2017, 2018, 2019, 2021, 2022 and 2024, 150 in 2007 and 2008, 100 in 2006, 250 in 2023. Half the change is reached by 2007. The last move, 250 to 200, is 42 percent of the whole change, against it. F2's own variant gives 250 for 2025. 4 of 19 moves are zero, under the 40 percent the "typical move near zero" flag needs | A median of round project sizes: a staircase. The end year chosen decides the figure; the straight line's p is of a line through steps. Also a national median over all regions, the held grids' among them (`d9_report.md` line 19, not carried into F2) |
| Coal stocks, Ohio (137) | Range 1.73 (2022) to 9.59 (2009); the largest one-year move (into 2019) is 113.6 percent of the whole 2008 to 2025 change; strength 1.3 | Two December snapshots of a series that moves more in a year than the claim. The same candidate's Michigan draft is "known" |
| Day-ahead above real time, LZ_SOUTH (141) | Highest in 2017, lowest in 2024; the move into 2019 is 115.9 percent of the whole change; the first and last moves go against it; strength 1.3 | A rise then a fall; the first year (the table's first) sets the size. Not a trend from 2015 |
| Power plants' reported emissions, Alabama (81) | Lowest in 2020; 2023 equals 2020 to 0.03; a third of the change is the last year and a third the first. Limit: "a facility that drops below it leaves the sum" | No net move since 2020. The set of reporters can move the sum. Kentucky's draft of the same candidate is "known in part" |
| Gas fleet's heat rate, Florida (31) | 29.2 percent of the change is 2001 to 2002; half by 2003; 26.3 percent after 2005. Limit: fuel for useful heat at combined heat and power plants is counted | Mostly the first four years. Reads as efficiency; the files cannot tell it from a change of fleet |
| Industrial sales, MidAmerican (58) | 33.1 percent of the change is the move into 2025; the same utility's total rose 2.894 TWh that year, industrial 2.384 | Not a reclassification between classes on these files. A third rests on the latest year, which "may be preliminary". The same utility's total is "known" |
| Commercial price, Northern Indiana (111) and Puget Sound (112) | 40.3 percent of the change in the last year (111); 40.0 percent in the move into 2024 (112). "Nominal dollars" | Revenue over sales, nominal: not a tariff. The entry's title, "What commercial customers pay", says more than the measure |

"New as far as found" within one candidate: `ghg_power_state` 1 new and 4 known in part; `coal_stocks_dec` 2 new, 2 known, 1 known in part; `util_industrial` 1 new, 3 known in part (`d10_nine.out`). The verdict follows the search's luck by region more than the measure. F2 line 73 says it is "a statement about a search"; the heading "Not found printed by any publisher" says more.

### C. Both files: approval, cause, forecast, contradiction, code read as measurement

- **Approval.** F1 line 101 picks out two weekly claims ("Two are a trend with q under 0.05 on eight or more years: CAISO's curtailment share and ... ERCOT's West hub at night"): a reader takes them as the two that stand, on a q that "assumes independent years" (audit line 92) and an eight-year line ruled out. F1 line 7, "The arithmetic still holds", stands over draft 6 (item 7) and draft 3 ("shown wrong" by the rulings). F2 section C: "their use is as a check that the warehouse says what the publisher says": no figure was compared with a publisher on 7 December (F2 says so 60 lines later).
- **Cause.** None found in either file beyond the drafts' own sentences. F1 line 8 "the tables say by how much" comes nearest (item 3).
- **Forecast.** F1 lines 10 and 75 (item 21). F1 line 111, the page "is read" after 05:00 UTC: a plan in the present tense.
- **Read from code, written as seen.** F1 lines 84 to 86 and 92 (the proxy's answers; the caveat is at line 95). F1 line 22 (item 22).
- **F1 against F2.** F2 (regenerated) line 8 cites "the open-items file, item 8"; F1 as read has seven items. F2 line 11 gives 2,277 and 1,418 first and 2,140 second; F1 line 9 gives only 2,140 and 1,360 in its one screen. F2 states the rulings of 29 November; F1 does not (A2).
- **F1 against the audit.** None in the quoted figures. F1 line 3 says the audit "left four things 'not covered, or left open' and two data requests": the audit's list (lines 223 to 226) has four lines, the fourth holding two things (Stata, the page), which F1 counts as item 7: consistent.

## File 1 as rewritten at 00:54:26 UTC: what still stands

F1 was rewritten (177 lines, eight items) while this report was being written. It was grepped at 00:56 UTC for each item above, not read through. Line numbers here are of the rewritten state.

- **Mended by the rewrite:** the rulings of 29 November (new item 8, lines 119 to 132; "Not asked again", line 163); "reverses" and "the tables say by how much" are gone; draft 6's old script is named (lines 128 and 143); "it kept 292" is reworded; the 119 of 146 is stated (line 9).
- **Still stands, item 2 (the answers of 30 November):** the rewritten file cites `for-samuel-2026-11-30.md` nowhere. Line 157 still puts SPP to Samuel ("Which list holds ... Default: as it is"), under the sentence "None of these was ruled on 29 November" (line 153), which is true of that day and passes over answer 5 of the next and row 213's landing of 4 December. Lines 72 and 100 still treat EIA's rows as held, against answer 4.
- **Still stands, item 3:** line 10, "in the 100 hours of highest demand, with the same hours used and the same capacity, it rose from 68.9 to 85.4", with the denominator's caveat only at line 63.
- **Still stands, item 4:** "Closed for the three grids" (lines 14 and 96), with the NYISO watch chart in the public repository and the three places "changed in part" in the paper.
- **Still stands, item 5:** line 35, "from 5 to 95 percent"; line 12, "one for every 7.3 claims tested. A floor"; line 140, "7.3 for each draft kept, a floor".
- **Still stands, item 6:** line 12, "over eleven Saturdays, 50 passed at some time".
- **Still stands, item 8:** line 13, "below every simulated rate"; line 158, "the daily tables flag below chance"; line 79, "below that cell".
- **Still stand, from the table A1:** items 14, 16, 19 (line 76), 20, 21 (line 13), 23 (line 94), 25 (line 97), 26 (line 100), 27 (line 141), 28 (line 107), 30 (line 112).
- **New in the rewrite, not checked, and one to look at:** line 121 says the review list (`scanner_drafts`) was "read on 7 December" and that the audit's nine branches "merge cleanly today" with 19 tests run. Line 3 still says "no request to a service". `scanner_drafts` is in the live set by the memory note on Supabase reads; if it was read there, line 3 is no longer true as written. I did not see how it was read. The 13 and 6 of line 121 and "0 of 549 deep drafts carry the block" have no working paper among the seven that I found.

## What was not checked

- `d3_report.md` after line 150, `d7_report.md` after line 75, `d4_report.md` after its row 23 and `d9_report.md`'s table were grepped for named figures, not read through. `.out` files were opened only for: `d1_deep.out` (family rates), `d2_checks.out` (line 49), `d6_census.out` (license rows, the two watch charts), `d1_weekly.out` (run days).
- No git command was run, so no commit named in either file was verified, nor whether `wip/c805-dec6` and main differ in the files `d6` read.
- Nothing of the site: no build, no request. Whether any card holds the statistics block (F2 line 8, "no card of the 549 held it") was not checked.
- F1 after 00:42:44 UTC. If it is rewritten, part A and A2 are of the earlier state.
- F2: the ten entries that entered section A at 00:48 UTC; the 27 drafts not yet run again; the forty's table beyond draft 22; the split 10 and 220 of the one-observation note; `review.py`'s tests; the consequence and novelty scores behind the order (9 flagless drafts have no rank sum, 4 of them listed: `d10_recount2.out`).
- The draft audit's part C itself (how "new" was searched) and `inventory.csv` beyond its slugs being distinct (549 of 549).
