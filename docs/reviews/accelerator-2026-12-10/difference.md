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

## 7. Two more neighbors: Electricity Maps and EIA's Hourly Electric Grid Monitor

Added in part D of chain 830 on 10 December 2026. The same count, by the same rules, beside two more public projects. Nothing above is changed. Every statement about either rests on its own public pages read today (section 7.5), and "not found" means not found on those pages. The count: `difference_more.csv`, one row a public table; `difference_more_totals.md`; both written and recounted by `build_difference_more.py` (`--check`) from the rules in `difference_more_rules.csv`, one row for each thing a page was read to say.

### 7.1 Three counts

1. **Of the ERW's 601 public tables, 35 are EIA-930 itself,** the data the Hourly Electric Grid Monitor publishes [H7]: 75,790,954 rows, 42.9 percent of the ERW's public rows. The ERW computes 26 more tables from them. The largest single source of the ERW's rows is a federal page anyone can already open.
2. **Electricity Maps' data page describes, for whole grids, the kind of data 54 of the 601 tables hold,** and in part 4 more [E3]: load, generation and storage by type, physical flows between zones, carbon intensity, the carbon-free share, and nodal prices in the Western US. 26 of the 35 EIA-930 tables are among them. Of the ERW's 127 tables about other countries, 15 are of a kind it describes; its page says "350+ zones".
3. **424 of the 601 tables were found beside none of the four** (PUDL, Grid Status, Electricity Maps, the Grid Monitor); of the 474 about the United States, 312. By kind: all 8 ancillary service tables, all 12 on large-load rules and tariffs, all 14 on policy, alerts and events, 13 of 17 on storage operations and revenue, 16 of 33 on wholesale prices and congestion. On interchange, none: 20 of the 21 are EIA-930 or computed from it, and the other is of a kind Electricity Maps describes.

### 7.2 What a reader can do

| A reader can | The ERW | Electricity Maps | EIA's Hourly Electric Grid Monitor |
|---|---|---|---|
| See a grid's demand and generation this hour | Built, in review: every tool page is in review (`site/lib/release.ts`) | Yes: a public map, "real-time and historical electricity data across the world", free [E6, E8] | Yes: demand "typically available one hour after the end of the operating hour" for the Lower 48 states, on dashboards that "can be customized, saved, and shared" [H7] |
| See the days ahead | **No:** the grid operators' own demand forecasts are held; no forecast of a price is among its tools (`docs/platform-tools.md`) | Yes: every signal forecast for 72 hours, refreshed hourly [E3, E7] | The balancing authorities' own day-ahead demand forecast [H7] |
| Get the carbon intensity of an hour | Built: hourly, from EIA's estimates, average rate (`docs/methods/emissions.md`) | Yes: per kWh, imports traced to their origin by a published, peer-reviewed method, with life-cycle factors [E2, E3] | Yes: EIA estimates hourly CO2 and calculates an intensity of generation and of load for each balancing authority [H7] |
| Get a marginal emission rate | **No:** the warehouse holds none (`docs/methods/battery_carbon.md`, on main since 10 December 2026, 11:40 UTC: its battery figures are at a grid's average rate and say so) | Not found on the pages read | Not found on the pages read |
| Get a wholesale price | Hub, zone and node prices and ancillary service prices for US grid operators (41 tables) | Day-ahead prices for Europe, Great Britain, Japan, South Korea and Türkiye; "Western US: nodal prices, real-time and historical (no forecast)" [E3] | Not found: the About page lists no price [H7] |
| Download the history | In the draft only: the released version holds one starter table (`package/README.md`) | By its Enterprise API; free for academic research under its Free Use license, with a reference in published research; up to five free Scope 2 datasets a year [E4, E6] | Yes, "free of charge": an API from 1 January 2019 (with a registered key, 5,000 rows a call), six-month CSV files, and bulk files to the start of the collection [H3, H4, H7] |
| Get what a battery earns, after tax | Built, in review, in the internal view: revenue, NPV and IRR for ERCOT and CAISO at the hub (`docs/methods/battery_after_tax.md`) | Forecasts "built for BESS dispatch" for 48 European bidding zones, with a published benchmark: 90.7 percent of day-ahead auction revenue captured relative to perfect foresight [E7]. A project's return after tax was not found | Not found |
| Trust the number | A validator every table passes, its gaps listed (`warehouse/metadata/run_status.csv`), and on the battery page 25 of its figures beside published ones, each with its gap (`docs/methods/battery_earns_algorithm.md`, "Cross-checks") | Outliers flagged, gaps estimated and labeled, corrections for up to three months, and an uptime promise of 99.9 percent [E3, E4] | "Preliminary data ... made available 'as-is'", with basic imputation [H7, H9] |

### 7.3 Where these two are ahead, plainly

- **The Grid Monitor is the source.** 35 of the ERW's tables are its data and 26 more are computed from it. It is free, official, an hour behind the grid, and its API and bulk files are open to every reader today, while every ERW tool page is in review. For "what is demand in PJM right now" a reader needs nothing the ERW adds.
- **EIA already publishes the consumed intensity.** The ERW's hourly carbon intensity restates EIA's own figure in kg per MWh and UTC (`docs/methods/emissions.md`); the estimate and the method are EIA's [H7].
- **Electricity Maps covers the world, the ERW the United States first:** "350+ zones", a public map, 5-minute data, and a forecast of every signal. The ERW has no forecast of a price.
- **Its carbon method is published and peer-reviewed** and traces imports to the plants that made them [E2]. The ERW uses EIA's average rates and says so.
- **It states its quality in numbers** (completeness, uptime, a three-month correction window) [E3, E4]. The ERW lists its gaps and promises none of the three.
- **It has a product for battery operators with a measured result** [E7]. The ERW's battery page is a model of a past year, in review.
- **On the marginal rate, a third neighbor is ahead of all three (added 10 December 2026, 12:11 UTC).** The row "Get a marginal emission rate" above reads "no" or "not found" in every column. WattTime's published study of a 75 MW, 300 MWh battery in California [W1] measures that battery with marginal and combined-margin emission rates: 7,981 t of CO2 avoided over 2024 on the combined-margin rate (its page 17), where the hourly average rate shows 1,387 t added (its page 22). It says of the average-rate framework that it "is not meant to measure the emissions impact of an intervention (like operating a BESS)" (its page 21). The ERW's new battery carbon figure is at the average rate, the only rate the warehouse holds, and its method note says marginal rates "are the measure a decision should rest on" (`docs/methods/battery_carbon.md`). For what a battery does to emissions, WattTime's measure is the better one and the ERW does not have it.

### 7.4 What the count says the ERW adds beside these two

- **Prices joined to the hours.** The Grid Monitor's About page lists no price. Electricity Maps' prices are Europe's and others', with nodal prices in the Western US. The ERW holds hub, zone, node and ancillary service prices for US grid operators beside the EIA-930 hours, in one shape, and that join is what turns an hour's megawatts into a project's dollars and tons (the battery page).
- **What a developer decides on, beyond operations:** queues and waits (15 tables), large-load rules and tariffs (12), policy and alerts (14), projects and places (39). None was found on either's pages; that is no fault of theirs, since neither says it is for that.
- **One clock.** The Grid Monitor publishes each balancing authority in a local time zone the authority chose, hour ending, and names six that report in a zone "users might not expect" [H7]. The ERW's tables are UTC.
- **What it does not add:** anything on demand, generation by source or interchange for the Lower 48 that the Grid Monitor does not already give, sooner and with more authority.

One sentence for a reviewer: the ERW is not a better grid monitor and does not try to be one; it is the monitor's hours joined to prices, queues and rules, so that a question about a project can be answered with a figure.

### 7.5 Pages read on 10 December 2026 for this section

Fetched between 09:01 and 09:22 UTC, 22 requests in all, each host's robots file first. "Copy" as in section 6.1.

| ID | Address | Read for | Copy |
|---|---|---|---|
| E0, E0b | `https://www.electricitymaps.com/robots.txt`, `https://app.electricitymaps.com/robots.txt` | Whether the hosts may be read: the first allows every path; the second disallows `/auth` and `/locales`, neither asked | `9c9c3b7eb6e1`, `c09aeee17e31` |
| E1 | `https://www.electricitymaps.com/` | What it says it is, and for whom | `04bb63daa352` |
| E1s | `https://www.electricitymaps.com/sitemap.xml` | Which pages exist | `b4e8154bbf71` |
| E2 | `https://www.electricitymaps.com/data/methodology` | Sources, flow tracing, emission factors, estimation and its labels | `fdfde26cf827` |
| E3 | `https://www.electricitymaps.com/data` | The signals, where each is available, history, granularity, corrections | `ceb944fad5e5` |
| E4 | `https://www.electricitymaps.com/platform/api` | The API's routes and its stated completeness and uptime | `d4ed9927979d` |
| E5 | `https://raw.githubusercontent.com/electricitymaps/electricitymaps-contrib/master/README.md` | Its open repository of parsers and its license (GNU AGPLv3, by the README's badge) | `ef2c2b70237c` |
| E6 | `https://www.electricitymaps.com/free` | What is free: the map, Home Assistant, academic research, Scope 2 datasets | `a47b0113d09e` |
| E7 | `https://www.electricitymaps.com/solutions/grid-assets-battery-storage` | Its product for battery operators and its benchmark | `e77300345f6e` |
| E8 | `https://www.electricitymaps.com/platform/map` | The public map | `463e8dc10702` |
| H0 | `https://www.eia.gov/robots.txt` | Whether the host may be read: `/electricity/` and `/opendata/` are not among the paths it disallows | `0e3264650ea9` |
| H1, H2 | `https://www.eia.gov/electricity/gridmonitor/about`, `https://www.eia.gov/electricity/gridmonitor/dashboard/electric_overview/US48/US48` | The Monitor's page: one script-drawn page at both addresses, no text of its own | `4b4081eeda54` |
| H3 | `https://www.eia.gov/opendata/` | The open data page: the API route for hourly balancing authority data, the bulk files | `a3103bddc4d0` |
| H4 | `https://www.eia.gov/opendata/documentation.php` | The API's documentation: 5,000 rows a call | `0668d156e444` |
| H6 | `https://www.eia.gov/electricity/gridmonitor/main-KDG32MDZ.js` | The page's script, read only to learn where its About text is kept and what its dashboard panels are named | `5118299a11da` |
| H7 | `https://www.eia.gov/electricity/930-content/about.html` | "About the EIA-930 data": the data elements, their timing, the emissions method, the downloads | `3f99228141fd` |
| H9 | `https://www.eia.gov/electricity/930-content/notes-sources/all-visuals.html` | The source line and disclaimer under every chart | `1065016a6a73` |
| W0 | `https://watttime.org/robots.txt` | Whether the host may be read: it disallows nothing | not kept: read through a fetch tool that saves text pages nowhere |
| W1 | `https://watttime.org/wp-content/uploads/2025/11/WattTime-Analysis-MeasuringTheCarbonImpactOfBatteryEnergyStorageSystems-202511-vFinal.pdf` | WattTime, "Measuring the Carbon Impact of Battery Energy Storage Systems", November 2025, 31 pages: its battery "BESS 3" (page 9), the baseline run's energy and avoided CO2 (page 17), the sentence on the attributional framework (page 21), the summary table (page 22). The address is the one window 1's method note cites | `8dac8cd8cf42` |

W1 was fetched at 12:07 UTC on 10 December 2026 and W0 between 12:09 and 12:11, two requests, and not in the order this section otherwise kept: the PDF first, its host's robots file after. The PDF was read as text and nothing in it was run.

### 7.6 What could not be read, and what is therefore not said

| What | Why | So this document does not say |
|---|---|---|
| `https://docs.electricitymaps.com/` (its API documentation) | Its robots file answered 403 with a challenge page to a plain request; not pushed through | Which zones, fields or limits its API has beyond what [E4] says |
| Electricity Maps' list of zones (`app.electricitymaps.com/coverage`) | Drawn by script; not requested | Whether a given US balancing authority, or any ERW table's exact region, is a zone there. The column `electricity_maps` is therefore by kind of data, not by region |
| Its pricing, terms of service and customers | Not requested | None of them is stated, beyond the free uses its own page lists [E6] |
| The Grid Monitor's dashboards themselves | Drawn by script from EIA's API; only the About text and the panel names were read | What any chart showed today |
| Two requests that returned no page of use: a notes address that EIA redirected to its electricity front page, and one mistyped address | Kept in the log on the laptop, cited nowhere | Nothing rests on either |

## 8. How recent the ERW's own tables are, counted (added 10 December 2026, 14:32 UTC)

The ERW calls itself a live record (`CLAUDE.md`, "What the ERW is"). This section counts what that word is true of, from the ERW's own register, `warehouse/metadata/coverage.csv` as committed on main at 07:14 UTC on 10 December 2026. The rule, so that anyone can redo it: a table holds daily or finer data when the first interval the register gives for it is a day or shorter; its age is the whole days from its newest observation (`ts_max`) to 10 December 2026.

### 8.1 Three counts

1. **Of the ERW's 601 public tables, 158 hold daily or finer data.** The others are monthly or annual series, events and entities, where "live" is not the question.
2. **Of those 158, 67 have a newest observation no older than 7 days** (42 no older than 2 days; 14 of them are tables of forecasts, whose newest hour is ahead). **59 end 8 to 330 days ago** (44 read from a source, 15 computed from other tables). **32 end more than 330 days ago:** closed years, past events and histories, not sorted one by one.
3. **Of the 59, 18 end on 21 to 23 October 2026:** sources read in the days around 22 October and not since. Among them EIA's daily nuclear outages (the US total and the by-facility table), two Bureau of Reclamation reservoir tables, USGS streamflow, Bonneville's hourly balance, the Ontario and Alberta operators' hourly tables, and tables for Great Britain, Brazil and several European countries.

### 8.2 Where the neighbors are ahead, plainly

On being current, each neighbor with a live product is ahead of most of the ERW's tables. Electricity Maps forecasts every signal 72 hours ahead and refreshes the forecast hourly [E3, E7]. Grid Status has live pages by grid operator [G4]. EIA's Hourly Electric Grid Monitor is hourly operating data from the balancing authorities [H7]. Beside them the ERW is current to the week on 67 of its 158 tables of daily or finer data, and to two days on 42.

### 8.3 What the count says

- "Live" is true of 67 tables and is not true of 91. A sentence that rests on the count: of the ERW's 158 public tables of daily or finer data, 67 are current to the week; the rest are histories, closed years, or sources not read again.
- The ERW has counted this itself before and acted on it: session 218 found 33 public tables behind their cadence, and session 247 put them on the data machine's daily run (`warehouse/run_data_machine_tables.sh`, whose header says so). The 18 tables of 21 to 23 October are the plainest case still open: breadth without upkeep. The register gives each table's newest day; it has no column that says whether a table is kept up.
- The register's own read day is behind the rows for two price histories (`ercot_all_hub_prices_history`: stamp 26 September 2026, newest observation 6 December 2026; `iso_hub_prices_history`: 30 November and 11 December). That is row FW31 in `docs/state/landing_request_window1.md`; the nuclear tables are row FW32.

### 8.4 What this section does not say

- It does not say which of the 67 a tool of the platform reads: that was not counted.
- It does not say how late any neighbor's data is on a given day: no dashboard or feed of theirs was read for lateness, only the pages of sections 6.1 and 7.5.
- Age is counted from the newest observation, not from the register's read day, because for the two tables of 8.3 the read day is older than the rows.
- The register is the one committed at 07:14 UTC; a table the data machine read later in the day is counted as it stood then.
