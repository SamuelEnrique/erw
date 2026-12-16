# Round Y49, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 21:50 UTC)

The batch is `batch49.md`: twelve posts. Nine come from Part AY's answers (`docs/state/c920/questions_ay.md`, `answers/q961` to `q980`). Every post is dated between 17 and 31 December 2026. Round Y48's readers called "this year" stale for spans that end before December, so every candidate names its span in its first sentence, the title.
- Five are about oil and its liquids (T1 the world's crude, T3 its price, T4 Canada's share, T8 gas liquids, T10 propane abroad).
- One is about America's reactors this December (T7).
- Three are about power from water and wind (T6 the Northwest, T11 Northern Ireland, T12 Switzerland).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch49.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- "about 4 million" and "4.8% less" from EIA's world total, and that Iraq, Saudi Arabia and Kuwait are the three largest falls (T1);
- "all 28 prices rose" (T3);
- "the most since 2022" from each year 2020 to 2025 (T6);
- "twice as much" for 2.2 times (T7);
- "three and a half times" for 3.5 (T10).

Rounding is half up throughout.

**Faults found before any reader, and mended in both routes (route 2 first where it counts the figure):**
- **A national row beside the regions.** BCRP's Peru table holds a national total (`bcrp_pe:total`) beside its 24 regions; a first count summed all 25 and doubled the country (q980, not sent).
- **The newest month held.** EIA's world oil statistics end in June 2026, so q964 is January to June, said in the post.
- **Refused as asked:** q970 (`eia_refinery_weekly` holds inputs, no gasoline made), q975 (New Zealand's table holds no source), q976 (Destatis holds July 2026 alone).
- **In part:** q961, q962 (a simple mean of monthly costs), q963, q964, q965 (states, not the offshore Gulf), q968 (rail between US regions only), q969 (January to September), q972 (industry and commerce only), q973, q977 (the three countries the table holds).

**The faults of rounds Y42 to Y48 were applied before writing:**
- **The span in the title:** every candidate (Y48).
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.
- **What replaced what:** T1 gives the falls and the largest rise; T12 gives hydro, nuclear and use beside the trade.
- **An extreme beside the typical:** T3 September beside the average; T7 the 19-year average beside both years.
- **A price named by who pays it:** T3 the first buyers at the wellhead.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q964.** Crude oil including lease condensate, not all liquids; the table holds no reason for the falls, and none is given.
- **q969.** First purchase prices at the wellhead; monthly averages.
- **q961.** Imports, not all the oil the US uses.
- **q974.** BPA's balancing authority, not only federal dams; net interchange.
- **q971.** EIA's estimates from the NRC's reports; refuelling and other outages together.
- **q966.** Field production, the table's own components.
- **q963.** Propane, by country of destination.
- **q979.** Generation in Northern Ireland, not use.
- **q978.** The monthly balance; net of imports and exports.

**Not sent:** q962 (fuel costs, a simple mean), q965 (Texas's gas, small news), q967 (ethanol, 3% more), q968 (rail, a third of 2014), q970, q975 and q976 (refused), q972 (industry and commerce, no change), q973 (Alberta's peak, 1.6%), q977 (three countries' solar), q980 (Peru).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y48 (investor, engineer, outsider), word for word, with `batch48.md` changed to `batch49.md`, in three draws of three (`runs/c920/y49_<persona>.txt`). Each reads only `batch49.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q964, the world's crude oil.
  - T3: q969, the price of crude oil.
  - T4: q961, Canada's share of US crude imports.
  - T6: q974, the Northwest's dams.
  - T7: q971, reactors switched off this December.
  - T8: q966, natural gas liquids.
  - T10: q963, propane abroad.
  - T11: q979, Northern Ireland's wind.
  - T12: q978, Switzerland's trade.
- **Positive controls**, word for word as in rounds Y8 to Y48: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y48).
- Every fault a reader names is checked against the tables before anything is kept.
