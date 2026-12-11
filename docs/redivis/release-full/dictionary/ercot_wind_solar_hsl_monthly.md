# `ercot_wind_solar_hsl_monthly`

ERCOT's wind or solar output, High Sustained Limit (HSL), or output below the HSL, summed over one Central month, system-wide or in one of ERCOT's wind or solar regions.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the Central (America/Chicago) month at 00:00:00Z. |
| Span | 2026-10-01T00:00:00Z to 2026-11-01T00:00:00Z (P1M) |
| Rows | 90 in the staged file; 90 in coverage.csv; 90 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-05T23:20:19Z to 2026-11-30T15:14:29Z (each row's retrieved_at); header: Retrieved: 20261130T151454Z (UTC) by warehouse/connectors/ercot_wind_solar_history.py --write, from the files --pull saved |
| Revisions | Merged by (entity, variable, ts_utc), built from ercot_wind_solar_hsl_hourly and nothing else; a month is written only with at least 95 percent of its hours held. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261130T162924Z-github (2026-11-30T16:29:24Z) |
| Units | MWh; count; pct |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERW derived table: ERCOT output below HSL by month, the ERW's estimate (docs/methods/curtailment.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/curtailment.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/curtailment.md |

## Cite

Energy Research Warehouse (ERW), derived. ERW derived table: ERCOT output below HSL by month, the ERW's estimate (docs/methods/curtailment.md). Via the Energy Research Warehouse (ERW), table `ercot_wind_solar_hsl_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system, ercot:wind:<REGION> (COASTAL, NORTH, PANHANDLE, SOUTH, WEST) or ercot:solar:<Region> (CenterEast, CenterWest, FarEast, FarWest, NorthWest, SouthEast): ERCOT's wind and solar regions, not its weather zones. Type: text. values: ercot:solar:CenterEast, ercot:solar:CenterWest, ercot:solar:FarEast, ercot:solar:FarWest, ercot:solar:NorthWest, ercot:solar:SouthEast, ercot:system, ercot:wind:COASTAL, ercot:wind:NORTH, ercot:wind:PANHANDLE, ercot:wind:SOUTH, ercot:wind:WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-10-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. values: 1113619.43, 2607227.26, 365821.2, 420812.25, 5.5953, 5061592.3, 590543.8, 6.3796, 613736.39, 6274391.08, 6537999.76, 695505.64, 744.0, 844441.06, 8668423.42, 874816.54, 877076.59, 911097.53, 922889.51, 9256808.64 (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region as ERCOT prints it; empty on the system-wide rows. Type: text. values: COASTAL, CenterEast, CenterWest, FarEast, FarWest, NORTH, NorthWest, PANHANDLE, SOUTH, SouthEast, WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_wind_solar_hsl_monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/warehouse/connectors/ercot_wind_solar_history.py (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-05T23:20:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_below_hsl_mwh` | Solar output below the HSL: the sum over hours of HSL less GEN where positive, MWh; the ERW's estimate of curtailment, not ERCOT's figure | MWh | 2 |
| `solar_below_hsl_share_pct` | solar_below_hsl_mwh over solar_hsl_mwh, times 100 | pct | 2 |
| `solar_generation_mwh` | Solar output in the month: the sum of hourly GEN, MWh | MWh | 14 |
| `solar_hours_held` | Hours of the month held for solar (with both GEN and HSL where the area has an HSL, with GEN for a region) | count | 14 |
| `solar_hours_in_month` | The hours the Central month has | count | 14 |
| `solar_hsl_mwh` | The sum of the hourly High Sustained Limit of solar, MWh (system-wide only) | MWh | 2 |
| `wind_below_hsl_mwh` | Wind output below the HSL: the sum over hours of HSL less GEN where positive, MWh; the ERW's estimate of curtailment, not ERCOT's figure | MWh | 2 |
| `wind_below_hsl_share_pct` | wind_below_hsl_mwh over wind_hsl_mwh, times 100 | pct | 2 |
| `wind_generation_mwh` | Wind output in the month: the sum of hourly GEN, MWh | MWh | 12 |
| `wind_hours_held` | Hours of the month held for wind (with both GEN and HSL where the area has an HSL, with GEN for a region) | count | 12 |
| `wind_hours_in_month` | The hours the Central month has | count | 12 |
| `wind_hsl_mwh` | The sum of the hourly High Sustained Limit of wind (the output the resources report they could sustain), MWh (system-wide only) | MWh | 2 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_wind_solar_hsl_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
