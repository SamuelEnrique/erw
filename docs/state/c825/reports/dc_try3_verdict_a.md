NOT YET, 4/10 (datacenter time to power, US, run 20261210T100705Z-a7c1c1, judged 10 December 2026)

Web search was available and used (24 searches and fetches). The window for "the last twelve months" is December 2025 to December 2026. Batteries are allowed again since 10 December 2026; none of the faults below rests on batteries.

## 1. The seven bar lines

| # | Bar line | Verdict | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass (narrowly) | In and out of scope are clear, but the report gives two different definitions of time to power (from "site commitment" and from "interconnection request"), and defines "interconnection queue" as the generation queue when every trend is about the load queue. |
| 2 | Every trend: real number, real chart, source | Fail | Trend 3 has no chart; trends 1 and 2 are real and their figures match, but they measure approved megawatts in ERCOT, not any duration, they stop on 19 June 2026 although retrieved 8 December, and the whole US niche is drawn from one Texas table. |
| 3 | Companies right, status and latest round | Fail (narrowly) | Nine of ten rows check out; Prometheus Hyperscale's round is wrongly attributed to In-Q-Tel and rests on dealroom and a placement agent's list; Applied Digital and Vistra are named in the prose but missing from the table. |
| 4 | Last twelve months stated | Fail | The events listed are real and dated right, but the year's largest time-to-power event in the largest queue is missing (Abbott's 3 August 2026 pause of ERCOT data center interconnections), and so is the 17 November end of the TCEQ permit pause; the AWS item is outside the report's own scope. |
| 5 | Open questions named | Pass | Real questions (FERC show cause responses, speculative load in the queue, behind-the-meter delivery times); the obvious Texas one (what the ERCOT audit finds and when Batch Zero resumes) is missing, and the Base Electron one is narrow. |
| 6 | Neutral | Pass | No winner picked; two company roles repeat the company's own marketing as fact. |
| 7 | None of the forbidden items | Fail | A PitchBook-kind data vendor (dealroom) is cited for a round; the same 9 GW versus 4 GW sentence appears four times; several filler and stilted sentences (quoted below). No projection drawn, no held-grid figure, no market-report mill. |

## 2. Faults, most serious first

1. Missing event, the year's biggest for this niche. The report's list of "The last twelve months" has no entry for 3 August 2026, when Governor Abbott directed the PUCT and ERCOT to audit data center projects in the queue before approving more, and ERCOT paused its Batch Zero review ("effectively pauses all data center projects"). The Risks table refers to it only as "Interconnection approvals in ERCOT remain paused during the audit", and "the audit" is never introduced anywhere in the report. True: Texas Tribune, 3 August 2026 (texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/); Utility Dive, "Texas hits pause on data center interconnections"; Akin Gump alert. BloombergNEF put about 49.8 GW of projects in scope (DCD). Tool part: search (the event finder did not reach it) and checks (a risk that cites an event absent from the event list should be caught). Blocks showing.

2. Stale Texas permit risk. "Texas permit and interconnection pause" is a live risk, with only the 21 September order in the event list. True: TCEQ resumed its normal data center permit review on 17 November 2026 after ERCOT finished gathering community-impact data; ERCOT's full audit findings go to the PUCT on 10 December (today) and to its 17 December open meeting (Texas Tribune, 17 November 2026, texastribune.org/2026/11/17/tceq-environmental-data-center-permits-resume/). The interconnection pause may still stand; the permit pause does not. "the Batch Zero study will miss its April 2027 target": I found no source for an April 2027 target; the report's sources are a blog (SAVRN), aixenergy.io and a Goldman Sachs demand article that is not about ERCOT. The "Not known" cell of this row is empty. Tool part: search (no update after September) and writer. Blocks showing.

3. Trend 3 has no chart and only restates trends 1 and 2. "Combined draw of approved large loads stays well below approvals ... Chart: none (No real series that measures this trend was found ...)". Bar line 2 asks for a chart on every trend. Its figure comes from a Substack (globaldatacenterhub) although trend 2 already draws the ERCOT series. Tool part: checks (a trend without a series should be dropped, not printed with "Chart: none"). Blocks showing.

4. No trend measures time. The niche is time to power, a duration; the three trends are approved megawatts and observed peaks of approved loads in ERCOT. Nothing charts months from request to energization, transformer lead times, or any other duration; the durations the report does give (160 weeks, 12 to 24 versus 36 to 84 months, 30 to 12 months) sit in Risks and Timing from blogs, uncharted. The series also bear on one state of a US niche. Tool part: search (series picking) and checks (a trend that does not measure the niche's own quantity). Should be mended, and with fault 3 it blocks.

5. Stale series presented as "the past year". "Approved-to-energize large loads in ERCOT rose over the past year" with values ending 2026-06-19, "retrieved 8 December 2026". On 10 December the "past year" is not May 2025 to June 2026. The report never says why the series stops in June (the August pause may be the reason; if so that is a finding). Several readings repeat exactly (7502 three times, 9042 three times, 3900 twice), which a principal will ask about. Tool part: checks (freshness of the last value against the build date) and writer. Should be mended.

6. Two figures that read as one thing. Trend 2: the summed peaks were "3,900 MW" with a high of "4,185 MW on 19 November 2025"; trend 3, Timing and open question 3: "the most electricity these facilities have ever drawn at one time is under 4 gigawatts". A sum of each load's own peak can exceed the joint peak, but the report never says so, and trend 2 calls the sum "what ERCOT believes is operational". A partner reads 4,185 MW and "under 4 GW" as a contradiction. Tool part: writer. Should be mended.

7. Prometheus Hyperscale's round is wrong. "USD 30.34 million, September 2026, from In-Q-Tel", sources S104 (dealroom) and S145 (castleplacement.com). True: a Form D reports USD 30,336,526 sold, first sale 30 June 2026, filed 9 September 2026, investors not named; In-Q-Tel's strategic investment was reported on 24 March 2026, amount not disclosed (DCD In-Q-Tel tag page and Form D summaries found by search). Attributing the whole sum to In-Q-Tel, and dating it September, is not supported. Also "Houston developer": Form D gives Houston, but the company's flagship campus and earlier filings are in Wyoming. Dealroom is a PitchBook-kind database, which the tool's own rule blocks. Tool part: search (vendor filter) and checks. Should be mended.

8. The AWS item is outside the report's own scope. "Amazon Web Services said it reduced its time to build and get datacenter capacity online from 30 months to 12 months". True: Matt Wood's 3 December 2026 re:Invent keynote gave lease-signing to ready site, mainly by factory-building half the electrical and mechanical work (DCD, re:Invent 2026 analysis). The report's scope says "Datacenter shell construction and IT fit-out ... a separate activity from delivering electrical capacity", yet Timing uses this as evidence of time to power. Tool part: checks (scope test on events). Should be mended.

9. Companies named in the prose but not in the table. "datacenter developers (Prometheus Hyperscale, Applied Digital), power producers (Talen Energy, Vistra, ...)". Neither Applied Digital nor Vistra has a row, though Applied Digital is central to the Base Electron risk and open question. Tool part: writer. Should be mended.

10. Weak sources a careful investor would not trust. Among the 66: vendor and marketing pages (gpuleaseindex.com, sitepower.ai, gr1d.us, hanwhadatacenters.com), Substacks and blogs (avanzaenergy, transurfing-volatility, frmpwr titled only "022", theboldnews, megawatthorizon, globaldatacenterhub, coradvisors.net, smartlandenergy, insidedeeptech, commercialbuildersandcontractors, americanbuildout, theloadatlas, aixenergy.io, texasaidocket), a software firm's "CRE Read" on Applied Digital (pacificsoftwareventures.com), a placement agent's top-ten list (castleplacement), dealroom, and an arXiv paper on islanded datacenters cited for how much of ERCOT's queue is speculative. Trend 1's Fact cites three of these beside the ERW table. S29 (a MISO and PJM queue blog) is cited for the Base Electron financing risk, which it does not concern. Tool part: search (source quality ranking) and checks (citation relevance). Should be mended.

11. Repetition and machine marks. "About 9 gigawatts of ERCOT large load has clearance to switch on, and the most ... under 4 gigawatts" appears in trend 3, open question 3, the Timing stage line and the first Timing evidence line. "led by Sutter Hill Ventures and John Doerr (leads)" and "led by Energy Impact Partners (lead)" in the event list. "Latest round: [not disclosed]" with brackets. The three funding rounds are repeated in Capital, Companies and the event list. "Constellation Energy ... Has long-term power purchase agreements with hyperscalers", as of "2025-10", says nothing a reader can use; Portland General Electric "As of 2026". The Companies paragraph restates the table. Tool part: writer. Should be mended.

12. Two descriptions of one law. Policy: datacenter customers "pay embedded transmission costs plus a reasonable assessment of incremental costs"; Risks: the act "requires datacenters to pay full incremental interconnection cost with financial assurances". Both may be in the act, but side by side they read as two accounts. Tool part: writer. Minor.

13. GridCARE's lead. "Sutter Hill Ventures and John Doerr (leads)". True: GridCARE's release says the round "was led by Sutter Hill Ventures, with participation from John Doerr" (Business Wire, 14 May 2026); some press calls them co-leads. Tool part: writer. Minor.

14. Marketing as fact. ThinkLabs "compresses power grid studies from years to minutes"; GridCARE "expedites the route to market". These are the companies' claims and should be attributed. Tool part: writer. Minor.

15. Two definitions. "elapsed duration from site commitment to firm, energized electrical capacity" against "from interconnection request to full energization". And "Interconnection queue: The list of generation and storage requests ... not of loads" in a report whose queue is a load queue. Tool part: writer. Minor.

## 3. Company and capital rows

Companies:
- GridCARE: right (private; Series A USD 64 million, 14 May 2026, Sutter Hill lead with John Doerr participating; Business Wire). "(leads)" is a slight stretch.
- Emerald AI: right (private; Series A USD 150 million at USD 1.05 billion, 25 August 2026, co-led by Energize Capital and DCVC; DCVC and Cooley pages).
- ThinkLabs: right (private; Series A USD 28 million, 31 March 2026, led by Energy Impact Partners with NVentures and Edison International; GlobeNewswire).
- Prometheus Hyperscale: wrong (private is right; the USD 30.34 million is a Form D with first sale 30 June 2026 and no investors named; In-Q-Tel's investment was March 2026, amount undisclosed).
- Talen Energy: right (public, Nasdaq TLN; AWS PPA up to 1,920 MW through 2042, per its 10-Q).
- Constellation Energy: right (public, Nasdaq CEG); role too vague to use.
- Bloom Energy: right (public, NYSE BE; Brookfield partnership expanded from USD 5 billion to 25 billion on 30 June 2026; Bloom and Business Wire).
- Base Electron: right on status (private), incomplete: it confidentially submitted a draft S-1 for a US IPO on 9 October 2026 (Reuters, via scanx.trade and others), not mentioned. The 31 March 2027 financial-close term: could not verify (cited to Applied Digital's 10-Q, plausible).
- Southern Company: right (public, NYSE SO; DOE loans of USD 26.5 billion closed 25 February 2026; energy.gov, Bloomberg).
- Portland General Electric: right (public, NYSE POR; five datacenter contracts for 430 MW in 2025 and early 2026; PGE results release).

Capital:
- 2026-02 Georgia Power and Alabama Power, DOE loan package USD 26.5 billion: right (closed 25 February 2026; energy.gov fact sheet).
- 2026-08 Emerald AI Series A USD 150 million, Energize Capital and DCVC: right.
- 2026-05 GridCARE Series A USD 64 million: right (lead wording as above).
- 2026-03 ThinkLabs Series A USD 28 million, Energy Impact Partners: right.
- 2026-03 Emerald AI strategic round USD 25 million, Energy Impact Partners lead with NVentures and others: right (Fortune, 31 March 2026; Axios called it a seed extension).

Missing, a weakness not a failure: the turbine and engine makers that gate behind-the-meter supply (GE Vernova, Siemens Energy, Caterpillar), and the private bridge-power suppliers a principal would look at first in this niche (for example VoltaGrid, Crusoe); Applied Digital itself.

## 4. What a principal would still want

- One chart of time itself: months from load request to energization, by utility or ISO where public, or transformer lead times from a primary series.
- The Texas story told straight: the August pause, what it froze (about 50 GW by BNEF), the audit report due today, and what happens to Batch Zero.
- Who the private winners and losers of slower grids are: the bridge-power and on-site generation companies, with their rounds.

## 5. What is strong (keep it)

- Trend 1 and 2 figures match their listed values exactly, the percentages are right, and the ERCOT series is a primary, permitted source.
- The policy reading is current and correct: BAAJA signed 3 December 2026, FERC's six show cause orders of 18 June 2026, PUCT rule 25.194 effective 8 October 2026 with USD 50,000 per MW security, DOE Speed to Power on 24 September 2026, all verified.
- The venture rounds for GridCARE, Emerald AI and ThinkLabs are right in amount, month and lead, with company releases among the sources; no held-grid figure and no market-report mill appear.
