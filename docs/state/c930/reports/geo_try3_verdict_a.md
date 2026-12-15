# Verdict A: Geothermal power in the US (geo_try3), read 15 December 2026

How I checked: web search was loaded, but the session's shared search budget ran out after a few queries. I verified mostly by reading the primary pages directly: SEC EDGAR filings, the companies' own releases, energy.gov, the ARPA-E project list, EIA's Electric Power Monthly, Interior and BLM pages, Utility Dive and Power Technology. The Federal Register page for the IRS notice refused automated reading, so I could not check that Policy line.

**NOT YET. Score 6 of 10.**

## The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Clear definition; scope says what is in and what is out (heat pumps, direct use, brine lithium); four sub-segments, each sourced. |
| 2. Trends: real number, chart from a real series, source | pass, narrowly | Every figure I could check equals the listed values and EIA's own tables. But trend 3's title rests on a September 2026 figure that is not on its chart, and all three trends describe the same flat legacy fleet. |
| 3. Companies and rounds right | fail | Sage Geosystems has status "Not stated" and round "not disclosed", though it is private with a Series A on record. XGS's round is given as "not disclosed" (it was USD 13 million, March 2025). Zanskar's latest round is given as a credit facility. Quaise's lead is missing. Mazama Energy and its USD 135 million round are missing. |
| 4. Last twelve months | pass, with gaps | Every dated event I checked is real and dated right. Missing: Mazama's USD 135 million (September 2026), the 2026 BLM geothermal lease sales (two of the largest in BLM's history) and three capital events the report itself holds. |
| 5. Open questions | pass | Four specific, sourced questions of this market: cost per kW, how much contracted MW gets built, how much leased land holds a deliverable resource, and whether superhot works. What buyers pay per MWh is not asked. |
| 6. Neutral | pass | It states and attributes ("which Fervo calls ...") and never picks a winner. |
| 7. None of the forbidden items | fail (minor) | No projection drawn as data, no report mill, no pitchbook, no storage trend and no figure from a held grid. Two filler sentences: "Stage: not clear from the sources." and the opening sentence of Companies. |

## Faults, most serious first

1. **Sage Geosystems row wrong.** Report: Status "Not stated", Latest round "not disclosed", source S128 (Sage's homepage). What is true: Sage Geosystems Inc. is a privately held Delaware company in Houston. Its Form D filings on SEC EDGAR (CIK 2012554, a D of 23 February 2024 and a D/A of 9 September 2024) record a Rule 506(b) private equity offering with USD 44,807,626 sold, first sale 21 December 2023. Its Series A, USD 17 million led by Chesapeake Energy, was announced on Business Wire on 15 February 2024 (businesswire.com/news/home/20240215518846). The homepage it cites says nothing about status or funding. Tool at fault: search (it read the homepage, not EDGAR or a release) and checks (a company row with status "Not stated" should not pass). **Blocks showing.** A reviewer who knows the space sees it at once.

2. **XGS Energy "Latest round: not disclosed" is wrong.** XGS announced USD 13 million of new financing on 26 March 2025 (Business Wire 20250326123552; new investors included Aligned Climate Capital, ClearSkyClimateIC and WovenEarth Ventures), after a USD 20 million Series A extension in 2024. The row even names some of these investors without the round. Tool at fault: search (a round query for each company) and checks (a row that names investors but gives no round contradicts itself, and a check can catch that). **Blocks showing**, together with fault 1.

3. **Mazama Energy is missing** from Companies, Capital and the last twelve months. On 17 September 2026 Mazama announced USD 135 million, an oversubscribed Series B led by Centaurus Capital and Doerr, with ConocoPhillips, Shell Ventures, Khosla Ventures and Gates Frontier (TechCrunch, 17 September 2026; OPB, 22 September 2026; Canary Media). The money is for superhot EGS at Newberry Volcano, Oregon, where Mazama reported 331 °C in 2025. It is the second-largest venture round of the year in this niche, and it is in a sub-segment the report names ("Superhot"). A partner's first question would be "where is Mazama?". Tool at fault: search (it should look for companies in each named sub-segment). **Should be mended, close to blocking.**

4. **Zanskar's "Latest round" is debt.** Report: "Development Capital Facility, USD 40 million, April 2026, co-led by Just Climate and Spring Lane Capital". That is a non-recourse revolving credit facility, not a round. The latest equity round is the Series C, USD 115 million, 21 January 2026, led by Spring Lane Capital (Zanskar's own release, which the report cites as S121). Tool at fault: writer (the column should give the latest equity round, or be renamed "latest financing" and name both). **Should be mended.**

5. **Quaise's Series B lead is missing.** Report: "Nabors Industries (USD 35 million of the round); other investors not named on the cited page". Prelude Ventures led the first close in July 2026, with JERA and Idemitsu Kosan. Nabors joined at the final close in August (Power Technology, 28 August 2026; ThinkGeoEnergy, 27 August 2026). The tool read only Quaise's PPA release. Tool at fault: search (one more page about the round itself). **Should be mended.**

6. **Trend 3's title is not on its chart.** The title "Geothermal capacity factor rose in September 2026 against September 2025" heads a chart that ends in December 2025. The Fact then opens with December 2025 against December 2024 (68.7% against 68.8%, flat). The September figures are right: EIA EPM Table 6.07.B, released 24 November 2026, gives 70.4% and 63.9%. That table also gives every month of 2026 to September (73.4% in January, 72.5% in February ...), so the chart could have carried them. A one-month year-on-year change in a seasonal series is not a trend. Two of the Fact's figures, 73.7% (November 2023) and 60.4% (July 2024), fall in the elided values ("...: ...") and cannot be checked against them. Tool at fault: checks (a figure in a title must appear on the chart) and writer. **Should be mended.**

7. **The three trends are one identity.** Generation, capacity and capacity factor of the hydrothermal fleet (generation is roughly capacity x factor x hours) say the same thing three times: flat. What changed in the niche this year has no trend: the first EGS plant reaching commercial operation, 1,054 MW of binding PPAs at Fervo, a USD 2.2 billion IPO and record BLM lease bids. A principal reads three flat charts next to a busy timeline, and the report never says how they fit together. Tool at fault: search (series selection, for example BLM geothermal lease receipts or acres by year, or next-generation MW under contract by year) and writer. **Should be mended.**

8. **The last twelve months leaves out events that matter, some of them in the report itself.**
   - Zanskar's Series C (21 January 2026), Ormat's convertible notes (18 March 2026) and Quaise's Series B (August 2026) are in Capital but not in the timeline.
   - Sage's selection of Ormat's Blue Mountain plant (22 September 2026) is only in a company row.
   - The 2026 BLM lease sales are absent everywhere:
     - New Mexico, June 2026: USD 16.5 million, the second-highest-grossing sale in BLM history.
     - Utah, 19 August 2026: USD 24,706,280 for 72,398 acres, with records for highest parcel bid (USD 4,168,725) and highest per-acre bid (USD 1,207) (Interior press release, doi.gov).
     - Nevada, October 2026: USD 4.83 million for 186,641 acres, about half of 2025's USD 9.4 million, with Ormat the largest bidder (about USD 2.3 million for 20,263 acres) (Utility Dive, 21 October 2026).

   The lease sales bear directly on the report's third open question, about leased land. Also, DOE's September selections named Fervo (an EGS field test in Elmore County, Idaho, and exploration drilling in Humboldt County, Nevada) and Quaise (an EGS field test at Newberry) as leads (energy.gov pilots page, S123). Their rows do not say so, while Zanskar's and Invenergy's rows do. Tool at fault: search (lease sales) and writer (the timeline should draw from Capital and the company rows). **Should be mended.**

9. **"Stage: not clear from the sources."** This is filler, and the paragraph under it contradicts it by stating the stages plainly: hydrothermal running since 1982, EGS at its first commercial operation on 30 September 2026, superhot at research selections. Tool at fault: writer, and checks (catch a "not clear" stage line followed by evidence that settles it). **Should be mended.**

10. **Repetition.**
    - Ormat's December offering appears four times: the Capital paragraph, the Capital table, the Ormat row's date and the timeline.
    - The University of Utah selections appear four or five times: the Capital paragraph, two Capital rows, Risks and a company row.
    - Quaise's Google contract appears four times.

    A public university gets a company row and two capital rows, so the tables give a grantee more room than the venture-backed companies. Tool at fault: writer. **Should be mended.**

11. **Policy pads.** "2026-06-01 Internal Revenue Service ... Sets 2026 inflation factor at 2.0570; section 45(b)(1) phaseout does not apply to geothermal electricity". Section 45 covers facilities that began construction before 2025, so this annual notice tells an investor in new plants nothing (I could not open the page to check the figure). What is missing is BLM Instruction Memorandum 2026-004, "Promoting Annual Competitive Geothermal Lease Sales", with the sale results. The OBBBA line and the BLM categorical exclusion do help. Tool at fault: search and writer (a relevance rule for policy items). **Minor to should be mended.**

12. **Meta is missing as a buyer.** Google has a row, but Meta, which has a 150 MW agreement with XGS in New Mexico (S130, cited in the report), has none. Tool at fault: writer. **Minor.**

13. **The Calpine capital row is hard to read.** Its amount reads "50,000,000 newly issued Constellation Energy Corporation shares and USD 4.50 billion in cash minus Company Expenses". That is right per the 8-K, but it is the lawyers' wording copied out, with no total value, and nothing says that the deal buys a mostly gas-fired fleet with The Geysers inside it. A partner would wince. Tool at fault: writer. **Minor.**

14. **A seller's definition sits beside data that contradict it.** The report defines "Firm energy resource" as one that "typically has a capacity factor above 75%" (from Fervo's prospectus). Trend 3 shows the US fleet between 60.4% and 73.7% in every month shown. Read together, the report's own term says the US geothermal fleet is not firm, and the report never remarks on it. Either drop the 75% or note the gap. Tool at fault: writer. **Minor.**

15. **"Private investors" is the wrong word.** The Capital paragraph says "The largest financings from private investors are Fervo Energy's initial public offering ... Ormat Technologies' share offering". An IPO and a listed company's offering are public-market raises. Tool at fault: writer. **Minor.**

16. **Trend 1 uses an arbitrary comparison year.** "Down 290 thousand MWh (1.8%) from 15,918 in 2015" compares with a year chosen for no stated reason. Tool at fault: writer. **Minor.**

17. **The XGS agreement with CC Power is not a PPA.** Open question 2 counts XGS's 115 MW with California Community Power among the "contracts". XGS's own release calls it a Geothermal Exploration, Offtake, and Development Engagement (GEODE) agreement, not a PPA. Tool at fault: writer. **Minor.**

18. **Homepages are cited for dated claims.** S128 (Sage's homepage) and S134 (Invenergy's homepage) are used for dated facts, and a homepage changes. Tool at fault: checks. **Minor.**

## Company and capital rows

Companies:
- Ormat Technologies (NYSE: ORA, public): right. Its Q3 2026 release (S109) and its 8-K of 8 December 2026 were read.
- Fervo Energy (Nasdaq: FRVO, public): right. Listed 13 May 2026 and closed 14 May (8-K). First GeoBlock at commercial operation 30 September 2026, 33 MW net (S105). Q3 figures (36 MW, 466 MW, 1,054 MW, about USD 7,000 per kW) match S106.
- Calpine (subsidiary): right. A wholly owned subsidiary of Constellation since 7 January 2026 (Constellation 8-K).
- BHE Renewables (subsidiary of Berkshire Hathaway Energy): right, from what I know. I did not re-read its pages.
- Atlantica Sustainable Infrastructure (private, owned by Energy Capital Partners and co-investors): right, from what I know (the take-private closed in December 2024). I did not re-read its pages.
- NV Energy (subsidiary of Berkshire Hathaway Energy): right.
- Google (subsidiary of Alphabet): right. The Fervo 396 MW PPA of 1 September 2026 and the Quaise 50 MW PPA of 17 November 2026 were both read.
- Zanskar (private): status right. Latest round wrong in kind: the Series C, USD 115 million, January 2026, led by Spring Lane Capital, is the latest round; the April facility is debt.
- XGS Energy (private): status right. Latest round wrong: USD 13 million, March 2025 (Business Wire).
- Rodatherm (private): right.
- Quaise Energy (private): right on status, amount, month and Nabors' USD 35 million. The lead (Prelude Ventures) is missing.
- Sage Geosystems: wrong. It is private (Form D on EDGAR), and its Series A was USD 17 million in February 2024, led by Chesapeake Energy.
- Invenergy (private): right on status. I could not verify the 151,000 acres or the "nearly 20" projects.
- University of Utah (public university): right. The selections, amounts and partners match attheu.utah.edu (30 September 2026).

Capital:
- 2026-12-08 Ormat public offering, 7,117,438 shares at USD 84.30, about USD 592.9 million net, J.P. Morgan and Citigroup: right (8-K exhibit 99.2). The 30-day option on 1,067,615 more shares is not mentioned.
- 2026-11-12 XGS Energy, ARPA-E SUPERHOT, USD 3,000,000: right (ARPA-E project list PDF; eight lead teams, XGS among them).
- 2026-09-21 University of Utah, Dixie Valley West, up to USD 25 million, with Ormat and SLB: right.
- 2026-09-21 University of Utah, Cove Fort, up to USD 9.7 million, with Ormat: right.
- 2026-08 Quaise Series B, USD 180 million: right on amount, month and Nabors. Incomplete: Prelude Ventures led the first close, with JERA and Idemitsu Kosan.
- 2026-05-14 Fervo IPO, 80,500,000 shares at USD 27.00, about USD 2.174 billion gross: right (the 8-K counts the full 10,500,000-share option). The press figure of USD 1.89 billion is the base deal.
- 2026-04-16 Zanskar Development Capital Facility, USD 40 million, co-led by Just Climate and Spring Lane Capital: right.
- 2026-03-18 Ormat convertible notes, USD 725 million and USD 150 million, about USD 853.6 million net, about USD 285.9 million of 2027 notes repurchased: right.
- 2026-01-21 Zanskar Series C, USD 115 million, led by Spring Lane Capital: right.
- 2026-01-07 Calpine acquired by Constellation, 50,000,000 shares and USD 4.50 billion cash: right.
- 2025-12-10 Fervo Series E, USD 462 million, led by B Capital: right (Fervo's release).
- 2025-09-17 Rodatherm Series A, USD 38 million, led by Evok Innovations: right on amount, lead and investors. The release page carries no date; September 2025 agrees with what I know.
- Missing: Mazama Energy's Series B, USD 135 million, 17 September 2026, led by Centaurus Capital and Doerr.

Last twelve months, each line: Ormat 8 December, Quaise and Google 17 November, Fervo's commercial operation on 30 September, DOE on 21 September, Fervo and Google on 1 September, Fervo's IPO on 14 May, Zanskar and NV Energy on 8 May, XGS and CC Power on 11 April, and Calpine on 7 January are all right. For the ARPA-E line, the total and teams are right but the 12 November date was not checked (the ARPA-E page did not render). Sage is not one of the eight lead teams, so its 3 December "selection" is presumably as a member of a team; the report reports Sage's own claim correctly.

## What a principal would still want

1. What buyers pay: the price per MWh of the new geothermal PPAs (from NV Energy's IRP filings and the CPUC or CCA approvals), set against other firm power.
2. One trend on the new market itself, in place of two of the three fleet charts: BLM geothermal lease receipts or acres by year, or next-generation MW under contract by year.
3. The public marks: Fervo's and Ormat's market value since May 2026, set against the private rounds of Quaise, Mazama and Zanskar.

## What is strong (keep it through the mend)

1. The Capital table rests on primary documents (8-Ks, the 424(b)(4) prospectus, the companies' own releases), and every figure I checked matched, including Fervo's IPO with its option and Ormat's refinancing of its 2027 notes.
2. The Risks table is specific and testable. Each risk has a mechanism and a named unknown: the PUCN order, GeoBlocks 2 and 3 reaching commercial operation by 1 January 2027, selections that are not yet awards, the Dixie Valley PPA, and Google's 600 MW option under SB132.
3. The scope is sharp, with its exclusions stated, and the trend Facts equal EIA's own numbers. EPM Tables 1.1.A and 6.07.B, both read, give 12,126 against 11,613 thousand MWh, 70.4% against 63.9%, and 2,683.9 MW.
