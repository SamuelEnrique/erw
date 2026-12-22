# Verdict, reader B: curt_t5b, "Curtailed wind and solar power and where the surplus goes"

**NOT YET. Score 6 of 10.** One company row is wrong on a well-known round, and the report never names the wind project that its own cited sources say was added to California's supply this year.

How this was read: web search was refused (the shared allowance was spent). I opened all 120 cited web pages with `read_page.py` and searched the ones that carry the figures and rounds checked below, plus about 25 pages the report does not cite: company newsrooms, Lightspeed, Pattern Energy, Lancium. "Right" below means the figure stands on the page I read and that the company's newsroom, where I could open it, shows no later round. It does not mean that no later round exists.

## 1. The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass, narrowly | The definition is good. The edge is not kept: Emerald AI, GridCARE and Crusoe's whole company round are in, though the scope puts out datacenters "with no tie to surplus wind or solar". |
| 2. Trends: number, real series, source | Pass on form, weak on substance | The latest figures equal the values listed. All three trends are CAISO curtailment only; Texas, half the stated scope, has none. The November 2025 and 2021 values are cut from the file's list, so the year comparisons cannot be checked from the file. |
| 3. Companies and rounds | **Fail** | Base Power: "no round found on its own pages". Its own press page and announcement site give a USD 1 billion Series C. |
| 4. Last twelve months | **Fail, by omission** | The events given are real and those I checked are dated right. SunZia (about 3,650 MW of wind) is missing, and so is the Black Hills and NorthWestern merger that the report's own source S19 records. |
| 5. Open questions | Pass | Six real, specific questions, each with a figure. The best section. |
| 6. Neutral | Pass | It recommends nothing and picks no winner. |
| 7. Forbidden things | Pass | No projection drawn, no market-report mill, no pitchbook.com, no battery trend title, no held-grid price or figure. Some machine-made sentences are quoted below. |

## 2. Faults, most serious first

1. **Base Power's round is missing, and the row contradicts itself.** Words: "it counts more than 40,000 homes and USD 2.5 billion raised to date" beside "no round found on its own pages".
   - True: a USD 1 billion Series C in October 2025. Base's press page (basepowercompany.com/press) lists "After Raising $1B Series C" and links the Reuters story whose address reads "latest-financing-round-led-by-addition-2025-10-08". baseamerican.com, its own site, says "$1B Series C fundraise". Lightspeed's note of 8 October 2025 says it invested in the Series C.
   - The rounds I found on its press page (USD 200 million in April 2025 and USD 1 billion) come to well under USD 2.5 billion, so there may be a later raise. I could not confirm one.
   - Any venture reader will catch this at once. Fault: search (it read the careers page and not the press page) and checks (a stated total raised beside "no round found" should stop the row). **Blocks showing.**

2. **SunZia is not in the report.** Trend 3 says "CAISO's curtailed wind output is many times its level a year before" and offers no cause.
   - CAISO's market monitor, in both reports the tool cites, names the "SunZia Wind and Transmission project", which "added approximately 3,500 MW of wind capacity" (S31, second quarter) and "approximately 3,650 MW" (S32, third quarter). The EIA archive page it cites (S68) lists on 12 June 2026 "Largest wind farm in the United States slated to begin commercial operations".
   - I did not find a page that says SunZia caused the curtailment, so the report should state the addition and not the cause. Leaving it out leaves a principal's first question unanswered.
   - Fault: search and writer (the fact stood in two sources already read). **Blocks showing.**

3. **The headline month was not a month of cheap power, and the report does not say so.** Trend 1 leads with November 2026 and then quotes May's 22.03% of intervals below zero.
   - The November report it cites (S21) gives the same measure for November: **0.09257%** of five-minute intervals. Read with trend 2 (99.95% local congestion), November's cut power was trapped behind lines and was not a system surplus with negative prices.
   - That is the most useful investment point in the data: lines and siting against batteries and flexible load. The report shows May's figure and leaves out November's.
   - Fault: writer. **Should be mended before showing.**

4. **Three trends, one subject, one grid.** Solar curtailed, wind curtailed, and the cause of solar curtailed, all from CAISO. The scope names ERCOT equally, and ERCOT may be shown. Nothing is charted on where the surplus goes, which is the title's second half. Fault: search (choice of series). **Should be mended.**

5. **Trend 2's title argues against itself.** Words: "Local congestion's share of CAISO's curtailed solar output rose, though lower in 6 of the year's 11 months". A share lower in most months of the year did not rise over the year; one month did. The caveat that the class also holds oversupply weakens it further. Fault: checks (a trend resting on one month against one month). **Should be mended.**

6. **The utility merger is missed.** The row for Bright Horizon Energy says only that it was formerly Black Hills. S19, the 8-K it cites, says the company completed its all-stock merger with NorthWestern Energy Group and took the new name. NorthWestern Energy stands in the capital table, and in the Smart Wires row, with no word that it now belongs to Bright Horizon. Fault: writer and checks (one owner in two rows, unlinked). **Should be mended.**

7. **The capital section opens on a round that is not about this market.** Words: "The largest equity round below with its amount stated is Crusoe's: Series F, USD 3.9 billion". Crusoe describes it as money for its "vertically-integrated AI infrastructure". Its tie here is two datacenters at one wind farm. A partner would read it as USD 3.9 billion going into curtailed power. Fault: writer. **Should be mended.**

8. **Two figures for one thing.** November solar: 192,592 MWh in trend 1, 192,400 MWh under Timing. May solar: 1,361,346 and 1,359,900. Also, CAISO's Key Statistics (S14, cited) prints "Nov. 2026 curtailment: 310,250 MWh" while the report gives 301,100 from S21. The gap is 3% and is not noted. Fault: checks. **Should be mended.**

9. **Lancium is missing.** It is the Texas developer of "Clean Campuses" with behind-the-meter solar and batteries, partner of Crusoe on a 1.0 GW campus at Childress (15 July 2026) and of NVIDIA (24 August 2026), by its newsroom. Form Energy is also absent from long-duration storage. Fault: search. A weakness, not a failure.

10. **Dated deals the report holds or could see, but does not list.**
    - Avantus and PG&E, 800 MW of solar and 3,200 MWh of storage, 17 November 2026 (S16): only in a company row, without its date.
    - Emerald AI, USD 25 million strategic round, 31 March 2026 (on S46, cited).
    - Lunar Energy's USD 130 million Series C led by Activate Capital, first told on 4 February 2026 (on S105, cited).
    - Fault: writer. **Should be mended.**

11. **Machine-made wording.** Fault: writer. Minor.
    - "Also an owner or a backer of Intersect Power, as that row says." The report itself says Alphabet bought all of it.
    - "Bright Horizon Energy Corporation (formerly Black Hills Corporation; EDGAR CIK 1130464)" as a company name.
    - "The largest equity round below with its amount stated is" and its two siblings read as a template.
    - "Datacenters, heat batteries and homes whose power use can sit beside a plant": a home does not sit beside a plant.
    - "It is an equipment market; this report follows the power, not the factory." says little.

12. **Verdagy has no place in the map.** No sub-segment covers hydrogen, its last round is August 2023, and its row does not say how it uses surplus power. Fault: checks. Minor.

13. **Weak citations.** S68 is EIA's archive list and not the article; S114 and S116 are news index pages; several references are titled only "California ISO". Fault: checks. Minor.

14. **Policy is long.** Ten entries, two for one CAISO board vote on 19 May 2026, two from 2025, and two on large-load connection that reach past this niche. The Goodnight, Path 15 and EDAM entries help. Fault: writer. Minor.

## 3. Capital rows

- Arevon, Cormorant, USD 566 million: right (S4).
- Greenbacker into MN8, up to USD 375 million: right (S12; the page says "up to approximately").
- MN8 term loan, USD 225.0 million: right on amount and date (S13). "lenders, none named" is true, but the page names MUFG Bank as administrative agent.
- Avantus, USD 1.28 billion from 1.05: right (S20, S118).
- Voltus Series D, USD 225 million: right (S26).
- Antora, Pratt project equity: right (S30).
- LineVision Series D, up to USD 37.5 million: right (S37).
- Crusoe Series F, USD 3.9 billion anticipated: right (S36), but see fault 7.
- Jupiter Power, USD 1.4 billion: right on amount and date, incomplete on lenders. The same page also names ING Capital and Societe Generale, and AB CarVal and Nuveen as note purchasers (S38).
- NorthWestern Energy, USD 26,500,000 federal grant: right (S44); the parent is not stated, see fault 6.
- Emerald AI Series A, USD 150 million: right (S153).
- Hydrostor, USD 230 million: right (S48).
- Antora Series C, USD 550 million: right (S55).
- GridCARE Series A, USD 64 million: right on amount and leads (S78). The table marks only Sutter Hill as lead; the page and the company row say Sutter Hill and John Doerr.
- Briscoe Wind Farm, USD 53.0 million: right (S92, S42).
- Arevon, Nighthawk, USD 920 million: right (S97).
- Arevon tax credit sale, USD 268 million: right; it is part of the row above and is labelled so. The page calls it a "commitment".
- Intersect to Alphabet, USD 5.9 billion: right (S99).
- Lunar Energy Series D, USD 102 million: right (S105); its Series C on the same page is left out.
- Jupiter Power facility, USD 500 million: right (S106).

## 4. Company rows

- CAISO: right.
- PacifiCorp: right on EDAM (S81, S28); parent not checked separately.
- Portland General Electric: right on EDAM (S28); ticker not checked separately.
- Pacific Gas and Electric: right (S16); the deal's date, 17 November 2026, is not given.
- Clean Power Alliance: right (S116).
- Avantus: right on owners and facility (S20, S118); pipeline figures not checked.
- Arevon Energy: right (S4, S97, S120).
- MN8 Energy: right on the March 2024 units and holders (S13); the common unit count not checked.
- Ormat Technologies: right on Denali (S122); ticker not checked separately.
- Intersect Power: right (S99).
- Google: right on Texas (S126); the last sentence of the row is muddled, see fault 11.
- NV Energy: right on EDAM (S35).
- BHE Montana: right (S50, S80).
- WeaveGrid: right, investors and the September 2025 investment (S129).
- Bright Horizon Energy: right on name and ticker (S19); the NorthWestern merger is left out.
- MCE: right (S4).
- Sonoma Clean Power: right (S71).
- Antora Energy: right (S55, S75).
- Rondo Energy: right on H&M, June 2024 (S133); its news page shows no later round. The larger USD 60 million round of 2023 (S134, cited) is not mentioned.
- Everyday Electric: right on name, Smartcar and the USD 100 million (S27, S136).
- Voltus: right (S26, S137; Stem's 10-Q, S18, says the deal is subject to closing).
- Lunar Energy: right (S105).
- Hydrostor: right (S48, S52).
- Tyba: right (S139, S138).
- Verdagy: right (S141); its news page shows no later round.
- Soluna Holdings: right, Nasdaq SLNH (S92, S5).
- Crusoe: right (S36, S56).
- Applied Digital: right on the 51% (S5) and the ticker, APLD (S143).
- LineVision: right (S37).
- Smart Wires: right (S145, S45).
- Heimdall Power: right (S147, S146).
- **Base Power: WRONG.** Series C, USD 1 billion, October 2025, led by Addition by the Reuters address (basepowercompany.com/press, baseamerican.com, lsvp.com). The Reuters page itself could not be opened.
- Jupiter Power: right (S107, S38).
- Emerald AI: right (S153).
- GridCARE: right (S78).
- REV Renewables: right (S63).
- LS Power Grid California: right on Manning and June 2028 (S104).

## 5. What a principal would still want

1. What drove the 2026 jump: SunZia, new solar, the lines that were full, and how many hours the power was truly cheap.
2. Texas on a chart, and the size of the ERCOT surplus in MWh, not only 4.7% and 6%.
3. What each use of the surplus pays per MWh taken, so that batteries, heat, datacenters and line tools can be compared.

## 6. What is strong, and must not be broken

1. The open questions and the "Not known" column of the risks: specific, sourced and honest.
2. The capital table: every amount I checked is on its page, with anticipated, conditional and partial sums labelled as such.
3. The Goodnight wind farm, Path 15 and monitor's price evidence: primary documents a partner would not have read.
