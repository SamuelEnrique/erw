# Round Y32, registered before any reader answers (chain 920, session 25001, 16 December 2026, 11:48 UTC)

The batch is `batch32.md`: twelve posts. Nine come from Part AH's answers (`docs/state/c920/questions_ah.md`, `answers/q621` to `q640`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch32.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y32.py` and its output), and the posts were written to them:
- **q638.** Liechtenstein counts solar by a new method from 2022; the old method gave 100.5 GWh of production that year, the new 103.3 GWh, so the method adds under 3 GWh and the doubling from 70.0 GWh (2015) to 136.4 GWh (2025) is not the method's. No exports in 2025. T1 says so.
- **q629.** Only agreements that carry a year can be counted by year: 97% of ERCOT's signed megawatts do, 5% of PJM's (none after 2022), all of NYISO's (none after 2023). T3 says PJM is not in the count and that signing is not building. The US's dated agreements doubled from 59.7 GW (2024) to 112.1 GW (2025).
- **q626.** November 2026 is not held (the table ends 23 October 2026): T4 speaks of September, the newest whole month, every hour of it held with all twelve five-minute values. The September fall (888 MW against 1,491) came as hydro fell 6% and the area's load rose 5% (6,468 MW against 6,169); January to September 2026 exported more than 2025 (3,389 MW against 2,324). T4 says both.
- **q631.** Domestic consumption over domestic meters; a home with two meters (Economy 7) counts twice. Great Britain's row includes the unallocated consumption from 2015; where the two rows meet (2014 without it, 2015 with it) a meter's use is 3,940 and 3,938 kWh, so the break is not the fall. The low was 2022 (3,238 kWh); 2024 rose from it. T6 says "home electricity meter".
- **q632.** Installed capacity at year end, not de-rated, not output. T7 says so.
- **q633.** Renewables only: the table has no total generation, so no share. January to March 2026 (44.1 TWh) is just above October to December 2025 (43.5); the next is January to March 2020 (40.9). T8 gives the quarter before.
- **q627.** Pacific local hour, the hour beginning; January to November 2026 against the same months of 2025. The top hour was noon in 2019, 10 am in 2020, noon in 2021, 1 pm in 2022 and 2023, 2 pm from 2024. The whole system: the table does not say where.
- **q624.** SEDS's total energy consumed by the industrial sector; natural gas consumed by industry is not in the table, so T11 names no fuel. 2024 the newest year.
- **q625.** A projection; AEO2026 names no Reference case, so T12 says "baseline case" and gives the eleven cases' range. Purchased electricity only: power a plant makes for itself is not in it.
- **Not sent:** q621 (Palisades, wholly out since it came back to EIA's list, is a restart, not an outage; Fermi's 50 days is one plant's spring outage, and the table does not say why a plant is out); q622 (diesel against gasoline: the seasons differ by 0.02); q623, q628, q630, q634, q636, q637 and q639 (refused as asked); q635 (all energy, not electricity); q640 (Suriname: two tables of one publication, the dam's figure perhaps not net).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y31 (investor, engineer, outsider), word for word, with `batch31.md` changed to `batch32.md`, in three draws of three (`runs/c920/y32_<persona>.txt`). Each reads only `batch32.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q638, Liechtenstein's own electricity.
  - T3: q629, Texas's connection agreements.
  - T4: q626, the Northwest's federal grid's exports.
  - T6: q631, the British home's electricity.
  - T7: q632, the UK's capacity on local networks.
  - T8: q633, the UK's best renewable quarter.
  - T10: q627, the hour California turns away the most solar.
  - T11: q624, Texas's industry.
  - T12: q625, industry's electricity by 2050.
- **Positive controls**, word for word as in rounds Y8 to Y31: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T1 speaks of a place far from America (Liechtenstein); T6, T7 and T8 of the UK. A reader who calls the batch far from home names the reader's place, not a fault of one post.
