# The written answer "CO2 per MWh on each grid" (`q_grid_co2_rate`), chain 910, session 23031

Written by the main session on the code machine, 14 December 2026, 21:53 to 22:05 UTC. No model called, no web request, USD 0. Files beside this one are in `grid_co2_rate/`.

## What it answers

How many kilograms of CO2 a MWh carried on average on ERCOT, CAISO and SPP, one grid alone or one against another, over a calendar year named or the twelve whole months to the latest whole month held. The fourth thirty's fb05 and fd01 had no written answer at first asking.

- Table: `carbon_intensity_hourly`, `intensity_demand` (EIA-930's CO2 of the electricity consumed over demand, kg per MWh; ERCO, CISO, SWPP), public. The flat-load answer's own readers are used (`q_flat_load_dollars_tons._rates`, `_period`, `_grids`), so the two answers cannot drift apart.
- Figure: the plain mean of the hours, each hour once. Two or three grids are compared over the hours every grid kept holds. A grid under 95 percent of the period's hours is left out by name in the first sentence.
- The marginal rate beside it when asked, through `research_marginal.py`: ERCOT and CAISO only.

## The eight proofs

1. **Three wordings agree** (`grid_co2_rate/asked.out`): fb05, w3 and w4 give the same card for 2025: CAISO 189.5 kg and ERCOT 315.2 kg of CO2 per MWh, 125.7 kg apart, over the same 8,518 hours (97.2 percent of 8,760).
2. **The set's questions as typed.** fb05: as above. fd01 (the last twelve months, 2025-12 to 2026-11): CAISO 132.7 kg, ERCOT 305.4 kg, 172.6 kg apart, over the same 8,327 hours (95.1 percent). The sixty's c05 ("the average carbon intensity of CAISO's electricity in 2025"), refused until now for its place, is answered: 190.0 kg over CAISO's own 8,614 hours (98.3 percent) (`asked_c05.out`).
3. **Refusals by name** (`asked.out`, and the test file): the marginal rate on this machine (names `epa_avert_marginal_co2_hourly`, "not on this machine"); SPP alone in 2025 ("SPP 7,679 of 8,760 hours", under 95 percent); a season ("summer"); two years; a state outside the three grids (the engine names it); PJM and New York (the engine's own refusals).
4. **Hand check by another route** (`handcheck.py`, the csv module, row by row; `handcheck_2025.out`, `handcheck_last12.out`): 2025 over the 8,518 hours both hold: ERCOT 315.2195, CAISO 189.5462. Last twelve months over 8,327 hours: ERCOT 305.3669, CAISO 132.7386. CAISO alone 2025: 189.9517 over 8,614 hours. ERCOT alone 2025: 314.6318 over 8,664. Each equals the card's number to four decimals.
5. **It steals no question** (`pick_regress.out`): 192 questions, one pick moved: the sixty's c05, from a refusal to this answer, and it asks this answer's question. A flat load's, a battery's, a plant's and an allowance's questions stay where they were (pinned in the test).
6. **Test file**: `tests/test_session23031_research_grid_co2_rate.py`, 13 tests on made-up tables: the mean against arithmetic, the same hours for every grid, the floor, the last twelve months, both rates, the marginal rate alone with SPP left out, five refusals, the picks.
7. **Method line**: `docs/methods/research_typed_questions.md`, "CO2 per MWh on each grid", under the flat load's.
8. **Stored files** (fb05's): `grid_co2_rate/erw_2026_research_grid_co2_rate.csv` (24 rows, one a grid and month), `grid_co2_rate.py` (run by the engine: 5 numbers printed, all matched), `grid_co2_rate.do` (written, never run: no Stata on this machine), `grid_co2_rate.json` (the card).

## Limits, said plainly

- **No marginal figure of this answer has been computed from EPA's rows.** The table is in no archive this machine can read. The marginal path ran on a made-up table only.
- The mean is of hours, not weighted by demand. The card says so.
- SPP's hourly rate is held for 7,679 of 2025's hours (87.7 percent) and 5,832 of the last twelve months' hours: SPP is left out of every comparison today. That is the table's state, not a rule about SPP.
- PJM, MISO, NYISO and ISO-NE have rows in EIA's table and are refused by the engine before this module is asked; the refusal for PJM speaks of "prices and queues", which is the engine's standing wording and is not about CO2.
- An answer takes 6 to 13 seconds on this laptop (the table is read once a grid, and once more a grid when no year is named).
