# `state_generation_mix_monthly`

One state's (or the nation's) net generation from one group of energy sources in one month.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first of the month at 00:00:00Z; freq P1M. |
| Span | 2001-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 108,520 in the staged file; 108,520 in coverage.csv; 108,520 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-27T08:14:19Z to 2026-11-28T15:00:01Z (each row's retrieved_at); header: Retrieved: 20261128T145958Z (UTC) by warehouse/derived/generation_mix.py |
| Revisions | Merged by (entity, variable, ts_utc): each run replaces the rows it writes and keeps the rest. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| Units | MWh |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Generation mix by state (docs/methods/generation_mix.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix.md |

## Cite

Energy Research Warehouse (ERW), derived. Generation mix by state (docs/methods/generation_mix.md). Via the Energy Research Warehouse (ERW), table `state_generation_mix_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<state>, or eia:US for the nation. Type: text. for example eia:AK, eia:AL, eia:AR; 53 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 308 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -196301.07, highest 209842940.95; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:generation_mix (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-27T08:14:19Z, 2026-10-22T14:48:54Z, 2026-10-23T14:45:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation_coal_mwh` | Net generation from coal (EIA's COW) | MWh | 15,307 |
| `net_generation_hydro_mwh` | Net generation from conventional hydro (EIA's HYC) | MWh | 15,218 |
| `net_generation_natural_gas_mwh` | Net generation from natural gas (EIA's NG) | MWh | 15,768 |
| `net_generation_not_itemized_mwh` | EIA's all-fuels total less the groups, where not zero to the MWh | MWh | 1,103 |
| `net_generation_nuclear_mwh` | Net generation from nuclear (EIA's NUC) | MWh | 9,589 |
| `net_generation_oil_and_other_mwh` | Net generation from oil and other sources (EIA's PET, OOG, HPS and OTH) | MWh | 16,156 |
| `net_generation_other_renewables_mwh` | Net generation from geothermal and biomass (EIA's GEO and BIO) | MWh | 15,356 |
| `net_generation_solar_mwh` | Net generation from utility-scale solar (EIA's SUN; small-scale solar not included) | MWh | 8,699 |
| `net_generation_wind_mwh` | Net generation from wind (EIA's WND) | MWh | 11,324 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/state_generation_mix_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
