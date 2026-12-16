# Round Y28: nine readers on Part AD's candidates (chain 920, session 25001, 16 December 2026, about 10:10 UTC)

**Nothing is kept from this round.**

**One figure of the batch was wrong, and a reader's fault led to it.** T12 said EPA's list has 18.1 GW of coal set to close by 2030, 11% of 159 GW. The check of the readers' faults found a third sheet in EPA's file that q544 had not counted: units EPA dropped from its model as "Retired/Planned Retirement by 06/2028". It holds 9.5 GW of coal planned to close from 2026 to 2028. q544 was corrected in both routes (route 2 first): 23.9 GW planned to close from 2026 to 2030, 14% of the 165 GW still running into 2026 (171 figures, 0 differ; the reprints exit 0). The first answer had also counted 3.7 GW that closed in 2024 and 2025.

**No candidate survives R0.** In draw 1 the outsider stopped for no candidate.

**T12 met the rule for the trade but is not kept.** Every investor and every engineer stopped in every draw, and three readers pass it on. They stopped for a number that was wrong. The fault two investors and an engineer named is also true: EIA's monthly generator survey (eia860m_operating_generators, October 2026) lists 30.6 GW of coal-fired nameplate capacity, 16.8% of the coal operating, with a planned retirement date by 2030. That is more than EPA's list gives, even corrected. A post on coal closures would need its own question and its own round.

**Setup.**
- The round was registered in `preregistered_y28.md` before any reader answered. The batch is `batch28.md`.
- Every answer is kept word for word in `answers/y28_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y28.py`.
- The persona prompts are those of round Y27, with `batch27.md` changed to `batch28.md` (`runs/c920/y28_<persona>.txt`).
- The tally is `runs/c920/tally_y28.py`, and its output is `runs/c920/tally_y28.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q557 crude exports | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | Y Y Y | Y Y Y | 6 | none | 3 | survives |
| T3 | q543 power plants' gas in January | Y n Y | Y n n | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T4 | q553 ERCOT's queue by kind | Y Y Y | n n Y | n n n | 3 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q551 battery hours | n n n | Y n Y | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T7 | q541 Pennsylvania's gas | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T8 | q559 federal oil | n Y n | Y n Y | n n n | 2 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies (E) |
| T10 | q548 Canada's gasoline | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q547 Italy's sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q544 EPA's coal list | Y Y Y | Y Y Y | n n n | 3 | none | 0 | dies (O); its figure was wrong |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws, and survives R0 as well (all three readers of draw 1 stopped), as it did in rounds Y6, Y13 and Y21.
- The negative control passed 0 of 3: the outsider stopped in every draw, but every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 3 of 3 R4 draws: no outsider wrote "cannot say" this time, though two named "capacity" as a word that lost them. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y28.py` (csv module only) and its output `runs/c920/faults_y28.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T12 | EPA's model list is not utilities' plans; plans retire more (I d1, I d2, E d2) | True. EIA-860M (October 2026): 30.6 GW of 182.2 GW of operating coal-fired nameplate (16.8%) has a planned retirement date by 2030. The check also found q544's own error: EPA's dropped_capacity sheet holds 9.5 GW of coal planned to close 2026 to 2028, not counted | q544 corrected in both routes (23.9 GW, 14% of 165 GW); dead |
| T12 | "No closing date" does not mean the plant will keep running (I d1, I d3, E d1, E d2, E d3) | True of any list of dates; of the 154.0 GW active on EPA's list, 138.0 GW has no retirement year and 3.0 GW has one after 2030 | Dead |
| T1 | Crude only: counting products, the US exports more petroleum than it imports (I d1, I d3, E d1, E d3) | True. 2026's weeks: crude and products together, 11,752 thousand barrels a day out against 7,704 in | Dead |
| T1 | 2016 is a low base: the export ban ended in December 2015 (E d2) | The table holds no policy; 2014 is lower still (0.2 million) | Dead |
| T3 | A national average hides the regions (I d1, I d3, E d1) | True. January 2026: Maryland $40.57, Nebraska $33.36, New Jersey $22.79, against $10.15 for the US | Dead |
| T4 | "Lead the line" reads as first in order, not largest in size (I d1, I d2, I d3) | True of the words; the figures are right | Dead (the engineers did not stop) |
| T6 | "Hold three hours of power" mixes power and energy (I d1, I d2, I d3, E d1, E d2, E d3) | True of the words: hours at full power from the nameplate energy | Dead |
| T7 | Texas's LNG and pipeline exports to Mexico are not flows to other states (I d1, I d2, I d3, E d1, E d2, E d3) | True by design: the series is interstate only, as the post says | Dead |
| T8 | The rise is almost all New Mexico (I d2, I d3, E d2, E d3) | True. Of the onshore rise from 2015 to 2025, New Mexico gave 417 million barrels, 95% | Dead (the investors did not stop) |
| T10 | Population grew, so use per person fell (I d1, I d3, E d3) | Not checked: no reader stopped | Dead |
| T11 | "Almost twice", but 18% and 9% read as exactly twice (I d2) | The shares are 17.6% and 9.4%: 1.9 times. The rounded figures hide it | Dead |

## What is kept

Nothing. **Dead:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **A finding that passed the panel was wrong, and only the fault check found it.** T12's figure came from two of the three sheets of EPA's file that hold coal closures. The route 2 recount had agreed with route 1 at the first run because both read the same two sheets: two routes catch a slip in counting, not a slip in what is counted. Since this round, an answer that reads one sheet or part of a file says which parts it left out and why.
- **No candidate stopped the outsider.** Two outsiders read T3 and T12 rightly but asked what they do to their own bills; "per million Btu", "GW" and "ERCOT's queue" lost them.
