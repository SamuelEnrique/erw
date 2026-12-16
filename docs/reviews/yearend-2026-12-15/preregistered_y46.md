# Round Y46, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 20:45 UTC)

The batch is `batch46.md`: twelve posts. Nine come from Part AV's answers (`docs/state/c920/questions_av.md`, `answers/q901` to `q920`). Every post is dated between 17 and 31 December 2026.
- Three are about oil and fuel before the holidays (T1, T3, T10).
- Five are about the grid this December (T6, T7, T8, T11, T12).
- One looks back over 2026 (T4).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch46.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- that no week of the reserve's record is lower than the week to 4 December, and that the first week held is August 1982 (T1);
- that every one of the 11 places EIA prices diesel rose, the US and California included (T3);
- "six times as often" for 51 hours against 8, and that the south hub's minus $17.07 is the lower of the two hubs (T7);
- "3.7 times" for 6.6 against 1.8 million MWh (T11);
- that San Diego's is the largest rise of the five areas (T12).

One clause was taken out before registering: T4's "when the evening peak is highest" (of July), which no figure of q905 carries.

**Faults found before any reader, and mended in both routes (route 2 first where it counts the figure):**
- **Diesel's places.** EIA's table prices diesel for 11 places (the US, its fuel regions and California); its states and cities are gasoline only. q914's sentence first said "everywhere EIA prices it" and its careful line named states and cities; both were narrowed to the 11 places, with an assert.
- **Five regions without demand.** `eia930_region_hourly` holds no demand rows for the Carolinas, the Midwest, the Northwest, the Southeast and the Southwest in these days. q909 says "in part" and names them; it was not sent.
- **A second table.** q904's share of load takes the system's load from `caiso_area_load_hourly`; it says so, and was not sent.
- **One side of each pair.** q912 counts each pair from the report of the authority first in alphabetical order; not sent.
- **A record that begins in September.** `eia930_all_interchange` begins 13 September 2026; T11 gives the span and names each US grid's report.
- **Not curtailment.** q906's figure is the ERW's estimate of output below the limit the plants reported, all reasons; not sent.
- **Refused as asked:** q917 (no jet fuel supplied in `eia_petroleum_supply_weekly`) and q919 (no quantity of electricity sold in `eia_steo_forecasts`). q920 answered in part (no propane: WTI and Brent).

**The faults of rounds Y42 to Y45 were applied before writing:**
- **A price named wholesale or retail:** T3 retail, taxes included; T7 and T10 wholesale.
- **An extreme beside the typical:** T1 the fullest week; T4 the highest share and July's fewest days; T7 the lowest price; T8 the largest miss.
- **A ratio from a small base gives both amounts:** T7 (51 against 8), T11 (6.6 against 1.8 million).
- **A forecast named as one:** T8 is a day-ahead forecast's error against what came.
- **A table's own words for a share:** T4 says "as the ERW computes it"; T6 names CAISO's Today's Outlook.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q916.** Weekly stocks; the fullest week (1 January 2010) and the first week (20 August 1982) both given.
- **q914.** One week against one week; taxes included.
- **q905.** Days held, not calendar days (339 of 2026, 128 of 2025); the share at the evening peak, not of the day's energy.
- **q902.** A share of the supply other than batteries; the hours held in both years (360).
- **q908.** Day-ahead prices, Central hours; two hubs only.
- **q901.** The three zones summed; the hours with all six series in both years (359); the largest miss in Pacific time.
- **q920.** Six trading days each year.
- **q911.** The US side's report; gross flows either way, not netted hour by hour across grids.
- **q903.** The highest hour of 1 to 11 December; load by transmission access charge area.

**Not sent:** q904, q906, q907 (limits named by code), q909, q910 (balancing authorities few would know), q912, q913 (a 4% fall), q915 (a position in contracts, hard to read), q917 and q919 (refused), q918 (a median year).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y45 (investor, engineer, outsider), word for word, with `batch45.md` changed to `batch46.md`, in three draws of three (`runs/c920/y46_<persona>.txt`). Each reads only `batch46.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q916, the Strategic Petroleum Reserve at its lowest.
  - T3: q914, diesel at the pump against a year ago.
  - T4: q905, California's batteries and the evening peak.
  - T6: q902, California's imports this December.
  - T7: q908, negative prices in SPP.
  - T8: q901, CAISO's solar forecast.
  - T10: q920, crude oil against a year ago.
  - T11: q911, power from Canada and to Mexico.
  - T12: q903, San Diego's December peak.
- **Positive controls**, word for word as in rounds Y8 to Y45: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y45).
- Every fault a reader names is checked against the tables before anything is kept.
