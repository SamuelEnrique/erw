# Round Y72: nine readers on Part BV's candidates (chain 920, session 25001, 17 December 2026, about 07:10 UTC)

**No candidate survives R0. Three meet the trade rule; two are kept after their faults were checked against the tables. The third, T3, dies on a true fault the tables show: its 2026 sums cover fewer hours than its 2025 and 2019 sums.**
- **Y80 (T1, q1425), mended to say what is counted on each side:** in 2024 the solar panels installed in Germany could make 91.2 GW at full output, more than all its fuel-burning power plants together (90.2 GW); 8 of the 27 EU countries had more solar than fuel-burning capacity, against 1 (Luxembourg) from 2017 to 2022 and none from 2010 to 2016. Across the EU, 306 GW of solar against 367 GW, from 30 GW against 415 GW in 2010. Nuclear, hydro and wind are counted on neither side. Every professional stopped in every draw; two passed it on.
- **Y81 (T7, q1426), with the run of years:** electricity was 22.9% of the energy the EU's homes, businesses, industry and transport used in 2023. It has stayed between 22.7% and 23.2% in every year from 2011, after rising from 17.9% in 1990. Every professional stopped in every draw; six passed it on.

**Setup.**
- The round was registered in `preregistered_y72.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch72.md`.
- Every answer is kept word for word in `answers/y72_d<draw>_<persona>.md` (`runs/c920/save_y72.py`). The tally is `runs/c920/tally_y72.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1425 solar above fuel-burning capacity in 8 EU countries | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1440 wind 93% of coal in December | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |
| T4 | q1424 Russian coal in 6 EU countries | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | n n n | Y Y Y | 2 | every investor, every engineer, one outsider | 0 | dies |
| T6 | q1423 American coal a quarter of the EU's | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1426 the EU's electrification rate | Y Y Y | Y Y Y | n n n | 6 | two outsiders | 0 | dies |
| T8 | q1432 pipeline capacity into Mexico | Y n Y | n n n | n n n | 1 | one outsider | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1428 California's net inflow | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T11 | q1435 the UK's renewables by region | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1421 France's and Germany's net trade | Y Y n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** no post survives; T1, T3 and T7, stopped by every professional of draw 1, lose the outsider.

**The trade rule:** T1 (I YYY, E YYY, 2 pass-ons), T3 (I YYY, E YYY, 5) and T7 (I YYY, E YYY, 6) meet it. T8 (no engineer) and T10 (no investor) do not.

## The faults the readers named, checked

The checks were made with the csv module against the tables, and every figure a kept finding gives is in both routes (785 figures, 0 differ): q1440 gains each region's hours held in 2019, 2025 and 2026, and for every year the hours in which all 13 regions report, with wind's and coal's mean GW over them.

### T3: "coal down a third in one year needs checking; it may be a data artefact" (every investor, every engineer)

Right: **a true fault.** EIA-930's table does not hold every hour of every region. From 1 to 15 December 2026 the Carolinas report 77 of the 360 hours and the Northwest 264; in 2025 Texas reports 287 and California 336. So the lower 48's sums set unequal hours against each other: 2026's coal sum lacks most of the Carolinas' fortnight (2.56 million MWh of coal in 2025, 0.29 million in 77 hours of 2026). Over the hours in which all 13 regions report, wind averaged 66.5 GW against coal's 69.6 GW in 2026 and 37.1 against 97.7 GW in 2019, but 2026 has only 77 such hours, the first three days of the month. The count of regions where wind beat coal (5 in 2026, 4 in 2019) compares each region over its own hours and stands; the lower 48's figures do not. T3 dies; the answer's sentence and careful note now give the hours. Left for a later round, once EIA's files fill the Carolinas' and the Northwest's hours: wind against coal over the whole fortnight.

### T3: "wind beating coal in California, New England and New York is padding" (two investors, three engineers)

Right: those three burn almost no coal (California 0.0, New England 0.0, New York 0.0 million MWh of coal in 2026's held hours). A kept version would name Texas and the Central plains only.

### T1: "nameplate solar against dispatchable capacity flatters solar, even with the caveat" (every investor, every engineer)

Half right. The post said that capacity is what a plant can make at full output and that panels reach it only in full sun; the readers stopped anyway and the finding is about what has been built, not what it makes. The kept finding says it in its first sentence ("could make 91.2 GW at full output").

### T1: "France makes the list only because nuclear is left out" (two engineers)

True of what is counted, not a fault in the figures: Eurostat's combustible fuels (CF) are plants that burn coal, gas, oil, biomass or waste; nuclear, hydro and wind are on neither side. The kept finding says so and leads with Germany, where 90.2 GW burns fuel.

### T1: "Luxembourg and Lithuania pad the count" (one investor)

Right that the eight include two small systems (0.5 and 2.4 GW of solar); the kept finding leads with Germany and the EU's own total, and gives the eight as a count.

### T7: "2023 was depressed after the energy crisis; one end year can distort ten" (two engineers)

Not so in the table: the EU's rate was 22.7% in 2011, 23.2% in 2014 (the highest), 22.7% in 2019 and 22.9% in 2022 and 2023. Every year from 2011 lies between 22.7% and 23.2%. The kept finding gives the run, not two years.

### T7: "the data ends in 2023, stale in January 2027" (two investors)

Right that 2023 is Eurostat's newest year in this table; the kept finding names it and gives the run.

### T6: "the share rose because total imports fell; US tonnes are below 2014's" (two investors, two engineers)

Right: 17.1 million tonnes from the US in 2024 against 28.6 million in 2014, while the EU's hard coal imports fell from 168.5 to 67.7 million. T6 is dead (no reader stopped).

### T4: "it never mentions the 2022 embargo" (two investors, three engineers)

The tables give no embargo, and the rule is to name no cause the tables do not give. T4 is dead (no reader stopped).

### T10: "net interstate trade is a derived residual" (three engineers)

Right: EIA derives it from each state's supply less its other dispositions; its lines add up in every state from 2007, not before. T10 does not meet the trade rule.

### T12: "Germany's net imports read as weakness when they may be cheaper power" (two investors, two engineers)

Fair: the post's "went the other way" invites that reading, and the tables give no cause. T12 does not meet the trade rule.

### T5 and T9, the controls

Every professional again wrote "cannot say" on the negative control, as designed; the queue control was stopped by every outsider and no professional.

## What round Y72 teaches

- **A sum over a regional table needs the hours counted first.** Before adding regions over a span, count each region's hours in each year; a sum that lacks a region's hours in one year is not a change.
- **A reader in the trade doubts a large one-year fall; the check found it was real only in part.** The doubt was right.
- **"More than X" over places that have none of X is padding** (wind against coal in regions that burn no coal).
- **A flat run is a finding** when the run is given: two endpoints invite the "one year can distort" fault; the run answers it.
