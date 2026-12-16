# Chain 920, Part AX: twenty questions (q941 to q960), written before any table was opened for them (16 December 2026, 21:30 UTC)

The next twenty, in the way of Parts A to AW. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed.

**The year so far, not December.** The public tables held into December 2026 have each been asked about this December, by grid, by hub and by kind, in Parts AR to AW. So this part asks the year-end question, 2026 so far against the same months of 2025, of public tables that end in the autumn. Their last month is in `warehouse/metadata/coverage.csv` (August to October 2026 for most; June for Finland and Switzerland). Each answer names the months it holds.

**Checked against the 940 before them, by subject and by table** (`runs/c920/all_q_from_csv.txt`), and against the titles of the kept findings in `candidates.md`, after round Y47 found q928 repeating F3 from another table. Each subject below is new, or an earlier subject asked by a new measure:
- France's nuclear output this year (q656 asked the newest year Eurostat holds, against 2022);
- Spain's wind (q418 asked its sun);
- Ontario's gas (q399 asked its nuclear);
- Brazil's sun (q419 asked its water);
- the renewable fuel credits of 2026 against 2025 (q558 asked last year's, by fuel).

Not asked, though considered, because an earlier question holds the subject:
- Lake Mead and Lake Powell (q341, q401);
- Norway's reservoirs (q342);
- heating oil and propane (q90);
- earthquakes in the oil fields (q343);
- the regulator's event reports (q411);
- coal in the power plants' yards (q385);
- the coldest hour where the grids measure weather (q682);
- Denmark's hours of wind above its use (q428).

**Four groups:**
- the year's weather;
- Europe's year;
- the Americas' year;
- fuel, credits and trade.

## AX1. The year's weather

- **q941.** In which state was the newest month held furthest from its usual temperature for that month, and was it warmer or colder? (`noaa_climdiv_state_monthly`)
- **q942.** Was the autumn of 2026 so far colder or warmer than the autumn of 2025 where the grids measure their weather, counted in heating degree days? (`noaa_cpc_degree_days_daily`)

## AX2. Europe's year

- **q943.** How much electricity did France's nuclear plants make in 2026 so far, against the same months of 2025? (`rte_eco2mix_france_halfhourly`)
- **q944.** How much electricity did France sell its neighbours, net, in 2026 so far, against the same months of 2025? (`rte_eco2mix_france_halfhourly`)
- **q945.** On Britain's busiest day of 2026 so far, how much electricity did it use, against the busiest day of the same months of 2025? (`elexon_gb_demand_daily`)
- **q946.** How much of Spain's electricity came from the wind in 2026 so far, against the same months of 2025? (`ree_spain_balance_monthly`)
- **q947.** How much of Italy's electricity came from natural gas in 2026 so far, against the same months of 2025? (`energy_charts_italy_power`)
- **q948.** How much of Portugal's electricity came from renewable sources in 2026 so far, against the same months of 2025? (`energy_charts_portugal_power`)
- **q949.** Did Norway use more electricity in 2026 so far than in the same months of 2025? (`ssb_norway_electricity_monthly`)
- **q950.** How much electricity did Finland's nuclear plants make in 2026 so far, against the same months of 2025? (`statfi_finland_electricity_monthly`)

## AX3. The Americas' year

- **q951.** How much electricity did Brazil make from the sun in 2026 so far, against the same months of 2025? (`ons_brazil_balance_hourly`)
- **q952.** What was Brazil's busiest hour of 2026 so far, against the busiest of the same months of 2025? (`ons_brazil_balance_hourly`)
- **q953.** What was Ontario's busiest hour of 2026 so far, against the busiest of the same months of 2025? (`ieso_ontario_demand_hourly`)
- **q954.** How much of Ontario's electricity came from gas in 2026 so far, against the same months of 2025? (`ieso_generation_fuel_hourly`)

## AX4. Fuel, credits and trade

- **q955.** How much coal did America's mines dig in 2026 so far, against the same quarters of 2025? (`msha_coal_production_quarterly`)
- **q956.** How many renewable fuel credits were made in 2026 so far, against the same months of 2025, and for which fuel most? (`epa_rfs_rins_monthly`)
- **q957.** How much electricity did the Netherlands make from the wind in the newest month held, against the same month a year before? (`cbs_netherlands_electricity_monthly`)
- **q958.** Did Germany bring in more electricity from its neighbours than it sent them in 2026 so far, against the same months of 2025? (`smard_germany_monthly`)
- **q959.** On the Wednesdays held in 2026, did Switzerland bring in electricity or send it out, against the same Wednesdays of 2025? (`bfe_ch_electricity_wednesdays`)
- **q960.** How much of Denmark's electricity came from offshore wind in 2026 so far, against the same months of 2025? (`energinet_dk_production_hourly`)
