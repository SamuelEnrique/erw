# Faults the readers named in round H, each checked against the source (chain 880)

Every "wrong" line is in `roundHA/score.txt` and `roundHB/score.txt`. Here, for each candidate that passed at least two R4 draws, every distinct fault, how many of the nine readers named it, the editor's verdict, and what was done. "True" means the source shows the fault, or the words leave out something a reader needs to read the number right.

| Candidate | Fault named (readers of 9) | Verdict | Done |
|---|---|---|---|
| A1, the bill map | Which two states lack a full year, and why (6) | True: Colorado and New Mexico lack some 2026 rows (answer to Q38) | Named in the post |
| A1 | A bill moves with use and weather, not only the price (6) | True, and the measure's point; the words did not say it | The post now says "the price and how much homes used, together" |
| A1 | Not adjusted for inflation (2) | Already said | None |
| A2, gasoline's fall | Set beside 2008 and 2020 it reads as a crash; it unwound a spike (4) | True: the price climbed to $4.478 on 21 September (weekly rows, grep) | The run-up is now in the post |
| A2 | The cause is not said (2) | Not a fault in what is said; the ERW holds no cause | None |
| A4, Easter | It is weather (a mild spring Sunday), not the holiday (4) | True as framing: the answer to Q3 says so | The post now says why |
| A4 | "23rd from the bottom" is hard to read (2 outsiders) | True as words | Now "22 days of the year used less" |
| A6, the lights | Older bulbs use more; many homes run several strings (3 outsiders) | True: the 7 watts is an LED string | The post now says old-style bulbs use more; no figure, the ERW cannot source one |
| A8, electric car | A long holiday drive is charged on the road, which costs more (8) | True: the figure is a home charge | Now "on a charge from home", and "charging on the road costs more" |
| A8 | A hybrid would narrow the gap; the car chosen tilts it (2) | Partly true: one model of each is a choice | The gasoline car's 30 miles a gallon is now said |
| A9, the price map | Not adjusted for inflation; no cause given (2) | Already said; no cause is claimed | None: unchanged |
| B3, wholesale and household | A southern hub set against the whole state (5) | True | Both of California's main hubs pooled: $33.60 to $28.20 a megawatt-hour, January to September, -16.1% (`runs/c880/check/hubs_ca.awk`; the southern hub alone agrees with the answering subagent's route, 30.93 to 26.55) |
| B3 | It implies the household price should follow the market (6) | True as framing | The post now says the household price also pays for wires and grid and follows slowly |
| B4, New Year's Eve | Midnight Eastern is 9 pm in the West (3 engineers) | True | Now "when midnight strikes on the East Coast" |
| B5, eighth year of rising prices | A nominal streak through years of inflation (9) | True, and not mendable from the ERW: it holds no price index | Does not go forward |

Controls, for the record: the queue's divorce line was named by every reader of both batches (as in every round since chain 865); the Thanksgiving post's "ovens" as a cause by about half. Neither is mended: they are the owner's posts as posted, kept as controls.

## Rounds M and V (chain 880)

Round M (`roundM/score.txt`) was not valid (the queue control passed no draw). Round V (`roundV/score.txt`), read with two negative controls, is **valid but for the queue**, as registered beforehand: Thanksgiving passed 3 draws, the batteries and the eleven weeks of gasoline (two of 10 December's seven) passed 0 each, and the queue again passed 0 (the outsider could not say what "capacity that asked to connect to the grid" means, in every draw).

| Candidate | R4 draws, round M | R4 draws, round V | Faults named in round V (readers of 9) | Verdict |
|---|---|---|---|---|
| Christmas lights | 3 | 3 | none | Survives, with the queue caveat |
| Gasoline fell 15.6% in four weeks | 3 | 3 | Episodes counted how? (2); set beside 2008 and 2020 it hints at a crash (2); data ends 30 November (1) | Not true: the answer to Q29 counts runs of consecutive weeks, and the same five earlier spells stand at any line from -15% to -16%; the run-up to $4.478 is in the post. On the day, the newest week is added. Survives, with the caveat |
| The price map | 3 | 3 | No Ohio (3, the outsider persona lives there); a price averaged from revenue (1) | Not true: the post says "the average price for each unit of electricity used", and Ohio is on the map (+11.6%). Survives, with the caveat |
| Easter, not Christmas | 3 | 2 | Easter stands for any mild spring Sunday (2) | Already said ("a spring Sunday, when few homes need heat or air conditioning"). Survives, with the caveat |

## Rounds W and X (chain 880)

Round W (`roundW/score.txt`) read the four survivors with their video lines rewritten to say what the films show. Round X (`roundX/score.txt`) read the gasoline post as mended after W. Both are valid but for the queue:
- Thanksgiving passed 3 draws in each.
- The negative controls passed 0 and 0 in W, and 0 and 1 in X.
- The queue passed 0 in each, again because the outsider could not say what "capacity" means.

| Candidate | R4 draws, W | R4 draws, X | Faults named, checked | Verdict |
|---|---|---|---|---|
| Christmas lights (video line as built) | 3 | 3 | none | Survives |
| Easter (video line as built) | 2 | 3 | Any mild spring Sunday would do (2); rooftop panels given without a figure (1) | Already worded as a spring Sunday; the panels are offered as a part, not a figure. Survives |
| The price map (video line as built) | 3 | 3 | Nominal (3), no Ohio (2), Connecticut's cause (2) | The post says nominal; Ohio is on the map; no cause is claimed. Survives |
| Gasoline's fall | 3 | 3 (mended) | In W: the post said 2014, the film 2015 (1, true: the spell's weeks end 29 Dec 2014, 5 and 12 Jan 2015, now "the winter of 2014 to 2015" and "2014-15"); no price after 30 Nov (1, true, $3.464 on 7 Dec added). In X: the window was picked to be steepest (2) | 30 November is the steepest four weeks of the autumn (-15.6%; 23 Nov -14.7%, 7 Dec -13.3%), and each earlier spell is likewise measured at its steepest week, so the comparison is like for like. Not a fault. Survives |
