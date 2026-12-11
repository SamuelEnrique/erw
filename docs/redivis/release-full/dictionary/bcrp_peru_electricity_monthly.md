# `bcrp_peru_electricity_monthly`

One Peruvian department's (or Peru's total) electricity production in one month, from the central bank's BCRPData (data from MINEM).

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2005-01. |
| Span | 2005-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M) |
| Rows | 6,450 in the staged file; 6,450 in coverage.csv; 6,450 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T00:53:45Z to 2026-10-25T00:53:45Z (each row's retrieved_at); header: Retrieved: 20261025T005601Z (UTC) by warehouse/connectors/bcrp_peru_electricity.py; the three responses retrieved 2026-10-25T00:53:45Z, 2026-10-25T00:53:51Z, 2026-10-25T00:53:57Z |
| Revisions | Rewritten whole as one snapshot by each run from the BCRPData answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Banco Central de Reserva del Peru (BCRP) |
| Source | Banco Central de Reserva del Peru (BCRP), BCRPData monthly series: Produccion de electricidad por departamento (RD13043DM to RD13067DM; source MINEM), https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/produccion-de-electricidad-por-departamento |
| License | public. BCRPData's Condiciones de Uso allow reproduction in whole or in part without express permission, the source cited. Cite: Banco Central de Reserva del Peru (BCRP), BCRPData, monthly series: Produccion de electricidad por departamento (RD13043DM to RD13067DM), source: Ministerio de Energia y Minas (MINEM). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bcrp_peru_electricity_monthly.md |

## Cite

Banco Central de Reserva del Peru (BCRP). BCRPData monthly series: Produccion de electricidad por departamento (RD13043DM to RD13067DM; source MINEM). Via the Energy Research Warehouse (ERW), table `bcrp_peru_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: bcrp_pe:<department> or bcrp_pe:total. Type: text. values: bcrp_pe:amazonas, bcrp_pe:ancash, bcrp_pe:apurimac, bcrp_pe:arequipa, bcrp_pe:ayacucho, bcrp_pe:cajamarca, bcrp_pe:cusco, bcrp_pe:huancavelica, bcrp_pe:huanuco, bcrp_pe:ica, bcrp_pe:junin, bcrp_pe:la_libertad, bcrp_pe:lambayeque, bcrp_pe:lima, bcrp_pe:loreto, bcrp_pe:madre_de_dios, bcrp_pe:moquegua, bcrp_pe:pasco, bcrp_pe:piura, bcrp_pe:puno, bcrp_pe:san_martin, bcrp_pe:tacna, bcrp_pe:total, bcrp_pe:tumbes, bcrp_pe:ucayali (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2005-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 258 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 89.79, highest 5789604.968; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: PE on every row, whatever the department. Type: text. values: PE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: BCRP's name of the department, not a pricing node. Type: text. values: Amazonas, Ancash, Apurímac, Arequipa, Ayacucho, Cajamarca, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lambayeque, Lima, Loreto, Madre de Dios, Moquegua, Pasco, Piura, Puno, San Martín, Tacna, Total, Tumbes, Ucayali (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bcrp_pe:bcrpdata_produccion_electricidad_departamento (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/produccion-de-electricidad-por-departamento (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T00:53:45Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_series_code` | BCRP's code of the series (RD13043DM to RD13067DM) | none | Type: text. values: RD13043DM, RD13044DM, RD13045DM, RD13046DM, RD13047DM, RD13048DM, RD13049DM, RD13050DM, RD13051DM, RD13052DM, RD13053DM, RD13054DM, RD13055DM, RD13056DM, RD13057DM, RD13058DM, RD13059DM, RD13060DM, RD13061DM, RD13062DM, RD13063DM, RD13064DM, RD13065DM, RD13066DM, RD13067DM (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | Electricity produced in the department in the month (BCRP's GWh times 1,000) | MWh | 6,450 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bcrp_peru_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
