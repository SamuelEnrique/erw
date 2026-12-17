# Round Y71: nine readers on Part BU's candidates (chain 920, session 25001, 17 December 2026, about 07:00 UTC)

**No candidate survives R0. Three meet the trade rule; two are kept after their faults were checked against the tables, and each fault, checked, changed the words. The third, T12, dies on a true fault the tables show:**
- **Y78 (T1, q1412), mended to the seven months since oil jumped:** from March to September 2026, Brent crude averaged $101.16 a barrel, 46.5% more than in the same months of 2025 ($69.03), and gas in Europe 56.2% more; natural gas in the US averaged $2.93 per million Btu, 9.8% less ($3.25). Of the World Bank's nine energy prices it is the only one lower, over the seven months as in September alone. Every professional stopped in every draw; four passed it on.
- **Y79 (T6, q1415), mended to the EU as a whole:** from January to June 2026, 17.0% of the crude oil the EU imported came from the United States, 37.5 million tonnes of 221.3 million, against 3.6% in the same months of 2019 (8.9 of 250.3). Germany took 7.9 million tonnes of American crude (20% of its imports), France 6.3 million (28%). Every investor stopped in every draw, the engineers in two; two passed it on.

**Setup.**
- The round was registered in `preregistered_y71.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch71.md`.
- Every answer is kept word for word in `answers/y71_d<draw>_<persona>.md` (`runs/c920/save_y71.py`). The tally is `runs/c920/tally_y71.py` (`runs/c920/tally_y71.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1412 eight of nine energy prices dearer, US gas the one lower | Y Y Y | Y Y Y | n n n | 4 | one outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1402 large wildfires in 20 states | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q1416 Russian crude in 2 EU countries | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n Y | n Y n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1415 American crude in 9 EU countries | Y Y Y | Y Y n | n n n | 2 | none | 0 | dies |
| T7 | q1403 major disasters declared in 31 states | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q1409 New Mexico's share of federal royalties | Y Y n | Y Y Y | n n n | 1 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | one outsider | 2 | dies |
| T10 | q1408 the Gulf's best first half | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T11 | q1414 pipeline gas to Mexico, the record month | Y Y Y | n Y n | n n n | 2 | none | 0 | dies |
| T12 | q1419 three grid flows reversed from 2019 | Y Y Y | Y Y Y | n n n | 5 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** no post survives; T1 and T12, stopped by every professional of draw 1, lose the outsider.

**The trade rule:** T1 (I YYY, E YYY, 4 pass-ons), T6 (I YYY, E YYn, 2) and T12 (I YYY, E YYY, 5) meet it. T8 (one pass-on) and T11 (the engineers in one draw) do not.

## The faults the readers named, checked

The checks were made with the csv module against the tables, and every figure a kept finding gives is in both routes (666 figures, 0 differ): q1412 gains each price's mean of March to September 2025 and 2026 and the gap between Brent and WTI in September 2026; q1415 gains Eurostat's own EU27 aggregate and the tonnes of Germany, France and Ireland.

### T12: "New England's 7 GWh is a wash, not a reversal" (every investor, every engineer, one outsider)

Right, and the pair with the most readers' interest is worse: **a true fault.** The table's value for a pair is the mean of the two sides' reports where both report. Over January to November 2019 the Mid-Atlantic reported 38,168 GWh flowing to it from the Midwest, while the Midwest reported 21,329 GWh flowing the other way, from the Mid-Atlantic; the mean, 8,351 GWh to the Mid-Atlantic, is the mean of two reports of opposite sign. By the Midwest's own reports the flow ran from the Mid-Atlantic in both years (21,329 GWh in 2019, 20,352 in 2026); by the Mid-Atlantic's it reversed. The tables cannot say which side is right, so no reversal can be claimed. New England's pair (15,567 GWh from Canada in 2019, a net 7 GWh to Canada in 2026) and Canada and the Northwest's rest on one side's reports only (the American side's). T12 dies. Left for a later round, from the American side's reports only: New England's net imports from Canada fell from 15,567 GWh over January to November 2019 to about none in 2026, the months running both ways.

### T1: "US gas at $2.95 against $2.97 is flat; one month is stale by December" (two engineers, two investors)

Right on both. September 2026 is the World Bank table's newest month, and one month against one reads as noise in a year when Brent ran from $66.80 in January to $120.40 in April, $85.40 in June and $116.80 in September. Over the seven months from March, when Brent first passed $100, US gas is again the only one of the nine lower, by 9.8% rather than two cents; the kept finding gives the seven months. Over January to September US gas averaged a little more than in 2025, because January 2026's mean was $7.58; the kept finding says March to September and why.

### T1: "counting Brent, WTI, Dubai and the average pads the nine" (one engineer)

Right; the kept finding names Brent, Europe's gas and the US's gas and does not count nine.

### T1: "a $20 gap between Brent and WTI goes unexplained" (two engineers)

The table's: $116.80 against $96.90 in September 2026, $19.90; $120.40 against $98.60 in April. The tables give no cause; the finding is not about the gap and names none.

### T6: "Ireland's 75% is one small market" (two investors, two engineers)

Right: Ireland imported 1.4 million tonnes of crude from January to June 2026, of the EU's 221.3 million. The kept finding leads with the EU's own aggregate (17.0% against 3.6%) and gives Germany's and France's tonnes.

### T6: "a partner may be where the cargo came from, not where the oil was produced" (one engineer); "Rotterdam re-exports" (one investor)

The table gives Eurostat's partner without saying whether it is the country of origin or of consignment; the kept finding says "from the United States, as Eurostat records the partner". Whether the Netherlands re-exports the crude the tables cannot say; the EU's own aggregate counts imports from outside the EU only once.

### T8: "New Mexico does not pay: operators pay on federal leases there" (two investors, two engineers, two outsiders)

Right; the words were wrong. ONRR's table gives the state where the lease lies; mended it would read "oil and gas produced on federal leases in New Mexico paid 81%". T8 does not meet the trade rule (one pass-on) and is not kept.

### T3: "counting states hides that 2015 had more large fires" (every reader)

Right: 205 fires of 10,000 acres or more in 2015 in 13 states, against 130 in 20 in 2026. T3 is dead.

### T7: "31 is an ordinary year; declarations follow governors' requests" (most readers)

Right: from 2015 the count ran between 22 and 51, and 31 came in 2018 and 2023 too. T7 is dead.

### T4: "it was the pipeline exemption" (three engineers)

The tables give no pipeline; T4 named none and is dead.

### T11: "the rise from January is the summer" (one engineer); "since 1973 adds weight: the flow was small before 2015" (one engineer)

Right on both; T11 does not meet the trade rule.

## What round Y71 teaches

- **A pair's mean can hide two sides that disagree.** Before claiming a flow changed direction, read each side's own report; a reversal that is only in the mean is not one.
- **A trade reader takes one month in December as stale.** Where a monthly table's newest month is months old, give the months since the change, with their run.
- **"A state paid" for what was paid on a state's land is wrong in every reader's eyes.** Name who pays.
- **Counting places over a line loses to the total when the line favours the newest year** (T3, T6): lead with the total, then the places.
