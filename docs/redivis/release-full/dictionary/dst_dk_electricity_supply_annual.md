# `dst_dk_electricity_supply_annual`

One year's value of Denmark's electricity supply, production or imports, or its wind, hydro or solar power supply, from Statistics Denmark's Energy Account table ENE1HT.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1966 to 2025. |
| Span | 1966-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 360 in the staged file; 360 in coverage.csv; 360 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T22:15:24Z to 2026-10-25T22:15:24Z (each row's retrieved_at); header: Retrieved: 20261025T221830Z (UTC) by warehouse/connectors/dst_energy_account.py; the extract retrieved 2026-10-25T22:15:24Z |
| Revisions | Rewritten whole as one snapshot by each run from the StatBank answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Denmark (Danmarks Statistik) |
| Source | Statistics Denmark (Danmarks Statistik), StatBank ENE1HT, Energy Account in specific units (detailed table), supply, https://www.statbank.dk/ENE1HT |
| License | free re-use, commercial included, with the source credited (Statistics Denmark: "corresponds to the license known as Creative Commons, CC 4.0 BY"). Credit: Source: Statistics Denmark - StatBank.dk/ENE1HT. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/dst_dk_electricity_supply_annual.md |

## Cite

Statistics Denmark (Danmarks Statistik). StatBank ENE1HT, Energy Account in specific units (detailed table), supply. Via the Energy Research Warehouse (ERW), table `dst_dk_electricity_supply_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: dst_ene:dk on every row. Type: text. values: dst_ene:dk (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1966-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 60 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 59287000.0; 263 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: DK on every row. Type: text. values: DK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The StatBank codes and texts of the supply item and energy kind, not a pricing node. Type: text. values: EIMPORT Imports; EMEL Electricity (GWh), EPRODI Total production; EMEL Electricity (GWh), ETIL Total supply; EMEL Electricity (GWh), ETILVE Supply of renewable energy; EMSOLK Solar power (GWh), ETILVE Supply of renewable energy; EMVAND Hydro power (GWh), ETILVE Supply of renewable energy; EMVIND Wind power (GWh) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: dst:statbank_ene1ht (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.statbank.dk/v1/data/ENE1HT/CSV?lang=en&delimiter=Semicolon&valuePresentation=CodeAndValue&TILGANG=ETIL,EIMPORT,ETILVE,EPRODI&ENERGI1=EMEL,EMVIND,EMVAND,EMSOLK&Tid=* (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T22:15:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_imports` | Imports of electricity (EIMPORT, EMEL) | MWh | 60 |
| `electricity_production` | Total production of electricity (EPRODI, EMEL) | MWh | 60 |
| `electricity_total_supply` | Total supply of electricity (ETIL, EMEL) | MWh | 60 |
| `hydro_power_supply` | Supply of renewable energy from hydro power (ETILVE, EMVAND) | MWh | 60 |
| `solar_power_supply` | Supply of renewable energy from solar power (ETILVE, EMSOLK) | MWh | 60 |
| `wind_power_supply` | Supply of renewable energy from wind power (ETILVE, EMVIND) | MWh | 60 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/dst_dk_electricity_supply_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
