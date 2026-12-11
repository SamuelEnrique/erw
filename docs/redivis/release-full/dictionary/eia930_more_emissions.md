# `eia930_more_emissions`

One balancing authority's or one EIA region's estimated CO2 emissions, generated or consumed, in one hour, from EIA's per-area workbooks.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (EIA's UTC time, the hour's end, minus one hour). |
| Span | 2018-07-02T00:00:00Z to 2026-11-27T23:00:00Z (PT1H) |
| Rows | 4,401,840 in the staged file; 4,401,840 in coverage.csv; 4,401,840 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-30T04:01:59Z to 2026-11-30T04:01:59Z (each row's retrieved_at); header: Retrieved: 20261130T063159Z (UTC) by warehouse/connectors/eia930_emissions.py from the saved workbooks (--from-raw or --from-extract, no request); each row's retrieved_at is its workbook's download time |
| Revisions | Merged by key (entity, variable, ts_utc) in a stream: a run's rows replace earlier rows with the same key, earlier rows are kept. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | tCO2 |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: per-balancing-authority workbooks, sheet Published Hourly Data (estimated CO2 emissions), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_more_emissions.md |

## Cite

EIA. Via the Energy Research Warehouse (ERW), table `eia930_more_emissions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<respondent> for the 17 authorities, eia930:<region> for EIA's 13 regions. Type: text. for example eia930:AECI, eia930:AZPS, eia930:BPAT; 30 distinct values (read 2026-11-30). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-30). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-02T00:00:00Z, latest 2026-11-27T23:00:00Z; more than 5000 distinct values (read 2026-11-30). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -7572.634311626058, highest 3207014.4174029496; more than 5000 distinct values (read 2026-11-30). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2 (read 2026-11-30). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-30). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US, no finer area is given. Type: text. values: US (read 2026-11-30). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-30). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-30). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/knownissues/xls (read 2026-11-30). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.eia.gov/electricity/gridmonitor/knownissues/xls/AECI.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/AZPS.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/BPAT.xlsx; 30 distinct values (read 2026-11-30). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-30T04:01:59Z (read 2026-11-30). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-30). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The partition, the respondent in lower case, or r_ and the region's code. Type: text. for example aeci, azps, bpat; 30 distinct values (read 2026-11-30). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2_emissions_consumed` | EIA's CO2 Emissions Consumed: generated plus imported less exported, metric tons | tCO2 | 2,200,920 |
| `co2_emissions_generated` | EIA's CO2 Emissions Generated: estimated CO2 of all generation in the authority or region, metric tons | tCO2 | 2,200,920 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_more_emissions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
