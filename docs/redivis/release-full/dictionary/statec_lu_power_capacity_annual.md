# `statec_lu_power_capacity_annual`

Luxembourg's power stations of one STATEC category (total, primary or secondary generation, or a station type) in one year, as net maximum power or as a number of stations, 1960 to 2024, from LUSTAT table DF_A4201.

| | |
|---|---|
| Shape | series (statec family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1960-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 951 in the staged file; 951 in coverage.csv; 951 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T01:53:49Z to 2026-10-26T01:53:49Z (each row's retrieved_at); header: Retrieved: 20261026T015617Z (UTC) by warehouse/connectors/statec_power_capacity.py; the file retrieved 2026-10-26T01:53:49Z |
| Revisions | Rewritten whole by each run (a snapshot of STATEC's file); STATEC adds a year each year and may revise earlier ones. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count |
| Publishers | STATEC (Luxembourg) |
| Source | STATEC (Luxembourg), LUSTAT DF_A4201 Net maximum power (in MWe) and units of the power stations, https://lustat.statec.lu/ |
| License | CC0 1.0 (STATEC's legal notice, https://statistiques.public.lu/en/support/notice.html). Credit, as STATEC's guidelines ask: STATEC, LUSTAT DF_A4201. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statec_lu_power_capacity_annual.md |

## Cite

STATEC (Luxembourg). LUSTAT DF_A4201 Net maximum power (in MWe) and units of the power stations. Via the Energy Research Warehouse (ERW), table `statec_lu_power_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statec_cap:lu:<STATEC's category code, lower-cased> (l01 total, sl.. ssl.. sssl.. its parts). Type: text. values: statec_cap:lu:l01, statec_cap:lu:sl01, statec_cap:lu:sl02, statec_cap:lu:ssl01, statec_cap:lu:ssl02, statec_cap:lu:ssl03, statec_cap:lu:ssl04, statec_cap:lu:ssl05, statec_cap:lu:sssl01, statec_cap:lu:sssl02, statec_cap:lu:sssl03, statec_cap:lu:sssl04, statec_cap:lu:sssl05, statec_cap:lu:sssl06 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1960-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 44 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 22861.0; 430 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always LU (Luxembourg). Type: text. values: LU (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: STATEC's category code and label (SSL01 Hydropower stations), not a pricing node. Type: text. values: L01 Total, SL01 Primary generation stations, SL02 Secondary generation stations, SSL01 Hydropower stations, SSL02 Wind power stations, SSL03 Solar power stations, SSL04 Classic thermal stations, SSL05 Combined heat and power stations, SSSL01 pumping stations, SSSL02 large stations, SSSL03 micro stations, SSSL04 biomethanation stations, SSSL05 woodwaste stations, SSSL06 woodpellets stations (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statec:lustat_df_a4201 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://lustat.statec.lu/rest/data/LU1,DF_A4201,1.0/all?format=csvfilewithlabels (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T01:53:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_maximum_power` | The net maximum power of the category's power stations in the year, MW (STATEC's MWe) | MW | 476 |
| `power_stations` | The number of the category's power stations in the year, count | count | 475 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statec_lu_power_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
