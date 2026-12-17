# Round Y52, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 23:03 UTC)

The batch is `batch52.md`, twelve posts. Nine come from Part BB's answers (`docs/state/c920/questions_bb.md`, `answers/q1021` to `q1040`). Every post is dated between 17 and 31 December 2026, and every candidate names its span in its first sentence, the title (round Y48's ruling).
- Three are about power at home (T1 Lake Mead, T3 gas burned for power, T7 the wind by grid).
- Three are about plants and what they hold (T10 reactor licences, T11 renewable diesel, T12 carbon dioxide by plant).
- Three are about fuels in Europe (T4 jet fuel, T6 diesel, T8 Poland's hard coal).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch52.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "its lowest on any day since the lake first filled" and "3.4 feet under the earlier low" (T1), from every day held from 1938;
- "more than in any month held" and "0.2% above the earlier high" (T3), from every month held from January 2001;
- "2.2% more than in 2019" (T4) and "18% less than in 2019" (T6), from the two amounts;
- "half as much" (T8) and "2.7 times an ethanol plant" (T11), from the two amounts.

Rounding is half up throughout.

**Faults found before any reader, and mended in both routes (route 2 first):**
- **A spike in the hourly weather.** Route 2's first run found 165.2 degrees F at Waukegan, Illinois, on 28 July 2026. A reading more than 15 degrees above both neighbouring hours is left out (41 readings); the faults check (`runs/c920/faults_y52.py`) then found many stations at exactly 100.04 degrees F in a single hour and a shared jump at 00:00 UTC on 8 September, so q1022 is not sent.
- **"(s)" for a small capacity.** EIA prints "(s)" for a biofuel capacity under half a unit; that plant is counted and not summed (q1031).
- **The newest month held.** The EU27 oil total ends in June 2026, so q1037 and q1038 are January to June; the power burn ends in July, so q1034 is June and July; the solid fuels are January to July for the countries holding every month.
- **Extended for the batch:** q1021 every day held from 1938; q1034 every month held from January 2001. Route 2 was extended first: 1,022 figures, 0 differ.
- **Refused as asked:** q1035 (`eia_crude_first_purchase_prices` holds four states and the Mars blend, not every state, and no price for the country; the four are compared).
- **In part:** q1022 to q1030, q1034, q1036 to q1038.

**The faults of rounds Y42 to Y51 were applied before writing:**
- **The span in the title:** every candidate.
- **A ratio gives both amounts:** T3, T4, T6, T7, T8 and T11.
- **A fall is named as a fall:** T6 "less than in 2025", T8 "half as much".
- **No cause the table does not hold:** none is given for Lake Mead's fall, the EU's diesel, Poland's coal or the licences' dates.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson): q1025's ERCOT reserve price, $1.57, is Y10's (q577), and is not sent; q1040's Brazil water share repeats q419 (dead); q1033's salt caverns stand beside Y8 (q523); q1032's platforms repeat q413 (dead); q1024's Texas sun stands beside kept finding 5 (q16). None of the nine sent is in a kept finding's body: Lake Mead appears only in q341 (dead, Hoover Dam's power), gas for power and EU diesel and jet fuel in none.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q1021:** the elevation at the end of each day as Reclamation gives it; 1935 to 1937 left out, the lake filling.
- **q1034:** EIA's monthly consumption by the electric power sector; July 2026 against July 2024 is a near tie, 0.2%.
- **q1037, q1038:** gross inland deliveries observed, without the biofuel portion; the EU27 total Eurostat gives. Every one of the 27 countries holds all six months of both years (faults check).
- **q1023:** EIA-930's hourly net generation, the hours held in both years.
- **q1036:** gross inland deliveries of hard coal (C0100), tonnes; Poland's rise holds in each of the seven months (faults check, not in the post).
- **q1027:** the NRC list's dates as it gives them; a reactor running past its date is under the NRC's timely renewal rule, which the list does not say.
- **q1031:** renewable diesel is counted with the other biofuels EIA lists beside it.
- **q1028:** eGRID's newest year is 2023.

**Not sent:**
- q1022 (the hourly weather's artifacts, above);
- q1024 (Texas's sun, told before), q1025 (Y10), q1040 (q419), q1032 (q413), q1033 (beside Y8);
- q1026 (only generators not wholly owned by their operator);
- q1029 (mercury controls, 97%, known);
- q1030 (EPA's file of September 2024);
- q1035 (refused);
- q1039 (Peru's gas, 0.8% less).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y51 (investor, engineer, outsider), word for word, with `batch51.md` changed to `batch52.md` (`runs/c920/y52_<persona>.txt`). Each reads only `batch52.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1021, Lake Mead's lowest day.
  - T3: q1034, gas burned for power in July.
  - T4: q1037, the EU's jet fuel.
  - T6: q1038, the EU's diesel.
  - T7: q1023, the wind by grid.
  - T8: q1036, Poland's hard coal.
  - T10: q1027, reactor licences.
  - T11: q1031, renewable diesel.
  - T12: q1028, carbon dioxide by plant.
- **Positive controls**, word for word as in rounds Y8 to Y51: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y51).
- Every fault a reader names is checked against the tables before anything is kept.
