# Chain 920, Part AK: twenty questions (q681 to q700), written before any table was opened for them (16 December 2026, 13:18 UTC)

The next twenty, in the way of Parts A to AJ: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_aj.txt`, 118 tables).

**Checked against the 680 before it** (`runs/c920/all_q_titles.txt`):
- Eight were replaced before this record, as repeats:
  - the reactors switched off around Christmas (q53, q103);
  - what California buys a day ahead on Christmas (q670);
  - the crowded lines that pull prices apart (q672);
  - the queue's wait (q431);
  - the plants planned for 2027 (q93);
  - the rooftop panels (q192, q320);
  - California's emergencies (q663);
  - whether the US buys power from Canada or sells it (q157).
- Seven were turned to a measure not asked before:
  - reserve power in Texas: q446 asked its price now against before the batteries; q683 asks the coldest week;
  - a Texas battery's earnings: q468 asked the year; q688 asks the month and what it was earned from;
  - Luxembourg: q589 and q658 asked its imports and its renewable sales; q700 asks its solar capacity;
  - the UK's quarters: q633 asked renewables; q699 asks imports;
  - Brazil: q419 and q591 asked water and homes; q698 asks the plants switched on;
  - CO2 by grid: q477 asked the level; q693 asks the change;
  - Canada's trade: q157 asked the direction; q684 asks winter against summer.

Every table named below has the ERW verdict public in `docs/licenses.md`, read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y30:** a share that falls while its parts grow says so in the same sentence. A post names the newest period the table holds and why it is the newest.
- **Since round Y31:** a ranking across places is checked under the measure a professional would use before it is offered.
- **Since round Y32:** a count that leaves out undated or unassigned rows says how many there are, in every place, before a share is said.
- **Since round Y33:** a gap in dollars across years is also given as a ratio. A post about one month or one season says how many of them the table holds.
- **Since round Y34:** a percent is never said to be within a bound it rounds across (T4's 2.2% said as "within 2%"). A turn in a series that has turned before says how often (T10). A rise in what a fleet does says how much the fleet grew (T11).

## KA. Winter nights

- **q681.** On the coldest night of last winter, which American city's use of electricity rose the most above its December average? (`eia930_subba_demand_hourly_2026`)
- **q682.** How cold was the coldest hour of last winter where each grid's weather is measured, against the winter before? (`noaa_grid_weather_hourly`)
- **q683.** What did Texas's grid pay for reserve power in the coldest week of last winter, against an ordinary winter week? (`ercot_as_prices`)
- **q684.** Does Canada sell the US more electricity in winter or in summer, and by how much? (`statcan_electricity_trade_monthly`)
- **q685.** How much jet fuel did America's refineries make in the weeks before Christmas, against the same weeks a year earlier? (`eia_refinery_weekly`)

## KB. Texas's batteries and wires

- **q686.** How much energy did Texas's batteries sell a day ahead in 2026, against 2025? (`ercot_dam_esr_awards`)
- **q687.** At what price do Texas's batteries offer their power a day ahead in winter, against summer? (`ercot_storage_dam_offers_monthly`)
- **q688.** In which month of 2026 did a Texas battery earn the most, and from what? (`battery_stack_monthly`)
- **q689.** Which single power line held back the most power in 2026, counted in hours? (`constraints_binding_monthly`)
- **q690.** Are Texas's batteries built where power is cheaper than at the hub, or dearer? (`ercot_storage_node_basis`)
- **q691.** How much more power did Texas buy a day ahead in 2026 than in 2025? (`ercot_dam_cleared_energy`)
- **q692.** How much reserve power did the central plains' grid buy in 2026, against 2025? (`spp_as_quantities`)

## KC. The country's grids

- **q693.** Which American grid cut the CO2 of each unit of its power the most in 2026? (`eia930_more_emissions`)
- **q694.** Which balancing area made the most electricity in the newest year held, and which grew the most? (`eia_annual_generation_ba`)
- **q695.** On California's alert days, how much did power cost a day ahead, against the days before them? (`caiso_dam_alert_day_hub_prices`)
- **q696.** In the darkest, calmest hour of last winter, how much wind and solar power could Texas's grid count on? (`ercot_wind_solar_hsl_hourly`)

## KD. Far from home

- **q697.** Which Canadian province sells the most electricity to the US? (`cer_electricity_trade`)
- **q698.** How many power plants did Brazil switch on in 2026, and how many of them were solar? (`aneel_siga_plants`)
- **q699.** How much electricity did the UK bring in from abroad in the newest quarter held, against a year earlier? (`desnz_uk_electricity_quarterly`)
- **q700.** How much solar capacity does Luxembourg have, against ten years ago? (`statec_lu_power_capacity_annual`)
