# `generation_mix_hourly_profile`

One ISO grid's value of one energy-mix measure for one local month: an hour of the month's average day, a source's MWh or share, or a count of days.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the grid's local month at 00:00:00Z; freq P1M; an hour HH is a local hour. |
| Span | 2019-01-01T00:00:00Z to 2026-11-01T00:00:00Z (P1M) |
| Rows | 169,386 in the staged file; 167,573 in coverage.csv; 169,386 in the Redivis draft |
| Checked | draft = file; file 169,386 rows against coverage 167,573 (coverage's run 2026-11-16T18:22:33Z, to 2026-10-01T00:00:00Z; the file's run 2026-12-07T18:45:34Z, to 2026-11-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-07T18:45:34Z to 2026-12-07T18:45:34Z (each row's retrieved_at); header: Retrieved: 20261207T184534Z (UTC) by warehouse/derived/mix_profile.py |
| Revisions | Rewritten whole by each run of mix_profile.py (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; pct |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived, The energy mix by hour: the average day of each month and the records, from EIA-930 (docs/methods/generation_mix_hourly.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md; Energy Research Warehouse (ERW), derived, The same for California from 2025-12-16, from CAISO's own supply by fuel (docs/methods/eia930_caiso_break.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md |
| License | public ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md |

## Cite

Energy Research Warehouse (ERW), derived. The energy mix by hour: the average day of each month and the records, from EIA-930 (docs/methods/generation_mix_hourly.md); The same for California from 2025-12-16, from CAISO's own supply by fuel (docs/methods/eia930_caiso_break.md). Via the Energy Research Warehouse (ERW), table `generation_mix_hourly_profile`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:<grid>, the seven ISO grids. Type: text. values: iso:caiso, iso:ercot, iso:isone, iso:miso, iso:nyiso, iso:pjm, iso:spp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-10-01T00:00:00Z; 94 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -243323.0, highest 90489896.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:generation_mix_hourly, erw:generation_mix_hourly_caiso (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T18:22:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `avg_coal_mw_h00` | The month's average day: mean coal in local hour 00 over the complete days | MW | 654 |
| `avg_coal_mw_h01` | The month's average day: mean coal in local hour 01 over the complete days | MW | 654 |
| `avg_coal_mw_h02` | The month's average day: mean coal in local hour 02 over the complete days | MW | 654 |
| `avg_coal_mw_h03` | The month's average day: mean coal in local hour 03 over the complete days | MW | 654 |
| `avg_coal_mw_h04` | The month's average day: mean coal in local hour 04 over the complete days | MW | 654 |
| `avg_coal_mw_h05` | The month's average day: mean coal in local hour 05 over the complete days | MW | 654 |
| `avg_coal_mw_h06` | The month's average day: mean coal in local hour 06 over the complete days | MW | 654 |
| `avg_coal_mw_h07` | The month's average day: mean coal in local hour 07 over the complete days | MW | 654 |
| `avg_coal_mw_h08` | The month's average day: mean coal in local hour 08 over the complete days | MW | 654 |
| `avg_coal_mw_h09` | The month's average day: mean coal in local hour 09 over the complete days | MW | 654 |
| `avg_coal_mw_h10` | The month's average day: mean coal in local hour 10 over the complete days | MW | 654 |
| `avg_coal_mw_h11` | The month's average day: mean coal in local hour 11 over the complete days | MW | 654 |
| `avg_coal_mw_h12` | The month's average day: mean coal in local hour 12 over the complete days | MW | 654 |
| `avg_coal_mw_h13` | The month's average day: mean coal in local hour 13 over the complete days | MW | 654 |
| `avg_coal_mw_h14` | The month's average day: mean coal in local hour 14 over the complete days | MW | 654 |
| `avg_coal_mw_h15` | The month's average day: mean coal in local hour 15 over the complete days | MW | 654 |
| `avg_coal_mw_h16` | The month's average day: mean coal in local hour 16 over the complete days | MW | 654 |
| `avg_coal_mw_h17` | The month's average day: mean coal in local hour 17 over the complete days | MW | 654 |
| `avg_coal_mw_h18` | The month's average day: mean coal in local hour 18 over the complete days | MW | 654 |
| `avg_coal_mw_h19` | The month's average day: mean coal in local hour 19 over the complete days | MW | 654 |
| `avg_coal_mw_h20` | The month's average day: mean coal in local hour 20 over the complete days | MW | 654 |
| `avg_coal_mw_h21` | The month's average day: mean coal in local hour 21 over the complete days | MW | 654 |
| `avg_coal_mw_h22` | The month's average day: mean coal in local hour 22 over the complete days | MW | 654 |
| `avg_coal_mw_h23` | The month's average day: mean coal in local hour 23 over the complete days | MW | 654 |
| `avg_demand_mw_h00` | The month's average day: mean demand in local hour 00 over the complete days | MW | 654 |
| `avg_demand_mw_h01` | The month's average day: mean demand in local hour 01 over the complete days | MW | 654 |
| `avg_demand_mw_h02` | The month's average day: mean demand in local hour 02 over the complete days | MW | 654 |
| `avg_demand_mw_h03` | The month's average day: mean demand in local hour 03 over the complete days | MW | 654 |
| `avg_demand_mw_h04` | The month's average day: mean demand in local hour 04 over the complete days | MW | 654 |
| `avg_demand_mw_h05` | The month's average day: mean demand in local hour 05 over the complete days | MW | 654 |
| `avg_demand_mw_h06` | The month's average day: mean demand in local hour 06 over the complete days | MW | 654 |
| `avg_demand_mw_h07` | The month's average day: mean demand in local hour 07 over the complete days | MW | 654 |
| `avg_demand_mw_h08` | The month's average day: mean demand in local hour 08 over the complete days | MW | 654 |
| `avg_demand_mw_h09` | The month's average day: mean demand in local hour 09 over the complete days | MW | 654 |
| `avg_demand_mw_h10` | The month's average day: mean demand in local hour 10 over the complete days | MW | 654 |
| `avg_demand_mw_h11` | The month's average day: mean demand in local hour 11 over the complete days | MW | 654 |
| `avg_demand_mw_h12` | The month's average day: mean demand in local hour 12 over the complete days | MW | 654 |
| `avg_demand_mw_h13` | The month's average day: mean demand in local hour 13 over the complete days | MW | 654 |
| `avg_demand_mw_h14` | The month's average day: mean demand in local hour 14 over the complete days | MW | 654 |
| `avg_demand_mw_h15` | The month's average day: mean demand in local hour 15 over the complete days | MW | 654 |
| `avg_demand_mw_h16` | The month's average day: mean demand in local hour 16 over the complete days | MW | 654 |
| `avg_demand_mw_h17` | The month's average day: mean demand in local hour 17 over the complete days | MW | 654 |
| `avg_demand_mw_h18` | The month's average day: mean demand in local hour 18 over the complete days | MW | 654 |
| `avg_demand_mw_h19` | The month's average day: mean demand in local hour 19 over the complete days | MW | 654 |
| `avg_demand_mw_h20` | The month's average day: mean demand in local hour 20 over the complete days | MW | 654 |
| `avg_demand_mw_h21` | The month's average day: mean demand in local hour 21 over the complete days | MW | 654 |
| `avg_demand_mw_h22` | The month's average day: mean demand in local hour 22 over the complete days | MW | 654 |
| `avg_demand_mw_h23` | The month's average day: mean demand in local hour 23 over the complete days | MW | 654 |
| `avg_hydro_mw_h00` | The month's average day: mean hydro in local hour 00 over the complete days | MW | 654 |
| `avg_hydro_mw_h01` | The month's average day: mean hydro in local hour 01 over the complete days | MW | 654 |
| `avg_hydro_mw_h02` | The month's average day: mean hydro in local hour 02 over the complete days | MW | 654 |
| `avg_hydro_mw_h03` | The month's average day: mean hydro in local hour 03 over the complete days | MW | 654 |
| `avg_hydro_mw_h04` | The month's average day: mean hydro in local hour 04 over the complete days | MW | 654 |
| `avg_hydro_mw_h05` | The month's average day: mean hydro in local hour 05 over the complete days | MW | 654 |
| `avg_hydro_mw_h06` | The month's average day: mean hydro in local hour 06 over the complete days | MW | 654 |
| `avg_hydro_mw_h07` | The month's average day: mean hydro in local hour 07 over the complete days | MW | 654 |
| `avg_hydro_mw_h08` | The month's average day: mean hydro in local hour 08 over the complete days | MW | 654 |
| `avg_hydro_mw_h09` | The month's average day: mean hydro in local hour 09 over the complete days | MW | 654 |
| `avg_hydro_mw_h10` | The month's average day: mean hydro in local hour 10 over the complete days | MW | 654 |
| `avg_hydro_mw_h11` | The month's average day: mean hydro in local hour 11 over the complete days | MW | 654 |
| `avg_hydro_mw_h12` | The month's average day: mean hydro in local hour 12 over the complete days | MW | 654 |
| `avg_hydro_mw_h13` | The month's average day: mean hydro in local hour 13 over the complete days | MW | 654 |
| `avg_hydro_mw_h14` | The month's average day: mean hydro in local hour 14 over the complete days | MW | 654 |
| `avg_hydro_mw_h15` | The month's average day: mean hydro in local hour 15 over the complete days | MW | 654 |
| `avg_hydro_mw_h16` | The month's average day: mean hydro in local hour 16 over the complete days | MW | 654 |
| `avg_hydro_mw_h17` | The month's average day: mean hydro in local hour 17 over the complete days | MW | 654 |
| `avg_hydro_mw_h18` | The month's average day: mean hydro in local hour 18 over the complete days | MW | 654 |
| `avg_hydro_mw_h19` | The month's average day: mean hydro in local hour 19 over the complete days | MW | 654 |
| `avg_hydro_mw_h20` | The month's average day: mean hydro in local hour 20 over the complete days | MW | 654 |
| `avg_hydro_mw_h21` | The month's average day: mean hydro in local hour 21 over the complete days | MW | 654 |
| `avg_hydro_mw_h22` | The month's average day: mean hydro in local hour 22 over the complete days | MW | 654 |
| `avg_hydro_mw_h23` | The month's average day: mean hydro in local hour 23 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h00` | The month's average day: mean natural gas in local hour 00 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h01` | The month's average day: mean natural gas in local hour 01 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h02` | The month's average day: mean natural gas in local hour 02 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h03` | The month's average day: mean natural gas in local hour 03 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h04` | The month's average day: mean natural gas in local hour 04 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h05` | The month's average day: mean natural gas in local hour 05 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h06` | The month's average day: mean natural gas in local hour 06 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h07` | The month's average day: mean natural gas in local hour 07 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h08` | The month's average day: mean natural gas in local hour 08 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h09` | The month's average day: mean natural gas in local hour 09 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h10` | The month's average day: mean natural gas in local hour 10 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h11` | The month's average day: mean natural gas in local hour 11 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h12` | The month's average day: mean natural gas in local hour 12 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h13` | The month's average day: mean natural gas in local hour 13 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h14` | The month's average day: mean natural gas in local hour 14 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h15` | The month's average day: mean natural gas in local hour 15 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h16` | The month's average day: mean natural gas in local hour 16 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h17` | The month's average day: mean natural gas in local hour 17 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h18` | The month's average day: mean natural gas in local hour 18 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h19` | The month's average day: mean natural gas in local hour 19 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h20` | The month's average day: mean natural gas in local hour 20 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h21` | The month's average day: mean natural gas in local hour 21 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h22` | The month's average day: mean natural gas in local hour 22 over the complete days | MW | 654 |
| `avg_natural_gas_mw_h23` | The month's average day: mean natural gas in local hour 23 over the complete days | MW | 654 |
| `avg_net_generation_mw_h00` | The month's average day: mean net generation in local hour 00 over the complete days | MW | 654 |
| `avg_net_generation_mw_h01` | The month's average day: mean net generation in local hour 01 over the complete days | MW | 654 |
| `avg_net_generation_mw_h02` | The month's average day: mean net generation in local hour 02 over the complete days | MW | 654 |
| `avg_net_generation_mw_h03` | The month's average day: mean net generation in local hour 03 over the complete days | MW | 654 |
| `avg_net_generation_mw_h04` | The month's average day: mean net generation in local hour 04 over the complete days | MW | 654 |
| `avg_net_generation_mw_h05` | The month's average day: mean net generation in local hour 05 over the complete days | MW | 654 |
| `avg_net_generation_mw_h06` | The month's average day: mean net generation in local hour 06 over the complete days | MW | 654 |
| `avg_net_generation_mw_h07` | The month's average day: mean net generation in local hour 07 over the complete days | MW | 654 |
| `avg_net_generation_mw_h08` | The month's average day: mean net generation in local hour 08 over the complete days | MW | 654 |
| `avg_net_generation_mw_h09` | The month's average day: mean net generation in local hour 09 over the complete days | MW | 654 |
| `avg_net_generation_mw_h10` | The month's average day: mean net generation in local hour 10 over the complete days | MW | 654 |
| `avg_net_generation_mw_h11` | The month's average day: mean net generation in local hour 11 over the complete days | MW | 654 |
| `avg_net_generation_mw_h12` | The month's average day: mean net generation in local hour 12 over the complete days | MW | 654 |
| `avg_net_generation_mw_h13` | The month's average day: mean net generation in local hour 13 over the complete days | MW | 654 |
| `avg_net_generation_mw_h14` | The month's average day: mean net generation in local hour 14 over the complete days | MW | 654 |
| `avg_net_generation_mw_h15` | The month's average day: mean net generation in local hour 15 over the complete days | MW | 654 |
| `avg_net_generation_mw_h16` | The month's average day: mean net generation in local hour 16 over the complete days | MW | 654 |
| `avg_net_generation_mw_h17` | The month's average day: mean net generation in local hour 17 over the complete days | MW | 654 |
| `avg_net_generation_mw_h18` | The month's average day: mean net generation in local hour 18 over the complete days | MW | 654 |
| `avg_net_generation_mw_h19` | The month's average day: mean net generation in local hour 19 over the complete days | MW | 654 |
| `avg_net_generation_mw_h20` | The month's average day: mean net generation in local hour 20 over the complete days | MW | 654 |
| `avg_net_generation_mw_h21` | The month's average day: mean net generation in local hour 21 over the complete days | MW | 654 |
| `avg_net_generation_mw_h22` | The month's average day: mean net generation in local hour 22 over the complete days | MW | 654 |
| `avg_net_generation_mw_h23` | The month's average day: mean net generation in local hour 23 over the complete days | MW | 654 |
| `avg_nuclear_mw_h00` | The month's average day: mean nuclear in local hour 00 over the complete days | MW | 654 |
| `avg_nuclear_mw_h01` | The month's average day: mean nuclear in local hour 01 over the complete days | MW | 654 |
| `avg_nuclear_mw_h02` | The month's average day: mean nuclear in local hour 02 over the complete days | MW | 654 |
| `avg_nuclear_mw_h03` | The month's average day: mean nuclear in local hour 03 over the complete days | MW | 654 |
| `avg_nuclear_mw_h04` | The month's average day: mean nuclear in local hour 04 over the complete days | MW | 654 |
| `avg_nuclear_mw_h05` | The month's average day: mean nuclear in local hour 05 over the complete days | MW | 654 |
| `avg_nuclear_mw_h06` | The month's average day: mean nuclear in local hour 06 over the complete days | MW | 654 |
| `avg_nuclear_mw_h07` | The month's average day: mean nuclear in local hour 07 over the complete days | MW | 654 |
| `avg_nuclear_mw_h08` | The month's average day: mean nuclear in local hour 08 over the complete days | MW | 654 |
| `avg_nuclear_mw_h09` | The month's average day: mean nuclear in local hour 09 over the complete days | MW | 654 |
| `avg_nuclear_mw_h10` | The month's average day: mean nuclear in local hour 10 over the complete days | MW | 654 |
| `avg_nuclear_mw_h11` | The month's average day: mean nuclear in local hour 11 over the complete days | MW | 654 |
| `avg_nuclear_mw_h12` | The month's average day: mean nuclear in local hour 12 over the complete days | MW | 654 |
| `avg_nuclear_mw_h13` | The month's average day: mean nuclear in local hour 13 over the complete days | MW | 654 |
| `avg_nuclear_mw_h14` | The month's average day: mean nuclear in local hour 14 over the complete days | MW | 654 |
| `avg_nuclear_mw_h15` | The month's average day: mean nuclear in local hour 15 over the complete days | MW | 654 |
| `avg_nuclear_mw_h16` | The month's average day: mean nuclear in local hour 16 over the complete days | MW | 654 |
| `avg_nuclear_mw_h17` | The month's average day: mean nuclear in local hour 17 over the complete days | MW | 654 |
| `avg_nuclear_mw_h18` | The month's average day: mean nuclear in local hour 18 over the complete days | MW | 654 |
| `avg_nuclear_mw_h19` | The month's average day: mean nuclear in local hour 19 over the complete days | MW | 654 |
| `avg_nuclear_mw_h20` | The month's average day: mean nuclear in local hour 20 over the complete days | MW | 654 |
| `avg_nuclear_mw_h21` | The month's average day: mean nuclear in local hour 21 over the complete days | MW | 654 |
| `avg_nuclear_mw_h22` | The month's average day: mean nuclear in local hour 22 over the complete days | MW | 654 |
| `avg_nuclear_mw_h23` | The month's average day: mean nuclear in local hour 23 over the complete days | MW | 654 |
| `avg_other_mw_h00` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 00 over the complete days | MW | 654 |
| `avg_other_mw_h01` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 01 over the complete days | MW | 654 |
| `avg_other_mw_h02` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 02 over the complete days | MW | 654 |
| `avg_other_mw_h03` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 03 over the complete days | MW | 654 |
| `avg_other_mw_h04` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 04 over the complete days | MW | 654 |
| `avg_other_mw_h05` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 05 over the complete days | MW | 654 |
| `avg_other_mw_h06` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 06 over the complete days | MW | 654 |
| `avg_other_mw_h07` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 07 over the complete days | MW | 654 |
| `avg_other_mw_h08` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 08 over the complete days | MW | 654 |
| `avg_other_mw_h09` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 09 over the complete days | MW | 654 |
| `avg_other_mw_h10` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 10 over the complete days | MW | 654 |
| `avg_other_mw_h11` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 11 over the complete days | MW | 654 |
| `avg_other_mw_h12` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 12 over the complete days | MW | 654 |
| `avg_other_mw_h13` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 13 over the complete days | MW | 654 |
| `avg_other_mw_h14` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 14 over the complete days | MW | 654 |
| `avg_other_mw_h15` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 15 over the complete days | MW | 654 |
| `avg_other_mw_h16` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 16 over the complete days | MW | 654 |
| `avg_other_mw_h17` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 17 over the complete days | MW | 654 |
| `avg_other_mw_h18` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 18 over the complete days | MW | 654 |
| `avg_other_mw_h19` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 19 over the complete days | MW | 654 |
| `avg_other_mw_h20` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 20 over the complete days | MW | 654 |
| `avg_other_mw_h21` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 21 over the complete days | MW | 654 |
| `avg_other_mw_h22` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 22 over the complete days | MW | 654 |
| `avg_other_mw_h23` | The month's average day: mean other sources (oil, geothermal and unnamed) in local hour 23 over the complete days | MW | 654 |
| `avg_solar_mw_h00` | The month's average day: mean solar in local hour 00 over the complete days | MW | 654 |
| `avg_solar_mw_h01` | The month's average day: mean solar in local hour 01 over the complete days | MW | 654 |
| `avg_solar_mw_h02` | The month's average day: mean solar in local hour 02 over the complete days | MW | 654 |
| `avg_solar_mw_h03` | The month's average day: mean solar in local hour 03 over the complete days | MW | 654 |
| `avg_solar_mw_h04` | The month's average day: mean solar in local hour 04 over the complete days | MW | 654 |
| `avg_solar_mw_h05` | The month's average day: mean solar in local hour 05 over the complete days | MW | 654 |
| `avg_solar_mw_h06` | The month's average day: mean solar in local hour 06 over the complete days | MW | 654 |
| `avg_solar_mw_h07` | The month's average day: mean solar in local hour 07 over the complete days | MW | 654 |
| `avg_solar_mw_h08` | The month's average day: mean solar in local hour 08 over the complete days | MW | 654 |
| `avg_solar_mw_h09` | The month's average day: mean solar in local hour 09 over the complete days | MW | 654 |
| `avg_solar_mw_h10` | The month's average day: mean solar in local hour 10 over the complete days | MW | 654 |
| `avg_solar_mw_h11` | The month's average day: mean solar in local hour 11 over the complete days | MW | 654 |
| `avg_solar_mw_h12` | The month's average day: mean solar in local hour 12 over the complete days | MW | 654 |
| `avg_solar_mw_h13` | The month's average day: mean solar in local hour 13 over the complete days | MW | 654 |
| `avg_solar_mw_h14` | The month's average day: mean solar in local hour 14 over the complete days | MW | 654 |
| `avg_solar_mw_h15` | The month's average day: mean solar in local hour 15 over the complete days | MW | 654 |
| `avg_solar_mw_h16` | The month's average day: mean solar in local hour 16 over the complete days | MW | 654 |
| `avg_solar_mw_h17` | The month's average day: mean solar in local hour 17 over the complete days | MW | 654 |
| `avg_solar_mw_h18` | The month's average day: mean solar in local hour 18 over the complete days | MW | 654 |
| `avg_solar_mw_h19` | The month's average day: mean solar in local hour 19 over the complete days | MW | 654 |
| `avg_solar_mw_h20` | The month's average day: mean solar in local hour 20 over the complete days | MW | 654 |
| `avg_solar_mw_h21` | The month's average day: mean solar in local hour 21 over the complete days | MW | 654 |
| `avg_solar_mw_h22` | The month's average day: mean solar in local hour 22 over the complete days | MW | 654 |
| `avg_solar_mw_h23` | The month's average day: mean solar in local hour 23 over the complete days | MW | 654 |
| `avg_storage_mw_h00` | The month's average day: mean storage (negative when charging) in local hour 00 over the complete days | MW | 654 |
| `avg_storage_mw_h01` | The month's average day: mean storage (negative when charging) in local hour 01 over the complete days | MW | 654 |
| `avg_storage_mw_h02` | The month's average day: mean storage (negative when charging) in local hour 02 over the complete days | MW | 654 |
| `avg_storage_mw_h03` | The month's average day: mean storage (negative when charging) in local hour 03 over the complete days | MW | 654 |
| `avg_storage_mw_h04` | The month's average day: mean storage (negative when charging) in local hour 04 over the complete days | MW | 654 |
| `avg_storage_mw_h05` | The month's average day: mean storage (negative when charging) in local hour 05 over the complete days | MW | 654 |
| `avg_storage_mw_h06` | The month's average day: mean storage (negative when charging) in local hour 06 over the complete days | MW | 654 |
| `avg_storage_mw_h07` | The month's average day: mean storage (negative when charging) in local hour 07 over the complete days | MW | 654 |
| `avg_storage_mw_h08` | The month's average day: mean storage (negative when charging) in local hour 08 over the complete days | MW | 654 |
| `avg_storage_mw_h09` | The month's average day: mean storage (negative when charging) in local hour 09 over the complete days | MW | 654 |
| `avg_storage_mw_h10` | The month's average day: mean storage (negative when charging) in local hour 10 over the complete days | MW | 654 |
| `avg_storage_mw_h11` | The month's average day: mean storage (negative when charging) in local hour 11 over the complete days | MW | 654 |
| `avg_storage_mw_h12` | The month's average day: mean storage (negative when charging) in local hour 12 over the complete days | MW | 654 |
| `avg_storage_mw_h13` | The month's average day: mean storage (negative when charging) in local hour 13 over the complete days | MW | 654 |
| `avg_storage_mw_h14` | The month's average day: mean storage (negative when charging) in local hour 14 over the complete days | MW | 654 |
| `avg_storage_mw_h15` | The month's average day: mean storage (negative when charging) in local hour 15 over the complete days | MW | 654 |
| `avg_storage_mw_h16` | The month's average day: mean storage (negative when charging) in local hour 16 over the complete days | MW | 654 |
| `avg_storage_mw_h17` | The month's average day: mean storage (negative when charging) in local hour 17 over the complete days | MW | 654 |
| `avg_storage_mw_h18` | The month's average day: mean storage (negative when charging) in local hour 18 over the complete days | MW | 654 |
| `avg_storage_mw_h19` | The month's average day: mean storage (negative when charging) in local hour 19 over the complete days | MW | 654 |
| `avg_storage_mw_h20` | The month's average day: mean storage (negative when charging) in local hour 20 over the complete days | MW | 654 |
| `avg_storage_mw_h21` | The month's average day: mean storage (negative when charging) in local hour 21 over the complete days | MW | 654 |
| `avg_storage_mw_h22` | The month's average day: mean storage (negative when charging) in local hour 22 over the complete days | MW | 654 |
| `avg_storage_mw_h23` | The month's average day: mean storage (negative when charging) in local hour 23 over the complete days | MW | 654 |
| `avg_wind_mw_h00` | The month's average day: mean wind in local hour 00 over the complete days | MW | 654 |
| `avg_wind_mw_h01` | The month's average day: mean wind in local hour 01 over the complete days | MW | 654 |
| `avg_wind_mw_h02` | The month's average day: mean wind in local hour 02 over the complete days | MW | 654 |
| `avg_wind_mw_h03` | The month's average day: mean wind in local hour 03 over the complete days | MW | 654 |
| `avg_wind_mw_h04` | The month's average day: mean wind in local hour 04 over the complete days | MW | 654 |
| `avg_wind_mw_h05` | The month's average day: mean wind in local hour 05 over the complete days | MW | 654 |
| `avg_wind_mw_h06` | The month's average day: mean wind in local hour 06 over the complete days | MW | 654 |
| `avg_wind_mw_h07` | The month's average day: mean wind in local hour 07 over the complete days | MW | 654 |
| `avg_wind_mw_h08` | The month's average day: mean wind in local hour 08 over the complete days | MW | 654 |
| `avg_wind_mw_h09` | The month's average day: mean wind in local hour 09 over the complete days | MW | 654 |
| `avg_wind_mw_h10` | The month's average day: mean wind in local hour 10 over the complete days | MW | 654 |
| `avg_wind_mw_h11` | The month's average day: mean wind in local hour 11 over the complete days | MW | 654 |
| `avg_wind_mw_h12` | The month's average day: mean wind in local hour 12 over the complete days | MW | 654 |
| `avg_wind_mw_h13` | The month's average day: mean wind in local hour 13 over the complete days | MW | 654 |
| `avg_wind_mw_h14` | The month's average day: mean wind in local hour 14 over the complete days | MW | 654 |
| `avg_wind_mw_h15` | The month's average day: mean wind in local hour 15 over the complete days | MW | 654 |
| `avg_wind_mw_h16` | The month's average day: mean wind in local hour 16 over the complete days | MW | 654 |
| `avg_wind_mw_h17` | The month's average day: mean wind in local hour 17 over the complete days | MW | 654 |
| `avg_wind_mw_h18` | The month's average day: mean wind in local hour 18 over the complete days | MW | 654 |
| `avg_wind_mw_h19` | The month's average day: mean wind in local hour 19 over the complete days | MW | 654 |
| `avg_wind_mw_h20` | The month's average day: mean wind in local hour 20 over the complete days | MW | 654 |
| `avg_wind_mw_h21` | The month's average day: mean wind in local hour 21 over the complete days | MW | 654 |
| `avg_wind_mw_h22` | The month's average day: mean wind in local hour 22 over the complete days | MW | 654 |
| `avg_wind_mw_h23` | The month's average day: mean wind in local hour 23 over the complete days | MW | 654 |
| `coal_mwh` | Output of coal over the month's complete days | MWh | 654 |
| `coal_share_pct` | Share of coal in the sum of the sources over the month's complete days | pct | 654 |
| `days_held` | The month's complete days (every hour of the local day held), the days every figure is over | count | 654 |
| `days_in_month` | The days of the month | count | 654 |
| `hydro_mwh` | Output of hydro over the month's complete days | MWh | 654 |
| `hydro_share_pct` | Share of hydro in the sum of the sources over the month's complete days | pct | 654 |
| `natural_gas_mwh` | Output of natural gas over the month's complete days | MWh | 654 |
| `natural_gas_share_pct` | Share of natural gas in the sum of the sources over the month's complete days | pct | 654 |
| `net_generation_mwh` | Net generation over the month's complete days | MWh | 654 |
| `nuclear_mwh` | Output of nuclear over the month's complete days | MWh | 654 |
| `nuclear_share_pct` | Share of nuclear in the sum of the sources over the month's complete days | pct | 654 |
| `other_mwh` | Output of other sources (oil, geothermal and unnamed) over the month's complete days | MWh | 654 |
| `other_share_pct` | Share of other sources (oil, geothermal and unnamed) in the sum of the sources over the month's complete days | pct | 654 |
| `solar_mwh` | Output of solar over the month's complete days | MWh | 654 |
| `solar_share_pct` | Share of solar in the sum of the sources over the month's complete days | pct | 654 |
| `storage_mwh` | Output of storage (negative when charging) over the month's complete days | MWh | 654 |
| `storage_share_pct` | Share of storage (negative when charging) in the sum of the sources over the month's complete days | pct | 654 |
| `wind_mwh` | Output of wind over the month's complete days | MWh | 654 |
| `wind_share_pct` | Share of wind in the sum of the sources over the month's complete days | pct | 654 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/generation_mix_hourly_profile.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
