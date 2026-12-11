# `ercot_wind_solar_hsl_daily`

ERCOT's system-wide wind or solar output, High Sustained Limit (HSL), or output below the HSL, summed over one operating day.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the ERCOT operating day (Central) at 00:00:00Z; a day is written only with every hour's output and HSL. |
| Span | 2026-09-19T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 444 in the staged file; 444 in coverage.csv; 444 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-27T08:30:58Z to 2026-12-11T15:00:45Z (each row's retrieved_at); header: Retrieved: 20261211T150035Z (UTC) by warehouse/connectors/curtailment.py |
| Revisions | Merged by (entity, variable, ts_utc); a daily run reads the last postings of the last three publish days, and a day read again replaces the one held. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Wind and Solar Power Production, Hourly Averaged Actual and Forecasted Values (NP4-732-CD, NP4-745-CD), https://www.ercot.com/mp/data-products/data-product-details?id=NP4-732-CD |
| License | public (ERCOT: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_wind_solar_hsl_daily.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Wind and Solar Power Production, Hourly Averaged Actual and Forecasted Values (NP4-732-CD, NP4-745-CD). Via the Energy Research Warehouse (ERW), table `ercot_wind_solar_hsl_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system in every row: ERCOT's whole system. Type: text. values: ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-19T00:00:00Z, latest 2026-11-15T00:00:00Z; 50 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 2600.84, highest 653022.27; 300 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:np4_732_745 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1277035825, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1277448708, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1277855609; 50 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-27T08:30:58Z, latest 2026-11-16T14:49:57Z; 33 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_below_hsl_mwh` | Solar output below the HSL: the sum over hours of HSL less GEN where positive, MWh; the ERW's estimate of curtailment, not ERCOT's figure | MWh | 74 |
| `solar_generation_mwh` | Solar output in the day: the sum of ERCOT's hourly system-wide GEN, MWh | MWh | 74 |
| `solar_hsl_mwh` | The sum of the hourly system-wide High Sustained Limit of solar, MWh | MWh | 74 |
| `wind_below_hsl_mwh` | Wind output below the HSL: the sum over hours of HSL less GEN where positive, MWh; the ERW's estimate of curtailment, not ERCOT's figure | MWh | 74 |
| `wind_generation_mwh` | Wind output in the day: the sum of ERCOT's hourly system-wide GEN, MWh | MWh | 74 |
| `wind_hsl_mwh` | The sum of the hourly system-wide High Sustained Limit of wind (the output the resources report they could sustain), MWh | MWh | 74 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_wind_solar_hsl_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
