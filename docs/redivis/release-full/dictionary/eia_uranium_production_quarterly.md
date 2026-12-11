# `eia_uranium_production_quarterly`

One U.S. facility's (or EIA's total) uranium concentrate production in one quarter, or the number of facilities of one kind producing at the end of a year or the latest quarter.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the quarter's first day (freq P3M) or the year's 1 January (freq P1Y, a count at the year's end), at 00:00:00Z. |
| Span | 2000-01-01T00:00:00Z to 2026-04-01T00:00:00Z (P1Y;P3M) |
| Rows | 171 in the staged file; 171 in coverage.csv; 171 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:52:16Z to 2026-10-23T12:52:16Z (each row's retrieved_at); header: Retrieved: 20261023T125455Z (UTC) by warehouse/connectors/eia_uranium_production.py; the workbooks retrieved 2026-10-23T12:52:16Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | count; lb |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Domestic Uranium Production Report (Quarterly), https://www.eia.gov/uranium/production/quarterly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Domestic Uranium Production Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_uranium_production.md |

## Cite

U.S. Energy Information Administration (EIA). Domestic Uranium Production Report (Quarterly). Via the Energy Research Warehouse (ERW), table `eia_uranium_production_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_u3o8:<facility> (eia_u3o8:total EIA's total) for production; eia_uranium_facilities:<kind> for counts. Type: text. values: eia_u3o8:alta_mesa_project, eia_u3o8:crowe_butte_operation, eia_u3o8:lost_creek_project, eia_u3o8:nichols_ranch_isr_project, eia_u3o8:ross_cpp, eia_u3o8:smith_ranch_highland_operation, eia_u3o8:total, eia_u3o8:white_mesa_mill, eia_u3o8:willow_creek_project_ludeman_christensen_ranch_and_irigaray, eia_uranium_facilities:byproduct_plants, eia_uranium_facilities:isr_plants, eia_uranium_facilities:mills_conventional, eia_uranium_facilities:mills_other, eia_uranium_facilities:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2000-01-01T00:00:00Z, latest 2026-04-01T00:00:00Z; 31 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1087504.0; 43 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, lb (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y, P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a facility in one state, US for the totals. Type: text. values: US, US-NE, US-TX, US-UT, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The facility, or the kind of facility and the period, as EIA writes it. Type: text. for example Alta Mesa Project, Byproduct recovery plants, end of 2000, Byproduct recovery plants, end of 2001; 144 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:uranium_production_quarterly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/uranium/production/quarterly/xls/qupd_tbl1.xlsx, https://www.eia.gov/uranium/production/quarterly/xls/qupd_tbl2.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:52:16Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2026-08-13T18:57:16Z, 2026-08-13T19:09:04Z (read 2026-11-20). |
| `x_facility` | The facility's name as EIA writes it (Table 1) | none | Type: text. values: Alta Mesa Project, Crowe Butte Operation, Lost Creek Project, Nichols Ranch ISR Project, Ross CPP, Smith Ranch-Highland Operation, Total production, White Mesa Mill, Willow Creek Project (Ludeman, Christensen Ranch And Irigaray) (read 2026-11-20). An empty cell: A facility-count row (Table 2). |
| `x_location` | The facility's county and state as EIA writes them | none | Type: text. values: Brooks, Texas, Campbell and Johnson, Wyoming, Converse, Wyoming, Crook, Wyoming, Dawes, Nebraska, Johnson and Campbell, Wyoming, San Juan, Utah, Sweetwater, Wyoming (read 2026-11-20). An empty cell: A facility-count row, or EIA's total row. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `facilities_producing` | Number of facilities of the kind producing uranium concentrate at the end of the period | count | 135 |
| `production` | Uranium concentrate produced in the quarter, pounds of U3O8 | lb | 36 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_uranium_production_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
