# Round Y47: nine readers on Part AW's candidates (chain 920, session 25001, 16 December 2026, about 21:15 UTC)

**No candidate survives R0.** In draw 1 the outsider stopped only for T7 (a household's kilowatt-hour), which no professional stopped for.

**Two candidates met the rule for the trade:**
- **T1 (q928, West Texas below zero):** every investor and every engineer stopped in every draw; six passed it on. This repeats F3 (q64, Part F), kept and filmed as `west_run` and `west_bars` (1,054 hours to 13 December against 619). Nothing new to film.
- **T6 (q939, the Texas region's price in EIA's outlook):** every investor and every engineer stopped in every draw; four passed it on. **It is kept for the trade as Y41**, in the form the readers' faults leave it. It is a price, beside Y26 (q738), which is the same region's sales.

Question q928 should not have been asked again. Part AW's questions were checked against the 920 before them and their tables, and the check missed it, because q64 read `ercot_hub_prices_daily` and q928 read `ercot_all_hub_prices_history`. A topic check is needed as well as a table check: before Part AX, the kept findings' titles in `candidates.md` (the bold lines of F, J, X and Y) are grepped for each question's subject.

**Setup.**
- The round was registered in `preregistered_y47.md` before any reader answered. The batch is `batch47.md`.
- Every answer is kept word for word in `answers/y47_d<draw>_<persona>.md` (`runs/c920/save_y47.py`). The tally is `runs/c920/tally_y47.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q928 West Texas below zero | Y Y Y | Y Y Y | n Y n | 6 | one outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q921 Texas's plants for 2027 | Y Y Y | Y n n | n n n | 1 | none | 0 | dies |
| T4 | q932 copper | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q939 the Texas region's price | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies |
| T7 | q936 a household's kilowatt-hour | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T8 | q929 SPP's record month | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T9 | control: the queue | Y Y n | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q926 Texas's wind this December | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q930 the lower 48's solar | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q927 Omaha's use | Y Y Y | Y n Y | n n n | 1 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

T7 passes R4 in every draw but has no pass-on, and R4 alone keeps nothing (rounds Y35 to Y46).

## The faults the readers named, checked (`runs/c920/faults_y47.py` and the extended q939)

### T6: "'the government expects' oversells a current-law projection; EIA's Texas region is not the state; why?" (every engineer, two investors)

**Right on the words.** The figure is one case of a model, the Counterfactual Baseline case (AEO2026 names no Reference case), for the Electricity Market Module's Texas Reliability Entity region, which is not the state. The kept form says "EIA's 2026 outlook, its baseline case, projects" and names the region.

**The table answers part of "why".** In the Texas region the all-sector price rises 1.26 cents a kWh from 2026 to 2030 (2025 dollars). Its parts:
- **Generation:** 5.44 to 6.46 cents, +1.02.
- **Transmission:** 2.49 to 2.62 cents, +0.13.
- **Distribution:** 1.28 to 1.39 cents, +0.12.
- In the US, generation falls from 7.47 to 6.79 cents while transmission and distribution rise.
- The gas price paid by the Texas region's power plants rises from $3.76 to $4.35 per MMBtu in the same case.

The table gives these parts, not a cause.

**A low base year, found here and not by a reader.** The Texas region's price is 9.71 cents in 2025, falls to 9.21 cents in 2026, and rises to 10.47 in 2030; set against 2025, the rise is 7.8%. The kept form gives all three years. The US is 13.54 cents in 2025, 13.48 in 2026 and 13.14 in 2030.

**The finding as kept:** "In EIA's 2026 outlook, its baseline case, the average price of electricity in the Texas Reliability Entity region rises from 9.2 cents a kWh in 2026 to 10.5 cents in 2030 after inflation, 14%, the largest rise of its 25 regions (from 9.7 cents in 2025); the US average falls 2.5%, from 13.5 to 13.1 cents. Most of the Texas region's rise is in the price of generation, 5.4 to 6.5 cents."

### T1: "the negative hours are shallow; the hub price is not what most power is sold at" (two investors, two engineers)

**Right, and F3 stands as kept.** In 2026 the median negative West price was minus $2.47 a MWh (minus $3.42 in 2025); 160.75 hours were below minus $10, and 41 below minus $20. Real-time hub prices settle the market's balancing, not contracts.

The years before add to F3: the West hub's hours below zero, 1 January to 15 December, were:
- 131 in 2015;
- 989 in 2022;
- 619 in 2025;
- 1,056.5 in 2026, the most of the twelve years.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T3 | Planned dates slip; "the next three states" is not shown | Right: EIA-860M's dates are the owners' reports. CA, AZ and OR together make 17.9 GW against Texas's 27.0, but the post named only California. |
| T4 | "Since the series begins in 2019" is a short record | Right: the table holds January 2019 to November 2026 (95 months); the IMF's own series runs longer. "The highest since 2019" claims no all-time record. |
| T7 | "About the same" while the bill rises 5.7% feels like spin | Both figures were in the post; the outsiders read the nominal figure as the one that matters to them. |
| T8 | A record month heading a year that fell; "turned away" blurs economic dispatch-down | Right: January to November fell 3%. In March 2026, 0.93 million MWh of the 2.59 million was economic, 1.64 million redispatch and 0.02 million manual. |
| T10 | Two weeks of weather; 287 of 360 hours | Right. |
| T11 | EIA-930 holds no rooftop solar; "at least" fuzzes it | Right: EIA-930 counts utility-scale output only, so "America's solar panels" overclaims. |
| T12 | No weather adjustment; "rose the most in a year" reads as a record | Right: the ERW holds no temperature beside these areas. |

## Kept

- **Y41 (q939):** in EIA's 2026 outlook, its baseline case, the Texas Reliability Entity region's average price rises 14% after inflation from 2026 to 2030, from 9.2 to 10.5 cents a kWh, the largest rise of 25 regions (from 9.7 cents in 2025), while the US average falls 2.5%. Kept for the trade.
- **F3** stands as kept, now with a second round of readers and the years since 2015.
