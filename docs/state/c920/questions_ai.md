# Chain 920, Part AI: twenty questions (q641 to q660), written before any table was opened for them (16 December 2026, 12:05 UTC)

The next twenty, in the way of Parts A to AH: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_ah.txt`, 158 tables).

**Checked against the 640 before it** (`runs/c920/all_q_titles.txt`):
- Five repeats were replaced before this record:
  - refineries in the busiest month (q144, q609);
  - rooftop solar by state (q320);
  - the single supplier (q579);
  - the UK's imports by quarter (Y7's France to Britain);
  - Canada's power trade (q157).
- Four were turned to a measure not asked before:
  - batteries: q193 asked the hour of the year, q644 asks winter against summer;
  - nuclear: q334 asked the share, q656 asks France's output against 2022;
  - Switzerland: q525 asked winter imports, q652 asks its nuclear plants;
  - Luxembourg: q589 asked imports, q658 asks what its suppliers sell.

Every table named below has the ERW verdict public in `docs/licenses.md`, read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y30:** a share that falls while its parts grow says so in the same sentence. A post names the newest period the table holds and why it is the newest.
- **Since round Y31:** a ranking across places is checked under the measure a professional would use before it is offered.
- **Since round Y32:** a count that leaves out undated or unassigned rows says how many there are, in every place, before a share is said (round Y32's T3: 177 GW of agreements carried no year, not PJM's alone).

## IA. Winter in America

- **q641.** How much jet fuel do the country's tanks hold going into the holiday flights, against last year? (`eia_petroleum_stocks_monthly`)
- **q642.** In the coldest week of last winter, how much more natural gas did the country use than in an ordinary week of that winter? (`gas_balance_weekly`)
- **q643.** What did America's power plants pay for natural gas delivered last December, against the December before? (`eia923_fuel_receipts`)
- **q644.** On winter days, do Texas's grid batteries give the most power back in the morning or in the evening, against summer days? (`ercot_sced_esr_hourly`)
- **q645.** How much solar power can Texas's grid count on, on the shortest day of the year against the longest? (`ercot_wind_solar_hsl_daily`)

## IB. The grid's machinery

- **q646.** On December days, how much less does California's grid have to supply at midday than at the evening peak, this year against 2020? (`caiso_outlook_demand`)
- **q647.** How far off is California's next-day forecast of its solar power in winter, against summer? (`caiso_wind_solar_forecast`)
- **q648.** On December evenings, how much of California's power comes in over its lines from other states? (`caiso_tie_flows_5min`)
- **q649.** How many solar and wind projects hold rights to federal land in California, and how many megawatts? (`blm_ca_renewable_rows`)
- **q650.** How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years? (`ercot_peak_premium_annual`)

## IC. Canada and Europe

- **q651.** How much of Canada's electricity do factories, mines and other industries make for themselves, against the utilities? (`statcan_generation_class_annual`)
- **q652.** On winter Wednesdays, how much of Switzerland's electricity comes from its nuclear plants, against summer Wednesdays? (`bfe_ch_electricity_wednesdays`)
- **q653.** Does Austria bring in more electricity than it sends out, and how has that changed in twenty years? (`statat_austria_electricity_annual`)
- **q654.** Did Germany's industry use less electricity after the gas crisis, and has it come back? (`eurostat_industry_electricity_annual`)
- **q655.** Which EU country added the most wind power capacity in the newest year held, and how do the EU's additions compare with its best year? (`eurostat_renewable_capacity_annual`)
- **q656.** How much electricity did France's nuclear plants make in the newest year held, against the low of 2022 and against 2019? (`eurostat_electricity_production_annual`)
- **q657.** Which region of the UK added the most solar capacity in the newest year held? (`desnz_regional_renewable_capacity_annual`)
- **q658.** How much of the electricity Luxembourg's suppliers sell comes from renewable sources, against ten years ago? (`statec_lu_supplier_mix_annual`)

## ID. Far from home

- **q659.** In which month does Peru make the most electricity, and did 2025 make more than 2024? (`bcrp_peru_electricity_monthly`)
- **q660.** On Åland, the Finnish islands, how much of the electricity sold goes to homes, against ten years ago? (`asub_aland_electricity_sales_annual`)
