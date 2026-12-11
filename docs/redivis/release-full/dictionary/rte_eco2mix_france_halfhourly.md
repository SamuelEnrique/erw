# `rte_eco2mix_france_halfhourly`

France's consumption, production from one source or net physical exchanges in one half hour, from RTE's eco2mix national files.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the half hour's start in UTC, from RTE's date and hour in French local time; freq PT30M. |
| Span | 2019-12-31T23:00:00Z to 2026-08-31T21:30:00Z (PT30M) |
| Rows | 1,448,927 in the staged file; 1,448,927 in coverage.csv; 1,448,927 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:06:36Z to 2026-10-24T03:06:47Z (each row's retrieved_at); header: Retrieved: 20261024T040826Z (UTC) by warehouse/connectors/rte_eco2mix.py; the files retrieved 2020 2026-10-24T03:06:36Z; 2021 2026-10-24T03:06:38Z; 2022 2026-10-24T03:06:39Z; 2023 2026-10-24T03:06:41Z; 2024 2026-10-24T03:06:43Z; 2025 2026-10-24T03:06:45Z; En-cours-Consolide 2026-10-24T03:06:47Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's half hours replace the same keys and older ones are kept; vintage is each file's Last-Modified; x_nature says definitive or consolidated. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | RTE (Reseau de Transport d'Electricite) |
| Source | RTE (Reseau de Transport d'Electricite), eco2mix, national definitive and consolidated files (France, every half hour), https://www.rte-france.com/eco2mix/telecharger-les-indicateurs |
| License | public. RTE's legal notice: the data published on www.rte-france.com are public and their reuse is permitted provided the source is cited; their modification is forbidden (values kept as published, reshaped from wide to long). Cite: RTE, eco2mix. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/rte_eco2mix_france_halfhourly.md |

## Cite

RTE (Reseau de Transport d'Electricite). eco2mix, national definitive and consolidated files (France, every half hour). Via the Energy Research Warehouse (ERW), table `rte_eco2mix_france_halfhourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: rte_eco2mix:FR on every row. Type: text. values: rte_eco2mix:FR (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-12-31T23:00:00Z, latest 2026-08-31T21:30:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -21063.0, highest 90236.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT30M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: FR on every row. Type: text. values: FR (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: France on every row, not a pricing node. Type: text. values: France (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: rte:eco2mix_national (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2020.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2021.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2022.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2023.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2024.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_Annuel-Definitif_2025.zip, https://eco2mix.rte-france.com/download/eco2mix/eCO2mix_RTE_En-cours-Consolide.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:06:36Z, 2026-10-24T03:06:38Z, 2026-10-24T03:06:39Z, 2026-10-24T03:06:41Z, 2026-10-24T03:06:43Z, 2026-10-24T03:06:45Z, 2026-10-24T03:06:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2023-02-09T13:08:49Z, 2024-05-16T15:29:17Z, 2025-06-25T11:26:58Z, 2025-06-25T13:41:41Z, 2026-03-19T04:07:52Z, 2026-10-06T10:02:08Z, 2026-10-06T10:02:20Z (read 2026-11-20). |
| `x_nature` | RTE's nature of the data: Donnees definitives (definitive) or Donnees consolidees (consolidated) | none | Type: text. values: Données consolidées, Données définitives (read 2026-11-20). An empty cell: never empty. |
| `x_local_date` | RTE's date in French local time | none | Type: date. earliest 2020-01-01, latest 2026-08-31; 2435 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_local_hour` | RTE's hour in French local time (HH:MM) | none | Type: text. for example 00:00, 00:30, 01:00; 48 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `bioenergy` | Production from bioenergy | MW | 116,853 |
| `coal` | Production from coal | MW | 116,853 |
| `consumption` | Consumption | MW | 116,853 |
| `gas` | Production from gas | MW | 116,853 |
| `hydro` | Production from hydro | MW | 116,853 |
| `nuclear` | Production from nuclear | MW | 116,853 |
| `oil` | Production from oil | MW | 116,853 |
| `physical_exchanges` | Net physical exchanges | MW | 116,853 |
| `pumping` | Pumping (negative) | MW | 116,853 |
| `solar` | Production from solar | MW | 116,853 |
| `wind` | Production from wind | MW | 116,853 |
| `wind_offshore` | Production from offshore wind (from 2022) | MW | 81,772 |
| `wind_onshore` | Production from onshore wind (from 2022) | MW | 81,772 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/rte_eco2mix_france_halfhourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
