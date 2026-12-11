# The ERW in three phases

Energy Research Warehouse (ERW), chain 895, session 17900. Written on 11 December 2026 (2026-12-11).

The framework is Samuel's. Phase 1 is harmonization: every source cleaned into one standard, with source, read time, vintage and license on every row. Phase 2 is the context layer: one record that the tools, the Python package and the AI all read, and no number without its query. Phase 3 is the research agent: a decision answered in dollars and tons, with the file that reproduces it.

**How the counts were read.** Every count of the ERW below was read from this repository on 11 December 2026, with `warehouse/metadata/coverage.csv` at its commit 864637d5c. `docs/architecture/three_phases_count.py` prints every one of them again, and `docs/architecture/three_phases_count.txt` is its output on the day. The registers are `warehouse/metadata/coverage.csv` (last written at 17:17 UTC that day), `warehouse/metadata/sources.csv` and `warehouse/metadata/paused_sources.csv`. The census of provenance on every row reads `warehouse/metadata/variables/` (one file a table, each column with its count of empty cells, read from the tables between 20 and 30 November 2026). Its row shares are of the rows those files counted (170,214,558 public rows), not of today's register (176,574,211).

**The counts at a glance.**

| Count | On 11 December 2026 | Read from |
|---|---|---|
| Tables | 718: 601 public, 117 internal | `warehouse/metadata/coverage.csv` |
| Rows | 200,926,010: 176,574,211 public, 24,351,799 internal | `warehouse/metadata/coverage.csv` |
| Public share | 83.7 percent of tables, 87.9 percent of rows | `warehouse/metadata/coverage.csv` |
| Sources and publishers | 774 sources (584 public) from 310 publishers (156 with a public source); 2 publishers paused | `warehouse/metadata/sources.csv`, `warehouse/metadata/paused_sources.csv` |
| Provenance on every row of a public table | source 601 tables; address and read time 557 (56.9 percent of rows); vintage too 214 (18.3 percent); a license column 3 | `warehouse/metadata/variables/` |
| Tools | 31: 6 built, 19 partial, 2 not begun, 4 planned | `docs/platform-tools.md` |
| Tests | 1,818 files with 13,220 test functions in `tests/`; 8 files with 76 in `package/tests/` | the folders |
| Pages open to visitors | 4 of 91 addresses | `site/lib/release.ts` |
| Research's written answers | 37 question modules | `warehouse/analysis/research/` |

**How the neighbors were read.** PUDL, Grid Status and the Stanford grid platform are described only from their own public pages, read between 21:21 and 21:29 UTC on 11 December 2026. Every statement carries a marker such as [P2], which is a row of section 6. Words in quotation marks are the page's own. "Not found" means not found on the pages read; section 6 lists them. They are neighbors, and where one is ahead, this says so.

## 1. Phase 1: harmonization

### 1.1 What it is

Every source the ERW reads is cleaned into one standard: three table shapes, UTC time and fixed units, so that any two tables can be joined. Every row says where it came from: the source report, when it was read, which vintage of the report, and under which license it may be shown.

### 1.2 What exists today

- **One standard and one gate.** `docs/datastandard.md` defines the three shapes (series, entities, events) and the reserved columns `source`, `source_url`, `retrieved_at` and `vintage`. `warehouse/validate/erw_validate.py` is the gate every table passes. In the register, 715 tables pass and 3 pass with one warning.
- **Tables and rows.** `coverage.csv` lists 718 tables holding 200,926,010 rows.
  - Public: 601 tables (83.7 percent) holding 176,574,211 rows (87.9 percent).
  - Internal: 117 tables holding 24,351,799 rows, licensed for the ERW's own use only.
  - Of the 601 public tables, 483 are read from a source, 96 are computed from other ERW tables and 22 are extracted by a model from documents (the register's `tier`).
- **Sources and publishers.** `sources.csv` registers 774 sources from 310 publishers. 584 sources are public and 190 internal, and none is without a license. 156 publishers have at least one public source. Two publishers are paused and never requested: MISO and the Virginia State Corporation Commission (`paused_sources.csv`).
- **The code that does it.** `warehouse/connectors/` holds 482 Python files, and `docs/methods/` holds 635 method notes.
- **Every column documented.** The codebook documents all 601 public tables in full: 10,752 columns (`docs/codebook/README.md`).
- **Provenance on every row: the census.**

| Column, on every row of a public table | Tables (of 601) | Share of public rows |
|---|---:|---:|
| `source` (publisher and report) | 601 | 100.0 percent |
| `source_url` (the document read) | 571 | 56.9 percent |
| `retrieved_at` (the read time) | 557 | 56.9 percent |
| `vintage` (when the source published it) | 214 | 18.3 percent |
| A license column | 3 | 0.1 percent |

  - The source, its address and the read time are on every row of 557 tables, 56.9 percent of the public rows. All four, vintage included, are on every row of 214 tables, 18.3 percent of the rows.
  - The license is kept per source in `sources.csv` and per table in `coverage.csv`, not per row. A derived table takes the most restrictive license of its inputs (`docs/datastandard.md`).
- **Every write kept.** An append-only archive keeps every row found new or changed (`warehouse/archive/README.md`).

### 1.3 What is missing

- **The read time and the address on the largest tables.** 44 public tables carry no `retrieved_at` column. They hold 73,378,083 rows, 43.1 percent of the public rows counted. The largest are EIA-930's hourly tables: `eia930_ba_supply_hourly`, `eia930_ba_demand_hourly`, `eia930_region_fuel_hourly`, `eia930_forecast_error_hourly` and `eia930_region_hourly`. Each file's header names its report and read time; the rows do not.
- **Vintage.** 312 public tables have a `vintage` column that is empty on every row, and 8 have it filled on some rows. The standard defers keeping a full revision history (`docs/datastandard.md`, "Revision history as a first-class concept").
- **The license on the row.** A row that leaves the ERW in a file carries no license column; a reader has to join it from the registry.
- **The gate does not hold the rule yet.** The validator requires `source` on a series row, but not `source_url`, `retrieved_at` or `vintage` (`warehouse/validate/erw_validate.py`).
- **Being current.** On 10 December 2026, 67 of the 158 public tables of daily or finer data were current to the week (`docs/positioning.md`, section 6.3).
- **Depth on the federal forms.** 55 public tables repeat work PUDL already does: EIA-860, 860M, 861 and 923, EIA-930's history, the Annual Energy Outlook and the Annual Technology Baseline (`docs/positioning.md`, section 3a.5; `docs/reviews/accelerator-2026-12-10/difference.csv`).

### 1.4 The next three steps

1. Put `source_url` and `retrieved_at` on every row of the 44 public tables without them, the EIA-930 hourly tables first. Then have the validator require both on every public table.
2. For each of the 312 public tables whose `vintage` is empty, either fill it from the date the source prints, or state in the table's `vintage_rule` (in `warehouse/metadata/variables/`) that the source publishes none.
3. Carry the license on every row as it leaves the ERW, taken from the registry by the writer, the package and the download, so that a row read alone still says what it may be used for.

## 2. Phase 2: the context layer

### 2.1 What it is

The context layer is one record of the warehouse that every reader takes from: the site's tools, the `erw` Python package and the AI. No number reaches a reader without the query that produced it, the table it was read from and that table's provenance.

### 2.2 What exists today

- **The package.** `erw` reads the warehouse's tables through three backends: local files, the Supabase live set and Redivis (`package/README.md`). It writes the citation (`erw.cite()`), warns when a table is held under a license, and checks a reader's own file against the standard without sending it anywhere. Its tests are 8 files with 76 test functions (`package/tests/`).
- **A briefing for AI assistants.** `package/llms.txt` lists the tables with their units, periods, licenses and method notes. `package/src/erw/data/codebook.json` carries the codebook inside the package.
- **The live set.** Supabase holds a small live set, read through row-level security (`warehouse/supabase/live_set.yaml`).
- **No number without its query, where it is held today.**
  - **The site.** Every number a page draws through `site/components/Num.tsx` carries the table and key it was read from. `site/scripts/check-values.mjs` queries each one again and fails on any difference.
  - **`/ask`.** It answers from four read-only tools (`list_tables`, `describe_table`, `query`, `compare`), with no free-form SQL. Every number in an answer must appear in a tool result. In its ERCOT profile every query result carries an id, and an answer that rests on a series names the results it rests on (`warehouse/chat/README.md`).
  - **The decision record.** It lists every table it read, with that table's publisher, license and read time (`docs/methods/decision_record.md`).
- **The release.** Redivis is the warehouse of record. Its released version, `v1.0`, holds one starter table; every other table is in the draft, which cannot be cited (`package/README.md`).
- **The tests.** `tests/` holds 1,818 test files with 13,220 test functions.
- **The tools.** `docs/platform-tools.md` lists 31 tools: 6 built, 19 partial, 2 not begun and 4 planned.

### 2.3 What is missing

- **One citable record.** The three backends can hold the same table at different dates, and the one version a figure could cite (`v1.0`) holds one table.
- **A door for an AI client other than the ERW's own.** The ERW has no public API (`docs/platform-tools.md`, tool 19) and no MCP server: none was found in the repository's code on the day. Its AI readers are its own: `/ask`, Research's planner and Thesis Builder, each in review or internal.
- **Readers.** Four pages are open to visitors, `/demos`, `/demos/battery`, `/demos/network` and `/demos/datacenter`; the other 87 addresses of `site/lib/release.ts` are in review.
- **The query beside the number, everywhere.** The check of `Num.tsx` tells the builder that a figure came from its query; it does not show the query to the reader. Only `/ask`, Research and the decision record put the tables in front of the reader.

### 2.4 The next three steps

1. Release a Redivis version that holds every public table, so that one version id stands behind every figure. Releasing is a human click after reading the difference (`CLAUDE.md`, non-negotiable 6).
2. Serve `/ask`'s four read-only tools to outside AI clients as a read-only MCP server. Each result would carry its id, table, source report, read time and license, so that a client's answer can be checked against it the way `/ask`'s answers are.
3. Show each figure's query to the reader on the tool pages: the table, the key and the read time that `Num.tsx` already holds, a click away.

## 3. Phase 3: the research agent

### 3.1 What it is

A person asks a decision in their own words, such as which site, which battery or which contract, and gets it answered in dollars and in tons of CO2. Every answer comes with the file that reproduces it from the warehouse's rows.

### 3.2 What exists today

- **The decision record (`/internal/decisions`).** It sets two options side by side for one question. For each it gives the dollars over a stated period, the tons of CO2 over the same period, B less A for both, and every table read (`docs/methods/decision_record.md`).
  - The battery tab records any comparison a reader sets.
  - Three worked records are built from real rows by `warehouse/derived/decision_records.py`, and no figure is typed by hand.
  - The tons are at the balancing authority's average rate each hour; where a record holds it, a second figure gives EPA AVERT's marginal rate.
- **Research by typed question (`/internal/research`).** A question in a person's own words goes to one of 37 question modules (`warehouse/analysis/research/q_*.py`).
  - Each answer writes its CSV, a Python file and a Stata do-file. The engine runs the Python file and compares every number with the card's (`docs/methods/research_typed_questions.md`).
  - A question about a grid whose data the ERW holds only under a license it lacks is refused, with the reason.
  - A written module answers with no model call.
- **Research's general path, for any other question.** A question no module takes goes to one planner, the site's Ask loop (`warehouse/analysis/research/general.py`; `docs/methods/research_typed_questions.md`, "The general path").
  - The planner chooses the tables and writes each read. Every read is then run again on the warehouse's own copy by other code, and the rows go into a CSV with a Python file and a Stata do-file.
  - The answer is shown only if the warehouse's copy gives every number of the sentence again and the Python file prints it again. Otherwise it is a refusal that says the answer could not be reproduced.
  - In the sixty test questions, written before the engine was run on any of them, 57 were asked. All 10 that the warehouse cannot answer were refused. Of the 47 others, 30 were answered and 17 refused.
  - On average a question costs USD 0.104 of model use, and the data machine stops asking once its daily cap is spent.
- **The cost-of-power tools.** These are what a datacenter pays, what a generator earns and what a battery earns, each ending in a figure a lender or buyer uses (`docs/positioning.md`, section 4.1). The battery's tons are computed by `docs/methods/battery_carbon.md`'s rule.
- **The finding cards.** Each card downloads its data, the Python that computed it and a Stata do-file (`docs/methods/automated_analysis_findings.md`).
- **The editor's standard.** Six tests a finding must pass before it is worth saying (`docs/methods/research_editor.md`).
- **Thesis Builder.** It maps a market niche for an investor in three agentic passes over the web and the warehouse's four tools (`docs/methods/thesis_builder.md`).

### 3.3 What is missing

- **Dollars and tons together, for any decision.** Only the decision record gives both, and only for the comparisons the battery tab records and its three worked records.
- **Reach.** The general path's planner reads only the live set. 17 of the 47 answerable test questions were refused, most of them because their tables are on Redivis and not in the live set. A figure the planner works out that no read returns, such as a sum or a share, cannot be shown. The Stata files are written and not run on the data machine.
- **Readers.** `/internal/research` and `/internal/decisions` open only in the internal view, behind its cookie.
- **The two halves joined.** The decision record gives dollars and tons, and Research gives the files that reproduce an answer. No answer has both yet.

### 3.4 The next three steps

1. Give each decision record the files Research already writes: the rows as CSV, a Python file that prints every figure, and a Stata do-file, checked by the same reprint test.
2. Let Research answer an "A or B" question with a decision record: a typed question about two sites, two batteries or two contracts, answered in dollars and tons.
3. Let the general path's planner read the warehouse's own copy of every public table, not only the live set, so that the refusals for tables held on Redivis alone end. The same reproduction check stays.

## 4. Where the neighbors sit on the three phases

| | Phase 1: harmonization | Phase 2: the context layer | Phase 3: the research agent |
|---|---|---|---|
| PUDL | Far ahead on the federal forms: cleaned, linked across years and agencies, tested every night, raw inputs archived [P1] | Ahead on access and citation: Parquet and DuckDB, a viewer, a DOI per stable release, a skill for AI coding agents [P2] | Not found: the data serve their users' own analysis [P1] |
| Grid Status | Ahead on the market's data: nine grid operators and the EIA, harmonized column names, timestamps and DST [G2] [G11] | Ahead on serving AI clients: a REST API and a hosted MCP server with read-only SQL over its catalog [G2] [G12] | Analysts' commentary and the user's own agent [G9] [G12]; a decision in dollars and tons was not found |
| The Stanford grid platform | Planned: generation, transmission, outages, emissions, prices, weather and demographics [S5] | Planned: "a near-real-time visualization and decision-support tool" [S5] | Planned: estimates of electricity not served, and assessments of investments [S5] |
| The ERW | 601 public tables, source on every row; read time on 57 percent of public rows, vintage on 18 percent | A package, a briefing for AI and `/ask` with a number check; one released table; no public API | A decision record in dollars and tons, and typed questions answered only when files reproduce them; internal only |

### 4.1 PUDL

- **Phase 1.** It is "a data processing pipeline created by Catalyst Cooperative that cleans, integrates, and standardizes some of the most widely used public energy datasets in the US" [P1].
  - Its cleaning includes "Standardization of units (e.g. dollars, not thousands of dollars)", of N/A values, and "of freeform names and IDs" [P1].
  - It runs "a growing collection of data validation test cases" "after every nightly build to avoid publishing data with known issues" [P1].
  - It archives its raw inputs as Frictionless Data Packages [P1].
  - Its data are published under "Creative Commons Attribution 4.0 International (CC-BY-4.0)" and its code under the MIT License [P15].
  - A column naming the source report on every row was not found on the pages read. PUDL's provenance is kept by release and by archived input.
  - On the forms it holds, it is far ahead of the ERW in depth and in linking (`docs/positioning.md`, section 3a.5).
- **Phase 2.**
  - "Parquet is PUDL’s primary output format", with a DuckDB database assembled from it [P2].
  - The PUDL Data Viewer gives "flexible search of table metadata, live data preview with filtering and sorting, and CSV export of up to 5 million rows" [P2].
  - Every stable release has a DOI on Zenodo [P2].
  - The PUDL agent skill teaches an AI coding agent to "discover which PUDL tables exist and what each table and column means", to "surface data-quality caveats and usage warnings recorded in the table metadata", and to load the Parquet outputs [P2].
  - It is ahead of the ERW on a citable release and on a context layer that an outside agent can use today.
- **Phase 3.** The pages read describe no answer to a decision.
  - "The data serve researchers, activists, journalists, and policy makers that might not have the technical expertise to access it in its raw form, the time to clean and prepare the data for bulk analysis, or the means to purchase it from existing commercial providers." [P1]
  - Its newest release, v2026.12.0 of 8 December 2026, says: "Due to reduced funding, 2027 will return to quarterly releases only." [P3]
- **The ERW beside it.** PUDL does phases 1 and 2 for the government's forms better than the ERW does, and the ERW should read PUDL there (section 1.3). The ERW's phase 3 can stand on PUDL's tables.

### 4.2 Grid Status

- **Phase 1.**
  - It provides "real-time and historical electricity-grid data" (prices, load, generation and fuel mix, forecasts, interconnection queues and "curated analytics") for nine grid operators and the EIA [G2].
  - Its open-source library gives "Minimally processed data fetched directly from ISO, EIA, and EPA sources". Its hosted service gives "Hosted data with consistent column names, timestamp formats, and DST handling" [G11].
  - Its catalog gives each dataset a source URL, a data frequency and a primary key, and marks "tricky data pitfalls or a note on data provenience or availability" [G8].
  - A source column on every row, and the license of the hosted data, were not found on the pages read.
  - On the market's own data (nodes, constraints, more grids, history) it is ahead of the ERW (`docs/positioning.md`, section 6.1). The ERW's price connectors read grid operators' reports through Grid Status's open-source library (`docs/positioning.md`, section 5.3).
- **Phase 2.**
  - It offers a REST API with an OpenAPI specification, where "Most endpoints require an API key" [G2].
  - Its hosted MCP server "lets AI assistants and coding agents search our datasets, query grid data, read Grid Status Insights, and more" [G12]. Its tools include `gridstatus_run_sql`, which "Runs a read-only SQL query across datasets, for aggregates, rankings, and joins" [G12].
  - "The agent acts as you, so it can only reach the data your plan includes." [G12]
  - Its documentation answers questions through "Natural-language RAG search over the documentation" [G2].
  - On serving AI clients it is well ahead of the ERW: it has a hosted MCP server, and the ERW has none.
- **Phase 3.**
  - Its Insights are written by people: "Each post is authored by our own Grid Status Markets team" [G9].
  - Its recipes give "Complete, copy-paste-ready examples for common energy market analysis tasks", among them a trading hub price analysis [G13].
  - For the user's own agent it describes a pattern close to "the file that reproduces it": "use MCP to explore datasets and draft a query, then ask the agent to turn it into a script that uses the API key and the Python client" [G12].
  - A decision answered in dollars and tons of CO2 was not found on the pages read.
- **The ERW beside it.** Grid Status leads on the market's data and on letting any AI client read it. The ERW's phase 3 differs in its subject: a project's dollars and tons, with the tables of the rules around it (queues, large-load tariffs, policy).

### 4.3 The Stanford grid platform

The Accelerator's page names it "An integrated platform for grid reliability, affordability, and sustainability" [S5]; no other name for it was found on the pages read. The page is written in the future tense.

- **Phase 1.** "The platform will serve as a near-real-time visualization and decision-support tool, integrating data on electricity generation, transmission, outages, emissions, prices, weather, and demographic characteristics across the United States." [S5] A standard, its sources by name, its provenance and its license were not found on the pages read.
- **Phase 2.** "By bringing these datasets together in a single interface, users will be able to explore how reliability, affordability, sustainability, and equity vary across regions and over time." [S5] An address, an API, a package or a reader for AI was not found.
- **Phase 3.** "Beyond visualization, the platform will generate new metrics and insights, including estimates of electricity not served during outages and assessments of investments that can improve reliability, reduce costs, lower emissions, and strengthen resilience." [S5]
  - Its stated aim reaches phase 3 for the public interest: investments judged on cost and on emissions, which is the ERW's dollars and tons seen from the public interest.
  - It names outages and equity, which the ERW does not measure (`docs/positioning.md`, section 3b.3).
  - "Over time, the project aims to expand globally and become a trusted resource for data-driven energy planning." [S5]
- **A second project of the same cohort.** It built the Stanford Data Commons, "an open-source platform that combines university data with Google’s Data Commons", which "allows users to query, visualize, and download datasets in real time" [S1].
- **The ERW beside it.** Its stated subjects overlap the ERW's tables, and its stated metrics go where the ERW does not. Neither reads the other today, and this repository records no conversation about it.

## 5. What this does not claim

- **Not a ranking.** The table of section 4 sets out where each project's own pages place it. It does not score them.
- **Not complete about the neighbors.** They have pages that were not read. A thing not found may exist.
- **Not a plan of another project.** Only what a page read today states is said here.
- **Not a promise.** The next steps are the steps the repository's own state points to. None is scheduled by this document.

## 6. Sources

Every page was read between 21:21 and 21:29 UTC on 11 December 2026, with each host's robots file first (raw.githubusercontent.com has none: section 8.2 of `docs/positioning.md`). "Copy" is the first twelve characters of the SHA-256 of the copy kept on the machine (in the folder runs/c895/pages, which git ignores: the copies are the publishers' text and are not republished here). Rows that share an ID with `docs/positioning.md`, section 8, are the same addresses read again.

| ID | Address | Read for | Copy |
|---|---|---|---|
| P0 | `https://docs.catalyst.coop/robots.txt` | Whether the host may be read: it disallows nothing | `8fa3036c68bf` |
| P1 | `https://docs.catalyst.coop/pudl/en/latest/index.html.md` | What PUDL is, its cleaning, its checks, its raw archives, whom it serves | `e7f69805a96d` |
| P2 | `https://docs.catalyst.coop/pudl/en/latest/data_access.html.md` | Formats, the viewer, Zenodo, the agent skill | `bea4f8afb5b9` |
| P3 | `https://docs.catalyst.coop/pudl/en/latest/release_notes.html.md` | The newest release and its note on 2027 | `fa77a5d934b1` |
| P9 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/future_data.html.md` | What it names as targets (unchanged since 10 December) | `a7ed61685593` |
| P15 | `https://docs.catalyst.coop/pudl/en/latest/citations_media/how_to_cite_pudl.html.md` | The license of the data and the code | `a9094329640c` |
| G1 | `https://www.gridstatus.io/robots.txt` | Whether the host may be read: it disallows nothing | `542aa08826bf` |
| G2 | `https://www.gridstatus.io/llms.txt` | Its own summary, the API, the MCP server, the documentation search | `637fad729cae` |
| G3 | `https://docs.gridstatus.io/robots.txt` | Whether the host may be read: it allows every path | `b4790d0e0dc9` |
| G4 | `https://docs.gridstatus.io/llms.txt` | The index of its documentation | `ae7af024b488` |
| G8 | `https://docs.gridstatus.io/data/data-catalog.md` | The catalog's annotations for each dataset | `3fa302a24688` |
| G9 | `https://docs.gridstatus.io/monitor/insights-feed.md` | Who writes the Insights | `15efa4f5e65f` |
| G11 | `https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md` | The open-source library against the hosted service | `53f659e4927a` |
| G12 | `https://docs.gridstatus.io/developers/ai-agents/mcp-server.md` | The hosted MCP server: what it does, its tools, its access | `9a0f61ae7da0` |
| G13 | `https://docs.gridstatus.io/developers/guides/recipes.md` | Its worked examples of analysis | `ccb533e2aceb` |
| S0 | `https://sustainability-accelerator.stanford.edu/robots.txt` | Whether the host may be read: it disallows nothing | `0f7f662636af` |
| S1 | `https://sustainability-accelerator.stanford.edu/project/data-commons-climate-energy-and-sustainability/` | The Stanford Data Commons, a second project of the same cohort | `61f49ae99f44` |
| S3 | `https://sustainability-accelerator.stanford.edu/sdss_project-sitemap.xml` | The list of the Accelerator's project pages: one grid platform page (unchanged since 10 December) | `d0a3a6dca2f1` |
| S5 | `https://sustainability-accelerator.stanford.edu/project/integrated-platform-grid-reliability-affordability-and-sustainability/` | The grid platform: its aim, its data, its users, its metrics | `b75f7fa5e2ea` |

The copies of P1, P2, P9, P15, G2 and S3 have the same hash as the copies of 10 December 2026 (`docs/positioning.md`, sections 8.5 and 3c): those pages did not change. The copy of S5 differs in hash, and its text quoted in `docs/positioning.md`, section 3b.1, is unchanged.
