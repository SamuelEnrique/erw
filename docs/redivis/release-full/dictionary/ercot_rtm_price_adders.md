# `ercot_rtm_price_adders`

One of ERCOT's real-time reserve price adders (added to the real-time energy price) over one hour, its time-weighted mean or its highest interval value.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC (ERCOT publishes a row per SCED interval, stamped in Central time); an hour is written only when all of its seconds are covered. |
| Span | 2014-06-01T06:00:00Z to 2026-12-06T04:00:00Z (PT1H) |
| Rows | 604,164 in the staged file; 603,828 in coverage.csv; 604,164 in the Redivis draft |
| Checked | draft = file; file 604,164 rows against coverage 603,828 (coverage's run 2026-11-29T17:55:00Z, to 2026-11-29T04:00:00Z; the file's run 2026-12-06T17:56:08Z, to 2026-12-06T04:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-13T06:34:15Z to 2026-12-06T17:56:14Z (each row's retrieved_at); header: Retrieved: 20261206T175608Z (UTC) by warehouse/connectors/ercot_rt_adders.py |
| Revisions | Merged by (entity, variable, ts_utc); ERCOT republishes the current year's workbook weekly, and a run that finds it rereads it and replaces that year's rows. vintage is the document's publish time. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Historical Real-Time ORDC and Reliability Deployment Price Adders and Reserves, https://www.ercot.com/mp/data-products/data-product-details?id=NP6-792-ER |
| License | public. ERCOT terms of use, item 5: raw data in public portions of the website may be used, reproduced, and redistributed in compilations, charts, and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_rtm_price_adders.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Historical Real-Time ORDC and Reliability Deployment Price Adders and Reserves. Via the Energy Research Warehouse (ERW), table `ercot_rtm_price_adders`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system in every row: ERCOT's whole system. Type: text. values: ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-06-01T06:00:00Z, latest 2026-11-15T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 8993.6045; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The adder as ERCOT names it (RTORPA, RTOFFPA, RTORDPA, RTRDPA), not a place. Type: text. values: RTOFFPA, RTORDPA, RTORPA, RTRDPA (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP6-792-ER (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065495488, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1169113636, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1180319793, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1298996044, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=468554538, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=505964801, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=643552126, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=644817014, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=644817015, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=694452063, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=751366904, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=814938847, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=899479048, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=969827183 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-13T06:34:15Z, 2026-10-13T06:34:23Z, 2026-10-13T06:34:28Z, 2026-10-13T06:34:32Z, 2026-10-13T06:34:36Z, 2026-10-13T06:34:41Z, 2026-10-13T06:34:45Z, 2026-10-13T06:34:49Z, 2026-10-13T06:34:54Z, 2026-10-13T06:34:57Z, 2026-10-13T06:35:03Z, 2026-10-13T06:35:07Z, 2026-10-13T06:35:10Z, 2026-11-15T17:50:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The publish time of ERCOT's yearly workbook the row came from. Type: utc time. values: 2015-01-02T16:00:28Z, 2016-01-07T21:44:38Z, 2019-01-08T15:53:35Z, 2019-01-17T20:19:27Z, 2020-01-02T18:30:02Z, 2021-01-01T15:26:33Z, 2022-01-01T15:26:31Z, 2023-03-02T20:04:14Z, 2024-01-01T15:09:09Z, 2025-01-01T15:09:34Z, 2025-12-08T17:21:55Z, 2026-01-08T23:58:14Z, 2026-11-15T16:12:49Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `rtoffpa_max` | Off-line reserve price adder (RTOFFPA), the largest value an interval of the hour carried, USD/MWh | USD/MWh | 100,878 |
| `rtoffpa_mean` | Off-line reserve price adder (RTOFFPA), the hour's time-weighted mean, USD/MWh (1 June 2014 to 4 December 2025) | USD/MWh | 100,878 |
| `rtordpa_max` | On-line reliability deployment price adder (RTORDPA), the largest value an interval of the hour carried, USD/MWh | USD/MWh | 91,547 |
| `rtordpa_mean` | On-line reliability deployment price adder (RTORDPA), the hour's time-weighted mean, USD/MWh (June 2015 to 4 December 2025) | USD/MWh | 91,547 |
| `rtorpa_max` | On-line reserve price adder (RTORPA), the largest value an interval of the hour carried, USD/MWh | USD/MWh | 100,878 |
| `rtorpa_mean` | On-line reserve price adder (RTORPA), the hour's time-weighted mean over the SCED intervals, USD/MWh (1 June 2014 to 4 December 2025) | USD/MWh | 100,878 |
| `rtrdpa_max` | Reliability deployment price adder for energy (RTRDPA), the largest value an interval of the hour carried, USD/MWh | USD/MWh | 8,779 |
| `rtrdpa_mean` | Reliability deployment price adder for energy (RTRDPA), the hour's time-weighted mean, USD/MWh (from 5 December 2025) | USD/MWh | 8,779 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_rtm_price_adders.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
