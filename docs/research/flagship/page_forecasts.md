# Twenty years of the grid's own forecasts, graded

**For ten years the people who plan US grids promised growth, and one seventh of it came. Then they promised less, and nearly twice as much came. Now they promise 27 percent in four years. The most any four years have brought since 2007 is 7.**

Energy Research Warehouse (ERW). Draft of 26 December 2026.

Every year the country's grid operators and larger utilities file a ten-year forecast with the Federal Energy Regulatory Commission. We added up what each year's filings promised over the next four years and set it beside what the country then bought.

![Four-year growth in US electricity: what planners promised, what came](charts/7_forecasts_graded.png)

| Filed | Of every 100 promised, came |
|---|---|
| 2007 to 2016 | 14 |
| 2017 to 2019 | 79 |
| 2020 to 2022 | 184 |

It is one long miss on the high side and one short miss on the low side. That is two events, not sixteen tests, and it says nothing of who will be right next. It does say how far apart the promise and the outcome have been, both ways.

The newest promise is of another size. On what was sold in the twelve months to October 2026 it comes to 129 gigawatts, around the clock, by 2030. The best four years since 2007 brought 31. A year at a time it is 6.2 percent; the best single year since 2007 was 4.4, in 2010, on the way out of a recession, and the latest is 2.1.

A little over a third of it is Texas. ERCOT's filing goes from 558 terawatt-hours in 2026 to 984 in 2030. Without ERCOT the promise is 20 percent. More than half of the 84 filers, 43 of them, promise less than 5.

Lawrence Berkeley National Laboratory, which counts servers and not requests, has US datacenters averaging 40 gigawatts more in 2030 than in 2026. If the filings are right, somebody else has to find a use for the other 89.

**What would prove the promise right.** A year in which sales rise by 6 percent. The first one due is 2027.

**Already in print.** Others have graded single years: RMI the forecasts for 2005 to 2015, Grid Strategies the filings of 2022. We have not found all twenty years graded by one rule.

**How it was done.** Forecasts are Form 714, Part III, Schedule 2: the yearly energy each filer expects, its fourth year on over its first, inside one filing, all filers added. What came is EIA's retail sales over the same years, and for 2026 the twelve months to October. A utility inside a grid operator can file beside it, so some energy is in the sum twice. The seven grid operators, who do not overlap, promise 31.9 percent on their own. Filers who gave energy in the wrong unit are put right by their own peak load; MISO's filings of 2014 to 2016 fit no unit and are left out. The data are in `data/forecasts_graded.csv` and `data/forecasts_in_short.csv`, and the code is in `scripts/`.
