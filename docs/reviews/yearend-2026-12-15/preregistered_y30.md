# Round Y30, registered before any reader answers (chain 920, session 25001, 16 December 2026, 11:10 UTC)

The batch is `batch30.md`: twelve posts. Nine come from Part AF's answers (`docs/state/c920/questions_af.md`, `answers/q581` to `q600`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch30.py`, kept in the window's run folder: 9 checks, 0 differ at the first run).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y30.py` and its output), and the posts were written to them:
- **q588.** 2015 was a high year for the Faroe Islands' wind and water (60%, against 51% in 2014); the share moves a lot from year to year (55% in 2024, 36% in 2021). The question set ten years, and T10 keeps them. A reader who calls 2015 a peak is right, and is not hidden from.
- **q593.** Botswana's own share swings month to month (41% to 91% since July 2024), and the whole of 2017 was 80%. T4 says "now", for January to June 2026 against the same months of 2025; it does not say "the most ever". The table gives no reason for the change and T4 names none.
- **q582.** The EU's gas from outside the EU runs between 246 and 307 TWh every month of 2025 and 2026; the largest month of last winter is not above every summer month (July 2025: 305 TWh). T12 sets it against the summer's mean and says no more. Storage is not in the table and T12 does not name it.
- **q583.** Gross inland deliveries are coal used, not only coal burned: power and heat plants took 13.0 million tonnes of last winter's 28.1 (35.7 of 61.3 in 2016-17), coke ovens 7.9. T3 says "used". December 2015 is not held, so the first whole winter is 2016-17, nine winters before, and T3 says so.
- **q581.** DESNZ's total demand counts the United Kingdom's gas, Northern Ireland included; T1 says Britain, as DESNZ's own titles do. Homes were 109 of 236 TWh in the first quarter of 2026; power stations 54. January to March 2025 was larger (252 TWh), so T1 does not call 2026 a record.
- **q594.** Power capacity, not the energy a battery holds; batteries in homes and businesses are not counted. Pumped storage has stood at 2,744 MW every year since 2015. In 2025 grid batteries gave out 2,274 GWh, pumped storage 1,437.
- **q595.** A change in net capacity held (new less retired). Germany was also first in 2023 (14.3 GW of 53.5).
- **q590.** Solar's share of load, public net production only; panels that feed no public meter are not in it. December 2024 against June 2024 gave 5.6% and 18.2%.
- **q600.** Hours in UTC; the 2024 lull began 10 November 15:00 UTC (09:00 central). The line is a tenth of each year's highest hour (2,627 MW in 2023, 2,767 in 2024, 2,826 in 2025). 2026 is not held, so T11 is written on 2024 and 2025.
- **Not sent:** q584 (oil: flat, against a year of lockdowns); q585, q586 and q592 (refused as asked); q587 (Hong Kong: plain, and far from the reader); q589 (Luxembourg: a measure of the books); q591 (Brazil: far from the reader); q596 (a forecast's error: equal in winter and summer, nothing to see); q597 (California's areas: the answer is the largest area); q598 and q599 (rankings Eurostat publishes itself).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y29 (investor, engineer, outsider), word for word, with `batch29.md` changed to `batch30.md`, in three draws of three (`runs/c920/y30_<persona>.txt`). Each reads only `batch30.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q581, Britain's gas in winter.
  - T3: q583, the EU's hard coal in winter.
  - T4: q593, Botswana's own electricity.
  - T6: q594, Britain's grid batteries.
  - T7: q595, Germany's new solar.
  - T8: q590, southeast Europe's December sun.
  - T10: q588, the Faroe Islands' wind and water.
  - T11: q600, Texas's wind lull.
  - T12: q582, the EU's gas imports in winter and summer.
- **Positive controls**, word for word as in rounds Y8 to Y29: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T1, T6 and T10 speak of Britain or the Faroe Islands, T3, T7, T8 and T12 of Europe. A reader who calls the batch far from home names the reader's place, not a fault of one post.
