# Chain 920, Part AW: twenty questions (q921 to q940), written before any table was opened for them (16 December 2026, 20:51 UTC)

The next twenty, in the way of Parts A to AV. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` and held to late November or December 2026 (or forward into 2027 and beyond), as `warehouse/metadata/coverage.csv` gives the span. No table's data was read before this file was committed.
- Left out: the tables whose verdict reads "license needed" (`cost_of_power_*`, `clean_energy_hourly`, `scarcity_hours_by_grid`, `merchant_revenue_monthly`), and every table that needs written permission.

**Checked against the 920 before them, by subject and by table.** Round Y46 found that Part AV asked q141 and q50 again, because the check read titles only. This part was checked against `runs/c920/all_q_from_csv.txt`: each earlier question's text, with the tables its answer read, from the first line and the rows of its `qNNN.csv`. For every table below, each earlier question on that table was read. Each question here asks something none of them asked:
- by state or by month where they asked the total;
- by city where they asked the coldest night;
- by price where they asked use;
- by cost where they asked count.

Not asked, though considered, because an earlier question holds the subject:
- the hour the US grid is cleanest (q119);
- the cleanest grid this December (q837);
- CO2 this December (q851);
- world coal prices (q378);
- the Brent and WTI gap (q209);
- reserve margins (q482, q876).

**Four groups:**
- the plants of 2026 and 2027;
- the grid this December;
- money at the year's end;
- further ahead.

## AW1. The plants of 2026 and 2027

- **q921.** Which state has the most new generating capacity planned to switch on in 2027, and of what kind? (`eia860m_planned_generators`)
- **q922.** Which state lost the most generating capacity to closures in 2026, and what did it burn? (`eia860m_retired_generators`)
- **q923.** In which month of 2027 is the most new generating capacity planned to switch on, and how much? (`eia860m_planned_generators`)
- **q924.** Which nuclear reactor has been switched off the longest as 2026 ends, and since when? (`eia_nuclear_outages_generator_daily`)
- **q925.** How much capacity left Texas's queue to connect to the grid in 2026, without being built, against 2025? (`ercot_interconnection_queue`)

## AW2. The grid this December

- **q926.** What share of Texas's power came from the wind in the first half of December 2026, against the same days of 2025? (`eia930_ba_wind_solar_hourly`)
- **q927.** Which city's area used the most more electricity in November 2026 than in November 2025? (`eia930_subba_demand_hourly_2026`, `eia930_subba_demand_hourly_2025`)
- **q928.** For how many hours of 2026 so far did Texas's wholesale power sell below zero at its hubs, against the same span of 2025? (`ercot_all_hub_prices_history`)
- **q929.** In which month of 2026 did the central plains grid (SPP) hold back the most wind power, and how did that month compare with the same month of 2025? (`spp_curtailment_daily`)
- **q930.** How much electricity did the lower 48's solar panels make in the first half of December 2026, against the same days of 2025? (`eia930_region_fuel_hourly`)

## AW3. Money at the year's end

- **q931.** How much did the listed utilities take in revenue in the latest quarter held, against the same quarter a year before? (`equity_fundamentals_quarterly`)
- **q932.** What did a ton of copper, the metal of the wires, cost in November 2026, against a year before? (`imf_commodity_prices`)
- **q933.** Which state gets the most new natural gas pipeline capacity due in 2027? (`eia_gas_pipeline_projects`)

## AW4. Further ahead

- **q934.** By the national lab's estimate, how much cheaper will a new grid battery be to build in 2030 than in 2026? (`nlr_atb_electricity_costs`)
- **q935.** After China, which country does the government's world outlook expect to add the most electricity use by 2030? (`eia_ieo_projections`)
- **q936.** What does the government's 2026 outlook expect a household to pay for a kilowatt-hour in 2030, against 2026? (`eia_aeo_electricity`)
- **q937.** What share of the country's power does the government's 2026 outlook expect the sun to supply in 2030, against 2026? (`eia_aeo_electricity`)
- **q938.** How much do the utilities forecast their winter peak to grow by 2030? (`ferc714_planning_area_forecasts`)
- **q939.** In which region does the government's 2026 outlook expect the price of electricity to rise the most by 2030? (`eia_aeo_emm_regions`)
- **q940.** Which single transmission project does ERCOT expect to finish in 2027 at the highest cost? (`ercot_transmission_projects`)
