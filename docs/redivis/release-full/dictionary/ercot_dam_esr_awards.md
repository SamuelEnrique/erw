# `ercot_dam_esr_awards`

One ERCOT Energy Storage Resource (a battery) in one hour of the day-ahead market, its High Sustained Limit with its awards and limits as ERCOT's 60-day disclosure prints them.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC (ERCOT gives the Delivery Date and the Hour Ending in Central prevailing time). |
| Span | 2025-12-06T06:00:00Z to 2026-09-03T04:00:00Z (PT1H) |
| Rows | 2,058,357 in the staged file; 2,058,357 in coverage.csv; 2,058,357 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T21:33:39Z to 2026-11-21T15:23:15Z (each row's retrieved_at); header: Retrieved: 20261121T152311Z (UTC) by warehouse/connectors/ercot_dam_esr.py; each row's retrieved_at is when its zip was downloaded, vintage when ERCOT published it (the operating day plus 60 days), source_url the zip. 246 zips in warehouse/raw/ercot_60d_dam/zips/manifest.csv. |
| Revisions | One operating day appended at a time after the last held; a day is never rewritten once held. vintage is ERCOT's publication time of the day's zip (the operating day plus 60 days). |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261121T153638Z-github (2026-11-21T15:36:38Z) |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), 60-Day DAM Disclosure Reports (the file 60d_DAM_ESR_Data: Energy Storage Resources), https://www.ercot.com/mp/data-products/data-product-details?id=NP3-966-ER |
| License | public. ERCOT's terms (https://www.ercot.com/help/terms): "The publicly available contents of this website may be used, reproduced, and redistributed, provided that the contents are not modified and that you maintain all copyright and other notices contained in the contents, including this Agreement. Notwithstanding the foregoing, raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_dam_esr_awards.md |

## Cite

Electric Reliability Council of Texas (ERCOT). 60-Day DAM Disclosure Reports (the file 60d_DAM_ESR_Data: Energy Storage Resources). Via the Energy Research Warehouse (ERW), table `ercot_dam_esr_awards`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<Resource Name>, the storage resource. Type: text. for example ercot:ABINDUST_ESR1, ercot:ADL_ESR1, ercot:AE_ESR1; 339 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-12-06T06:00:00Z, latest 2026-09-01T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -9.9, highest 240.0; 1141 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The resource's settlement point. Type: text. for example ABINDUST_RN, ADL_RN, AE_RN; 295 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP3-966-ER (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1190045004, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1190315373, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1190560109; 269 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-04T21:33:39Z, latest 2026-11-15T15:54:05Z; 269 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: ERCOT's publication time of the day's zip; its Central date is the operating day plus 60 days. Type: utc time. earliest 2026-02-04T22:53:33Z, latest 2026-10-30T12:41:46Z; 269 distinct values (read 2026-11-20). |
| `x_qse` | The scheduling entity (QSE) of the resource, ERCOT's code | none | Type: text. for example QAETE1, QAETEL, QAMA1; 120 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: QSE. |
| `x_dme` | The Decision Making Entity (DME) controlling the resource, as ERCOT codes it: the entity that the resource's owner declares to ERCOT (Managed Capacity Declaration) as having control over how the resource is offered or scheduled (ERCOT Nodal Pro [...] | none | Type: text. for example Y2WPER, YAETEL, YAGPC2; 185 distinct values (read 2026-11-20). An empty cell: ERCOT's cell is blank. The source's name: DME. |
| `x_resource_status` | ERCOT's Resource Status of the energy storage resource for the hour, as printed (ERCOT Nodal Protocols, Section 3.9.1, the statuses for ESRs): ON (On-Line Resource with Energy Bid/Offer Curve), ONOS (On-Line Resource with Output Schedule), ONTE [...] | none | Type: text. values: ON, ONOS, ONTEST, OUT (read 2026-11-20). An empty cell: never empty. The source's name: Resource Status. |
| `x_lsl_mw` | The resource's Low Sustained Limit for the hour (negative: charging) | MW | Unit: MW. Type: number. lowest -240.0, highest 156.0; 376 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: LSL. |
| `x_energy_award_mw` | The day-ahead energy award (negative is a purchase, charging) | MW | Unit: MW. Type: number. lowest -240.0, highest 216.0; 2982 distinct values (read 2026-11-20). An empty cell: No award (a blank award stays blank, not zero). The source's name: Awarded Quantity. |
| `x_energy_price_usd_per_mwh` | The day-ahead energy price at the resource's own settlement point | USD/MWh | Unit: USD/MWh. Type: number. lowest -205.72, highest 22618.19; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Energy Settlement Point Price. |
| `x_regup_award_mw` | The day-ahead award of Regulation Up | MW | Unit: MW. Type: number. lowest 0.0, highest 350.0; 1708 distinct values (read 2026-11-20). An empty cell: No award. The source's name: RegUp Awarded. |
| `x_regup_mcpc` | The day-ahead market clearing price for capacity (MCPC) of Regulation Up | USD per MW per hour | Unit: USD per MW per hour. Type: number. lowest 0.0, highest 896.96; 776 distinct values (read 2026-11-20). An empty cell: Blank on the same rows as the award columns (no ancillary service award printed). The source's name: RegUp MCPC. |
| `x_regdn_award_mw` | The day-ahead award of Regulation Down | MW | Unit: MW. Type: number. lowest 0.0, highest 308.9; 1633 distinct values (read 2026-11-20). An empty cell: No award. The source's name: RegDown Awarded. |
| `x_regdn_mcpc` | The day-ahead market clearing price for capacity (MCPC) of Regulation Down | USD per MW per hour | Unit: USD per MW per hour. Type: number. lowest 0.0, highest 26.71; 560 distinct values (read 2026-11-20). An empty cell: Blank on the same rows as the award columns (no ancillary service award printed). The source's name: RegDown MCPC. |
| `x_rrspfr_award_mw` | The day-ahead award of Responsive Reserve, its PFR kind | MW | Unit: MW. Type: number. lowest 0.0, highest 157.0; 1560 distinct values (read 2026-11-20). An empty cell: No award. The source's name: RRSPFR Awarded. |
| `x_rrsffr_award_mw` | The day-ahead award of Responsive Reserve, its FFR kind | MW | Unit: MW. Type: number. lowest 0.0, highest 62.5; 340 distinct values (read 2026-11-20). An empty cell: No award. The source's name: RRSFFR Awarded. |
| `x_rrsufr_award_mw` | The day-ahead award of Responsive Reserve, its UFR kind | MW | Unit: MW. Type: integer. values: 0 (read 2026-11-20). An empty cell: No award. The source's name: RRSUFR Awarded. |
| `x_rrs_mcpc` | The day-ahead market clearing price for capacity (MCPC) of Responsive Reserve, one price for its three kinds | USD per MW per hour | Unit: USD per MW per hour. Type: number. lowest 0.05, highest 999.02; 602 distinct values (read 2026-11-20). An empty cell: Blank on the same rows as the award columns (no ancillary service award printed). The source's name: RRS MCPC. |
| `x_ecrs_award_mw` | The day-ahead award of ERCOT Contingency Reserve Service (ECRS) | MW | Unit: MW. Type: number. lowest 0.0, highest 240.0; 1747 distinct values (read 2026-11-20). An empty cell: No award. The source's name: ECRSSD Awarded. |
| `x_ecrs_mcpc` | The day-ahead market clearing price for capacity (MCPC) of ECRS | USD per MW per hour | Unit: USD per MW per hour. Type: number. lowest 0.01, highest 1000.65; 669 distinct values (read 2026-11-20). An empty cell: Blank on the same rows as the award columns (no ancillary service award printed). The source's name: ECRS MCPC. |
| `x_nonspin_award_mw` | The day-ahead award of Non-Spinning Reserve (Non-Spin) | MW | Unit: MW. Type: number. lowest 0.0, highest 302.0; 1369 distinct values (read 2026-11-20). An empty cell: No award. The source's name: NonSpin Awarded. |
| `x_nonspin_mcpc` | The day-ahead market clearing price for capacity (MCPC) of Non-Spin | USD per MW per hour | Unit: USD per MW per hour. Type: number. lowest 0.25, highest 432.13; 975 distinct values (read 2026-11-20). An empty cell: Blank on the same rows as the award columns (no ancillary service award printed). The source's name: NonSpin MCPC. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `hsl_mw` | The resource's High Sustained Limit (HSL) for the hour, the most it can sustain, MW, as ERCOT prints it | MW | 2,058,357 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_dam_esr_awards.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
