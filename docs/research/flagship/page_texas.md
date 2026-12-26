# Nearly free power in Texas has gone on the day shift

**In 2026 the wholesale price of power in Texas fell under USD 5 a megawatt-hour in 290 hours of the day and 4 of the night. In an average year from 2015 to 2020 it was 3 of the day and 129 of the night.**

Energy Research Warehouse (ERW). Draft of 26 December 2026. All counts are for 1 January to 30 November.

![Hours when wholesale power in Texas was nearly free, by night and by day](charts/6_texas_free_power.png)

The wind made the Texas night cheap. It blew when hardly anybody was up, and between midnight and 5 a.m. the price fell under USD 5 in one hour out of 13. In 2026 it did so in four hours out of 1,670.

The wind has not stopped. It made more power at night in 2026 than in any year since the hourly record starts. Demand outran it.

| Midnight to 5 a.m., average gigawatts | 2019 | 2024 | 2026 |
|---|---|---|---|
| Demand | 37.0 | 45.7 | 51.5 |
| Wind | 10.1 | 15.2 | 16.3 |
| Left for everything else | 26.9 | 30.6 | 35.2 |

In two years the Texas night has added 5.8 gigawatts of demand and 1.1 of wind. Whatever makes the difference has to be paid for its fuel, or for having waited. That is not the whole reason, though. The count fell from 130 to 17 in a single year, and demand had been growing for many.

The day went the other way. Solar output between 9 a.m. and 4 p.m. went from 1.1 gigawatts in 2019 to 23.7 in 2026. The cheapest hour of the Texas day, by its median price, was 3 a.m. in every year from 2015 to 2023. It is now 10 in the morning. The dearest hour was 3 in the afternoon in 2019 and is 7 in the evening now. The two stood USD 10 a megawatt-hour apart in 2019 and stand USD 24 apart in 2026.

So there is more nearly free power than there was, 351 hours a year against 170, and it is somewhere else on the clock. For anything built on the belief that Texas nights are nearly free, the last good year was 2024, with 130 such hours. The next had 17.

**What this is not.** It is not the new market design of 5 December 2025: the turn came before it. It is not the whole state either. Behind the wires of West Texas the night price still fell under USD 5 in 198 hours.

**What would prove it wrong.** A windy spring. From February to April there were 107 such night hours in 2024, 7 in 2025 and 2 in 2026. If the same months of 2027 bring them back, this was weather.

**How it was done.** The price is ERCOT's hub average in real time, by the hour. Night is midnight to 5 a.m. and day is 9 a.m. to 4 p.m., Central time. At USD 0, 10 or 15 the last two years also have the fewest cheap night hours of the twelve; at 20 they do not. Demand is ERCOT's own hourly load, wind and solar are from Form EIA-930. The data are in `data/texas_free_power.csv`, `data/texas_free_power_other_rules.csv` and `data/texas_why.csv`, and the code is in `scripts/`.
