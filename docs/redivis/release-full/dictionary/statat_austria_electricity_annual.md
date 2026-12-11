# `statat_austria_electricity_annual`

One year's value of one item of Austria's electricity balance (trade, transformation input and output by plant type, owner and fuel, final energy use by sector, energy sector use by branch), from Statistics Austria's energy balances.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1970 to 2024. |
| Span | 1970-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 6,675 in the staged file; 6,675 in coverage.csv; 6,675 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T23:33:09Z to 2026-10-25T23:33:09Z (each row's retrieved_at); header: Retrieved: 20261025T234002Z (UTC) by warehouse/connectors/statat_energy_balance.py; the file retrieved 2026-10-25T23:33:09Z; last modified 2025-11-07T08:00:30Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved spreadsheet; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Austria (Statistik Austria) |
| Source | Statistics Austria (Statistik Austria), Energy balances Austria 1970-2024, sheet Electricity, https://www.statistik.at/en/statistics/energy-and-environment/energy/energy-balances |
| License | Statistics Austria's general terms, section 10: reproduction and distribution, commercial or not, with the source cited and edits stated. Credit: STATISTIK AUSTRIA; edited by the ERW (reshaped, zero rows left out). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statat_austria_electricity_annual.md |

## Cite

Statistics Austria (Statistik Austria). Energy balances Austria 1970-2024, sheet Electricity. Via the Energy Research Warehouse (ERW), table `statat_austria_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statat_ele:at (a total), statat_ele:<plant>[:<owner>[:<fuel>[:<sub-fuel>]]], statat_ele:sector:<sector> or statat_ele:branch:<branch>. Type: text. for example statat_ele:at, statat_ele:branch:blast_furnaces, statat_ele:branch:coke_ovens; 117 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1970-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 55 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -6779832.094, highest 78753844.014; 4246 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: AT on every row. Type: text. values: AT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's labels joined, not a pricing node. Type: text. for example Energy sector use, Energy sector use / Blast furnaces, Energy sector use / Coke ovens; 124 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statat:energy_balances_1970_2024 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.statistik.at/fileadmin/pages/99/energy_balances_austria_1970-2024_data.ods (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T23:33:09Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The spreadsheet's Last-Modified (UTC). Type: utc time. values: 2025-11-07T08:00:30Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `energy_sector_use` | The energy sector's use, by branch | MWh | 185 |
| `exports` | Exports of electricity | MWh | 55 |
| `final_energy_use` | Final energy use, by sector | MWh | 1,265 |
| `gross_inland_consumption` | Gross inland consumption of electricity (its net imports) | MWh | 55 |
| `imports` | Imports of electricity | MWh | 55 |
| `transformation_input` | Electricity used as transformation input | MWh | 165 |
| `transformation_output` | Transformation output: electricity generated, by plant type, owner and fuel | MWh | 4,840 |
| `transport_losses` | Transport losses | MWh | 55 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statat_austria_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
