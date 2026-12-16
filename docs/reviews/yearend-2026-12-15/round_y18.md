# Round Y18: nine readers on Part T's candidates (chain 920, session 25001, 16 December 2026, about 04:30 UTC)

**Setup.**
- The round was registered in `preregistered_y18.md` before any reader answered. The batch is `batch18.md`.
- Every answer is kept word for word in `answers/y18_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y18.py`.
- The persona prompts are those of round Y17 with `batch17.md` changed to `batch18.md` (`runs/c920/y18_<persona>.txt`).
- The tally is `runs/c920/tally_y18.py` and its output `runs/c920/tally_y18.out`.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q356 Ireland's data centres | Y Y Y | Y Y Y | Y Y Y | 3 | none | **3** | **survives** |
| T2 | control: Thanksgiving | n n n | Y Y Y | Y Y Y | 4 | none | 3 | dies |
| T3 | q352 rigs against crude pumped | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q343 earthquakes, Oklahoma and Texas | Y Y Y | Y Y Y | Y Y Y | 2 | none | **3** | **survives** |
| T5 | negative control: eleven weeks | n Y Y | Y Y Y | Y Y Y | 0 | I every draw; E every draw; O d1, O d2 | 0 | dies |
| T6 | q345 CO2 at Mauna Loa | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q346 homes heating with wood | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T8 | q341 Hoover Dam and Lake Mead | n Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T9 | control: the queue | n n Y | n n n | Y n Y | 0 | O every draw | 0 | dies |
| T10 | q359 gasoline sold per resident | n n n | Y Y Y | Y Y Y | 1 | none | 3 | dies (I) |
| T11 | q353 working coal mines | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q348 homes on prices that change with the time | Y Y Y | Y Y Y | Y Y Y | **5** | none | **3** | **survives** |

**T1, T4 and T12 survive R0**, the fourteenth to sixteenth candidates of this chain to do so, and all three pass R4 in every draw: all nine readers stopped for each, as for both survivors of Y17.
- **T12, the price that changes with the time.** Five of nine would pass it on: "to our team on distributed energy and virtual power plant deals" (I d3), "to a rate-design colleague, with a caveat about what is being counted" (E d1, E d3). The fault, named by four of the six professionals, is true and large: Maryland's and Delaware's homes are enrolled in peak-time rebates, which pay a credit and leave the price where it is (checked below). The outsiders asked whether such homes pay more or less, and whether Ohio is among them.
- **T1, Ireland.** Three pass-ons, all investors ("to our European data centre and grid deal team", I d1). Faults: "now" on 2024 figures (I d1, I d2, E d2) and how few countries report (I d2, E d1, E d2). The engineers called the Irish figure known in the trade; the comparison with all of Ireland's homes was new to them ("a handy line for a talk", E d1).
- **T4, earthquakes.** Two pass-ons ("to the colleague looking at Permian produced-water and disposal assets", I d3). Every reader of every kind asked why, and the post did not say (all nine). Texas has fallen since 2022 (I d1, E d1, E d2, E d3); a newer network may count more small quakes (E d2).

**T10 (gasoline per resident) passes R4 in every draw** on the outsider and stops every engineer, but no investor. Through traffic and fuel taxes (every engineer) and an opener that promises the drive and gives a ranking (O d2, O d3). Dead.

**T8 (Hoover) and T7 (wood) stop every outsider.** Hoover: the power is measured from 2014 and the lake from 2000 (I d2, E d3, true). Wood: a main-fuel count cannot say a fire is "for show" (most readers, true). Both dead.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it.
- The negative control passed 0 of 3: readers wrote "cannot say" in every draw.
- The queue passed 0 of 3: the outsider wrote "cannot say" in every draw. It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y18.py` (csv module only) and its output `runs/c920/faults_y18.out`, beside route 1 (`answersT.json`) and route 2 (`count_check_t.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T12 | Maryland's and Delaware's shares are peak-time rebates, not prices that change (I d1, I d3, E d1, E d2, E d3; "the split by rate type", I d2) | **True.** In 2025 all but 2,201 of Maryland's enrolled homes (Potomac Edison, time of use) and all but 6 of Delaware's were at utilities whose only residential program EIA marks is a peak-time rebate (Baltimore Gas and Electric 1,178,391; Pepco 395,081; Delmarva 391,818 in the two states). Leaving out rebate-only programs: 16,366,868 homes (11.3% of 144.8 million home accounts), against 4,409,551 in 2015. Colorado 58.2%, Missouri 53.1%, California 48.7%, Michigan 39.0%, Arizona 37.7%, Oklahoma 33.1%; Maryland 0.2%, Delaware 0.0%, Ohio 0.7%, Florida 0.1% | The mended line counts only programs whose price changes (time of use, real-time, variable peak, critical peak); about one home in nine; the rebates said apart |
| T12 | Time-of-use blocks are not "by the hour" (E d2) | True: most of the 16.4 million are time-of-use | "with the time of day", not "by the hour" |
| T12 | Whether those homes pay more or less (O d1, O d2, O d3) | Not held: EIA-861 counts enrolment, not bills | Said: the tables do not say |
| T12 | A utility's enrolment can mix kinds (I d2) | True: EIA gives one enrolment a utility, with the kinds marked; 1,646,325 homes are at utilities marking time of use, critical peak and a rebate together | Said in the line's source: "at utilities whose programs include" |
| T1 | "Now" rests on 2024 figures (I d1, I d2, E d2) | True: 2024 is Eurostat's newest year held | The mended line says "in 2024" |
| T1 | Few countries report it (I d2, E d1, E d2) | 27 European areas reported for 2024 (25 above zero), 26 for 2023, 5 for 2020. Next to Ireland's 21.2%: the Netherlands 4.7%, Germany 4.2%, Finland 3.1% | The line names the count: of the 27 that report |
| T1 | "The whole country used" is metered final use (E d3) | True: final consumption of electricity in Eurostat's balance | The source line says "final consumption" |
| T4 | Why? Wastewater injection is not named (all nine) | The tables hold the quakes, their places and depths, not their cause. The places of Texas's 2025 quakes: Toyah 65, Mentone 30, Westbrook 21, Stanton 17, Midland 11; 220 of 255 west of longitude 100 W. New Mexico rose too: 7 in 2010, 392 in 2022, 301 in 2025 | The line names where, not why; the cause is Samuel's to write or leave out |
| T4 | Texas has fallen since 2022, "have not" glosses it (I d1, E d1, E d2, E d3) | **True to 2025, and not in 2026:** 456 (2022), 443, 414, 255 (2025). To 22 October: 232 in 2026 against 206 by the same day of 2025 | The line gives 2026 so far against the same days of 2025 |
| T4 | A newer network counts more small quakes (E d2) | The tables cannot test the network. Counting only magnitude 3 or more: Texas 67 in 2010 to 2014, 530 in 2021 to 2025; Oklahoma 885 in 2015, 6 in 2025 | The film counts magnitude 2.5 or more as the catalog does, and the line gives magnitude 3 or more beside it |
| T3 | Stale February figures; gas rigs against crude (most professionals) | True: the rig series ends in February 2026 | Dead (no reader stopped) |
| T6 | One El Nino year against decade means (I d1, E d1, E d2, E d3) | True: 2024's 3.57 is the largest of 2016 to 2025 (2.01 to 3.57; 2025 2.68) | Dead (no reader stopped) |
| T8 | Power from 2014, the lake from 2000 (I d2, E d3); releases as well as level (E d1, E d2) | True: Lake Mead's mean was 1,090.7 feet in 2014, 1,060.1 in 2025 | Dead |
| T7 | A main-fuel count cannot say a fire is for show (E d1, E d2, E d3, O d3, O d1 on tone) | True | Dead |
| T10 | Through traffic and taxes (every engineer, I d2) | True as said in the post: taxed where sold | Dead (no investor stopped) |
| T11 | "Scarce" is the wrong word (I d1, E d2) | True: output fell less than the mines | Dead (no reader stopped) |
| T2 | "Ovens" is a guess (most professionals) | As in Y1 to Y17 | The control's words are not changed |
| T9 | The divorce figure is a dated cliche (most readers) | As in Y4 to Y17 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y17: the negative control | Not changed |

## What goes forward

**T1: in 2024 Ireland's data centres used 21% of its electricity, 83% as much as all its homes.**
- The mended line, for Samuel's words: in 2024, the newest year Eurostat gives, Ireland's data centres used 21.2% of the electricity the country used (10.5% in 2020), and 83% as much as all its homes together. Of the 27 European countries that report it for 2024, the next is the Netherlands at 4.7%.
- Why now: the year's AI and data-centre build, and Europe's first figures for it.
- Films: Ireland's share each year, 2020 to 2024, and the 2024 countries side by side.

**T12: one American home in nine is on a price that changes with the time of day.**
- The mended line: in 2025, 16.4 million American homes, 11.3%, were at utilities whose programs include a price that changes with the time of day or on peak days, against 4.4 million in 2015; Colorado 58%, Missouri 53%, California 49%. Peak-time rebates, which pay a credit and leave the price unchanged, are left out (another 2.0 million homes, nearly all of Maryland's and Delaware's). The tables do not say whether those homes pay more or less.
- Why now: new year's rates; Colorado's and Missouri's moves to time-of-use show in the counts.
- Films: the count each year 2015 to 2025, and each state's share (a map).

**T4: Oklahoma's earthquakes almost stopped; Texas's rose, and in 2026 rose again.**
- The mended line: Oklahoma had 2,764 earthquakes of magnitude 2.5 or more in 2015 and 28 in 2025. Texas had 17 in 2010 and 456 in 2022; 255 in 2025, and 232 by 22 October 2026, against 206 by the same day of 2025. Most of Texas's are west of longitude 100 W, around Toyah, Mentone and Midland. Magnitude 3 or more alone: Texas 67 in 2010 to 2014, 530 in 2021 to 2025. The tables say where, not why.
- Why now: the year's count.
- Films: the two states each year (two lines), and where Texas's 2025 quakes were.

**Dead.** T3, T6, T11 (no reader stopped), T7, T8, T10 (no investor or no engineer stopped, the faults true).

**For Samuel's ruling.**
- T1 is the warehouse's AI lens and Europe, not the US: kept because every reader stopped.
- T4 cannot say why; every reader asked. Samuel may name the cause in his own words or leave it out.
- T12's rebate homes are left out on the professionals' fault; whether a rebate counts as a price that changes is his call.
