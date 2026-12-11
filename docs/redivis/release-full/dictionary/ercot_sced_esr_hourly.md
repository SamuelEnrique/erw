# `ercot_sced_esr_hourly`

One ERCOT Energy Storage Resource (a battery) in one hour of real-time dispatch (SCED), its telemetered net output and limits, state of charge and real-time ancillary service awards, from ERCOT's 60-day SCED disclosure.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC; operating days are Central (America/Chicago) days. |
| Span | 2026-02-01T06:00:00Z to 2026-08-28T04:00:00Z (PT1H) |
| Rows | 1,637,727 in the staged file; 1,637,727 in coverage.csv; 1,637,727 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-05T09:15:29Z to 2026-10-26T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261207T182136Z (UTC) by warehouse/connectors/ercot_sced_esr.py; each row's retrieved_at is when its zip was downloaded, vintage the day ERCOT published it (the operating day plus 60 days), source_url the zip. The zips are kept under warehouse/raw/ercot_60d_sced/zips/ with a manifest. |
| Revisions | Each operating day is reduced to resource-hours once and added; a day already reduced is not read again unless asked. vintage is the operating day plus 60 days at 00:00:00Z. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), 60-Day SCED Disclosure Reports (the file 60d_ESR_Data_in_SCED: Energy Storage Resources in real time), https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER |
| License | public. ERCOT's terms of use (https://www.ercot.com/help/terms): raw data in public portions of the website may be used, reproduced and redistributed in compilations, charts and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_sced_esr_hourly.md |

## Cite

Electric Reliability Council of Texas (ERCOT). 60-Day SCED Disclosure Reports (the file 60d_ESR_Data_in_SCED: Energy Storage Resources in real time). Via the Energy Research Warehouse (ERW), table `ercot_sced_esr_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<Resource Name>, the storage resource. Type: text. for example ercot:ABINDUST_ESR1, ercot:ADL_ESR1, ercot:AE_ESR1; 342 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-02-01T06:00:00Z, latest 2026-08-28T04:00:00Z; 4991 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -240.00002, highest 240.00002; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The resource's settlement point as ercot_dam_esr_awards names it; empty for the three resources that file never names. Type: text. for example ABINDUST_RN, ADL_RN, AE_RN; 293 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP3-965-ER (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1210699966, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1211087392, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1211618930; 208 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-05T09:15:29Z, latest 2026-10-26T17:49:02Z; 208 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The operating day plus 60 days at 00:00:00Z (when ERCOT publishes the disclosure). Type: utc time. earliest 2026-04-02T00:00:00Z, latest 2026-10-26T00:00:00Z; 208 distinct values (read 2026-11-20). |
| `x_qse` | The scheduling entity (QSE) of the resource, ERCOT's code | none | Type: text. for example QAETE1, QAETEL, QAMA1; 120 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: QSE. |
| `x_sced_runs` | The SCED dispatch runs in the hour that hold the resource | count | Unit: count. Type: integer. values: 11, 12, 13, 14, 15, 16, 17, 18, 19, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_net_q1_mwh` | Telemetered net output integrated over the hour's first 15-minute settlement interval (positive is discharge) | MWh | Unit: MWh. Type: number. lowest -60.000005, highest 60.000005; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_net_q2_mwh` | Telemetered net output integrated over the hour's second 15-minute settlement interval (positive is discharge) | MWh | Unit: MWh. Type: number. lowest -60.000005, highest 60.000005; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_net_q3_mwh` | Telemetered net output integrated over the hour's third 15-minute settlement interval (positive is discharge) | MWh | Unit: MWh. Type: number. lowest -60.000005, highest 60.000005; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_net_q4_mwh` | Telemetered net output integrated over the hour's fourth 15-minute settlement interval (positive is discharge); the four add up to the value | MWh | Unit: MWh. Type: number. lowest -60.000005, highest 60.000005; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_discharge_mwh` | The positive part of the integrated net output: energy discharged in the hour | MWh | Unit: MWh. Type: number. lowest 0.0, highest 240.00002; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_charge_mwh` | The negative part of the integrated net output, as a positive number: energy charged in the hour | MWh | Unit: MWh. Type: number. lowest 0.0, highest 240.00002; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_base_point_mwh` | The Base Point (what SCED instructed) integrated over the hour the same way | MWh | Unit: MWh. Type: number. lowest -240.000015, highest 240.000015; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Base Point. |
| `x_hsl_mw` | The hour's highest High Sustained Limit | MW | Unit: MW. Type: number. lowest -8.8, highest 240.0; 2335 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: HSL. |
| `x_lsl_mw` | The hour's lowest Low Sustained Limit (negative: charging) | MW | Unit: MW. Type: number. lowest -240.0, highest 195.0; 2248 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: LSL. |
| `x_soc_start_mwh` | The State of Charge (energy stored) at the hour's first SCED run | MWh | Unit: MWh. Type: number. lowest -703.6, highest 974.9; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State of Charge. |
| `x_soc_min_mwh` | The lowest State of Charge in the hour | MWh | Unit: MWh. Type: number. lowest -703.6, highest 974.9; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State of Charge. |
| `x_soc_max_mwh` | The highest State of Charge in the hour | MWh | Unit: MWh. Type: number. lowest -0.3718, highest 974.9; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State of Charge. |
| `x_as_regup_mwh` | The real-time award of Regulation Up integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 269.745653; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards REGUP. |
| `x_as_regdn_mwh` | The real-time award of Regulation Down integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 200.0; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards REGDN. |
| `x_as_rrspfr_mwh` | The real-time award of Responsive Reserve, PFR kind, integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 157.0; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards RRSPFR. |
| `x_as_rrsffr_mwh` | The real-time award of Responsive Reserve, FFR kind, integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 175.672674; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards RRSFFR. |
| `x_as_rrsufr_mwh` | The real-time award of Responsive Reserve, UFR kind, integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: integer. values: 0 (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards RRSUFR. |
| `x_as_ecrs_mwh` | The real-time award of ERCOT Contingency Reserve Service integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 237.127168; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards ECRS. |
| `x_as_nspin_mwh` | The real-time award of Non-Spin integrated over the hour (a MW for an hour) | MWh | Unit: MWh. Type: number. lowest 0.0, highest 118.98; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: AS Awards NSPIN. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_output_mwh` | The resource's Telemetered Net Output integrated over the hour, MWh (positive is discharge; each SCED run's MW held until the next run of the day, never across a run the resource is not in); telemetry, not the settlement meter | MWh | 1,637,727 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_sced_esr_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
