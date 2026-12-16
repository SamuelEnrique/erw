# Round Y32: nine readers on Part AH's candidates (chain 920, session 25001, 16 December 2026, about 11:53 UTC)

**Two are kept.**
- **T10 (q627, the hour California turns away the most solar) survives R0.** It is the first candidate to do so since round Y23 (Blue Mesa). All nine readers stopped and five would pass it on. Every named fault was checked, and none turns it. The word "throws away" is mended to "turns away", and the reason is added.
- **T3 (q629, Texas's connection agreements) is kept for the trade,** with its claim narrowed to the ranking. Every professional stopped in every draw, and four would pass it on. The fault they named, that leaving PJM out inflates the share, holds and reaches further than they said: 177 GW of signed agreements carry no year, in SPP, the Southeast and the West as well as PJM. "Nearly half of America's" is dropped. That ERCOT signed more than any other grid in 2025 holds under any year the undated agreements could carry.

**Setup.**
- The round was registered in `preregistered_y32.md` (11:48 UTC) before any reader answered. The batch is `batch32.md`.
- Every answer is kept word for word in `answers/y32_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y32.py`.
- The persona prompts are those of round Y31, with `batch31.md` changed to `batch32.md` (`runs/c920/y32_<persona>.txt`).
- The tally is `runs/c920/tally_y32.py`, and its output is `runs/c920/tally_y32.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q638 Liechtenstein's own electricity | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n Y Y | Y Y Y | 5 | none | 3 | dies |
| T3 | q629 Texas's connection agreements | Y Y Y | Y Y Y | n n n | 4 | every outsider | 0 | dies |
| T4 | q626 the Northwest's federal grid's exports | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q631 the British home's electricity | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q632 the UK's capacity on local networks | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T8 | q633 the UK's best renewable quarter | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q627 the hour California turns away the most solar | Y Y Y | Y Y Y | Y Y Y | 5 | none | 3 | **survives** |
| T11 | q624 Texas's industry | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q625 industry's electricity by 2050 | n n n | n n n | n n n | 0 | the outsider of draw 2 | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 R4 draws.
- The negative control passed 0 of 3: every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 3 of 3 R4 draws. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y32.py` (csv module only) and its output `runs/c920/faults_y32.out`; the precheck's output is `runs/c920/precheck_y32.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T10 | "Throws away" is loaded: most curtailment is economic (I d1, E d2) | True: of 2026's turned-away solar, 98.7% was CAISO's "economic" category (market dispatch of plants that bid to be turned down), 0.2% self-schedules cut, 1.1% operator instruction; 82.7% relieved local congestion, 17.3% system-wide oversupply | Mended: "turns away", and the reason is given ("mostly to relieve crowded local lines") |
| T10 | It never says why the power is turned away (O d1, O d2, O d3) | The reason is held (above) | Mended (above) |
| T10 | The clock: daylight saving or the hour's convention could make the shift (E d1, E d2, E d3) | The hours are Pacific clock hours, each dated by the hour it begins: the workbooks' hour ending was moved back one hour, and the daily reports' hour on the day the clocks change sits where the missing hour is. Taken apart, the shift holds under both clocks. In the standard-time months (January, February, November, December) the top hour was noon in 2019 and 2 pm in 2024, 2025 and 2026. In the daylight-time months (April to October) it was 11 am in 2019, 3 pm in 2024, 2 pm in 2025 and 3 pm in 2026 | Holds; the source line names the clock |
| T10 | It leads with the hour and buries the 49% growth (I d3) | A choice of emphasis; the 2026 total was already kept in round Y12 (`curtail26`) | The hour stays the finding; the total is its second line |
| T10 | Batteries charge at midday: is that why the peak moved? (E d1, E d3) | Not testable from the table. In 2026, 84% to 99% of each month's curtailed energy (wind and solar together) came in hours when the batteries were charging on balance | Noted for Samuel; not claimed |
| T3 | Leaving PJM out inflates the share (I d1, I d2, I d3, E d1, E d2, E d3) | True, and wider than named: 177.3 GW of the US's 499.3 GW signed carry no year: PJM 41.8 GW (5% dated), SPP 34.2 GW (none dated), the Southeast 37.8 GW (almost none), the West 50.3 GW. ERCOT's 2025 is 48.7% of the dated US total, and 18.9% if every undated megawatt were of 2025. No other grid's 2025 can reach ERCOT's 54.6 GW, even with all its undated megawatts counted as 2025 (the West at most 50.8 GW, MISO 29.0, CAISO 35.9, PJM 41.8) | The share is dropped; the ranking is kept |
| T3 | The headline says power plants, but batteries are counted (I d1, I d2, E d2, I d3) | True: of ERCOT's signed megawatts (all years), 27.5 GW are batteries alone and 37.3 GW pair solar or wind with batteries; the table does not split 2025 by fuel | Mended: "plants and batteries" |
| T3 | An agreement is not a plant (E d1, I d3, E d3) | Said in the post | Kept as said |
| T3 | ERCOT's agreements are lighter and cheaper to sign than elsewhere (E d2, E d3) | Not in the table | Noted; not claimed either way |
| T4 | "Since 2020" says little when the table starts in 2020; one month is thin (E d1, E d3, I d1, I d2, I d3, E d2) | True: the first September held is 2020; the post said the year to date was up | Dead (no stop) |
| T6 | A meter is not a home; rooftop solar nets metered use; 2022's price shock and weather are mixed in (I d1, E d1, E d2, E d3) | True of the measure (DESNZ's meters); rooftop solar and weather correction are not in the table; the low was 2022 (3,238 kWh) | Dead (no stop) |
| T7 | Nameplate solar against transmission plant overstates the shift (E d1, E d2) | Said in the post ("installed capacity, not output") | Dead (no outsider, no pass-on) |
| T8 | A record by 1% in a windy quarter, nine months old (I d1, I d2, I d3, E d1, E d2, E d3) | True: 44.05 TWh against 43.48 the quarter before, +1.3%; April to June 2026 is the newest quarter held | Dead |
| T11 | The total includes petrochemical feedstocks (I d1, E d1, E d2, I d3, E d3) | Not checkable from the table: its header does not say whether SEDS's industrial total includes non-fuel use | Dead (no stop) |
| T12 | 18% in 25 years is under 1% a year; long forecasts miss (I d1, I d2, I d3, E d2, E d3) | True: 0.66% a year compounded (3,613 to 4,263 trillion Btu) | Dead |

## What is kept

- **T10, q627, for every reader:**
  - The sentence: California now turns away the most solar power between 2 and 3 in the afternoon, not at noon as in 2019, mostly to relieve crowded local lines.
  - The number: 2 to 3 pm, the hour with 12% of 2026's turned-away solar (24% between 2 and 4 pm); 5.1 TWh in all from January to November, 49% more than in those months of 2025.
  - Why now: the year's curtailment is a record, and more batteries charge at midday.
  - Source: California ISO, Production and curtailments data (to 2025) and Daily Renewable Report (2026). Pacific clock hours, each named by the hour it begins.
- **T3, q629, for the trade:**
  - The sentence: Texas's grid signed connection agreements for more new plants and batteries in 2025 than any other American grid, nearly twice its 2024.
  - The number: 54.6 GW in 2025, against 29.0 GW in 2024. California's grid is next among the agreements with a year, with 31.0 GW. No other grid can reach 54.6 GW even if all its undated agreements were of 2025.
  - Source: Berkeley Lab and GridTracker, Queued Up (2026 edition, through 2025).

**Dead:** T1, T4, T6, T7, T8, T11 and T12.

## For Samuel's eye

- **T10 is the first R0 survivor since round Y23.** The nine readers' reasons differ:
  - the outsiders asked why power is turned away, which the mended post now answers;
  - the investors read it as support for storage in California;
  - the engineers asked why the peak moved later despite the batteries.

  The table cannot answer that last question. It overlaps round Y12's `curtail26` (the year's total): the hour is new, the total is not.
- **T3's batch text overstated the share.** "Nearly half" relied on the agreements that carry a year, and 36% of the US's signed megawatts carry none, not PJM's alone. The batch named PJM only. The readers caught PJM; the check found the rest. The kept claim is only the ranking, which holds under any year the undated agreements could carry.
- **Three stills are proposed for T10** and two for T3. They render when chain 900's landing worktree is gone and drive C has 3 GB free.
