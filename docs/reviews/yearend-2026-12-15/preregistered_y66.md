# Round Y66, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 04:40 UTC)

The batch is `batch66.md`, twelve posts. Nine come from Part BP's answers (`docs/state/c920/questions_bp.md`, `answers/q1301` to `q1320`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Eight count states, each with its list, so a reader finds their own state in it (round Y65's lesson):
  - T1, the states where the average home's electricity bill came to $150 a month or more;
  - T3, the states warmer than NOAA's 20th-century average;
  - T4, the states where one registered vehicle in fifty was battery-electric;
  - T6, the states whose largest kind of power plant capacity was wind or solar;
  - T8, the states where batteries lead the plants planned for 2027;
  - T10, the states where homes had more than 1 GW of net-metered capacity;
  - T11, the states drier than the 20th-century average;
  - T12, the states where coal was mined.
- One counts utilities (T7, the large utilities charging homes 25 cents or more), with each named.
- **Positive controls**, word for word as in rounds Y8 to Y65: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y28, restated:**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing.
- Every fault a reader names is checked against the tables before anything is kept.

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch66.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- the 29 states named (T1) and the 2 of 2019;
- the five states less than 2 degrees above the average and the six 5.5 degrees or more above it (T3), from q1306's rows;
- the 14 named (T4) and the run 1, 4, 8, 14;
- the five wind states and DC (T6);
- the 19 utilities by their EIA numbers (T7) and the 3 of 2019;
- the 8 battery states and the 48 states and Puerto Rico with any plan (T8);
- the run 2, 2, 5, 6, 6, 8 and California's 37% (T10);
- the seven states 20% drier or more, in order, and the four wettest (T11), from q1307's rows;
- that no state started mining coal (T12).

Rounding is half up throughout.

**Both routes were written before any post** (274 figures, 0 differ; route 2 written and committed first). After the answers, and before any post, q1312's sentence counted Puerto Rico among the states; it now says 48 states and Puerto Rico (no figure changed).

**Faults found before any reader:**
- **Refused by name, licence:** q1309 (New York City's hourly load), q1315 (the day-ahead hub prices of December) and q1316 (the scarcity hours): their tables' verdicts in docs/licenses.md are unsettled, not public. Route 1's reader stopped at the first; route 2 was then amended to read none of the three. No figure from them is in any post.
- **Refused by name, not held:** q1317 (Ember's table as held has demand and emissions only, no generation by source) and q1318 (Eurostat's households' table holds use by purpose, no prices).
- **Not sent:** q1301 (homes' gas at $20 or more) counts 36 states in 2026 against 51 in 2019, as many states lack a month of 2026: the two counts are not alike. q1319 and q1320 (EU solar against wind, imports against exports) count 18 countries in 2026 against 26 and 27 in 2019, for the same reason. q1304 (businesses at 15 cents) is near q1282 (Y64, homes at 20 cents). q1305 (homes' gas burned) and q1310 (Ontario's hours above 20,000 MW) lead with weather.
- **Near repeats checked:** T1 is near q1282 (Y64, homes' price per kWh); T1 is the monthly bill, price times use. T3 is near q1287 (round Y65's T4, the warmest of 27 years); T3 is against NOAA's 1901 to 2000 average, all 48. T4 is near q1268 (round Y64's T7, electric cars registered, which died); T4 counts states by share. T7 is near q1261 (round Y64's T1, Con Edison's price, which died); T7 counts utilities. T8 is near q1290 (round Y65's T8, plants for 2027 by grid, which died); T8 is by state and by kind. T12 is near q1193 (surface mines' share); T12 counts states.
- **T1 is dollars as paid,** not adjusted for prices in general (no price index is held); it gives the run of counts by year so no single year carries it.
- **T3 and T11 are nine months,** not the year.
- **T6 is capacity,** not what plants made; the post says so.
- **T8 is a plan;** the post says so.
- **T10 is net metering:** the post says panels whose owners never send power back are not in it, and that EIA's split by technology stops in 2019.

**Round Y65's lessons, applied before writing:**
- **No post names one state on its own:** every post lists the states it counts, or names the extremes beside a list.
- **A count or a run, not a seven-year nominal percentage:** T1, T4, T10 give the run of counts by year.
- **Check the run before calling a level new:** T1's count is 2, 1, 2, 12, 11, 16, 23, 29 (2019 to 2026); T4's 0 to 2021, then 1, 4, 8, 14; T10's 2, 2, 5, 6, 6, 8.
- **Avoid murky terms:** "net-metered" is said with "rooftop solar"; "capacity" with "what plants can produce at once".
- **Read every earlier question on a table:** the near repeats above.

**The faults of rounds Y42 to Y64 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **No note to the record in a post:** no post says "the ERW's copy" (T8 says "as the ERW sums them", the method's name).
- **Readers fill in causes; give none the table lacks:** no post gives a cause.
- **A season against another season is not growth:** every comparison is the same months of two years.
- **Avoid small-base superlatives:** T7 counts utilities serving 100,000 homes or more.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** every charge on the bill; dollars as paid; two states left out; 2026 preliminary.
- **T3:** the mean of nine monthly differences; NOAA's 1901 to 2000 average.
- **T4:** vehicles on the road, not sales; all twelve fuel types.
- **T6:** net summer capacity, all sectors; 2024 the newest year.
- **T7:** summed over a utility's states; preliminary; dollars as paid.
- **T8:** every status; a plan, not a promise.
- **T10:** all technologies; 2024 the newest year.
- **T11:** rain and melted snow; nine months.
- **T12:** surface and underground; 2001 the first year held.
