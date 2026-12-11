# `aedg_alaska_generation_monthly`

One Alaska service area's electricity generation from one fuel in one month, from the Alaska Energy Data Gateway.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; 2001 to 2021. |
| Span | 2001-01-01T00:00:00Z to 2021-12-01T00:00:00Z (P1M) |
| Rows | 51,061 in the staged file; 51,061 in coverage.csv; 51,061 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T10:36:35Z to 2026-10-25T10:36:35Z (each row's retrieved_at); header: Retrieved: 20261025T103939Z (UTC) by warehouse/connectors/aedg_alaska_generation.py; the answer retrieved 2026-10-25T10:36:35Z |
| Revisions | Rewritten whole as one snapshot by each run from the Gateway's one JSON answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Alaska Energy Data Gateway (ACEP, University of Alaska Fairbanks) |
| Source | Alaska Energy Data Gateway (ACEP, University of Alaska Fairbanks), Monthly Electrical Generation By Community, v3.0, https://akenergygateway.alaska.edu/explore/data/public_monthly_generation |
| License | CC BY 4.0 (the dataset's page). Cite: Alaska Center for Energy and Power (ACEP) at the University of Alaska Fairbanks (UAF). Monthly Electrical Generation By Community. Version v3.0. Alaska Energy Data Gateway, 2026, https://akenergygateway.alaska.edu/explore/data/public_monthly_generation. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/aedg_alaska_generation_monthly.md |

## Cite

Alaska Energy Data Gateway (ACEP, University of Alaska Fairbanks). Monthly Electrical Generation By Community, v3.0. Via the Energy Research Warehouse (ERW), table `aedg_alaska_generation_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: aedg:ak:<service area id>:<fuel>, the Gateway's service_area_geom_id and its fuel type as a slug. Type: text. for example aedg:ak:100_1:distillate_oil, aedg:ak:100_1:hydro, aedg:ak:103_1:distillate_oil; 271 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2021-12-01T00:00:00Z; 252 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -418.0, highest 280929.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-AK on every row. Type: text. values: US-AK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The service area's first community in alphabetical order and how many others share its grid, not a pricing node. Type: text. for example Adak, Akhiok, Akiachak; 175 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: aedg_ak:public_monthly_generation_v3 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://akenergygateway.alaska.edu/explore/data/public_monthly_generation/datasets/public_monthly_generation (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T10:36:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | The service area's electricity generation from the fuel in the month, as published (negatives kept: net generation, storage's own use) | MWh | 51,061 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/aedg_alaska_generation_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
