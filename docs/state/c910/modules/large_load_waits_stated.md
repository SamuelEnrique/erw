# The written answer "the waits for a grid connection that public documents state for a large load" (`q_large_load_waits_stated`), chain 910, session 23037

Written by a builder session on the code machine, 14 December 2026, finished 23:06 UTC (the clock read with `date -u`). No model called, no web request, model spend USD 0 (`RESEARCH_GENERAL=off` in every command, script and test). Nothing committed, pushed or switched. Files beside this one are in `large_load_waits_stated/`.

## What it answers

"What waits for a grid connection do public filings state for large loads in ERCOT?" (or CAISO, or the Southwest Power Pool; Texas is read as ERCOT's grid and California as CAISO's, and the card says so).

- Module: `warehouse/analysis/research/q_large_load_waits_stated.py`, NAME `large_load_waits_stated`. Its name was already in `engine.MODULES`; `engine.py`, `engine_places.py` and `research_common.py` are not touched.
- Table: `large_load_public` (public by the owner's ruling of 14 October 2026: facts with a link, no quoted text). Read: the rows whose `grid` is `ercot`, `caiso` or `spp`, kept before anything else (`READ_GRIDS`, in the `keep` of `read_table`), then the one grid asked, `row_kind` wait, `wait_counted` yes, `load_scope` beginning "large loads".
- The card lists each statement as written (`duration_as_stated`) with who stated it (`parties`), the kind of document and its date, grouped by the ERW's stage class and its reading (`wait_basis`), and counts them. No duration is added, averaged, ranked or put in a range; the listing's order is stage class, reading, document date, never length (pinned in the test).
- `numbers()` are counts only: `statements`, `measured`, `expected`, `general_statement`, `no_duration_written`, `documents` (distinct `source_url`), `entities` (distinct `parties`), and two text fields, `oldest_document` and `newest_document`. A reading the table did not have before is counted apart as `other_basis`.
- Each CSV row carries the statement with `source_url`, `document_title`, `page`, `event_date`, `public_basis`, `document_type`, `regulator`, `state`, `event_id`, `table` and `read`. No text of a document beyond `duration_as_stated`.
- The source line names the entities of the rows read, one by one (compute writes them into the table's line), so CAISO is credited by name where its document is read.

## Counts by grid (the real table, read 2026-10-13)

| Grid | Statements read | Measured | Expected | General statement | No duration written | Documents | Entities | Documents dated |
|---|---|---|---|---|---|---|---|---|
| ERCOT | 12 | 3 | 7 | 1 | 1 | 7 | 4 | 2025-05-01 to 2026-09-18 |
| CAISO | 3 | 0 | 3 | 0 | 0 | 3 | 3 | 2025-02-18 to 2026-09-24 |
| SPP | 3 | 0 | 3 | 0 | 0 | 1 | 3 | 2026-08-21 |

- These equal the prompt's counts (12, 23 of which 3, 3) and the method note's table (`docs/methods/large_load_public.md`: 12 with 3 measured and 7 expected, 3, 3; newest documents 18 September, 24 September and 21 August 2026).
- CAISO's 23 rows of a duration: 10 are not a load's wait (`wait_counted` no: a regulator's approval time), 10 are a figure for every distribution project, 3 are read.
- ERCOT's first sentence: "Public documents state 12 waits for a large load on ERCOT's grid (3 measured, 7 expected, 1 general statement, 1 with no duration written), in 7 documents of 4 entities, dated 1 May 2025 to 18 September 2026. As written, stage class under construction or energized, measured: approximately 220 days (ERCOT, commission filing of 1 May 2025); 825 days and 687 days (Oncor Electric Delivery, commission filing of 25 August 2025)". The other nine are in the paragraph, as written.
- The row that reads "stated in words, not as a figure: see the document" is not on any of the three grids, so no card of today shows it. The module keeps such a row as it is and counts it; the test pins that on a made-up row.

## The eight proofs

1. **Three wordings agree** (`large_load_waits_stated/asked.json`, `asked.out`; script `runs/c910/llws_prove.py`). The EXAMPLE, "How long do large loads wait to connect to the grid in Texas, according to public filings?" and "What delays do public documents state for a data center to be energized on ERCOT's grid?": each picked by this module, the same nine numbers, `python_all_matched` true for each (9 numbers printed). CAISO (asked as CAISO and as California) and SPP are answered too.
2. **The questions it was written for.** The fourth thirty's fc08, "How long would a 150 MW load wait for a grid connection in Texas?": picked by this module and REFUSED by name ("the question puts a size on the load (150 MW), and no statement the table holds is tied to a load's size ..."), with the question it does take. The fifth thirty's gc07, "How many large loads are waiting to connect in ERCOT, and how many MW do they add up to?": picked and REFUSED by name (not this answer's figure; ERCOT publishes its queue by status as a picture of a chart, the header of `ercot_large_load_status`; the megawatts public documents state are not added, the header's DO NOT SUM; held: the MW approved to energize, with `large_loads_texas_peak_share`'s own question). Both were "for the planner" in the stored results.
3. **Refusals** (`asked.out`, 39 questions, none not as expected):
   - by this module, by name: a size (fc08; "larger than 75 MW"); a count or the MW of loads waiting (gc07; the second thirty's g06); a median, an average, the typical and the longest wait; a load of the asker's own; "projected"; a year named (2025) and "since 2024"; no grid named; two grids named; a grid with no statement (pinned on a made-up table).
   - by the engine, before this module: New York, New England and MISO (held: NYISO, ISO-NE, MISO by name); PJM and Northern Virginia (the engine's standing words, which speak of prices and queues); a year to come; "pay" (a measure). Virginia, Pennsylvania, Ohio, Arizona, Georgia and Dallas are refused at the pick as a place: see "The main session's correction".
   - left where they were: `large_loads_texas_peak_share`'s EXAMPLE and its stored questions (i06, f09, z07, the first thirty's), the generators' queue answers, the data center construction answer.
4. **Hand check by another route** (`handcheck.py`, a copy of `runs/c910/handcheck_large_load_waits_stated.py`; `handcheck.out`): `csv.reader` only, fields by the header's order, the three grids kept first. All 27 numbers (9 a grid) the same as the cards'. Also: each card's CSV holds exactly the table's rows read, no field different; every figure of the rows read is printed as written on the card; no row read carries megawatts beside its duration (the size refusal's reason).
5. **It steals no question.**
   - `pick_regress.out`: the notes worktree's script, run from `C:\Users\lossa\Documents\erw-c910-notes` (it reads the research worktree): 192 questions, 1 pick moved since its record, the sixty's c05 to `grid_co2_rate`, another module's. None moved to this module.
   - `pick_regress_own.out` (`runs/c910/llws_pick_regress.py`, on the pattern of `its_pick_regress.py`: every question of every JSON file in the research folder and of the stored answers, with this module and without it): 469 wordings, 55 modules, 3 picks moved, each from no answer to this module's refusal by name: fc08, gc07 and the second thirty's g06 ("How many MW of large loads were still waiting for ERCOT's approval to energize in its latest report?", "for the planner" before as a measure; it asks the MW of loads waiting, which is not held). All 34 other answers' EXAMPLE questions are still their own.
6. **Test file**: `tests/test_session23037_research_large_load_waits_stated.py`, 21 tests, 21 passed (`tests_mine.out`). A made-up table in a temporary folder (every entity, figure and address invented) with rows that must never appear (PJM's, NYISO's, "more than one", "none of the seven", a regulator's approval time, a figure for every distribution project, a megawatt row). `tests/test_session15210_research.py`: 15 passed (`tests_15210.out`). `tests/test_session23000_research_read_day.py`: 7 passed. Twelve other research test files that pin picks: 127 passed (`tests_other_pins.out`). Not run: the whole suite; `tests/test_session23036_research_than_sides.py` (another session's, in flight).
7. **The method line** (for `docs/methods/research_typed_questions.md`; not written there):

   - **The waits public documents state for a large load** (`q_large_load_waits_stated`, session 23037): `large_load_public` (public by the ruling of 14 October 2026), the rows of one grid, ERCOT, CAISO or the Southwest Power Pool (Texas read as ERCOT's grid, California as CAISO's), that state a duration (`row_kind` wait), that the table marks as a load's wait (`wait_counted` yes) and that are about large loads, not every distribution project. Each statement is listed as written (`duration_as_stated`) with who stated it, the kind of document and its date, by the ERW's stage class and reading (measured, expected, a general statement, what happened with no duration written); the numbers are counts only (statements by reading, documents, entities). No duration is added, averaged, ranked or put in a range: the entities count differently and a document often states a total and its parts. Not a period's figure: every statement held is listed with its document's date. The rows of the grids held for a license, of more than one grid and of none of the seven are never read. Refused by name: a load of a stated size, a count or the MW of loads waiting (ERCOT publishes its queue by status as a picture), a median or typical wait, a forecast, a period, two grids, no grid. Checked against a reading with the csv module (`runs/c910/handcheck_large_load_waits_stated.py`): the same counts for the three grids.
8. **Stored files** (the EXAMPLE's): `large_load_waits_stated/erw_2026_research_large_load_waits_stated.csv` (12 rows), `large_load_waits_stated.py` (run by the engine: 9 numbers, all matched), `large_load_waits_stated.do` (written, never run: no Stata on this machine), `large_load_waits_stated.json` (the card). CAISO's and SPP's are in `caiso/` and `spp/`.

## The main session's correction (22:57 UTC), and what it changes

My first `PLACES` held every place a question can name, so that a state outside the three grids reached the module and was refused there by name. That broke `tests/test_session15210_research.py` (`test_the_laptops_questions_get_a_refusal_not_a_near_card`: "How long do data centers wait to connect in Virginia?" must be refused at the pick as a place). `PLACES` is now the three grids' own names only: `ercot`, `texas`, `caiso`, `california`, `spp`, `southwest power pool`. That test file passes, its ten questions keep their picks, and my test pins the same.

What follows from it, for the main session to weigh:

- A place outside the three grids (Virginia, Pennsylvania, Ohio, Arizona, Georgia, Dallas) is refused by the engine with its standing sentence for a place, not by this module's sentence. The third thirty's z08 (Georgia, 100 MW) therefore stays where it was, "for the planner (place)".
- `engine.answer` hands a refusal of kind place to the general path when `RESEARCH_GENERAL` is on (its lines 325 to 332). So on the data machine a large-load question naming Virginia or Pennsylvania goes to the planner, which this module cannot keep from reading `large_load_public` by state. The method note says a count by state is not given because a state inside a held grid would give that grid's count. I did not run the general path (model spend USD 0) and do not know what it does with such a question.
- The module still refuses such a place by name, without a count, if it is asked directly (`read_question`; pinned for New York, PJM, MISO, Virginia, Pennsylvania and New Mexico with `compute` on a folder that does not exist, so no table is opened).

## Decisions made without a person

- **"More than one" and "none of the seven" are not read**, as the prompt's default. The paragraph says so.
- **The first sentence holds more than three numbers.** The prompt asks for the count, the readings and the measured figures as written; the brief's rule of three numbers is not kept here. Where no statement is measured and there are at most four, the sentence lists them all (CAISO, SPP).
- **"To energization" is not written.** The table gives a stage class ("under construction or energized"), not where a wait starts and ends; the card says the class and that the document, at the link and page, says from when to when.
- **"Public documents", not "public filings", on the card.** Three of the rows read are an operator's own document, public by its terms (`public_basis`), not a filing.
- **A period is refused by name, not used as a filter** (`ANY_YEAR`, `ANY_MONTH`, `SPANS` are set so that the engine passes the question on): the table dates a statement by its document, not by when the wait ran.
- **`READS` is empty**, as `q_interconnection_time_states` has it: `license_status.csv` holds no line for this table, so the engine needs no publisher named. The grids read are `READ_GRIDS`.
- **Four MATCH groups** (a load or data center; large, a size in MW or a data center; a word of waiting; a word of the connection), one more than the grid-against-grid queue answer, so that a large load's wait is not given a generator's months. A battery or a generator beside the load keeps the question away (`AVOID`).
- **`CONDITIONS_READ`** names a size condition ("larger than 75 MW") so that the module refuses it by name instead of the engine passing it on as a condition.
- A general "how long does a large load wait to connect in ERCOT (today)" is answered with the list; the paragraph says no statement tells how long a load asked about today would wait. A load of the asker's own ("our data center") is refused by name.

## Limits, said plainly

- The answer is a list of 12, 3 and 3 statements. It is not a wait time, and the card says so.
- The table was built on 14 October 2026 (rows read 13 October); no later document is in it.
- The reason given for no count of loads waiting (the picture of a chart) is ERCOT's and is said only on ERCOT's card and refusal. For CAISO and SPP the card says only that it counts statements, not loads.
- `utility_large_load_queue_totals` is in the coverage file and not on this machine; the module does not read or name it.
- The engine's refusal for PJM speaks of "prices and queues", and for a held grid of "data the ERW holds only under a license": standing words, not about this table, whose rows are public. Not changed.
- My first look at the table (`runs/c910/llws_explore.out`) counted the wait rows of every grid, the held ones among them, before I filtered it; I reran it on the three grids only and the earlier output is overwritten. No held grid's count is in any file of this module or in this report.
- A document title is carried in the CSV as the table holds it; the titles of the 18 rows read name companies and bodies, no person. The module does not check a title.

## Diffs needed in a shared file

None. Seen while probing (`large_load_waits_stated/asked_more_wordings.out`), and safe as it is: "In which states do large loads wait longest for an interconnection?" is still the by-state queue answer's by its four groups (it stands earlier in `engine.MODULES`), and the engine then refuses it as a measure ("load"), so no generator's months are given for a load.

## Could not do

- Run the do-file (no Stata).
- Run the general path, or see what the planner does with a place outside the three grids.
- Run the whole test suite (the laptop's memory), or `test_session23036` (another session's file, in flight).
