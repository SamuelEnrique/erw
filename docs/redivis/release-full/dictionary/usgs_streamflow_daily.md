# `usgs_streamflow_daily`

The daily mean discharge (river flow) at one of eight USGS gauges below large hydropower plants on one day, from NWIS daily values.

| | |
|---|---|
| Shape | series (usgs family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the USGS's local calendar day written at 00:00:00Z; freq P1D. |
| Span | 2015-01-01T00:00:00Z to 2026-10-22T00:00:00Z (P1D) |
| Rows | 33,421 in the staged file; 33,421 in coverage.csv; 33,421 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T22:37:20Z to 2026-10-23T22:38:29Z (each row's retrieved_at); header: Retrieved: 20261023T230029Z (UTC) by warehouse/connectors/usgs_streamflow.py; the latest answer retrieved 2026-10-23T22:38:29Z |
| Revisions | Rewritten whole by each run (write_snapshot); provisional values (P) can be revised, and approved values revised later carry R. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | ft3/s |
| Publishers | U.S. Geological Survey (USGS) |
| Source | U.S. Geological Survey (USGS), National Water Information System, daily values (discharge, daily mean), https://waterservices.usgs.gov/nwis/dv/ |
| License | may be public (USGS: USGS-authored or produced data and information are in the public domain; see license_verdicts.csv). Cite the U.S. Geological Survey. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usgs_streamflow_daily.md |

## Cite

U.S. Geological Survey (USGS). National Water Information System, daily values (discharge, daily mean). Via the Energy Research Warehouse (ERW), table `usgs_streamflow_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usgs_gauge:<USGS site number>. Type: text. values: usgs_gauge:06342500, usgs_gauge:09380000, usgs_gauge:09421500, usgs_gauge:11370500, usgs_gauge:11407000, usgs_gauge:12436500, usgs_gauge:13290450, usgs_gauge:14105700 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-10-22T00:00:00Z; 4313 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 505.0, highest 513000.0; 2545 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: ft3/s (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the gauge. Type: text. values: US-AZ, US-CA, US-ND, US-OR, US-WA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The gauge's name as the USGS writes it, not a pricing node. Type: text. values: COLORADO RIVER AT LEES FERRY, AZ, COLORADO RV BLW HOOVER DAM, AZ-NV, COLUMBIA RIVER AT GRAND COULEE, WA, COLUMBIA RIVER AT THE DALLES, OR, FEATHER R A OROVILLE CA, MISSOURI RIVER AT BISMARCK, ND, SACRAMENTO R A KESWICK CA, SNAKE RIVER AT HELLS CANYON DAM ID-OR STATE LINE (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usgs:nwis_daily_values (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=06342500&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=09380000&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=09421500&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=11370500&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=11407000&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=12436500&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=13290450&parameterCd=00060&statCd=00003&startDT=2015-01-01, https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=14105700&parameterCd=00060&statCd=00003&startDT=2015-01-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T22:37:20Z, 2026-10-23T22:38:16Z, 2026-10-23T22:38:18Z, 2026-10-23T22:38:20Z, 2026-10-23T22:38:23Z, 2026-10-23T22:38:25Z, 2026-10-23T22:38:27Z, 2026-10-23T22:38:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_site` | The USGS site number of the gauge | none | Type: integer. values: 06342500, 09380000, 09421500, 11370500, 11407000, 12436500, 13290450, 14105700 (read 2026-11-20). An empty cell: never empty. |
| `x_plant` | The hydropower plant above the gauge | none | Type: text. values: Garrison, Glen Canyon, Grand Coulee, Hells Canyon, Hoover, Oroville, Shasta, The Dalles (read 2026-11-20). An empty cell: never empty. |
| `x_qual` | The USGS's qualification codes of the value, joined by ':' (A approved, P provisional, e estimated, R revised) | none | Type: text. values: A, A:R, A:e, P, P:e (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `discharge` | The day's mean discharge at the gauge, ft3/s (cubic feet a second) | ft3/s | 33,421 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usgs_streamflow_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
