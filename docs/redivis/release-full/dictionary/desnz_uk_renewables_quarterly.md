# `desnz_uk_renewables_quarterly`

The UK's cumulative installed renewable capacity or renewable electricity generated for one technology in one quarter, 2010 to 2026 (Energy Trends table 6.1).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the quarter's first day at 00:00:00Z; capacity is cumulative at the quarter's end; freq P3M. |
| Span | 2010-01-01T00:00:00Z to 2026-04-01T00:00:00Z (P3M) |
| Rows | 1,982 in the staged file; 1,982 in coverage.csv; 1,982 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:55:17Z to 2026-10-24T00:55:17Z (each row's retrieved_at); header: Retrieved: 20261024T015904Z (UTC) by warehouse/connectors/desnz_renewables.py; the workbook retrieved 2026-10-24T00:55:17Z, last modified 2026-09-28T13:57:33Z |
| Revisions | Merged by (entity, variable, ts_utc), a later issue replacing the rows it revises and keeping the rest; vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Energy Trends section 6: renewables, table ET 6.1 (renewable electricity capacity and generation), https://www.gov.uk/government/statistics/energy-trends-section-6-renewables |
| License | public. Contains public sector information licensed under the Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_renewables_quarterly.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Energy Trends section 6: renewables, table ET 6.1 (renewable electricity capacity and generation). Via the Energy Research Warehouse (ERW), table `desnz_uk_renewables_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_et61:<technology>; capacity and generation name offshore wind, hydro and co-firing differently. Type: text. values: desnz_et61:anaerobic_digestion, desnz_et61:animal_biomass_non_ad, desnz_et61:co_firing, desnz_et61:co_firing_with_fossil_fuels, desnz_et61:energy_from_waste, desnz_et61:hydro, desnz_et61:landfill_gas, desnz_et61:large_scale_hydro, desnz_et61:liquid_biofuels, desnz_et61:non_biodegradable_wastes, desnz_et61:offshore_wind, desnz_et61:offshore_wind_floating, desnz_et61:offshore_wind_seabed, desnz_et61:onshore_wind, desnz_et61:plant_biomass, desnz_et61:sewage_sludge_digestion, desnz_et61:shoreline_wave_tidal, desnz_et61:small_scale_hydro, desnz_et61:solar_photovoltaics, desnz_et61:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-04-01T00:00:00Z; 66 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 44054300.0; 1381 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The technology in DESNZ's words, not a pricing node. Type: text. values: Anaerobic digestion, Animal Biomass (non-AD), Co-firing, Co-firing with fossil fuels, Energy from waste, Hydro, Landfill gas, Large scale hydro, Liquid biofuels, Non-biodegradable wastes, Offshore wind, Offshore wind - floating, Offshore wind - seabed, Onshore wind, Plant biomass, Sewage sludge digestion, Shoreline wave / tidal, Small scale hydro, Solar photovoltaics, TOTAL (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:energy_trends_6_1 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba724dfceb6fb3a65012d2/ET_6.1_SEP_26.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:55:17Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:57:33Z (read 2026-11-20). |
| `x_technology` | The renewable technology in DESNZ's words (Onshore wind, Offshore wind, Anaerobic digestion, Landfill gas and the others, totals included) | none | Type: text. values: Anaerobic digestion, Animal Biomass (non-AD), Co-firing, Co-firing with fossil fuels, Energy from waste, Hydro, Landfill gas, Large scale hydro, Liquid biofuels, Non-biodegradable wastes, Offshore wind, Offshore wind - floating, Offshore wind - seabed, Onshore wind, Plant biomass, Sewage sludge digestion, Shoreline wave / tidal, Small scale hydro, Solar photovoltaics, TOTAL (read 2026-11-20). An empty cell: never empty. |
| `x_provisional` | yes for a quarter DESNZ marks provisional, else no (no in every row of this issue) | none | Type: text. values: no (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Cumulative installed renewable capacity at the quarter's end, MW | MW | 1,024 |
| `generated` | Renewable electricity generated in the quarter, MWh (DESNZ's GWh times 1,000; estimated where no actual figure exists) | MWh | 958 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_renewables_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
