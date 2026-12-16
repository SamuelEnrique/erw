# Chain 920, Part BB: twenty questions (q1021 to q1040), written before any table was opened for them (16 December 2026, about 22:50 UTC)

The next twenty, in the way of Parts A to BA. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column), and none has `model_extracted` as its tier in `warehouse/metadata/coverage.csv`. No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_bb.py`, `least_used_bb.txt`). That count splits each earlier question's tables on commas, and some earlier lines list them with spaces, so it undercounts; every table below was also looked up by name in `runs/c920/all_q_from_csv.txt`.

**Each question names its span**, from the newest month or day that `coverage.csv` gives for its table (round Y48's lesson). A post made from a question puts that span in its title.

**Checked three ways** (round Y51's lesson): against the 1,020 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each subject below is new, or an earlier subject asked by a new measure:

| Question | Subject | The earlier question or finding it differs from |
|---|---|---|
| q1021 | Lake Mead's level on one day against every year held | q341 asked Hoover Dam's output (Mead's level beside it, against 2000); q401 Lake Powell against a year before |
| q1022 | the hottest hour of 2026 at the stations held | q37 asked the hottest month; q840 the coldest December hour |
| q1023 | wind by grid, the grid that grew most | q893 asked the records in an hour; no question asked wind growth by grid |
| q1024 | solar by grid, the grid that grew most | q893 asked the records in an hour |
| q1025 | what Texas paid for reserves, January to October | q683 asked the coldest week against an ordinary week |
| q1026 | the company that owns the most generating capacity | q532 asked utilities against other owners |
| q1027 | the reactor whose licence ends soonest | q494 asked licences to 80 years |
| q1028 | the plant that gave off the most carbon dioxide | q565 asked regions' marginal emissions; q873 grids' rates |
| q1029 | coal units with mercury controls | q511 asked sulfur scrubbers |
| q1030 | landfill gas projects started each year | q389 asked how many landfills and their output |
| q1031 | renewable diesel plants against ethanol and biodiesel | q514 asked ethanol plants by state; q409 the fuel used |
| q1032 | offshore platforms removed each year | q413 asked how many stand against the most |
| q1033 | gas held in salt caverns at the end of July | q523 asked the salt caverns' share |
| q1034 | gas burned by power plants in summer | q333 asked summer against winter since 2010 |
| q1035 | the state whose crude fetched the least | q408 asked the country's price against the years before |
| q1036 | the EU country that burned the most more coal | q583 asked the EU's hard coal in winter |
| q1037 | the EU's jet fuel | q107, q210 and q319 asked America's |
| q1038 | the EU's diesel | q50 and q622 asked America's |
| q1039 | Peru's natural gas | q570 asked Peru's oil; q980 its electricity |
| q1040 | Brazil's capacity by source | q698 asked plants switched on in 2026 |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- Canada's power sold to the US (q157, q684, q765, q911);
- California's grid emergencies (q713) and its curtailment (q888, q895);
- propane stocks (q186) and heating fuel prices (q90);
- liquefied natural gas shipped (q54, q432);
- Texas's batteries' offers (q687, q710);
- the utility that sells the most (q575);
- agreements to connect to the grid (q470, q629);
- hub heights (q373), Canada's gas to the US (q505), the oldest plants (q132, q623).

## BB1. Water, heat and the grid

- **q1021.** How high did Lake Mead stand on 22 October 2026, the newest day held, against the same day of each year held? (`usbr_mead_powell_daily`)
- **q1022.** What was the hottest hour of 2026, from 1 January to 7 November, at the weather stations held, and where was it? (`noaa_region_station_hourly_2026`)
- **q1023.** Which American grid made the most more electricity from the wind from 1 January to 30 November 2026 than in the same span of 2025? (`eia930_ba_wind_solar_hourly`)
- **q1024.** Which American grid made the most more electricity from the sun from 1 January to 30 November 2026 than in the same span of 2025? (`eia930_ba_wind_solar_hourly`)
- **q1025.** What did Texas's grid pay on average for its reserves from January to October 2026, against the same months of each year held? (`ercot_as_prices`)

## BB2. Plants, owners and what they give off

- **q1026.** In EIA's list of generator owners of October 2026, which company owns the most generating capacity, and how much? (`eia860_generator_owners`)
- **q1027.** In the NRC's list of power reactors of October 2026, which reactor's operating licence ends soonest, and how many end before 2035? (`nrc_power_reactors`)
- **q1028.** Which American power plant gave off the most carbon dioxide in eGRID's newest year, and how much? (`egrid_power_plants`)
- **q1029.** In EIA's list of emission controls of October 2026, how many coal-burning units have equipment to capture mercury? (`eia860_emission_controls`)
- **q1030.** How many landfill gas projects started in 2025, against each year held, in EPA's list of October 2026? (`epa_lmop_landfill_projects`)
- **q1031.** In EIA's list of biofuel plants of October 2026, how much renewable diesel can the plants make, against ethanol and biodiesel? (`eia_biofuel_plants`)
- **q1032.** How many oil and gas platforms were removed from the Gulf in 2025, against each year held, in BOEM's list of October 2026? (`boem_offshore_platforms`)

## BB3. Fuels at home

- **q1033.** How much natural gas did America's salt caverns hold at the end of July 2026, against the end of July of each year held? (`eia_gas_storage_type_monthly`)
- **q1034.** How much natural gas did America's power plants burn in the weeks of June to August 2026, against the same weeks of each year held? (`gas_balance_weekly`)
- **q1035.** In which state did crude oil fetch the least at its first sale from January to September 2026, and how far below the country's price? (`eia_crude_first_purchase_prices`)

## BB4. Abroad

- **q1036.** Which country of the European Union burned the most more coal from January to September 2026 than in the same months of 2025? (`eurostat_solid_fuels_monthly`)
- **q1037.** How much jet fuel did the European Union use from January to September 2026, against the same months of each year held? (`eurostat_oil_monthly`)
- **q1038.** How much diesel did the European Union use from January to September 2026, against the same months of each year held? (`eurostat_oil_monthly`)
- **q1039.** How much natural gas did Peru produce from January to August 2026, against the same months of each year held? (`bcrp_peru_hydrocarbons_monthly`)
- **q1040.** In ANEEL's register of October 2026, how much of Brazil's generating capacity runs on water, against wind and the sun? (`aneel_siga_plants`)
