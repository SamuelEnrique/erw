# `statfi_finland_electricity_monthly`

One month's value of one line of Finland's electricity supply and consumption (generation by source, net imports by country, total consumption), from Statistics Finland's table 12su.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1992-01. |
| Span | 1992-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M) |
| Rows | 6,350 in the staged file; 6,350 in coverage.csv; 6,350 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:09:36Z to 2026-10-24T04:09:36Z (each row's retrieved_at); header: Retrieved: 20261024T041229Z (UTC) by warehouse/connectors/statfi_electricity.py; the query answered 2026-10-24T04:09:36Z; updated 2026-09-23T05:00:00Z |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is the answer's updated time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Finland |
| Source | Statistics Finland, StatFin table 12su: Supplies and total consumption of electricity, monthly, https://pxdata.stat.fi/PxWeb/pxweb/en/StatFin/StatFin__ehk/statfin_ehk_pxt_12su.px/ |
| License | public (CC BY 4.0, https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use). Source: Statistics Finland. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statfi_finland_electricity_monthly.md |

## Cite

Statistics Finland. StatFin table 12su: Supplies and total consumption of electricity, monthly. Via the Energy Research Warehouse (ERW), table `statfi_finland_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statfi:fi on every row. Type: text. values: statfi:fi (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1992-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 414 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -942000.0, highest 9629000.0; 2908 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: FI on every row. Type: text. values: FI (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The line as Statistics Finland writes it, code included, not a pricing node. Type: text. values: 1 TOTAL ELECTRICITY GENERATION, 1.1 Hydro power, 1.2 Wind power, 1.3 Solar power, 1.4 Nuclear power, 1.5 Combined heat and power (CHP), 1.5.1 CHP, district heating, 1.5.2 CHP, industri, 1.5.3 Micro-CHP, 1.6 Conventional condensing power, 2 NET IMPORTS OF ELECTRICITY, 2.1 Norway, 2.2 Sweden, 2.3 Russia, 2.4 Estonia, SSS TOTAL ELECTRICITY CONSUMPTION (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statfi:12su (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://pxdata.stat.fi/PxWeb/api/v1/en/StatFin/ehk/12su.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:09:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The JSON-stat answer's updated time (UTC). Type: utc time. values: 2026-09-23T05:00:00Z (read 2026-11-20). |
| `x_code` | Statistics Finland's code of the line (1, 1.1, ..., 2.4: its place in the table) | none | Type: text. values: 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.5.1, 1.5.2, 1.5.3, 1.6, 2, 2.1, 2.2, 2.3, 2.4, SSS (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `chp_district_heating` | CHP, district heating | MWh | 414 |
| `chp_industri` | CHP, industry | MWh | 414 |
| `combined_heat_and_power_chp` | Combined heat and power (CHP) | MWh | 414 |
| `conventional_condensing_power` | Conventional condensing power | MWh | 414 |
| `estonia` | Net imports from Estonia | MWh | 236 |
| `hydro_power` | Hydro power | MWh | 414 |
| `micro_chp` | Micro-CHP | MWh | 318 |
| `net_imports_of_electricity` | Net imports of electricity | MWh | 414 |
| `norway` | Net imports from Norway | MWh | 414 |
| `nuclear_power` | Nuclear power | MWh | 414 |
| `russia` | Net imports from Russia | MWh | 414 |
| `solar_power` | Solar power | MWh | 414 |
| `sweden` | Net imports from Sweden | MWh | 414 |
| `total_electricity_consumption` | Total electricity consumption | MWh | 414 |
| `total_electricity_generation` | Total electricity generation | MWh | 414 |
| `wind_power` | Wind power | MWh | 414 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statfi_finland_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
