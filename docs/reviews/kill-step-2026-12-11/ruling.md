# The kill step: why it killed your two best posts, and a change that passes both and still kills the seven of 10 December

For Samuel's ruling. Chain 865, window 2, sessions 16600 to 16603, 11 December 2026. **Proposed, not applied:** `docs/methods/research_editor.md` is unchanged.

## The answer on one screen

**Why it killed them.** Three causes, each visible in chain 850's own answers and confirmed by 18 new readers:

1. **The professionals were asked "would you stop", and they answered "is this new to me".** Both called the queue figure and the Thanksgiving peak known ("I know that figure already"; "nothing new to anyone who has forecast holiday load"). Your posts worked with a broad audience. Being new to the trade was never their job, and the step made it a condition.
2. **One "no" from any of three audiences killed.** A post had to be new to an investor, new to an engineer and plain to the outsider (a school nurse in the readers' prompts) in one sentence. Chain 850's note already calls that "rarer than what a post needs".
3. **The day was taken away.** Thanksgiving was read on 10 December; the engineer said "two weeks late". Given its own day (26 November), the engineer stopped and would pass it on in 6 draws of 6. The investor still never stopped (0 of 6: "holiday trivia").

**The proposed step (R4).** For each post, read on the day it would go out, three readers as now (investor, engineer, outsider), three times (nine fresh readers):

- **The outsider decides.** The outsider must stop, and all three readers must say correctly what it means, in at least two of the three draws.
- **The professionals guard the meaning and the facts, not the novelty.** Their "known already" never kills. If both stop, the post is labelled "trade too".
- **Every reader names what is wrong or misleading.** The editor checks each fault against the source. A true fault is mended and the mended words go through the step again. Ruling 2 below asks whether a fault in a joke hook should kill.

**What it does, measured twice** (two rounds, the same fourteen posts reshuffled, 18 readers in all; R4 was found on round 1 and registered before round 2 was asked):

| | Round 1 (draws passed of 3) | Round 2 | The step as written (R0), both rounds |
|---|---|---|---|
| Thanksgiving (control) | 3 | 3 | 0 and 0 |
| Queue and divorce (control) | 3 | 3 | 0 and 0 |
| The seven of 10 December: PJM prices, coal, Dominion, batteries, Campbell, gasoline | 0 each | 0 each | 0 |
| The seven: Christmas the quietest day | 1 (dies) | 1 (dies) | 0 |
| Diesel against gasoline (chain 850's survivor) | 2 | 2 | 2 and 2 |

**Among the seven, the margin was thin on one post.** Christmas (the post of 10 December) passed one draw in each of rounds 1 and 2, because one outsider in three stopped for it. One more stop in a round would carry it. Christmas also carries a fault that 8 of the 12 professional answers named (the day is set against weekdays, not against Sundays). With the fault rule it goes back for mending either way.

**Three more rounds, with the December films beside them** (rounds 3 to 5, 27 more readers, registered the same way; `posts-2026-12-11-films.md`):

| R4, draws passed | Round 3 | Round 4 | Round 5 | All five rounds |
|---|---|---|---|---|
| Thanksgiving (control) | 3 | 3 | 3 | 15 of 15 |
| Queue and divorce (control) | **0** | 2 | 2 | 10 of 15 |
| Gasoline, of the seven | 0 | 0 | 0 | 0 of 15 |
| Batteries, of the seven | 0 | 0 | 0 | 0 of 15 |

**The queue's margin is thin as well.** In round 3 the outsider stopped for the divorce line in two draws of three and, in all three, could not say what "capacity that asked to connect to the grid" means. Round 3 failed its own validity test for that reason; rounds 4 and 5 passed it. R4 carries your queue post in most rounds, not all: mending "capacity" into plain words (ruling 2) would likely help more than any rule.

**What R4 lets through that the old step did not.** Two of chain 850's candidates that stopped nobody there passed all six draws here: "Texas pays more a month than California though its power costs half as much" and "household power prices have risen seven years in a row". The second carries a fault that 12 of 12 professional answers named (the prices are not adjusted for inflation; the table is in dollars of the day, so that fault is true). Under R4 it goes back for mending; it does not go out as written. R4 is a gate for plain, stopping posts, not a forecast of reach.

## Your rulings

1. **Adopt R4 in place of the kill step?** Yes or no. Default if you say nothing in 24 hours: no change. The step stays as written and this page stays a proposal.
2. **A true fault in the hook: kill, or mend?** All 18 readers faulted the divorce line: most the figure as stale, some the comparison as unfair. The ERW's own queue card refused that figure: the CDC publishes crude rates (2.4 divorces and 6.1 marriages per 1,000 people, provisional 2023), not the share of marriages that end in divorce (`docs/methods/automated_analysis_findings.md`, Finding 3). My default: mend, then test again. The words chain 850 used for your post may not be the words you posted; if they are not, send the posted words and they go through R4 as they stand.
3. **Diesel's "for thirty years it was usually about 20 cents".** 12 of 12 professional answers named it. The median of every week from 1994 to 2025 is 20.3 cents (two routes agree), but that median blends three periods: about 0 cents in 1994 to 2004 (diesel was often the cheaper fuel), 27 cents in 2005 to 2021, and 60 cents in 2022 to 2025 (`diesel_gap_stats.py`). The figure is true and the word "usually" misleads. My default: say "before 2022 it was rarely more than 40 cents" or drop the clause, and test the new words before the post. Chain 850's first cut of the film (`diesel_gap_x.mp4`) carries the same words as a label ("Usual gap before 2026: 20 cents"); its second cut (`diesel_gap_b_x.mp4`), the one checked again today, does not. **Done on the films (rounds 3 and 4):** the clause was cut and the gap set against a year ago and the old high. Both professionals then stopped and would pass it on in 6 of 6 draws, the outsider in none: under R4 diesel does not go forward (`posts-2026-12-11-films.md`). The "2" in the table above is the old words, rounds 1 and 2.

## How this was tested

- Registered before any reader answered: `preregistered.md` (the batch, the prompts, four rules R0 to R3, and the success test), committed on `wip/c865` before the first reader started. No registered rule succeeded: the queue control died under all four. R4 was found on round 1's answers, so it was registered with a stricter test (`preregistered.md`, "Round 2") before round 2 was asked.
- The batch (`batch1.md`; `batch2.md` reshuffled): the seven in the caption you were offered on 10 December (hook, payoff, warm line), with a one-line video from each film's title; the two controls in chain 850's words; diesel in its tested words; four of chain 850's candidates that stopped nobody, as fillers. Each post carries its day.
- The readers: chain 850's personas word for word except the day, plus two questions (would you pass it on within a week, to whom; what is wrong or misleading). Each reader is a fresh subagent that read only the batch file. No model API was called.
- Scoring: `score.py` reads the answer files; a "means" line that begins "cannot say" or holds "can't tell" counts as not understood (each case is printed in each round's `score.txt`). Every answer is in `round1/` to `round5/`; rounds 3 to 5 carry the films and four posts of known fate, registered in `preregistered.md` before each was asked.

## What this does not show

- The readers are subagents, not your audience. Rounds 1 and 2 agree on every control and every one of the seven (one filler moved by one draw), but over five rounds the queue control went 3, 3, 0, 2, 2: their "yes" proves little, and a single round's verdict on one post can turn.
- Two controls are a small base. The other two posts that worked (NVIDIA against energy, Black Friday at the pump) were left out because their posted words are not in the repository. Send them and they go through the same nine readers.
- R4 does not judge whether a finding is worth the ERW's name. The six points of the standard still do that; this changes only the last step.
