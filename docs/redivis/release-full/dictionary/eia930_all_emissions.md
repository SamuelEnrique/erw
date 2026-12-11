# `eia930_all_emissions`

One balancing authority's (or the Lower 48's) estimated CO2 emissions of one kind in one hour, from EIA's per-area workbooks.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (EIA's UTC time, the hour's end, minus one hour). |
| Span | 2018-07-02T00:00:00Z to 2026-12-09T23:00:00Z (PT1H) |
| Rows | 4,419,888 in the staged file; 4,419,888 in coverage.csv; 4,419,888 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T18:13:28Z to 2026-12-11T14:46:46Z (each row's retrieved_at); header: Retrieved: 20261211T144646Z (UTC) by warehouse/connectors/eia930_emissions.py |
| Revisions | Merged by key (entity, variable, ts_utc) in a stream: a run's rows replace earlier rows with the same key, earlier rows are kept. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | tCO2 |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: per-balancing-authority workbooks, sheet Published Hourly Data (estimated CO2 emissions), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_all_emissions.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, Hourly Electric Grid Monitor: per-balancing-authority workbooks, sheet Published Hourly Data (estimated CO2 emissions). Via the Energy Research Warehouse (ERW), table `eia930_all_emissions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<respondent>, the seven ISO authorities and US48. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-02T00:00:00Z, latest 2026-11-12T23:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1506.3933603410046, highest 3207014.0222850177; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The respondent's states, comma-separated; US for US48. Type: text. values: US, US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-DE,US-DC,US-IL,US-IN,US-KY,US-MD,US-MI,US-NJ,US-NC,US-OH,US-PA,US-TN,US-VA,US-WV, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/knownissues/xls (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/gridmonitor/knownissues/xls/CISO.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/ERCO.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/ISNE.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/MISO.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/NYIS.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/PJM.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/Region_US48.xlsx, https://www.eia.gov/electricity/gridmonitor/knownissues/xls/SWPP.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-29T18:13:28Z, latest 2026-11-16T18:00:08Z; 48 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp, us48 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2_emissions_coal` | EIA's CO2 Emissions from coal (COL), metric tons | tCO2 | 557,232 |
| `co2_emissions_consumed` | EIA's CO2 Emissions Consumed: generated plus imported less exported, metric tons | tCO2 | 574,608 |
| `co2_emissions_exported` | EIA's CO2 Emissions Exported: the CO2 that leaves with exported power, metric tons | tCO2 | 574,608 |
| `co2_emissions_generated` | EIA's CO2 Emissions Generated: estimated CO2 of all generation in the authority, metric tons | tCO2 | 574,824 |
| `co2_emissions_imported` | EIA's CO2 Emissions Imported: the CO2 that comes with imported power, metric tons | tCO2 | 574,608 |
| `co2_emissions_natural_gas` | EIA's CO2 Emissions from natural gas (NG), metric tons | tCO2 | 574,560 |
| `co2_emissions_oil` | EIA's CO2 Emissions from oil (OIL), metric tons | tCO2 | 414,624 |
| `co2_emissions_other` | EIA's CO2 Emissions from other sources (Other), metric tons | tCO2 | 574,824 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_all_emissions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
