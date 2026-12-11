# `carbon_intensity_monthly`

One balancing authority's value of one carbon intensity measure over one UTC month.

| | |
|---|---|
| Shape | series (carbon family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the UTC month at 00:00:00Z (freq P1M). |
| Span | 2018-07-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 4,346 in the staged file; 4,346 in coverage.csv; 4,346 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-30T00:30:58Z to 2026-12-11T14:50:23Z (each row's retrieved_at); header: Retrieved: 20261211T145019Z (UTC) by warehouse/derived/carbon_intensity.py |
| Revisions | Rewritten whole by each run of the builder; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | count; kgCO2/MWh |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, California's carbon intensity of generation from the join of 16 December 2025 (docs/methods/eia930_caiso_break.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_caiso_break.md; Energy Research Warehouse (ERW), derived, Carbon intensity per balancing authority (docs/methods/emissions.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/emissions.md |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/emissions.md |

## Cite

Energy Research Warehouse (ERW), derived. California's carbon intensity of generation from the join of 16 December 2025 (docs/methods/eia930_caiso_break.md); Carbon intensity per balancing authority (docs/methods/emissions.md). Via the Energy Research Warehouse (ERW), table `carbon_intensity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>, the seven ISO balancing authorities and US48. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T00:00:00Z, latest 2026-11-01T00:00:00Z; 101 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 4.4718, highest 744.0; 1530 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, kgCO2/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-DE,US-DC,US-IL,US-IN,US-KY,US-MD,US-MI,US-NJ,US-NC,US-OH,US-PA,US-TN,US-VA,US-WV, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:carbon_intensity, erw:carbon_intensity_caiso (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_caiso_break.md, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/emissions.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-17T04:13:59Z, 2026-11-17T04:43:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp, us48 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `intensity_demand` | kg of CO2 per MWh of demand over a UTC month whose every day is complete: the month's CO2 consumed over its demand | kgCO2/MWh | 629 |
| `intensity_demand_hours_held` | Hours of the month with intensity_demand written (of 24 times its days, UTC) | count | 802 |
| `intensity_demand_over_held_hours` | The month's CO2 consumed over its demand in the hours held, written where at least 90 percent of the month's hours are held | kgCO2/MWh | 751 |
| `intensity_generation` | kg of CO2 per MWh generated over a UTC month whose every day is complete: the month's CO2 generated over its net generation | kgCO2/MWh | 633 |
| `intensity_generation_hours_held` | Hours of the month with intensity_generation written (of 24 times its days, UTC) | count | 790 |
| `intensity_generation_over_held_hours` | The month's CO2 generated over its net generation in the hours held, written where at least 90 percent of the month's hours are held | kgCO2/MWh | 741 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/carbon_intensity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
