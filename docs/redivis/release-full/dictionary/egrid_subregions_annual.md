# `egrid_subregions_annual`

One eGRID2023 subregion's value of one measure (capacity, net generation, CO2 emissions and rates, resource mix) for data year 2023.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2023-01-01T00:00:00Z on every row; freq P1Y. |
| Span | 2023-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 540 in the staged file; 540 in coverage.csv; 540 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:59:48Z to 2026-10-21T16:59:48Z (each row's retrieved_at); header: Retrieved: 20261023T162042Z (UTC) by warehouse/connectors/egrid_subregions.py; the workbook retrieved 2026-10-21T16:59:48Z, last modified 2025-06-16T15:33:55Z |
| Revisions | Rewritten whole as one snapshot by each run from EPA's eGRID workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; kgCO2/MWh; ratio; tCO2 |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), eGRID2023 (subregion sheet), https://www.epa.gov/egrid/download-data |
| License | public (a work of the U.S. government; cite EPA, eGRID). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/egrid_subregions_annual.md |

## Cite

U.S. Environmental Protection Agency (EPA). eGRID2023 (subregion sheet). Via the Energy Research Warehouse (ERW), table `egrid_subregions_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: egrid:<eGRID subregion acronym>. Type: text. for example egrid:AKGD, egrid:AKMS, egrid:AZNM; 27 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 524352082.167; 353 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, kgCO2/MWh, ratio, tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: a subregion crosses states. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The subregion's name, not a pricing node. Type: text. for example ASCC Alaska Grid, ASCC Miscellaneous, ERCOT All; 27 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:egrid_subregions (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/documents/2025-06/egrid2023_data_rev2.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:59:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2025-06-16T15:33:55Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2_emissions` | Annual CO2 emissions, metric tons (eGRID's short tons times 0.90718474) | tCO2 | 27 |
| `co2_rate` | CO2 output emission rate, kg per MWh (eGRID's lb/MWh times 0.45359237) | kgCO2/MWh | 27 |
| `co2_rate_nonbaseload` | CO2 non-baseload output emission rate, kg per MWh | kgCO2/MWh | 27 |
| `co2e_emissions` | Annual CO2 equivalent emissions, metric tons (eGRID's short tons times 0.90718474) | tCO2 | 27 |
| `co2e_rate` | CO2 equivalent output emission rate, kg per MWh | kgCO2/MWh | 27 |
| `nameplate_capacity` | The subregion's nameplate capacity | MW | 27 |
| `net_generation` | The subregion's annual net generation | MWh | 27 |
| `share_biomass` | Share of net generation from biomass (resource mix) | ratio | 27 |
| `share_coal` | Share of net generation from coal (resource mix) | ratio | 27 |
| `share_gas` | Share of net generation from gas (resource mix) | ratio | 27 |
| `share_geothermal` | Share of net generation from geothermal (resource mix) | ratio | 27 |
| `share_hydro` | Share of net generation from hydro (resource mix) | ratio | 27 |
| `share_nonrenewables` | Share of net generation from non-renewables (resource mix) | ratio | 27 |
| `share_nuclear` | Share of net generation from nuclear (resource mix) | ratio | 27 |
| `share_oil` | Share of net generation from oil (resource mix) | ratio | 27 |
| `share_other_fossil` | Share of net generation from other fossil fuels (resource mix) | ratio | 27 |
| `share_other_unknown` | Share of net generation from other, unknown or purchased fuel (resource mix) | ratio | 27 |
| `share_renewables` | Share of net generation from renewables (resource mix) | ratio | 27 |
| `share_solar` | Share of net generation from solar (resource mix) | ratio | 27 |
| `share_wind` | Share of net generation from wind (resource mix) | ratio | 27 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/egrid_subregions_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
