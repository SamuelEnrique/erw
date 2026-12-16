# Round Y28, registered before any reader answers (chain 920, session 25001, 16 December 2026, 10:06 UTC)

The batch is `batch28.md`: twelve posts. Nine come from Part AD's answers (`docs/state/c920/questions_ad.md`, `answers/q541` to `q560`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch28.py`, kept in the window's run folder: 9 checks, 0 differ). Its first run found one fault, and the post was mended before this record: T11 said "twice", but 17.6% over 9.4% is 1.9 times, so it now says "almost twice". Two lines that went beyond the tables were also rewritten before any reader: T3 had named cold weather as the cause (the table holds prices, not weather), and T6 said the batteries "do not last the night" (a judgement, not a figure).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y28.py` and its output), and the posts were written to them:
- **q557.** Weekly exports rose in most years since 2016, but not every year (2021, 2024 and 2025 dipped), and the newest weeks are EIA's weekly estimates. Imports still exceed exports in every year held (6.2 million against 4.2 million barrels a day in 2026's weeks), so T1 says so. Ten years: 2016 is the first year of the decade, not the lowest (2014 was 0.2 million).
- **q543.** December 2025's $5.08 is not the high: January 2026 paid $10.15, the most since February 2021's $17.43, then fell to $3.11 by March. T3 is written on that month, not on December. It is a delivered cost before inflation, the national average; some states paid far more (Maryland $40.57 in January 2026), not claimed.
- **q553.** A place in the queue is a request, not a plant (round Y26's control): T4 says so in its own words.
- **q551.** Hours at full power by nameplate, taken together; a battery is seldom run from full to empty, so T6 says "hold about three hours", not that they run three.
- **q541.** Net of what each state takes in: Texas sends more gas through, but takes much back. 2014 to 2024 almost doubled (1.91 times), so T7 says "almost twice".
- **q559.** Federal land only (Native American land is another class); the country's own production is not in this table, so no share is claimed.
- **q548.** 2019 is the first year held; 2026 is not whole (seven months).
- **q547.** The share is of what Italy used (load), not of production; one interval of 8,832 is missing in 2026's solar.
- **q544.** EPA's list for its model, not utilities' own plans; a date can be put off. T12 says "set to close", and says what the rest holds.
- **Not sent:** q545 (oil plants: a list, no turn); q549 (Austria: the summer high is known); q550 (refused in part); q552 (old turbines: a fact without a turn); q555 (Texas's share rose from 36% to 42%, but its own volume is a list item); q556 (the price per ton hides the heat a ton holds); q558 (credits are not gallons; a reader cannot use the number); q542, q546, q554 and q560 are refused as asked.

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y27 (investor, engineer, outsider), word for word, with `batch27.md` changed to `batch28.md`, in three draws of three (`runs/c920/y28_<persona>.txt`). Each reads only `batch28.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q557, crude exports.
  - T3: q543, power plants' gas in January.
  - T4: q553, ERCOT's queue by kind.
  - T6: q551, battery hours.
  - T7: q541, Pennsylvania's gas.
  - T8: q559, federal oil.
  - T10: q548, Canada's gasoline.
  - T11: q547, Italy's sun.
  - T12: q544, EPA's coal list.
- **Positive controls**, word for word as in rounds Y8 to Y27: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y27.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T4 and T9 both speak of the Texas queue. A reader who joins them is not a fault of T4.
