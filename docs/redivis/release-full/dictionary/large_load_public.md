# `large_load_public`

One figure (megawatts or a duration) that a public document (a regulatory filing, an SEC filing, or an ERCOT or CAISO document) states about large loads for one entity, as a fact with a link and no quoted text.

| | |
|---|---|
| Shape | events (large family; tier model_extracted) |
| Keys | event_id |
| Time | event_date is the document's date (event_date_basis 'document'). |
| Span | 2024-05-01T00:00:00Z to 2026-09-30T00:00:00Z (event) |
| Rows | 341 in the staged file; 341 in coverage.csv; 341 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-14T09:42:52Z to 2026-10-14T09:42:52Z (each row's retrieved_at); header: Retrieved: 20261014T094252Z (UTC) by warehouse/derived/large_load_public.py; no request to anyone |
| Revisions | Rewritten whole by each run of the builder (warehouse/derived/large_load_public.py) from large_load_statements. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | utilities and operators, each row's own document (not listed one by one) |
| Source | Energy Research Warehouse (ERW), derived, The large-load statements whose source document is public, as facts with a link (warehouse/derived/large_load_public.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/large_load_public.md |
| License | public, by the owner's ruling of 14 October 2026 (session 272): facts with a link, no quoted text, each row resting on a document that is public by the rule of session 255 (docs/methods/large_load_public.md). Derived from an internal table, of which it keeps only those rows and those columns. ERW verdict: **public** (not settled (needs written permission by default); [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/large_load_public.md |

## Cite

Energy Research Warehouse (ERW), derived. The large-load statements whose source document is public, as facts with a link (warehouse/derived/large_load_public.py). Via the Energy Research Warehouse (ERW), table `large_load_public`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Type: text. for example llpub:00c050e1541571db, llpub:02493cc33ad7e869, llpub:0326c00e3ddc209c; 341 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2024-05-01, latest 2026-09-30; 85 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always large_load_statement. Type: text. values: large_load_statement (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The entity, as the statements table names it. Type: text. for example AES Indiana, Amazon Data Services, Inc. (about Dominion Energy Virginia), Ameren Missouri (Union Electric Company); 67 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Megawatts on a row_kind mw row. Unit: MW. Type: number. lowest 5.32039, highest 474000.0; 170 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The stage as one of the ERW's five classes, or not classed; not the document's words. Type: text. values: 1 request or inquiry, 2 study or engineering, 3 financial commitment, 4 signed service agreement, 5 under construction or energized, not classed (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:large_load_public (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Here: The regulator's, the SEC's or the publisher's own copy of the document. Type: text. for example https://apps.psc.wi.gov/ERF/ERFview/viewdoc.aspx?docid=587405, https://dms.psc.sc.gov/Attachments/Matter/930ac334-5261-40c7-b503-04b9a80ae966, https://dms.psc.sc.gov/Attachments/Matter/de0c7c13-0d78-48ab-ac99-0589702ddad9; 124 distinct values (read 2026-11-20). |
| `entity_group` | The group the entity is counted under (67 entities in 55 groups), as the builder names it | none | Type: text. for example AES, Alliant Energy, Amazon Data Services (about Dominion Energy Virginia); 55 distinct values (read 2026-11-20). An empty cell: never empty. |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: association of utilities, electric cooperative, federal regulator, generation and transmission cooperative, grid operator, large load customer, municipal utility, operator, public power district, regulator, state agency, state regulator, utility, utility group (read 2026-11-20). |
| `row_kind` | What the row states: mw (megawatts) or wait (a duration) | none | Type: text. values: mw, wait (read 2026-11-20). An empty cell: never empty. |
| `mw_low` | The low end of a megawatt range the document states | MW | Unit: MW. Type: number. values: 1000.0, 1800.0, 2750.0, 3000.0, 350.0, 470.0, 500.0, 5000.0, 800.0, 860.0 (read 2026-11-20). An empty cell: Not a range (or not a megawatt row). |
| `mw_high` | The high end of a megawatt range the document states | MW | Unit: MW. Type: number. values: 1100.0, 1630.0, 1950.0, 2000.0, 2600.0, 4000.0, 4300.0, 6000.0, 6250.0, 700.0 (read 2026-11-20). An empty cell: Not a range (or not a megawatt row). |
| `duration_as_stated` | A duration as written: a number and its unit with its bound ('up to', 'at least', 'approximately') | none | Type: text. for example 1,021 (~3 years), 1,285 calendar days, 1-5 years; 80 distinct values (read 2026-11-20). An empty cell: A megawatt row. |
| `wait_basis` | The ERW's reading of a duration: measured, expected, a general statement, or what happened with no duration written | none | Type: text. values: expected, general statement, measured, what happened, no duration written (read 2026-11-20). An empty cell: A megawatt row. |
| `wait_counted` | Whether the duration is a large load's wait at all: yes, or no with the reason | none | Type: text. values: no: a generation or equipment lead time, no: a rate, an interval or a difference, not a duration, no: a regulator's approval time, yes (read 2026-11-20). An empty cell: A megawatt row. |
| `load_scope` | What a duration covers: large loads, or every distribution project | none | Type: text. values: all distribution projects, not large loads, large loads (or every load at transmission voltage: the notes say which) (read 2026-11-20). An empty cell: A megawatt row. |
| `stage_class` | The stage as one of the ERW's five classes (request or inquiry, study or engineering, financial commitment, signed service agreement, under construction or energized); 'none' for a figure that is not a stage (a total across stages or a forecast [...] | none | Type: text. values: 1 request or inquiry, 2 study or engineering, 3 financial commitment, 4 signed service agreement, 5 under construction or energized, none, not classed (read 2026-11-20). An empty cell: never empty. |
| `document_title` | The document's title | none | Type: text. for example 2025 ERCOT System Planning Long-Term Hourly Peak Demand and Energy Forecast, 2025 IEPR: Preliminary Data Center Forecast (California Energy Commission staff presentation of November 13, 2025, docket 25-IEPR-03, TN 267165), 2026 Carolinas Resource Plan, Appendix D: Load Forecast (Duke Energy Carolinas and Duke Energy Progress, SCPSC Docket 2026-10-E); 128 distinct values (read 2026-11-20). An empty cell: never empty. |
| `document_type` | The document's type as the statements table holds it (commission filing, SEC filing, earnings presentation and the others) | none | Type: text. values: SEC filing, commission filing, earnings presentation, earnings release, integrated resource plan, large load tariff filing, load forecast report, operator report, rate case testimony, sec filing (read 2026-11-20). An empty cell: never empty. |
| `page` | The page of the document the figure stands on | none | Type: integer. lowest 1, highest 132; 53 distinct values (read 2026-11-20). An empty cell: The statements table gives no page. |
| `event_date_basis` | What event_date is: always document (the document's date) | none | Type: text. values: document (read 2026-11-20). An empty cell: never empty. |
| `document_class` | How the document was classed for its license: SEC filing, regulatory filing, or read publisher's document | none | Type: text. values: SEC filing, read publisher's document, regulatory filing (read 2026-11-20). An empty cell: never empty. |
| `public_basis` | Why the row is public: SEC filing, public regulatory filing, or publisher's terms read in session 205 | none | Type: text. values: SEC filing, public regulatory filing, publisher's terms read in session 205 (read 2026-11-20). An empty cell: never empty. |
| `regulator` | The regulator whose docket holds the document | none | Type: text. values: California Energy Commission, California Public Utilities Commission, Colorado Public Utilities Commission, Federal Energy Regulatory Commission, Florida Public Service Commission, Georgia Public Service Commission, Indiana Utility Regulatory Commission, Kentucky Public Service Commission, Louisiana Public Service Commission, Maryland Public Service Commission, Michigan Public Service Commission, Missouri Public Service Commission, Nebraska Power Review Board, New York State Department of Public Service, Pennsylvania Public Utility Commission, Public Service Commission of South Carolina, Public Service Commission of Utah, Public Service Commission of Wisconsin, Public Utility Commission of Texas, South Dakota Public Utilities Commission, Virginia State Corporation Commission (read 2026-11-20). An empty cell: Not a regulatory filing (an SEC filing or an operator's document). |
| `state` | The regulator's state for a regulatory filing; else the states the entity serves, written by hand in the code from its service territory | none | Type: text. for example AL, GA, MS, AR, IN, KY, LA, MI, OH, OK, TN, TX, VA, WV, AZ; 26 distinct values (read 2026-11-20). An empty cell: never empty. |
| `grid` | The grid of the page the entity is in (caiso, ercot, miso, nyiso, pjm, spp, more than one, none of the seven) | none | Type: text. values: caiso, ercot, miso, more than one, none of the seven, nyiso, pjm, spp (read 2026-11-20). An empty cell: never empty. |
| `source_flag` | The statements table's flag where the document speaks of another entity | none | Type: text. values: a statement about another entity: Dominion Energy Virginia, a statement about another entity: New York ISO, a statement about another entity: Pacific Gas and Electric (read 2026-11-20). An empty cell: The document speaks of its own entity. |
| `statement_id` | The row of large_load_statements the figure comes from | none | Type: text. for example llstmt:00c050e1541571db, llstmt:02493cc33ad7e869, llstmt:0326c00e3ddc209c; 341 distinct values (read 2026-11-20). An empty cell: never empty. |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-14T09:42:52Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/large_load_public.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
