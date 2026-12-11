NOT YET, 4/10

Verdict on run 20261211T231018Z-7aed9e (datacenter time to power), second reader A, 11 December 2026. Web search was available and used (about 30 searches). One page refused a fetch (citybiz.co, 403); the same facts were read from the company's GlobeNewswire release as the search returned it.

## 1. The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | A clear definition in elapsed-time terms, explicit in and out of scope, four usable sub-segments; marred only by an unsourced "18 to 24 months" and a scope line pointing at a Berkeley Lab comparison that is not in the report. |
| 2 | Every trend: real number, real series, source | Fail | The Facts equal the listed values and the series are real ERCOT data, but both measure how much power all approved large loads draw (demand, crypto miners included), not how long it takes to get power; both come from one table; trend 2 stops in June 2026. |
| 3 | Companies right, status and latest round | Fail (narrow) | All nine statuses are right and no listed company gets a venture round, but the Heron Power row's investors are wrong (and contradicted later in the report), VoltaGrid's latest round is stale, and Emerald AI's round was found and then dropped. |
| 4 | Last twelve months stated | Pass | Nearly every event is real and most are the ones that matter, up to 10 December; several are dated by the article rather than the event, and the Ratepayer Protection Pledge, Hinojosa's election, the Intersect close and the VoltaGrid close are missing. |
| 5 | Open questions named | Pass | Real and specific (ERCOT's pause, Batch Zero, the FERC filings, the Texas Legislature), not generic; but three of four are Texas procedure and none asks about the fast paths (flexible load, onsite generation equipment). |
| 6 | Neutral | Pass | It states and compares throughout; no winner is picked and nothing is recommended. |
| 7 | None of the banned items | Fail | A filler sentence ("Stage: not clear from the sources."), a broken sentence opening the Companies section, and two private-company data aggregators of the pitchbook kind as sources. No projection drawn as data, no market-size mill, no storage trend, no figure of a held grid. |

## 2. Faults, most serious first

1. The trends do not measure the niche.
   - Words: "### 1. Approved large loads' summed individual peaks rose across ERCOT reports" and "### 2. ERCOT: approved large loads' combined highest hour rose, then eased from its peak".
   - What is wrong: both series (observed_nonsimultaneous_peak_mw and observed_simultaneous_peak_mw from one ERW table) measure the power already drawn by every ERCOT large load approved to energize: datacenters and cryptocurrency mining sites together. That is demand, which the report itself puts out of scope ("Datacenter demand and market-size forecasts: They describe how much load is coming, not how long it takes to energize."). Neither series measures elapsed time, queue progress or the share of requests that reach power. The two charts are one subject told twice, and trend 2's last value is 19 June 2026, six months stale, so "eased from its peak" (4%) is an old reading. The arithmetic is right (5,115 / 3,489 = +47%; 3,675 / 3,441 = +7%; 3,675 is 4% below 3,846).
   - What is true: the report's own text holds the numbers that do bear on time to power (9,456 MW approved to energize against a queue of about 474 GW; transformer lead times over 160 weeks; ERCOT's 3 August pause on approvals to energize), but none of them is charted, and nowhere does the report say how many months a datacenter now waits for power.
   - Part at fault: search (series selection) and checks (the relevance gate passed a demand series for a time niche, and passed two trends from one table on one quantity).
   - Seriousness: blocks showing.

2. The Companies section opens with a broken sentence and a citation dump.
   - Words: ", a utility group (Southern Company), onsite and behind-the-meter power suppliers (Bloom Energy, VoltaGrid and TAR), datacenter developers ... [S105, S114, S137, S138, S171, S182, S188, S196, S202, S24, S286, S289, S292, S40, S41, S44, S51, S52, S53, S8, S90, S91, S92]".
   - What is wrong: the sentence has lost its subject and begins with a comma; it cites 23 sources, among them a stock-picking piece (S202, "Which Nuclear-Heavy Stock Is the Better AI-Power Bet?") and Emerald AI (S90, S91), which is not in the table. A partner sees this at a glance.
   - Part at fault: writer (template fill) and checks (no check for a sentence that starts with punctuation).
   - Seriousness: blocks showing (trivial to mend).

3. Heron Power's investors are wrong, and the report contradicts itself.
   - Words: capital table "| 2026-02-19 | Heron Power | Series B | 140 million USD | not disclosed | S21 |"; timeline "co-led by the American Dynamism Fund and Breakthrough Energy Ventures".
   - What is true: the company's release names the co-leads, Andreessen Horowitz's American Dynamism Fund and Breakthrough Energy Ventures, with Capricorn, Energy Impact Partners, Valor Atreides AI Fund and Gigascale Capital; announced 18 February 2026 (globenewswire.com/news-release/2026/02/18/3240170). Heron Power is also absent from the Companies table though it sits in the capital table.
   - Part at fault: writer (the table and the timeline were filled from different extractions) and checks (no cross-section consistency check on rounds).
   - Seriousness: should be mended.

4. VoltaGrid's latest round is stale.
   - Words: "USD 1 billion, May 2026, from Blackstone Tactical Opportunities and Halliburton" (Companies) and "| 2026-05-12 | VoltaGrid | Primary raise and secondary purchase | 1 billion USD |" (Capital).
   - What is true: the May item was the signing (announced 11 May 2026). The financing closed on 5 October 2026: USD 775 million primary from funds managed by Blackstone Tactical Opportunities and Halliburton, plus a secondary upsized from USD 225 million to USD 800 million, USD 1.575 billion in all (VoltaGrid release, globenewswire.com/news-release/2026/10/05/3374469). The upsized secondary is a signal an investor wants.
   - Part at fault: search (no freshness pass on a known round).
   - Seriousness: should be mended.

5. The Timing section repeats itself, opens with filler, and uses a stale figure.
   - Words: "Stage: not clear from the sources." followed by "ERCOT had cleared 9,456 MW of large loads to energize, with 5,115 MW observed as the sum of approved loads' own October peaks, and its approvals to energize have been paused since August 2026 and were still paused in December 2026. GE Vernova's gas turbine order backlog ended the second quarter of 2026 at 116 GW..." and then the same two statements again, nearly word for word, in the Evidence bullets.
   - What is wrong: the stage line says nothing a reader can use; the paragraph and the bullets say the same things twice. GE Vernova's third-quarter results (28 October 2026) put gas power backlog plus slot reservations at 122 GW, with at least 130 GW expected by year end (SEC 8-K, gev3q2026form8-k10282026.pdf); the report quotes the second-quarter 116 GW. I could not verify "about 20% from datacenter customers". The 9,456 MW figure comes from an aggregator (S220, aixenergy.io), not from ERCOT's own report, and sources disagree on which month it belongs to.
   - Part at fault: writer (stage and evidence written from the same notes), search (freshness, primary source).
   - Seriousness: should be mended.

6. A scope line points at a comparison that is not in the report.
   - Words: "The Berkeley Lab series counts generation projects, a neighbouring subject; it is used here only as a comparison for how long connection takes."
   - What is wrong: no Berkeley Lab series or comparison appears anywhere. The reader is promised the one time-to-connect number the report might have had, and does not get it.
   - Part at fault: checks (scope text not checked against the trends kept) and writer.
   - Seriousness: should be mended.

7. The flexible-load sub-segment has no company, though its leading startup's round was found.
   - Words: "Flexible load: A datacenter that agrees to reduce its demand when the grid needs it, so that it can connect sooner. [S106, S107]"; S90 and S91 (Emerald AI's Series A) are cited only in the Capital lead and the Companies lead.
   - What is true: Emerald AI raised a USD 150 million Series A at a USD 1.05 billion valuation, co-led by Energize Capital and DCVC, announced 25 August 2026 (Business Wire, 20260825127649). It is missing from both tables.
   - Part at fault: writer (dropped a sourced round).
   - Seriousness: should be mended.

8. Sources a careful investor would not trust.
   - Words: "S292 (web): GridCARE Valuation 2026 , $350M · Stock Status, Investors https://quantlogix.ai/..."; "S188 (web): Applied Digital: Funding, Investors & Team (Oct 2026) https://fundediq.co/..."; "S164 (web): Why Are Data Centers Waiting Years for a Grid Connection? https://www.spencer-ogden.com/..."; S220 aixenergy.io; S43 "Bull of the Day: Bloom Energy (BE)"; S202 a stock-picking comparison; S286 savrn.com.
   - What is wrong: quantlogix.ai and fundediq.co are private-company data aggregators of the pitchbook kind; Spencer Ogden is a recruitment agency, yet S164 is cited as a source of trend 2's ERCOT Fact; S220 is cited for trend 1 instead of ERCOT's own report; S43 and S202 are stock promotion pieces.
   - Part at fault: search (source filter) and checks (a Fact's citations should be the publisher of the series).
   - Seriousness: should be mended.

9. The Policy section pads.
   - Words: the lead sentence repeats the timeline's 18 June line; "2026-11-16 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections | https://www.ferc.gov/cost-transparency-customer-protection" has no "why"; the DOE line says "DOE funds speed-to-power projects in 26 states to bring new electricity supply online faster".
   - What is true: the 24 September DOE announcement selected 31 reconductoring and grid-enhancing projects (about USD 1.9 billion federal, USD 5.25 billion with cost share, about 23 GW of added capacity), with awards still to be negotiated (energy.gov); it adds transfer capacity, not new supply. The acts that most change time to power (Texas's 16 TAC 25.194, adopted 18 September and effective 8 October; ERCOT's 3 August pause; the Act of 3 December; the 4 March pledge) are elsewhere or absent.
   - Part at fault: writer.
   - Seriousness: should be mended.

10. The Texas rule, the year's central state act, is described by boilerplate.
    - Words: "The Public Utility Commission of Texas adopted new Texas Administrative Code on Large Load Interconnection Standards, with changes to the text proposed as published in the Texas Register."
    - What is true: the rule (16 TAC 25.194, Project 58481) took effect 8 October 2026; per law-firm summaries the final rule dropped the proposed non-refundable USD 50,000 per MW fee, set a flat USD 100,000 study fee, kept financial security, and gave 24 months rather than six to meet the energization schedule. The clause after the comma says nothing a reader can use.
    - Part at fault: writer.
    - Seriousness: should be mended.

11. Events a principal would expect are missing.
    - The Ratepayer Protection Pledge, 4 March 2026: Amazon, Google, Meta, Microsoft, OpenAI, Oracle and xAI pledged to build or fund their own generation and pay for grid upgrades (whitehouse.gov/releases/2026/03/ratepayer-protection-pledge).
    - Gina Hinojosa defeated Governor Abbott on 3 November 2026 and takes office 19 January 2027; the report mentions her only as "Governor-elect" inside an open question.
    - Alphabet completed the Intersect purchase on 10 March 2026 (Cleary Gottlieb); the report says only "is set to acquire".
    - FERC accepted and suspended PJM's backstop procurement on 29 September 2026, and PJM filed an interim service to curtail new large loads that bring no capacity (the flexible-load path).
    - The VoltaGrid close of 5 October 2026.
    - ERCOT plans to resume Batch Zero studies in January.
    - Part at fault: search.
    - Seriousness: should be mended.

12. Dates taken from the article, not the event.
    - "2026-10-14: Oregon Governor Tina Kotek ordered...": the letter was dated 9 October and surfaced 13 October (KPTV, Central Oregon Daily). The pause runs to 1 July 2027, so the risk's "Not known: Whether Oregon lifts its pause" misses that it has a set end.
    - "2026-07-29: PJM Interconnection filed two plans": the Board directed the filings on 27 July, and they were filed on 31 July and 7 August.
    - "2026-08: The Virginia State Corporation Commission ordered Dominion": the order was issued 31 July (Virginia Mercury, 5 August).
    - "2026-11-17: Texas Commission on Environmental Quality resumed": the notice came on 13 November, and permits were issued by 16 November.
    - "the queue was 474 GW at the end of July 2026": these were June 2026 data, presented on 29 July.
    - Heron Power: 18 February, not 19. VoltaGrid: 11 May, not 12.
    - Part at fault: search and writer (event date).
    - Seriousness: minor.

13. Open question 1 compares a count with gigawatts.
    - Words: "found 234 Batch Zero large loads qualified and 18 disqualified, but it covers only that batch, while the queue was 474 GW".
    - What is true: ERCOT's 10 December report puts the 234 qualified loads at about 155.6 GW and the 18 disqualified at about 11.2 GW. Without the GW figures the comparison cannot be read.
    - Part at fault: writer.
    - Seriousness: minor.

14. Machine marks in the references and stilted repeats.
    - Reference titles "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-09-18 01:19:42 PM" (S153), "© Aurora Energy Research Ltd." (S152), "sec.gov: d20785d8k.htm" (S8), "Acquires Intersection of $4.75 Billion" (S7).
    - Duplicate references: S98 and S99, S90 and S91, E1 and E2.
    - "The series begins in 2025." stands in both Facts. The ThinkLabs timeline line is a table row, not a sentence ("ThinkLabs AI: Series A, USD 28 million, led by...").
    - The Capital lead cites 17 sources for one loan, among them the Duane Arnold restart loan (S104), Constellation's nuclear loans (S114, S117) and Oracle Michigan (S47).
    - Part at fault: checks.
    - Seriousness: minor.

15. Smaller accuracy points.
    - The Applied Digital row omits that Base Electron is a related party: about 10% owned by Applied Digital and managed in part by its officers, the CEO included, per the 10-Q the report itself cites (S182).
    - "Office of Energy Dominance" should read "Office of Energy Dominance Financing".
    - The risk row says Virginia "ordered Dominion Energy to assign transmission costs to datacenters"; the order directed Dominion to develop such a policy.
    - "18 to 24 months from groundbreaking" has no source.
    - Part at fault: writer.
    - Seriousness: minor.

## 3. Company and capital rows

Companies:
- Southern Company (SO, public): right. DOE's Office of Energy Dominance Financing closed USD 26.5 billion in loan guarantees to Georgia Power and Alabama Power on 25 February 2026 (energy.gov; Southern release on PR Newswire).
- Bloom Energy (BE, public): right. Oracle expanded to up to 2.8 GW, with 1.2 GW contracted, announced 13 April 2026 (investor.bloomenergy.com).
- Applied Digital (APLD, public): right. A 15-year PPA with Base Electron, signed 4 October 2026, for a planned plant of about 1,200 MW in Center, North Dakota (10-Q filed 7 October 2026). The related-party tie is omitted.
- Giga Energy (private): right. USD 465 million: USD 155 million of equity led by CIV, with Spark Capital participating, and USD 310 million of debt. Bloomberg reported it on 9 December 2026; the report says 10 December.
- VoltaGrid (private): wrong (stale). The financing closed 5 October 2026 at USD 1.575 billion: USD 775 million primary plus an upsized USD 800 million secondary (GlobeNewswire).
- TAR (private): right. USD 120 million Series A led by Spark Capital at USD 1 billion, 10 September 2026 (Business Wire).
- GridCARE (private): right. USD 64 million Series A, 14 May 2026, led by Sutter Hill Ventures with John Doerr (Business Wire; Latitude Media calls Sutter Hill the sole lead).
- ThinkLabs AI (private): right. USD 28 million Series A, 31 March 2026, led by Energy Impact Partners, with NVentures and Edison International; the first GE Vernova spin-out (BetaKit, Forbes).
- Prometheus Hyperscale (private): right. Withdrew from the Natrona County (Casper) site on 28 October 2026 and continues at Evanston, Uinta County (Oil City News, DCD). Its bearing on time to power is thin.

Capital:
- Giga Energy, Series B, USD 465 million, CIV with Spark Capital: right (dated a day late).
- TAR, Series A, USD 120 million, Spark Capital: right.
- GridCARE, Series A, USD 64 million, Sutter Hill Ventures and John Doerr: right.
- VoltaGrid, USD 1 billion, May 2026: wrong (stale). It closed 5 October 2026 at USD 1.575 billion.
- ThinkLabs AI, Series A, USD 28 million, Energy Impact Partners: right.
- Heron Power, Series B, USD 140 million, "not disclosed": wrong. It was co-led by the a16z American Dynamism Fund and Breakthrough Energy Ventures, announced 18 February 2026.
- Georgia Power and Alabama Power, USD 26.5 billion loan guarantees, February 2026: right.

## 4. What a principal would still want

1. A number for time to power itself: today's months from request to energization in ERCOT and beyond, and how it moved; and approved-to-energize MW set against the GW requested (about 9.5 GW against 474 GW).
2. The fast paths compared, with their companies: flexible or curtailable connection (PJM's interim service, Emerald AI), onsite gas with real first-power dates (Chevron and Microsoft, 2028) against turbine and transformer slots (GE Vernova, Crusoe, Williams, Intersect).
3. What Batch Zero means for dates: GW qualified (about 155.6 GW), studies resuming in January, and what the PUCT decides on 17 December.

## 5. What is strong (keep it through a mend)

1. The timeline: 27 dated items, nearly all real and most the ones that matter, current to the day before the run (the Batch Zero verification of 10 December, the 3 December Act, the FERC filings of 13 and 16 November).
2. Company and capital rows drawn from company releases, SEC filings and the established press: every status right, no listed company given a venture round, five of seven rounds exactly right.
3. Specific, dated risks and open questions (the 17 December PUCT meeting, the FERC rulings pending, the January Legislature), neutral throughout, and trend arithmetic that matches its values exactly.
