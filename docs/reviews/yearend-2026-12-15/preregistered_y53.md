# Round Y53, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 23:30 UTC)

The batch is `batch53.md`, twelve posts. Nine come from Part BC's answers (`docs/state/c920/questions_bc.md`, `answers/q1041` to `q1060`). Every post is dated between 17 and 31 December 2026, and every candidate names its span in its first sentence, the title (round Y48's ruling).
- Three are about power in North America (T1 California's batteries, T7 California and the Northwest, T10 Alberta).
- One is about federal land (T3 acres under oil and gas lease).
- Five are about Europe (T4 Portugal's sun, T6 Denmark's sun, T8 Belgium's wind, T11 Italy's imports, T12 Norway's gas).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch53.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "8:10 pm on 18 August, California time" (T1), from 03:10 UTC on 19 August;
- "54.7% fewer than at the most, in 2008" (T3), from the two amounts;
- "48.7% of the use" (T6), from the wind and the gross consumption;
- "27.1% more" and "21.8 TWh more went to California" (T7), from the two years' flows and the net flow;
- "6 pm on 17 February" (T10), from 01:00 UTC on 18 February;
- "3.3% more" (T12), from Norway's two amounts.

Rounding is half up throughout.

**Faults found before any reader** (`runs/c920/faults_y53.py` and its outputs `faults_y53.out`, `faults_y53b.out`, `faults_y53c.out`):
- **San Diego's highest hour (q1046) is not sent.** Its 5,395 MW came at 10 am local time on 8 September 2026, and 226 hours of 2026 stand above 2025's highest, many at 8 and 9 am: a change in what is reported cannot be ruled out.
- **The central plains' forecast miss (q1043) is not sent.** SPP's day-ahead forecast stood 5 to 10 GW above the demand on every day from 22 to 30 January 2026, and on 20 January it equals the demand in every hour: a filing, not a forecast, cannot be ruled out.
- **The central plains and the Midwest's trade (q1060's largest rise) is not used.** In 2026 the two regions' own reports of the flow differ by up to 6.4 GW on average in a month (October); California and the Northwest's reports agree within 11 MW on average in every month of 2025 and 2026, and T7 uses them.
- **Qatar's gas to the EU (q1057's largest fall) is not used.** Eurostat's EU27 rows from Qatar end in March 2026; the table leaves out zeros and blanks alike, so a stop cannot be told from a figure withheld. T12 names the partners whose months are all held.
- **California's battery peak (T1) is not a spike:** the five-minute values beside it are 13,252 and 13,137 MW, and the next day's most was 13,306 MW.
- **Refused as asked:** q1047 (no oil in the fuel costs), q1048 (no crude production in the Outlook), q1058 (no India), q1059 (no coal in Denmark's supply); each gives what its table holds.
- **In part:** q1042 (the table begins on 24 August 2025), q1043, q1045, q1046, q1049 (2000 is not held), q1057 (January to August).

**The faults of rounds Y42 to Y52 were applied before writing:**
- **The span in the title:** every candidate.
- **A ratio gives both amounts:** T1, T3, T6, T7, T10, T11 and T12.
- **A fall is named as a fall:** T3 "fewer", T7 "2.2% less", T12 "33.3 TWh less".
- **No cause the table does not hold:** none is given for the leases, the batteries, the trade, Norway's gas or any of the shares.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson): California's batteries are in G3 (q96, the hour from 7 to 8 pm against gas); T1 is their most at one moment, a new measure. Y40 (q902) is California's net imports in December; T7 is the year's flow with the Northwest. Y44 (q988) is federal lease revenue; T3 is the acres under lease. q314 told Denmark's wind (dead, told widely); T6 is its sun. Portugal, Belgium, Italy, Alberta and Norway's gas to the EU are in no kept finding's body.
- **A date from an older dataset** (round Y52's lesson): every candidate reads its newest table; BLM's sheet is the FY25 one, of April 2026.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q1042:** CAISO's Total batteries, net of charging, every five minutes; 2025 is held from 24 August.
- **q1049:** federal leases only, on the fiscal year's last day.
- **q1052, q1054, q1053:** Energy-Charts' public net power and load, UTC hours; Italy's 2026 rows are quarter-hours, each weighted by its own interval.
- **q1055:** Energinet's settlement data, revised for up to two years.
- **q1060:** EIA's regions, not states; the absolute flow, both ways, summed hour by hour.
- **q1050:** Alberta's internal load, held from January 2025, so two years only.
- **q1057:** Eurostat's gross calorific value; partners outside the EU only.

**Not sent:**
- q1043, q1046 (above);
- q1041 (Bonneville's wind, the fourth of seven years), q1044 (nuclear outages, 2.6% below 2025's most), q1045 (constraint-hours, CAISO and SPP only), q1051 (Britain's quietest day, a measure without embedded generation);
- q1047, q1048, q1058, q1059 (refused);
- q1056 (Switzerland's and Czechia's wind are small; Austria's +2.0%).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y52 (investor, engineer, outsider), word for word, with `batch52.md` changed to `batch53.md` (`runs/c920/y53_<persona>.txt`). Each reads only `batch53.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1042, California's batteries at their most.
  - T3: q1049, federal acres under oil and gas lease.
  - T4: q1052, Portugal's sun.
  - T6: q1055, Denmark's sun.
  - T7: q1060, California and the Northwest.
  - T8: q1054, Belgium's wind.
  - T10: q1050, Alberta's use.
  - T11: q1053, Italy's net imports.
  - T12: q1057, Norway's gas to the EU.
- **Positive controls**, word for word as in rounds Y8 to Y52: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y52).
- Every fault a reader names is checked against the tables before anything is kept.
