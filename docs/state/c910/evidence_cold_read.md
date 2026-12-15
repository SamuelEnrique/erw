Counts: faults of fact 18; faults of quotation 5; faults of tone or rule 10; faults of consistency 12; likely misreadings 10; missing "must not be said" lines 10.

# A cold read of `docs/accelerator/evidence_2026-12-14.md` (chain 910, session 23015, 14 December 2026)

Energy Research Warehouse (ERW), the code machine. The reader saw none of the work. The document was read at commit `8d08debc0` of `wip/c910-notes` and was not edited. No model API was called and no web request was made: the other projects' sentences were checked against `docs/state/c910/others_read.md` only. Line numbers are the document's.

**What was checked.** About 150 counts of the ERW against the line each cites; about 120 quotations (75 of other projects against the notes, 45 of repository files against the file); 21 "is ahead" statements; 34 "must not be said" lines; the dates and times against `git log`. Three scripts printed the register checks, each run by name: `runs/c910/cold_read_checks.py`, `cold_read_checks2.py` and `cold_read_checks3.py`, with their outputs beside them (`.out`; git ignores `runs/`).

**What stood.** Every number marked [T], [C0] to [C13], [R2], [L1] to [L8.7], [K1] to [K5] and [V1] to [V3] is in the line it cites, except as listed below. The sums add (582, 103 and 33 make 718 and agree with [C9]; 130, 150 and 1 make 281; 542, 117 and 59 make 718; 27, 3 and 0 make 30; the subjects make 30 of 47). The percentages follow (83.7, 87.9, 43.1, 0.1038). No em dash is in the file. The dates stand: `861a10f0f` was committed at 11:18:36 UTC on 14 December, `c6e712047` at 10:58:29 UTC, `864637d5c` at 17:17:17 UTC on 11 December, and `coverage.csv` was last committed in `c6e712047`. The first column of the table at line 80 as it stood on the register of 11 December (44, 12, 83, 32) is in the first commit's count file (`88abd536d`). The search for an MCP server finds one file, as line 207 says.

## 1. Faults of fact (18), most serious first

1. **Line 64.** "By publisher, where a table can be under several: NYISO 35, ISO-NE 30, MISO 28, and eight tables under each of the news outlets [L5]."
   - Wrong: [L5] prints the first eight publishers only. The whole list has eight news outlets at 6 tables and two at 1, and it also names a state commission and nine companies.
   - Shown by: `docs/licenses.md`, line 17 ("Read these first", fourth bullet); `docs/state/c910/phase3_counts.txt`, line 600.
   - Corrected: "By publisher, where a table can be under several: NYISO 35, ISO-NE 30, MISO 28; eight tables under each of 14 news outlets and six under each of eight more; seven under the Public Utility Commission of Texas; five under each of nine data center operators; one under each of four others (`docs/licenses.md`, "Read these first"; [L5] prints the first eight)."

2. **Lines 47 and 48.** "Three of them were read by hand today, row by row" and "Two of those three were last extracted on 13 November 2026: `energy_deals` (590 rows) and `datacenter_projects` (195 rows)".
   - Wrong, twice. Samples were read, not the tables: 106 of 590 deals, 60 policy rows, 60 facilities with 30 newer rows beside them. And `datacenter_projects` is not one of the three read: the third is `datacenter_facilities` (462 rows, `last_run` 11 December), which takes its news rows from `datacenter_projects`.
   - Shown by: `docs/reviews/extraction-read-2026-12-14.md`, lines 5 to 9 and 15; `coverage.csv` (`runs/c910/cold_read_checks.out`, lines 4 to 7).
   - Corrected: "Samples of three of them were read by hand today against the text the warehouse stores for each row: 106 of the 590 rows of `energy_deals`, 60 rows of `policy_actions` and 60 of the 462 rows of `datacenter_facilities`, with 30 newer rows beside them. `energy_deals` and `datacenter_projects` (195 rows, from which `datacenter_facilities` takes its news rows) carry 13 November 2026 as their `last_run`; `policy_actions` (2,219 rows) and `datacenter_facilities` carry 11 December. In `policy_actions` the newest model score is of 12 November and 232 rows are unscored."

3. **Line 66.** "The record holds 2,062 publishers asked or listed: 665 pages read, 1,394 that could not be read, 3 not asked because paused [L6] [L8.3]."
   - Wrong in substance, though it copies `docs/licenses.md` word for word. The 2,062 are the rows of `license_reads.csv`, one a labelled request: 981 labels are robots files and 162 are second reads of a publisher's current terms. Of the 1,394 "that could not be read", 933 have an outcome that begins "read:".
   - Shown by: `runs/c910/cold_read_checks3.out` (rows 2,062; outcome "read" 665; begins "read:" 933; "not asked" 3; other 461).
   - Corrected: "The record of reads holds 2,062 labelled requests (`license_reads.csv` [L6]), 981 of them robots files and 162 second reads of a publisher's current terms. 665 rows have the outcome "read" and 3 were not asked because paused. `docs/licenses.md` calls the 2,062 "publishers" and the other 1,394 "could not be read"; 933 of those 1,394 have an outcome that begins "read:" [L8.3]."

4. **Line 68.** "PJM's tables are internal. NYISO's, ISO-NE's and MISO's figures are held: a page or an answer shows "license needed" in their place (`CLAUDE.md`; `docs/licenses.md`, "Held figures that still show")."
   - Wrong pointer, and the section cited says the contrary for 14 pages. `CLAUDE.md` names neither PJM nor NYISO nor ISO-NE. The section of `docs/licenses.md` lists 14 pages on which a held figure was still shown without those words when read on 21 October 2026.
   - Shown by: `docs/licenses.md`, lines 3527 to 3544; `package/README.md`, lines 183 to 186.
   - Corrected: "PJM's own tables are internal, and from 21 October 2026 a table flagged public whose publisher asks for permission is held as "license needed" (`package/README.md`, "The license record"): NYISO 35 tables, ISO-NE 30, MISO 28 [L5]. `docs/licenses.md`, "Held figures that still show", lists 14 pages on which a held figure was still shown without those words on 21 October 2026; every one of those pages is in review today."

5. **Line 116 (and line 139).** "**"The ERW covers all seven US grids."** It publishes ERCOT, CAISO, SPP and EIA's data. NYISO, ISO-NE and MISO figures are held as "license needed", PJM's tables are internal".
   - The sentence does not contradict the claim. EIA's data is of all seven: 56 public tables that are not held name PJM in the register's `iso` column, and 58 name MISO (EIA-930's hourly demand, supply and interchange, NOAA's weather by grid, Berkeley Lab's queue file). What is held or internal is each operator's own data, prices first.
   - Shown by: [C14] (50 public tables whose `iso` is all seven); `runs/c910/cold_read_checks.out`, lines 68 to 129.
   - Corrected: "**"The ERW publishes all seven US grids' prices."** It publishes the grid operators' own data for ERCOT, CAISO and SPP. The tables of NYISO, ISO-NE and MISO are held as "license needed" (35, 30 and 28 tables [L5]), PJM's own tables are internal, and MISO has not been requested since 4 October 2026 [L10]. All seven are in EIA's tables, which are public: demand, generation and interchange, not prices."

6. **Line 317.** "The audit gives a range of about 8,500 to 12,000 t, as little as 800 to 3,300 t under another reading, and near zero at a long-run rate."
   - Wrong by omission: the audit's higher range is left out, so the range reads as running only downward.
   - Shown by: `docs/reviews/carbon-audit-2026-12-11.md`, line 1.
   - Corrected: "The audit gives about 8,500 to 12,000 t a year at the latest published fossil rates, 14,000 to 15,000 t at the hourly rates measured in 2006 to 2011, as little as 800 to 3,300 t if the hours it charges at a zero or negative price are met by surplus wind and solar, and near zero at a long-run rate."

7. **Line 120.** "**"The model-extracted tables are accurate."** Their fault rates by class, read by hand today, are in `docs/reviews/extraction-read-2026-12-14.md`; no figure from those tables should be quoted without that file beside it."
   - The sentence contradicts nothing: it points at a file and gives advice (see also tone, item 2).
   - Shown by: `docs/reviews/extraction-read-2026-12-14.md`, lines 41, 66, 91 and 101.
   - Corrected: "**"The model-extracted tables are accurate."** Of the rows read by hand today, 43 of 106 deals, 25 of 60 policy actions and 31 of 60 datacenter facilities were clean on every field, and 13 of the 106 deals were not deals (`docs/reviews/extraction-read-2026-12-14.md`, sections 1 to 4)."

8. **Line 122.** "**"Deeper than PUDL on the federal forms."** 55 public tables repeat work PUDL already does (`docs/positioning.md`, section 3a.5)."
   - Repeating a work does not contradict being deeper. The same section holds the sentences that do.
   - Shown by: `docs/positioning.md`, lines 193, 195 and 197.
   - Corrected: "**"Deeper than PUDL on the federal forms."** The ERW's EIA-860 tables are a snapshot, its monthly EIA-923 is 2025 alone, and it has no linking of plants and utilities across years and agencies. 55 of its public tables, 58,748,274 rows as counted on 10 December 2026, repeat work PUDL does (`docs/positioning.md`, section 3a.5)."

9. **Line 345.** "Grid Status's Markets team and Modo Energy's "more than 70" analysts write daily and take calls [G25] [M1]."
   - Wrong for Modo Energy. The "more than 70" are "power market analysts, data scientists, and engineers", and the notes give Modo no daily writing and no calls. Daily analysis and calls are Grid Status's.
   - Shown by: `docs/state/c910/others_read.md`, lines 167, 168, 344, 362 and 363.
   - Corrected: "Grid Status's Markets team writes daily analysis and takes advisory calls [G25] [G21]. Modo Energy says its team is "more than 70 power market analysts, data scientists, and engineers" [M1] and offers written research and advisory [M9] [M2]."

10. **Line 343.** "The ERW holds ERCOT node price tables (`ercot_node_prices_hourly`, `ercot_rtm_node_prices`, in `coverage.csv`)".
    - Incomplete in an "is ahead" line: the first of the two is internal.
    - Shown by: `coverage.csv` (`runs/c910/cold_read_checks.out`, lines 8 and 9).
    - Corrected: "The ERW holds ERCOT node price tables (`ercot_rtm_node_prices`, public; `ercot_node_prices_hourly`, internal; `coverage.csv`)".

11. **Line 272.** "+397 t: the sign turns".
    - The count file gives 397.5 (397.53 from the two per-MW figures), which rounds to 398. Every other figure of the table is rounded (125.5 is given as +126).
    - Shown by: `docs/state/c910/phase3_counts.txt`, lines 119, 124 and 126.
    - Corrected: "+398 t".

12. **Line 176.** "542 warehouse tables, 171,770,566 rows, 35.49 GB".
    - The 35.49 GB is the draft's 546 tables, not the 542.
    - Shown by: `docs/reviews/review-2026-12-11-release.md`, lines 10 to 13.
    - Corrected: "the draft held 546 tables and 35.49 GB: 542 warehouse tables with 171,770,566 rows, the v1.0 starter table and three metadata tables".

13. **Line 346.** "Ask the Grid's regulatory record and, from search summaries only, Halcyon's trackers cover the 50 state commissions [A13]. The ERW's policy monitor holds five sources."
    - The notes say Halcyon's catalog draws on the 50 commissions; its trackers are six named subjects. The ERW half has no source.
    - Shown by: `docs/state/c910/others_read.md`, lines 408 and 409; `sources.csv` (`runs/c910/cold_read_checks.out`, lines 148 to 152).
    - Corrected: "Ask the Grid says it holds "every energy case at the 50 state utility commissions" [A13]; from search summaries only, pages not read, Halcyon's catalog draws on all 50 state commissions. The ERW's `policy_actions` reads 5 sources, two of them state commissions' news pages, California's and Texas's (`sources.csv`)."

14. **Line 159.** "every number in an answer must appear in a tool result (`warehouse/chat/README.md`)".
    - The file's rule is wider.
    - Shown by: `warehouse/chat/README.md`, line 41.
    - Corrected: "every number in an answer must appear in a tool result, in the question, or in a tool argument".

15. **Line 143.** "no DOI is on a raw input."
    - No source. The two files the section cites do not hold the word.
    - Shown by: a search for "DOI" in `warehouse/archive/README.md` and `ARCHITECTURE.md` finds no line.
    - Corrected: "`warehouse/archive/README.md` and `ARCHITECTURE.md`, section 1a, name no DOI for a raw input."

16. **Line 234.** "they hold no aggregation rules."
    - No source; no script of the document looked.
    - Shown by: `package/llms.txt` holds "aggregat" on 10 lines; the eight read are descriptions of tables.
    - Corrected: "A rule for aggregating a table was not found in either (a search of `package/llms.txt` for "aggregat" finds 10 lines; those read are table descriptions)."

17. **Line 197.** "the summary block above is the only full run."
    - No source, and the run asked 57 of 60.
    - Shown by: `docs/state/c910/phase3_counts.txt`, lines 326 to 393.
    - Corrected: "The repository holds one outcomes file for the sixty, `site/data/research/sixty_c840.json`, in which 57 were asked."

18. **Line 263.** "no machine of the ERW has Stata (`docs/methods/datacenter_pays_algorithm.md`)."
    - The notes speak of the data machine and the code machine, not of every machine.
    - Shown by: `docs/methods/research_typed_questions.md`, line 103; `docs/methods/automated_analysis_findings.md`, line 302; `docs/methods/datacenter_pays_algorithm.md`, line 403.
    - Corrected: "The Stata files have not been run: Stata is on neither the data machine nor the code machine."

A fault in the count file, not in the document's sentence: [R1] prints "14" days with a commit "from 28 November to 14 December". The span holds 13 (29 November to 11 December); the fourteenth is the commit of 27 November, which the script's log reaches (`evidence_2026-12-14_counts.py`, lines 111 and 124). Line 87 of the document does not quote the 14 and stands.

## 2. Faults of quotation (5)

1. **Line 267.** "; "no figure is typed by hand" [P]."
   - The words are in neither file of [P] (`runs/c910/cold_read_checks2.out`, lines 56 to 58). They are `docs/methods/decision_record.md`, line 24 ("No figure is typed by hand.") and `docs/architecture/three-phases.md`, line 112.
   - Corrected: "; "No figure is typed by hand." (`docs/methods/decision_record.md`)."

2. **Line 378 (and line 135).** "its terms of use forbid access "using any engine, software, tool, agent, device or mechanism ... other than ... generally available third-party web browsers"" and "Nothing from those copies is quoted or used in this file."
   - The rule was to quote nothing from Halcyon's own pages. The terms page is one of the eleven copies (`3bb8e8c1c561`), it is quoted in the same paragraph, and the operator's name at line 135 ("Halcyon Carbon Inc.") is taken from it. The notes say so: "None is quoted in this file except the terms page, for this cell and for the company's name" (`others_read.md`, line 40).
   - Corrected, if the quotation is kept: "Nothing from those copies is quoted or used in this file except one sentence of the terms page and the operator's name, both from `https://halcyon.io/terms-of-service`." If it is not kept: give the terms in the document's own words and name the company "Halcyon" only.

3. **Lines 240 and 335.** "The agent's answers and the grid data may be incomplete, delayed, or wrong." [A4] and "The service informs decisions; it does not make them." [A5].
   - The notes give both sentences together under "[A4] [A5]" (`others_read.md`, line 296) and do not say which page holds which.
   - Corrected: mark each "[A4] [A5]", as the notes do.

4. **Line 255.** "the average-rate tons are "not the CO2 the plant displaces"".
   - The row names one file, `docs/methods/cost_of_power_seller.md`, and the words are not in it. They are `docs/methods/battery_carbon.md`, line 96 (section 6).
   - Corrected: add "(`docs/methods/battery_carbon.md`, section 6)" after the quotation.

5. **Line 148.** "Ask the Grid says source and vintage are on "every field on an asset profile" [A2]".
   - The notes hold "Every field on an asset profile" with a capital, as the start of the page's sentence (`others_read.md`, line 279). Small.
   - Corrected: "Ask the Grid says "Every field on an asset profile carries the source and vintage that established it" [A2]".

Checked and found word for word: every other quotation of [P1] to [P27], [G2] to [G28], [S5], [S6], [A1] to [A13] and [M1] to [M16] (about 70), and 40 quotations of repository files (`runs/c910/cold_read_checks2.out`, section 4). Apart from item 2, every statement about Halcyon is marked as from search summaries.

## 3. Faults of tone or rule (10)

1. **Line 3.** "the code machine (`samueloldlaptop`)". A machine's name that holds a person's first name. Corrected: "the code machine".
2. **Line 120.** "no figure from those tables should be quoted without that file beside it." Advice. Corrected in fact item 7.
3. **Lines 135 and 378.** "to be confirmed by a person in a browser"; "needs a person's reading in a browser." Advice. Corrected: "not read in a browser by a person".
4. **Line 311.** "The ones a reader is most likely to reach for:". A judgement with no source. Corrected: "Fourteen of them:".
5. **Line 146.** "with nothing built, there is no count to set beside the ERW's." It says the project has built nothing; the notes say only "Nothing built is shown on the pages read" (`others_read.md`, line 231). Corrected: "the pages read give no count to set beside the ERW's."
6. **Line 239.** "Not found for any of the six". Halcyon's own pages were not read, so nothing was looked for there. Corrected: "Not found on the pages read of the five projects whose pages were read; Halcyon's were not read".
7. **Line 88.** "the next scheduled run is the test of it." A statement about what is to come. Corrected: end the sentence at "(`861a10f0f`)", or add "No daily run had committed after it as of 11:40 UTC."
8. **Lines 132, 146, 223, 334, 347 and 351.** "Planned", "Its planned scope", "In what it plans to measure", "plans assessments": the document's own words about another project's plans. Line 130 quotes PUDL on 2027. Corrected: keep the page's sentences and introduce each with "The page says, in the future tense:"; whether a quoted plan may stay is the owner's ruling.
9. **Lines 235, 341 and 344.** The headings "Installed where people already work.", "In use, by anyone." and "Used to finance assets." characterize. The third states as fact what the page's own note calls an estimate. Corrected: "Listed in assistants' directories."; "Open on a free account."; "Curves its page says priced transactions."
10. **Figures with no marker.** Line 15, "55 of the register's lines" (true: `git diff --numstat c6e712047^ c6e712047` gives 55 and 55); line 87, "26 more tables" (70 less 44); line 106, "Four tables"; line 298, "USD 0.25 to about 0.90" marked [P], whose count file holds neither figure (they are `phase3_facts.md`, section 5.1); line 346, "five sources". Corrected: name the command or file at each.

None found: an em dash (searched); a person's name other than item 1 ("Parisi Labs, Inc." and "Halcyon Carbon Inc." are companies' names as the notes give them); the words "strong", "unique", "leading", "robust", "comprehensive", "better" (searched; "best" is inside a quotation at line 302).

## 4. Faults of consistency (12)

1. **Line 5.** "Every count of the ERW below was printed today by one of three scripts from the branch `wip/c910-notes` with `origin/main` `861a10f0f` merged into it". Not so for [P]: `phase3_counts.txt` was printed at 11:32:09 UTC at `fbaca21c6`, before the merge `1fdd47c08` (11:40:41 UTC), when 19 files differed from `origin/main` (its lines 5 to 28). No figure the document takes from [P] reads one of the 19. Corrected: add "; [P] was printed at 11:32 UTC, before that merge, and reads none of the files the merge changed."
2. **Line 10.** "[C1] to [V3]". [C0] is cited at lines 26 and 44. Corrected: "[C0] to [V3]".
3. **Line 20.** "Each is described only from its own public pages ... (section 4 lists the hosts, their robots files and terms)." Halcyon is described from search summaries (line 135), and section 4 lists pages and four terms questions, not each host's robots file and terms: those are `others_read.md`, section 1. Corrected: "Five are described only from their own public pages; Halcyon from search summaries only (section 4). The hosts, their robots files and terms are in `docs/state/c910/others_read.md`, section 1."
4. **Line 145.** "in the register of 11 December (`coverage.csv`)". Line 15 says every count is the register's as of `c6e712047` of 14 December. Corrected: "in the register (`coverage.csv`; the table's last run is of 11 December)".
5. **Lines 230, 232 and 234.** Each refers to a section for something that is not there. Section 2.2 does not say the ERW's AI readers are its own pages (that is `three-phases.md`, section 2.3); section 2.1 names no DOI (it is `package/README.md`, line 32, and `review-2026-12-11-release.md`, section A); section 2.1 does not say what `llms.txt` gives (it is `package/README.md`, "The tables"). Corrected: cite those files.
6. **Line 268.** "As the page computes them, printed today by `site/scripts/c820-decisions-print.mjs` [P]". The marginal column is not printed by that script: records 1 and 3 are arithmetic on the two files, records 2 and 4 are quoted from method notes (`phase3_facts.md`, lines 98 and 353). Corrected: "Dollars and tons at the average rate as the page computes them, printed today by that script; the marginal column from the two files (records 1 and 3) and from the method notes (records 2 and 4) [P]".
7. **Line 287.** "A sixth set of twenty has no results file on main." The method note calls it the seventh and records its outcome: "sixteen answered, each reproduced ... and four refused" (`docs/methods/research_typed_questions.md`, line 107). Corrected: "A sixth file of twenty questions has no results file in the checkout; the method note records sixteen answered and four refused."
8. **Line 355.** "Three of the six projects have more pages than were read". The notes: "Every project has more pages than were read" (`others_read.md`, line 12). Corrected: "Every project has more pages than were read".
9. **Line 378.** "Nothing from those copies is quoted or used in this file." See quotation item 2.
10. **Line 106.** "Four tables on this machine were rebuilt ... this morning". The note it cites records four at 11:18 UTC, 20 more at 11:42 and five by `restore.py` at 11:50 (`docs/state/progress_c910.md`, lines 14, 51 and 53). Corrected: "Four tables were rebuilt at 11:18 UTC, and 25 more by 11:50".
11. **Lines 192 and 288.** The mean of USD 0.1038 is "of the 44 that reached the planner" at line 192 and "a question on average in the sixty" at line 288. Corrected at 288: "USD 0.1038 on average for the 44 questions of the sixty that reached the planner".
12. **Lines 100, 104 and 215.** "The license is kept per source ... and per table ..., not per row" beside "A license column: 3 tables". Corrected at 104: "not per row, but for 3 tables with a license column".

Dates and times: none found wrong. Seven were checked against `git log` (the three commits of line 5 and line 15, the first commit, 11:18, 10:58 and 17:17 UTC).

## 5. Likely misreadings (10)

1. **Lines 33, 80 to 85, 113 and 140: "public".** The 159 are public by the register's flag. 22 of them are "license needed" tables, whose figures are held. Of the 70 within a week, 14 are held and 4 are forecasts whose newest observation is after today; of the 30 within two days, 8 and 4 (`runs/c910/cold_read_checks.out`, lines 132 to 139). Clearer: "of 159 tables of daily or finer data flagged public (22 of them held as "license needed"), 70 have a newest observation within 7 days, 4 of those being forecasts that run past today".
2. **Lines 27, 45 and 112: "177,000,924 public rows".** By the flag. 5,091,563 of them are in the 50 "license needed" tables (the same output, lines 155 and 156). Clearer: add "flagged public; the 542 tables public by verdict held 171,770,566 rows when staged on 11 December".
3. **"Today" in sections 1.1 and 2.1.** The headings say "What is true today"; under them stand the census of 20 to 30 November, the verdicts of 5 December, the 55 tables counted on 10 December, the sixty asked on 10 December and the staging of 11 December. Clearer: put the day in each such line, as line 92 does.
4. **Lines 55, 62 and 66: three counts called publishers.** 310 (in `sources.csv`), 281 (with a verdict) and 2,062 (rows of the reads record). See fact item 3. Clearer: name the file with each.
5. **Line 117.** "156 publishers have a public source" is the flag; by verdict 130 publishers "may be public" [L2]. Clearer: give both, as line 112 does for tables.
6. **Line 48.** "`policy_actions` ... was last run on 11 December" reads as the model's extraction. It is the connector's run. Clearer: see fact item 2.
7. **Line 90.** "23 October (137 tables), 24 October (123) and 11 December (80)" follows a sentence about public tables; the three counts are of all 718 ([C8] gives 74 public on 11 December). Clearer: "of all 718 tables".
8. **Lines 15 and 80.** "the data machine's records of 12 December" and "the register's newest run is of 13 December, 02:51 UTC" read as two runs or as a contradiction. Clearer: say whether the run of 13 December, 02:51 UTC, is the run the replay names as 12 December.
9. **Lines 261 and 317.** "47.2 t ... avoided" and "99.4 t ... added" are over the 359 days counted of twelve months, and "About 9,900 t" does not say added. Clearer: "about 9,900 t of CO2 added a year at the marginal rate".
10. **Line 347.** "the register does hold `generation_outages_hourly` and `census_county_population`" invites "the ERW holds outage and equity data". The first is generating capacity out of service as CAISO and SPP report it (`coverage.csv`, `source_report`), not electricity not served; the second is population. `docs/architecture/three-phases.md`, line 199: outages and equity are what "the ERW does not measure". Clearer: say what each table is. Also line 50 beside line 46: 483 is both the Python files of `warehouse/connectors/` and the public tables read from a source; the two are not the same count.

## 6. Missing "must not be said" lines (10)

1. **"Open source" or "open data", of the ERW.** "Today the repository has no license. Its code is under copyright with no grant" (`docs/reviews/review-2026-12-11-release.md`, section D); `package/pyproject.toml`, line 16: `LicenseRef-Not-Yet-Chosen`; no LICENSE file is in the root.
2. **"The ERW reads the grid operators' reports with its own code" or "independent of Grid Status".** Three connectors import Grid Status's open-source library, `gridstatus` 0.36.0 (`docs/positioning.md`, section 5.3); "On reading grid operators' reports, the ERW follows; it does not lead" (section 6.1).
3. **"Users", "customers" or "a team".** "The ERW can name none" (`docs/positioning.md`, section 3a.5); "No customers, no revenue, no service level" (section 7); "One builder" (section 6.1). The notes' "Standing" lines for the others were left out of the document.
4. **"More accurate" than another project.** "No number of the ERW was compared with a number of either company" (`docs/positioning.md`, section 7).
5. **"13,252 tests pass."** They are counted `def test_` lines; no test was run today (line 5), and the package's tests failed 150 of 801 on the code machine on 6 November (`package/README.md`, "Tests").
6. **"The release has a DOI" or "v1.0 can be cited by its DOI".** The DOI is the dataset's; "v1.0's own DOI field is empty" (`docs/reviews/review-2026-12-11-release.md`, section E).
7. **"The Redivis record is kept current by the daily run."** "the daily run uploads to the old account's dataset, not to this one. Nothing scheduled writes this draft" (the same file, section E).
8. **"The staged release is clean as it stands."** On 12 and 13 December the daily run's check found identifiers of internal tables in the staged release's files; they were removed in the repository today (`progress_c900.md` on `origin/wip/c900-notes`, lines 9 and 10). Redivis was not read today, so the draft's own text is not known.
9. **"590 deals", or "the November mends fixed the extraction".** 13 of the 106 deal rows read are not deals; "The mends of November did not reach the stored rows" (`docs/reviews/extraction-read-2026-12-14.md`, lines 16 and 30).
10. **"Research's stored answers are findings" or "each card gives its true read day".** Of the ten, none passes the editor's tests 2 and 4, two give a read day false on its face and three rest on a table last read in October (`docs/reviews/research-editor-read-2026-12-14.md`, lines 18, 19, 21 and 23).
