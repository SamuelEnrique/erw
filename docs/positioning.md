# Positioning: the ERW beside Grid Status and Electricity Maps

Energy Research Warehouse (ERW), session 189. Written and read on 11 October 2026 (2026-10-11).

Sections 3a and 3b, on PUDL and the Stanford grid platform, were added on 10 December 2026 (chain 830, session 15400) from pages read that day (section 8.5). The other sections stand as read on 11 October 2026 and were not read again; where the repository has moved since, section 3c says so.

Section 1a, which sets the whole document on Samuel's three phases, and section 3e, what PUDL's, Grid Status's and the Stanford platform's pages said on 11 December 2026, were added that day (chain 895, session 17900) from pages read then (section 8.7). The longer reading, with every count of the ERW recounted, is `docs/architecture/three-phases.md`. No earlier statement was removed. Where a later reading changes an earlier one, the earlier stands with its date and the later is beside it.

## 1. What this document is

- A comparison of the ERW with two companies that publish electricity data: Grid Status and Electricity Maps.
- It says what each does, what the ERW does that was not found on their pages, where the ERW overlaps them on purpose, and where they are ahead.
- **The standard of evidence.**
  - Every statement about either company carries a marker such as [G4] or [E3]. The marker is a row of section 8: a page read on 11 October 2026, or a file.
  - Words in quotation marks are the page's own words, with link markup removed. Beside a repository pointer, quotation marks hold a section's name or the repository's own words.
  - A statement that could not be sourced from a page read that day is left out. Section 8.2 lists the pages that could not be read and what is therefore not said.
  - Every statement about the ERW carries a pointer into this repository: a page address, a document, a table or a script.
- **How to read "does not".** It means that the thing was not found on the pages read. Section 8 lists those pages. The companies have more pages than were read: the ceiling was 30 requests.
- **This is a dated reading.** Both companies change their products often. Before quoting this document, read the page again and change the date.
- The ERW has no connection with either company and is endorsed by neither.

## 1a. The three phases (added 11 December 2026)

Samuel's framework for the ERW has three phases, and this document now reads every neighbor on them.

- **Phase 1, harmonization.** Every source is cleaned into one standard, with source, read time, vintage and license on every row.
- **Phase 2, the context layer.** One record that the tools, the Python package and the AI all read, and no number without its query.
- **Phase 3, the research agent.** A decision answered in dollars and tons, with the file that reproduces it.

### 1a.1 Where each sits

Each cell rests on the markers of the section named in its row. A marker's date is its row's date in section 8. "Not found" means not found on the pages read.

| | Phase 1: harmonization | Phase 2: the context layer | Phase 3: the research agent | Read on |
|---|---|---|---|---|
| Grid Status (sections 2, 3e) | The market's data for nine grid operators and the EIA; hosted data "with consistent column names, timestamp formats, and DST handling" [G2] [G11]; a source URL and primary key for each dataset [G8] | A REST API, Snowflake delivery, and since 23 November 2026 (section 3c) a hosted MCP server through which an AI client can search its datasets, query them and run read-only SQL [G2] [G10] [G12] | Commentary by its Markets team and advisory calls [G9]; a decision in dollars and tons was not found | 11 October and 11 December 2026 |
| Electricity Maps (section 3) | Open parsers that "collect and standardize electricity data" [E7]; gaps filled by estimates [E4] | An API with five kinds of endpoint and a datasets portal [E2] [E6] | Its own forecasts for power markets [E2]; a decision in dollars and tons was not found | 11 October 2026 (section 3c: 10 December, for the count only) |
| PUDL (sections 3a, 3e) | The government's forms cleaned, linked across years and agencies, tested after every nightly build, raw inputs archived [P1] | Parquet and DuckDB, a data viewer, a DOI for each stable release, and an agent skill for AI coding agents [P2] | Not found: the data serve their users' own analysis [P1] | 10 and 11 December 2026 |
| The Stanford grid platform (sections 3b, 3e) | Planned: generation, transmission, outages, emissions, prices, weather and demographics [S5] | Planned: "a near-real-time visualization and decision-support tool" [S5] | Planned: estimates of electricity not served and assessments of investments [S5] | 10 and 11 December 2026 |
| EIA's Hourly Electric Grid Monitor (section 3d) | The source itself, "preliminary data" made available "as-is" [H9] | Dashboards, an API and bulk files, free [H3] [H7] | Not its subject [H7] | 10 December 2026 |
| The ERW (sections 4 to 6) | 601 public tables. `source` is on every row of all of them; the address and read time on every row of 557 (56.9 percent of public rows); the vintage on every row of 214 (18.3 percent). The license is kept per source and per table, not per row | A Python package with three backends, a briefing for AI assistants, `/ask` with a check that every number came from a query, and every number a page draws through its number component carrying the table and key it was read from. One table is in a released version. No public API and no MCP server | A decision record in dollars and tons, and typed questions answered only when the CSV, Python and Stata files reproduce them. Internal only | 11 December 2026, `docs/architecture/three-phases.md` |

### 1a.2 Where this document's sections fall

| Phase | Sections |
|---|---|
| 1, harmonization | 3a (PUDL), 3d (the federal source), 4.3 (the whole system in one warehouse), 4.4 (provenance by design), 5 (the overlap on purpose, and the one dependency), 6.3 (being current) |
| 2, the context layer | 4.4 (a citable, versioned record), 4.5 (questions answered from the tables), 6.1 and 6.2 (the API, the service, freshness) |
| 3, the research agent | 3b (the Stanford platform's planned metrics), 4.1 (the cost-of-power tools), 4.2 (the finding cards) |

### 1a.3 What follows

- **Phase 1.** PUDL is ahead on the federal forms, and Grid Status and EIA are ahead on the market's data and on being current. The ERW's own count shows what it lacks: the read time is missing on 43.1 percent of public rows and the vintage on most (`docs/architecture/three-phases.md`, section 1.3).
- **Phase 2.** Grid Status (a hosted MCP server) and PUDL (an agent skill and versions with DOIs) let an outside AI read their data today. The ERW's context layer is real but internal. A check of every number against the query it came from was not found on the other projects' pages read.
- **Phase 3.** None of the pages read describes a decision answered in dollars and tons with a file that reproduces it. The Stanford platform's page plans the nearest thing: investments assessed on cost and on emissions. The ERW's phase 3 exists today and is internal only.

## 2. Grid Status

### 2.1 What it does

- It describes itself in one line: "Monitor, analyze, and export power-market data across North American grid operators." [G2]
- Its stated mission: "Our mission is to provide accessible, actionable energy data to accelerate the energy transition." [G5]
- **Data.** Real-time and historical electricity data: locational marginal prices, load, generation and fuel mix, forecasts and interconnection queues, for nine grid operators (CAISO, ERCOT, MISO, PJM, NYISO, ISO-NE, SPP, IESO, AESO) and the EIA. [G2]
- **Two things carry the name.**

| | The open-source library `gridstatus` | The hosted Grid Status service |
|---|---|---|
| What it is | A Python library that fetches data "directly from North American independent system operators (ISOs), regional transmission organizations (RTOs), and the U.S. EIA" [G11] | A REST API, a Python client (`gridstatusio`) and a web application [G2] [G4] |
| The data | "Minimally processed data fetched directly from ISO and EIA sources" [G11] | "Hosted data with consistent column names, timestamp formats, and DST handling" [G11] |
| History | "Historical availability depends on each source's retention policy" [G11] | "Historical data queryable immediately" [G11] |
| Access | No account; most datasets need no key [G11] | "Grid Status API key with free and paid plans" [G11] |
| License | The three-clause BSD text, "Copyright 2022 James Max Kanter" [L1] | Not read (section 8.2) |

### 2.2 Its products, as its documentation lists them

| Group | Product | The documentation's description |
|---|---|---|
| Monitor | Grid Status Live | A view of wholesale energy markets by grid operator [G4] |
| Monitor | Insights Feed | "A live feed of analyst commentary" [G4]. "Each post is authored by our own Grid Status Markets team" [G9] |
| Monitor | Map, Interconnection Queue, ERCOT 4CP Monitor, Alerts, EIA Browser, Record Tracker, Trends | Maps of markets and grid infrastructure; project pipelines in the queues; coincident peak monitoring in ERCOT; notifications; EIA data; records; cumulative metrics [G4] |
| Analytics | Charts and Dashboards | Custom charts and dashboards on real-time and historical data [G4] |
| Analytics | Nodal Analysis | "Search and access the 75,000+ point database that powers the Nodal Price Map and analyze pricing nodes in North America." [G4] |
| Analytics | Constraint Analysis | "Analyze transmission congestion and get a constraint-level understanding of market outcomes across all North American ISOs/RTOs." [G4] |
| Analytics | Forecast Analysis | "An application to visualize how forecast vintages change and measure their accuracy over time." [G4] |
| Data | Data Catalog, Data Exporter | Every dataset with its source URL, frequency, primary key, an update log and a daily availability audit; CSV export [G8] |
| Data | API | A REST API with an OpenAPI specification; most endpoints need a key [G2]. Two rate-limit tiers: Basic (1 request a second, 600 an hour) and Standard (6 a second, 1,200 an hour) [G7] |
| Data | Snowflake | "Nearly all of our data is available on Snowflake within 1-2 minutes of being published via our API." [G10] |
| Service | Market Advisory Services | Calls with its Markets team. "Calls and email support are included in Enterprise subscriptions" [G9] |

- The hosted API's stated advantages over reading the grid operators directly: faster querying, "Generally, more historical data availability", and "Continued availability even if any of the ISO sources go offline." [G6]

### 2.3 Who it serves

- The pages read name no customer.
- The products are addressed to people who work in wholesale power markets. The advisory service's example topics include "Asset-level DART optimization and basis management" and congestion risk. [G9]
- It sells: a "paid Grid Status subscription" opens historical date ranges in the catalog [G8], Enterprise subscriptions exist [G9], and paid Snowflake access follows "After signing a contract with Grid Status" [G10].
- **Not stated here:** its prices, plan limits beyond the rate limits, terms of use, customer count and funding. Its pricing and home pages could not be read (section 8.2).

## 3. Electricity Maps

### 3.1 What it does

- Its own description: "Electricity Maps brings together historical data, live grid signals, and forecasts in one platform for sustainability and power markets insights." [E2]
- **Two product lines on its home page** [E2]:
  - data for sustainability: "Clean, accurate, and structured grid data for integrating emissions insights and flexibility into your products and services" [E2];
  - forecasts for power markets: "Price and grid fundamentals forecasts for professionals seeking to manage and optimize their exposure to energy markets" [E2].
- **Signals** [E4]: electricity mix, cross-border net flows, total load, net load, carbon intensity, carbon-free percentage, renewable percentage, day-ahead market price, and a day-ahead price forecast.
  - The price forecast is marked "EUROPEAN COVERAGE EXCLUSIVELY" and is made "Using our own proprietary solar, wind and load forecasts as features". [E4]
- **Reach.** The pricing page says "We cover 130+ zones worldwide." [E3] The data page says "350+ Bidding zones available worldwide." [E4] The two figures differ; both are quoted as printed.
- **Time.** Data "from 10 years ago to 72 hours from now" [E4]. "All our data can be delivered with a 5-minute, 15-minute, and hourly granularity" [E5].
- **Access.** An API with five kinds of endpoint (`/past`, `/past-range`, `/history`, `/latest`, `/forecast`), a free interactive map, and a datasets portal [E2] [E6]. A free access tier is named "For academics & Home Assistant" [E6].

### 3.2 Its method

- "our data is attributional, location-based, and consumption-based" [E5]. It reports what is consumed in a grid, not only what is produced there.
- **Flow tracing.** Imports and exports are traced across connected grids: "This peer-reviewed scientific approach traces electricity flows across all interconnected grids" [E5].
- **Emission factors.** Two kinds: life-cycle and direct. The default is the IPCC's 2014 factors; for the United States it computes grid-specific factors from the EPA's eGRID. [E5]
- **Sources.** Government agencies, market operators and transmission system operators; the EIA is named for the United States. "Currently, we have 75 active parsers for real-time electricity mix data and 38 active parsers for exchange data." [E5]
- **Gaps and corrections.** "We estimate values to fill gaps." "We have a robust refetch policy, and we go back and update data corrections for up to 3 months." [E4]
- **Service level.** "we promise our service is up 99.9% of the time." [E4]

### 3.3 What is open and what is sold

- **Open:** the parsers. "A collection of parsers to collect and standardize electricity data such as production, exchanges and price from across the globe." "This repository is licensed under GNU-AGPLv3 since v1.5.0" [E7].
- **Not open:** the platform built on them. The README names "our flow-tracing algorithm, estimation models, forecast engine and much more" as the platform's, and says of the map: "In the past, the map frontend was open source, but we have since rewritten the app completely and moved it to our own platform" [E7].
- **Prices, as printed on the pricing page read on 11 October 2026.** "All prices per country, per year at hourly granularity." [E3]

| Signal | Real-time, per country per year | Forecast |
|---|---|---|
| Day-ahead price | EUR 6,000 | Custom |
| Electricity mix | EUR 6,000 | Custom |
| Interconnector flows | EUR 6,000 | Custom |
| Total load | EUR 4,500 | Custom |
| Net load | EUR 4,500 | Custom |
| All grid signals (bundle) | EUR 18,000 | Custom |
| Carbon intensity | EUR 6,000 | Custom |
| Carbon-free energy percent | EUR 4,500 | Custom |
| Renewable energy percent | EUR 4,500 | Custom |
| All sustainability signals (bundle) | EUR 12,000 | Custom |

- Also on that page: "Ready to try the API for 14 days?", "Real-time data includes 3 months of trailing history.", and "Growth and early-stage companies may qualify for discounts up to 50%." [E3]

### 3.4 Who it serves

- Six groups on its home page: energy trading, battery and storage, data centers and IT, utility and industry, energy management, carbon accounting. [E2]
- "Electricity Maps has been working for 10 years with sustainability and energy professionals" [E2].
- **Not stated here:** customer names, customer count, funding, and its terms of use. No page read gave the first three as text; the terms page could not be read (section 8.2).

## 3a. PUDL, the Public Utility Data Liberation project (added 10 December 2026)

### 3a.1 What it does

- Its own description: "PUDL (pronounced puddle) is a data processing pipeline created by Catalyst Cooperative that cleans, integrates, and standardizes some of the most widely used public energy datasets in the US." [P1]
- Its subject: "We focus primarily on poorly curated data published by the US government in semi-structured but machine readable formats." [P1]
- **Sources.** Its index lists 23: Census DP1 and the Census population estimates program; EIA Forms 176, 191, 860, 861, 923 and 930, EIA's bulk API and its Annual Energy Outlook; EPA's hourly emissions monitoring (CEMS), its CAMD to EIA crosswalk and MATS; FERC Forms 1, 714 and 920 (the Electric Quarterly Report); the GridPath resource adequacy toolkit data; NREL's Annual Technology Baseline; PHMSA's annual gas report; USDA's RUS Forms 7 and 12; SEC Form 10-K; and the Vibrant Clean Energy resource adequacy dataset. [P1]
- **Depth.** EIA-860 and EIA-861 from 2001 to 2025 [P5] [P16]; EIA-923 from 2001 to 2026 [P17]; EIA-930 from the second half of 2015 [P4]; CEMS from the first quarter of 1995 [P12].
- **What it does to the data.** Units, missing values, names and codes made uniform; timestamps converted to UTC; plants and utilities linked across years and between FERC and EIA. [P1]
- **Checks.** "We have a growing collection of data validation test cases that we run after every nightly build to avoid publishing data with known issues." [P1]

### 3a.2 What is open, and how it is released

- **License.** Data under the Creative Commons Attribution 4.0 license; code under the MIT license. [P15] [P10]
- **Access.** Parquet, DuckDB and SQLite files in free cloud storage; a data viewer with "CSV export of up to 5 million rows"; a Kaggle dataset; a skill for AI coding agents. [P2]
- **Versions.** "We assign a version number to our quarterly data releases"; stable releases are archived on Zenodo, each with a DOI. "Nightly builds are not archived and can't be cited." [P2]
- **The newest release** read: v2026.12.0 of 8 December 2026, "a regular monthly PUDL data release". The same note says: "Due to reduced funding, 2027 will return to quarterly releases only." [P3]
- **Raw inputs** are archived too, each version with a DOI. [P1]

### 3a.3 Who it serves, and who supports it

- "The data serve researchers, activists, journalists, and policy makers that might not have the technical expertise to access it in its raw form, the time to clean and prepare the data for bulk analysis, or the means to purchase it from existing commercial providers." [P1]
- Its index names ten organizations that have used it, three sustainers and two grant funders. [P1]

### 3a.4 What it says it does not hold yet

- Its page of target datasets names four: transmission and distribution network descriptions, EIA's thermoelectric water use, MSHA's mines and production, and machine readable clean energy standards. [P9]
- Of EIA-930's hourly CO2 estimates, its page says these spreadsheet data "have not (yet) been integrated into PUDL". [P4]
- Of EIA's bulk API: "At present, PUDL integrates only a few specific data series related to fuel receipts and costs figures from the Bulk Electricity API." [P18]
- **Not found on the pages read:** wholesale prices of any grid operator, ancillary service prices, interconnection queues, large-load rules or tariffs, news, deals, weather. PUDL does not say it holds these; its stated subject is the government's forms.

### 3a.5 The ERW beside it, counted

The count is `docs/reviews/accelerator-2026-12-10/difference.csv`, one row for each of the ERW's 601 public tables in `warehouse/metadata/coverage.csv` on 10 December 2026; `docs/reviews/accelerator-2026-12-10/build_difference.py` writes and recounts it, and `docs/reviews/accelerator-2026-12-10/difference_totals.md` holds every total.

| Beside PUDL's pages | ERW tables | Rows |
|---|---:|---:|
| PUDL lists this source | 67 | 73,111,379 |
| PUDL lists part of it (the same form or filing with other content, or the form whose state totals the ERW holds) | 23 | 2,221,513 |
| PUDL names it as wanted or not yet integrated | 5 | 9,161,015 |
| Not found on PUDL's pages | 506 | 92,043,696 |

- **Where PUDL is ahead of the ERW.**
  - A release of everything it holds that can be cited. The ERW's released Redivis version (v1.0) "holds one starter table" (`package/README.md`, `exports/redivis-starter/README.md`); its other public tables are in no released version.
  - The federal forms in depth. The ERW's EIA-860 tables are a snapshot and its monthly EIA-923 is 2025 alone (`warehouse/metadata/coverage.csv`).
  - Twelve of its 23 sources, from which the ERW publishes nothing: Census DP1, EIA-176, the CAMD to EIA crosswalk, CEMS, MATS, FERC Form 1, the Electric Quarterly Report, the GridPath data, PHMSA, RUS Forms 7 and 12, and the Vibrant Clean Energy dataset. The ERW holds eight tables from the Electric Quarterly Report, all internal.
  - Linking of plants and utilities across years and across agencies; the ERW has no equal of it.
  - Standing: users and funders it can name. The ERW can name none (section 6.1, "Commercial standing").
- **Where the ERW repeats PUDL, and should read it instead.** 55 ERW tables, 58,748,274 rows (33 percent of the ERW's public rows): its EIA-860, 860M, 861 and 923 tables, the EIA-930 history by year, the Annual Energy Outlook and the Annual Technology Baseline. One table already reads PUDL's own table: `ferc714_planning_area_forecasts`.
- **What the ERW holds that was not found on PUDL's pages.** The market and the rules around it: 33 tables of wholesale prices and congestion, 8 of ancillary services, 15 of queues, 12 of large-load rules and tariffs, 14 of policy, alerts and events; and EIA's hourly CO2 estimates from July 2018 (`eia930_all_emissions`), from which `carbon_intensity_hourly` is computed.
- **What follows.** The two do different work on mostly different sources. PUDL makes the government's forms usable and citable; the ERW joins the market's daily record to them and carries it to a decision. The ERW builds on PUDL where the forms are concerned and competes with it nowhere.

## 3b. The Stanford grid platform (added 10 December 2026)

### 3b.1 What its page says

- A project of the Stanford Sustainability Accelerator's electricity and grid systems cohort: "An integrated platform for grid reliability, affordability, and sustainability". [S5]
- **Its aim.** "This project is developing an integrated platform to help address three major challenges facing the U.S. electricity sector: rising demand, affordability pressures, and the need for a more reliable, resilient, and sustainable grid." [S5]
- **For whom.** It "helps utilities, regulators, investors, policymakers, and communities better understand grid conditions and identify high-impact solutions". [S5]
- **What it will gather.** "data on electricity generation, transmission, outages, emissions, prices, weather, and demographic characteristics across the United States". [S5]
- **What a user will do.** "users will be able to explore how reliability, affordability, sustainability, and equity vary across regions and over time". [S5]
- **Beyond the map.** "new metrics and insights, including estimates of electricity not served during outages and assessments of investments that can improve reliability, reduce costs, lower emissions, and strengthen resilience". [S5]
- **Its reach in time.** "Over time, the project aims to expand globally". [S5]
- A second project of the same cohort built the Stanford Data Commons, "an open-source platform that combines university data with Google's Data Commons", where a user can "query, visualize, and download datasets in real time". [S1]

### 3b.2 What was not found on the pages read

- An address for the platform itself, what of it is built today, its data sources by name, its license, and its dates. The page is written in the future tense ("will serve", "will generate").
- **Whether it draws on PUDL was not found** on the pages read, and is not said here.

### 3b.3 The ERW beside it

- **Where the two overlap.** Generation, emissions, prices and weather across the United States are in both: the platform's page names them [S5], and the ERW holds them (section 4.3).
- **Where the platform's plan goes beyond the ERW.** Outages with "estimates of electricity not served" [S5]: the ERW holds emergency and disturbance events and no estimate of unserved energy. "demographic characteristics" and equity [S5]: the ERW holds county population and an energy burden table and has built no measure of equity on them. A view for regulators and communities: the ERW's tools are written for a developer, a lender and a large buyer (section 4.1).
- **Where the ERW goes beyond what the page names.** What a project earns and whether that covers its debt (section 4.1); the rules a large load is asked to sign (12 tables); deals, companies and policy actions; an answer to a typed question with every number traced to a table (section 4.5). None of these is named on the page read. A page not read may name them.
- **What follows.** The page describes a view of the grid's condition for the public interest. The ERW is the record under a decision about one project. The platform could read the ERW's tables, and the ERW could read the platform's outage and equity measures once they are published; neither is in place, and no conversation about either is recorded in this repository.

## 3c. What has moved in this repository since 11 October 2026

- Four demo pages are open to visitors; every tool page is still in review (`site/lib/release.ts`).
- `warehouse/metadata/coverage.csv` lists 718 tables on 10 December 2026: 601 public and 117 internal. Section 4.3's count is of 11 October.
- The released Redivis version (v1.0) holds one starter table, EIA-930 hourly demand for 2019 to 2025 (`package/README.md`, `exports/redivis-starter/README.md`); `docs/platform-tools.md`, tool 19, still says no version is released and is behind. For every other table section 4.4 stands: no released version to cite.
- Grid Status's pages, read again on 10 December 2026 for the count only [G2] [G4]: its documentation now lists a hosted MCP server for AI clients (a changelog entry of 23 November 2026) and constraint and outage tools for more grid operators. Section 2 was not rewritten.
- An open grid registry published since: CommonGrid, read on 10 December 2026 and set beside the ERW in `docs/reviews/accelerator-2026-12-10/difference.md`.
- Electricity Maps' pages, read again on 10 December 2026 for the count only (`docs/reviews/accelerator-2026-12-10/difference.md`, section 7.5, whose markers are its own and not this document's): its data page now reads "Power grid data for 350+ zones", lists the day-ahead price for "Europe, Great Britain, Japan, South Korea, Türkiye" and adds "Western US: nodal prices, real-time and historical (no forecast)", which section 3.1 does not name; and a page for battery operators gives a benchmark of its forecasts (a 2 MWh battery in the German and Luxembourg zone, October 2025 to June 2026, 90.7 percent of day-ahead auction revenue captured relative to perfect foresight). Its pricing page was not read again: the prices in section 3.3 are those printed on 11 October. Sections 3 and 6.2 were not rewritten.

## 3d. EIA's Hourly Electric Grid Monitor (added 10 December 2026)

The federal page the ERW's largest tables come from, set beside the ERW as a neighbor for the first time. Every statement is from its own pages, read on 10 December 2026 (section 8.6).

### 3d.1 What it does

- Its own description of the data: "a centralized and comprehensive source for hourly operating data about the high-voltage bulk electric power grid in the Lower 48 states", collected on Form EIA-930 from the balancing authorities that operate the grid. [H7]
- **Data elements, as its About page lists them** [H7]: demand; demand by subregion for some balancing authorities; the day-ahead demand forecast; net generation, and net generation by energy source; battery storage as an energy source from 1 January 2025; total net interchange and interchange with each neighbor; estimated CO2 emissions in total, by fuel and for imports and exports, from 1 July 2018.
- **Carbon intensity.** "We calculate both the CO2 emissions intensity of generation ... and the CO2 emissions intensity of load ... for each BA, for every hour that has the necessary data submitted", the second by a multiregional input-output model. [H7]
- **Timing.** "Demand for today is typically available one hour after the end of the operating hour"; generation and total interchange for yesterday "by 11:00 a.m. eastern time today"; emissions by 4:00 p.m. [H7]
- **Access, free:** dashboards that "can be customized, saved, and shared"; an API with history from 1 January 2019; six-month CSV files; bulk files back to the start of the collection. "EIA data is provided free of charge". [H3] [H7]
- **Its own caution:** "The information submitted by reporting entities is preliminary data and is made available 'as-is' by EIA." [H9]

### 3d.2 What was not found on the pages read

- A price of any kind: the About page lists none among its data elements.
- A marginal emission rate.
- A queue, a tariff, a project or a policy action. None is its subject, and it does not say it is.

### 3d.3 The ERW beside it, counted

- **35 of the ERW's 601 public tables are EIA-930 itself,** 75,790,954 rows, 42.9 percent of the ERW's public rows; 26 more tables are computed from them (`docs/reviews/accelerator-2026-12-10/difference_more_totals.md`, written and recounted by `docs/reviews/accelerator-2026-12-10/build_difference_more.py` from the rules in `docs/reviews/accelerator-2026-12-10/difference_more_rules.csv`).
- **Where it is ahead.** It is the source, it is official, it is an hour behind the grid, and it is open to every reader today. For demand, generation by source and interchange in the Lower 48 states, the ERW adds nothing it does not already give. EIA also publishes the consumed carbon intensity the ERW's `carbon_intensity_hourly` restates (`docs/methods/emissions.md`).
- **What the ERW adds beside it.** Prices and ancillary service prices beside those hours (41 tables), so that an hour's megawatts become a project's dollars and tons; queues, large-load tariffs, policy and projects; and one clock, where the Monitor publishes each balancing authority in a local time zone of the authority's choosing and names six that report in a zone "users might not expect". [H7]
- **What follows.** The ERW is not a better grid monitor and should not be presented as one. Where a reader wants the grid's condition this hour, the right answer is to send them to EIA.

## 3e. PUDL, Grid Status and the Stanford grid platform, read again on 11 December 2026

Read for section 1a from the pages of section 8.7. Where a page's copy has the same hash as the copy of 10 December, the page did not change and the earlier sections stand.

### 3e.1 Grid Status

- **A hosted MCP server.** "For AI agents: connect to the Grid Status MCP server" [G2]. It "lets AI assistants and coding agents search our datasets, query grid data, read Grid Status Insights, and more" [G12].
  - Among its tools, one "Runs a read-only SQL query across datasets, for aggregates, rankings, and joins" [G12].
  - "The agent acts as you, so it can only reach the data your plan includes." [G12]
  - Its page suggests a way to work: "use MCP to explore datasets and draft a query, then ask the agent to turn it into a script that uses the API key and the Python client" [G12].
- **The open-source library** now reads "Minimally processed data fetched directly from ISO, EIA, and EPA sources" [G11]. On 11 October it named ISO and EIA sources (section 2.1).
- **Worked examples.** "Complete, copy-paste-ready examples for common energy market analysis tasks using the Grid Status API" [G13].
- **The Insights** are still written by people: "Each post is authored by our own Grid Status Markets team" [G9].
- **What this changes here.** Section 4.5 said, on 11 October, that whether either company answers questions over its data was not found. Since then, Grid Status's MCP server lets a user's own AI client ask questions of its data [G12]. Section 4.5's sentence stands as a reading of that day.

### 3e.2 PUDL

- The copies of its index, its data access page, its target datasets and its citation page have the same hashes as on 10 December 2026 (section 8.7). Section 3a stands.
- **Its context layer for AI.** The PUDL agent skill teaches an AI coding agent to "discover which PUDL tables exist and what each table and column means" and to "surface data-quality caveats and usage warnings recorded in the table metadata" [P2].
- Its newest release is still v2026.12.0 of 8 December 2026 [P3].

### 3e.3 The Stanford grid platform

- Its page's text is as quoted in section 3b.1. The page names the platform "An integrated platform for grid reliability, affordability, and sustainability", and no other name for it was found on the pages read [S5].
- The Accelerator's list of project pages, unchanged since 10 December, holds one page for it [S3].
- **Where its plan meets the three phases.** "Beyond visualization, the platform will generate new metrics and insights, including estimates of electricity not served during outages and assessments of investments that can improve reliability, reduce costs, lower emissions, and strengthen resilience." [S5] That is phase 3 seen from the public interest: an investment judged on its cost and its emissions.

## 4. What the ERW does that was not found on their pages

Status words: **built** means the code, the table and the page exist in this repository. **In review** means a visitor cannot open the page today: every page of the site is `review` in `site/lib/release.ts` (session 166), and the internal view opens them (`docs/release-gate.md`).

### 4.1 Decisions: the cost-of-power tools

| Tool | The question it answers | Pointer | Status |
|---|---|---|---|
| What a datacenter pays, `/cost-of-power` | For a load the reader describes: what the power will cost, whether it will be there, how clean it is, how soon it can be had | `docs/methods/datacenter_cost.md` | built, in review |
| What a generator earns, `/cost-of-power/seller` | What a merchant solar, wind, battery or peaker plant earns by month, and whether that covers its debt; two scenarios on eight assumptions | `docs/methods/generator_earns_algorithm.md`, `merchant_revenue_monthly`, `site/lib/seller/finance.ts` | built, in review |
| What a battery earns, `/cost-of-power/battery` | What a grid battery of a given size and duration earns from energy and ancillary services together, and whether that covers its debt | `docs/methods/battery_stack.md`, `docs/methods/battery_earns_algorithm.md`, `battery_stack_monthly` | built for ERCOT and CAISO, in review |

- Each tool ends in a figure a lender or a buyer uses (debt coverage, a contract price, a cost per MWh), with every step written in its method note.
- **The nearest things on their pages.** Both companies serve the same people with other means. Grid Status offers advisory calls on asset-level optimization [G9]. Electricity Maps sells forecasts to battery and storage projects [E2]. No page read describes a public calculator of a project's revenue against its debt.

### 4.2 Findings: Automated Analysis

- **The weekly run.** A library of chart templates runs on the warehouse each week and a rule picks the chart of the week (`docs/methods/automated_analysis.md`, `warehouse/analysis/run.py`, `/analysis`).
- **Finding cards.** A finding is a question asked of the warehouse: a module in `warehouse/analysis/findings/` with its data, its method and, for the econometric ones, a regression with standard errors (`docs/methods/automated_analysis_findings.md`).
  - Every number on a card is recomputed from the card's own rows by a test.
  - Each card downloads its data, the Python that computed it and a Stata do-file.
  - Causal words are limited to what the design supports (`docs/voice.md`, "The finding card").
- **Status:** built, in review. A card with chosen inputs is computed by one laptop, and waits when that machine is off (`docs/methods/automated_analysis_findings.md`, "The queue").
- **The nearest thing on their pages.** Grid Status's Insights Feed is commentary written by its analysts [G9]. The ERW's findings are computed by code under a fixed rule, with the files to reproduce them. These are different products. This document does not say which is more useful.

### 4.3 The whole energy system in one warehouse

One data standard, three table shapes (`docs/datastandard.md`). What each table holds today is in `docs/coverage.md`. On this branch on 11 October 2026 `warehouse/metadata/coverage.csv` lists 198 tables: 164 public and 34 internal.

| Part of the system | Example tables |
|---|---|
| Power prices | `iso_dam_hub_prices`, `iso_rtm_hub_prices`, `ercot_all_hub_prices_history` |
| Demand, generation, interchange | `eia930_all_demand`, `eia930_all_generation`, `eia930_all_interchange` |
| Natural gas and oil | `eia_fuel_spot_prices`, `eia_gas_storage_weekly`, `eia_petroleum_supply_weekly` |
| Nuclear | `nrc_reactor_status` |
| Storage | `storage_capacity`, `battery_stack_monthly`, `ercot_as_prices` |
| Transmission and the network | `grid_network_links`, `eia930_all_interchange` |
| Projects and queues | `energy_projects`, `lbnl_interconnection_queue`, `datacenter_facilities` |
| Deals and companies | `energy_deals`, `energy_companies` |
| Policy | `policy_actions`, `policy_reads` |
| News | `news_index` |
| Weather | `noaa_grid_weather_hourly`, `weather_forecast_hourly` |

- **Their scope, on the pages read.** Grid Status: power markets and the EIA [G2]. Electricity Maps: electricity signals [E4]. No page read lists a table of deals, policy actions or news.
- **A limit of this statement.** Grid Status has an EIA Browser [G4] whose page was not read. It may hold fuel series.
- **The ERW's own gaps** are in `docs/platform-tools.md`: for example no table of capital flows (tool 11) and no PJM energy prices (tool 2).

### 4.4 A citable, versioned record

- **By design:** each table carries a provenance header and, per row, `source`, `source_url` and `retrieved_at` (`docs/datastandard.md`). Every row found new or changed is kept in an append-only archive (`warehouse/archive/README.md`). A person releases each version on Redivis after reading the difference (`ARCHITECTURE.md`, section 1a). `erw.cite()` writes the citation (`package/README.md`).
- **Today:** no Redivis version has been released, so there is no version to cite yet (`docs/state_2026-10-04.md`, item 9; `docs/platform-tools.md`, tool 15). Until that click, this is a design and a draft.
- **The nearest thing on their pages.** Grid Status's catalog gives each dataset its source URL and an update log [G8]. Electricity Maps describes refetching and corrections [E4]. No page read describes released, immutable versions of a dataset with a citation.

### 4.5 Questions answered from the tables

- `/ask` answers a question from the warehouse with four read-only tools. Every number in an answer must appear in a tool result (`ARCHITECTURE.md`, section 1; `warehouse/chat/`). Built, in review.
- Grid Status's "Ask the docs" searches its documentation [G2]. Whether either company answers questions over its data was not found on the pages read.
- **Added 11 December 2026.** Grid Status's hosted MCP server now lets a user's own AI client search, query and run read-only SQL over its datasets [G12] (section 3e.1). What the ERW's `/ask` adds is its check: every number in an answer must appear in a tool result. A check of that kind was not found on the pages read. `/ask` is in review, and the ERW has no server an outside AI client can connect to.

## 5. Where the ERW overlaps on purpose

### 5.1 Why

- The tools of section 4 need prices, the fuel mix and carbon figures as inputs.
- Every derived number must trace to a public source report (`CLAUDE.md`, non-negotiable 5). So the ERW holds its own copy, read from the publisher, with the report named on each row.
- A table the ERW publishes must be one its source allows to be redistributed (`README.md`, "License rule"). Whether either company's data could be republished is not known here: their terms were not read (section 8.2).

### 5.2 Topic by topic

| Topic | The ERW's version | Grid Status | Electricity Maps | How the ERW's differs |
|---|---|---|---|---|
| Wholesale prices | Hubs and zones of six grids, day-ahead and real-time: `iso_dam_hub_prices`, `iso_rtm_hub_prices`, `iso_hub_prices_history`, `iso_zone_prices_history`; ERCOT hubs since 2015 in `ercot_all_hub_prices_history` | Locational marginal prices for nine grid operators [G2]; a nodal database of "75,000+" points [G4] | Day-ahead market price as a signal [E4] | Hubs and zones only, no nodes. A market is written only when every node has every interval; nothing is filled (`README.md`, "How it refreshes"). PJM is not held and MISO is paused (section 6) |
| Fuel mix | `eia930_all_generation` (EIA-930, hourly by balancing authority), `caiso_fuel_supply`, `state_generation_mix_monthly`; `/mix` | Generation and fuel mix [G2] | Electricity mix of consumption and generation [E4] | EIA's and CAISO's published figures, reshaped. Generation inside the grid; imports are not traced to their fuel (`docs/methods/clean_energy.md`) |
| Carbon intensity | `carbon_intensity_hourly`, daily and monthly, for seven grid operators and the Lower 48 from July 2018; `/emissions` | EIA data that includes emissions, by a changelog entry of 19 September 2023 [G4]. No carbon intensity product was found on the pages read | Flow-traced, consumption-based carbon intensity with life-cycle or direct factors, worldwide [E5] | Built from EIA's own hourly CO2 estimates. "Consumed" is EIA's figure: generated plus imported minus exported. Direct emissions only, EIA's factors (`docs/methods/emissions.md`) |
| Carbon-free share | `clean_energy_hourly`; `/mix` | Not found on the pages read | Carbon-free and renewable percentage of consumption [E4] | The share of the grid's own generation, not of what its customers used (`docs/methods/clean_energy.md`) |
| Demand and forecasts | `eia930_all_demand`: demand and EIA's day-ahead demand forecast as published | Load and load forecasts [G11]; forecast vintages compared [G4] | Total load and net load, with forecasts [E3] | The ERW holds forecasts others publish. It makes none |
| Flows between grids | `eia930_all_interchange`, `grid_network_links`; `/network` | Interchange charts for SPP, by a changelog entry of 3 August 2026 [G4] | Cross-border net flows [E4] | Interchange between US balancing authorities as EIA reports it |
| Interconnection queues | The queues of six grid operators, read through the `gridstatus` library; `lbnl_interconnection_queue`; `energy_projects`; `/queues`, `/map` | An Interconnection Queue application [G4] | Not found on the pages read | Joined with EIA's generator inventory and the datacenter table on one map (`docs/methods/energy_projects.md`) |

- **Gaps are handled in opposite ways.** Electricity Maps says: "We estimate values to fill gaps." [E4] The ERW never fills: a missing interval is recorded as a gap in `warehouse/metadata/run_status.csv` (`CLAUDE.md`, non-negotiable 1). Each choice suits its use: a control system needs a value in every interval; a cited record needs to show what the source did not publish.

### 5.3 The one dependency

The ERW depends on Grid Status's open-source library. It depends on nothing else of either company.

- **What is used.** The Python library `gridstatus`, version 0.36.0, pinned in `requirements.txt`.
- **Where.** Three connectors import it: `warehouse/connectors/iso_prices.py` (hub and zone prices), `warehouse/connectors/latest_prices.py` (the newest real-time price, every 15 minutes) and `warehouse/connectors/iso_queues.py` (the interconnection queues). `warehouse/connectors/hub_history.py` calls the first.
- **What it does there.** It requests each grid operator's own public report and parses it. The data are the grid operators'. No request goes to Grid Status's servers: the installed library's code names none of them [L1] (the search is in `scripts/check_positioning.py`).
- **How it is recorded.** Each row's `source` names the grid operator's report. Each file's header names the library and its version. Every raw response the library receives is saved (`warehouse/connectors/iso_prices.py`, "Raw capture").
- **Where it is not used.** Where the library's reading would break an ERW rule, the connector reads the report itself. Example: `warehouse/connectors/caiso_as_prices.py`, because the library's reader fills missing cells with zero (`docs/methods/capacity_and_ancillary.md`).
- **Under which license.** The three-clause BSD text, "Copyright 2022 James Max Kanter" [L1]. The ERW installs the library from PyPI and does not redistribute it. The third clause forbids using the holder's or contributors' names to endorse a derived product: the ERW claims no endorsement.
- **What is not used.** The hosted Grid Status API, its Python client `gridstatusio`, and any Grid Status dataset. Any Electricity Maps parser, API or dataset. A search of the repository's code for both names on 11 October 2026 found only the three imports above (the search is in `scripts/check_positioning.py`).
- **Read again on 11 December 2026.** The same search finds two more files.
  - A fourth file imports the library: `warehouse/analysis/caiso_southern_nodes.py` (session 273), an analysis that reads CAISO's OASIS prices through it. It reads CAISO's own reports, as the three connectors do.
  - One data file names Electricity Maps: `site/data/findings_audit.json`, where a finding's check of whether it is already known cites Electricity Maps' public "grid in review" pages as earlier reports. No data of Electricity Maps is read or held.
  - The check's own list of importers in `scripts/check_positioning.py` still names three files, so the check fails on both until its list is mended. That is a change to code, not to this document.
- **The risk.** A change in the library, or an end to its maintenance, would stop three connectors. `.claude/skills/erw-add-connector/SKILL.md` records the library bugs already worked around.

## 6. Where they are ahead of the ERW

### 6.1 Grid Status

| Matter | Grid Status | The ERW |
|---|---|---|
| Grid operators | Nine, with PJM, MISO and two Canadian grids [G2] | Prices from six (`README.md`). PJM's energy prices are not held: "licensed source needed". MISO is paused: "paused while terms are reviewed" (`docs/methods/miso_pause.md`, `docs/voice.md`). No Canadian grid |
| Price detail | A nodal database of "75,000+" points; constraint-level congestion analysis [G4] | Hubs and zones only (`docs/platform-tools.md`, tool 8) |
| An API | A public REST API with an OpenAPI specification and a Python client [G2]; Snowflake delivery [G10] | "no public API" (`docs/platform-tools.md`, tool 19). A Python package that reads local files, the Redivis draft and the Supabase live set |
| Freshness | Data on Snowflake "within 1-2 minutes of being published via our API" [G10] | The newest real-time price every 15 minutes (`.github/workflows/latest-prices.yml`); the network page's interchange every hour (`.github/workflows/hourly-network.yml`); everything else once a day at 14:00 UTC (`.github/workflows/daily-prices.yml`). **Corrected on 10 December 2026: "everything else once a day" was too much.** Counted from the register, 67 of the ERW's 158 public tables of daily or finer data are current to the week; section 6.3 |
| History | "Historical data queryable immediately" [G11] | Uneven. ERCOT hubs from 2015; zones of CAISO, NYISO and SPP from 2019; hubs of the other grids from September 2024; the live price tables from 26 August 2026 (`docs/coverage.md`) |
| People | A Markets team that writes commentary and takes advisory calls [G9] | One builder, working in sessions with an AI assistant, as a Stanford independent study (`README.md`, "Lineage" and "Session log"; `CLAUDE.md`) |
| Working tools | Alerts, custom dashboards, a forecast-vintage tool [G4] | None of the three: `docs/tools.md` lists every tool |
| Commercial standing | It sells paid subscriptions, Enterprise subscriptions and contracts [G8] [G9] [G10]. The pages read give no customer count | No customer and no price. No page is open to visitors today (`site/lib/release.ts`) |
| AI clients (added 11 December 2026) | A hosted MCP server any MCP client can connect to, with tools to search datasets, query them and run read-only SQL [G12] | None. `/ask` and Research's planner are the ERW's own AI readers, in review or internal (`docs/architecture/three-phases.md`, section 2.3) |

The ERW's price connectors are built on Grid Status's library (section 5.3). On reading grid operators' reports, the ERW follows; it does not lead.

### 6.2 Electricity Maps

| Matter | Electricity Maps | The ERW |
|---|---|---|
| Reach | Worldwide: "130+" zones [E3] or "350+" bidding zones [E4] | The United States (`CLAUDE.md`, "What the ERW is") |
| Forecasts | Its own, to 72 hours ahead [E4] | None of its own (`docs/platform-tools.md`, tool 18) |
| Carbon method | Flow tracing across connected grids; life-cycle factors; plant-level factors from eGRID in the United States [E5] | EIA's estimates, reshaped. No tracing of its own, no life-cycle factors (`docs/methods/emissions.md`) |
| Carbon freshness | Real-time and forecast signals [E3] | Hourly, as late as EIA publishes it. In the run of 10 October 2026, `carbon_intensity_hourly` ended on 7 October (`warehouse/metadata/coverage.csv`) |
| Granularity | 5-minute, 15-minute and hourly [E5] | Hourly for carbon and the fuel mix (`docs/coverage.md`) |
| Service | A stated uptime of 99.9 percent [E4]; an API with a 14-day trial [E3] | No service level. No public API |
| Standing | "working for 10 years" [E2]; a method it describes as peer-reviewed [E5] | Begun on 24 September 2026 (`README.md`, "Session log"). A paper is outlined, not written (`docs/paper/outline.md`) |

### 6.3 Being current, counted (added 10 December 2026)

Counted from the ERW's own register, `warehouse/metadata/coverage.csv` as committed at 07:14 UTC on 10 December 2026; the rule and what the count does not say are in `docs/reviews/accelerator-2026-12-10/difference.md`, section 8.

- Of the ERW's 601 public tables, 158 hold daily or finer data. Of those, 67 have a newest observation no older than 7 days (42 no older than 2 days), 59 end 8 to 330 days ago, and 32 end more than 330 days ago (closed years, past events and histories).
- Of the 59, 18 end on 21 to 23 October 2026: sources read in the days around 22 October and not since.
- So on being current, Grid Status (section 6.1), Electricity Maps (section 6.2) and EIA's Hourly Electric Grid Monitor (section 3d.3) are each ahead of most of the ERW's tables. The word "live" is true of 67 of the 158.
- The ERW has counted this before and acted on it: session 218 found 33 public tables behind their cadence, and session 247 put them on the data machine's daily run (`warehouse/run_data_machine_tables.sh`).

## 7. What we do not claim

- **Not a replacement** for either company. A trading desk that needs nodal prices within minutes needs Grid Status or a product like it. A system that shifts load by carbon signal needs Electricity Maps or a product like it.
- **Not more accurate.** No number of the ERW was compared with a number of either company for this document.
- **Not real-time.** Outside the 15-minute price board and the hourly network snapshot, the ERW is a daily record.
- **Not global, not nodal, and no forecasts of its own.**
- **Not yet citable in the strict sense.** No Redivis version is released (section 4.4).
- **Not open to visitors today.** Every page is in review (`site/lib/release.ts`).
- **No customers, no revenue, no service level.** Nothing in this repository records any of the three.
- **Not complete about them.** Their prices (Grid Status), terms of use (both), customers and funding were not read and are not stated. A thing not found on the pages read may still exist.
- **Not a partner.** The ERW uses one open-source library of Grid Status under its license. Neither company reviews or endorses the ERW, and neither was asked about this document.
- **Not permanent.** Section 4 lists what was not found on their pages on one day. Either company could add any of it.
- **Not yet a context layer an outside AI can read** (added 11 December 2026). Grid Status and PUDL offer one today (section 3e). The ERW's is internal (section 1a).
- **Not a ranking on the three phases.** Section 1a sets each project where its own pages place it. It gives no score.

## 8. Sources

### 8.1 Pages read on 11 October 2026

Every request was made on the morning of 11 October 2026 (UTC); the copies were fetched between 07:12 and 07:15 UTC. "Copy" is the first twelve characters of the SHA-256 of the copy kept during the session (in `runs/session189/pages/`, which git ignores: the copies are the publishers' text and are not republished here). A row with no copy was read through the fetch tool only.

| ID | Address | Read for | Result | Copy |
|---|---|---|---|---|
| G1 | `https://www.gridstatus.io/robots.txt` | Whether the host may be read | Allows every path | |
| G2 | `https://www.gridstatus.io/llms.txt` | Its own summary: data, grid operators, the API | Read | `8aedf2dece5a` |
| G3 | `https://docs.gridstatus.io/robots.txt` | Whether the host may be read | Allows every path | |
| G4 | `https://docs.gridstatus.io/llms.txt` | The index of its documentation: every product and its description | Read | `0de5d8c19a7d` |
| G5 | `https://docs.gridstatus.io/getting-started/readme.md` | Its stated mission | Read | `7a8390b4309e` |
| G6 | `https://docs.gridstatus.io/grid-status-api/getting-started.md` | The hosted API | Read | `387bb424e04e` |
| G7 | `https://docs.gridstatus.io/grid-status-api/rate-limits.md` | Rate limits | Read | `d6953ed94a7f` |
| G8 | `https://docs.gridstatus.io/data/data-catalog.md` | The catalog: source per dataset, history, audit | Read | `61eec412c55e` |
| G9 | `https://docs.gridstatus.io/monitor/insights-feed.md` | Analyst commentary and advisory | Read | `4dda52f4159d` |
| G10 | `https://docs.gridstatus.io/developers/snowflake-guides/getting-started.md` | Delivery through Snowflake | Read | `e5a6770467fc` |
| G11 | `https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md` | The open-source library against the hosted service | Read | `a8eaae82ab6d` |
| E1 | `https://www.electricitymaps.com/robots.txt` | Whether the host may be read | Allows every path | |
| E2 | `https://www.electricitymaps.com/` | What it is, product lines, who it serves | Read | `1d468be381c2` |
| E3 | `https://www.electricitymaps.com/pricing` | Prices, trial, history, zones | Read | `80697c0bb83c` |
| E4 | `https://www.electricitymaps.com/data` | Signals, reach, gaps, corrections, uptime | Read | `5ffa118e5a1f` |
| E5 | `https://www.electricitymaps.com/data/methodology` | Method: flow tracing, emission factors, sources | Read | `a8a237e96f6d` |
| E6 | `https://www.electricitymaps.com/platform/api` | The API and its free tier | Read | `249a18d09cf0` |
| E7 | `https://raw.githubusercontent.com/electricitymaps/electricitymaps-contrib/master/README.md` | What is open, and its license | Read | `84a98428895a` |
| E8 | `https://app.electricitymaps.com/robots.txt` | Whether the host may be read | Disallows `/auth` and `/locales` only | `c09aeee17e31` |
| E9 | `https://help.electricitymaps.com/robots.txt` | Whether the host may be read | Disallows three paths, none of them an article | `bffd3b315605` |

### 8.2 Pages that could not be read, and what is therefore not said

| Address | What happened | Not said in this document |
|---|---|---|
| `https://www.gridstatus.io/` | HTTP 403 to the fetch tool | Its home page's claims: customers, counts |
| `https://www.gridstatus.io/pricing` | HTTP 403 to the fetch tool. A second request returned the page's shell with no pricing text: the page is drawn by script | Grid Status's prices and plan limits |
| Grid Status's terms of use | Not requested: the same host draws its pages by script | What its terms allow |
| `https://www.electricitymaps.com/data-portal` | Redirects to `https://app.electricitymaps.com/datasets`, which answered HTTP 403 | Whether free historical files are offered, their years and license |
| `https://help.electricitymaps.com/en/articles/11750446-terms-of-service` | HTTP 403 | What its terms allow |
| `https://www.electricitymaps.com/llms.txt` | HTTP 404 | Nothing: the pages above were read instead |
| `https://raw.githubusercontent.com/robots.txt` | HTTP 404: the host has no robots file | Nothing |

Requests in all: 29 of a ceiling of 30 (`archive/sessions/SESSION_189_REPORT.md`).

### 8.3 The library on this machine

| ID | File | Read for |
|---|---|---|
| L1 | The `gridstatus` 0.36.0 distribution installed in the project's virtual environment: `gridstatus-0.36.0.dist-info/METADATA`, `gridstatus-0.36.0.dist-info/licenses/LICENSE` and the library's code (not in git; installed from PyPI by `requirements.txt`) | The version, the license text, and that the code names no server of Grid Status |

### 8.4 Repository files cited

| File | Cited for |
|---|---|
| `CLAUDE.md` | What the ERW is; the non-negotiables |
| `ARCHITECTURE.md` | How a dataset travels; the three stores; the chat |
| `README.md` | The license rule; the refresh; the lineage; the session log |
| `site/lib/release.ts` | Which pages a visitor can open |
| `docs/release-gate.md` | The internal view |
| `docs/platform-tools.md`, `docs/tools.md` | What is built, partial and planned; every tool of the site |
| `docs/coverage.md`, `warehouse/metadata/coverage.csv` | What each table holds and since when |
| `docs/datastandard.md` | Table shapes and provenance columns |
| `docs/state_2026-10-04.md` | No released Redivis version |
| `docs/voice.md` | The finding card; the two placeholder phrases |
| `docs/methods/datacenter_cost.md`, `docs/methods/generator_earns_algorithm.md`, `site/lib/seller/finance.ts`, `docs/methods/battery_stack.md`, `docs/methods/battery_earns_algorithm.md` | The three cost-of-power tools |
| `docs/methods/automated_analysis.md`, `docs/methods/automated_analysis_findings.md`, `warehouse/analysis/run.py`, `warehouse/analysis/findings/` | The weekly run and the finding cards |
| `docs/methods/emissions.md`, `docs/methods/clean_energy.md` | Carbon intensity and the carbon-free share |
| `docs/methods/energy_projects.md`, `docs/methods/capacity_and_ancillary.md`, `docs/methods/miso_pause.md` | The project map; where the library is not used; the MISO pause |
| `requirements.txt`, `warehouse/connectors/iso_prices.py`, `warehouse/connectors/latest_prices.py`, `warehouse/connectors/iso_queues.py`, `warehouse/connectors/hub_history.py`, `warehouse/connectors/caiso_as_prices.py` | The dependency on the `gridstatus` library |
| `.claude/skills/erw-add-connector/SKILL.md` | Library bugs worked around |
| `warehouse/archive/README.md`, `package/README.md`, `warehouse/chat/` | The archive; the citation; the chat |
| `warehouse/metadata/run_status.csv` | Where gaps are recorded |
| `.github/workflows/latest-prices.yml`, `.github/workflows/hourly-network.yml`, `.github/workflows/daily-prices.yml` | The schedules |
| `docs/paper/outline.md`, `docs/paper/related_projects_notes.md` | The paper's outline; an earlier reading of both companies (7 October 2026), not relied on here |
| `scripts/check_positioning.py` | The check of this document |
| `docs/reviews/accelerator-2026-12-10/difference.csv`, `docs/reviews/accelerator-2026-12-10/build_difference.py`, `docs/reviews/accelerator-2026-12-10/difference_totals.md`, `docs/reviews/accelerator-2026-12-10/difference.md`, `exports/redivis-starter/README.md` | Sections 3a to 3c: the count of the ERW's public tables beside PUDL and Grid Status, its builder, its totals, and the one-screen reading with CommonGrid |
| `docs/reviews/accelerator-2026-12-10/difference_more_totals.md`, `docs/reviews/accelerator-2026-12-10/build_difference_more.py`, `docs/reviews/accelerator-2026-12-10/difference_more_rules.csv` | Sections 3c and 3d: the same count beside Electricity Maps and EIA's Hourly Electric Grid Monitor, its builder and the rules read from their pages |
| `warehouse/run_data_machine_tables.sh` | Section 6.3: the tables put on the data machine's daily run in session 247 |
| `docs/architecture/three-phases.md` | Sections 1a, 3e, 4.5, 6.1 and 7: the ERW and its neighbors on the three phases, every count recounted by `docs/architecture/three_phases_count.py` |
| `warehouse/analysis/caiso_southern_nodes.py`, `site/data/findings_audit.json` | Section 5.3: the fourth file that imports the library, and the data file that names Electricity Maps |

### 8.5 Pages read on 10 December 2026 (sections 3a to 3c)

Fetched between 08:31 and 08:35 UTC on 10 December 2026, 47 requests in all, each host's robots file first. "Copy" is the first twelve characters of the SHA-256 of the copy kept during the session (in the folder runs/c830/pages, which git ignores: the copies are the publishers' text and are not republished here). The whole list, with the pages of Grid Status and CommonGrid read for the count, is in `docs/reviews/accelerator-2026-12-10/difference.md`, section 6.

| ID | Address | Read for | Copy |
|---|---|---|---|
| P0 | `https://docs.catalyst.coop/robots.txt` | Whether the host may be read: it states content-signal terms, sets no signal and disallows nothing | `8fa3036c68bf` |
| P1 | `https://docs.catalyst.coop/pudl/en/latest/index.html.md` | What PUDL is, its sources, its checks, who uses and supports it | `e7f69805a96d` |
| P2 | `https://docs.catalyst.coop/pudl/en/latest/data_access.html.md` | Formats, versions, the viewer, the agent skill, Zenodo | `bea4f8afb5b9` |
| P3 | `https://docs.catalyst.coop/pudl/en/latest/release_notes.html.md` | The newest release and its note on 2027 | `e2b8ce8fed91` |
| P4 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/eia930.html.md` | EIA-930: its years, the CO2 data not yet integrated | `0880e2549797` |
| P5 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/eia860.html.md` | EIA-860 and 860M | `1acc613ecb3a` |
| P9 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/future_data.html.md` | The datasets PUDL names as targets | `a7ed61685593` |
| P10 | `https://docs.catalyst.coop/pudl/en/latest/LICENSE.html.md` | The MIT license | `ffbdcad6661b` |
| P12 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/epacems.html.md` | EPA CEMS and its years | `74830b5cf6a8` |
| P15 | `https://docs.catalyst.coop/pudl/en/latest/citations_media/how_to_cite_pudl.html.md` | How to cite; the data's license | `a9094329640c` |
| P16 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/eia861.html.md` | EIA-861 | `c0eac502177f` |
| P17 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/eia923.html.md` | EIA-923 | `f0b4bf732533` |
| P18 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/eiaapi.html.md` | What PUDL takes from EIA's bulk API | `521644bf0e1b` |
| S0 | `https://sustainability-accelerator.stanford.edu/robots.txt` | Whether the host may be read: disallows nothing | `0f7f662636af` |
| S1 | `https://sustainability-accelerator.stanford.edu/project/data-commons-climate-energy-and-sustainability/` | The Stanford Data Commons, a second project of the same cohort | `62fef6eb81f8` |
| S3 | `https://sustainability-accelerator.stanford.edu/sdss_project-sitemap.xml` | The list of the Accelerator's project pages | `d0a3a6dca2f1` |
| S5 | `https://sustainability-accelerator.stanford.edu/project/integrated-platform-grid-reliability-affordability-and-sustainability/` | The grid platform | `3ae02c37125f` |

Grid Status's two pages read again that day are rows G2 and G4 of section 8.1 at the same addresses; the copies of 10 December are `637fad729cae` and `542ff5fec252`.

### 8.6 Pages read on 10 December 2026 (section 3d, and the note on Electricity Maps in section 3c)

Fetched between 09:01 and 09:22 UTC on 10 December 2026, 22 requests in all, each host's robots file first. The whole list, with Electricity Maps' pages and what could not be read (its API documentation answered 403 to a plain request and was not pushed through), is in `docs/reviews/accelerator-2026-12-10/difference.md`, sections 7.5 and 7.6. The markers [H3], [H7] and [H9] in section 3d are these rows; markers beginning with E in sections 3 and 6.2 are still those of section 8.1.

| ID | Address | Read for | Copy |
|---|---|---|---|
| H0 | `https://www.eia.gov/robots.txt` | Whether the host may be read: its electricity and open data pages are not among the paths it disallows | `0e3264650ea9` |
| H3 | `https://www.eia.gov/opendata/` | The open data page: the API route for hourly balancing authority data, the bulk files, "free of charge" | `a3103bddc4d0` |
| H7 | `https://www.eia.gov/electricity/930-content/about.html` | "About the EIA-930 data": the data elements, their timing, the emissions method, the downloads | `3f99228141fd` |
| H9 | `https://www.eia.gov/electricity/930-content/notes-sources/all-visuals.html` | The source line and disclaimer under every chart | `1065016a6a73` |

### 8.7 Pages read on 11 December 2026 (sections 1a and 3e)

Fetched between 21:21 and 21:29 UTC on 11 December 2026, 19 requests in all, each host's robots file first (raw.githubusercontent.com has none: section 8.2). "Copy" is the first twelve characters of the SHA-256 of the copy kept during the session (in the folder runs/c895/pages, which git ignores: the copies are the publishers' text and are not republished here). An ID already used in sections 8.1 or 8.5 names the same address, read again. The same list, with what each page was read for in `docs/architecture/three-phases.md`, is that document's section 6. Electricity Maps' pages and EIA's were not read again: section 1a's cells for them rest on the readings of sections 8.1 and 8.6.

| ID | Address | Read for | Copy |
|---|---|---|---|
| P0 | `https://docs.catalyst.coop/robots.txt` | Whether the host may be read: it disallows nothing | `8fa3036c68bf` |
| P1 | `https://docs.catalyst.coop/pudl/en/latest/index.html.md` | Unchanged since 10 December (same hash) | `e7f69805a96d` |
| P2 | `https://docs.catalyst.coop/pudl/en/latest/data_access.html.md` | The agent skill; unchanged since 10 December (same hash) | `bea4f8afb5b9` |
| P3 | `https://docs.catalyst.coop/pudl/en/latest/release_notes.html.md` | The newest release | `fa77a5d934b1` |
| P9 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/future_data.html.md` | Unchanged since 10 December (same hash) | `a7ed61685593` |
| P15 | `https://docs.catalyst.coop/pudl/en/latest/citations_media/how_to_cite_pudl.html.md` | Unchanged since 10 December (same hash) | `a9094329640c` |
| G1 | `https://www.gridstatus.io/robots.txt` | Whether the host may be read: it disallows nothing | `542aa08826bf` |
| G2 | `https://www.gridstatus.io/llms.txt` | The MCP server, the API, the documentation search; unchanged since 10 December (same hash) | `637fad729cae` |
| G3 | `https://docs.gridstatus.io/robots.txt` | Whether the host may be read: it allows every path | `b4790d0e0dc9` |
| G4 | `https://docs.gridstatus.io/llms.txt` | The index of its documentation | `ae7af024b488` |
| G8 | `https://docs.gridstatus.io/data/data-catalog.md` | The catalog's annotations for each dataset | `3fa302a24688` |
| G9 | `https://docs.gridstatus.io/monitor/insights-feed.md` | Who writes the Insights | `15efa4f5e65f` |
| G11 | `https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md` | The open-source library against the hosted service | `53f659e4927a` |
| G12 | `https://docs.gridstatus.io/developers/ai-agents/mcp-server.md` | The hosted MCP server: what it does, its tools, its access | `9a0f61ae7da0` |
| G13 | `https://docs.gridstatus.io/developers/guides/recipes.md` | Its worked examples of analysis | `ccb533e2aceb` |
| S0 | `https://sustainability-accelerator.stanford.edu/robots.txt` | Whether the host may be read: it disallows nothing | `0f7f662636af` |
| S1 | `https://sustainability-accelerator.stanford.edu/project/data-commons-climate-energy-and-sustainability/` | The Stanford Data Commons | `61f49ae99f44` |
| S3 | `https://sustainability-accelerator.stanford.edu/sdss_project-sitemap.xml` | The list of project pages; unchanged since 10 December (same hash) | `d0a3a6dca2f1` |
| S5 | `https://sustainability-accelerator.stanford.edu/project/integrated-platform-grid-reliability-affordability-and-sustainability/` | The grid platform; its text as quoted in section 3b.1 | `b75f7fa5e2ea` |
