# Round Y48, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 21:40 UTC)

The batch is `batch48.md`: twelve posts. Nine come from Part AX's answers (`docs/state/c920/questions_ax.md`, `answers/q941` to `q960`). Each sets the year so far against the same span of 2025, the span each table holds. Every post is dated between 17 and 31 December 2026.
- Five are about Europe's power this year (T1 Norway, T4 Italy, T6 Denmark, T11 Spain, T12 France).
- One is about Finland's nuclear plants (T8).
- One is about Canada's largest grid (T3, Ontario).
- Two are about America: the autumn's cold (T7) and renewable fuel credits (T10).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch48.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- "a quarter more" for 25% (T3);
- "a fifth more" for 19% (T12);
- that wind made more than solar in Spain in the same months of 2025, for "passed" (T11);
- that renewable fuel (D6) holds the largest share of the credits (T10).

Rounding is half up throughout.

**Faults found before any reader, and mended in both routes (route 2 first where it counts the figure):**
- **The sign of an exchange.** RTE's `physical_exchanges` is negative when France sends power out. Both routes check it against the balance of consumption, production and pumping, which closes to within 0.15% (q944).
- **Each table's own span.** The newest month or day differs by table: France to 31 August, Finland to June, the Netherlands to July, Switzerland's Wednesdays to 24 June, Denmark to 12 October, Brazil, Ontario, Italy and Portugal to 21 October. Each comparison uses the same span of 2025, and each post names its span.
- **Mixed intervals.** Energy-Charts gives Italy's rows at 15 minutes and at one hour. Each row is weighted by its own interval (q947).
- **Two years of Wednesdays.** 2025 began on a Wednesday, so it holds 26 Wednesdays to June against 25 in 2026 (q959, not sent).
- **Refused as asked:** q958 (`smard_germany_monthly` holds no imports or exports).
- **In part:** q941 (September the newest month), q942 (population-weighted degree days for the lower 48, not the grids' weather cities), q944 (physical flows, not sales), q957 (July the newest month).

**The faults of rounds Y42 to Y47 were applied before writing:**
- **A ratio gives both amounts:** T1 (3.8 against 17.3 TWh), T3 (30.4 against 24.3 million MWh), T4, T6, T8, T10 and T12.
- **What replaced what:** T1 gives the hydro output beside the exports; T3 gives nuclear's share beside gas's; T11 gives wind beside solar.
- **A share named by its base:** T6 offshore wind over the electricity Denmark used; T3, T4, T8 and T11 over the country's output.
- **A measure a stranger may not know is explained in the post:** T7 says what a heating degree day counts; T10 names the credits (RINs) and the D6 kind.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q949.** Statistics Norway's gross consumption; exports and imports from the same balance.
- **q954.** The output of the plants on Ontario's grid, by IESO's fuel names; Eastern Standard Time days.
- **q947.** Public net generation; load and cross-border trading left out of the base.
- **q960.** Both size classes of offshore wind; gross consumption, DK1 and DK2 together.
- **q942.** CPC's population weighting; 65 F base.
- **q950.** Statistics Finland's monthly supply, January to June.
- **q956.** RINs generated, by D code; not gallons.
- **q946.** Red Eléctrica's national balance; generation is renewable and non-renewable together.
- **q944.** Net physical flows, not sales.

**Not sent:** q941 (September, the newest month, is three months old), q943 (2.4% more, small), q945 (0.9% less, small), q948 (68% against 71%; less water and wind), q951 (Brazil's solar, the system's own), q952 and q953 (peaks), q955 (0.9% less coal), q957 (one month), q958 (refused), q959 (Wednesdays only).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y47 (investor, engineer, outsider), word for word, with `batch47.md` changed to `batch48.md`, in three draws of three (`runs/c920/y48_<persona>.txt`). Each reads only `batch48.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q949, Norway's net exports.
  - T3: q954, Ontario's gas.
  - T4: q947, Italy's gas.
  - T6: q960, Denmark's offshore wind.
  - T7: q942, the autumn's heating degree days.
  - T8: q950, Finland's nuclear.
  - T10: q956, renewable fuel credits.
  - T11: q946, Spain's sun and wind.
  - T12: q944, France's net exports.
- **Positive controls**, word for word as in rounds Y8 to Y47: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y47).
- Every fault a reader names is checked against the tables before anything is kept.
