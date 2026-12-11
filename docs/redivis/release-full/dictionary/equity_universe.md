# `equity_universe`

One exchange-listed US company whose SEC industry code (SIC) is an energy code of the written rule (docs/methods/equities.md).

| | |
|---|---|
| Shape | entities ( family; tier source) |
| Keys | entity_id |
| Time | retrieved_at is when the SEC's list of tickers was read; vintage is that day (YYYYMMDD). |
| Span | 2026-11-30T02:00:47Z to 2026-11-30T02:00:47Z (snapshot) |
| Rows | 305 in the staged file; 307 in coverage.csv; 305 in the Redivis draft |
| Checked | draft = file; file 305 rows against coverage 307 (coverage's run 2026-11-30T02:00:47Z, to 2026-11-30T02:00:47Z; the file's run 2026-12-11T04:46:17Z, to 2026-11-30T02:00:47Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T04:46:17Z to 2026-12-11T04:46:17Z (each row's retrieved_at); header: Retrieved: 20261211T044617Z (UTC) by warehouse/connectors/sec_edgar.py; the tickers file https://www.sec.gov/files/company_tickers_exchange.json (518,671 bytes) |
| Revisions | A snapshot, replaced whole by each run (a company that leaves the list or an exchange leaves the table). |
| Staged from | this machine's warehouse/output |
| Units | none (no column carries a unit) |
| Publishers | U.S. Securities and Exchange Commission (SEC), EDGAR |
| Source | U.S. Securities and Exchange Commission (SEC), EDGAR, EDGAR: the list of tickers, each company's submissions and XBRL company facts, https://www.sec.gov/search-filings/edgar-application-programming-interfaces |
| License | public (the SEC's privacy and security policy: information on sec.gov is public information and may be copied or further distributed without the SEC's permission; cite the SEC as the source). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/equities.md |

## Cite

U.S. Securities and Exchange Commission (SEC), EDGAR. Via the Energy Research Warehouse (ERW), table `equity_universe`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Type: text. for example sec:0000003570, sec:0000004904, sec:0000007323; 307 distinct values (read 2026-11-27). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: company (read 2026-11-27). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example ABUNDIA GLOBAL IMPACT GROUP, INC., AES CORP, ALGONQUIN POWER & UTILITIES CORP.; 307 distinct values (read 2026-11-27). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AL, US-AR, US-AZ; 39 distinct values (read 2026-11-27). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: sec:edgar (read 2026-11-27). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://data.sec.gov/submissions/CIK0000003570.json, https://data.sec.gov/submissions/CIK0000004904.json, https://data.sec.gov/submissions/CIK0000007323.json; 307 distinct values (read 2026-11-27). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-27T02:35:05Z (read 2026-11-27). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: integer. values: 20261127 (read 2026-11-27). |
| `cik` | The SEC's ten-digit Central Index Key | none | Type: integer. lowest 3570, highest 2155396; 307 distinct values (read 2026-11-27). An empty cell: never blank. |
| `ticker` | The first ticker the SEC's list gives the company (its main listing) | none | Type: text. for example ACDC, AEE, AEP; 307 distinct values (read 2026-11-27). An empty cell: never blank. |
| `tickers` | Every ticker the SEC's list gives the company, separated by ; | none | Type: text. for example ACDC, AEE, AEP; 307 distinct values (read 2026-11-27). An empty cell: never blank. |
| `exchange` | The exchange of the listing (NYSE, Nasdaq, CBOE or TXSE) | none | Type: text. values: NYSE, Nasdaq, TXSE (read 2026-11-27). An empty cell: never blank. |
| `sic` | The SEC's four-digit Standard Industrial Classification code of the company | none | Type: integer. values: 1220, 1221, 1311, 1381, 1382, 1389, 2911, 3533, 3613, 4610, 4911, 4922, 4923, 4924, 4931, 4932, 4991 (read 2026-11-27). An empty cell: never blank. |
| `sic_label` | The SEC's words for the code | none | Type: text. values: Bituminous Coal & Lignite Surface Mining, Cogeneration Services & Small Power Producers, Crude Petroleum & Natural Gas, Drilling Oil & Gas Wells, Electric & Other Services Combined, Electric Services, Gas & Other Services Combined, Natural Gas Distribution, Natural Gas Transmisison & Distribution, Natural Gas Transmission, Oil & Gas Field Exploration Services, Oil & Gas Field Machinery & Equipment, Oil & Gas Field Services, NEC, Petroleum Refining, Pipe Lines (No Natural Gas), Silver Ores, Switchgear & Switchboard Apparatus (read 2026-11-27). An empty cell: blank when the SEC gives none. |
| `segments` | The segments the written rule puts the company in, separated by ; | none | Type: text. values: coal, exploration_production, grid_equipment, independent_power, integrated_oil_gas;refining, midstream_pipelines, midstream_pipelines;regulated_utilities, oilfield_services, regulated_utilities, regulated_utilities;independent_power (read 2026-11-27). An empty cell: never blank. |
| `segments_note` | Why a company is in two segments (its code names both) | none | Type: text. values: SIC 2911 (petroleum refining) does not separate integrated companies from refiners: in both, SIC 4911 (electric services) does not separate regulated utilities from independent producers: in both, SIC 4923 (gas transmission and distribution) is pipelines and local distribution together: in both, SIC 4924 (natural gas distribution) holds local gas distributors and the LNG exporters alike; the code does not separate them: in both (read 2026-11-27). An empty cell: blank when in one segment. |
| `directory_id` | The company_directory row of the same legal name (case, commas and periods aside) | none | Type: text. values: company:eia-11241, company:eia-12685, company:eia-13478, company:eia-14328, company:eia-17609, company:eia-18642, company:eia-20169, company:eia-5248, company:eia-54766, company:eia-5504, company:eia-55937, company:eia-57139, company:eia-61939, company:eia-67641, company:eia-7140, company:eia-814, company:nextera, company:sempra (read 2026-11-27). An empty cell: blank when no directory row has that exact name. |
| `state_of_incorporation` | The state or country of incorporation as the SEC writes it | none | Type: text. for example A0, A1, A4; 54 distinct values (read 2026-11-27). An empty cell: blank when the SEC gives none. |
| `fiscal_year_end` | The fiscal year's last month and day (MMDD) | none | Type: integer. values: 0103, 0331, 0430, 0630, 0930, 1031, 1226, 1231 (read 2026-11-27). An empty cell: blank when the SEC gives none. |
| `filer_category` | The SEC's filer category (large accelerated filer and so on) | none | Type: text. values: <br>Emerging growth company, Accelerated filer, Accelerated filer<br>Emerging growth company, Accelerated filer<br>Smaller reporting company, Accelerated filer<br>Smaller reporting company<br>Emerging growth company, Large Accelerated, Large accelerated filer, Non-accelerated filer, Non-accelerated filer<br>Emerging growth company, Non-accelerated filer<br>Smaller reporting company, Non-accelerated filer<br>Smaller reporting company<br>Emerging growth company (read 2026-11-27). An empty cell: blank when the SEC gives none. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/equity_universe.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
