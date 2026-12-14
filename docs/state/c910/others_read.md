# Six other projects, read on 14 December 2026 (chain 910)

A reader's notes for `docs/accelerator/evidence_2026-12-14.md`. Plain facts with the address each was read at. No ERW counts are given here.

## 0. How this was read, and four things for the owner's ruling

- **When.** Every page below was requested on 14 December 2026 between about 11:15 and 11:30 UTC (the log's first row is 11:20:30, its last 11:26:40; the robots files came just before). "Read today" in this file means that window.
- **How.** A plain `curl` request with a generic client name ("Mozilla/5.0 (compatible; research reader)"), no cookie, no login, no form, one second between requests. 83 requests are in `runs/c910/fetch_log.txt` (time, file, status, bytes, final address, first 12 characters of the SHA-256); 19 more were robots files fetched before the log began. Eight web searches were run (listed in section 8). No model API was called.
- **Copies.** The fetched pages are in `runs/c910/pages/` (git ignores `runs/`). They are the publishers' text and are not republished here. The scripts are `runs/c910/fetch.sh`, `runs/c910/totext.py` and `runs/c910/pdftext.py`.
- **Quotation marks** hold a page's own words. Where a page's sentence held a long dash, the quotation stops before it or a sentence without one was chosen (this repository writes none).
- **"Same copy"** means the hash equals the one `docs/positioning.md` section 8.5 or 8.7 records for 10 or 11 December 2026.
- **"Not found"** means not found on the pages read today, which each section lists. Every project has more pages than were read.

**Four things a person should rule on. The first changed what this file says.**

1. **Halcyon's terms forbid the way its pages were fetched.** Its robots file allows the pages; its Terms of Use (last updated July 2026, `https://halcyon.io/terms-of-service`) say a user agrees not to "Attempt to access or search the Services or download content from the Services using any engine, software, tool, agent, device or mechanism (including spiders, robots, crawlers, data mining tools or the like) other than the software and/or search agents provided by Halcyon or other generally available third-party web browsers", and "the Services" include `https://halcyon.io/`. The robots file was read first, as the brief asked; the terms page was fetched in the same batch as nine other pages, so **eleven requests to `halcyon.io` and one to `app.halcyon.io` had been made by `curl` before that line was read** (list in section 7). No request was made to either host afterwards. The Halcyon section below quotes none of those copies: it rests on search results only, each marked so. The copies are still in `runs/c910/pages/halcyon_*`; whether they are used, or removed, is the owner's call.
2. **Grid Status's terms restrict the purpose of use.** Its Terms of Use (last updated April 2nd, 2026, `https://www.gridstatus.io/legal/terms_of_use.pdf`) cover "the Grid Status website, API, and proprietary database" and say a user may not "Access or use of the Services for purposes of competitive analysis of the Data, the development, provision, or use of a competing service or product or any other purpose that is to Grid Status's detriment or commercial disadvantage". `docs/positioning.md` section 8.2 records that these terms had not been read before. Reading its public pages to describe its products is kept in this file; whether a side-by-side with the ERW falls under that line is for the owner.
3. **Modo Energy's terms.** Its Website Terms of Service (`https://modoenergy.com/website-terms-of-service`) say "you may not archive, cache, or mirror any Sites or portions of Sites", that a user "may download material from the Service and/or make one print copy for your own personal, noncommercial use", and "You may not recirculate, redistribute or publish the analysis and presentation included in the Service without Modo's prior written consent." Its robots file allows every agent and names AI agents. Copies of 17 of its pages and files (14 from `modoenergy.com`, 3 from its two documentation hosts) sit in `runs/c910/pages/modo_*`. Only short product descriptions are quoted below, none of its analysis.
4. **Ask the Grid's usage policy.** `https://askthegrid.com/usage-policy` (last updated October 30, 2026) asks users to "use our API, MCP server, or data delivery interfaces for automated access and bulk downloads, within your plan and agreement, rather than scraping or crawling the website". Its robots file allows a general agent every page outside the listed account paths and query strings, and its `llms.txt` has a section "Access for AI agents". After the robots file, thirteen pages were requested, each one a page that file, the home page or the sitemap names, none under a disallowed path, none with a query string. A decision made without a human: that is a reading, not a crawl. No further request should be made without a ruling.

## 1. Hosts

| Host | robots.txt (address, what it says for a general reader agent, date) | Terms (address, the line that bears on reading the public pages) | Pages read |
|---|---|---|---|
| `catalyst.coop` | `https://catalyst.coop/robots.txt`: `User-agent: *` with an empty `Disallow:`. Every path open. 14 December 2026 | Not found: the home page, `/pudl/` and `/data/` carry no terms or privacy link | 4: `/`, `/pudl/`, `/data/`, `/sitemap_index.xml` |
| `docs.catalyst.coop` | `https://docs.catalyst.coop/robots.txt`: only a comment block of "content signals" (search, ai-input, ai-train); no signal is set and no path is disallowed. 14 December 2026 | Not found as a page. The robots file opens: "As a condition of accessing this website, you agree to abide by the following content signals", and, with no signal set, "the website operator neither grants nor restricts permission via content signal". Data license on `how_to_cite_pudl`: CC-BY-4.0 | 5 markdown pages, and the page `catalystcoop-pudl.readthedocs.io` redirects to |
| `catalystcoop-pudl.readthedocs.io` | `https://catalystcoop-pudl.readthedocs.io/robots.txt`: disallows eight hidden old versions (`/en/v0.1.0/` to `/en/v0.6.0/`). 14 December 2026 | Not looked for: the host redirects to `docs.catalyst.coop` | 1: `/`, which redirected to `https://docs.catalyst.coop/pudl/en/nightly/` |
| `data.catalyst.coop` | `https://data.catalyst.coop/robots.txt`: the same content-signal comment block, nothing disallowed. 14 December 2026 | No terms page found. `https://data.catalyst.coop/privacy-policy`: "We require registration for the data viewer portion of our site so that we can contact you to resolve problems with excessive or abnormal usage patterns." | 3: `/`, `/dashboards`, `/privacy-policy`. No table preview was opened |
| `raw.githubusercontent.com` | `https://raw.githubusercontent.com/robots.txt`: HTTP 404, the host has none. (`https://github.com/robots.txt` was read, 30,190 bytes; no page of `github.com` was requested.) 14 December 2026 | `https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies`: "Researchers may use public, non-personal information from the Service for research purposes, only if any publications resulting from that research are open access." | 3 files: PUDL's `README.rst`, the `agent-skills` `README.md`, the `gridstatus` `README.md`. One 404 (`agent-skills/main/skills/pudl/README.md`) |
| `docs.github.com` | `https://docs.github.com/robots.txt`: the single line `User-agent: *`. 14 December 2026 | The page above is its own | 1: the acceptable use policies |
| `www.gridstatus.io` | `https://www.gridstatus.io/robots.txt`: `User-agent: *`, empty `Disallow:`; it points agents at `llms.txt` and an AI plugin manifest. 14 December 2026 | `https://www.gridstatus.io/legal/terms_of_use.pdf`, "Last Updated: April 2nd, 2026": see item 2 of section 0. Also: "BY ACCESSING OR USING ... THE SERVICES, YOU HAVE ACCEPTED THE TERMS" | 11: `/`, `/llms.txt`, `/pricing`, `/platform`, `/platform/mcp`, `/platform/insights`, `/data`, `/about`, the terms PDF, `/sitemap.xml`, `/sitemaps/whats-new.xml`; and `/whats-new` by redirect |
| `docs.gridstatus.io` | `https://docs.gridstatus.io/robots.txt`: `Content-Signal: ai-train=yes, search=yes, ai-input=yes`, `Allow: /`. 14 December 2026 | Not found on this host; the terms above name "the Grid Status website" | 4: `/llms.txt` and three markdown pages; `/changelog.md` redirected to `www.gridstatus.io/whats-new` |
| `blog.gridstatus.io`, `opensource.gridstatus.io` | Both read on 14 December 2026: the blog disallows `/ghost/`, `/email/` and four service paths; the library's documentation disallows one hidden version | Not looked for | None |
| `sustainability-accelerator.stanford.edu` | `https://sustainability-accelerator.stanford.edu/robots.txt`: `User-agent: *`, empty `Disallow:`. 14 December 2026 | The page footer links `https://www.stanford.edu/site/terms/`: "User may download material from the Sites only for User's own personal, non-commercial use. User may not otherwise copy, reproduce, retransmit, distribute, publish, commercially exploit or otherwise transfer any material." | 6: the project page, the Data Commons project page, the cohort page, the news list, two sitemaps |
| `www.stanford.edu` | `https://www.stanford.edu/robots.txt`: `Allow: /`; disallows `/search` and six internal paths. 14 December 2026 | Its own page, above | 1: the terms page (redirected to `/terms`) |
| `askthegrid.com` | `https://askthegrid.com/robots.txt` (35,159 bytes): for `User-Agent: *`, `Allow: /`; disallows `/account`, `/agent`, `/alerts`, `/api`, `/dashboard`, `/login`, `/signup`, `/settings` and 16 more paths, and every address with a query string (`Disallow: /*?*`) except shared links and listed directory pages. 21 AI agents are named, each with its own section; the first, GPTBot's, begins with the same lines, and the rest were not compared. 14 December 2026 | `https://askthegrid.com/terms` and `https://askthegrid.com/usage-policy`, both "Last updated October 30, 2026": see item 4 of section 0. Also: "do not take data out in bulk to build a competing product or train AI models" | 13 pages (section 5), all without a query string, none under a disallowed path |
| `modoenergy.com` | `https://modoenergy.com/robots.txt`: `User-Agent: *`, `Allow: /`; the same for GPTBot, ChatGPT-User, Google-Extended, PerplexityBot, ClaudeBot and anthropic-ai. 14 December 2026 | `https://modoenergy.com/website-terms-of-service`: see item 3 of section 0. Also: "You agree not to use, transfer, distribute, or dispose of any information contained in the Service in any manner that could compete with the business of Modo." | 14 (section 6), of which `/pricing` redirected to `/` |
| `developers.modoenergy.com` | `https://developers.modoenergy.com/robots.txt`: `Allow: /`; disallows `/login`, `/edit/`, `/changelogs/`, `/projects/`, `/images/` and five more; it names an `llms.txt`. 14 December 2026 | Not found on this host; Modo's terms cover "the websites that link to these TOS" | 2: `/llms.txt`, `/docs` (redirected to `/docs/getting-started`) |
| `docs.modoenergy.com` | `https://docs.modoenergy.com/robots.txt`: HTTP 404 (the site's own page came back), the host has none. 14 December 2026 | Not found on this host | 1: `/` |
| `halcyon.io` | `https://halcyon.io/robots.txt`: for `User-agent: *` it disallows `/_hcms/preview/`, two preference paths and two preview query strings; every public page is open. 14 December 2026 | `https://halcyon.io/terms-of-service`, "Last Updated: July 2026": see item 1 of section 0. **The terms forbid the fetch tool; robots does not** | 10 pages fetched before the terms were read (section 7). **None is quoted in this file** except the terms page, for this cell and for the company's name |
| `app.halcyon.io` | `https://app.halcyon.io/robots.txt` redirected to a login page: no robots file was served. 14 December 2026 | The same terms name this host | None |

## 2. PUDL (Catalyst Cooperative's Public Utility Data Liberation project)

Pages read on 14 December 2026:

| ID | Address | Copy | Against 10 and 11 December |
|---|---|---|---|
| P1 | `https://docs.catalyst.coop/pudl/en/latest/index.html.md` | `e7f69805a96d` | Same copy |
| P2 | `https://docs.catalyst.coop/pudl/en/latest/data_access.html.md` | `bea4f8afb5b9` | Same copy |
| P3 | `https://docs.catalyst.coop/pudl/en/latest/release_notes.html.md` | `fa77a5d934b1` | Same copy as 11 December |
| P9 | `https://docs.catalyst.coop/pudl/en/latest/data_sources/future_data.html.md` | `a7ed61685593` | Same copy |
| P15 | `https://docs.catalyst.coop/pudl/en/latest/citations_media/how_to_cite_pudl.html.md` | `a9094329640c` | Same copy |
| P20 | `https://catalyst.coop/` | `1c652d98c421` | Not read before |
| P21 | `https://catalyst.coop/pudl/` | `9c49bf4e931f` | Not read before |
| P22 | `https://catalyst.coop/data/` | `c6b751ee3926` | Not read before |
| P23 | `https://data.catalyst.coop/` (the data viewer's first page) | `ae7478988859` | Not read before |
| P24 | `https://data.catalyst.coop/dashboards` | `d7e78c43fa6b` | Not read before |
| P25 | `https://data.catalyst.coop/privacy-policy` | `f7b64b46957d` | Not read before |
| P26 | `https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/README.rst` | `68a6573a9e9d` | Not read before |
| P27 | `https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/README.md` | `b8b12d2c3d22` | Not read before |

**What changed since 11 December 2026.** Nothing on the five documentation pages: all five copies are the same. The newest release is still v2026.12.0. P20 to P27 are first readings, not changes.

### What it is (its own words)

- "PUDL (pronounced puddle) is a data processing pipeline created by Catalyst Cooperative that cleans, integrates, and standardizes some of the most widely used public energy datasets in the US." [P1]
- "The Public Utility Data Liberation project (PUDL) is a free energy database. It provides data from EIA, EPA, FERC and more" [P20]
- "The PUDL Project (pronounced puddle) is an open source data processing pipeline that makes US energy data easier to access and use programmatically." [P26]

### Phase 1

- **How many.** "PUDL has over 300 tables from over a dozen different datasets." [P23]. The README says its outputs "contain hundreds of tables" [P26]. The documentation index lists 23 data sources by name (counted here; the page gives no count) [P1].
- **Which publishers.** The viewer groups its sources by publisher: Census Bureau (1 source), EIA (7 sources), EPA (2 sources), FERC (3 sources), GridLab (1), NREL (1), PHMSA (1), SEC (1), USDA RUS (2), Vibrant Clean Energy (1) [P23]. The index also names FERC Forms 2, 6 and 60 as raw databases converted to SQLite [P1].
- **Which grids.** A grid operator's wholesale prices were not found among the 23 sources the index lists [P1]. Catalyst's page of data marks "ISO/RTO LMP (future)" [P22]. EIA Form 930, hourly balancing authority operations, is a source [P1].
- **How current.** v2026.12.0 of 2026-12-08: "a regular monthly PUDL data release, primarily motivated by updating the EIA-860M monthly data through October 2026". The same notes: EIA-930 "through December 2026", EPA CEMS "through October 2026", EIA-191 and the EIA bulk API "through September 2026", EIA-176 with 2025 data [P3]. A nightly build "is updated most weekday mornings" [P2].
- **What it does to the data.** A listed set of cleaning steps, among them "Converting local timestamps to UTC", "Inferring Plant IDs which link records across many years of FERC Form 1 data" and "Inferring linkages between FERC and EIA Plants and Utilities." [P1]
- **Checks.** "We have a growing collection of data validation test cases that we run after every nightly build to avoid publishing data with known issues." [P1]
- **How released.** "We assign a version number to our quarterly data releases"; stable releases "are archived for long-term access"; "Nightly builds are not archived and can't be cited." [P2]. "Due to reduced funding, 2027 will return to quarterly releases only." [P3]
- **License.** "All PUDL data is published under the Creative Commons Attribution 4.0 International (CC-BY-4.0) license, which requires attribution. All PUDL code is published under the MIT License" [P15].
- **Raw inputs.** Archived on Zenodo; "all are assigned a unique DOI" [P1].
- **Size.** "the full PUDL DuckDB database (9 GB)"; "Even as Parquet the EQR is close to 100 GB" [P2].

### Phase 2

- **A DOI for each release.** "Every versioned PUDL release is archived permanently on Zenodo with its own DOI." The page's example cites v2026.11.0 at `https://doi.org/10.5281/zenodo.24119965` [P15].
- **Formats.** Parquet ("PUDL's primary output format"), a single `pudl.duckdb`, and SQLite, which "we will stop producing ... in 2027" [P2].
- **Free cloud storage.** "All PUDL data products are freely available in the AWS Open Data Registry including both stable and nightly outputs and multiple years of past stable releases." Parquet and DuckDB files "can be queried remotely"; the page gives examples in pandas, DuckDB, Polars and R [P2].
- **Machine-readable schema.** A "Frictionless Data Package v2 descriptor listing all PUDL Parquet tables with full column types, constraints, and foreign keys" [P2]. A data dictionary page is linked from P1 and P2 (not read today).
- **A viewer.** "flexible search of table metadata, live data preview with filtering and sorting, and CSV export of up to 5 million rows" [P2]. It asks for registration [P25].
- **Made for an AI assistant.** "Coding Agents (PUDL Agent Skill)": the skill teaches an agent to "discover which PUDL tables exist and what each table and column means", to "surface data-quality caveats and usage warnings recorded in the table metadata", and to load the Parquet outputs [P2]. Its repository calls the skills "experimental" and gives one install command per skill [P27].
- **An API, an MCP server, an `llms.txt`:** not found on the pages read (P1, P2, P20 to P27). Every documentation page has a markdown twin at `.html.md` (the form read here).

### Phase 3

- **Dashboards.** "Explore PUDL data with these interactive visualizations! More coming soon.": Plant Explorer, Utility Explorer, Rate Base & Sales Explorer [P24].
- **Analysis for hire.** "We also apply our data engineering and energy data skills to bespoke problems!" [P20]; "we are interested in performing those analyses for other organizations at very reasonable rates" [P21].
- **Worked examples.** A repository of example notebooks and Kaggle notebooks [P2].
- **Who uses it.** Ten organizations named, among them RMI, the ZERO Lab at Princeton University, PyPSA-USA and Energy Innovation; sustainers RMI and GridLab at "≥$25,000/year"; "four grants from the Alfred P. Sloan Foundation's Energy and Environment Program, in 2019, 2021, 2024, and 2026" and an NSF grant in 2024 [P1].
- **Question answering, an agent of its own, a decision tool, written findings:** not found on the pages read (P1, P2, P20 to P27).

### Where it is ahead of the ERW at each phase

- **Phase 1.** It publishes "over 300 tables" from the federal forms of ten publishers, with plants and utilities linked across years and between FERC and EIA, and validation run after every nightly build [P23] [P1].
- **Phase 1.** Every table is under one stated license, CC-BY-4.0 [P15].
- **Phase 1.** It archives its raw inputs, each version with a DOI [P1].
- **Phase 2.** Every stable release of the whole dataset has a DOI, monthly in 2026 and quarterly from 2027 [P15] [P3].
- **Phase 2.** Its files can be queried in place from free cloud storage, with no account, in four languages' examples [P2].
- **Phase 2.** It ships an agent skill an outside AI coding agent can install today [P2] [P27].
- **Phase 3.** Three public dashboards and a named list of ten organizations using it [P24] [P1]. Nothing else at this phase was found.

## 3. Grid Status

Pages read on 14 December 2026:

| ID | Address | Copy | Against 10 and 11 December |
|---|---|---|---|
| G2 | `https://www.gridstatus.io/llms.txt` | `637fad729cae` | Same copy |
| G4 | `https://docs.gridstatus.io/llms.txt` | `ae7af024b488` | Same copy as 11 December |
| G8 | `https://docs.gridstatus.io/data/data-catalog.md` | `3fa302a24688` | Same copy as 11 December |
| G9 | `https://docs.gridstatus.io/monitor/insights-feed.md` | `15efa4f5e65f` | Same copy as 11 December |
| G11 | `https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md` | `53f659e4927a` | Same copy as 11 December |
| G12 | `https://docs.gridstatus.io/developers/ai-agents/mcp-server.md` | `9a0f61ae7da0` | Same copy as 11 December |
| G20 | `https://www.gridstatus.io/` | `452b8c690db9` | Answered HTTP 403 on 11 October; read today |
| G21 | `https://www.gridstatus.io/pricing` | `b3c7f218dfa9` | Unreadable on 11 October; read today |
| G22 | `https://www.gridstatus.io/platform/mcp` | `b853992f3dd7` | Not read before |
| G23 | `https://www.gridstatus.io/data` | `3a6fc7080b8e` | Not read before |
| G24 | `https://www.gridstatus.io/about` | `6a4889f6e3b3` | Not read before |
| G25 | `https://www.gridstatus.io/platform/insights` | `abd6de6f901e` | Not read before |
| G26 | `https://www.gridstatus.io/platform` | `9f0f882da52b` | Not read before |
| G27 | `https://www.gridstatus.io/legal/terms_of_use.pdf` | `0b555183bab1` | Not read before |
| G28 | `https://www.gridstatus.io/sitemaps/whats-new.xml` | `83082af9ae51` | Not read before |

**What changed since 11 December 2026.** The six pages read on 11 December are unchanged (same copies). What is new is what could be read: the home page, the pricing page and the terms, which `docs/positioning.md` section 8.2 lists as not read. They give counts and prices that document does not hold.

### What it is (its own words)

- "Power market data, analysis, and research for North American electricity markets." [G20, the page's description]
- "The energy data platform built for people who want to be the first to know what's happening in power markets." [G20]
- "We're building a modern and open data analytics platform for the energy industry. Our mission is to provide accessible, actionable energy data to accelerate the energy transition." [G24]

### Phase 1

- **How many datasets.** "Uncover hidden market signals using over 500 datasets across all North American ISOs." [G20]. "550+ Energy Datasets including historical and proprietary data across ISOs" and "The catalog covers more than 550 datasets." [G21]. The two pages differ: over 500, and more than 550.
- **Which grids.** "North American ISOs (CAISO, ERCOT, MISO, PJM, NYISO, ISO-NE, SPP, IESO, AESO) and the EIA" [G2]. The home page's price panel lists CAISO, ERCOT, MISO, NYISO, PJM, ISONE, SPP, AESO, IESO [G20]. The open-source library names the same nine "plus the U.S. EIA and EPA" [G11].
- **What kinds.** "locational marginal prices (LMP), load, generation and fuel mix, forecasts, interconnection queues" [G2]; ancillary service prices, outages, binding constraints [G23] [G20].
- **Nodes.** "30,000+ node database with lat/long for spatial, weather, & project analysis" [G21] [G23]. The documentation index says "the 75,000+ point database that powers the Nodal Price Map" [G4]. The two counts differ and count different things.
- **How current.** "Get market data as it becomes available" [G23]. The home page's sample code asks for `ercot_lmp_real_time_5_min` [G20]. No latency figure on the pages read today (the Snowflake page of 11 October, with its "1-2 minutes", was not read again).
- **How standard.** The hosted service: "Hosted data with consistent column names, timestamp formats, and DST handling"; the library: "Minimally processed data fetched directly from ISO, EIA, and EPA sources" [G11].
- **How released, what license.** By subscription under its Terms of Use: a "non-exclusive, non-sublicensable, and non-transferable license during the Term to use the Services for your internal use and for the purpose of creating Licensee Materials" [G27]. "You may create derivative works using our data and publish those publicly. In those cases, proper attribution is required (e.g., "Powered by Grid Status", "Data from Grid Status") with a link back to our site." [G21]. The library's license file was not read today.
- **Prices.** Three plans, Free, Professional and Enterprise, with no dollar figure on the page. Free: "API access to our 50 most popular datasets" and "Up to 250 API requests/month and 500,000 rows/month". Professional: "Up to 50,000,000 rows/month with unlimited requests". Enterprise: "Custom API Limits" [G21]. "We support customers who use 100s of millions of rows per month." [G21]
- **Customers.** "Trusted by 150+ teams across North American power markets" [G20]. The pricing page lists who it supports: traders, IPPs, asset developers, asset owners and operators, utilities, energy analysts, engineering and consulting [G21].

### Phase 2

- **How a dataset carries its source.** Each dataset page lists a Dataset ID, a "Source URL: the location of the underlying data at its source", a data frequency, a primary key, a time index column, an Updates tab ("changes made in chronological order, number of rows added, and type of update") and an Audit tab that "visualizes a dataset's data availability over time", "refreshed daily" [G8].
- **An API.** "OpenAPI specification: Complete machine-readable schema for the REST API served at https://api.gridstatus.io/v1." [G2]; a Python client, `gridstatusio` [G2] [G11].
- **A hosted MCP server.** "For AI agents: connect to the Grid Status MCP server at https://api.gridstatus.io/mcp (OAuth sign-in, no API key)." [G2]. It "lets AI assistants and coding agents search our datasets, query grid data, read Grid Status Insights, and more" [G12]. The page lists 14 tools by name (counted here), among them `gridstatus_run_sql`, which "Runs a read-only SQL query across datasets, for aggregates, rankings, and joins" [G12].
- **On every plan.** "Every plan, including Free. The assistant acts as you, so it sees the same datasets and features your plan includes." [G22]. "Use the Grid Status plugin in ChatGPT and Codex, or connect any client that supports remote MCP servers with OAuth sign-in, including Claude, Cursor, VS Code, GitHub Copilot, Windsurf, Zed, and Cline." [G22]
- **When it shipped.** The newest entry of the what's-new sitemap is `2026-11-23-launch-the-grid-status-mcp-server` [G28]. The what's-new page itself is drawn by script and gave no text.
- **Other surfaces for machines.** An `llms.txt` on both hosts, an AI plugin manifest, an "API catalog (RFC 9727)", an "AI Catalog", and "Ask the docs: Natural-language RAG search over the documentation" [G2].
- **Other delivery.** "Snowflake Marketplace" and "Bulk CSV Downloads: Download compressed CSV files from AWS S3", both add-ons to Enterprise [G23] [G21].
- **A versioned, citable release of the data, a DOI:** not found on the pages read (G2 to G28).

### Phase 3

- **Written analysis by people.** "Daily power market analysis from Grid Status." [G25]. "Each post is authored by our own Grid Status Markets team" [G9]. A weekly digest and a podcast, "Status Check" [G25].
- **Advisory calls.** "Meet with our Markets team on demand to discuss questions specific to your operations." [G21] [G25]
- **Tools for a decision.** "FTR Analysis: Evaluate paths and bids, track portfolio P&L, and see where competitors are taking positions." "Asset Monitoring: Track nodal prices, basis, and PPA price exposure across your assets." "ERCOT 12CP Monitor: Plan load reductions around potential coincident peaks." "Congestion Analysis: Compare nodal congestion, investigate binding constraints, and review upcoming transmission outages." [G26]. Forecast Analysis: "Compare forecasts with actual grid conditions." [G21]
- **Alerts and dashboards.** "SMS and email alerts for grid events"; "Build Custom Charts and dashboards" [G21].
- **Through the user's own assistant.** The MCP page's examples: "How did ERCOT load compare with its forecast yesterday?" and "How did markets settle for my portfolio this week?" [G22].
- **An agent of its own that answers questions over the data, forecasts of its own, a finding with a file that reproduces it:** not found on the pages read (G2 to G28). "Ask the docs" answers over the documentation [G2].

### Where it is ahead of the ERW at each phase

- **Phase 1.** It covers nine grid operators, with PJM, MISO, NYISO, ISO-NE and two Canadian grids among them, and the EIA [G2] [G20].
- **Phase 1.** "over 500 datasets" [G20], "more than 550" [G21], with real-time five-minute prices in its sample code [G20] and a "30,000+ node database" [G21].
- **Phase 1.** A free plan with API access to "our 50 most popular datasets" [G21].
- **Phase 2.** A public REST API with an OpenAPI specification and a Python client [G2].
- **Phase 2.** A hosted MCP server, on every plan including Free, listed as a plugin in ChatGPT and Codex, with read-only SQL across datasets [G12] [G22].
- **Phase 2.** For each dataset a source URL, a primary key, an update log and a daily availability audit, in a public catalog [G8].
- **Phase 3.** Daily analysis written by a Markets team, with advisory calls [G25] [G9].
- **Phase 3.** Working tools for traders and asset operators: FTR analysis, congestion analysis, asset monitoring with PPA exposure, a coincident-peak monitor, alerts by SMS and e-mail [G26] [G21].
- **Standing.** "150+ teams" [G20], three named customer quotations [G20], a team of 15 named on its page [G24].

## 4. The Stanford integrated platform for grid reliability, affordability and sustainability

Pages read on 14 December 2026:

| ID | Address | Copy | Against 10 and 11 December |
|---|---|---|---|
| S5 | `https://sustainability-accelerator.stanford.edu/project/integrated-platform-grid-reliability-affordability-and-sustainability/` | `c4a026debd12` | The hash differs from 10 December (`3ae02c37125f`). The three paragraphs `docs/positioning.md` section 3b.1 quotes are in today's copy word for word. Which part of the page changed was not established: the earlier copy is not on this machine |
| S3 | `https://sustainability-accelerator.stanford.edu/sdss_project-sitemap.xml` | `d0a3a6dca2f1` | Same copy |
| S1 | `https://sustainability-accelerator.stanford.edu/project/data-commons-climate-energy-and-sustainability/` | `822aa2d32ad9` | The hash differs from 11 December (`61f49ae99f44`); what changed was not established |
| S6 | `https://sustainability-accelerator.stanford.edu/cohorts/electricity-and-grid-systems/` | `3781ea24b287` | Not read before |
| S7 | `https://sustainability-accelerator.stanford.edu/news-events/news/` | `7f2a0c6ccb5c` | Not read before |

**What changed since 11 December 2026.** No new fact. The project still has one page in the Accelerator's sitemap [S3]. Two searches (section 8) found no page newer than it and no address for the platform itself.

### What it is (its own words)

- Title: "An integrated platform for grid reliability, affordability, and sustainability", under "Electricity and grid systems Cohort" [S5].
- "This project is developing an integrated platform to help address three major challenges facing the U.S. electricity sector: rising demand, affordability pressures, and the need for a more reliable, resilient, and sustainable grid." [S5]
- "Despite growing interest in these issues, no existing tool provides a comprehensive view of grid performance across all of these dimensions." [S5]
- The page names a team of four (not repeated here: this repository names no person outside the ERW's team) [S5]. Its image is captioned "Conceptual visualization. Image credit: AI generated" [S5].
- The cohort page lists it with "Status: Active" [S6].

### Phase 1 (planned, in the page's future tense)

- "integrating data on electricity generation, transmission, outages, emissions, prices, weather, and demographic characteristics across the United States" [S5].
- "Over time, the project aims to expand globally" [S5].
- How many datasets, which publishers, which grids, how current, how released, what license: no count and no name on the pages read (S5, S6).

### Phase 2 (planned)

- "The platform will serve as a near-real-time visualization and decision-support tool" [S5].
- "By bringing these datasets together in a single interface, users will be able to explore how reliability, affordability, sustainability, and equity vary across regions and over time." [S5]
- A package, an API, a data dictionary, a release, anything for an AI assistant: not found on the pages read (S5, S6).

### Phase 3 (planned)

- "Beyond visualization, the platform will generate new metrics and insights, including estimates of electricity not served during outages and assessments of investments that can improve reliability, reduce costs, lower emissions, and strengthen resilience." [S5]
- For whom: "utilities, regulators, investors, policymakers, and communities" [S5].

### A second project of the same cohort

- "This project developed the Stanford Data Commons, an open-source platform that combines university data with Google's Data Commons to unlock sustainability research for public use. The platform allows users to query, visualize, and download datasets in real time on topics such as solar installations, air quality, and climate change projections." [S1]. The cohort page lists it with "Status: Graduated" [S6]. Its page names a spinout: "GridCARE launched as an independent company in 2024." [S1]

### Where it is ahead of the ERW at each phase

- **Nothing built is shown on the pages read.** The page is written in the future tense and gives no address for the platform, no dataset and no date [S5].
- **Phase 1, planned scope.** Outages, transmission and demographic characteristics are named as data it will integrate, and a global expansion as an aim [S5].
- **Phase 3, planned scope.** "estimates of electricity not served during outages", and equity across regions and over time [S5].
- **Standing.** It is a funded, active project of the Accelerator's electricity and grid systems cohort, with a named faculty team [S5] [S6].

## 5. Ask the Grid

**What the page with this name is, and whose.** `https://askthegrid.com/` is the site of a product named Ask the Grid, operated by Parisi Labs, Inc. Its terms: "These terms govern your use of Ask the Grid at askthegrid.com, including its API and integrations, operated by Parisi Labs, Inc." [A4]. Its footer: "© 2026 Parisi Labs, Inc.·Made in NYC" [A1]. Its About page: "Built by Parisi Labs. We build world models for physical industry, starting with energy." [A7]. It is a separate company's product. It is not a feature of PUDL, Grid Status, the Stanford platform, Modo Energy or Halcyon on any page read. Grid Status has a differently named thing, "Ask the docs", a search over its documentation [G2].

Pages read on 14 December 2026 (none had been read before):

| ID | Address | Copy |
|---|---|---|
| A1 | `https://askthegrid.com/` | `e19618892e3c` |
| A2 | `https://askthegrid.com/llms.txt` (177,709 bytes) | `b098b63cc24c` |
| A3 | `https://askthegrid.com/sitemap.xml` | `be531c7bc565` |
| A4 | `https://askthegrid.com/terms` | `f78455ca0b7f` |
| A5 | `https://askthegrid.com/usage-policy` | `f4528ae21a2c` |
| A6 | `https://askthegrid.com/pricing` | `b47c5a114f8f` |
| A7 | `https://askthegrid.com/about` | `a7d6daeb0d9d` |
| A8 | `https://askthegrid.com/mcp` | `3c950732b76d` |
| A9 | `https://askthegrid.com/platform/agent` | `34dbfb072308` |
| A10 | `https://askthegrid.com/platform/data` | `47bd994ffec4` |
| A11 | `https://askthegrid.com/help/the-agent.md` | `d77fca99a272` |
| A12 | `https://askthegrid.com/changelog` | `5fd59b28d355` |
| A13 | `https://askthegrid.com/wire` | `3171347c880a` |

It was found by search (section 8, searches 1 to 3). From a search result's summary, pages not read: a SourceForge listing and a Product Hunt listing describe it, and it has a ChatGPT plugin listed as "Explore US power markets".

### What it is (its own words)

- "Ask the Grid is an AI platform for power and energy professionals, with live maps of 25 North American grids, an agent that explains what changed and why, and forecasts of what comes next." [A1]
- "A live market map, original research desk, and source-aware agent for the physical power market." [A2]
- "Ask the Grid is a map-first explorer of public power-grid data with an AI agent that answers questions about it. It is provided for general information only." [A4]

### Phase 1

- **Counts, from the home page.** "25 North American grids, live", "100B+ rows of energy and infrastructure data", "629 datasets in the catalog", "15 map layers" [A1].
- **Which grids.** "ERCOT, NYISO, CAISO, PJM, MISO, ISO-NE, SPP, BPA, Duke Carolinas, Duke Progress East, Duke Progress West, Duke Florida, FPL, Southern, TVA, Baja California, AESO, IESO, CENACE, Hydro-Québec, BC Hydro, Manitoba Hydro, SaskPower, NB Power, and IESO Nova Scotia are live on the map. Grid Radar covers 14 of them. The asset directory covers seven of them." [A6]
- **How current.** "Live · public operator data · refreshes every minute" [A1]. Catalog rows give each dataset's cadence, for example "ERCOT LMP by Settlement Point: ERCOT · 5-minute (SCED)" [A2].
- **What kinds.** The catalog's ten groups: Prices, Ancillary Services, Congestion & Constraints, Load, Generation, Interchange, Outages & Grid Events, Infrastructure, Weather, Hydrology [A2]. Also a "U.S. data center database" with "location, county, operator, serving utility, development phases, disclosed MW, interconnection queue and docket references" and "Industrial large loads" profiles [A2]; interconnection queues [A2]; "Ninety US pipeline and storage systems" on the map since October 31, 2026 [A12]; "every energy case at the 50 state utility commissions, the ISOs, the NRC and the SEC" [A13].
- **Which publishers.** "Most of the grid data in Ask the Grid, such as demand, generation, prices, and transmission, is published by grid operators and other public sources, and we show where it comes from." [A4]. "The public service is built from public sources." [A5]
- **No fill-ins.** "Values are never modelled or synthesised: a missing feed renders an empty state." [A2]
- **How released, what license.** A free plan and an Enterprise plan. "Free ... $0 No card. No trial. It does not expire." "Dataset downloads are part of Enterprise." API keys on the free plan: "On request" [A6]. "Nothing in these terms stops you getting that data directly from its source, under the source's own terms. These terms protect our service: how we collect, clean, combine, and present the data, and our own forecasts, models, and analysis." [A4]. An open data license was not found on the pages read (A1 to A13).
- **How fast it grew, from its changelog.** October 10, 2026: "Canada and Mexico join the grid ... a North America view that holds all thirteen". October 16, 2026: "Duke, Florida and Southern join the grid". December 2, 2026: "The regulatory record joins the Energy Wire" [A12].

### Phase 2

- **Source and vintage on every field.** "Every field on an asset profile carries the source and vintage that established it, and readings that disagree across primary sources are shown as conflicts rather than reconciled into a single number." [A2]
- **Each dataset pinned to its source.** "Each of the 629 datasets in the catalog is pinned to a source of record, an exact table, and a key the same way." [A7]. "Every figure arrives with its source of record, its timestamp, and what the coverage misses." [A7]
- **From an answer to its table.** "Agent answers, charts and Radar widgets name the tables they read. Open the source and you see the table, who publishes it and how often it updates." The page's example shows Source "ERCOT NP7-803-M", Table `ercot.crr_auction_results`, Cadence and Grain [A10]. "Data is in early access." [A10]
- **A data dictionary for machines.** "Every dataset and category page has a plain-markdown twin at the canonical URL plus ".md"", and the dataset twins "carry the full query contract (grain, evidence class, aggregation rules, and cautions)" [A2].
- **An API.** "an OpenAPI document of exactly the operations your API key can call"; a catalog index, dataset metadata and a query endpoint under `/api/v1/datasets` [A2].
- **An MCP server.** `https://mcp.askthegrid.com/v1/global`; "OAuth 2.1 · Streamable HTTP"; the page's counters read "8 markets", "388 datasets", "17 typed tools", and its text says "across nine US power markets" (the page gives both eight and nine) [A8]. "Each answer names its dataset, its as-of time and the ISO publication behind it." [A8]. On the free plan [A6]. In "ChatGPT's plugin directory" since October 12, 2026 [A12], and offered for Microsoft 365 Copilot, Claude, Cursor and Codex [A8].
- **An `llms.txt`** with a section "Access for AI agents", address conventions, and the whole catalog [A2].
- **A versioned, citable release of the data, a DOI, a Python package:** not found on the pages read (A1 to A13).

### Phase 3

- **A question-answering agent.** "Ask the Grid searches its data catalog, queries the relevant datasets, performs calculations, and returns an answer with sources. It can also draw charts and move the map during an investigation." [A9]. Free: "The grid agent, 40 questions an hour, with cited sources" [A6].
- **Checking an answer.** "Open the sources and the execution trace to inspect what the agent read. Answers preserve the market, time, units, and the distinction between observations and forecasts." [A9]. "Expand Worked through N steps to review each lookup and result." [A11]
- **Network studies.** "Upload a compatible PSS/E RAW or RAWX case and ask the agent to test it. Integrated AC and DC power-flow solvers turn a proposed injection, demand change or branch outage into numerical results beside the answer." "A case study does not establish interconnection approval or dynamic stability." [A9]
- **Forecasts of its own.** "Metis 1 Preview forecasts the full distribution of what power could cost at a location" [A1]; free at "trading hubs and load zones", every supported node on Enterprise [A6]; a public accuracy view, "error versus baseline, direction, range coverage, spike record and forecast vintage" [A2].
- **Decisions it names.** "Investigate a price move, check a forecast, or screen a candidate site with the agent." For data centers and large loads: "Can this site get power, how much, how soon, and at what price?" [A1]. "Projects is in early access: your project's documents, checked against the grid." [A1]
- **Monitoring and writing.** Grid Radar, alerts "by email, SMS, Slack, and Microsoft Teams", scheduled briefings and reports, the "Energy Wire" news and regulatory feed, and "Stories" [A6] [A2] [A13].
- **Its own caution.** "The agent's answers and the grid data may be incomplete, delayed, or wrong." "The service informs decisions; it does not make them." [A4] [A5]
- **A published test of the agent's answers (a question set with scores):** not found on the pages read (A1 to A13). Forecast scoring is public [A2].

### Where it is ahead of the ERW at each phase

- **Phase 1.** "25 North American grids, live", with PJM, MISO, NYISO and ISO-NE among them, and grids of Canada and Mexico [A1] [A6].
- **Phase 1.** "629 datasets in the catalog" and "100B+ rows", refreshed "every minute" on the live view [A1].
- **Phase 1.** Assets beside prices: a data center database, large loads, queues, pipelines, and regulatory cases at "the 50 state utility commissions" [A2] [A12] [A13].
- **Phase 2.** A public API, an MCP server on the free plan with "17 typed tools", a ChatGPT plugin, and a 177,709-byte `llms.txt` [A2] [A8] [A6].
- **Phase 2.** A machine-readable query contract for each dataset ("grain, evidence class, aggregation rules, and cautions") and conflicts between sources shown, not reconciled [A2].
- **Phase 3.** A question-answering agent open to anyone with a free account, 40 questions an hour, with an execution trace [A6] [A9].
- **Phase 3.** Probabilistic price forecasts of its own with public scoring, and AC and DC power-flow studies on an uploaded network case [A1] [A2] [A9].
- **Phase 3.** Alerts, scheduled briefings, a news and regulatory feed, and an enterprise offer with SSO and private deployment [A6].

## 6. Modo Energy

Pages read on 14 December 2026 (none had been read before):

| ID | Address | Copy |
|---|---|---|
| M1 | `https://modoenergy.com/` | `3cef57cc3b7a` |
| M2 | `https://modoenergy.com/llms.txt` | `78a5f59a510d` |
| M3 | `https://modoenergy.com/sitemap.xml` | `6a7a0568eb31` |
| M5 | `https://modoenergy.com/product` | `f76c3fefe72f` |
| M6 | `https://modoenergy.com/product/ko` | `841ee72007c4` |
| M7 | `https://modoenergy.com/product/forecasts` | `e4a0731480d2` |
| M8 | `https://modoenergy.com/product/benchmarks` | `f53e494e4670` |
| M9 | `https://modoenergy.com/product/insights` | `c4d7cef8b865` |
| M10 | `https://modoenergy.com/solutions/data-centers` | `76114001454d` |
| M11 | `https://modoenergy.com/website-terms-of-service` | `7ed76d839a9f` |
| M14 | `https://developers.modoenergy.com/llms.txt` | `57eec718168b` |
| M15 | `https://developers.modoenergy.com/docs/getting-started` | `2183cdf301e8` |
| M16 | `https://docs.modoenergy.com/` | `bd1c18806a68` |

Also fetched and not relied on: `/public-indices` (drawn by script, headings only), `/releases`, `/research/us`. `/pricing` redirected to the home page, and no pricing address was found in the sitemap [M3].

### What it is (its own words)

- "Modo Energy is AI designed for teams building, financing, and operating the energy transition. Modo Energy provides market intelligence for battery storage, solar, and wind assets, including revenue benchmarks, bankable forecasts, analyst research, and Ko, our AI analyst." [M2]
- "Institutional benchmarks, bankable forecasts, and analyst research for energy investors, lenders, and developers." [M1, the page's description]

### Phase 1

- **Which markets.** "Markets covered: Great Britain; Europe (Ireland, Germany, France, Spain, Italy, Poland); USA (ERCOT, PJM, CAISO, NYISO, ISO-NE, MISO, SPP); and Australia (NEM, WEM)." [M2]. The benchmarks page lists 20 markets by name (counted here), the seven US ones among them [M8].
- **How many datasets.** No count on the pages read. The API index runs to 295 lines of guides and endpoints (counted here) [M14].
- **What kinds.** Asset databases ("A database of every GB BESS asset that Modo Energy tracks"), asset revenues by stream, wholesale prices ("ALL of the Day ahead and intraday auction clearing prices for GB and Europe") [M14]; interconnection queues "for wind, solar, storage and large loads" [M5].
- **Whose data.** "a single API that brings together all the energy data you need - across free, paid and Modo proprietary data" [M15].
- **How released, what license.** By account. "Free access to Modo Energy." "Access all Indices & Benchmarks in the Modo Energy terminal for free" [M5] [M8]. Subscriptions run under a separate agreement [M11]. The site's terms: "The Service and the information contained therein may not be used to construct a database of any kind." [M11]. No price on the pages read.
- **Who uses it.** "More than 30,000 professionals at the world's leading energy investors, lenders, traders and developers use Modo Energy." [M5]. "Our team is made up of more than 70 power market analysts, data scientists, and engineers." [M1]

### Phase 2

- **An API with documentation.** "All the data on the Modo Energy platform is available on our API." Requests go to `api.modoenergy.com` with a token [M15]. The documentation tells agents: "For AI agents: the docs index is at https://developers.modoenergy.com/llms.txt. Append .md to any documentation page URL to get its markdown version." [M15]
- **MCP.** "Ko answers questions using benchmarks, forecasts and analyst insights built by our power market experts. Use it in the Modo Energy Terminal, or through MCP in Claude, ChatGPT and the tools your team already uses." [M5]. "Modo Energy AI is now listed in the Claude, ChatGPT, and Microsoft Copilot directories." (dated 25 Nov 2026) [M5]
- **Published methods, versioned.** A "Modelling Hub" with versions "Oct 2026", "July 2026", "Apr 2026", "Jan 2026", "Oct 2025": "This documentation hub aims to provide full transparency on the workings of our models, their inputs, and the assumptions made in their ongoing development." [M16]. "Every benchmark is built on a published, fully reconstructable methodology" [M8].
- **A regulated benchmark.** "Modo Energy (Benchmarking) Ltd is authorised and regulated by the Financial Conduct Authority (Firm no. 1042606)"; "IOSCO Aligned"; "SOC 2 Type II"; "ISO 27001" [M1].
- **How an answer carries its source.** Ko works "citing every answer back to the knowledge built by Modo Energy's power market experts" [M6]. "Every insight is traceable to its source, its author, and the data behind it." [M9]
- **An `llms.txt`** on both hosts [M2] [M14]; a robots file that allows AI agents by name (section 1).
- **A versioned release of the data, a DOI, an open license:** not found on the pages read (M1 to M16).

### Phase 3

- **An AI analyst.** "Ko: Modo Energy's AI analyst. Ask natural-language questions about markets, assets, or strategy and get cited, data-backed answers." [M2]. "Ko is free to try for your whole team" [M1]. Its stated division of work: "Our analysts build the foundation", "Ko runs them", "You make the call" [M6].
- **Forecasts used in financing.** "Modo Energy's curves have priced $3.5Bn+ of transactions and underwritten 5 GW+ of assets." "12+ Tier-one lenders and sponsors". The page adds: "Transaction volume is estimated using Modo Energy's Capex benchmark and does not represent a reported market figure." [M7]
- **A large-load tool.** "Enter a location, load size, connection voltage and utility tariff to see the all-in cost of power per MWh." "Add on-site batteries, solar or wind, or make part of the load curtailable, and compare the cost of each set-up." [M10]
- **Benchmarks and indices.** "Independent, transparent indices used to benchmark performance, settle contracts and price risk" [M8]; index licensing "for cash-settled derivatives, commercial contracts and data" [M2]; "Build a custom index" [M5].
- **Written research.** "Real research, written by power market experts on the ground in every market we cover." [M9]. "Written by our power market experts, cited by Bloomberg, the FT & the Wall Street Journal." [M1]. A weekly podcast and newsletter [M2].
- **Advisory.** "from market entry and commercial due diligence to custom revenue modelling and performance benchmarking" [M2].
- **A published test of Ko's answers:** not found on the pages read (M1 to M16).

### Where it is ahead of the ERW at each phase

- **Phase 1.** All seven US organized markets are named as covered, with Great Britain, six European countries and Australia [M2].
- **Phase 1.** Asset-level revenue data for batteries and its own benchmark indices [M14] [M8].
- **Phase 2.** A public API, MCP access listed in the Claude, ChatGPT and Microsoft Copilot directories, and an `llms.txt` on both hosts [M15] [M5] [M2].
- **Phase 2.** Methods published and versioned by quarter, and benchmarks administered under the UK's financial regulator [M16] [M1].
- **Phase 3.** An AI analyst in production, free to try, used through MCP [M2] [M5].
- **Phase 3.** Revenue forecasts that lenders have used to size debt, with four named transactions on the page [M7].
- **Phase 3.** A large-load energy cost forecast with on-site generation scenarios [M10].
- **Phase 3.** A research team of "more than 70" and "more than 30,000 professionals" using it [M1] [M5].

## 7. Halcyon

**Which Halcyon.** The energy one is at `halcyon.io`. Its terms name the operator, "Halcyon Carbon Inc.", and describe "our dynamic search and inquiry platform covering navigation of complex governmental orders and regulations related to energy and related catalogued information, data products, and alert services" (`https://halcyon.io/terms-of-service`, read 14 December 2026).

**Why this section is thin.** Item 1 of section 0: the terms forbid reading the site with any tool but a browser. The requests below were made before that line was read. **Nothing in this section is quoted from them.** Every bullet under the phases is from a search result's summary, page not read, on 14 December 2026; the summaries are the search tool's wording, not the publisher's, so no quotation marks are used.

Requests made to `halcyon.io` before the terms were read (all HTTP 200 unless noted; copies in `runs/c910/pages/`, not quoted):

| Address | Copy |
|---|---|
| `https://halcyon.io/robots.txt` | (robots, section 1) |
| `https://halcyon.io/` | `d882acd57c0a` |
| `https://halcyon.io/sitemap.xml` | `ce13a89682f9` |
| `https://halcyon.io/llms.txt` (HTTP 404) | `0074f6ef3aeb` |
| `https://halcyon.io/api` | `aa223446fd0b` |
| `https://halcyon.io/data-subscriptions` | `43baba34feb6` |
| `https://halcyon.io/about` | `8dc16666cf54` |
| `https://halcyon.io/terms-of-service` | `3bb8e8c1c561` |
| `https://halcyon.io/large-load-tariff-tracker` | `fd1744677aa1` |
| `https://halcyon.io/irp-explorer` | `673aac3d709b` |
| `https://halcyon.io/newsroom/halcyon-closes-21m-to-expand-energy-data-platform` | `5d9caf87370e` |

And `https://app.halcyon.io/robots.txt`, which redirected to a login page.

### What it is

- From a search result's summary, page not read (`https://utilitydive.com/press-release/20260315-halcyon-raises-21-million-series-a-to-bring-ai-powered-intelligence-to-the`, `https://www.businesswire.com/news/home/20260316032633/en/`): an AI platform for energy professionals with two offerings, a platform for natural-language search across regulatory filings and dockets with alerts, and data subscriptions.
- Its own words were not taken from its site (see above). One sentence of its terms page is quoted under "Which Halcyon".

### Phase 1

- From a search result's summary, page not read (the same press release): its catalog draws on all 50 US state public utility commissions, and on ISOs, RTOs and FERC.
- From a search result's summary, page not read (`https://halcyon.helpkit.so/halcyon-data-subscriptions/7ZbVkh1p5fGzMW9PACy5KK/intro-to-data-subscriptions/6XcWgtfgwPsHZMycHeNLY6`): its trackers include a Large Load Tariff Tracker, a Gas Power Plant Tracker, a BESS Tracker, a Rate Case Tracker, a New Substation Development Tracker and a FERC Large Load Show Cause Comparison; datasets refresh monthly.
- How many datasets or documents, how released, what license: no count in the search summaries.

### Phase 2

- From a search result's summary, page not read (the same help page): each dataset comes with source-linked citations back to the originating filings.
- An API, an MCP server, a package, an `llms.txt`: not established. Search 7 (section 8) asked for them and its summary found nothing. `https://halcyon.io/llms.txt` answered HTTP 404. The site's own pages were not used.

### Phase 3

- From a search result's summary, page not read (the press release above): natural-language search and questions over regulatory filings, and alerts on new developments.
- From a search result's summary, page not read (`https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf`, `https://www.ethree.com/halcyon-whitepaper/`): a Lawrence Berkeley National Laboratory study built its sample of 55 large-load tariffs mainly from Halcyon's tracker, and E3 published a white paper on large-load tariffs with it.

### Pricing and standing

- From a search result's summary, page not read (the help page above): a customer subscribes to one tracker or to All Access; access and pricing are by request; no price figure was found.
- From a search result's summary, page not read (`https://www.axios.com/pro/climate-deals/2026/03/16/halcyon-funding-21-million`, the press release above): a $21 million Series A in March 2026 led by Energize Capital; a $10.8 million seed round in 2024.

### Where it is ahead of the ERW at each phase

All from search results' summaries, pages not read; to be confirmed by a person in a browser before use.

- **Phase 1.** Regulatory filings and dockets of all 50 state commissions, FERC, ISOs and RTOs, as documents and as structured trackers (large-load tariffs, gas plants, batteries, rate cases, substations), refreshed monthly.
- **Phase 2.** Each tracker row cited back to the filing it came from.
- **Phase 3.** Natural-language questions over the filings and alerts, sold as a product; a national laboratory's study used its large-load tariff tracker as its main sample.
- **Standing.** About $32 million raised in two rounds.

## 8. Not found or not readable

Searches run on 14 December 2026 (the search tool's standard mode, US results):

1. `"Ask the Grid" energy AI assistant`
2. `"Ask the Grid" electricity grid data natural language questions`
3. `"AskTheGrid" OR "Ask the Grid" power market chatbot`
4. `Stanford "integrated platform for grid reliability, affordability, and sustainability" Sustainability Accelerator`
5. `Stanford [two surnames from the project page] grid platform reliability affordability sustainability "electricity not served" near-real-time visualization tool 2026`
6. `Halcyon energy AI platform regulatory filings data subscriptions large load tariff tracker pricing`
7. `Halcyon "AI platform for energy" halcyon.io API MCP Grids alerts search dockets sources FERC state commissions`
8. `Halcyon $21 million Series A energy regulatory data 50 state public utility commissions press release March 2026`

One line each:

- **Halcyon, everything its own site says:** not used. Its terms forbid the fetch tool (section 0, item 1). Its products, counts, API and prices need a person's reading in a browser, or the owner's ruling on the copies.
- **Halcyon's help center (`halcyon.helpkit.so`) and its press release:** not requested; known only from search summaries.
- **The Stanford platform's own address, its data sources by name, its license, its dates:** not found on S5 or S6, and not found by searches 4 and 5.
- **Whether the Stanford platform draws on PUDL, Grid Status or any named source:** not found on the pages read.
- **Grid Status's what's-new page:** `https://docs.gridstatus.io/changelog.md` redirected to `https://www.gridstatus.io/whats-new`, a 7,434-byte shell drawn by script; only its sitemap's entry names and dates were read [G28].
- **Grid Status's dollar prices:** no figure on the pricing page [G21].
- **Grid Status's library license, its Snowflake page, its rate-limit page, its blog:** not read today; `docs/positioning.md` holds the readings of 11 October.
- **Grid Status's data catalog application (`/datasets`):** not requested; the two counts are from the home and pricing pages.
- **PUDL's data dictionary and its table-by-table count:** not read today; "over 300 tables" is the viewer's own sentence [P23].
- **PUDL's agent skill's own README:** `https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/README.md` answered HTTP 404; the repository's top README was read instead [P27].
- **A terms-of-use page for `catalyst.coop` or `docs.catalyst.coop`:** not found; searched the home page, `/pudl/`, `/data/` and the viewer's footer.
- **Modo Energy's prices:** `/pricing` redirected to the home page; no price on the pages read.
- **Modo Energy's dataset count and its public indices page:** no count on the pages read; `/public-indices` is drawn by script and gave only headings.
- **Modo Energy's MCP documentation and Ko's limits:** not read; the product page says MCP exists and a release note says "3x Ko usage limits" without a figure [M5].
- **Ask the Grid's data catalog pages, its Stories (research), its forecast pages, its developer documentation, its enterprise page:** not requested, to keep the reading small (section 0, item 4); the catalog's groups and count are from `llms.txt` [A2].
- **Ask the Grid's customers:** the home page says "Used by teams at" and the names are images; no name was read.
- **Ask the Grid's listings on SourceForge and Product Hunt and its ChatGPT plugin page:** from search summaries only, pages not read.
- **A public page named "Ask the Grid" belonging to PUDL, Grid Status, Stanford, Modo Energy or Halcyon:** not found by searches 1 to 3 or on any page read.
- **For every project: a published accuracy test of its AI answers (a question set with scores):** not found on the pages read. Ask the Grid publishes scoring for its forecasts [A2].
