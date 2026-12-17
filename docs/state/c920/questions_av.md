# Chain 920, Part AV: twenty questions (q901 to q920), written before any table was opened for them (16 December 2026, 20:35 UTC)

The next twenty, in the way of Parts A to AU. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` and held to late November or December 2026 (or forward into 2027), as `warehouse/metadata/coverage.csv` gives the span. No table's data was read for them.
- Most have been used once or twice before.
- Left out, for their verdicts or their spans: `datacenter_facilities` (verdict unsettled) and `noaa_grid_weather_daily` (ends 6 November 2026).
- The questions already asked of December's cold (q840), the coldest forecast (q856), nuclear outages (q857), Texas's load zones (q852) and gas in storage (q44, q102) are not asked again.

**Four groups:**
- California this December;
- the wider grid this December;
- oil and fuel before the holidays;
- the year and the next.

**Checked against the 900 before them** (`runs/c920/all_q_titles.txt`).

## AV1. California this December

- **q901.** How far off was CAISO's day-ahead forecast of solar power in the first half of December 2026, against the same days of 2025? (`caiso_wind_solar_forecast`)
- **q902.** What share of California's power came from gas, and what share from imports, in the first half of December 2026, against the same days of 2025? (`caiso_fuel_supply`)
- **q903.** Which of California's utility areas used the most more power at its December peak this year than last? (`caiso_area_load_hourly`)
- **q904.** How much of California's power was bought a day ahead in the first half of December 2026, against the same days of 2025? (`caiso_dam_cleared_energy`)
- **q905.** On how many days of 2026 did California's batteries meet more than a fifth of the evening peak, and since when? (`caiso_reliability_daily`)

## AV2. The wider grid this December

- **q906.** How far below what it could give did Texas's wind run in the first half of December 2026, against October and November? (`ercot_wind_solar_hsl_daily`)
- **q907.** Which transmission limit bound for the most hours in the first half of December 2026, in California's market and in SPP's? (`constraints_binding_hourly`)
- **q908.** For how many hours did power sell below zero at SPP's and California's main price points in the first half of December 2026, against the same days of 2025? (`price_congestion_hourly`)
- **q909.** Which region's use of electricity rose the most in the first half of December 2026, against the same days of 2025? (`eia930_region_hourly`)
- **q910.** Which grid sent the most power to its neighbours in the first half of December 2026, and which took the most? (`eia930_daily_total_interchange`)
- **q911.** How much power did the lower 48 take from Canada and from Mexico from mid-September to mid-December 2026, and how much did it send back? (`eia930_all_interchange`)
- **q912.** Which two neighbouring grids traded the most power in 2026 so far? (`eia930_ba_interchange_hourly_2026`)
- **q913.** Did SPP buy more power a day ahead in the first half of December 2026 than in the same days of 2025? (`spp_dam_cleared_energy`)

## AV3. Oil and fuel before the holidays

- **q914.** Where in the country did diesel at the pump get dearer or cheaper the most in the year to early December 2026? (`eia_regional_retail_fuel_prices`)
- **q915.** Are the funds that trade crude oil futures betting on a higher or a lower price going into 2027, against a year before and every December held? (`cftc_cot_positions`)
- **q916.** How much crude oil does the Strategic Petroleum Reserve hold in December 2026, against a year before and the most it ever held? (`eia_petroleum_stocks_weekly`)
- **q917.** How much jet fuel did the country use in Thanksgiving week 2026, against the Thanksgiving weeks before? (`eia_petroleum_supply_weekly`)
- **q918.** How fast did the country draw natural gas from storage in the last weeks of November 2026, against the same weeks of the years held? (`eia_gas_storage_weekly`)

## AV4. The year and the next

- **q919.** How much more electricity does EIA expect the US to use in 2027 than in 2026, and in which sector most? (`eia_steo_forecasts`)
- **q920.** What did propane and other fuels cost at wholesale in early December 2026, against a year before? (`eia_fuel_spot_prices`)
