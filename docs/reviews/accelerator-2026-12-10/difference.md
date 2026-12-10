# The difference, counted: the ERW beside PUDL, the Stanford grid platform, Grid Status and CommonGrid

Energy Research Warehouse (ERW). Chain 830, session 15400. Pages read and counts made on 10 December 2026 (UTC). The count is `difference.csv`, one row a public table; `build_difference.py` writes it and `--check` recounts it; every total below is in `difference_totals.md`.

**How to read it.** "Not listed" and "not found" mean not found on the pages read tonight (section 6). Each statement about another project carries a marker to its own page. The other projects are neighbors: PUDL is where the ERW should read the federal forms, and the ERW already reads one table from it. The ERW is connected with none of them and endorsed by none.

## 1. Three counts

1. **Where the ERW's tables come from.** Of the ERW's 601 public tables (176.5 million rows), PUDL's pages list the source of 67 and part of 23 more, name 5 as wanted or not yet integrated, and do not list 506 (84 percent of tables, 52 percent of rows). For tables about the United States alone: 379 of 474 not listed.
2. **Found on neither PUDL's nor Grid Status's pages:** 464 of 601 tables; for the United States alone, 340 of 474. By kind, neither's pages list any of the 12 large-load rule and tariff tables, the 14 policy, alert and event tables, or the 11 tables behind the ERW's revenue and cost models.
3. **The reverse.** 55 ERW tables, with 58.7 million rows (33 percent of the ERW's public rows), repeat federal forms PUDL already holds, cleaned, linked across years and with more of them (column `erw_should_read_pudl`). Of the 23 sources PUDL lists [P1], the ERW publishes nothing from 12 (section 3).

## 2. What a reader can do

A cell is filled from a page read tonight or from this repository. "Not found" is not "cannot".

| A reader can | The ERW | PUDL | The Stanford platform | Grid Status | CommonGrid |
|---|---|---|---|---|---|
| See the grid now | Built: the newest price every 15 minutes, interchange every hour (`CLAUDE.md`, "The stack"). **Not yet for a visitor:** every tool page is in review (`site/lib/release.ts`) | Not its purpose: a nightly build and versioned releases of what the forms say [P2] | Planned: "a near-real-time visualization and decision-support tool" [S5]. No address is on its page | Yes, and ahead: live pages by grid operator, a nodal price map of "75,000+" points [G4] | A registry of what exists (utilities, plants, lines, nodes), not of what is happening now [T6] |
| Download a harmonized table | Partly: the released Redivis version (v1.0) "holds one starter table"; every other table is in the draft, which only the dataset's editors read (`package/README.md`) | Yes, and ahead: Parquet, DuckDB and SQLite, free in cloud storage; a viewer with CSV export [P2] | Not found on its page | Yes: an API with a key, CSV export, Snowflake [G2] [G4] | Yes: an API without a key, weekly database dumps [T6] |
| Cite a versioned release | **Not yet, but for one table:** the dataset has a DOI and its released version v1.0 holds one starter table, EIA-930 hourly demand for 2019 to 2025 (`package/README.md`, `exports/redivis-starter/README.md`). The rest of the warehouse is in no released version. (`docs/platform-tools.md`, tool 19, still reads "No Redivis version released yet": it is behind) | Yes, and ahead: each stable release has a DOI on Zenodo; "Nightly builds are not archived and can't be cited" [P2] | Not found | Not found | A record's revision: "Researchers can cite a specific revision" [T6] |
| Ask a question and get a cited figure | Built, in review: `/ask` answers from the tables, and every number in an answer must appear in a tool result (`ARCHITECTURE.md`, section 1) | For a reader's own coding agent: a skill that finds tables, column meanings and caveats [P2] | Not found | A hosted MCP server for AI clients, launched 23 November 2026; "Ask the docs" searches its documentation [G2] [G4] | Full-text search of records [T6] |
| Get a project's revenue after tax at a node | Partly: a battery's revenue after tax at a grid's hub, for ERCOT and CAISO, in the internal view (`docs/methods/battery_after_tax.md`). At a node the page gives prices, not income (`docs/methods/battery_earns_algorithm.md`, section 11) | Not found | Planned in other words: "assessments of investments that can improve reliability, reduce costs, lower emissions" [S5] | Prices and spreads at a node, ahead of the ERW [G4]. A project's revenue after tax was not found | Not found |
| Compare two sites | Built, in review: scenarios A and B side by side, and two ERCOT settlement points side by side (`docs/methods/datacenter_cost.md`; `docs/methods/battery_earns_algorithm.md`, section 11) | Not found | Planned: how its measures "vary across regions and over time" [S5] | A basis comparison between nodes, by a changelog entry of 21 November 2025 [G4] | A lookup of which utility serves a coordinate [T6] |
| Get a finding with a file that reproduces it | Built, in review: each finding card downloads its data, its Python and a Stata do-file (`docs/methods/automated_analysis_findings.md`) | Example notebooks on its data [P1] | Not found | Not found | Not found |
| Get a market report | **Not yet:** Thesis Builder has no report that clears its bar as of tonight (this chain's file, part A step 4) | Not found | Not found | Yes, written by people: an Insights Feed of analyst commentary [G4] | Not found |

## 3. Where the neighbors are ahead, plainly

- **PUDL** has what the ERW lacks most: a release of everything it holds that a paper can cite (the ERW's released version holds one starter table). It also holds the federal forms far deeper than the ERW: EIA-860 and 861 from 2001 to 2025 [P5] [P16], EIA-923 from 2001 [P17], EPA's hourly emissions by unit from 1995 [P12], FERC Form 1, and FERC's Electric Quarterly Reports, "close to 100 GB" [P2]. Its checks run after every nightly build [P1]. It names ten organizations that use it and its funders [P1]. Its data is under CC-BY-4.0 and its code under the MIT license [P15].
- **Of PUDL's 23 listed sources, the ERW publishes nothing from 12:** Census DP1, EIA-176, EPA's CAMD to EIA crosswalk, EPA CEMS, EPA MATS, FERC Form 1, FERC EQR, the GridPath toolkit data, PHMSA's gas report, RUS Forms 7 and 12, and the Vibrant Clean Energy dataset [P1]. (The ERW holds eight tables from the EQR; all are internal, so no reader has them. `warehouse/metadata/coverage.csv`.)
- **Where the ERW repeats PUDL, it holds less.** The ERW's EIA-860 tables are a snapshot and its monthly EIA-923 is 2025 alone (`warehouse/metadata/coverage.csv`). For these 55 tables the ERW should read PUDL, as `ferc714_planning_area_forecasts` already does.
- **Grid Status** is ahead on the market's detail and speed: nine grid operators with PJM and MISO, prices at the node, constraints and outages, an API and now an MCP server [G2] [G4]. The ERW's price connectors are built on its open-source library (`docs/positioning.md`, section 5.3).
- **CommonGrid** is ahead as a registry: every record editable, attributed and reversible, an open license (ODbL 1.0), an API that needs no key, and rates, programs and substations the ERW does not hold [T6].
- **The Stanford platform** names things the ERW does not have: outages with "estimates of electricity not served", and "demographic characteristics" for equity [S5]. Its page states a plan; what is built was not found on the pages read.

## 4. What the count says the ERW adds

Rows of `difference.csv` by `kind` (`difference_totals.md`, section 4):

| Kind | ERW tables | PUDL holds or holds in part | Grid Status describes |
|---|---:|---:|---:|
| Wholesale prices and congestion | 33 | 0 | 17 |
| Ancillary services | 8 | 0 | 0 |
| Queues and waits | 15 | 0 | 6 |
| Large-load rules and tariffs | 12 | 0 | 0 |
| Emissions | 19 | 0 (2 named as not yet integrated) | 2 |
| Storage operations and revenue | 17 | 1 | 4 |
| Capital and deals | 18 | 4 | 0 |
| Policy, alerts and events | 14 | 0 | 0 |
| Fuels (gas, oil, coal, uranium) | 99 | 5 | 0 |
| Federal forms | 38 | 35 | 0 |

- One clear case: EIA's hourly CO2 estimates. PUDL's page says these spreadsheet data "have not (yet) been integrated into PUDL" [P4]; the ERW holds them from July 2018 (`eia930_all_emissions`, 4.4 million rows) and computes `carbon_intensity_hourly` from them.
- **A limit on the Grid Status column.** Its catalog is drawn by script and could not be read (section 6.2). The column rests on its summary and its documentation's index. Ancillary service prices in particular may well be in its catalog: "0" here means not found on those two pages.
- **A limit on the PUDL column.** EIA's state series of gas, coal and petroleum are counted "not listed"; some are compiled by EIA from forms PUDL holds company by company (EIA-176). The count gives PUDL no credit for those.

## 5. Five sentences, each resting on a count

1. "PUDL is the open record of the federal forms, and where we repeat it we should read it: that is 55 of our tables and a third of our rows." (`erw_should_read_pudl` = yes: 55 tables, 58,748,274 rows.)
2. "Four of five of our public tables, 506 of 601, come from sources PUDL's pages do not list; they are the market and the rules around it, not the forms." (`pudl` = not listed: 506.)
3. "None of our 33 price and congestion tables, 8 ancillary service tables or 15 queue tables comes from a source PUDL lists; Grid Status covers much of that ground, faster and at the node." (`kind`, with `pudl` and `gridstatus`.)
4. "On neither's pages did we find what a large load is asked to sign: 12 tables of large-load rules and tariffs, read filing by filing." (`kind` = large-load rules and tariffs: 12 tables, 0 and 0.)
5. "The tables are there to end in a decision: 11 tables behind what a battery or a generator earns and what a datacenter pays, with no counterpart found on either's pages. What we do not have yet is PUDL's strength: a released version of the whole warehouse that anyone can cite; one starter table is released." (`kind` = ERW models and boards: 11; section 2, row 3.)

## 6. Sources

### 6.1 Pages read on 10 December 2026

Fetched between 08:31 and 08:35 UTC, 47 requests in all. "Copy" is the first twelve characters of the SHA-256 of the copy kept during the session (in `runs/c830/pages/`, which git ignores: the copies are the publishers' text and are not republished here).

| ID | Address | Read for | Copy |
|---|---|---|---|
| P0 | `https://docs.catalyst.coop/robots.txt` | Whether the host may be read: it states content-signal terms, sets no signal and disallows nothing | `8fa3036c68bf` |
| P1 | `https://docs.catalyst.coop/pudl/en/latest/index.html.md` | What PUDL is, its 23 sources, its checks, who uses and funds it | `e7f69805a96d` |
| P2 | `https://docs.catalyst.coop/pudl/en/latest/data_access.html.md` | Formats, versions, the viewer, the agent skill, Zenodo, the EQR | `bea4f8afb5b9` |
| P3 | `https://docs.catalyst.coop/pudl/en/latest/release_notes.html.md` | The newest release: v2026.12.0 of 8 December 2026, "a regular monthly PUDL data release"; "Due to reduced funding, 2027 will return to quarterly releases only." | `e2b8ce8fed91` |
| P4 | `.../data_sources/eia930.html.md` | EIA-930: its tables, its years, the CO2 data not yet integrated | `0880e2549797` |
| P5 | `.../data_sources/eia860.html.md` | EIA-860 and 860M | `1acc613ecb3a` |
| P9 | `.../data_sources/future_data.html.md` | The datasets PUDL names as targets: transmission and distribution systems, EIA water, MSHA, clean energy standards | `a7ed61685593` |
| P10 | `.../LICENSE.html.md` | The MIT license | `ffbdcad6661b` |
| P11 | `.../data.html.md` | The list of its data pages | `5def08078014` |
| P12 | `.../data_sources/epacems.html.md` | EPA CEMS: 1995 to the third quarter of 2026 | `74830b5cf6a8` |
| P14 | `.../data_sources/other_data.html.md` | FERC Forms 2, 6 and 60 | `df8e78df8920` |
| P15 | `.../citations_media/how_to_cite_pudl.html.md` | How to cite; CC-BY-4.0 for data | `a9094329640c` |
| P16 | `.../data_sources/eia861.html.md` | EIA-861 | `c0eac502177f` |
| P17 | `.../data_sources/eia923.html.md` | EIA-923 | `f0b4bf732533` |
| P18 | `.../data_sources/eiaapi.html.md` | The bulk API: "only a few specific data series related to fuel receipts and costs" | `521644bf0e1b` |
| P19 | `.../data_sources/eiaaeo.html.md` | The Annual Energy Outlook: "a small subset" | `f3ce4cbd2e4b` |
| P20 | `.../data_sources/sec10k.html.md` | SEC Form 10-K | `c7e7e604f6af` |
| P21 | `.../data_sources/nrelatb.html.md` | The Annual Technology Baseline | `89a0ef76ee1a` |
| P22 | `.../data_sources/ferc714.html.md` | FERC-714 | `25e5b366e210` |
| P23 | `.../data_sources/censuspep.html.md` | The Census population estimates program | `aef2d974b27f` |
| S0 | `https://sustainability-accelerator.stanford.edu/robots.txt` | Whether the host may be read: disallows nothing | `0f7f662636af` |
| S1 | `https://sustainability-accelerator.stanford.edu/project/data-commons-climate-energy-and-sustainability/` | A second project of the same cohort: the Stanford Data Commons | `62fef6eb81f8` |
| S3 | `https://sustainability-accelerator.stanford.edu/sdss_project-sitemap.xml` | The list of the Accelerator's project pages | `d0a3a6dca2f1` |
| S5 | `https://sustainability-accelerator.stanford.edu/project/integrated-platform-grid-reliability-affordability-and-sustainability/` | The grid platform: what it will gather, for whom, what a user will do | `3ae02c37125f` |
| G1, G3 | `https://www.gridstatus.io/robots.txt`, `https://docs.gridstatus.io/robots.txt` | Whether the hosts may be read: both allow every path | `542aa08826bf`, `b4790d0e0dc9` |
| G2 | `https://www.gridstatus.io/llms.txt` | Its own summary: data, grid operators, the API, the MCP server | `637fad729cae` |
| G4 | `https://docs.gridstatus.io/llms.txt` | The index of its documentation and changelog | `542ff5fec252` |
| T5 | `https://commongrid.info/robots.txt` | Whether the host may be read: disallows `/api/`, `/tiles/` and `/monitoring` only; none was asked | `e7e8db7156f4` |
| T6 | `https://commongrid.info/` | What CommonGrid holds, how an edit is made, its license and API | `5d4eec297e95` |

The P addresses shortened with `...` begin `https://docs.catalyst.coop/pudl/en/latest`.

### 6.2 What could not be read, and what is therefore not said

| Address | What happened | Not said here |
|---|---|---|
| `https://www.gridstatus.io/datasets` | The page's shell with no catalog text: it is drawn by script. Its sitemap lists nodes and queue projects, not datasets | Which datasets Grid Status holds, one by one. Its column in the count is by kind of data |
| The Stanford platform's own site | No address is on its project page [S5] | What is built today, its data sources (the page names none: whether it draws on PUDL was not found), and its dates |
| `https://commongrid.org/` | No such host. The address `commongrid.info` was found through a news article | Nothing |
| PUDL's data dictionary (3.6 MB) | Fetched and not read table by table | How many tables PUDL publishes, and whether a given EIA-861M or EIA-930 daily table exists there |
| Pricing, terms of use, customers and funding of Grid Status and of the company behind CommonGrid | Not requested | None of them is stated |

### 6.3 Repository files cited

`warehouse/metadata/coverage.csv` (every count), `site/lib/release.ts`, `CLAUDE.md`, `ARCHITECTURE.md`, `package/README.md`, `exports/redivis-starter/README.md`, `docs/platform-tools.md`, `docs/positioning.md`, `docs/methods/battery_after_tax.md`, `docs/methods/battery_earns_algorithm.md`, `docs/methods/datacenter_cost.md`, `docs/methods/automated_analysis_findings.md`, `queue/done/830-night-10-december-portable-difference-friday-walk.md`.
