# `eia_heat_rates_annual`

One fuel's (coal, petroleum, natural gas, nuclear) average operating heat rate for one year, from EIA's Electric Power Annual Table 8.1.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 44 in the staged file; 44 in coverage.csv; 44 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T14:07:24Z to 2026-10-23T14:07:24Z (each row's retrieved_at); header: Retrieved: 20261023T140959Z (UTC) by warehouse/connectors/eia_epa_tables.py; the workbooks retrieved 2026-10-23T14:07:24Z, last modified 2026-10-19T22:54:36Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the workbook's last-modified time as EIA's server gives it. |
| Staged from | this machine's warehouse/output |
| Units | MMBtu/MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric Power Annual (Tables 4.8.A, 4.8.B and 8.1), https://www.eia.gov/electricity/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_capacity_factors.md |

## Cite

U.S. Energy Information Administration (EIA). Electric Power Annual (Tables 4.8.A, 4.8.B and 8.1). Via the Energy Research Warehouse (ERW), table `eia_heat_rates_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_epa_heat_rate:<coal/petroleum/natural_gas/nuclear>. Type: text. values: eia_epa_heat_rate:coal, eia_epa_heat_rate:natural_gas, eia_epa_heat_rate:nuclear, eia_epa_heat_rate:petroleum (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7.689, highest 11.465; 41 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMBtu/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's row name (fuel, average operating heat rate). Type: text. values: Coal, average operating heat rate, Natural Gas, average operating heat rate, Nuclear, average operating heat rate, Petroleum, average operating heat rate (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electric_power_annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/annual/xls/epa_08_01.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T14:07:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2026-10-19T22:54:36Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `heat_rate` | Average operating heat rate (fuel burned per unit of electricity), MMBtu per MWh (EIA's Btu per kWh over 1,000); utility and independent producer plants, combined heat and power excluded; nuclear the units' tested rate | MMBtu/MWh | 44 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_heat_rates_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
