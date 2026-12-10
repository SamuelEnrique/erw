NOT YET, 4/10

Judge B on dc_try3.md (datacenter time to power, US), run 20261210T100705Z-a7c1c1. Judged on 10 December 2026; "the last twelve months" read as December 2025 to December 2026. Web search was available; 24 searches and page reads, spent mostly on companies, rounds and the year's events. Batteries are allowed again since 10 December and are not counted as a fault.

## The seven bar lines

| # | Line | Verdict | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | pass | Clear definition, in and out of scope with reasons, three sub-segments; two slightly different definitions of "time to power" (site commitment vs interconnection request) are a blemish only. |
| 2 | Every trend has a real number, a chart from a real series, its source | fail | Trend 3 has no chart at all. No trend measures time (months or weeks to power); all three are ERCOT capacity counts, the series stops at 19 June 2026, and trend 1 is silent on ERCOT's energization pause since 3 August 2026. |
| 3 | Companies right, true status, latest round | fail | The Prometheus Hyperscale row is wrong (a Form D amount attributed to In-Q-Tel). The behind-the-meter sub-segment has no private round at all, though TAR, Verse and Rune raised in 2026. A vendor database (Dealroom) is cited. |
| 4 | Last twelve months stated, real, dated, the ones that matter | fail | The dated events are real, but the year's central Texas event (Abbott's 3 August directive and ERCOT's halt of approvals to energize) is missing, and the TCEQ permit pause listed was lifted on 16 November 2026 without the report saying so. |
| 5 | Open questions named | pass | Specific and real: FERC show cause outcomes, speculative large-load requests, behind-the-meter delivery times. One is narrow (one plant's financial close). |
| 6 | Neutral | pass | No winner picked, no recommendation. |
| 7 | None of the forbidden items | fail (minor) | No projection drawn, no market-report mill, no held-grid figure. But a PitchBook-kind vendor page is cited (S104 app.dealroom.co) and several machine or filler sentences appear (quoted below). |

## Faults, most serious first

1. Trend 3 has no chart.
   - Report: "Chart: none (No real series that measures this trend was found in the warehouse or at the EIA, so it is not drawn.)"
   - Wrong: bar line 2 requires a chart from a real series for every trend. The trend also repeats trends 1 and 2 (approved about 9 GW, draw under 4 GW), so it adds no new fact, and its only source is a Substack (S85 globaldatacenterhub.com). The parenthesis is a note from the tool to itself, printed for the reader.
   - Part at fault: checks (a trend without a series should be dropped or the run should fail, not printed with "Chart: none"); writer.
   - Serious: blocks showing.

2. None of the trends measures time to power, and the series is stale and blind to the pause.
   - Report: "Approved-to-energize large loads in ERCOT rose over the past year"; "Summed monthly peaks of approved large loads rose over the year"; values end "2026-06-19: 8927".
   - Wrong: the niche is a duration (months from commitment to energized capacity). The trends count approved and drawn megawatts in one grid. The "past year" ends in June 2026, six months before the report, though the table was retrieved 8 December. Since 3 August 2026 ERCOT has paused all approvals to energize data centers of 75 MW or more pending the Governor's audit (Foley, "Texas Large Loads: Only Half the Freeze Was Lifted", December 2026; ERCOT, Batch Zero Verification and Audit PUCT Presentation, 20 August 2026). So "rose" describes a period that has since been frozen, and the trend never says so. Trend 2's sum has fallen since its November 2025 peak (4,185 to 3,900 MW), so "rose over the year" overstates it. The report quotes lead-time numbers itself (transformers 50 to 120 to over 160 weeks; 12 to 24 vs 36 to 84 months) but none is a drawn trend.
   - Fact figures against values: trend 1, 8,927 vs 6,874 = +29.9% (30%, right); 1.5% below 9,062 (given as 1%, rounding down). Trend 2, 3,900 vs 3,489 = +11.8% (12%, right); 6.8% below 4,185 (7%, right). The arithmetic is right.
   - Part at fault: search (no series that measures duration, such as a queue's time from request to energization or transformer lead times); checks (should flag a series whose last value is months older than its retrieval, and a trend title that disagrees with the latest movement); writer (should state the pause).
   - Serious: blocks showing.

3. Prometheus Hyperscale's round is misattributed.
   - Report: "USD 30.34 million, September 2026, from In-Q-Tel" (sources S100, S104, S145).
   - Wrong: USD 30,336,526 is the amount on the company's SEC Form D (first sale 30 June 2026, filed about 8 to 9 September 2026), sold to about 95 investors, with no lead named (vcbeast.com and formds.com summaries of the Form D). In-Q-Tel's investment was reported on 24 March 2026, amount not disclosed (DatacenterDynamics, "In-Q-Tel invests in US data center firm Prometheus Hyperscale"). The "from In-Q-Tel" line comes from a placement agent's monthly roundup (S145 castleplacement.com), which merges the two. "September" is the filing month, not the round.
   - Part at fault: search (prefer the Form D and the company's own words over a roundup or a vendor page); checks (S104 is app.dealroom.co, a PitchBook-kind data vendor, which the brief bars).
   - Serious: blocks showing (a wrong capital row).

4. The year's central Texas event is missing, and a listed event is out of date.
   - Report: "2026-09-21: Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop issuing permits to datacenter projects." Risk row: "Texas permit and interconnection pause".
   - Wrong: the 21 September order is real (gov.texas.gov; Texas Tribune, 21 September 2026), but TCEQ resumed issuing permits by 16 November 2026 (Foley, December 2026). The grid-side pause, from Abbott's 3 August 2026 directive to audit every data center in ERCOT's queue, is still in place, with ERCOT's findings due 10 December 2026 (today) and PUCT discussion set for 17 December. A principal would expect "3 August: ERCOT halts approvals to energize large data centers and the Batch Zero study" at the top of the year.
   - Part at fault: search (the latest status of each event); writer (an event that was reversed must say so).
   - Serious: should be mended (close to blocking, since it misstates the present).

5. An unsupported claim about the Batch Zero schedule.
   - Report: "the Batch Zero study will miss its April 2027 target" (S41 savrn.com blog, S83 aixenergy.io, S9).
   - Wrong: ERCOT told the PUCT it is not asking to move the 9 April 2027 deadline and that the audit's effect on the timeline is "TBD" (ERCOT, Batch Zero Update, 11 September 2026; PUCT presentation, 20 August 2026; Blockspace). No official source says it will miss. The claim rests on blogs.
   - Part at fault: checks (a "will" claim about a public body's schedule needs that body's own document); search.
   - Serious: should be mended.

6. Capital covers only grid software; the behind-the-meter sub-segment the report defines has no private round.
   - Report: all three private companies with rounds are software (GridCARE, Emerald AI, ThinkLabs).
   - Missing and found: TAR (Austin), USD 120 million Series A at USD 1 billion post-money, led by Spark Capital, September 2026, off-grid solar, battery and gas power for AI data centers (The Next Web, 10 September 2026). Verse, USD 54 million Series B led by Bessemer Venture Partners, 18 June 2026, on-site batteries and solar to avoid the grid queue (The Next Web). Rune, USD 40 million Series A, September 2026 (pv magazine USA, 24 September 2026). Branch Energy, USD 33 million Series B, September 2026 (pv magazine USA). Of these, TAR in particular is an obvious name for "reach power faster than a grid connection".
   - Part at fault: search (the gaps search should ask for the largest private rounds in each sub-segment, behind-the-meter included).
   - Serious: should be mended (a weakness, not a failure).

7. The same sentence four times, and other machine marks.
   - Report: "About 9 gigawatts of ERCOT large load has clearance to switch on, and the most ... is under 4 gigawatts" appears in Trend 3, the third open question, the Timing stage line and the first Timing evidence line.
   - Also: "led by Sutter Hill Ventures and John Doerr (leads)"; "led by Energy Impact Partners (lead)"; "Among the public money found are a loan package ..." (grammar, and "found" is the tool talking about its search). The Companies prose names "Vistra" and "Applied Digital", but neither has a row in the table. The Terms define "Interconnection queue" as "generation and storage requests ... not of loads", while the report's own subject is the large-load queue ("the largest large-load queue"). Rounds already in the Capital table are repeated as "last twelve months" events.
   - A careful reader will also notice that "under 4 gigawatts ever drawn at one time" sits next to a drawn peak sum of 4,185 MW. Both can be true, since one is coincident and the other a sum of non-coincident peaks, but the report never says which is which.
   - Part at fault: writer.
   - Serious: should be mended.

8. Weak sources carry key claims.
   - Report: the definition and scope rest on S1 (hanwhadatacenters.com, a vendor blog), S2 (gpuleaseindex.com), S5 (sitepower.ai). Timing and open questions rest on S7 (gr1d.us), S8 (avanzaenergy Substack), S27 (theboldnews.com). The ERCOT facts rest on S83 (aixenergy.io), S84 (theloadatlas.com), S85 (globaldatacenterhub Substack). Others: S24 transurfing-volatility.com, S29 megawatthorizon.com, S35 frmpwr Substack, S54 pacificsoftwareventures.com, S58 reslink.org, S86 coradvisors.net, S88 smartlandenergy.com, S13 commercialbuildersandcontractors.com.
   - Wrong: none is a market-report mill, but a careful investor would not trust these for numbers. The Goldman figure ("only 60% of next year's scheduled capacity will arrive on time") is right (Goldman Sachs Insights, May 2026: about 60% next year, about 50% over two years), but it is cited through S63 and S86, not Goldman itself. ERCOT, PUCT and law-firm pages exist for every Texas claim.
   - Part at fault: search (rank primary and established sources first); checks.
   - Serious: should be mended.

9. A cost rule paraphrased loosely.
   - Report (Risks): "requires datacenters to pay full incremental interconnection cost with financial assurances".
   - True: BAAJA (signed 3 December 2026) requires rates that recover the full "retail incremental cost" of serving a data center (generation, transmission and distribution), plus financial assurances before a utility builds. FERC must revise its transmission pricing policy and propose a rule within 90 days (National Law Review, "Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications"). The Policy paragraph and the 3 March 2027 date are right; "interconnection cost" is narrower than the law.
   - Part at fault: writer.
   - Serious: minor.

10. A thin, dated company row.
   - Report: Constellation Energy, "Has long-term power purchase agreements with hyperscalers", as of 2025-10, source S26.
   - Wrong: true but generic, with nothing from the last twelve months. Talen's row describes a June 2025 contract. Both are fine as status rows but do not show the reader why these companies matter to time to power now.
   - Part at fault: writer; search.
   - Serious: minor.

Policy section: it helps more than it pads. The BAAJA paragraph is accurate and important, the PUCT 18 June batch process is real, and the DOE 24 September item is real: SPARK, 31 projects in 26 states, about USD 1.9 billion federal (energy.gov; Anadolu). The "why" line for DOE should say "reconductoring and advanced transmission technologies", not "connect new power supply".

## Company and capital rows

Companies:
- GridCARE: right. Private; Series A USD 64 million, 14 May 2026, led by Sutter Hill Ventures with John Doerr (Business Wire release; Latitude Media; FEV).
- Emerald AI: right. Private; Series A USD 150 million at USD 1.05 billion, 25 August 2026, co-led by Energize Capital and DCVC (DCVC; Business Wire via Morningstar).
- ThinkLabs: right. Private; Series A USD 28 million, 31 March 2026, led by Energy Impact Partners with NVentures and Edison International (GlobeNewswire; BetaKit).
- Prometheus Hyperscale: wrong. Private, but USD 30.34 million is a Form D sale to about 95 investors (first sale 30 June 2026), not a round "from In-Q-Tel". In-Q-Tel's undisclosed investment was reported in March 2026 (DatacenterDynamics). Bernard Looney has been chair and CEO since 31 March 2026 (Fortune).
- Talen Energy: right. Public (Nasdaq: TLN); 1,920 MW AWS contract through 2042 (Utility Dive; Power Magazine).
- Constellation Energy: right. Public (Nasdaq: CEG); role generic.
- Bloom Energy: right. Public (NYSE: BE); Brookfield framework raised from USD 5 billion to USD 25 billion on 30 June 2026 (Bloom release; Business Wire).
- Base Electron: right but incomplete. Still private, but it confidentially submitted a draft S-1 for a US IPO, announced about 9 October 2026 (Reuters via scanx.trade and others). Applied Digital owned about 10% on 4 October 2026, and the PPA can be ended if financial close has not occurred by 31 March 2027 (Applied Digital 10-Q). A principal would want the IPO filing in the row.
- Southern Company: right. Public (NYSE: SO); USD 26.5 billion DOE loan package closed 25 February 2026 (energy.gov; AJC; Bloomberg).
- Portland General Electric: right. Public (NYSE: POR); five data center contracts for 430 MW executed in Q4 2025 and early 2026 (Q4 2025 earnings call).

Capital:
- 2026-02 Georgia Power and Alabama Power, USD 26.5 billion DOE loan: right (energy.gov; AJC).
- 2026-08 Emerald AI Series A USD 150 million, Energize Capital and DCVC: right.
- 2026-05 GridCARE Series A USD 64 million, investors as listed: right (Business Wire lists National Grid Partners, Future Energy Ventures, Emerson Collective, Stanford University).
- 2026-03 ThinkLabs Series A USD 28 million: right.
- 2026-03 Emerald AI strategic round USD 25 million, EIP lead, with NVentures, Eaton, GE Vernova, Radical, Salesforce, Samsung, Siemens, IQT: right (Fortune, 31 March 2026; ESG Today).

## What a principal would still want

- A drawn measure of time itself: months from request to energization in ERCOT or CAISO, or transformer and turbine lead times, over the year.
- The present state of Texas: the energization pause since 3 August, the audit findings due 10 December, the TCEQ pause lifted 16 November.
- The behind-the-meter money: TAR, Verse, Rune and others beside the grid software rounds, so the two routes to power can be compared.

## What is strong (keep it)

- The scope block: in and out of scope with reasons, and three sub-segments a reader can use.
- Software rounds and public money that are right to the month, amount and lead, each traced to a press release or an established outlet; the BAAJA Policy paragraph with its 90-day FERC deadline.
- Open questions specific to this market (FERC show cause outcomes, speculative large-load requests, behind-the-meter delivery times) rather than generic ones.
