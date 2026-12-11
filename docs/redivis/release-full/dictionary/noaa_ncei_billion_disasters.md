# `noaa_ncei_billion_disasters`

One U.S. weather or climate disaster of 1980 to 2024 whose cost reached a billion dollars, from NOAA NCEI's Billion-Dollar Weather and Climate Disasters (the product retired in 2025).

| | |
|---|---|
| Shape | events (noaa family; tier source) |
| Keys | event_id |
| Time | event_date is the disaster's begin date; x_end_date its end. |
| Span | 1980-04-10T00:00:00Z to 2024-10-09T00:00:00Z (event) |
| Rows | 403 in the staged file; 403 in coverage.csv; 403 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:19:06Z to 2026-10-23T20:19:06Z (each row's retrieved_at); header: Retrieved: 20261023T203619Z (UTC) by warehouse/connectors/noaa_billion_disasters.py; the file retrieved 2026-10-23T20:19:06Z (NCEI gave no last-modified time) |
| Revisions | A snapshot written whole each run; the file is reused from the raw files once saved, as the retired record no longer changes. No vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; USD; count; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information (NCEI), U.S. Billion-Dollar Weather and Climate Disasters, events 1980 to 2024 (retired 2025), https://www.ncei.noaa.gov/access/billions/ |
| License | NOAA's data, a U.S. Government work in the public domain. Cite: NOAA NCEI U.S. Billion-Dollar Weather and Climate Disasters (2025), DOI 10.25921/stkw-7w73. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_ncei_billion_disasters.md |

## Cite

NOAA National Centers for Environmental Information (NCEI). U.S. Billion-Dollar Weather and Climate Disasters, events 1980 to 2024 (retired 2025). Via the Energy Research Warehouse (ERW), table `noaa_ncei_billion_disasters`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: noaa_billion:<begin date>:<12 hex of the SHA-1 of the name>, the ERW's own (NCEI gives none). Type: text. for example noaa_billion:1980-04-10:c84bdae69481, noaa_billion:1980-06-01:976696562e71, noaa_billion:1980-08-07:16808a4cc470; 403 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The disaster's begin date. Type: date. earliest 1980-04-10, latest 2024-10-09; 400 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: NCEI's disaster type in snake case: severe_storm, tropical_cyclone, flooding, drought, winter_storm, wildfire, freeze. Type: text. values: drought, flooding, freeze, severe_storm, tropical_cyclone, wildfire, winter_storm (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Empty in every row. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Empty in every row. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:billion_dollar_disasters (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ncei.noaa.gov/access/billions/events-US-1980-2024.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:19:06Z (read 2026-11-20). |
| `x_name` | NCEI's name of the disaster | none | Type: text. for example Arizona Flooding (October 1983), Arizona Severe Weather (October 2010), Arkansas River Flooding (June 2019); 400 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Name. |
| `x_disaster` | NCEI's disaster type in its own words (Severe Storm, Tropical Cyclone, Flooding, Drought, Winter Storm, Wildfire, Freeze) | none | Type: text. values: Drought, Flooding, Freeze, Severe Storm, Tropical Cyclone, Wildfire, Winter Storm (read 2026-11-20). An empty cell: never empty. The source's name: Disaster. |
| `x_end_date` | The disaster's end date | none | Type: date. earliest 1980-04-17, latest 2024-12-31; 395 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: End Date. |
| `x_cost_cpi_adjusted_usd` | NCEI's cost of the disaster adjusted by the consumer price index, its millions written as dollars | USD | Unit: USD. Type: integer. lowest 1063800000, highest 201297500000; 399 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: CPI-Adjusted Cost. |
| `x_cost_unadjusted_usd` | NCEI's cost of the disaster not adjusted for inflation, its millions written as dollars | USD | Unit: USD. Type: integer. lowest 400000000, highest 125029500000; 388 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Unadjusted Cost. |
| `x_deaths` | The deaths NCEI counts for the disaster, as published | count | Unit: count. Type: integer. lowest 0, highest 2981; 92 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Deaths. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_ncei_billion_disasters.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
