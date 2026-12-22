# Verdict, reader A: Projects that leave the interconnection queue (reports/queue_t3b.md)

**NOT YET. 6 out of 10.** Accurate in most lines and well sourced, but it tells an investor the wrong last day and only part of the price for leaving in Texas, applies the wrong withdrawal test to PJM projects, and leaves the strongest numbers of its own cited pages unread.

How it was read: every web search was refused (the shared allowance was spent), so nothing was searched. Pages were opened directly with read_page.py: about 55 pages, mostly the report's own sources, plus Berkeley Lab's slide deck. Statuses and rounds are therefore checked against the companies' own and cited pages. A round announced only elsewhere could have been missed. The 2018 and other cohort percentages were not recomputed from Berkeley Lab's data file, which could not be opened.

## What cost each point

| Points lost | Fault | Part of the tool |
|---|---|---|
| 1.5 | Numbers that decide the subject are on pages the report cites, or one click away, and are not in it: 41% withdrawn even after a signed agreement; over 750 GW out against over 600 GW in; the restudy case in dollars | store |
| 1.0 | Texas: "the last day to withdraw" is wrong and contradicts the report's own Timing section; the 50% loss for committed loads is missing | store, assembly |
| 0.75 | Trend 3 measures arrivals, not exits; it differs from Berkeley Lab's published total with no note, and trend 1 says "fewer new requests" where trend 3 says they "edged up" | series, assembly |
| 0.5 | The Order No. 2023 100 percent test is set beside PJM projects that are under a different test | writer |
| 0.25 | The court ruling of 31 July 2026 carries no date, and the twelve-month list is four fundraisings out of six | assembly |

## The seven bar lines

| # | Line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | Four clear ways to leave, clear exclusions, terms explained |
| 2 | Trends: number, chart, source | Fail | All arithmetic matches the listed values, but trend 3 is about entry, not exit, and trend 1's title rests on a comparison with the peak year |
| 3 | Companies, status, round | Pass | No wrong status or round found in 19 rows. One cell misses what its cited page says (Cleanview is bootstrapped) |
| 4 | Last twelve months | Pass, barely | Events are real and dated right where dated; the most important one has no date and is not in the list |
| 5 | Open questions | Pass | Real questions of this market, though one is half answered by its own source |
| 6 | Neutral | Pass | No winner, no recommendation |
| 7 | Nothing forbidden | Pass, with one item to rule on | No mill, no projection, no storage trend. PJM figures from FERC orders appear (see fault 10) |

## Faults, most serious first

1. **Texas exit terms (should block showing).**
   - Words: "How many MW remain in the study after 29 January 2027, the last day to withdraw or reduce a request." Also: "loses 20% of the part tied to the capacity it is allocated if it withdraws before the deadline to sign its interconnection agreement, and forfeits the security if it neither withdraws nor signs in time".
   - Wrong: the two passages contradict each other. 29 January 2027 is the deadline for changes to the study case. The rule still lets a Batch Zero load withdraw until the deadline to sign, which ERCOT gives as 7 December 2027, at a price.
   - True, for Batch Zero loads (16 TAC 25.194(h), the page cited as S9): a committed load (Planning Guide 9.2.1.1(1)(f)) loses **50%** of the security tied to its allocated capacity; a studied load loses 20%; a studied load allocated zero MW, and an advancing load, get the full balance back after amounts owed. On failing to sign, the rule says such a load "may be deemed" to have forfeited.
   - Also missing: until 29 January security is returned "less amounts owed" (ERCOT slides, S4). That is the reason to expect exits before that date.
   - Part: store (the general rule was kept and the Batch Zero subsection was not); assembly (no check that two cells on one deadline agree).

2. **The best numbers on the subject are missing (should block showing).** See the next section. The report cites only Berkeley Lab's abstract page; the slide deck linked from it has a section on withdrawn projects. Part: store.

3. **Trend 3 is about a neighbouring subject and disagrees with its own publisher (should be mended).**
   - Words: "New requests edged up, still well below their high"; "Requests for 549,988 MW entered US interconnection queues in 2025".
   - Wrong: it counts entries. Berkeley Lab's deck says "Over 600 GW of new interconnection requests were submitted in 2025", of which about 50 GW is imputed hybrid storage. That probably explains the gap, but the report does not say its total leaves it out. GridTracker, cited in the same Fact, counts 481 GW added. A reader who checks finds three totals and no explanation.
   - Contradiction: trend 1 and Timing repeat "relatively fewer new requests" while trend 3 says they rose 2%. The deck says "roughly stable".
   - The last sentence of the Fact (50 GW reached operation) has nothing to do with the trend.
   - Part: series (choice), assembly (no comparison of two sources on one quantity).

4. **Wrong withdrawal test for the case described (should be mended).**
   - Words: "Under Order No. 2023 ... a rise of less than 100 percent before the last study does not lift the fine", beside "two solar projects in PJM Interconnection's process".
   - True: the FERC order cited (S18) sets out PJM's own test. Deposits come back at Decision Point II if costs rise 25% or more and by more than $10,000 per MW, and at Decision Point III if they rise 35% or more and by more than $25,000 per MW. FERC accepted PJM's own penalty structure.
   - The Policy lead also says a developer escapes "only if" costs double. The court calls that the "third and final exemption", and the report's own CAISO bullet shows another one (no material effect on others).
   - Neither passage says how large the Order No. 2023 fine is.
   - Part: writer; store (PJM's thresholds not kept).

5. **Trend 1's title rests on the peak year (should be mended).**
   - Words: "Most requested capacity withdraws, a smaller share than a decade earlier".
   - Wrong: the comparison is with 2008, the highest year. From 2013 on the values stay between 64% and 70%, and 2018 is up 5.3 points on 2017. Requests of 2003 to 2005 stood at 72% to 76%. The honest reading is flat for six years.
   - The caveat that 21.8% of the 2018 MW is still undecided stands only under trend 2. The report never says why the chart stops at 2018 while the text uses requests to 2020.
   - Part: writer (title), series (peak used as the base).

6. **The court ruling has no date (should be mended).**
   - Words: "The US Court of Appeals for the District of Columbia Circuit denied the petitions against FERC's Order No. 2023".
   - True: decided 31 July 2026 (S13, first page). It is the largest legal event of the year here and is absent from "The last twelve months" and from the dated Policy list. The Murphy and Bells order (16 April 2026) is also undated.
   - Part: assembly (an evidence line without a date should not pass).

7. **Growth in withdrawals understated (should be mended).**
   - Words: "By how much did withdrawals grow in 2025?"; "a rise from one year to the next can be one of recording".
   - True: the same GridTracker page says that "even adjusting for the difference, 2025 withdrawals significantly exceeded 2024". 733 GW against 440 to 590 GW is a rise of roughly 24% to 67%. The report prints the figures and leaves out the source's conclusion.
   - Part: writer.

8. **Cleanview (should be mended).**
   - Words: "no round found on its own pages".
   - True: the About page the report cites (S62) says "We're a small, bootstrapped team based in Colorado."
   - Part: store.

9. **Company choice (should be mended).**
   - Clearway's row says nothing about a project that left. The companies that did leave (Agilitas, Lanyard, SunEnergy1's Murphy and Bells) are not in the table.
   - PJM drives most of the report and has no row, while CAISO and ERCOT do.
   - GridUnity is missing: Berkeley Lab's deck names it as the process automation partner of CAISO, ISO-NE and SPP. GridTracker, which sells the withdrawn-projects data the report leans on, has no row.
   - Part: store.

10. **PJM figures (for a ruling).** "approximately USD 44.1 million in readiness deposits" and the "126 MW each" come from a FERC order on PJM projects. They are not PJM prices, but if the rule on held grids covers any figure, the check should have stopped them. Part: assembly.

11. **ThinkLabs (minor).** The report calls Active Impact Investments "its investor" but leaves it out of both investor lists. "2026-03" is the date of that investor's note, which says the round had "recently closed", not of the round. Part: store.

12. **Loose or stilted wording (minor).**
    - "Stage: its parts stand at different stages." (filler)
    - "The rule is in force." (filler after "took effect")
    - "two solar projects in PJM Interconnection's process, which asked it on 22 June 2026" (reads as if PJM asked)
    - "sharply raised their grid upgrade costs" (no number, though the source has it)
    - S3 is the Lanyard order, cited under Agilitas, and Lanyard is never named.
    - References titled only "California ISO", "PJM Interconnection" or "Federal Energy Regulatory Commission" do not say what was read.
    - Part: writer, assembly.

Policy helps more than it pads. The CAISO deliverability item and the CAISO large load item are the weakest links to leaving a queue. No reference is one a careful investor would distrust.

## Numbers a principal would miss, with the page that gives each

| Number | Page |
|---|---|
| **41%** of capacity that signed an interconnection agreement in 2000 to 2022 had withdrawn by the end of 2025 (296 GW) | Berkeley Lab slide deck, slide 38: https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf |
| **Over 750 GW** withdrawn in 2025 against over 600 GW of new requests, the second year running that exits exceeded entries | same deck, slides 4 and 12 |
| Most 2025 withdrawals came in the system impact (cluster) study phase, fewer late | same deck, slide 39 |
| Queue size at the end of 2025: 2,061 GW, with solar down 19%, storage down 16%, wind down 19%, gas up 86%. The report gives 8,200 projects and no GW | S21, the abstract page the report cites |
| A restudy in dollars: Gaston (23 MW) from $9.1 million to $16.0 million, up 75%; Bethel (70 MW) from $24.6 million to $38.9 million, up about 58%. PJM says the cause was **other projects withdrawing**, which is the knock-on effect the report only describes in words | S18: https://www.ferc.gov/sites/default/files/2026-05/EL26-39-000.pdf |
| ERCOT studied load fell from 125.4 GW (158 projects) on 3 September to 107.3 GW (136) on 10 December 2026, through disqualification, reclassification and withdrawal | S4, slide "Changes Since September 3" |
| 50% loss of security for a committed Texas load that withdraws after allocation | S9, subsection (h)(1)(C) |
| 811 applications to PJM's Cycle 01, 715 qualified for study: 96 did not go on (subject to the held-grid rule) | S45, PJM release of 3 August 2026 |
| RWE put in 22 applications; 16 were accepted and 6 withdrawn | S1 |
| Lanyard's 1,122 MW battery project, denied the same day as RWE's and Agilitas's complaints | S3, cited but never described |
| CAISO withdrawals: 37 requests in the fourth quarter of 2025, more than the 8 and 15 the report gives for later quarters | S23 |

## Company and capital rows

Capital rows:
- Piq Energy, seed, USD 5 million, July 2026: right (S14; Active Impact lead confirmed on S35).
- PowerGEM, growth investment, 14 May 2026, amount not disclosed: right (S20).
- GridCARE, Series A, USD 64 million, May 2026: right (S24, dated 15 May 2026).
- ThinkLabs AI, Series A, USD 28 million: right on amount, lead and named investors (S30, S31); month is the note's date, not the round's.
- "The largest private round below" is GridCARE's: right.

Company rows:
- CAISO, nonprofit: right (S7, S52).
- ERCOT, nonprofit: right (S53, S4). All counts match.
- RWE Americas, subsidiary of RWE: right (S64, S1).
- Oklo, public: right, NYSE: OKLO (S66). The row leaves out the exchange and the 750 MW size.
- Advantage Capital Renewables, private, sponsored by Advantage Capital: right (S67, S68).
- Clearway Energy Group, equal shares of TotalEnergies and GIP III funds: right (S42).
- GridCARE: right (S24). Its own site refuses automated readers, so a later round could not be checked.
- ThinkLabs AI: right, one investor left out.
- Piq Energy: right (S34, S35).
- PowerGEM, TA Associates and General Atlantic: right (S20).
- Nira Energy, Energize Capital, May 2025, two board seats: right (S44). No later round on its news page.
- Paces, Series A, USD 11 million, July 2024, Navitas lead: right (S56). No later round on its news page.
- GridStrong, seed, USD 10 million, September 2025, Congruent lead: right (S58).
- Cleanview, private: status right, round cell should say bootstrapped (S62).
- Pearl Street Technologies, owned by Enverus: right (S39, S40).
- LandGate, owned by Wood Mackenzie: right (S60). The deal's date is not given and could not be found; if it falls within twelve months it is a missed event.
- Tapestry, a group within Google: right (S46, S45).
- Siemens AG, Frankfurt and Xetra: right (S48).
- GE Vernova, NYSE: GEV: right (S50).

## What a principal would still want

1. The price of leaving, stage by stage, in one table: PJM, CAISO, Texas, Order No. 2023.
2. Who left in 2025: GW by technology and by study stage, with the share lost after a signed agreement.
3. Which of the software companies sells to a developer deciding to stay or go, and what it is paid.

## What is strong (do not break it)

1. Primary sources read closely: FERC orders, the court opinion, ERCOT's filing and the Texas rule. Nearly every date and figure checked was right.
2. Company rows are clean: true owners, true rounds, no listed company given a round.
3. The Risks table's "Not known" column and the dated open questions are specific and useful.
