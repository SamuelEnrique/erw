# `fbos_fiji_electricity_annual`

Energy Fiji Limited's units produced or sold (in total or to one consumer class) in one year, from the Fiji Bureau of Statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; 2011 to 2024. |
| Span | 2011-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 83 in the staged file; 83 in coverage.csv; 83 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T15:00:20Z to 2026-10-24T15:00:42Z (each row's retrieved_at); header: Retrieved: 20261024T162915Z (UTC) by warehouse/connectors/fbos_fiji_electricity.py; the files retrieved 2026-10-24T15:00:20Z and 2026-10-24T15:00:42Z |
| Revisions | Rewritten whole as one snapshot by each run from the two saved PDFs; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Fiji Bureau of Statistics (FBoS) |
| Source | Fiji Bureau of Statistics (FBoS), Key Statistics table 3.7[A] and Electricity 2024 Appendix III (Energy Fiji Ltd's production and sales), https://www.statsfiji.gov.fj/download/271/electricity/5954/2024-electricity.pdf |
| License | public. The report's page ii: any table or material published in this Report may be reproduced and published without the Fiji Bureau of Statistics' prior approval; the source should always be identified and acknowledged. Cite: Fiji Bureau of Statistics, Key Statistics table 3.7[A] and Economic Surveys: Electricity 2024, Appendix III (source: Energy Fiji Ltd). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/fbos_fiji_electricity_annual.md |

## Cite

Fiji Bureau of Statistics (FBoS). Key Statistics table 3.7[A] and Electricity 2024 Appendix III (Energy Fiji Ltd's production and sales). Via the Energy Research Warehouse (ERW), table `fbos_fiji_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: fbos:fj:efl (units produced and sold) or fbos:fj:<consumer class> (units sold). Type: text. values: fbos:fj:commercial, fbos:fj:domestic, fbos:fj:efl, fbos:fj:industrial, fbos:fj:others (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 11800.0, highest 1218906.0; 81 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: FJ on every row. Type: text. values: FJ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: FBoS's row label, not a pricing node. Type: text. values: Commercial Sales, Units Sold (GWh), Domestic Sales, Units Sold (GWh), Industrial Sales, Units Sold (GWh), Others Sales, Units Sold (GWh), Units Produced (kwh), Units Sold (kwh) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: fbos:electricity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.statsfiji.gov.fj/download/138/table-3/827/3-7a_electricity.pdf, https://www.statsfiji.gov.fj/download/271/electricity/5954/2024-electricity.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T15:00:20Z, 2026-10-24T15:00:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_label` | FBoS's row label as printed (the same as node) | none | Type: text. values: Commercial Sales, Units Sold (GWh), Domestic Sales, Units Sold (GWh), Industrial Sales, Units Sold (GWh), Others Sales, Units Sold (GWh), Units Produced (kwh), Units Sold (kwh) (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | Units produced by Energy Fiji Limited in the year | MWh | 14 |
| `sales` | Units sold in the year, in total or to the consumer class (industrial, commercial, domestic, others) | MWh | 69 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/fbos_fiji_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
