# Round Y45, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 20:20 UTC)

The batch is `batch45.md`: twelve posts. Nine come from Part AU's answers (`docs/state/c920/questions_au.md`, `answers/q881` to `q900`). Every post is dated between 17 and 31 December 2026.
- Three look back on 2026 (T6, T7, T12).
- One looks ahead to 2027 and beyond (T8).
- Five are about this December (T1, T3, T4, T10, T11).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch45.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- "half as much again" for 51% (T1, T12) and 50% (T6);
- that the day's battery peak came in the 5 pm hour on more than half the days, both years (T4);
- that 14 March and 2 May are Central days (T7), and that 2026's record and every earlier year come from the same source, EIA-930 (T7);
- that the margin stays below zero from 2028 to 2030 (T8);
- that $87.27 is the highest of 2026 (T12).

**Faults found before any reader, and mended in both routes (route 2 first):**
- **AS_CAISO clears at $0.** `caiso_as_prices`' AS_CAISO region cleared at $0 in nearly every hour of both Decembers, and the price is carried by AS_CAISO_EXP (the system with the interties). q887 reports both, by name, and was not sent.
- **Two CAISO publications.** `caiso_curtailment_daily` comes from CAISO's workbook to 2025 and its Daily Renewable Report from 2026, and the method note says their output figures disagree. q888 compares curtailment only and was not sent; T6 uses the monthly table (`iso_curtailment_monthly`), CAISO's reported curtailments for both years.
- **An old report.** `ercot_cdr_reserve_margins` holds one report, December 2025's. q897 says so, and T8 names it.
- **Mixed sources in one record.** `generation_mix_records` takes CAISO's 2026 records from CAISO's own data and its earlier years mostly from EIA-930. T7 is about Texas, where every year comes from EIA-930.

**The faults of rounds Y42 to Y44 were applied before writing:**
- **A price named wholesale or retail:** T1 says wholesale.
- **An extreme beside the typical:** T3 gives September beside December; T4 gives the day's highest beside the mean; T12 gives 2026's highest and the record.
- **A ratio from a small base gives both amounts:** T3, T6 and T12.
- **A forecast named as one:** T8, the report's forecasts. T10 is a change between two forecasts, not a forecast's error.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q891.** Six trading days each year, one Gulf Coast price; jet fuel is not the ticket price.
- **q889.** EIA-930's battery output for the lower 48; the daily highest hour, not energy.
- **q886.** CAISO's five-minute battery output; the hour of the peak, in Pacific time.
- **q895.** CAISO's reported curtailments, January to November both years; output is not given, so no share.
- **q893.** A share of an hour's power, not MW; seven years before 2026 held.
- **q897.** One report, a year old, with its own count of load and plants.
- **q881.** The change between two forecasts for the same hour, not a forecast's error against what happened.
- **q890.** SPP's reported outages, all causes; CAISO's are by forced and planned only.
- **q899.** Weekly averages; November 2026 has two weeks held.

**Not sent:**
- q882 (one forecast set against the actual of other days);
- q883 (a forecast peak close to last year's);
- q884 (market transfers with neighbours few would know, and no December 2025);
- q885 (no December 2025);
- q887 (pennies a MW, and the $0 region);
- q888 (two publications);
- q892 (a 5% change);
- q894 (no 2025);
- q896 (nine places, few known);
- q898 (revisions, not growth, by FERC id only);
- q900 (round Y44's Y37 already carries ERCOT's reserves).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y44 (investor, engineer, outsider), word for word, with `batch44.md` changed to `batch45.md`, in three draws of three (`runs/c920/y45_<persona>.txt`). Each reads only `batch45.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q891, jet fuel and heating oil against a year ago.
  - T3: q889, America's grid batteries at their daily peak.
  - T4: q886, California's batteries at 5 pm.
  - T6: q895, California's curtailment in 2026.
  - T7: q893, Texas's wind and solar record.
  - T8: q897, ERCOT's reserve margins ahead.
  - T10: q881, how far forecasts move in five days.
  - T11: q890, SPP's plants out of service.
  - T12: q899, California's low-carbon fuel credit.
- **Positive controls**, word for word as in rounds Y8 to Y44: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y44).
- Every fault a reader names is checked against the tables before anything is kept.
