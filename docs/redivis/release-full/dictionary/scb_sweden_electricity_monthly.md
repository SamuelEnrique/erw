# `scb_sweden_electricity_monthly`

One month's electricity supply in Sweden from one type of production (or imports, or the sum), from Statistics Sweden's table TAB1011 (the Swedish Energy Agency's statistics).

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1974-01. |
| Span | 1974-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 6,059 in the staged file; 6,059 in coverage.csv; 6,059 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:00:52Z to 2026-10-24T03:00:52Z (each row's retrieved_at); header: Retrieved: 20261024T030141Z (UTC) by warehouse/connectors/scb_electricity.py; the data retrieved 2026-10-24T03:00:52Z; SCB's updated 2026-10-09T06:00:00Z |
| Revisions | Rewritten whole as one snapshot by each run from SCB's JSON-stat answer; vintage is SCB's updated time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Sweden (SCB) |
| Source | Statistics Sweden (SCB), Table TAB1011: Electricity supply in Sweden by type of production, monthly, https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__EN__EN0108/ |
| License | public (CC0, https://www.scb.se/en/services/open-data-api/). Source: Swedish Energy Agency, via Statistics Sweden. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/scb_sweden_electricity_monthly.md |

## Cite

Statistics Sweden (SCB). Table TAB1011: Electricity supply in Sweden by type of production, monthly. Via the Energy Research Warehouse (ERW), table `scb_sweden_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: scb:se on every row. Type: text. values: scb:se (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1974-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 632 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 18923000.0; 3074 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: SE on every row. Type: text. values: SE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SCB's label as written, not a pricing node. Type: text. values: - of which back pressure, industrial, - of which back-pressure, district heating work, - of which condensation, - of which gas turbine etc., conventional thermal power, net, hydro power (including pump power), net, import, nuclear power (condensation), net, solar power (on-grid), sum of supply, wind (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: scb:TAB1011 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://statistikdatabasen.scb.se/api/v2/tables/TAB1011 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:00:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: SCB's updated time of the table (UTC). Type: utc time. values: 2026-10-09T06:00:00Z (read 2026-11-20). |
| `x_code` | SCB's code of the type of production (Tot, Vatten, Vind, Karn and others) | none | Type: text. values: Gast, Imp, Karn, Kondens, Mottri, Mottrk, Solkraft, SumVarmeKraft, Tot, Vatten, Vind (read 2026-11-20). An empty cell: never empty. The source's name: Prodslag. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `conventional_thermal_power` | Conventional thermal power, net (SumVarmeKraft) | MWh | 632 |
| `hydro_power` | Hydro power including pump power, net (Vatten) | MWh | 632 |
| `import` | Imports, including transit through Sweden from abroad (Imp) | MWh | 630 |
| `nuclear_power` | Nuclear power (condensation), net (Karn) | MWh | 629 |
| `of_which_back_pressure_district_heating_work` | Of which back pressure, district heating (Mottrk) | MWh | 608 |
| `of_which_back_pressure_industrial` | Of which back pressure, industrial (Mottri) | MWh | 608 |
| `of_which_condensation` | Of which condensation (Kondens) | MWh | 630 |
| `of_which_gas_turbine_etc` | Of which gas turbine and others (Gast) | MWh | 610 |
| `solar_power` | Solar power (Solkraft) | MWh | 92 |
| `sum_of_supply` | Sum of supply (Tot) | MWh | 632 |
| `wind` | Wind power (Vind) | MWh | 356 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/scb_sweden_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
