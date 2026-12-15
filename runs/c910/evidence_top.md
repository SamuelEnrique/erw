# The ERW in three phases: evidence, read on 14 December 2026

Energy Research Warehouse (ERW), chain 910, session 23000, the code machine. Facts only. This file argues nothing and proposes nothing: it states what exists, what a reader must not say of it, and what other projects publish, each with the file or page it was read from.

**How the ERW's counts were read.** Every count of the ERW below was printed today by one of three scripts. [T] and [C0] to [V3] were printed from the branch `wip/c910-notes` with `origin/main` `01950e859` merged into it (the commit of 14 December 2026, 12:28 UTC, which registered EPA AVERT's two tables; before it `861a10f0f`, 11:18 UTC, chain 900's mend of the daily run, and `c6e712047`, 10:58 UTC, its replay of the data machine's records of 12 December). [P] was printed at 11:32 UTC, before those merges, and reads none of the files they changed. No table was rebuilt, no connector, loader or test was run, and no model was called.

| Marker | Script | Its output |
|---|---|---|
| [T] | `docs/architecture/three_phases_count.py` (chain 895), run again today | the first block of [`evidence_2026-12-14_counts.txt`](evidence_2026-12-14_counts.txt) |
| [C0] to [V3] | [`evidence_2026-12-14_counts.py`](evidence_2026-12-14_counts.py) (this chain) | the second block of the same file, each line beginning with its label |
| [P] | `runs/c910/phase3_counts.py` (this chain) | [`docs/state/c910/phase3_counts.txt`](../state/c910/phase3_counts.txt), with the facts read beside it in `docs/state/c910/phase3_facts.md` |

**Four limits on what follows.**

- **The register is not a daily run's of today.** GitHub's daily run last committed `warehouse/metadata/coverage.csv` on 11 December 2026 (`864637d5c`, 17:17 UTC) and has not committed since [R2]. Today chain 900 changed the register twice on main: at 10:58 UTC it replayed the data machine's records of its run of 12 December (`c6e712047`; `git diff --numstat` gives 55 lines changed), and at 11:57 UTC it registered EPA AVERT's two tables (`1ea9e8bac`, merged 12:28 UTC). Every table count, row count and newest day below is the register's as of that last commit. The same counts on the register of 11 December are in this file's first commit (`88abd536d`).
- **The census of provenance on every row is older.** It reads `warehouse/metadata/variables/`, whose files were read from the tables between 20 November and 14 December 2026 (the latest was 30 November until the two tables registered today were added) [T]. Its shares are of the 170,232,682 public rows those files counted, not of today's 177,019,048.
- **Redivis itself was not read today.** What is said of the release is what the repository records, with the date of the record.
- **A count is given with its day.** Under "what is true today" stand some counts of earlier days: the census (to 30 November), the sixty questions (asked 10 December), the staging of the release (11 December), the tables that repeat PUDL (counted 10 December). Each says its day.

**How the other projects were read.** Five are described only from their own public pages, read on 14 December 2026, with the page's marker beside the statement; Halcyon is described from search summaries only (section 4 says why). The hosts, their robots files and terms are in `docs/state/c910/others_read.md`, section 1. Words in quotation marks are the page's own. "Not found" means not found on the pages read, which section 4 lists; it never means the project lacks the thing.

## 0. The counts at a glance

| Count | On 14 December 2026 | Read from |
|---|---|---|
| Tables | 720: 603 flagged public, 117 internal | `coverage.csv` [C0] |
| Rows | 201,365,183: 177,019,048 flagged public, 24,346,135 internal | `coverage.csv` [C12] |
| Tables by how they are made | read from a source 584 (485 public); computed from other ERW tables 103 (96 public); extracted by a model from documents 33 (22 public) | `coverage.csv`, column `tier` [C9] |
| Sources and publishers | 776 sources (586 public, 190 internal) from 310 publishers in `sources.csv`; 156 of them have a source flagged public; 2 publishers paused | `sources.csv`, `paused_sources.csv` [T] |
| License verdicts, by publisher | 281 publishers with a verdict in `license_verdicts.csv`: 130 may be public, 150 need written permission, 1 needs a paid license | [L1] [L2] |
| License verdicts, by table | 544 public, 117 internal, 59 unsettled | `docs/licenses.md`, written today [L8.2] [L9] |
| Validator | 717 tables pass, 3 pass with one warning | `coverage.csv`, column `validator_status` [C10] |
| Being current | of 160 tables of daily or finer data flagged public, 70 have a newest observation within 7 days of today and 30 within 2 days | `coverage.csv` [C1] [C2] |
| Provenance on every row of a public table, as counted from 20 November to 14 December | `source` 603 tables; address and read time 559 (56.9 percent of rows); vintage too 216 (18.3 percent); a license column 3 | `warehouse/metadata/variables/` [T] |
| Tests | 1,825 files with 13,252 test functions in `tests/`; 8 files with 76 in `package/tests/`. Counted, not run | the folders [T] [K3] |
| Pages open to visitors | 4 of 91 addresses | `site/lib/release.ts` [T] |

## 1. Phase 1: consolidation and harmonization

### 1.1 What is true today

**Tables and rows.**

- The register lists 720 tables holding 201,365,183 rows [C0] [C12].
- 603 tables (83.8 percent) holding 177,019,048 rows (87.9 percent) are flagged public. 117 tables holding 24,346,135 rows are internal [T]. The flag is not the license verdict: 50 of the 603 are held as "license needed" (below), and the 542 tables public by verdict on 11 December held 171,770,566 rows when they were staged for release (`docs/reviews/review-2026-12-11-release.md`, section A).
- Of the 603 flagged public: 485 are read from a source, 96 are computed from other ERW tables, and 22 are extracted by a model from documents [C9].
- 33 tables in all are extracted by a model (22 public, 11 internal), holding 224,982 rows [C13].
- Samples of three of them were read by hand today against the text the warehouse stores for each row: 106 of the 590 rows of `energy_deals`, 60 rows of `policy_actions` and 60 of the 462 rows of `datacenter_facilities`, with 30 newer rows beside them ([`docs/reviews/extraction-read-2026-12-14.md`](../reviews/extraction-read-2026-12-14.md)).
- `energy_deals` and `datacenter_projects` (195 rows, from which `datacenter_facilities` takes its news rows) carry 13 November 2026 as their `last_run` in the register; `policy_actions` (2,219 rows) and `datacenter_facilities` carry 11 December, the connector's run. In `policy_actions` the newest model score is of 12 November and 232 rows are unscored (the same review).
- One standard: `docs/datastandard.md` defines three shapes (series, entities, events), UTC time, fixed units, and four reserved provenance columns (`source`, `source_url`, `retrieved_at`, `vintage`).
- `warehouse/connectors/` holds 483 Python files and `docs/methods/` holds 635 method notes [T] [V3]. (The 483 files are not the 485 public tables read from a source: one file can write several tables.)
- The codebook was said on 11 December to document 601 public tables and 10,752 columns (`docs/architecture/three-phases.md`, section 1.2). The copy inside the package holds 598 tables and 10,706 columns [K5].

**Publishers.** Three files count publishers, each its own way.

- `sources.csv` registers 776 sources from 310 publishers. 586 sources are flagged public and 190 internal; none is without a license word [T]. 156 of the 310 publishers have at least one source flagged public [T].
- `license_verdicts.csv` holds a verdict for 281 publishers; 130 "may be public" [L1] [L2].
- Two publishers are paused and never requested: MISO (since 4 October 2026) and the Virginia State Corporation Commission (since 10 October 2026) [L10] (`CLAUDE.md`, "Key conventions").

**License verdicts.**

- What a verdict is, in the file's own words: "A session read one page of each publisher, once, and took the sentence that allows or forbids redistribution. The verdict is that session's reading of the sentence. It is not legal advice, and no lawyer has read it." (`docs/licenses.md`, first bullet.)
- By publisher (`license_verdicts.csv`): 281 publishers have a verdict. As the ERW is today: 130 may be public, 150 need written permission, 1 needs a paid license. If the ERW sold anything: 120, 158 and 3 [L1] [L2] [L3].
- By table (`docs/licenses.md`, written today): "544 public, 117 internal, 59 unsettled" [L8.2]. The register's flag says 603 public; the 59 between the two wait for a permission, a read or a ruling.
- 50 tables are flagged public where a publisher's sentence asks for permission; each is settled as "license needed" in `license_status.csv` [L4] [L8.4]. By the publisher that decides it, where a table can be under several: NYISO 35, ISO-NE 30, MISO 28; eight tables under each of 14 news outlets and six under each of eight more; seven under the Public Utility Commission of Texas; five under each of nine data center operators; one under each of four others (`docs/licenses.md`, "Read these first"; [L5] prints the first eight).
- 24 tables that may be public today would need permission if the ERW sold anything, SPP's 15 among them [L8.6].
- The record of reads holds 2,062 labelled requests (`license_reads.csv` [L6]): 981 labels are robots files and 162 are second reads of a publisher's current terms. 665 rows have the outcome "read" and 3 were not asked because paused. `docs/licenses.md` calls the 2,062 "publishers" and the other 1,394 "could not be read" [L8.3]; 933 of those 1,394 have an outcome that begins "read:" (`runs/c910/cold_read_checks3.out`).
- 162 publishers' sentences were confirmed against the publisher's current page from 13 November 2026 on, none with a sentence no longer there. 46 tables rest on a verdict read more than 30 days before the newest read in the record (27 November 2026) and not confirmed since [L7] [L8.7].
- PJM's own tables are internal, and from 21 October 2026 a table flagged public whose publisher asks for permission is held as "license needed" (`package/README.md`, "The license record"): NYISO 35 tables, ISO-NE 30, MISO 28 [L5]. `docs/licenses.md`, "Held figures that still show", lists 14 pages on which a held figure was still shown without those words on 21 October 2026; every page but the four demo pages is in review today [T].

**The validator.**

- `warehouse/validate/erw_validate.py` (588 lines) is the one gate a table passes before upload [V2]. Exit codes: 0 pass, 1 blocked, 2 bad input (`CLAUDE.md`).
- In the register, 717 tables pass and 3 pass with one warning: `census_metro_population`, `generator_pipeline_by_grid`, `iso_queue_snapshot_summary` [C10] [C11].
- 50 test files in `tests/` name the validator [V1].
- What it requires of provenance: `source` on a series row. It does not require `source_url`, `retrieved_at` or `vintage` (`docs/architecture/three-phases.md`, section 1.3, read from the validator on 11 December).
- On 11 December 2026 every file sent to the Redivis draft that day passed it first: 199 of 199 (`docs/reviews/review-2026-12-11-release.md`, section B).

**How current the daily tables are.** The rule is that of `docs/reviews/accelerator-2026-12-10/difference.md`, section 8: a table holds daily or finer data when the first interval the register gives is a day or shorter; its age is the whole days from its newest observation to today.

| Of the 160 tables of daily or finer data flagged public [C1] | Counted to 14 December [C2] |
|---|---:|
| Newest observation no older than 7 days | 70 |
| Of those, no older than 2 days | 30 |
| 8 to 330 days old | 57 |
| More than 330 days old (closed years, past events, histories; EPA AVERT's hours of 2023 among them) | 33 |

- "Flagged public" is the register's flag. 22 of these tables are "license needed" tables whose figures are held; of the 70 within a week, 14 are held and 4 are forecasts whose newest hour is after today (`runs/c910/cold_read_checks.out`, counted on the register of 11:40 UTC, when the tables numbered 159).
- On the register as it stood until 10:58 UTC today (GitHub's run of 11 December), the same four lines read 44, 12, 83 and 32: after chain 900 replayed the data machine's records, 26 more tables count as within the week (70 less 44).
- The daily workflow's commits on `origin/main` run from 29 November to 11 December 2026 without a gap, 13 days; none is dated 12, 13 or 14 December as of 12:40 UTC today [R1] [R2].
- The cause, as chain 900 on the data machine recorded it this morning (`docs/state/progress_c900.md` on `origin/wip/c900-notes`): on 11 December the Supabase load refused a table whose header and register disagreed on the read day; on 12 and 13 December a check that no internal identifier is in a public release file stopped the run before the live set and the commit. Its mend (`task/c900-daily-mend`) was merged into `main` at 11:18 UTC today (`861a10f0f`). No daily run had committed after it as of 12:40 UTC.
- 17 of the 160 end on 21 to 23 October 2026: sources read in the days around 22 October and not since [C5].
- 131 tables flagged public were last run on or after 7 December 2026 [C8]. Of all 720 tables, the most common days of a last run are 23 October (137 tables), 24 October (123) and 11 December (80) [C6].

**Provenance on the row** (the census, read from the tables between 20 November and 14 December 2026 [T]):

| Column, filled on every row of a public table | Tables (of 603) | Share of public rows counted |
|---|---:|---:|
| `source` (publisher and report) | 603 | 100.0 percent |
| `source_url` (the document read) | 573 | 56.9 percent |
| `retrieved_at` (the read time) | 559 | 56.9 percent |
| `vintage` (when the source published it) | 216 | 18.3 percent |
| A license column | 3 | 0.1 percent |

- 44 public tables carry no `retrieved_at` column: 73,378,083 rows, 43.1 percent of the public rows counted. The largest are EIA-930's hourly tables. Each file's header names its report and read time; the rows do not [T].
- 312 public tables have a `vintage` column that is empty on every row [T].
- The license is kept per source (`sources.csv`) and per table (`coverage.csv`), not per row, but for 3 tables with a license column.

**The record of every write.** An append-only archive keeps every row found new or changed, by month, and `restore.py` rebuilds a table from it (`warehouse/archive/README.md`; `ARCHITECTURE.md`, section 1a). On this machine today four tables were rebuilt from it or from Redivis at 11:18 UTC and 27 more by 12:00 (`docs/state/progress_c910.md`).

### 1.2 What must not be said

Each line is a sentence the files above contradict or do not support.

- **"720 public tables" or "200 million public rows."** 603 tables and 177.0 million rows are flagged public; by the license verdict 544 tables are public and 59 are unsettled [L8.2].
- **"Live", of the whole warehouse.** As of today 70 of the 160 tables of daily or finer data flagged public are within a week and 30 within two days, 14 of the 70 held and 4 forecasts; GitHub's daily run has not committed since 11 December [C2] [R2].
- **"Updated daily", without the dates.** No daily run committed on 12, 13 or 14 December (to 12:40 UTC; chain 900's mend of the run reached `main` at 11:18 UTC) [R2].
- **"Every row carries its source, read time, vintage and license."** `source` is on every row. The read time is on every row of 559 of 603 public tables (56.9 percent of rows), the vintage on 216 (18.3 percent), a license column on 3 [T].
- **"The ERW publishes all seven US grids' prices."** It publishes the grid operators' own data for ERCOT, CAISO and SPP. The tables of NYISO, ISO-NE and MISO are held as "license needed" (35, 30 and 28 tables [L5]), PJM's own tables are internal, and MISO has not been requested since 4 October 2026 [L10]. All seven are in EIA's tables, which are public (50 public tables carry all seven in the register's `iso` column [C14]): demand, generation and interchange, not prices.
- **"310 publishers' data is public."** 156 publishers have a source flagged public [T]; 130 have the verdict "may be public" [L2].
- **"The licenses were reviewed" in a legal sense.** The verdicts are a session's reading of one sentence a publisher; "no lawyer has read it" (`docs/licenses.md`).
- **"Open source" or "open data", of the ERW itself.** "Today the repository has no license. Its code is under copyright with no grant: others may read and fork it on GitHub, and nothing more." (`docs/reviews/review-2026-12-11-release.md`, section D.) The package's metadata reads `LicenseRef-Not-Yet-Chosen` (`package/pyproject.toml`), and no LICENSE file is in the repository's root.
- **"Validated" as "correct".** The validator checks a file against the shape `docs/datastandard.md` gives it (`erw_validate.py`, its own header). It does not check a value against its source, and it does not require the read time or the vintage on a row.
- **"The model-extracted tables are accurate."** Of the rows read by hand today, 43 of 106 deals, 25 of 60 policy actions and 31 of 60 datacenter facilities were clean on every field, and 13 of the 106 deals were not deals (`docs/reviews/extraction-read-2026-12-14.md`, sections 1 to 4).
- **"590 deals", or "the November mends fixed the extraction".** 13 of the 106 deal rows read are not deals, and the rules written after the audit of 6 November were never run over the rows already stored (the same review, "Read these first").
- **"The ERW reads the grid operators' reports with its own code."** Three connectors import Grid Status's open-source library (`docs/positioning.md`, section 5.3); "On reading grid operators' reports, the ERW follows; it does not lead" (section 6.1).
- **"Released" or "citable", of the whole record.** The released Redivis version, v1.0, holds one table (section 2.1).
- **"Deeper than PUDL on the federal forms."** "The ERW's EIA-860 tables are a snapshot and its monthly EIA-923 is 2025 alone", and it has no equal of PUDL's linking of plants and utilities across years and agencies. 55 ERW tables, 58,748,274 rows as counted on 10 December 2026, repeat work PUDL does (`docs/positioning.md`, section 3a.5).
