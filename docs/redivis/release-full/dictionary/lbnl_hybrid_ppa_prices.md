# `lbnl_hybrid_ppa_prices`

One PV plus battery hybrid power purchase agreement in Berkeley Lab's Utility-Scale Solar, 2025 Data Update, either greenfield (PV and battery contracted together) or a retrofit (a battery added to an operating PV plant).

| | |
|---|---|
| Shape | events (lbnl family; tier source) |
| Keys | event_id |
| Time | No time column; event_date is the PPA's execution date (greenfield) or the retrofit's execution date (retrofit), a date. |
| Span | 2015-09-09T00:00:00Z to 2025-06-13T00:00:00Z (event) |
| Rows | 113 in the staged file; 113 in coverage.csv; 113 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:30:21Z to 2026-10-23T08:30:21Z (each row's retrieved_at); header: Retrieved: 20261023T111425Z (UTC) by warehouse/connectors/lbnl_hybrid_ppa_prices.py; the data file retrieved 2026-10-23T08:30:21Z |
| Revisions | Rewritten whole by each run from the data file lbnl_ppa_prices.py saves; one edition, no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD/MW-month; USD/MWh; hour; ratio; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Utility-Scale Solar Data Update (PV+Battery Hybrid PPA Price), https://eta-publications.lbl.gov/publications/us-utility-scale-solar-2025-data |
| License | CC BY 4.0, as the data file's copyright notice states; cite Berkeley Lab and the report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_ppa_prices.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Utility-Scale Solar Data Update (PV+Battery Hybrid PPA Price). Via the Energy Research Warehouse (ERW), table `lbnl_hybrid_ppa_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Type: text. for example lbnl_hybrid:0:greenfield, lbnl_hybrid:0:greenfield-10, lbnl_hybrid:0:greenfield-11; 113 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2015-09-09, latest 2025-06-13; 78 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always ppa_hybrid. Type: text. values: ppa_hybrid (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: lbnl_solar:<EIA ID> for each EIA id the row names; a retrofit names the PV plant and the battery. Type: text. for example lbnl_solar:0, lbnl_solar:57242, lbnl_solar:58462; 82 distinct values (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: The PV capacity, MW-AC. Unit: MW. Type: number. lowest 7.0, highest 700.0; 61 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: The PV plus battery price levelized over the term, real 2024 USD per MWh of PV output (the sheet's PV+BESS_$_per_MWh-PV_real). Unit: the row's currency per MWh, unless the table's file says otherwise. Type: number. lowest 18.48697031937399, highest 206.40673223651368; 113 distinct values (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: text. values: USD (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:hybrid_ppa_prices (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2025-10/2025_utility-scale_solar_data_update.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:30:21Z (read 2026-11-20). |
| `x_kind` | Whether the PPA is greenfield (PV and battery contracted together) or a retrofit (a battery added to an operating PV plant) | none | Type: text. values: greenfield, retrofit (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. values: AZ, CA, CO, FL, GA, HI, NM, NV, NY, OR (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_plant` | The plant's name as LBNL writes it, underscores turned to spaces | none | Type: text. for example AES Kekaha, AES Lawai, Arica PPA1; 113 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant_Name. |
| `x_eia_id` | The EIA id or ids LBNL gives for the plant (a retrofit gives the PV plant's and the battery's, as 58542/65857); 0 as the sheet gives it | none | Type: text. for example 0, 57242, 58462; 82 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: EIA ID. |
| `x_year_added` | LBNL's 'Year added' field as the sheet gives it (2025 or 0) | none | Type: integer. values: 0, 2025 (read 2026-11-20). An empty cell: never empty. The source's name: Year added. |
| `x_pv_mwh_year` | The PV plant's average annual output | MWh | Unit: MWh. Type: number. lowest 22221.810000000045, highest 2097970.296116577; 109 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Avg Annual PV MWh. |
| `x_bess_mw` | The battery's power capacity | MW | Unit: MW. Type: number. lowest 1.0, highest 700.0; 54 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BESS MW. |
| `x_bess_mwh` | The battery's energy capacity | MWh | Unit: MWh. Type: number. lowest 2.0, highest 2800.0; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BESS MWh. |
| `x_bess_duration_h` | The battery's duration: hours it can discharge at full power | hour | Unit: hour. Type: number. values: 2.0, 2.5, 3.0, 3.726315789473684, 4.0, 5.0, 8.0 (read 2026-11-20). An empty cell: never empty. The source's name: BESS Duration. |
| `x_bess_pv_ratio` | The ratio of battery power capacity to PV capacity | ratio | Unit: ratio. Type: number. lowest 0.042016806722689, highest 1.0; 51 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BESS:PV Ratio. |
| `x_pv_equivalent_duration_h` | The PV-equivalent duration: battery energy capacity over PV capacity | hour | Unit: hour. Type: number. lowest 0.0909090909090909, highest 8.0; 53 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PV-Equivalent Duration (Storage Energy / PV Capacity). |
| `x_pv_usd_mwh` | The PV part of the price, levelized, real 2024 USD per MWh | USD/MWh | Unit: USD/MWh. Type: number. lowest 12.397981981671771, highest 148.40069722446546; 72 distinct values (read 2026-11-20). An empty cell: LBNL's cell is blank. The source's name: PV_$_per_MWh_real. |
| `x_bess_adder_usd_mwh_pv` | The battery adder to the price, real 2024 USD per MWh of PV output | USD/MWh | Unit: USD/MWh. Type: number. lowest 2.338283787247718, highest 58.58756991183108; 75 distinct values (read 2026-11-20). An empty cell: LBNL's cell is blank. The source's name: BESS_$_per_MWh-PV_real. |
| `x_bess_adder_usd_mwh_stored` | The battery adder, real 2024 USD per MWh stored | USD/MWh | Unit: USD/MWh. Type: number. lowest 38.14808048331824, highest 115.23324026159628; 73 distinct values (read 2026-11-20). An empty cell: LBNL's cell is blank. The source's name: BESS_$_per_MWh-stored_real. |
| `x_bess_adder_usd_mw_month` | The battery adder, real 2024 USD per MW of battery a month | USD/MW-month | Unit: USD/MW-month. Type: number. lowest 4481.475301109149, highest 14031.761477159243; 73 distinct values (read 2026-11-20). An empty cell: LBNL's cell is blank. The source's name: BESS_$_per_MW-month_real. |
| `x_pv_ppa_execution` | The date the PV PPA was executed | none | Type: date. earliest 2009-08-17, latest 2025-06-13; 82 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PV PPA Execution. |
| `x_bess_ppa_execution` | The date the battery PPA was executed | none | Type: date. earliest 2015-09-09, latest 2025-06-13; 78 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BESS PPA Execution. |
| `x_pv_cod` | The PV plant's commercial operation date | none | Type: date. earliest 2014-10-22, latest 2029-07-01; 80 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PV COD. |
| `x_bess_cod` | The battery's commercial operation date | none | Type: date. earliest 2017-03-31, latest 2029-07-01; 77 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BESS COD. |
| `x_retrofit_execution` | The date the retrofit's contract was executed | none | Type: date. values: 2020-04-09, 2020-04-22, 2020-05-13, 2020-05-29, 2021-10-18, 2021-11-19, 2023-09-27 (read 2026-11-20). An empty cell: Not a retrofit. The source's name: Retrofit_Execution. |
| `x_retrofit_cod` | The retrofit battery's commercial operation date | none | Type: date. values: 2021-03-31, 2021-05-31, 2021-07-31, 2021-09-01, 2021-10-01, 2022-03-31, 2022-08-28, 2022-10-01, 2026-02-01 (read 2026-11-20). An empty cell: Not a retrofit. The source's name: Retrofit_COD. |
| `x_dollar_year` | The year of the real dollars the prices are in | none | Type: integer. values: 2024 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_hybrid_ppa_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
