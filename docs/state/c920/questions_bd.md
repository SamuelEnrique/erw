# Chain 920, Part BD: twenty questions (q1061 to q1080), written before any table was opened for them (16 December 2026, about 23:41 UTC)

The next twenty, in the way of Parts A to BC. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_bd.py`, `least_used_bd.txt`, the count splitting each earlier question's tables on commas and on spaces). Tables the ERW computes from forecasts or models of its own (the `predict_` tables, the attention and friction indexes) are left out: a post should carry a publisher's figure. Every table below was also looked up by name in `runs/c920/all_q_from_csv.txt`.

**Each question names its span**, from the newest month or day that `coverage.csv` gives for its table (round Y48's lesson). A day the coverage gives as the last may be partial, so a span ends the day before it.

**Checked three ways** (round Y51's lesson): against the 1,060 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each table below was asked at most twice before; each question asks it a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1061 | the days California's grid issued an emergency notice | q57 asked every grid's calls to save power, this year against last; q663 California's tightest day |
| q1062 | Lake Powell's lowest day of the year | q401 asked how full it was going into winter |
| q1063 | the river gauge running lowest this year | q404 asked December's rivers |
| q1064 | the state with the most land in severe drought | q383 asked the country as a whole |
| q1065 | the grid whose power gave off the least and the most carbon dioxide over the year | q837 asked the first days of December; q119 the hour of the day |
| q1066 | the state that added the most battery power | q17 asked the country, this year against last |
| q1067 | the state with the most solar capacity, and the largest farms | q398 asked the land they cover |
| q1068 | the state with the most hydropower | q396 asked the dams' age |
| q1069 | the owner of the most high-voltage line | q395 asked the miles and voltages |
| q1070 | the acres of ocean under offshore wind lease | q538 asked the number of leases |
| q1071 | the largest LNG export terminal | q406 asked the plants being built |
| q1072 | the coal mines active, by state | q755 asked the closures |
| q1073 | gas in Europe and Japan against America, in the world's prices | q378 asked whether prices fell |
| q1074 | where America's LNG went | q54 asked the total |
| q1075 | the EU's crude oil from American fields | q576 asked the largest field |
| q1076 | the strongest earthquake in the oil fields of Texas and Oklahoma | q343 asked the count, 2025 against 2010 |
| q1077 | Canada's electricity sold to the US over the year so far | q684 asked winter against summer; q697 the province |
| q1078 | Canada's diesel | q548 asked gasoline |
| q1079 | Estonia's power from oil shale | q529 asked whether it makes its own |
| q1080 | Ireland's electricity use over the year so far | q586 asked November; q786 the months |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- heating oil and propane prices (q90), Norway's reservoirs (q342), geomagnetic storms (q381), wildfires (q364, q982), federal disasters (q363, q983);
- carbon allowance prices (q393, q825), ERCOT's notices (q439), the large loads (q580, V2), the curtailment profile (Y39);
- Britain's power stations (q534, q1020), New Zealand's use (q424, q1017), Mauna Loa (q345, q981).

## BD1. Water, weather and the grid at home

- **q1061.** On how many days from 1 January to 7 October 2026 did California's grid operator issue an emergency notice of any kind, against the same span of each year held since 1998? (`caiso_grid_emergencies`)
- **q1062.** How low did Lake Powell fall at its lowest from 1 January to 21 October 2026, against each year's lowest since it first filled? (`usbr_crsp_reservoirs_daily`)
- **q1063.** Which river gauge held ran furthest below its own usual flow from 1 January to 21 October 2026, against the same span of each year held? (`usgs_streamflow_daily`)
- **q1064.** Which state had the largest share of its land in severe drought or worse on 20 October 2026, and how much against a year before? (`usdm_drought_state_weekly`)
- **q1065.** Which American grid's power gave off the least carbon dioxide for each MWh from 1 January to 11 December 2026, and which the most, against the same span of 2025? (`carbon_intensity_hourly`)
- **q1066.** Which state added the most battery power to its grid from January to October 2026, and how much? (`storage_buildout_monthly`)

## BD2. Plants, lines and land

- **q1067.** In the US solar facilities database of October 2026, which state holds the most large-scale solar capacity, and how many facilities are of 100 MW or more? (`uspvdb_solar_facilities`)
- **q1068.** In ORNL's list of hydropower plants of October 2026, which state holds the most hydropower capacity, and what share of the country's? (`ornl_eha_hydropower_plants`)
- **q1069.** In the federal map of transmission lines of November 2026, which owner holds the most miles of line of 345 kV or more? (`hifld_transmission_lines`)
- **q1070.** How many acres of ocean are under offshore wind lease in BOEM's list of October 2026, and off which state the most? (`boem_renewable_leases`)
- **q1071.** In EIA's list of LNG export terminals of October 2026, which terminal can ship the most, and what share of America's capacity is it? (`eia_lng_liquefaction_projects`)
- **q1072.** How many coal mines are active in the Mine Safety and Health Administration's list of October 2026, and which state has the most? (`msha_coal_mines`)

## BD3. Fuel prices and the world's markets

- **q1073.** In September 2026, how many times America's price did natural gas cost in Europe and in Japan, against September 2025? (`wb_commodity_prices_monthly`)
- **q1074.** To which country did America ship the most liquefied natural gas from January to September 2026, against the same months of 2025? (`eia_lng_exports_monthly`)
- **q1075.** How much crude oil did the European Union take from American oil fields from January to September 2026, against the same months of 2025? (`eurostat_crude_imports_by_field_monthly`)
- **q1076.** What was the strongest earthquake in the oil fields of Texas and Oklahoma from 1 January to 21 October 2026, against each year's strongest since 2010? (`usgs_comcat_earthquakes_south_central`)

## BD4. Abroad

- **q1077.** How much electricity did Canada sell to the US from January to July 2026, against the same months of each year held? (`statcan_electricity_trade_monthly`)
- **q1078.** How much diesel did Canadians buy from January to July 2026, against the same months of 2019? (`statcan_petroleum_products_monthly`)
- **q1079.** How much of Estonia's electricity came from oil shale from January to August 2026, against the same months of each year held? (`statee_estonia_electricity_monthly`)
- **q1080.** Did Ireland use more electricity from January to August 2026 than in the same months of any year held? (`cso_ireland_electricity_monthly`)
