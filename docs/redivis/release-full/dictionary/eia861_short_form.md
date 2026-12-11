# `eia861_short_form`

One small utility's total revenue, sales or customers in one state and balancing authority, for one year, as it reported them on Form EIA-861S (the short form).

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. EIA gives no short-form file for 2019. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 44,170 in the staged file; 44,170 in coverage.csv; 44,170 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T034323Z (UTC) by warehouse/connectors/eia861_short_form.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MWh; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, short form (EIA-861S), https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_short_form.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, short form (EIA-861S). Via the Energy Research Warehouse (ERW), table `eia861_short_form`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_sf:<utility number>:<state>:<balancing authority>; ends in a colon where EIA gives no balancing authority. Type: text. for example eia861_sf:1000:AR:MISO, eia861_sf:10025:LA:MISO, eia861_sf:1002:IA:MISO; 1780 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 52481100.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 47 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4 Rivers Electric Cooperative, Inc., Adams Electric Coop, Adams Rural Electric Coop, Inc; 1777 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:short_form (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 66062; 1721 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, two-letter postal code | none | Type: text. for example AK, AL, AR; 47 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership class (Municipal, Cooperative, Political Subdivision, Investor Owned, Federal, State) | none | Type: text. values: Cooperative, Federal, Investor Owned, Municipal, Political Subdivision, State (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 41 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority. The source's name: BA_Code or BA Code. |
| `x_water_heater` | EIA's Water Heater program mark; holds no Y or N, only EIA's '.' | none | Type: text. values: . (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Water Heater or W_Heater. |
| `x_net_metering` | Whether the utility marks a net metering program, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Net Metering. |
| `x_demand_side_management` | Whether the utility marks a demand side management program, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Demand Side Management. |
| `x_time_based_programs` | Whether the utility marks time based programs, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Time Based Programs. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `total_customers` | The utility's total customers, count | count | 14,725 |
| `total_revenue` | The utility's total revenue in the year, USD (EIA's thousand dollars times 1,000) | USD | 14,723 |
| `total_sales` | The utility's total retail sales in the year, MWh | MWh | 14,722 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_short_form.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
