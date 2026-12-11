# `bcrp_peru_hydrocarbons_monthly`

Peru's production of crude oil, natural gas liquids or natural gas in one month, from the central bank's BCRPData (data from INEI and MINEM).

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2000-01. |
| Span | 2000-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 960 in the staged file; 960 in coverage.csv; 960 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T00:59:38Z to 2026-10-25T00:59:38Z (each row's retrieved_at); header: Retrieved: 20261025T010114Z (UTC) by warehouse/connectors/bcrp_peru_hydrocarbons.py; the response retrieved 2026-10-25T00:59:38Z |
| Revisions | Rewritten whole as one snapshot by each run from the BCRPData answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; kbbl |
| Publishers | Banco Central de Reserva del Peru (BCRP) |
| Source | Banco Central de Reserva del Peru (BCRP), BCRPData monthly series: Produccion minera e hidrocarburos, Hidrocarburos (PN01882AM, PN01883AM, PN01884AM; sources INEI and MINEM), https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/produccion-minera-e-hidrocarburos-miles-de-unidades-recuperables |
| License | public. BCRPData's Condiciones de Uso allow reproduction in whole or in part without express permission, the source cited. Cite: Banco Central de Reserva del Peru (BCRP), BCRPData, monthly series: Produccion minera e hidrocarburos (miles de unidades recuperables), Hidrocarburos (PN01882AM, PN01883AM, PN01884AM), sources: INEI and Ministerio de Energia y Minas (MINEM). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bcrp_peru_hydrocarbons_monthly.md |

## Cite

Banco Central de Reserva del Peru (BCRP). BCRPData monthly series: Produccion minera e hidrocarburos, Hidrocarburos (PN01882AM, PN01883AM, PN01884AM; sources INEI and MINEM). Via the Energy Research Warehouse (ERW), table `bcrp_peru_hydrocarbons_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: bcrp_pe:crude_oil, bcrp_pe:natural_gas_liquids or bcrp_pe:natural_gas. Type: text. values: bcrp_pe:crude_oil, bcrp_pe:natural_gas, bcrp_pe:natural_gas_liquids (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2000-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 320 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 80.233, highest 50811.3255; 960 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: PE on every row. Type: text. values: PE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: BCRP's series name in Spanish, with its unit, not a pricing node. Type: text. values: Hidrocarburos - Gas Natural (millones de pies cúbicos), Hidrocarburos - Líquidos de gas natural (miles de barriles), Hidrocarburos - Petróleo (miles de barriles) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bcrp_pe:bcrpdata_produccion_hidrocarburos (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/produccion-minera-e-hidrocarburos-miles-de-unidades-recuperables (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T00:59:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_series_code` | BCRP's code of the series (PN01882AM, PN01883AM, PN01884AM) | none | Type: text. values: PN01882AM, PN01883AM, PN01884AM (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | Production in the month: crude oil and natural gas liquids in thousand barrels, natural gas in million cubic feet | MMcf | 320 |
| `production` | Production in the month: crude oil and natural gas liquids in thousand barrels, natural gas in million cubic feet | kbbl | 640 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bcrp_peru_hydrocarbons_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
