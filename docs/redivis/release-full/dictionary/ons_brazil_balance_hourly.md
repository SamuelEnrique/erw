# `ons_brazil_balance_hourly`

One Brazilian subsystem's (or the national interconnected system's) generation by source, load or net interchange in one hour, from ONS's energy balance.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC, from Brasilia time (UTC-3) as ONS prints it; freq PT1H. |
| Span | 2020-01-01T03:00:00Z to 2026-10-23T02:00:00Z (PT1H) |
| Rows | 1,790,640 in the staged file; 1,790,640 in coverage.csv; 1,790,640 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:25:26Z to 2026-10-24T03:25:29Z (each row's retrieved_at); header: Retrieved: 20261024T032831Z (UTC) by warehouse/connectors/ons_balance.py; the files retrieved 2020 2026-10-24T03:25:26Z; 2021 2026-10-24T03:25:27Z; 2022 2026-10-24T03:25:27Z; 2023 2026-10-24T03:25:28Z; 2024 2026-10-24T03:25:28Z; 2025 2026-10-24T03:25:29Z; 2026 2026-10-24T03:25:29Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's hours replace the same hours (ONS revises its data) and older ones are kept; vintage is each yearly file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Operador Nacional do Sistema Eletrico (ONS) |
| Source | Operador Nacional do Sistema Eletrico (ONS), Dados Abertos ONS, Balanco de Energia nos Subsistemas (hourly), https://dados.ons.org.br/dataset/balanco-energia-subsistema |
| License | public, CC BY (the dataset page): credit to ONS, changes noted (reshaped from wide to long, the hour placed in UTC; no value changed). Cite: ONS, Dados Abertos. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ons_brazil_balance_hourly.md |

## Cite

Operador Nacional do Sistema Eletrico (ONS). Dados Abertos ONS, Balanco de Energia nos Subsistemas (hourly). Via the Energy Research Warehouse (ERW), table `ons_brazil_balance_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ons:<subsystem>: N, NE, S, SE, or SIN (the national interconnected system). Type: text. values: ons:N, ons:NE, ons:S, ons:SE, ons:SIN (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T03:00:00Z, latest 2026-10-23T02:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -16172.03099999, highest 106148.66; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: BR on every row. Type: text. values: BR (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ONS's subsystem name in Portuguese, not a pricing node. Type: text. values: NORDESTE, NORTE, SISTEMA INTERLIGADO NACIONAL, SUDESTE/CENTRO-OESTE, SUL (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ons:balanco_energia_subsistema (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2020.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2021.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2022.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2023.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2024.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2025.csv, https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2026.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:25:26Z, 2026-10-24T03:25:27Z, 2026-10-24T03:25:28Z, 2026-10-24T03:25:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The yearly file's Last-Modified (UTC). Type: utc time. values: 2024-10-20T14:55:51Z, 2024-10-20T14:56:38Z, 2024-10-20T14:57:21Z, 2025-07-28T13:30:26Z, 2025-07-28T13:31:29Z, 2026-01-31T22:01:09Z, 2026-10-23T22:00:22Z (read 2026-11-20). |
| `x_brasilia_hour` | ONS's stamp of the hour as printed, Brasilia time | none | Type: text. for example 2020-01-01 00:00:00, 2020-01-01 01:00:00, 2020-01-01 02:00:00; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: din_instante. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `hydro` | Hydro generation, the hour's mean (ONS's MWmed) | MW | 298,440 |
| `load` | Load, the hour's mean | MW | 298,440 |
| `net_interchange` | ONS's net interchange, positive an export (it can differ from generation minus load) | MW | 298,440 |
| `solar` | Solar generation, the hour's mean | MW | 298,440 |
| `thermal` | Thermal generation, the hour's mean | MW | 298,440 |
| `wind` | Wind generation, the hour's mean | MW | 298,440 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ons_brazil_balance_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
