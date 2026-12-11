# `lbnl_ppa_prices`

One wind or PV-only solar power purchase agreement in Berkeley Lab's wind (2026 Edition) and solar (2025 Data Update) data files; LBNL names no project.

| | |
|---|---|
| Shape | events (lbnl family; tier source) |
| Keys | event_id |
| Time | No time column; event_date is the PPA's execution date. |
| Span | 1996-09-06T00:00:00Z to 2025-06-13T00:00:00Z (event) |
| Rows | 1,133 in the staged file; 1,133 in coverage.csv; 1,133 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:30:19Z to 2026-10-23T08:30:21Z (each row's retrieved_at); header: Retrieved: 20261023T083118Z (UTC) by warehouse/connectors/lbnl_ppa_prices.py |
| Revisions | Rewritten whole by each run from the two data files; one edition each, no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise; year |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Land-Based Wind Energy Technology Data Update; Utility-Scale Solar Data Update (PPA prices), https://eta-publications.lbl.gov/publications/land-based-wind-energy-technology-0 |
| License | CC BY 4.0, as each data file's copyright notice states (Copyright The Regents of the University of California, through Lawrence Berkeley National Laboratory); cite Berkeley Lab and the report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_ppa_prices.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Land-Based Wind Energy Technology Data Update; Utility-Scale Solar Data Update (PPA prices). Via the Energy Research Warehouse (ERW), table `lbnl_ppa_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: lbnl_ppa:<wind/solar>:<12 hex of the row's date, MW, term, region and price>, -2 for a second identical row. Type: text. for example lbnl_ppa:solar:001ddbf2dd21, lbnl_ppa:solar:004e49177129, lbnl_ppa:solar:0077932d1984; 1133 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1996-09-06, latest 2025-06-13; 827 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always ppa. Type: text. values: ppa (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: The contract capacity. Unit: MW. Type: number. lowest 1.98, highest 700.0; 440 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Levelized over the term after escalation and time-of-delivery factors, 4 percent real discount rate, in real USD of x_dollar_year per MWh. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: number. lowest 9.6475, highest 363.3955; 1076 distinct values (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: text. values: USD (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:ppa_prices (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2025-10/2025_utility-scale_solar_data_update.xlsx, https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:30:19Z, 2026-10-23T08:30:21Z (read 2026-11-20). |
| `x_technology` | The technology: wind or solar (PV only) | none | Type: text. values: solar, wind (read 2026-11-20). An empty cell: never empty. |
| `x_term_years` | The contract's term | year | Unit: year. Type: number. lowest 3.0, highest 35.0; 34 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Term (years). |
| `x_region` | LBNL's region: an ISO (CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP), West (non-ISO), Southeast (non-ISO) or Hawaii | none | Type: text. values: CAISO, ERCOT, Hawaii, ISO-NE, MISO, NYISO, PJM, SPP, Southeast (non-ISO), West (non-ISO) (read 2026-11-20). An empty cell: never empty. The source's name: Region (wind); the region column holding the price (solar). |
| `x_macro_region` | LBNL's consolidated region (wind: West, Central, East; solar: Hawaii, West, Central, Northeast, Southeast) | none | Type: text. values: Central, East, Hawaii, Northeast, Southeast, West (read 2026-11-20). An empty cell: never empty. The source's name: Macro Region. |
| `x_price_unit` | The price's unit in words: USD/MWh, levelized, real dollars of the dollar year | none | Type: text. values: USD/MWh, levelized, real 2024 dollars, USD/MWh, levelized, real 2025 dollars (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The year of the real dollars the price is in: 2025 for wind, 2024 for solar | none | Type: integer. values: 2024, 2025 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_ppa_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
