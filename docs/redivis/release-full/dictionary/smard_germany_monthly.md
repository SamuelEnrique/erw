# `smard_germany_monthly`

Germany's actual generation from one source, or its grid load, in one month, from the Bundesnetzagentur's SMARD.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day (SMARD's Start date, a month in German time); freq P1M; from 2015-01. |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,800 in the staged file; 1,800 in coverage.csv; 1,800 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:45:34Z to 2026-10-24T02:45:34Z (each row's retrieved_at); header: Retrieved: 20261024T024634Z (UTC) by warehouse/connectors/smard_germany.py; the answer retrieved 2026-10-24T02:45:34Z |
| Revisions | Rewritten whole as one snapshot by each run from SMARD's one download; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Bundesnetzagentur (SMARD) |
| Source | Bundesnetzagentur (SMARD), SMARD market data: actual generation and grid load, https://www.smard.de/en/downloadcenter/download-market-data |
| License | public (CC BY 4.0, https://www.smard.de/en/datennutzung). Attribution: Bundesnetzagentur | SMARD.de ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/smard_germany_monthly.md |

## Cite

Bundesnetzagentur (SMARD). SMARD market data: actual generation and grid load. Via the Energy Research Warehouse (ERW), table `smard_germany_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: smard:de on every row. Type: text. values: smard:de (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 141 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 47418616.09; 1793 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: DE on every row. Type: text. values: DE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The column as SMARD writes it, not a pricing node. Type: text. values: Biomass, Fossil gas, Hard coal, Hydro pumped storage, Hydropower, Lignite, Nuclear, Other conventional, Other renewable, Photovoltaics, Wind offshore, Wind onshore, grid load (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: smard:market_data_month (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.smard.de/nip-download-manager/nip/download/market-data (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:45:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_file` | The file of SMARD's download the value is read from (actual generation or actual consumption) | none | Type: text. values: Actual_consumption_201501010000_202610240445_Month_2.csv, Actual_generation_201501010000_202610240445_Month_1.csv (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation_biomass` | Actual generation from biomass | MWh | 141 |
| `generation_fossil_gas` | Actual generation from fossil gas | MWh | 141 |
| `generation_hard_coal` | Actual generation from hard coal | MWh | 141 |
| `generation_hydro_pumped_storage` | Actual generation from pumped storage hydro | MWh | 141 |
| `generation_hydropower` | Actual generation from hydropower | MWh | 141 |
| `generation_lignite` | Actual generation from lignite | MWh | 141 |
| `generation_nuclear` | Actual generation from nuclear | MWh | 108 |
| `generation_other_conventional` | Actual generation from other conventional sources | MWh | 141 |
| `generation_other_renewable` | Actual generation from other renewables | MWh | 141 |
| `generation_photovoltaics` | Actual generation from photovoltaics | MWh | 141 |
| `generation_wind_offshore` | Actual generation from offshore wind | MWh | 141 |
| `generation_wind_onshore` | Actual generation from onshore wind | MWh | 141 |
| `grid_load` | Grid load | MWh | 141 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/smard_germany_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
