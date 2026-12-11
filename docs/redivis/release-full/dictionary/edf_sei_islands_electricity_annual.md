# `edf_sei_islands_electricity_annual`

One French island grid's net electricity production from one source, its net imports or its total supply, in one year, from EDF SEI.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 2018 to 2024. |
| Span | 2018-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 326 in the staged file; 326 in coverage.csv; 326 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T09:17:20Z to 2026-10-25T09:17:20Z (each row's retrieved_at); header: Retrieved: 20261025T092016Z (UTC) by warehouse/connectors/edf_sei_islands_electricity.py; the answer retrieved 2026-10-25T09:17:20Z |
| Revisions | Rewritten whole as one snapshot by each run from EDF's open data answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | EDF SA (EDF Systemes Energetiques Insulaires) |
| Source | EDF SA (EDF Systemes Energetiques Insulaires), Production annuelle d'electricite par filiere d'EDF SA en Corse & Outremer (annual net electricity production by source, the island grids), https://opendata.edf.fr/datasets/production-annuelle-delectricite-par-filiere |
| License | Licence Ouverte (Etalab), as the dataset's record states; credit: EDF SA (EDF Systemes Energetiques Insulaires). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/edf_sei_islands_electricity_annual.md |

## Cite

EDF SA (EDF Systemes Energetiques Insulaires). Production annuelle d'electricite par filiere d'EDF SA en Corse & Outremer (annual net electricity production by source, the island grids). Via the Energy Research Warehouse (ERW), table `edf_sei_islands_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: edf_sei:<territory>:<source>. Type: text. for example edf_sei:corsica:bioenergy, edf_sei:corsica:diesel, edf_sei:corsica:hydro; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 3089572.0; 316 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The territory's code (FR-20R Corsica, GF, GP, MQ, RE, BL, MF, PM; FR for the Iles du Ponant). Type: text. values: BL, FR, FR-20R, GF, GP, MF, MQ, PM, RE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The territory as EDF names it, not a pricing node. Type: text. values: Corse, Guadeloupe, Guyane, Iles du Ponant, Martinique, Réunion, St Barthélemy, St Martin, St Pierre et Miquelon (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: edf_sei:production-annuelle-delectricite-par-filiere (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://opendata.edf.fr/data-fair/api/v1/datasets/production-annuelle-delectricite-par-filiere/lines?size=1000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T09:17:20Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | Net energy injected into the territory's grid from the source in the year | MWh | 261 |
| `net_imports` | Net imports over Corsica's links in the year | MWh | 7 |
| `supply` | The territory's total in the year | MWh | 58 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/edf_sei_islands_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
