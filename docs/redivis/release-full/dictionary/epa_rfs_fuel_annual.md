# `epa_rfs_fuel_annual`

One renewable fuel category's (under one D code) RINs generated or batch volume in one RIN year of EPA's Renewable Fuel Standard data, 2010 to 2026.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the RIN year's first day (UTC); freq P1Y. The latest year is partial, to the month the file names. |
| Span | 2010-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 568 in the staged file; 568 in coverage.csv; 568 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:42:32Z to 2026-10-23T18:42:32Z (each row's retrieved_at); header: Retrieved: 20261023T184631Z (UTC) by warehouse/connectors/epa_rfs_rins.py |
| Revisions | Rewritten whole by each run from the newest monthly file, which carries the whole history; EPA's corrections replace earlier figures. vintage is the file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | count; gal |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Public Data for the Renewable Fuel Standard: RIN generation and renewable fuel volume production (EMTS), https://www.epa.gov/fuels-registration-reporting-and-compliance-help/public-data-renewable-fuel-standard |
| License | public (EPA: the agency's information is in the public domain unless noted; cite "U.S. EPA, Renewable Fuel Standard, EMTS data"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_rfs_rins.md |

## Cite

U.S. Environmental Protection Agency (EPA). Public Data for the Renewable Fuel Standard: RIN generation and renewable fuel volume production (EMTS). Via the Energy Research Warehouse (ERW), table `epa_rfs_fuel_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: epa_rfs:d<code>:<EPA's fuel category code>. Type: text. for example epa_rfs:d3:171, epa_rfs:d3:190, epa_rfs:d3:195; 32 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 270, highest 14967243350; 459 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The fuel category as EPA names it, not a pricing node (the same as x_fuel_category). Type: text. values: Biodiesel (EV 1.5), Biogas (77,000 Btu LHV/1 gallon), Butanol (EV 1.3), Cellulosic Diesel (EV application required), Cellulosic Ethanol (EV 1.0), Cellulosic Heating Oil (EV application required), Cellulosic Renewable Gasoline Blendstock (EV application required), LPG (EV 1.1), Non-cellulosic Ethanol (EV 1.0), Non-ester Renewable Diesel (EV 1.5), Non-ester Renewable Diesel (EV 1.6), Non-ester Renewable Diesel (EV 1.7), Renewable Compressed Natural Gas, Renewable Compressed Natural Gas - CNG, Renewable Gasoline (EV 1.5), Renewable Heating Oil (EV 1.6), Renewable Jet Fuel (EV 1.0), Renewable Jet Fuel (EV 1.6), Renewable Jet Fuel (EV 1.7), Renewable Liquefied Natural Gas, Renewable Naphtha (EV 1.4), Renewable Naphtha (EV 1.5), Renewable Natural Gas - RNG (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:rfs_emts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/other-files/2026-10/fuelproduction_sep2026.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:42:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified time. Type: utc time. values: 2026-10-14T21:34:41Z (read 2026-11-20). |
| `x_fuel_category` | The renewable fuel category as EPA names it (Biodiesel (EV 1.5), Cellulosic Ethanol (EV 1.0) and the others) | none | Type: text. values: Biodiesel (EV 1.5), Biogas (77,000 Btu LHV/1 gallon), Butanol (EV 1.3), Cellulosic Diesel (EV application required), Cellulosic Ethanol (EV 1.0), Cellulosic Heating Oil (EV application required), Cellulosic Renewable Gasoline Blendstock (EV application required), LPG (EV 1.1), Non-cellulosic Ethanol (EV 1.0), Non-ester Renewable Diesel (EV 1.5), Non-ester Renewable Diesel (EV 1.6), Non-ester Renewable Diesel (EV 1.7), Renewable Compressed Natural Gas, Renewable Compressed Natural Gas - CNG, Renewable Gasoline (EV 1.5), Renewable Heating Oil (EV 1.6), Renewable Jet Fuel (EV 1.0), Renewable Jet Fuel (EV 1.6), Renewable Jet Fuel (EV 1.7), Renewable Liquefied Natural Gas, Renewable Naphtha (EV 1.4), Renewable Naphtha (EV 1.5), Renewable Natural Gas - RNG (read 2026-11-20). An empty cell: never empty. The source's name: Fuel Category. |
| `x_d_code_name` | The name of the fuel's D code (Cellulosic Biofuel D3, Biomass-Based Diesel D4, Advanced Biofuel D5, Renewable Fuel D6, Cellulosic Diesel D7) | none | Type: text. values: Advanced Biofuel, Biomass-Based Diesel, Cellulosic Biofuel, Cellulosic Diesel, Renewable Fuel (read 2026-11-20). An empty cell: never empty. The source's name: Fuel. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `batch_volume` | The renewable fuel's volume produced, in gallons (EPA's Batch Volume) | gal | 284 |
| `rins_generated` | RINs generated, a count (EPA's RIN Quantity) | count | 284 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_rfs_fuel_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
