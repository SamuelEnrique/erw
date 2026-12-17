# Round Y57, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 01:20 UTC)

The batch is `batch57.md`, twelve posts. Nine come from Part BG's answers (`docs/state/c920/questions_bg.md`, `answers/q1121` to `q1140`). Every post is dated between 17 and 31 December 2026, and every candidate names its span or its list's year in its first sentence (round Y48's ruling).
- Four are about what America has built or keeps (T1 power plant cooling, T8 wood pellet mills, T10 uranium recovery plants, T11 reactor licence renewals).
- Three are about the grid's operation (T3 Texas's batteries charging, T4 Texas's batteries in the day-ahead market, T12 Texas's grid notices by month).
- Two are abroad (T6 Norway's net sales of electricity, T7 Sweden's wind against its nuclear).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch57.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "1 of the 522" and the percentages of each kind (T1);
- "Sunday" for 16 and 23 August 2026 (T3), and 10.1 GW as the hour's net MWh;
- "72 MWh bought for every 100 sold", and "in every month they agreed to sell more than to buy" (T4), month by month;
- "the most of any year since 1993" (T6), 2025's net sales the highest held;
- "96% of what Sweden's nuclear plants made" (T7);
- "the fewest of any May since 2016", "more than in any May since 2016" and the 0 EIA gives for 2019 (T8).

Rounding is half up throughout.

**Both routes were extended for the posts before the batch** (649 figures, 0 differ): Norway's hydropower, use and generation for January to September of 2025 and 2026, and the NRC's first and last renewal by plant and date.

**Faults found before any reader:**
- **The NRC's table holds initial renewals only (T11).** Its header says so: later renewals, to 80 years, are a separate list. The first wording, "63 renewals", read as every renewal; the post now says "first renewals" and names what is left out, and q1127's answer was mended the same way.
- **Botswana's distribution (q1137) lacks February 2026**: the ERW's reader does not take a month that fails the brief's own sum. The answer gives March to June, and supply for January to June. Not sent.
- **The NRC's event reports (q1126)** are those of four months only (May to July 2025 and October 2026), and five states tie at two reports. Not sent.
- **The charging record (T3) falls near the end of the span held**, and the fleet grew through it: the post names the span and gives the most given back beside it, from the same week. It is the fleet's net, not its gross charging.
- **The day-ahead awards (T4) are commitments**, settled again in real time; the post says so.
- **Cooling systems (T1) are counted as systems**, not by the plant's size; the post says so.
- **EIA gives 0 employees for May 2019 (T8)**; the post names it.
- **Norway's balance (T6) is physical**, electricity crossing the border; the post gives exports and imports both, and the hydropower and use beside them, without a cause the table does not hold.

**Round Y56's lessons, applied before writing:**
- **Lead with what is built or done, not with what is proposed:** no candidate leads with a pipeline.
- **"Nameplate" where the figure is nameplate:** no candidate gives a nameplate figure as delivery; T3 and T4 give energy that moved or was awarded.
- **A list that counts a thing among several:** T1 takes each system's first cooling type and says so.
- **Name every year of a run, or none:** T11 gives each decade; T6 and T7 give the two years compared and the record.
- **A scale's steps in plain words:** no candidate uses a scale.

**The faults of rounds Y42 to Y55 were applied before writing:**
- **The span in the title:** every candidate names its months, its list's year or its days in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8 and T10.
- **A fall is named as a fall:** T6 "78% less", T8 "the fewest".
- **No cause the table does not hold:** none is given for Norway's sales, the mills or the renewals.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q193 (another table) asked the hours Texas's batteries charge; T3 is the most in one hour.
  - q686 and q447 asked what Texas's batteries sell a day ahead; T4 sets the buying beside it.
  - q494 asked licences to 80 years; T11 is the first renewals and says the 80-year ones are apart.
  - q506 asked Sweden's trade, q993 its nuclear; T7 is its wind.
  - q422 and q949 asked Norway's use; T6 is its trade.
- **What things do, not their status or printed name** (round Y54's lesson): T10 counts a plant as operating by EIA's status of the second quarter of 2026; T1 describes each kind of cooling by what it does with water.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** systems, not capacity or water.
- **T3:** the fleet grows; the net, not the gross.
- **T4:** day-ahead commitments.
- **T6:** a physical balance; one dry year may be the cause, and the table does not say.
- **T8:** facilities reporting; 2019's 0.
- **T10:** capacity is not production.
- **T11:** first renewals only.
- **T12:** the earlier years hold only the notices ERCOT announced to the press.

**Not sent:**
- q1126, q1137 (faults, above);
- q1122 (the most common notice is a maintenance restriction, not an emergency), q1123 (a mid-day hour, a few MW apart), q1128 (six applications, half naming no reactor), q1129 (a count of names), q1132 (plants by count, not capacity), q1133 (an activity mark), q1134 (acres, three blank), q1136 (Germany's general supply only), q1138 (a first fall since 2021, second most held).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y56 (investor, engineer, outsider), word for word, with `batch56.md` changed to `batch57.md` (`runs/c920/y57_<persona>.txt`). Each reads only `batch57.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1131, power plant cooling, new against old.
  - T3: q1124, Texas's batteries' hour of most charging.
  - T4: q1125, Texas's batteries buying and selling a day ahead.
  - T6: q1140, Norway's net sales of electricity.
  - T7: q1139, Sweden's wind against its nuclear.
  - T8: q1135, wood pellet mills and their employees.
  - T10: q1130, uranium recovery plants.
  - T11: q1127, reactor licence renewals.
  - T12: q1121, Texas's grid notices by month.
- **Positive controls**, word for word as in rounds Y8 to Y56: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y56).
- Every fault a reader names is checked against the tables before anything is kept.
