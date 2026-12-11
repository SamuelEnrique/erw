# `owid_ember_electricity_annual`

One country's or region's electricity demand or power sector greenhouse gas emissions in one year, the Ember columns of Our World in Data's energy dataset.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y. |
| Span | 1990-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 12,406 in the staged file; 12,406 in coverage.csv; 12,406 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:07:14Z to 2026-10-23T23:07:14Z (each row's retrieved_at); header: Retrieved: 20261023T233120Z (UTC) by warehouse/connectors/owid_energy.py; the data retrieved 2026-10-23T23:07:14Z, last modified 2026-09-30T14:42:02Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's years replace the same keys and older ones are kept; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; tCO2e |
| Publishers | Ember; Our World in Data |
| Source | Ember, Yearly Electricity Data and Yearly Electricity Data Europe (through Our World in Data), https://ember-energy.org/data/yearly-electricity-data/; Our World in Data, Energy dataset (owid_energy), Ember's electricity demand and emissions columns, https://ourworldindata.org/energy |
| License | public: Our World in Data's work is CC BY 4.0; Ember's data are CC BY 4.0. Cite: Ember (2026), Yearly Electricity Data; processed by Our World in Data. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/owid_ember_electricity_annual.md |

## Cite

Ember; Our World in Data. Energy dataset (owid_energy), Ember's electricity demand and emissions columns; Yearly Electricity Data and Yearly Electricity Data Europe (through Our World in Data). Via the Energy Research Warehouse (ERW), table `owid_ember_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: owid_energy:<ISO alpha-3>, or owid_energy:<region or income group in snake case>. Type: text. for example owid_energy:ABW, owid_energy:AFG, owid_energy:AGO; 239 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 36 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 31772350000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, tCO2e (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The country's or region's name, not a pricing node. Type: text. for example ASEAN (Ember), Afghanistan, Africa; 239 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: owid:energy (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:07:14Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-09-30T14:42:02Z (read 2026-11-20). |
| `x_iso_code` | The country's ISO alpha-3 code | none | Type: text. for example ABW, AFG, AGO; 214 distinct values (read 2026-11-20). An empty cell: Empty on regions and income groups. |
| `x_owid_column` | Our World in Data's column the value is read from (electricity_demand_twh, electricity_emissions_mtco2eq) | none | Type: text. values: electricity_demand_twh, electricity_emissions_mtco2eq (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_demand` | Electricity demand in the year (Ember via Our World in Data; TWh times 1,000,000) | MWh | 6,378 |
| `electricity_emissions` | The power sector's greenhouse gas emissions in the year, CO2 equivalent (million tonnes times 1,000,000) | tCO2e | 6,028 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/owid_ember_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
