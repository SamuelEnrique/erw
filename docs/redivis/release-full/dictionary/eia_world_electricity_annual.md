# `eia_world_electricity_annual`

One country's or region's yearly electricity figure (generation by product, consumption, trade, losses or capacity), from EIA's International Energy Statistics bulk file.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1980-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 332,254 in the staged file; 332,254 in coverage.csv; 332,254 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T07:54:07Z to 2026-10-23T07:54:07Z (each row's retrieved_at); header: Retrieved: 20261023T075752Z (UTC) by warehouse/connectors/eia_intl_bulk.py; the file retrieved 2026-10-23T07:54:07Z, last modified 2026-10-19T19:55:35Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the bulk file's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), International Energy Statistics (bulk download), https://www.eia.gov/international/data/world |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, International Energy Statistics"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_world_electricity_annual.md |

## Cite

U.S. Energy Information Administration (EIA). International Energy Statistics (bulk download). Via the Energy Research Warehouse (ERW), table `eia_world_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_intl:<EIA country or region code>:<EIA product id>; a product's parts overlap. Type: text. for example eia_intl:ABW:116, eia_intl:ABW:117, eia_intl:ABW:2; 4421 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1980-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -89850955.0, highest 30664339571.261; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no ISO code is guessed from EIA's area codes. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>, <product> in EIA's names. Type: text. for example Afghanistan, Biomass and waste, Afghanistan, Coal, Afghanistan, Electricity; 4285 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:international_bulk (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/opendata/bulk/INTL.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T07:54:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The bulk file's last-modified time from EIA's server. Type: utc time. values: 2026-10-19T19:55:35Z (read 2026-11-20). |
| `x_area` | The kind of area: country, former (a country that no longer exists), part (EIA's offshore and trade-zone parts) or region (the world, continents, groups); a sum over countries takes country and former only | none | Type: text. values: country, former, part, region (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Generating capacity, MW (EIA's million kW times 1,000) | MW | 109,749 |
| `consumption` | Electricity consumption, MWh | MWh | 10,973 |
| `distribution_losses` | Electricity transmission and distribution losses, MWh | MWh | 10,968 |
| `exports` | Electricity exports, MWh | MWh | 10,869 |
| `generation` | Net electricity generation from the product, MWh (EIA's billion kWh times 1,000,000) | MWh | 167,774 |
| `imports` | Electricity imports, MWh | MWh | 10,958 |
| `net_imports` | Electricity net imports, MWh | MWh | 10,963 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_world_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
