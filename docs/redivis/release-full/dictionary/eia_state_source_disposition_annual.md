# `eia_state_source_disposition_annual`

One state's (or the nation's) yearly electricity supply or disposition figure, one of EIA's columns in its State Electricity Profiles.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 37,738 in the staged file; 37,738 in coverage.csv; 37,738 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:48:14Z to 2026-10-21T21:48:14Z (each row's retrieved_at); header: Retrieved: 20261021T214814Z (UTC) by warehouse/connectors/eia_state_disposition.py; 0 requests of 6 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Electricity Profiles, supply and disposition (API v2), https://www.eia.gov/electricity/state/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Electricity Profiles"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_state_source_disposition_annual.md |

## Cite

U.S. Energy Information Administration (EIA). State Electricity Profiles, supply and disposition (API v2). Via the Energy Research Warehouse (ERW), table `eia_state_source_disposition_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_state_disposition:<state>. Type: text. for example eia_state_disposition:AK, eia_state_disposition:AL, eia_state_disposition:AR; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -89521954.0, highest 4341888785.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state's name. Type: text. for example Alabama, Alaska, Arizona; 52 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/state-electricity-profiles/source-disposition (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/state-electricity-profiles/source-disposition/data/?api_key=REDACTED&frequency=annual&data%5B%5D=electric-utilities&data%5B%5D=independent-power-producers&data%5B%5D=combined-heat-and-pwr-elect&data%5B%5D=elect-pwr-sector-gen-subtotal&data%5B%5D=combined-heat-and-pwr-comm&data%5B%5D=combined-heat-and-pwr-indust&data%5B%5D=indust-and-comm-gen-subtotal&data%5B%5D=total-net-generation&data%5B%5D=total-international-imports&data%5B%5D=total-supply&data%5B%5D=full-service-providers&data%5B%5D=energy-only-providers&data%5B%5D=facility-direct&data%5B%5D=total-elect-indust&data%5B%5D=direct-use&data%5B%5D=total-international-exports&data%5B%5D=estimated-losses&data%5B%5D=net-interstate-trade&data%5B%5D=unaccounted&data%5B%5D=total-disposition&data%5B%5D=net-trade-index&start=1990 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:48:14Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `combined_heat_and_pwr_comm` | Supply: net generation by commercial combined heat and power plants, MWh | MWh | 1,820 |
| `combined_heat_and_pwr_elect` | Supply: net generation by electric power sector combined heat and power plants, MWh | MWh | 1,820 |
| `combined_heat_and_pwr_indust` | Supply: net generation by industrial combined heat and power plants, MWh | MWh | 1,820 |
| `direct_use` | Disposition: direct use (electricity used where it is generated), MWh | MWh | 1,817 |
| `elect_pwr_sector_gen_subtotal` | Supply: electric power sector generation, EIA's subtotal, MWh | MWh | 1,820 |
| `electric_utilities` | Supply: net generation by electric utilities, MWh | MWh | 1,820 |
| `energy_only_providers` | Disposition: retail sales by energy-only providers, MWh | MWh | 1,820 |
| `estimated_losses` | Disposition: estimated losses, MWh | MWh | 1,820 |
| `facility_direct` | Disposition: facility direct retail purchases, MWh | MWh | 1,507 |
| `full_service_providers` | Disposition: retail sales by full-service providers, MWh | MWh | 1,820 |
| `independent_power_producers` | Supply: net generation by independent power producers, MWh | MWh | 1,820 |
| `indust_and_comm_gen_subtotal` | Supply: industrial and commercial generation, EIA's subtotal, MWh | MWh | 1,820 |
| `net_interstate_trade` | Disposition: net interstate trade, MWh | MWh | 1,820 |
| `net_trade_index` | EIA's net trade index, a ratio | ratio | 1,820 |
| `total_disposition` | Total disposition, EIA's total, MWh | MWh | 1,820 |
| `total_elect_indust` | Disposition: total electric industry retail sales, EIA's subtotal, MWh | MWh | 1,820 |
| `total_international_exports` | Disposition: total international exports, MWh | MWh | 1,736 |
| `total_international_imports` | Supply: total international imports, MWh | MWh | 1,738 |
| `total_net_generation` | Supply: total net generation, EIA's total, MWh | MWh | 1,820 |
| `total_supply` | Total supply, EIA's total, MWh | MWh | 1,820 |
| `unaccounted` | Disposition: unaccounted for, MWh | MWh | 1,820 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_state_source_disposition_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
