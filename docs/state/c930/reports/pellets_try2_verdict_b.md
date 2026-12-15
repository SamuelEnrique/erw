# Verdict B: US wood pellet production for export (c930-pellets-try2)

NOT YET. Score 4 out of 10 for "I would forward this to a partner".

Reader: second agent, 15 December 2026. Note on method: this session's web search budget was already spent when I began, so no search engine was used. I checked by reading the primary pages directly: the report's own sources and the companies', SEC EDGAR, EIA, gov.uk, European Commission and DUKES pages. Every company row, capital row, policy line and twelve-month event was checked against its page. For events and companies the report may have left out, I could only use the pages I read and what I already know. Those points are marked "not verified this session".

## The seven bar lines

| Bar line | Pass or fail | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | US-made wood pellets sold abroad, with plants, ports and foreign buyers in scope and domestic pellets out of scope: clear and bounded. |
| 2. Trends: real number, real series, source | Fail | Trend 1's title, "edged up over the year", is reversed by EIA's newest month: September 2026 USD 203.47 against September 2025 USD 212.82, down 4.4%. The chart stops at May 2026. Trend 2 counts every US pellet plant, heating pellets included, not export production. There is no export volume chart. |
| 3. Companies and rounds right | Fail (narrow) | Statuses and both capital rows check out against SEC filings. But Fram's status is "Not stated", Drax's row credits its US business with third-party sales that its own page attributes to British Columbia, and three makers, one of them minor, leave most of the 13.2 million ton capacity unnamed. |
| 4. Last twelve months | Pass (narrow) | All five events are real and dated right. All five are about Drax or the UK. The report leaves out the Drax segment change in its own source S114, the EU's 4 May 2026 EUDR simplification review and the fall in the export price after July. |
| 5. Open questions | Pass (narrow) | Drax after 2031 and the UK common sustainability framework are real open questions. The third, "who buys US pellets beyond the UK", is answerable from US Census export data by destination. The biggest real question is not asked: who absorbs the non-Drax US supply from April 2027. |
| 6. Neutral | Pass | It states and compares, and never picks a winner or recommends. |
| 7. None of the forbidden items | Fail (minor) | There is no projection drawn as data, no market-report mill, no pitchbook, no battery or storage trend and no held-grid figure. There are template filler lines (quoted below). |

## Faults, most serious first

1. **The headline trend runs the wrong way on the newest data, and the report cites that data.**
   - Exact words: "Pellet export price edged up over the year, under its peak" and "US wood pellet exports sold at an average of USD 205.71 per short ton in May 2026, USD 2.35 (1.2%) more than in May 2025 ... In September 2026, exports took 0.86 million of the 1.03 million tons".
   - What is wrong: the chart and the price stop at May 2026 because the ERW table was "retrieved 21 October 2026". The same Fact then quotes September 2026 sales from S101, which the report read on 15 December. EIA's own page and its Table 8 give the September 2026 export price as USD 203.47. June to September 2026 were 209.46, 210.91, 203.25 and 203.47. The report's own listed value for September 2025 is 212.82, so the price fell USD 9.35 (4.4%) year on year to the latest month. One Fact uses two different end months, and the title's direction holds only at the stale endpoint.
   - What is true: https://www.eia.gov/biofuels/biomass/ (release of 14 December 2026, latest month September 2026) and https://www.eia.gov/biofuels/biomass/csv/EIA_63C_Table_8.csv.
   - Part at fault: checks. No check compares a chart's last period with a newer value on the cited source page, or catches a Fact that mixes two months. The table's refresh is also stale (21 October data in a 15 December report).
   - How serious: blocks showing. A partner who clicks S101 sees a lower price on the first screen.

2. **Trend 2 charts a neighbouring subject, and the core measure of the niche is missing.**
   - Exact words: "the count takes in every plant in EIA's monthly survey, whether it sells at home or abroad".
   - What is wrong: the niche is production for export. A count of 74 plants, mostly small heating-pellet mills, says little about export capacity, which sits in about twenty large Southern mills. The plant count also moves on survey-frame changes: it went 71 to 74 between April and May 2026. EIA publishes export tons every month in the same table (Table 8: 857,856 tons in September 2026, about 7.09 million tons from January to September 2026). The UK import series by origin is in DUKES 6.6, which the report already cites, but it is not charted. A principal expects the export volume chart first.
   - Part at fault: writer, in choosing the series. Checks should also have refused the series once the writer conceded it is not export-specific.
   - How serious: blocks showing. With fault 1, neither trend gives a correct, on-niche picture.

3. **A "not known" that a public document answers, which overstates the EUDR risk.**
   - Exact words: "Not known: The risk class the regulation's country benchmarking (high, standard or low) gives the United States".
   - What is true: the Commission's country classification list places the "United States of America" in the "low risk category". Only Belarus, North Korea, Myanmar and Russia are high risk. The benchmarking rests on the Implementing Act of 22 May 2025, which the EUDR page itself lists. Low risk means simplified due diligence for US-origin wood, which changes how heavy the third risk row is. The row also leans on Enviva's 10-K, filed October 2024, before both EUDR amendments. Source: https://green-forum.ec.europa.eu/nature-and-biodiversity/deforestation-regulation-implementation/eudr-cooperation-and-partnerships/country-classification-list_en
   - Part at fault: search (the classification list was not fetched). Checks: rule C30, "no 'not known' a passage answers", only works on passages that were fetched.
   - How serious: should be mended. A wrong "not known" on a regulation that applies from 30 December 2026 makes the risk table untrustworthy.

4. **The open question on buyers is answerable from public data.**
   - Exact words: "Who buys US pellets beyond the UK, and under what support? EIA withholds destination countries and ports to protect respondents' data".
   - What is wrong: EIA withholds destinations, but US Census foreign trade statistics publish wood pellet exports (HS 4401.31) by destination country every month, and USDA FAS republishes them. The report also has both halves of the UK share in hand, the UK's 7.23 million tonnes from the US in 2025 (DUKES 6.6) and EIA's monthly export tons, yet never puts them together. Mind the unit difference when it does: short tons against tonnes.
   - Part at fault: search (no trade-statistics source); writer (did not compare the two figures it holds).
   - How serious: should be mended.

5. **The step-down in UK demand from April 2027, the central fact of this market, is never made visible.**
   - Exact words: "Support under Drax Power Station's new contract covers generation up to a collar of 6 TWh a year from April 2027", and in the twelve-month list "Drax said future demand from Drax Power Station is covered by its US Pellet Production business".
   - What is wrong: the report never sets the 6 TWh collar beside Drax Power Station's recent output. From memory, not re-read this session: the government's February 2025 statement on the bridging deal said subsidised output would be roughly halved. Without that comparison a reader cannot see the size of the step-down.
   - The report also never says what follows from its own two quotes: if Drax's US mills cover the station's future demand, third-party US pellets lose much of their largest UK outlet. Stating that comparison is neutral, not a pick.
   - Next to these, "Drax said it had substantively contracted all the external biomass volumes Drax Power Station needs" reads as a contradiction ("covered by US Pellet Production" against "external volumes"). The writer never reconciles the two.
   - Part at fault: writer.
   - How serious: should be mended. This is the comparison a principal would forward the report for.

6. **The Drax row attributes Canadian third-party sales to the US business.**
   - Exact words: "ships through the ports of Baton Rouge and Mobile to Drax Power Station in the UK, and sells pellets to other customers in Europe, North America and Asia" [S110]. Also in Sub-segments: "Pellet plants: mills in the US South ... [S104, S110]".
   - What is true: S110 (https://www.drax.com/what-we-do/pellet-sales/) speaks of "our network of inter-connected mills in the heart of B.C.'s forests" and export terminals at Vancouver and Prince Rupert. Drax's results for full-year 2025 (26 February 2026) say Drax Power Station's future demand is covered by the US Pellet Production business. On 23 November 2026 Drax combined its US South operations with Drax Power Station into one "Biomass Operations" segment, which suggests the US mills now serve the station.
   - Part at fault: checks (a claim matched to its cited page); writer.
   - How serious: should be mended.

7. **Company coverage is thin, and one row gives no status.**
   - Exact words: "Fram Renewable Fuels, a maker based in Georgia whose owners are not stated", Status "Not stated".
   - What is wrong: Fram, about 120,000 metric tons a year by its own page, is perhaps 1% of US capacity, yet it is the only third company. The reader cannot tell who holds the rest of EIA's 13.2 million tons. The status of an LLC with no listing should read "Private" (owner not disclosed), not "Not stated".
   - Missing makers: I could not search for them this session. From memory, not verified: Highland Pellets (Pine Bluff, Arkansas) is one a principal would expect to see checked.
   - Missing buyers: the station owners abroad (EPH's Lynemouth, which is named only in Policy; MGT Teesside; RWE and Orsted on the Continent) and the Japanese trading houses that hold US offtake contracts. Buyers are in scope by the report's own definition.
   - Part at fault: search.
   - How serious: should be mended. Not a failure by itself, because the niche can be understood from Drax and Enviva.

8. **The Capital section holds nothing from the window and nothing a venture investor would call a round.**
   - Exact words: "The rows hold one financing, Enviva's: as its Chapter 11 plan took effect on 6 December 2024".
   - What is wrong: both rows are right (see below), but both are a year outside the window and are a bankruptcy restructuring. The section should say plainly that no venture, growth or M&A financing was found from December 2025 to December 2026, if that is the finding. Listing the debt-for-equity exchange as a second row is padding; it belongs in the first row's note.
   - Omitted: the same 13D shows an AIP fund, A-ENV Funding LP, holding 32,230,491 common units, 43.0% of Enviva. That is the fact a principal wants in the Enviva company row, where the report names no owner.
   - Omitted: Drax's paused Longview pellet project, a US export plant in Washington State, which the report mentions only inside a Canadian impairment clause.
   - Part at fault: writer (search for in-window deals, if none were sought).
   - How serious: should be mended.

9. **Units are mixed with no warning.**
   - Exact words: "0.86 million of the 1.03 million tons", "13.2 million tons a year" (EIA short tons) beside "7.2 million tonnes", "4.2 million tonnes" (metric), "5.0 million metric tons" and "120,000 metric tons".
   - What is wrong: a reader comparing US capacity with UK imports is off by about 10%.
   - Part at fault: writer.
   - How serious: minor.

10. **Template filler and machine-made lines.**
   - "Liquid biofuels such as ethanol and cellulosic fuels: other products, governed by the Renewable Fuel Standard and the clean fuel production credit." No reader would confuse pellets with ethanol. This is a biofuels template leaking in.
   - "In scope: The export price and the plant count the US Energy Information Administration (EIA) reports each month": the scope is defined by the tool's available series.
   - "The companies are pellet makers: Drax, ... Enviva, ... and Fram Renewable Fuels, a maker based in Georgia whose owners are not stated." This restates the table.
   - "Stage: deploying at scale": a startup-stage label put on a fifteen-year-old commodity export trade facing a subsidy step-down in 2027 and a contract end in 2031.
   - Part at fault: writer.
   - How serious: minor, but a partner would wince at the first and the last.

11. **Trend 1 cites a low that may be an artifact.**
   - Exact words: "the low was USD 116.53 in September 2017".
   - What is wrong: the 2016 values the report lists run from 145 to 156, and the series has 12 withheld months out of 125. A single month 25% below its neighbours may reflect EIA withholding a large exporter's data that month. I could not verify the value (EIA's current Table 8 covers 2026 only). The USD 244.19 peak (September 2022) and the May 2025 value were not checked either.
   - Part at fault: checks (an outlier flag on extremes quoted in a Fact).
   - How serious: minor.

12. **Old evidence carries current claims.**
   - Exact words: "Enviva produced about 5.0 million metric tons of wood pellets in 2023" and "Enviva's last annual report, filed in October 2024, names its customers only by country".
   - What is wrong: the Timing evidence and the buyer description for 2026 rest on a 2023 fiscal-year filing. Drax's "record 4.2 million tonnes" is North American, Canada included, not US.
   - Part at fault: writer. It should label the age and geography in the sentence, or drop the line.
   - How serious: minor.

## Company and capital rows

**Companies**
- **Drax Group plc, LSE: DRX, Public.**
  - Status and ticker: right.
  - Plants: right. drax.com/about-us/where-we-operate/ lists LaSalle (commissioned 2017), Amite (2015), Morehouse (2015), Aliceville (2022) and Demopolis (2022).
  - Ports Baton Rouge and Mobile: right.
  - "Sells pellets to other customers in Europe, North America and Asia" as a US activity: wrong. That page covers the B.C. business (fault 6).
  - Latest round "not applicable": right.
- **Enviva, LLC, Private.**
  - Status: right. EDGAR shows Form 25-NSE on 11 October 2024, Form 15-12G on 21 October 2024, and the name Enviva, LLC since 9 December 2024. Emergence on 6 December 2024 matches its press release.
  - Ten plants and six ports: right per envivabiomass.com (Ahoskie, Cottondale, Epes, Greenwood, Hamlet, Lucedale, Northampton County, Sampson County, Southampton County, Waycross).
  - Latest round: right (see the first capital row). The row omits the AIP fund's 43.0% holding.
- **Fram Renewable Fuels, LLC.**
  - About 120,000 metric tons, founded 2005, Hazlehurst, Georgia: right (framfuels.com/about, and the mailing address on the home page).
  - Two mills, Appling County Pellets and Hazlehurst Wood Pellets: right (named on the home page).
  - "Founded ... to supply Europe's industrial pellet market": could not verify.
  - Status "Not stated": weak. It is privately held; the owner could not be verified.

**Capital**
- **2024-12-06, Enviva rights offering, USD 92.3 million, Lightship Capital III LP (AIP-affiliated): right.** The Schedule 13D of 13 December 2024 records 13,070,810 shares at USD 7.06, made up of a USD 90.6 million subscription and a USD 1.7 million backstop. It calls AIPCF VIII a fund "affiliated with the private equity firm commonly known as American Industrial Partners".
- **2024-12-06, USD 124.5 million of DIP principal taken as shares: right.** The same 13D records 17,648,499 shares "in lieu of repayment of $124.5 million in aggregate principal amount of DIP Loans and Notes".

**Twelve-month events and policy lines checked**
- **Twelve-month events, all right:**
  - 2026-11-23: c.2 TWh of merchant generation in summer 2027 (S114, dated 23 November 2026).
  - 2026-09-17: external volumes "substantively contracted".
  - 2026-07-30: FCA investigation closed with no action, covering the 2021 to 2023 annual reports.
  - 2026-03-04: procedural review attached; gov.uk change history, page corrected 10 December 2026.
  - 2026-02-26: GBP 337 million impairment on Canada and Longview, and US Pellet Production covering demand.
- **Policy lines, all right:**
  - Drax contract for difference, 5 November 2025: GBP 109.90 per MWh in 2012 terms, April 2027 to March 2031, 6 TWh collar.
  - Lynemouth, 9 July 2026: 27% load-factor cap and 100% sustainable sourcing.
  - EUDR second amendment, 19 December 2025, applying from 30 December 2026.
- **DUKES figures, all right:** US to UK 7,231,033 tonnes in 2025 and 6,939,329 in 2024, of 9,765,901 from all countries; plant biomass generation a record 27.8 TWh in 2025.

## What a principal would still want

1. US export tons over time with the destination split (Census HS 4401.31), the UK's share, and an explicit sizing of the UK demand step-down from April 2027 against Drax's own US supply.
2. Who holds the 13.2 million tons of capacity: each export mill's owner, status (operating, idled, closed) and offtake tenor, including Enviva's controlling holder (AIP fund, 43%).
3. Any deal, plant sale or distressed transaction from December 2025 to December 2026, or a plain line that there was none.

## What is strong, keep it through the mend

1. The sources are primary and checkable: EIA, SEC 13D and EDGAR, DUKES, gov.uk, the European Commission and Drax's own results. Every figure and date I checked against them matched.
2. Enviva's restructuring is told precisely and honestly: new cash versus debt exchanged for shares, "not new money".
3. The Policy and Risk lines are specific to this niche and stay neutral: the 6 TWh collar and merchant generation above it, Lynemouth's 27% cap, RED III's 7.5 MW threshold and its ban on electricity-only support, and EUDR timing.
