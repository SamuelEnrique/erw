# `bpa_ba_hourly`

One hour's value of the BPA balancing authority's load, generation by type or net interchange, the hour's mean of BPA's five-minute values.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (UTC); freq PT1H; files before 2022 in Pacific local time, put into UTC. |
| Span | 2020-01-01T08:00:00Z to 2026-10-23T06:00:00Z (PT1H) |
| Rows | 400,261 in the staged file; 400,261 in coverage.csv; 400,261 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:26:21Z to 2026-10-23T23:27:26Z (each row's retrieved_at); header: Retrieved: 20261024T001849Z (UTC) by warehouse/connectors/bpa_ba.py; the latest file retrieved 2026-10-23T23:27:26Z; formats 2020 old, 2021 old, 2022 new, 2023 new, 2024 new, 2025 new, 2026 new |
| Revisions | Rewritten whole as one snapshot by each run from BPA's yearly workbooks; vintage is each workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Bonneville Power Administration (BPA) |
| Source | Bonneville Power Administration (BPA), VER and Balancing Authority Monitoring: Total Load, Wind, Solar, Hydro, Thermal and Net Interchange (five-minute, yearly workbooks), https://transmission.bpa.gov/Business/Operations/Wind/default.aspx |
| License | may be public (BPA is a power marketing administration of the Department of Energy, whose notice puts government information on its websites in the public domain and asks that the Department be acknowledged; see license_verdicts.csv). Cite the Bonneville Power Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bpa_ba_hourly.md |

## Cite

Bonneville Power Administration (BPA). VER and Balancing Authority Monitoring: Total Load, Wind, Solar, Hydro, Thermal and Net Interchange (five-minute, yearly workbooks). Via the Energy Research Warehouse (ERW), table `bpa_ba_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: bpa:bpat on every row. Type: text. values: bpa:bpat (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T08:00:00Z, latest 2026-10-23T06:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2117.75, highest 14914.5; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: the area spans states. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: BPA balancing authority on every row, not a pricing node. Type: text. values: BPA balancing authority (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bpa:ba_load_generation (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2020.xls, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2021.xls, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2022.xlsx, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2023.xlsx, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2024.xlsx, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2025.xlsx, https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:26:21Z, 2026-10-23T23:26:48Z, 2026-10-23T23:27:11Z, 2026-10-23T23:27:17Z, 2026-10-23T23:27:20Z, 2026-10-23T23:27:23Z, 2026-10-23T23:27:26Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's workbook's Last-Modified (UTC). Type: utc time. values: 2021-11-01T08:40:13Z, 2022-01-28T09:40:03Z, 2024-05-12T08:40:19Z, 2024-05-14T08:40:18Z, 2025-10-30T08:40:21Z, 2026-01-01T09:40:20Z, 2026-10-23T08:40:16Z (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: bpat on every row. Type: text. values: bpat (read 2026-11-20). |
| `x_intervals` | How many five-minute values the hour holds (12 in a full hour) | count | Unit: count. Type: integer. values: 10, 11, 12, 4, 5, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_format` | The file's format: new (BPA's UTC column, 2022 on) or old (Pacific local time, 2021 and before) | none | Type: text. values: new, old (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `hydro_generation` | Hydro generation | MW | 59,686 |
| `load` | The balancing authority's load | MW | 59,687 |
| `net_interchange` | Net interchange, positive an export | MW | 59,687 |
| `nuclear_generation` | Nuclear generation | MW | 59,687 |
| `solar_generation` | Solar generation (2022 on) | MW | 42,142 |
| `thermal_generation` | Thermal generation (BPA's fossil and biomass) | MW | 59,686 |
| `wind_generation` | Wind generation | MW | 59,686 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bpa_ba_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
