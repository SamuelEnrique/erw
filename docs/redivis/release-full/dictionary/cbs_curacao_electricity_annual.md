# `cbs_curacao_electricity_annual`

Curacao's electricity production by Aqualectra in one year, from the Central Bureau of Statistics Curacao.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y. |
| Span | 2022-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 3 in the staged file; 3 in coverage.csv; 3 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T03:36:57Z to 2026-10-25T03:36:57Z (each row's retrieved_at); header: Retrieved: 20261025T033828Z (UTC) by warehouse/connectors/cbs_curacao_electricity.py; the page retrieved 2026-10-25T03:36:57Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved page; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Central Bureau of Statistics Curacao (CBS) |
| Source | Central Bureau of Statistics Curacao (CBS), Manufacturing: electricity production (source Aqualectra), https://www.cbs.cw/manufacturing-0 |
| License | public. CBS's disclaimer allows its statistical data to be used or communicated to the public on condition that the source be mentioned accurately and clearly. Cite: Central Bureau of Statistics Curacao (CBS Curacao), Manufacturing: electricity production (source: Curacao Water and Power Company, Aqualectra). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cbs_curacao_electricity_annual.md |

## Cite

Central Bureau of Statistics Curacao (CBS). Manufacturing: electricity production (source Aqualectra). Via the Energy Research Warehouse (ERW), table `cbs_curacao_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cbs_cw:aqualectra on every row. Type: text. values: cbs_cw:aqualectra (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. values: 866900.0, 916300.0, 982800.0 (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CW on every row. Type: text. values: CW (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: CBS's label, not a pricing node. Type: text. values: Electricity Production (mln kWh) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cbs_cw:manufacturing_electricity_production (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.cbs.cw/manufacturing-0 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T03:36:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | Electricity produced by Aqualectra in the year (CBS's million kWh times 1,000) | MWh | 3 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cbs_curacao_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
