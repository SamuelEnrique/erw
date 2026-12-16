# Round Y34: nine readers on Part AJ's candidates (chain 920, session 25001, 16 December 2026, about 13:09 UTC)

**Four are kept, all for the trade: T1 (q665, battery power against stored energy), T10 (q667, West Texas's price against Houston's), T3 (q668, February's midday price in Texas) and T4 (q663, California's 2026 peak with no emergency alert).** None survives R0: no outsider stopped for any of them, and every outsider could not say what T1, T3 and T10 meant.
- T1 and T10: every investor and every engineer stopped in every draw; six pass-ons each.
- T3: every investor and every engineer stopped in every draw; four pass-ons.
- T4: every investor and every engineer stopped in every draw; two pass-ons. One of its words was wrong (below), and is mended before it is kept.

**Setup.**
- The round was registered in `preregistered_y34.md` (13:06 UTC; its q668 line was mended at 13:07, before any reader was sent) before any reader answered. The batch is `batch34.md`.
- Every answer is kept word for word in `answers/y34_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y34.py`.
- The persona prompts are those of round Y33, with `batch33.md` changed to `batch34.md` (`runs/c920/y34_<persona>.txt`).
- The tally is `runs/c920/tally_y34.py`, and its output is `runs/c920/tally_y34.out`. The faults are checked by `runs/c920/faults_y34.py` (output `faults_y34.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q665 battery power against stored energy | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q668 February's midday price in Texas | Y Y Y | Y Y Y | n n n | 4 | every outsider | 0 | dies |
| T4 | q663 California's peak with no emergency | Y Y Y | Y Y Y | n n n | 2 | the outsider of draw 2 | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q661 New York City on Christmas Day | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q671 California's power from other states | Y n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T8 | q676 the Gulf Coast's refineries | n n n | n n n | n n n | 0 | the outsider of draw 2 | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | the outsider of draw 1 | 2 | dies |
| T10 | q667 West Texas against Houston | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T11 | q666 California's batteries this December | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 2 | 0 | dies |
| T12 | q677 Texas's demand growth | Y Y Y | n n n | n n n | 1 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

## The faults the readers named, checked against the tables

- **T4, "within 2%": the readers are right.** 49,959 MW is 1,145 MW, or 2.2%, below 51,104 MW (the investor of draw 1 and the engineers of draws 1, 2 and 3). The post said "within 2%"; it should have said "within 3%", or "1,145 MW short". The word is mended in the finding.
- **T4, "CAISO's own 2022 record was about 52 GW":** right, and the post said whose figure it used (EIA's hourly data). The finding keeps saying so, so that no one reads 51,104 MW as CAISO's record.
- **T4, "2022's heat was West-wide and starved imports; the post gives no cause":** the table holds no weather and no imports for the day, and the post claims no cause. The finding says the alerts fell; it does not say why.
- **T10, "no cause, and averages hide the spikes":** the West load zone's premium over Houston has come and gone before. By calendar year: 2015 +1.7%, 2016 -10.9%, 2017 -18.7%, 2018 +20.8%, 2019 +26.4%, 2020 +37.1%, 2021 -2.5%, 2022 -11.0%, 2023 +19.4%, 2024 +31.3%, 2025 +27.1%, 2026 to 13 December -0.0% (`faults_y34.out`). "Lost its premium" holds for 2026; "for the first time" would not, and is not said. The chart shows every year, so the reader sees the swings.
- **T10, "each set against the same days of 2025" is muddled:** fair. The figures for 2025 in the post are the same days (to 13 December); the whole year is +27.1%. The finding names the days once and plainly.
- **T3, "the first held" is jargon; February is a low month anyway:** the words are fair and are mended ("since 2015, as far back as the table goes"). The season is not the whole of it: February 2026 is the lowest of all 144 months held, below every spring month (next February 2024 at $4.925, then March 2024 at $7.88).
- **T1, "Texas is not ERCOT":** right; the post said "Texas's grid". EIA's list gives Texas the state 19.8 GW. **"EIA's energy figures for batteries are patchy":** every ERCOT unit in service gives its energy; one CAISO unit of 17.5 MW does not, and is counted as none.
- **T11, "the fleet grew":** right, and it dies. CAISO's batteries in service through 2025 were 15.8 GW; now 17.3 GW (+9%), so the fleet's growth is part of the 23%, not all of it.
- **T7, "rooftop solar is outside the total, so 'used 9% less' overstates the fall":** right, and it dies. California's own generation in the same total rose from 196 TWh to 206 TWh.
- **T12 and T8, "a year late" and "July data in January":** fair; both die.

## Kept

- **Y16 (q665), for the trade:** Texas's grid now runs more battery power than California's, but California's batteries hold nearly twice the energy.
- **Y17 (q668), for the trade:** last February the median midday price in Texas was $2.99 a MWh, the lowest of any month since 2015.
- **Y18 (q667), for the trade:** West Texas's power price has lost its premium over Houston in 2026.
- **Y19 (q663), for the trade:** California came within 3% of its 2022 peak in 2026 with no emergency alert.

The four are written up in `docs/state/c920/candidates.md` (Part AJ). Y17 shares its table with Y15 (q650); if both are drawn, they are one story, and Y17's month is the sharper number.
