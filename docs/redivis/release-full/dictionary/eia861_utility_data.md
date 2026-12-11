# `eia861_utility_data`

One utility in one year under one state, as one row of EIA's Utility Data sheet (Form EIA-861) gives it, with its NERC region, the RTOs it operates in and its activities.

| | |
|---|---|
| Shape | entities (eia861 family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the data year's 1 January. |
| Span | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (snapshot) |
| Rows | 22,716 in the staged file; 22,716 in coverage.csv; 22,716 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T030550Z (UTC) by warehouse/connectors/eia861_utility_data.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, utility data, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_utility_data.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, utility data. Via the Energy Research Warehouse (ERW), table `eia861_utility_data`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia861_utility:<utility number>:<state>:<year>. Type: text. for example eia861_utility:10000:MO:2015, eia861_utility:10000:MO:2016, eia861_utility:10000:MO:2017; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always utility. Type: text. values: utility (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The utility's name as EIA writes it. Type: text. for example 3 Phases Renewables, 3 Phases Renewables Inc, 3000 Energy Corp; 3754 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the 10 rows EIA gives with no state. Type: text. for example US, US-AK, US-AL; 58 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The data year's 1 January. Type: date. values: 2015-01-01, 2016-01-01, 2017-01-01, 2018-01-01, 2019-01-01, 2020-01-01, 2021-01-01, 2022-01-01, 2023-01-01, 2024-01-01, 2025-01-01 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:utility_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 67932; 3542 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state EIA lists the utility under that year (one state a year, though it may sell in several) | none | Type: text. for example AK, AL, AR; 57 distinct values (read 2026-11-20). An empty cell: EIA gives no state (10 rows). |
| `x_year` | The data year | none | Type: integer. values: 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership class in its words (Municipal, Cooperative, Retail Power Marketer, Investor Owned and others) | none | Type: text. values: Behind the Meter, Community Choice Aggregator, Cooperative, Federal, Investor Owned, Municipal, Municipal Mktg Authority, Political Subdivision, Retail Power Marketer, State, Transmission, Unknown, Wholesale Power Marketer (read 2026-11-20). An empty cell: never empty. The source's name: Ownership Type. |
| `x_nerc_region` | The NERC reliability region as EIA writes it, not cleaned (it holds variants such as MISO, ERCOT and lower-case serc) | none | Type: text. for example 5-MISE, AK, AS; 36 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_short_form` | Y when the utility filed EIA's short form; only in 2019's files | none | Type: text. values: Y (read 2026-11-20). An empty cell: Not a short-form filer, or a year other than 2019. |
| `x_nerc_tre` | Whether the utility also operates in this other NERC region (TRE), as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_frcc` | Whether the utility also operates in the NERC region FRCC, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_mro` | Whether the utility also operates in the NERC region MRO, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_npcc` | Whether the utility also operates in the NERC region NPCC, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_rfc` | Whether the utility also operates in the NERC region RFC, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_serc` | Whether the utility also operates in the NERC region SERC, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_spp` | Whether the utility also operates in the NERC region SPP (the region, not the RTO), as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_nerc_wecc` | Whether the utility also operates in the NERC region WECC, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_caiso` | Whether the utility operates in the RTO (regional grid operator) CAISO, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_ercot` | Whether the utility operates in the RTO ERCOT, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_pjm` | Whether the utility operates in the RTO PJM, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_nyiso` | Whether the utility operates in the RTO NYISO, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_spp` | Whether the utility operates in the RTO SPP (the RTO, not the NERC region), as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_miso` | Whether the utility operates in the RTO MISO, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_isone` | Whether the utility operates in the RTO ISO-NE, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_rto_other` | Whether the utility operates in another RTO, as EIA gives it: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_generation` | EIA's activity flag Generation: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_transmission` | EIA's activity flag Transmission: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_buying_transmission` | EIA's activity flag Buying Transmission: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_distribution` | EIA's activity flag Distribution: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_buying_distribution` | EIA's activity flag Buying Distribution: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_wholesale_marketing` | EIA's activity flag Wholesale Marketing: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_retail_marketing` | EIA's activity flag Retail Marketing: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_bundled` | EIA's activity flag Bundled: Y, N or empty | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). |
| `x_alt_fuel_vehicle` | EIA's Alt Fuel Vehicle flag, Y or N: the first question of the form's line 7, whether the company operated alternative-fueled vehicles during the year | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). The source's name: Alt Fuel Vehicle. |
| `x_alt_fuel_vehicle_2` | EIA's Alt Fuel Vehicle 2 flag, Y or N: the second question of the form's line 7, whether the company plans to operate alternative-fueled vehicles during the coming year | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty (kept apart from N). The source's name: Alt Fuel Vehicle 2. |
| `x_rtos` | The RTOs marked Y, joined by ';' (an ERW field for reading) | none | Type: text. for example CAISO, CAISO;ERCOT, CAISO;ERCOT;ISONE; 58 distinct values (read 2026-11-20). An empty cell: No RTO is marked Y. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_utility_data.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
