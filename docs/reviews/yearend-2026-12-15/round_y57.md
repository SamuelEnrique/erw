# Round Y57: nine readers on Part BG's candidates (chain 920, session 25001, 17 December 2026, about 01:30 UTC)

**No candidate survives R0. Two meet the trade rule and are kept for the trade, each after its fault was checked and mended.**
- **T4 (Texas's batteries buying and selling a day ahead):**
  - Every investor stopped, and two engineers did.
  - Two investors passed it on: to a storage deal team, and to a storage asset manager.
  - Every professional who wrote a fault named the same one: the 72 per 100 reads as the batteries' efficiency. They were right, and the real-time figures set beside it make it the finding (below).
- **T3 (Texas's batteries' hour of most charging):**
  - Every engineer stopped, and two investors did.
  - Three passed it on: an investor to a storage deal team, and two engineers to colleagues who follow ERCOT.
  - Four called "net charging in most hours" a non-finding, and they were right.

**Setup.**
- The round was registered in `preregistered_y57.md` before any reader answered. The batch is `batch57.md`.
- Every answer is kept word for word in `answers/y57_d<draw>_<persona>.md` (`runs/c920/save_y57.py`). The tally is `runs/c920/tally_y57.py` (`runs/c920/tally_y57.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1131 power plant cooling | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n Y | Y Y Y | 6 | none | 3 | dies |
| T3 | q1124 Texas's batteries' hour of most charging | n Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T4 | q1125 Texas's batteries a day ahead | Y Y Y | Y Y n | n n n | 2 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y Y n | n n n | Y Y Y | 2 | every investor; the engineers of draws 2 and 3 | 0 | dies |
| T6 | q1140 Norway's net sales | n Y n | Y n Y | n n n | 0 | none | 0 | dies |
| T7 | q1139 Sweden's wind against its nuclear | n n n | Y n Y | n n n | 0 | none | 0 | dies |
| T8 | q1135 wood pellet mills | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | none | 3 | dies |
| T10 | q1130 uranium recovery plants | n Y Y | Y Y n | n n n | 0 | the outsiders of draws 1 and 3 | 0 | dies |
| T11 | q1127 first reactor licence renewals | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1121 Texas's grid notices by month | Y n Y | n n Y | n Y n | 1 | none | 1 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y57a.out`, and the figures added for the mends are in both routes (657 figures, 0 differ).

### T4: "72 per 100 reads as round-trip efficiency; most charging is likely bought in real time" (five professionals)

Right, and the real-time disclosure for the same days shows how far. From 1 February to 27 August 2026 the batteries drew 6.11 TWh to charge in real time and gave back 4.97 TWh. In those days they had agreed a day ahead to buy 1.22 TWh, 20% of what they drew, and to sell 1.73 TWh, 35% of what they gave back.
- Day-ahead awards cover a fifth of the batteries' charging and a third of their discharging. The rest is in real time.
- The kept form leads with that.
- The 72 per 100 is not given at all, so it cannot be taken for efficiency.

### T4: "an odd December-to-September window" (one engineer)

The span was the one the day-ahead disclosure holds. The kept form uses 1 February to 27 August, the days both disclosures hold.

### T3: "charging in most hours is what storage does, not a finding" (four professionals)

Right. The kept form drops the count of hours.

### T3: "the net hides charging and discharging in the same hour" (implied by two)

Not so in the record hours. In the hour from 9 am on 16 August the resources reporting drew 10,138 MWh, and those giving back gave 3 MWh. In the hour from 7 pm on 23 August they gave 11,594 MWh and drew 13 MWh. In those hours the net is the gross. The kept form gives the fleet's most net charging in one hour of each month, which rose from 6.1 GW in February to 10.1 GW in August.

### T3: "two months old" (one engineer)

The disclosure is published 60 days late. The kept form names its span.

### T7: "26.9 TWh looks low for Sweden's nuclear; the 96% reflects outages" (two engineers)

Right. Sweden's nuclear plants made 26.9 TWh from January to August 2026, the least of any year since 2000 (2025: 30.1, 2019: 43.2). Wind's record is real, but "96% of nuclear" is as much nuclear's low year as wind's high one. Not kept, though a post leading with nuclear's low year would be a new candidate.

### T6: "17.3 TWh appears twice, and 'the most since 1993' is ambiguous" (every investor, two engineers)

Right in words. 2025's net sales and 2026's exports are both 17.3 TWh, and "the most" belonged to 2025. Not kept (one investor and two engineers stopped, none passed it on).

### T10: "'holding 18.3 million pounds' reads as a stockpile; capacity is not production" (every professional who stopped)

Right. It is capacity a year at operating plants, and the table holds no production. Not kept (no pass-on).

### T11: "the fall since 2010 says the fleet had renewed, not that interest fell; the 80-year renewals are where the action is" (four)

Right as framing. The table holds first renewals only, and the fleet's count is in another table. Not kept (no stops).

### T12: "news releases mixed with six months of control-room messages" (every professional who wrote a fault)

Right. Of 2026's 10 days, 6 come from the control room's messages, which ERCOT serves for the last six months only; every earlier year comes from news releases alone. Not kept.

### T1 and T8: "systems, not MW" and "facilities reporting, not mills in existence"

Both are right as limits; the posts said so. Not kept (T1: engineers only, no pass-on; T8: no stops).

## What is kept

**Y50 (q1124), for the trade.** In the hour from 9 am on Sunday 16 August 2026, Texas's grid batteries drew 10.1 GW from the grid, the most of any hour from 1 February to 27 August. Their most net charging in one hour rose from 6.1 GW in February to 10.1 GW in August. In their biggest evening hour, from 7 pm on Sunday 23 August, they gave 11.6 GW back.

**Y51 (q1125), for the trade.** From 1 February to 27 August 2026, Texas's grid batteries drew 6.11 TWh to charge and gave back 4.97 TWh. A day ahead they had agreed to buy only 1.22 TWh of what they drew (20%) and to sell 1.73 TWh of what they gave back (35%): most of their trade was in real time.

The full entries, their charts and source lines are in `docs/state/c920/candidates.md`, "Round Y57". Their stills and films wait for the render gate.

## Lessons for the next round

- **A ratio that looks like a known ratio gets read as it.** A buy-to-sell ratio of batteries is taken for their efficiency: give the two amounts against a whole that cannot be confused.
- **What a thing always does is not a finding.** Batteries charging in more hours than they discharge is their nature.
- **A record share against a falling partner:** check the partner's own record before calling the share a rise.
- **One figure for two things:** when two figures of a post round to the same number, name each in full or drop one.
- **A count of notices from two kinds of source:** compare years only within one source.
