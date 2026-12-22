# Verdict, reader A: Time to connect new power plants to the grid (reports/tc_t3b.md)

**NOT YET. 6 of 10.** The facts are mostly true and the sources are good, but one capital row dates a 2024 federal award to October 2026, one hides a published lead investor, and the two US trends leave out the publisher's own warnings, which change what they mean.

How it was checked: web search answered only 6 queries before its allowance was refused again (Piq, PJM Cycle 1, the FERC show cause orders, Nira, Heimdall, Enverus). Everything else was read on the page itself, about 70 pages, with read_page.py. Pages that refused were left alone. "Not verified" below means just that.

## What cost each point

| Lost | Fault | Part of the tool |
|---|---|---|
| 1.0 | GridUnity's federal award (October 2024) shown as an October 2026 event, in Capital and in Timing | store |
| 1.0 | Trend 1 and Trend 2 state national facts without the publisher's limits: no MISO or NYISO plants in the 2025 median, and several grids closed to new requests | series |
| 1.0 | The wait is never split into study time and building time, though the cited report gives both | series, writer |
| 0.5 | PJM's Expedited Interconnection Track (FERC, 9 June 2026) is missing; so is what the December Act orders on fees and withdrawal penalties | store |
| 0.5 | Half of the Policy list, and the headline private round, are about large loads, which the report puts out of scope | assembly |

## 1. The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Start (request) and end (operation) are clear, and the out of scope list is useful. Later sections drift from it. |
| 2. Trends real, charted, sourced | Fail, on the words | Every figure equals its listed value and the arithmetic is right. But Trend 1 says "US power plants and storage projects that began operating in 2025" for a sample that holds no MISO or NYISO project. |
| 3. Companies and rounds | Fail | No wrong status found in the 27 company rows. Two of ten capital rows are wrong (GridUnity date and amount, Piq investors). GridUnity has no company row. |
| 4. Last twelve months | Fail | One event is two years old. A central event for new plants is missing. The other events checked are real and dated right. |
| 5. Open questions | Pass | Four real ones, with figures. The third is about loads. The question of whether the wait is in the studies or after them is missing. |
| 6. Neutral | Pass | No winner, no recommendation. |
| 7. Forbidden things | Pass | No projection drawn as data, no market-report mill, no barred database, no storage trend, no figure of a held grid operator found. One near-filler sentence (fault 9). |

## 2. Faults, most serious first

**1. A 2024 award dated October 2026. Blocks showing. Store.**
- Words, Capital: "2026-10-13 | GridUnity | matching grant for its interconnection software platform | 45 million USD | U.S. Department of Energy". Timing: "supported by a USD 45 million matching grant from the U.S. Department of Energy (13 October 2026)".
- True: GridUnity announced this award on 18 October 2024, as USD 49.5 million of federal money with an equal cost share, USD 99 million in all: https://www.gridunity.com/resources/gridunitys-digital-project-awarded-49-5-million-in-federal-funding-to-accelerate-grid-interconnection
- The page the report cites (S14) is a press release about a gala prize that mentions the grant in passing. The store took the date of the page for the date of the deal. The company now says USD 45 million; the change from 49.5 is not explained anywhere I read, and the report does not mention it.
- I infer that the two are one grant (same department, same program named on the company's About page, same equal match, near the same USD 100 million total).
- An investor who knows this company would stop trusting the table here. The check needed: a deal's date must come from the deal's own announcement.

**2. Trend 1 hides who is in the sample. Blocks showing. Series, then writer.**
- Words: "The median time ... for US power plants and storage projects that began operating in 2025, was 60.8 months, 1.9 months shorter than the 62.7 months of 2024".
- True, from the deck of the report's own source S40 (https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf, slide on request to operation, sample table): MISO went from 45 projects in 2024 to 0 in 2025; NYISO had 0 in both years; the Southwest Power Pool went from 56 to 139, by my sum about 47% of the 2025 sample against 17% in 2024; the West fell from 10 to 3. The deck also says a valid in-service date exists for only 73% of operational projects.
- So the drop of 1.9 months may be only a change of sample. The publisher's page says "for the regions with available data"; the report drops that and headlines "eased slightly". The same page's own headline is that the time is increasing.

**3. Trend 2 does not say that doors were closed. Blocks showing. Series, then writer.**
- Words: "Capacity asking to connect edged up after falling sharply from its high".
- True, same deck, slide on the reasons for the reduction: PJM paused review of new requests from 2022 until 2026; the California ISO took no new requests in 2024 or 2025; ISO New England and NYISO accepted none in 2025; MISO had a cap in force. A reader will take the fall from 2023 as weaker demand. A good part of it is grids not accepting requests, and they reopened in 2026.
- The report itself cites PJM's first new cycle but never links it to this chart.
- Also: the publisher's headline for 2025 is "about 600 GW", including about 50 GW of imputed hybrid storage. The report's 549,988 MW appears to be the figure without it (600 less 50). It should say so in one clause, and "549,988" is false precision for a source that calls all its values approximate.

**4. The main question is not answered: where does the time go? Should be mended. Series and writer.**
- The niche is time, and three trends give one total twice and a volume. The cited deck gives the split: median request to agreement 45 months in 2025; median agreement to operation 31 months in 2025, against 21 months in 2008. It says delay after the agreement is largely outside the interconnection process: procurement, offtake, permitting, transmission.
- For an investor in study software this is the most important fact in the source, because faster studies cannot remove the second part.

**5. The event most on the subject is missing. Should be mended. Store.**
- On 9 June 2026 FERC accepted PJM's Expedited Interconnection Track for generators: https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260609-er26-1563-000.PDF . It is a separate, faster route for large new plants, the direct sibling of the MISO fast track that the report does list. (Its figures may fall under the held grid rule; the event itself can be stated.)
- FERC's six show cause orders of 18 June 2026 are mentioned only in passing inside a California bullet: https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies

**6. The December Act is described without the part that matters. Should be mended. Writer.**
- Words: "issue a rule requiring each Transmission Organization to file one consolidated process for interconnection and regional transmission planning".
- The Act (S7, section 2106) also requires that process to publish planned connection locations, an upfront, fixed fee per megawatt at each, a single decision point, nonrefundable security, and withdrawal penalties high enough to deter speculative projects, filed within 2 years of enactment. That is the change to a developer's cost and risk. The report gives only the procedural shell. https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm

**7. Piq Energy's investors "not disclosed". Should be mended. Store and assembly.**
- True: the round was led by Active Impact Investments, with the Cisco Foundation, Mobilize AI x Energy Ventures, New Climate Ventures and others: https://mercomindia.com/grid-software-solutions-provider-piq-energy-raises-5-million
- The report contradicts itself: its own company row says "Backed by Active Impact Investments, among others". A check between the two tables would have caught it.

**8. The large load drift. Should be mended. Assembly.**
- By my count 7 of the 14 Policy bullets are about loads, not plants (17 December, 28 October, October, 18 September, 3 August, 18 June, March), and an eighth concerns plants that serve a load. So are the first of the last twelve months' events and one of four open questions.
- The Capital headline is "The largest private round below ... is Emerald AI's", a company the report itself says "Serves datacenters, not power plants". Critical Loop likewise "Serves power users, not power plants".
- The scope says these count only "where they change the studies, the upgrades or the plants". Most bullets never say how the rule changes a new plant's wait.

**9. A result announced and not given. Should be mended. Writer.**
- Words: "Tapestry published the final results of the first live use of HyperQ". No result follows. The cited page (S10) says two months of intake and first review of site control became less than 24 hours, with a median of 6 minutes 15 seconds an application, and that this covers site control only, not the engineering studies. (Tapestry's own claim.)

**10. GridUnity has no company row. Should be mended. Store.**
- It appears in Capital and Timing. Its release says that most US grid operators use it, and Berkeley Lab's deck names it as partner of CAISO, ISO New England and SPP. A map of interconnection software without it is incomplete. Grid United also has a capital row and no company row.

**11. AEP Texas loan. Minor. Store.**
- "for about 100 projects": the report's own source S31 says only eight projects are approved so far, and the rest still need the Department's review: https://www.latitudemedia.com/news/doe-3-26-billion-transmission-loan-aep-texas/ . The same page says the work could add 41 GW of new load, so "work meant to let new power plants meet demand" is one side of it.

**12. Smaller things. Minor. Assembly and writer.**
- The last two capital rows (13 October and 14 May) stand out of date order.
- The California ISO's transmission plan has no date in Timing. The operator's 2026 review says May 2026.
- The 13%, 75% and 10% outcome shares appear in Risks, Open questions and Timing; the 549 GW appears in Risks and Timing.
- The Empire Wind risk says the lawsuit "goes on" on the strength of a page of 15 January 2026. I did not verify its state today.
- The Policy opening on Order No. 2023 and the 31 July court entry say nearly the same sentence.

## 3. Capital rows

| Row | Finding |
|---|---|
| Grid United, 17 November 2026, up to USD 2.8 billion, conditional | Right |
| LineVision, Series D, up to USD 37.5 million | Right |
| Emerald AI, Series A, USD 150 million | Right |
| Piq Energy, seed, USD 5 million | Wrong on investors: led by Active Impact Investments |
| AEP Texas, up to USD 3.26 billion, July 2026 | Right; the project list is not final |
| PowerGEM, General Atlantic | Right |
| Critical Loop, Series A, USD 26 million | Right |
| ThinkLabs AI, Series A, USD 28 million | Right |
| GridUnity, USD 45 million, 13 October 2026 | Wrong: announced 18 October 2024 as USD 49.5 million |
| Telos Energy, bought by PowerGEM | Right; the buyer sits in the "Investors" column |

## 4. Company rows

| Row | Finding |
|---|---|
| PJM | Role right (715 projects accepted in August); ownership wording not re-read |
| MISO | Role right from FERC's order; status not re-read |
| SPP | Role right; status not re-read |
| ERCOT | Role right (1 MW and larger); status not re-read |
| CAISO | Right (301 active projects in its June filing); status not re-read |
| AEP Texas | Right |
| Pattern Energy | Right |
| Avangrid | Right, member of the Iberdrola group |
| Tapestry | Right |
| Pearl Street Technologies | Right, part of Enverus |
| Enverus | Right, backed by Blackstone. The purchase, reported at up to USD 6.5 billion (agreed August 2025), would help a reader and is not given: https://www.enverus.com/newsroom/blackstone-announces-agreement-to-acquire-enverus/ (seen in search results, page not opened) |
| ThinkLabs AI | Right |
| Paces | Right; no later round on its news page |
| Nira Energy | Right; no later round found |
| Piq Energy | Right, but the lead is not named as lead |
| PowerGEM | Right |
| Siemens | Product right; listing not re-read |
| GE Vernova | Product page exists; listing not re-read |
| Electric Power Engineers | Right |
| GridStrong | Amount and date right; no later release on its PR Newswire page |
| LineVision | Right |
| Heimdall Power | Series B right. Latest round could not be verified: search results from funding trackers point to a round of about NOK 80 million in early 2026, led by Investinor and EnvisionTech. Its own news page shows none. The store should look at a Norwegian primary source |
| Smart Wires | Right for January 2025; later rounds could not be checked |
| TS Conductor | USD 60 million, July 2024, right. Missing: it opened a USD 134 million plant in South Carolina in May 2026 (https://tsconductor.com/news/) |
| Splight | Right; no later release on its PR Newswire page |
| Critical Loop | Right |
| Emerald AI | Right |

## 5. Numbers a principal would miss

| Number | Page |
|---|---|
| 45 months request to agreement, 31 months agreement to operation (medians, 2025) | https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf |
| The active queue shrank 10% in 2025; gas in it rose 86% to 253 GW while solar fell 19%, storage 16%, wind 19% | https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics (the report's own S40) |
| 41% of the capacity that signed agreements in 2000 to 2022 had withdrawn by the end of 2025: a signed agreement is no guarantee. The report shows 549 GW with agreements and says only that the outcome is "not known" | the same deck |
| Over 750 GW withdrew in 2025 against about 600 GW of new requests | the same deck |
| Median wait by plant size (plants online since 2010): 20 months under 5 MW, 34 from 5 to under 20 MW, 54 from 100 to under 200 MW, 59 at 200 MW and over | the same deck |
| PJM's first cycle: 715 projects, 201.5 GW, half of it gas, studies planned at one to two years (the held grid rule may bar the figures) | https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20260803-over-700-new-generation-projects-accepted-into-first-cycle-of-reformed-interconnection-process.pdf |

What would still be wanted: what a connection costs a developer (USD per kW of upgrades), and how large the spending on studies and software is. Neither is in the report, and I did not find a figure I could open.

## 6. What is strong, and should survive a mend

- Sourcing: regulators' orders, filings and company pages, nearly all of them saying what the report says.
- The company table: true status, latest round with lead, and honest "no round found" or "not disclosed" in most cells.
- The Risks table with its "Not known" column, and open questions that carry figures.
