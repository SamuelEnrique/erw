# Verdict B: Curtailed wind and solar power and where the surplus goes (curt_t2b)

**NOT YET. Score 4 out of 10.**

How it was read: web search was refused (the session's shared allowance was spent), so I read pages directly: company newsrooms, SEC filings, CAISO, EPA, the CEC, the Governor's office, the White House and Public Law 119-21. What I could not open is marked. No other verdict was opened.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass, with a reservation | The definition and the out-of-scope list are clear. But the geography says "United States" and the evidence is almost all California, without a sentence saying so; ERCOT is never mentioned as a place where power is curtailed. |
| 2. Trends: number, chart, source | Fail | The figures equal the listed values. But trend 2's title says curtailment "fell" on one chosen month, while trend 1 says it rose 49%; and the web citations under both trends point to unrelated documents. There are only two trends, both from one table. |
| 3. Companies and rounds | Fail | Most rows are right. The Nighthawk and Cormorant capital rows say "lenders, none named" when the cited releases name them; Intersect's buyer is "not disclosed" when the report names Alphabet; Google and Intersect fall in the report's own out-of-scope list; Soluna is missing. |
| 4. Last twelve months | Pass, with gaps | Every event I checked is real and dated right. Antora's 5 GWh system, Soluna and Everyday Electric's purchase of Smartcar are missing. |
| 5. Open questions | Pass | They are this market's own: MWh taken by batteries, EDAM in MWh, the price that brings demand into sunny hours. |
| 6. Neutral | Pass | No pick and no recommendation found. |
| 7. Nothing forbidden | Fail, on filler only | No projection drawn as data, no market-report mill, no pitchbook.com, no battery trend title, no held-grid figure. Filler sentences are quoted in fault 8. |

## 2. Faults, most serious first

### Fault 1. The citations point to the wrong documents (blocks showing)
Outside the "last twelve months" list, most sections carry numbers that do not match the reference list. It looks as if each section kept its own older numbering. Examples:
- Trend 1 and trend 2 cite [S48, S49] for CAISO's market performance reports. S48 is the ROWE loan guarantee memo and S49 is the Massachusetts court order. The right ones are S51 and S52.
- The policy lead, "Public Law 119-21 ends the section 45Y production credit" [S28]: S28 is Antora's Series C. The law is S31.
- The risk "Battery fires could slow or raise the cost of storage" [S14, S15]: those are the CAISO and SPP seams report and workshop slides. EPA is S17 and S18.
- Capital, Intersect [S54, S62, S57]: S54 is Arevon's Cormorant and S62 is an Energy Department release on loans. Only S57 is right.
- Capital, Emerald AI [S17, S20]: S17 is EPA on Moss Landing. Capital, Lunar [S58, S61]: S58 is a CPUC decision.
- The open question on Clean Power Alliance's pilot [S67]: S67 is a Portland General Electric 8-K.
- Several Scope lines cite [S40], a venture fund's post about GridCARE, for the day-ahead market.

A partner who checks one trend footnote lands on a court order and stops trusting the page. If the live page renumbers correctly and only this file is wrong, the fault is in the export; that must be confirmed before anything is shown.
Tool part: checks (each cited reference must support its sentence after sections are merged), and the writer's assembly step.

### Fault 2. Trend 2's title gives the opposite of the market's direction (blocks showing)
Words: "CAISO: share of wind and solar output curtailed fell from a year before".
- It rests on October alone, 2.7% against 4.0%.
- Trend 1, directly above it, says solar curtailment is up 49% for January to November, and that November 2026 was 192,592 MWh against 22,747 MWh.
- The share for November 2025 was 0.65% in the report's own values. With solar curtailment more than eight times higher in November 2026, the November share is very likely far above that. The title would then reverse with one more month of data. This is my inference; the November 2026 share is not in the file.
- Trend 2's fact also adds that April's curtailment "rose from the month before", which has nothing to do with the title.

A reader sees "curtailed more" and then "fell" and cannot tell which is true.
Tool part: writer (a title drawn from the last month of a strongly seasonal series) and checks (two trends on one subject with opposite titles; two series from one table ending in different months). A year-to-date or twelve-month share would be honest.

### Fault 3. The stage of heat batteries is wrong, and the report's own source says so (blocks showing)
Words: "Heat batteries are at their first industrial units: one of 100 MWh, charged only by solar panels on its site, gives steam to a fuel plant in California."
True: Antora's Series C release, which the report cites, says the round follows "a 5 gigawatt-hour system in South Dakota that advanced from initial construction to delivering energy in under 12 months". The page describes over 200 thermal batteries at POET's Big Stone City plant (https://www.antora.com/insights/series-c). That is fifty times the unit the report offers as the state of the art. It is absent from the Antora row, the timing section and the twelve-month list. For an investor it is probably the most important fact in the power-to-heat segment.
Tool part: search and reader (the figure was on a page already read), then checks (a "first units" claim against the companies in the table).

### Fault 4. "lenders, none named" is false, twice (blocks showing)
Words: the Nighthawk row (USD 920 million) and the Cormorant row (approximately USD 566 million), both "lenders, none named".
True:
- Nighthawk: USD 482 million of debt arranged by CIBC, with ING Capital, NORD/LB, Santander and Zions Bancorporation; USD 169 million of preferred equity with Goldman Sachs Alternatives (https://arevonenergy.com/news/releases/arevon-closes-920-million-in-financing-for-its-1200-megawatt-hour-nighthawk-energy-storage-project-in-california/).
- Cormorant: CIBC, Credit Agricole CIB, Intesa Sanpaolo and National Bank of Canada as Coordinating Lead Arrangers (https://arevonenergy.com/news/releases/arevon-closes-566-million-in-financing-for-its-1000-megawatt-hour-cormorant-energy-storage-project-in-california/).

The report's own twelve-month list names Goldman Sachs Alternatives for Nighthawk, so it contradicts itself.
Tool part: search and reader; checks ("none named" must be tested against the cited page).

### Fault 5. Google and Intersect are out of scope by the report's own rule (should be mended)
Out of scope: "Wind and solar plants built to serve one datacenter beside them: Their output is planned for a load on the site, so it is not a surplus on the shared grid."
Yet Google's row is a Texas datacenter "beside its own power", with gas on site, and Intersect's row is a "Developer of power plants beside large loads". Intersect's California assets were left out of the sale. The USD 5.9 billion deal then headlines the Capital section as the largest other deal, and takes two entries in the twelve-month list.
Tool part: checks (test each company and deal against the out-of-scope list).

### Fault 6. Intersect's buyer is given as "not disclosed" (should be mended)
Words: "Intersect | acquisition | 5.9 billion USD | not disclosed".
True: Alphabet completed the purchase on 10 March 2026 for USD 5.9 billion (Alphabet 10-Q, https://www.sec.gov/Archives/edgar/data/1652044/000165204426000048/goog-20260331.htm). The report says so itself two sections later. A partner would wince at this.
Tool part: writer and checks (an acquisition row must have its acquirer).

### Fault 7. Missing company: Soluna (should be mended)
Soluna (listed as SLNH, from my own knowledge; I did not check the exchange page) builds datacenters at wind and solar plants to "buy & use all your excess energy", with 206 MW operating and "Curtailment Mitigation" sold by name (https://www.solunacomputing.com/). In 2026 it finished Project Kati 1 and won conditional base load positions in ERCOT, and on 11 December closed the Dorothy 3 joint venture with Applied Digital, with a lease of over USD 1 billion (https://www.solunacomputing.com/news/). It is the closest listed pure play on this niche, and it shows that computing at the plant, and Texas, are missing from "where the surplus goes".
Tool part: search.

### Fault 8. Filler and stilted sentences (should be mended)
- "Stage: its parts stand at different stages."
- "The agreement is signed and the start is still ahead, in 2028." It follows a sentence that already says 2028.
- "The market runs: CAISO reported benefits of..."
- "The work goes on: at their fourth joint workshop..."
- "The removal runs on: EPA's page on the site, last updated on 5 November 2026, says it is working to ensure that Vistra safely removes the batteries, and points to information about another fire". The one new fact, a second fire on 18 September 2026, is buried as a pointer and never explained.

Tool part: writer and the filler check.

### Fault 9. Avoided curtailment stops at the second quarter (should be mended)
The report gives 197,404 MWh for April to June 2026. The third-quarter report, which it cites elsewhere, gives 55,204 MWh for July to September 2026 against 33,227 MWh a year earlier (https://www.westernenergymarkets.com/documents/western-energy-markets-quarterly-benefits-report-q3-2026.pdf). It also never sets the 197,404 MWh beside the roughly 3.27 million MWh of solar curtailed in the same three months in its own chart. That ratio, about 6%, is the best answer in the file to "where does the surplus go".
Tool part: search (latest edition) and writer.

### Fault 10. Capital rows that are not capital in this niche (should be mended)
- ROWE's loan guarantee of up to USD 8.5 million is start-up funding for a governance body.
- MN8 is given a round of "325,000,000 units" with no dollar amount. The 8-K gives units only, so the honest cell is "amount not disclosed".

Tool part: checks.

### Fault 11. Smaller points (minor)
- Bright Horizon's row explains the new name but omits why: on 13 November 2026 the company closed its all-stock merger with NorthWestern Energy, in the same 8-K the row cites.
- Everyday Electric bought Smartcar on 6 October 2026, and in June joined Sunrun and Tesla in a combined 16 GW resource (https://www.everydayelectric.com/). Neither is in the report.
- Emerald AI's California deployment cut load after sunset, "when solar generation goes dark". That is evening relief, not use of surplus, and the report does not say so.
- The Interior appeal is reported "as of 8 July 2026", more than five months old. It is hedged honestly.
- Two battery totals, 21,112 MW (CEC, August) and more than 23,000 MW (Governor, "by mid-2026"). Both are as their sources give them (the Governor's release says "more than 23,000 MW by mid-2026"), but an August count below a mid-year count is two figures for one thing, and the report sets them side by side without a word on the gap.

Tool part: search for the first two, writer for the rest.

## 3. Capital rows

| Row | Mark |
|---|---|
| Arevon, Cormorant, USD 566 million, 15 Dec 2026 | Amount and date right; "none named" wrong |
| Voltus, Series D, USD 225 million, 8 Oct 2026 | Right; co-leads Activate Capital and Vitol left out of this row |
| Emerald AI, Series A, USD 150 million, 25 Aug 2026 | Right |
| Hydrostor, USD 230 million, 12 Aug 2026 | Right |
| Antora, Series C, USD 550 million, 30 Jul 2026 | Right |
| ROWE, guarantee up to USD 8.5 million | Figure right; not a capital round in this niche |
| Arevon, Nighthawk, USD 920 million, 11 Mar 2026 | Amount and date right; "none named" wrong |
| Lunar, Series D, USD 102 million, 4 Feb 2026 | Right |
| Greenbacker, bought by MN8, 1 Dec 2026 | Right |
| Intersect, USD 5.9 billion, 10 Mar 2026 | Amount and date right; buyer "not disclosed" wrong (Alphabet) |

## 4. Company rows

| Company | Mark |
|---|---|
| CAISO | Right |
| PacifiCorp | Right on EDAM; ownership not opened, consistent with what I know |
| Portland General Electric | Right on EDAM; listing not opened, consistent with what I know |
| NV Energy | Right on EDAM; ownership as above |
| BHE Montana | Right on the markets; ownership as above |
| Bright Horizon Energy | Right (HZN, NYSE); omits the NorthWestern merger |
| Pacific Gas and Electric Company | Right on the Avantus agreements |
| PG&E Corporation | Not opened; consistent with what I know. Adds nothing beyond the row above |
| Clean Power Alliance | Right on the pilot; the rest not opened |
| MCE | Right on Cormorant |
| Sonoma Clean Power | Tie to the Pome battery confirmed on MN8's page; the 10-year term not checked |
| Arevon | Right (three institutional owners confirmed) |
| MN8 | Right on the units, holders and month; no dollar amount |
| Avantus | Right (KKR and EIG backed) |
| Ormat | Right on Denali; listing not opened |
| Vistra | Right (NYSE: VST) |
| Hydrostor | Right |
| Intersect | Facts right; out of scope by the report's own rule |
| Google | Facts right; out of scope by the report's own rule |
| Antora | Round right; omits the 5 GWh system |
| Rondo | Unit right; H&M Group investment confirmed, with no later equity round on the first page of its news |
| Verdagy | Series B and leads right; USD 73 million seen only as a headline on its news page |
| Voltus | Right |
| Emerald AI | Right |
| Leap | Round right (extension totals USD 16 million, November 2023) |
| Everyday Electric | Right on name, owner and USD 100 million; omits Smartcar |
| WeaveGrid | Right (LG, September 2025); omits its USD 35 million Series B of 2022, the last round with a stated size that I found |
| Lunar Energy | Right |
| Tyba | Right (Series A, USD 13.9 million, February 2025) |

No listed company is given a venture round.

## 5. What a principal would still want
- The price: how many hours a year California power is at or below zero, and what a buyer pays in them. The report lists this as not known.
- The balance: of the MWh curtailed, how much went to transfers, batteries and flexible load, even as a range.
- Texas beside California, and computing at the plant as a buyer of surplus.

## 6. What is strong, and should survive a mend
- Trend 1: a real, current, niche-specific series with a striking number, and arithmetic that checks.
- The twelve-month list: dated, sourced, with correct citations, and careful about what is signed, approved or still ahead.
- The open questions and the "not known" column, which say plainly what the public record does not hold.
