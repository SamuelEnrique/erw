# `doe_lead_energy_burden`

One county's or state's value of one measure of households, income or energy cost for one income bracket (a share of area median income), from DOE's LEAD Tool 2022 update, summed by the ERW from LEAD's cells.

| | |
|---|---|
| Shape | series (doe family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2022-01-01, the year the files name (a year, not an instant); freq P1Y. |
| Span | 2022-01-01T00:00:00Z to 2022-01-01T00:00:00Z (P1Y) |
| Rows | 160,419 in the staged file; 160,419 in coverage.csv; 160,419 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:59:10Z to 2026-10-24T00:10:31Z (each row's retrieved_at); header: Retrieved: 20261024T002203Z (UTC) by warehouse/connectors/doe_lead.py --write, from the zips in warehouse/raw/doe_lead/files/ (manifest.csv: each zip's address, retrieval time and sha256) |
| Revisions | Each write replaces the table whole from the saved zips; a zip already saved is never asked again. vintage is the state zip's retrieval time, not its Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | USD; count; pct |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Low-Income Energy Affordability Data (LEAD Tool), 2022 Update, https://data.openei.org/submissions/6219 |
| License | public (CC BY 4.0, the submission's license; cite "U.S. Department of Energy, Low-Income Energy Affordability Data (LEAD) Tool"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/doe_lead_energy_burden.md |

## Cite

U.S. Department of Energy (DOE). Low-Income Energy Affordability Data (LEAD Tool), 2022 Update. Via the Energy Research Warehouse (ERW), table `doe_lead_energy_burden`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: doe_lead:<county FIPS> or doe_lead:<state postal code>. Type: text. for example doe_lead:10001, doe_lead:10003, doe_lead:10005; 3274 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2022-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 13749689.8385; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> (a county's row names its state). Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The county's name as LEAD writes it, or the state's postal code; not a pricing node. Type: text. for example AK, AL, AR; 2012 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:lead_2022 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://data.openei.org/files/6219/AK-2022-LEAD-data.zip, https://data.openei.org/files/6219/AL-2022-LEAD-data.zip, https://data.openei.org/files/6219/AR-2022-LEAD-data.zip; 52 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-23T23:59:10Z, latest 2026-10-24T00:10:31Z; 52 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The state zip's retrieval time (UTC), the same as retrieved_at, not the publisher's Last-Modified. Type: utc time. earliest 2026-10-23T23:59:10Z, latest 2026-10-24T00:10:31Z; 52 distinct values (read 2026-11-20). |
| `x_level` | Whether the row is a county or a state | none | Type: text. values: county, state (read 2026-11-20). An empty cell: never empty. |
| `x_bracket` | The income bracket as LEAD writes it: household income as a percent of area median income (0-30%, 30-60%, 60-80%, 80-100%, 100-150%, 150%+), or all | none | Type: text. values: 0-30%, 100-150%, 150%+, 30-60%, 60-80%, 80-100%, all (read 2026-11-20). An empty cell: never empty. The source's name: AMI150. |
| `x_fips` | The county's FIPS code (LEAD's FIP), or on a state row the state's FIPS code (LEAD's STATE), leading zeros dropped | none | Type: integer. lowest 1, highest 72153; 3274 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIP; STATE. |
| `x_file` | The name of the LEAD CSV file the row was summed from | none | Type: text. for example AK AMI Counties 2022.csv, AL AMI Counties 2022.csv, AR AMI Counties 2022.csv; 52 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_cost_avg:ami_0_30` | Average household electricity cost a year, households at 0 to 30 percent of area median income, USD | USD | 3,273 |
| `electricity_cost_avg:ami_100_150` | Average household electricity cost a year, households at 100 to 150 percent of area median income, USD | USD | 3,274 |
| `electricity_cost_avg:ami_150_up` | Average household electricity cost a year, households at 150 percent of area median income or more, USD | USD | 3,274 |
| `electricity_cost_avg:ami_30_60` | Average household electricity cost a year, households at 30 to 60 percent of area median income, USD | USD | 3,274 |
| `electricity_cost_avg:ami_60_80` | Average household electricity cost a year, households at 60 to 80 percent of area median income, USD | USD | 3,274 |
| `electricity_cost_avg:ami_80_100` | Average household electricity cost a year, households at 80 to 100 percent of area median income, USD | USD | 3,274 |
| `electricity_cost_avg:ami_all` | Average household electricity cost a year, all households, USD | USD | 3,274 |
| `energy_burden:ami_0_30` | Energy burden: average energy cost as a percent of average income, households at 0 to 30 percent of area median income (computed by the ERW) | pct | 3,273 |
| `energy_burden:ami_100_150` | Energy burden: average energy cost as a percent of average income, households at 100 to 150 percent of area median income (computed by the ERW) | pct | 3,274 |
| `energy_burden:ami_150_up` | Energy burden: average energy cost as a percent of average income, households at 150 percent of area median income or more (computed by the ERW) | pct | 3,274 |
| `energy_burden:ami_30_60` | Energy burden: average energy cost as a percent of average income, households at 30 to 60 percent of area median income (computed by the ERW) | pct | 3,274 |
| `energy_burden:ami_60_80` | Energy burden: average energy cost as a percent of average income, households at 60 to 80 percent of area median income (computed by the ERW) | pct | 3,274 |
| `energy_burden:ami_80_100` | Energy burden: average energy cost as a percent of average income, households at 80 to 100 percent of area median income (computed by the ERW) | pct | 3,274 |
| `energy_burden:ami_all` | Energy burden: average energy cost as a percent of average income, all households (computed by the ERW) | pct | 3,274 |
| `energy_cost_avg:ami_0_30` | Average household energy cost a year (electricity, gas and other fuels added), households at 0 to 30 percent of area median income, USD | USD | 3,273 |
| `energy_cost_avg:ami_100_150` | Average household energy cost a year (electricity, gas and other fuels added), households at 100 to 150 percent of area median income, USD | USD | 3,274 |
| `energy_cost_avg:ami_150_up` | Average household energy cost a year (electricity, gas and other fuels added), households at 150 percent of area median income or more, USD | USD | 3,274 |
| `energy_cost_avg:ami_30_60` | Average household energy cost a year (electricity, gas and other fuels added), households at 30 to 60 percent of area median income, USD | USD | 3,274 |
| `energy_cost_avg:ami_60_80` | Average household energy cost a year (electricity, gas and other fuels added), households at 60 to 80 percent of area median income, USD | USD | 3,274 |
| `energy_cost_avg:ami_80_100` | Average household energy cost a year (electricity, gas and other fuels added), households at 80 to 100 percent of area median income, USD | USD | 3,274 |
| `energy_cost_avg:ami_all` | Average household energy cost a year (electricity, gas and other fuels added), all households, USD | USD | 3,274 |
| `gas_cost_avg:ami_0_30` | Average household gas cost a year, households at 0 to 30 percent of area median income, USD | USD | 3,273 |
| `gas_cost_avg:ami_100_150` | Average household gas cost a year, households at 100 to 150 percent of area median income, USD | USD | 3,274 |
| `gas_cost_avg:ami_150_up` | Average household gas cost a year, households at 150 percent of area median income or more, USD | USD | 3,274 |
| `gas_cost_avg:ami_30_60` | Average household gas cost a year, households at 30 to 60 percent of area median income, USD | USD | 3,274 |
| `gas_cost_avg:ami_60_80` | Average household gas cost a year, households at 60 to 80 percent of area median income, USD | USD | 3,274 |
| `gas_cost_avg:ami_80_100` | Average household gas cost a year, households at 80 to 100 percent of area median income, USD | USD | 3,274 |
| `gas_cost_avg:ami_all` | Average household gas cost a year, all households, USD | USD | 3,274 |
| `households:ami_0_30` | Households with income 0 to 30 percent of area median income (the sum of LEAD's weighted UNITS) | count | 3,273 |
| `households:ami_100_150` | Households with income 100 to 150 percent of area median income (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `households:ami_150_up` | Households with income 150 percent of area median income or more (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `households:ami_30_60` | Households with income 30 to 60 percent of area median income (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `households:ami_60_80` | Households with income 60 to 80 percent of area median income (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `households:ami_80_100` | Households with income 80 to 100 percent of area median income (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `households:ami_all` | All households (the sum of LEAD's weighted UNITS) | count | 3,274 |
| `income_avg:ami_0_30` | Average household income a year, households at 0 to 30 percent of area median income, USD | USD | 3,273 |
| `income_avg:ami_100_150` | Average household income a year, households at 100 to 150 percent of area median income, USD | USD | 3,274 |
| `income_avg:ami_150_up` | Average household income a year, households at 150 percent of area median income or more, USD | USD | 3,274 |
| `income_avg:ami_30_60` | Average household income a year, households at 30 to 60 percent of area median income, USD | USD | 3,274 |
| `income_avg:ami_60_80` | Average household income a year, households at 60 to 80 percent of area median income, USD | USD | 3,274 |
| `income_avg:ami_80_100` | Average household income a year, households at 80 to 100 percent of area median income, USD | USD | 3,274 |
| `income_avg:ami_all` | Average household income a year, all households, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_0_30` | Average household cost of other fuels a year, households at 0 to 30 percent of area median income, USD | USD | 3,273 |
| `other_fuel_cost_avg:ami_100_150` | Average household cost of other fuels a year, households at 100 to 150 percent of area median income, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_150_up` | Average household cost of other fuels a year, households at 150 percent of area median income or more, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_30_60` | Average household cost of other fuels a year, households at 30 to 60 percent of area median income, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_60_80` | Average household cost of other fuels a year, households at 60 to 80 percent of area median income, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_80_100` | Average household cost of other fuels a year, households at 80 to 100 percent of area median income, USD | USD | 3,274 |
| `other_fuel_cost_avg:ami_all` | Average household cost of other fuels a year, all households, USD | USD | 3,274 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/doe_lead_energy_burden.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
