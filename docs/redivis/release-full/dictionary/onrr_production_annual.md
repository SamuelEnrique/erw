# `onrr_production_annual`

One energy product (oil, gas, coal and its kinds, or geothermal electricity) produced on federal or Native American lands in one county or offshore region in one calendar year, 2003 to 2025, from ONRR's Natural Resources Revenue Data.

| | |
|---|---|
| Shape | series (onrr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a calendar year, not an instant); freq P1Y. |
| Span | 2003-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 15,068 in the staged file; 15,068 in coverage.csv; 15,068 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:11:37Z to 2026-10-23T12:11:37Z (each row's retrieved_at); header: Retrieved: 20261023T121608Z (UTC) by warehouse/connectors/onrr.py; the file retrieved 2026-10-23T12:11:37Z, last modified 2026-10-21T17:11:22Z |
| Revisions | A snapshot; each run replaces the table whole. vintage is the file's last-modified time. ONRR revises recent periods. |
| Staged from | this machine's warehouse/output |
| Units | MWh; Mcf; bbl; short_ton |
| Publishers | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR) |
| Source | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR), Natural Resources Revenue Data (production and revenue downloads), https://revenuedata.doi.gov/downloads/ |
| License | a work of the U.S. Department of the Interior (see license_verdicts.csv); cite ONRR, Natural Resources Revenue Data. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/blm_oil_gas_statistics_annual.md |

## Cite

U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR). Natural Resources Revenue Data (production and revenue downloads). Via the Energy Research Warehouse (ERW), table `onrr_production_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: onrr_production:<class>:<category>:<FIPS code>_<county name> or :<offshore region>, then :<product>. Type: text. for example onrr_production:federal:offshore:alaska:gas_mcf, onrr_production:federal:offshore:alaska:oil_bbl, onrr_production:federal:offshore:gulf_of_america:gas_mcf; 830 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 4430270751.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, Mcf, bbl, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>; empty for offshore rows and rows ONRR gives no state. Type: text. for example US-AK, US-AL, US-AR; 29 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: County, State: Product (or the offshore region), in ONRR's words, not a pricing node. Type: text. for example Adams, Colorado: Gas (mcf), Adams, Colorado: Oil (bbl), Adams, Mississippi: Oil (bbl); 735 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: onrr:revenue_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://revenuedata.onrr.gov/downloads/calendar_year_production.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:11:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's last-modified time, one value. Type: utc time. values: 2026-10-21T17:11:22Z (read 2026-11-20). |
| `x_land_class` | ONRR's land class: Federal, Native American or Mixed Exploratory | none | Type: text. values: Federal, Mixed Exploratory, Native American (read 2026-11-20). An empty cell: never empty. The source's name: Land Class. |
| `x_land_category` | ONRR's land category: Onshore or Offshore | none | Type: text. values: Offshore, Onshore (read 2026-11-20). An empty cell: never empty. The source's name: Land Category. |
| `x_state` | The state, as ONRR names it | none | Type: text. for example Alabama, Alaska, Arkansas; 29 distinct values (read 2026-11-20). An empty cell: Offshore rows, or ONRR gives no state. The source's name: State. |
| `x_county` | The county, as ONRR names it | none | Type: text. for example Adams, Albany, Alcona; 356 distinct values (read 2026-11-20). An empty cell: Offshore rows, or ONRR gives no county. The source's name: County. |
| `x_fips` | The county's FIPS code | none | Type: integer. lowest 1003, highest 56045; 412 distinct values (read 2026-11-20). An empty cell: Offshore rows, or ONRR gives no county. The source's name: FIPS Code. |
| `x_offshore_region` | The offshore region (Alaska, Gulf of America, Pacific) | none | Type: text. values: Alaska, Gulf of America, Pacific (read 2026-11-20). An empty cell: Onshore rows. The source's name: Offshore Region. |
| `x_product` | ONRR's product with its unit (Oil (bbl), Gas (mcf), Coal (ton), Geothermal - electrical generation (kilowatt hours) and the others) | none | Type: text. values: Coal (ton), Coal waste (sub-econ) (ton), Coal-bituminous-raw (ton), Coal-fines circuit (ton), Gas (mcf), Geothermal - electrical generation (kilowatt hours), Oil (bbl) (read 2026-11-20). An empty cell: never empty. The source's name: Product. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | The product produced in the year, in the row's unit: bbl, Mcf, short_ton (ONRR's tons) or MWh (geothermal electricity, ONRR's kilowatt hours over 1,000) | MWh | 281 |
| `production` | The product produced in the year, in the row's unit: bbl, Mcf, short_ton (ONRR's tons) or MWh (geothermal electricity, ONRR's kilowatt hours over 1,000) | Mcf | 7,842 |
| `production` | The product produced in the year, in the row's unit: bbl, Mcf, short_ton (ONRR's tons) or MWh (geothermal electricity, ONRR's kilowatt hours over 1,000) | bbl | 6,317 |
| `production` | The product produced in the year, in the row's unit: bbl, Mcf, short_ton (ONRR's tons) or MWh (geothermal electricity, ONRR's kilowatt hours over 1,000) | short_ton | 628 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/onrr_production_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
