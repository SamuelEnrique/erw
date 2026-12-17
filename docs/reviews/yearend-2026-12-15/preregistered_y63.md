# Round Y63, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 03:18 UTC)

The batch is `batch63.md`, twelve posts. Nine come from Part BM's answers (`docs/state/c920/questions_bm.md`, `answers/q1241` to `q1260`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- One is about building in America (T1 power construction and data centres).
- One is about money and trade (T12 the price of America's LNG).
- Seven are abroad (T3 Britain's LNG, T4 the EU's gas, T6 Malaysia's homes, T7 Germany's lignite, T8 Swiss nuclear, T10 the UK's solar, T11 Northern Ireland's links).
- **Positive controls**, word for word as in rounds Y8 to Y62: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y28** (rounds Y61 and Y62 applied them from `preregistered_y60.md` without restating them; they are restated here).
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing.
- Every fault a reader names is checked against the tables before anything is kept.

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch63.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "more than doubled" (T1), the ratio of state and local power's two months;
- "Gas by pipeline" (T3), all imports less LNG, both years;
- "the largest fall of 24 EU countries", "Finland fell most in percent", "22 of the 24" (T4), from every country with all nine months of both years;
- "DOSM splits local use into those two only" (T6): commercial and domestic add to local use in both spans;
- "the least of the eleven years", "The most was 100.2 million, in 2017", "May and June 2026 the same figure" (T7), from every year's January to July;
- "nearly doubled", "all generation fell 12%" (T10), the ratios;
- "19% more" (T12), the ratio of the two months' volumes, and the eight terminals priced.

Rounding is half up throughout.

**Both routes were written before any post** (272 figures, 0 differ; route 2 written and committed first).

**Faults found before any reader:**
- **One first choice repeats a kept finding and was not sent:** the hour California turns away the most solar and wind (q1242: 3 to 4 p.m., January to October 2026) repeats Y13 (q627, kept for every reader).
- **Refused by name:** q1245 (New Zealand's monthly table holds no fuels) and q1258 (Peru's table holds departments, not sources).
- **Answered in part:** q1251 (no crude streams in October 2026; September stands in), q1253 (EIA-411's forecasts are of November 2016) and q1260 (2026 held to July; T7 says so).
- **T1 is near q39** (data centre construction +42%, dead as stale, read 24 October) **and q115** (private power construction, dead: "the trade knows"). T1 is August 2026, the newest month, against August 2019, power and data centres side by side, in dollars as spent; seven years of prices rising are in it, and the post says the dollars are not adjusted.
- **T3 is near q1097** (Britain's own gas fields, round Y55). T3 is what came by ship; the second quarter of 2019 was a quarter of heavy LNG arrivals, and the post gives pipeline gas and use beside it so the fall is not read alone.
- **T4 compares 2026 with 2021**, the year before the war in Ukraine; the post gives no cause, and the table holds none.
- **T6 is near q550** (Malaysia's growth with its data centres) **and q1120** (Malaysia's industry, refused). DOSM's "commercial" is every user that is not a home; the post says DOSM counts them together.
- **T7 is near q1036** (the EU country burning the most more coal, few stops). T7 is one country's mining over eleven years; Eurostat's repeated figure for May and June is named.
- **T8 gives no cause:** the table holds the fleet, not each plant, so no post says which plant made less or why.
- **T10 is near q633 and q1096** (the UK's renewables; its offshore wind). T10 is solar's share; the post says all generation fell, so the share is not read as growth alone.
- **T11 is near q566 and q979** (Northern Ireland's wind). T11 is the links; imports and exports both rose, and the post gives the net.
- **T12 compares one September with the next;** the post gives volume beside price.

**Round Y62's lessons, applied before writing:**
- **A figure that rests on a few items names them:** T4 names its three largest falls; T1 names its parts.
- **A register's names must hold still across years:** C30's lines, Eurostat's geo codes, DESNZ's lines and SFOE's columns are the same both years.
- **Readers fill in causes; give none the table lacks:** no post gives a cause.
- **A season against another season is not growth:** every comparison is the same months, or the same quarter, of two years.
- **A share needs what moved the total:** T3, T8 and T10 give the totals beside their shares.

**The faults of rounds Y42 to Y61 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **A fall is named as a fall:** T3 "less", T4 "less", T7 "less", T8 "less", T10 "fell".
- **No note to the record in a post:** no post says "the ERW's copy".
- **Readers call 2024 figures stale:** every candidate's newest figure is of 2026.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** not seasonally adjusted; dollars as spent; August 2026 preliminary.
- **T3:** April to June 2026 provisional; the table gives no origin of the LNG.
- **T4:** the countries with all nine months of both years; inland consumption observed.
- **T6:** DOSM's two sectors.
- **T7:** 2026 held to July; May and June the same figure.
- **T8:** 2026's months provisional; the fleet, not each plant.
- **T10:** DESNZ's estimate where no meter reading exists.
- **T11:** the table does not split the links.
- **T12:** volume-weighted over the eight terminals with a price; dollars as paid.
