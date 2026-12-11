NOT YET, 5/10 for "I would forward this to a partner"

Second reader's verdict on docs/state/c875/reports/dc_try7.md (datacenter time to power, run 20261211T224859Z-fb187d), judged on 11 December 2026; "the last twelve months" read as December 2025 to 11 December 2026. Web search was available and used (27 searches and fetches); pitchbook.com and crunchbase.com were not used.

## 1. The seven bar lines

| Bar line | Pass or fail | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Clear definition, in and out of scope and four sub-segments; the Terms list redefines "time to power" more narrowly than the Definition (minor). |
| 2. Every trend has a real number, chart and source | Fail | The figures equal the values, but all three charts measure the generator interconnection queue (power plants, not loads), a neighbouring subject, and trend 1's title says "lengthened" while its own Fact says the latest year fell 3.0%. |
| 3. Companies right, with status and latest round | Pass | Every company and capital row checks out on status, amount and lead; two dates are one day late, and one Applied Digital date could not be verified. |
| 4. The last twelve months | Pass (weak) | The events are real and mostly dated right, but three are twin lines, one is a future plan, and the PUCT's SB 6 large-load rule (18 September 2026) and Alphabet's Intersect deal are missing. |
| 5. Open questions | Pass | They are specific and dated, and they hang on pending decisions (17 December PUCT meeting, FERC rulings, January Legislature). All are regulatory, and two of the three are Texas only. |
| 6. Neutral | Pass | The report states and compares. It never picks a winner or recommends. |
| 7. None of the barred items | Fail (minor) | No projection, report mill, pitchbook or storage trend. Two filler lines appear, and one Northern Virginia (PJM footprint) figure needs the owner's ruling. |

## 2. Faults, most serious first

1. Words: Trend 1 "Median time from interconnection request to operation for US generation projects (power plants, not loads)", Trend 2 the same for ERCOT, and Trend 3 "Interconnection requests entering US queues in 2025, all technologies".
   What is wrong: The niche is how long a datacenter waits for power. None of the three charted series measures that (large-load study time, time to energization, or large-load queue size). All three are the Berkeley Lab generator queue, honestly labelled "not loads", but still the neighbouring subject. The one figure on the niche itself, the ERCOT large-load queue, appears only as a side sentence and is not charted. A partner reading the trends learns how long power plants wait, not how long datacenters wait.
   What is true: ERCOT publishes large-load queue figures. On 10 December 2026 its Batch Zero report covered 252 facilities totalling 166,798 MW, with 234 qualified at 155,555 MW (https://www.ercot.com/news/release/12102026-ercot-publishes-data). JLL gives about seven years for a 50 MW or larger connection in Northern Virginia and about five in Atlanta and Chicago (CoStar on the JLL 2026 outlook, https://www.costar.com/article/384496904).
   Part at fault: search (series choice for the niche) and checks (the niche-relevance check let three neighbouring series through).
   How serious: blocks showing.

2. Words: Trend 1 title "Median wait from request to operation for power plants lengthened", over the Fact "60.8 months, down 3.0% from 62.7 months in 2024".
   What is wrong: The title says "lengthened", but the latest change is a fall. The five-year rise (up 32.0% from 2020) is true, but the title does not say over what span. The first trend contradicts itself, and a partner sees it at once.
   Part at fault: writer (title) and checks (no check that the title's direction matches the latest change or names its span).
   How serious: blocks showing.

3. Words: Trend 3 title "Requested capacity entering US interconnection queues edged up from the prior year".
   What is wrong: The title is true but misleading. The listed values show entries fell from 861,011 MW (2023) to 536,732 MW (2024), and 2025 is still 36% below the 2023 peak. "Edged up" hides the collapse. The series is also all technologies of generation and storage, not load.
   Part at fault: writer.
   How serious: should be mended.

4. Words: "As of 18 June 2026 the Electric Reliability Council of Texas reported 530 pending large-load requests totaling 420.5 GW. [S161, S218, E3]" (Trend 3), repeated in Timing.
   What is wrong:
   - The figure comes from an unknown aggregator (S218, aixenergy.io).
   - It conflicts with the report's own reference S62, whose title reads "Texas, facing 438 GW queue". Utility Dive (22 June 2026) says ERCOT was "tracking more than 438 GW".
   - It is six months stale beside the 10 December Batch Zero figures, which the report cites elsewhere but never quantifies in MW.
   So the report holds two figures for one thing.
   What is true: Utility Dive https://www.utilitydive.com/news/texas-facing-438-gw-queue-approves-initial-large-load-interconnection-pro/823367/. ERCOT's April 2026 update gave about 410 GW. ERCOT's 10 December release gives 252 facilities and 166,798 MW in Batch Zero.
   Part at fault: search (prefer ERCOT's own and newest figure) and checks (a figure that conflicts with a cited reference title).
   How serious: should be mended.

5. Twin lines in the last twelve months, though try 7's mends targeted twin lines:
   - Words: "2026-08-03: Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit..." and "2026-08: Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to complete a verification and audit of all data centers..."
     What is true: These are one event, the 3 August 2026 letter (https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/; White & Case dates it 3 August).
   - Words: "2026-06-18: The Federal Energy Regulatory Commission issued show cause orders..." and "2026-06: The Federal Energy Regulatory Commission found that major grid operators' rules ... appeared to be inadequate."
     What is true: These are one action, the 18 June orders.
   - Words: the 2026-09-21 line ends "the commission resumed reviewing datacenter permits on 17 November 2026".
     What is wrong: This repeats the 2026-11-17 line.
   Both twin pairs also appear in the Policy list.
   Part at fault: checks (twin-line check matches wording, not the same event).
   How serious: should be mended.

6. Words: Policy section.
   What is wrong:
   - Seven of its ten bullets repeat the last-twelve-months list nearly word for word.
   - Only the first two carry a "why:".
   - One bullet is a bare page title with no content and an unclear date: "2026-11 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections". It says nothing a reader can use (filler).
   The section pads more than it helps. Only the BAAJA paragraph (sections 2106, 2107 and 2110, confirmed by POWER, https://www.powermag.com/data-center-power-under-baaja-queue-position-is-only-the-beginning/) adds anything new.
   Part at fault: writer.
   How serious: should be mended.

7. Missing events a principal would expect:
   - (a) On 18 September 2026 the PUCT adopted the SB 6 large-load interconnection rule (16 TAC 25.194, project 58481), with $50,000 per MW security before an ERCOT study. White & Case: https://www.whitecase.com/insight-alert/puct-sets-financial-commitments-data-center-interconnection-governor-pauses-permit. This is the central Texas rule on how a large load gets a connection. The report cites a page on it (S229) only to define "large load".
   - (b) Alphabet's USD 4.75 billion purchase of Intersect, to build power alongside its datacenters and bypass the queue. Announced 22 December 2025, closed 10 March 2026 (https://techcrunch.com/2025/12/22/alphabet-to-buy-intersect-power-to-bypass-energy-grid-bottlenecks, https://www.clearygottlieb.com/news-and-insights/news-listing/alphabet-completes-4-75-billion-acquisition-of-intersect-power).
   - (c) Giga Energy's USD 465 million Series B of 9 December 2026: USD 155 million equity led by CIV plus USD 310 million debt, at USD 1.93 billion. Giga makes transformers and switchboards. The Capital paragraph cites it (S137, S138), but it has no row in either table.
   Part at fault: search and writer (selection).
   How serious: should be mended.

8. Words: "2026-12: Public Utility Commission of Texas Staff will present a recommended adoption order for a standard large load interconnection agreement at an open meeting in December 2026; comments on the proposal were received on August 11, 2026."
   What is wrong: This is a plan taken from a filing of 22 September (S149), listed as something that changed. Nothing says it happened. It also appears twice (Policy and Timing).
   Part at fault: writer and checks (a future-tense item in "what changed").
   How serious: should be mended.

9. Dates taken from article dates, not event dates:
   - "2026-07: Brookfield expanded its partnership with Bloom Energy". It was announced 30 June 2026 (https://lasvegassun.com/news/2026/jun/30/brookfield-and-bloom-energy-expand-ai-infrastructu/).
   - "2026-10-14: Oregon Governor Tina Kotek ordered". Her letter was dated 9 October and made public 13 October (https://www.opb.org/article/2026/10/13/oregon-data-centers-technology-amazon-tina-kotek/).
   - "2026-11-04: Democrat Gina Hinojosa won". The election was 3 November.
   - VoltaGrid "2026-05-12". Announced 11 May (Blackstone release).
   - Heron Power "2026-02-19". Announced 18 February (GlobeNewswire).
   Part at fault: checks (event date versus publication date).
   How serious: minor.

10. Weak or broken references. A careful investor would distrust these:
    - The Definition rests on vendor marketing: S152 (Hanwha Data Centers blog), S201 (Eaton product page), S157 (gr1d.us).
    - The JLL Northern Virginia figure is cited through a recruitment agency's blog (S162, Spencer Ogden), not JLL.
    - Bloom's row leans on S43, a Zacks "Bull of the Day" stock-promotion piece.
    - "The pause was still in force" leans on S148, a Yahoo Finance video speculating on which miners may be approved.
    - The ERCOT queue figure comes from S218 (aixenergy.io).
    - S47's URL is broken ("https://www.datacenterdynamics.com/en/news/or/").
    - S12, an article on the LS Power divestiture, is cited for the Calpine close.
    Part at fault: search (source ranking) and checks (URL validity).
    How serious: should be mended.

11. Words: "Among the public money found are USD 26.5 billion in Department of Energy loan guarantees ... [S104, S105, S113, S114, S117, S137, S138, S21, S23, S24, S26, S40, S47, S51, S53, S90, S91, S94]".
    What is wrong:
    - Eighteen sources support one sentence about one Southern Co. loan. Among them are the Duane Arnold restart, TAR, Heron, Giga Energy and an Oracle Michigan story: a citation dump.
    - The grammar is awkward.
    - The office is the Office of Energy Dominance Financing, not "Office of Energy Dominance".
    Part at fault: writer and checks (citations must support the sentence).
    How serious: minor.

12. Words: Risk row "Equipment lead times and financing of onsite power | Substation transformer lead times exceed 160 weeks. | (empty)".
    What is wrong: The "Not known" cell is empty, and the financing named in the title is never addressed. Turbine and engine lead times, the gate for the behind-the-meter route the report covers, are absent.
    Part at fault: checks (empty cell) and writer.
    How serious: should be mended.

13. Words: Terms, "Time to power: The end-to-end duration for a utility to plan, approve and deliver grid capacity to a new large load."
    What is wrong: This contradicts the Definition and the in-scope onsite generation, and it restates the niche. Other problems in Scope:
    - "Large load" is defined only by the Texas 75 MW threshold.
    - Out of scope gives "18 to 24 months" without a source.
    Part at fault: writer.
    How serious: minor.

14. Words: "Stage: not clear from the sources."
    What is wrong: This says nothing a reader can use (filler). The Timing block then repeats the June queue count.
    Part at fault: writer.
    How serious: minor.

15. Words: "In Northern Virginia, the world's largest datacenter market, the wait for a grid connection rises to seven years". Also the reference titles "Constellation to Sell 4.4 GW of PJM Gas Power Assets..." (S12) and "Adding 190 Megawatts of Nuclear Capacity at Calvert Cliffs" (S92).
    What is wrong: These are figures from the PJM footprint. None is PJM's own data, so they are probably allowed, but the owner should rule.
    Part at fault: checks.
    How serious: minor.

16. Words: "Five grid operators filed proposals on November 13 and 16".
    What is wrong: FERC ordered six (PJM, MISO, SPP, CAISO, ISO-NE, NYISO). Hogan Lovells on 24 November reports six filings (https://www.hklaw.com/en/insights/publications/2026/11/rtos-isos-answer-fercs-large-load-orders), and SPP's deadline was later. I could not confirm SPP's filing in the docket, so "five" may be stale.
    Part at fault: search.
    How serious: minor.

17. Stilted wording a partner would wince at:
    - The double punctuation in 'a seat at the table.".'.
    - "(month)" used as a unit label on annual series.
    - "Behind-the-meter supply is at first large projects".
    Part at fault: writer.
    How serious: minor.

## 3. Company and capital rows

Company rows:
- Constellation Energy (CEG, public): right. The DOE conditional commitment of up to USD 5 billion for uprates was announced 27 October 2026 (https://www.ans.org/news/article-8523/constellation-to-get-up-to-5b-doe-loan-for-planned-uprates/).
- Vistra (VST, public): right. It signed Meta 20-year PPAs in January 2026. Luminant signed a 20-year PPA of up to 207 MW with New Era on 21 September 2026 (https://datacenterdynamics.com/en/news/new-era-signs-20-year-gas-ppa-with-vistra-subsidiary-to-power-250mw-data-center-in-ector-county-texas).
- Bloom Energy (BE, public): right. Oracle's deal of up to 2.8 GW is confirmed (DCD). Brookfield is a financier rather than a customer, a minor point.
- Applied Digital (APLD, public): status right. Base Electron's 1.2 GW gas-fired plant near Center, North Dakota is confirmed (https://magica.com/news/applied-digital-steam-power-north-dakota-ai-campuses). The PPA date of "4 October 2026" could not be verified.
- Georgia Power and Alabama Power (subsidiaries of Southern Co.): right. USD 26.5 billion closed 25 February 2026 (https://www.energy.gov/articles/energy-department-lowering-electricity-costs-georgia-and-alabama).
- GridCARE (private): right. Series A of USD 64 million, 14 May 2026, Sutter Hill led with John Doerr as co-lead per the release (https://www.businesswire.com/news/home/20260514546216/en/).
- Emerald AI (private): right. Series A of USD 150 million at USD 1.05 billion, 25 August 2026, co-led by Energize Capital and DCVC (https://siliconangle.com/2026/08/25/data-center-power-startup-emerald-ai-raises-150m-at-1-05b-valuation/).
- ThinkLabs AI (private): right. Series A of USD 28 million, 31 March 2026, led by EIP. It was spun out of GE Vernova in April 2024 (GlobeNewswire).
- TAR (private): right. Series A of USD 120 million at USD 1 billion post-money, 10 September 2026, led by Spark Capital (https://thenextweb.com/news/tar-120m-series-a-1bn-spark-capital-off-grid-ai-power).
- VoltaGrid (private): right. USD 1 billion (USD 775 million primary, USD 225 million secondary) from Blackstone Tactical Opportunities and Halliburton (https://www.blackstone.com/news/press/voltagrid-announces-1-billion-strategic-equity-investment-from-blackstone-and-halliburton/). It was announced 11 May, not 12 May, and was expected to close mid-2026.
- Heron Power (private): right. Series B of USD 140 million, co-led by a16z's American Dynamism Fund and Breakthrough Energy Ventures (https://www.globenewswire.com/news-release/2026/02/18/3240170/0/en/Heron-Power-Raises-140-Million). It was announced 18 February, not 19 February.

Capital rows:
- TAR, 2026-09-10: right.
- Emerald AI, 2026-08-25: right.
- GridCARE, 2026-05-14: right.
- VoltaGrid, 2026-05-12: right, except the date is one day late (11 May).
- ThinkLabs AI, 2026-03-31: right.
- Heron Power, 2026-02-19: right, except the date is one day late (18 February).
- Georgia Power and Alabama Power, 2026-02, USD 26.5 billion: right.

Missing companies (a weakness, not a failure):
- GE Vernova: gas turbine supply, partner on Chevron's Project Kilby, investor in Emerald AI and ThinkLabs.
- Chevron: Project Kilby, 2.67 GW behind the meter for Microsoft. It appears in the events but not among the companies.
- Giga Energy: USD 465 million Series B on 9 December 2026, cited but not listed.
- Intersect: now Alphabet's.

## 4. What a principal would still want

- A number on the niche itself: how long a large load waits today to be energized, by grid or utility (ERCOT Batch Zero, Dominion, Georgia Power), and whether that wait is shortening.
- The supply side of the bypass route: turbine and engine lead times and slot holders, and what behind-the-meter power costs against waiting for the grid.
- Which approaches have actually energized load and how fast: bridging power, flexible connection, co-location. These should be compared, not ranked.

## 5. What is strong (keep it through the mend)

- Every company and capital row is right on status, amount and lead. The status column is clean, and no listed company is given a venture round.
- The report is current to the day. The 10 December Batch Zero result, BAAJA (signed 3 December), Hinojosa's win and the Denton moratorium (1 December) are all real and correctly stated.
- The open questions are concrete and tied to dated pending decisions, and the tone stays neutral throughout.
