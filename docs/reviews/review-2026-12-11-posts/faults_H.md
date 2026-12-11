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
