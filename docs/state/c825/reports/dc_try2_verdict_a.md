NOT YET, 5 of 10

Judged on 10 December 2026 (window December 2025 to December 2026), with web search (21 searches). Batteries are allowed again since 10 December, so a battery mention is not counted against the report here.

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass, narrowly | Clear scope, sub-segments and terms, but "time to power" is defined twice with two different starting points, and one sub-segment is a cost rule rather than a market segment |
| 2. Every trend has a real number, chart and source | pass, narrowly | All figures equal the values listed. Two of the four trends measure power plants (generation queue durations and entries), not datacenter loads, and both ERCOT series stop at 19 June 2026, before the Texas pause that matters most |
| 3. Companies right, with status and latest round | fail | Most rows are right, but the capital summary's "largest private rounds" is false (VoltaGrid's USD 1 billion raise of May 2026 is missing), Prometheus Hyperscale's round is named two different ways, and NRG's role is not what the record shows |
| 4. Last twelve months stated | pass, with gaps | Every dated event checks out. Missing: VoltaGrid's raise, NRG's 1.2 GW hyperscaler terms, Base Electron's IPO filing, the Brookfield and Bloom USD 25 billion expansion in the timeline. A USD 30 million Form D takes a place in the list instead |
| 5. Open questions named | pass, narrowly | The FERC show cause question and the Base Electron close are real and specific. The fuel cell question rests on two blogs. The core question, how much of ERCOT's large-load queue is real, is not asked |
| 6. Neutral | pass | No winner picked, nothing recommended |
| 7. None of the forbidden items | fail | IndexBox, a market-report seller, is cited (S101); Caplight, a private-market data vendor of the same kind as PitchBook, supplies a round name (S105); several filler sentences |

## Faults, most serious first

1. "The largest private rounds are Emerald AI's Series A of USD 150 million in August 2026 and GridCARE's Series A of USD 64 million in May 2026."
   What is wrong: VoltaGrid, a behind-the-meter bridge power company and squarely inside the report's own second sub-segment, announced a USD 1 billion strategic equity investment from Blackstone and Halliburton on 12 May 2026 (USD 775 million primary, USD 225 million secondary; one report gives USD 1.575 billion in total), alongside its purchase of Propell Energy, at a reported valuation above USD 10 billion. That is the largest private raise in this niche in the window, and the company appears nowhere in the report. A partner would spot it at once.
   True: storagenewsletter.com/2026/05/22 (VoltaGrid announces USD 1 billion strategic equity investment from Blackstone and Halliburton), energytech.com news 55378914, thelogic.co briefing.
   Tool at fault: search (the behind-the-meter capital search did not find it) and checks (a "largest" claim should only be written when the capital search covered every sub-segment).
   Serious: blocks showing.

2. "S101 (web): Hybrid Power for AI Data Centers https://www.indexbox.io/blog/..."
   What is wrong: IndexBox sells syndicated market reports (market size and forecast). Bar line 7 forbids that kind of source. It is cited for the Conduit Power row and in the Companies sentence.
   True: Business Wire carries the original release of 3 September 2025 (businesswire.com/news/home/20250903895429), and Utility Dive covered it (utilitydive.com/news/conduit-power-bridge-power-texas-data-center-engie/759759).
   Tool at fault: checks (the source blocklist does not include indexbox.io).
   Serious: blocks showing.

3. Prometheus Hyperscale: the Capital table says "Exempt private placement (Form D)", and the Companies table says "Early Stage VC, USD 30.3 million, September 2026".
   What is wrong: two names for one round. "Early Stage VC" is a data vendor's deal class taken from S105 (caplight.com, a private-market data vendor of the same kind as PitchBook). No company announcement names the round, and one aggregator calls it a Series B. The Form D (filed 9 September 2026, USD 30,336,526 sold, first sale 30 June 2026) is the only primary record. The mend described in this try's commit made the Capital row right but did not reach the Companies row. The report also leaves out In-Q-Tel's strategic investment of March 2026 and Bernard Looney becoming chairman and CEO on 31 March 2026, both more telling than the Form D.
   Tool at fault: writer (the Companies row's round must come from the same record as the Capital row) and checks (no contradiction check between the two tables; caplight.com should be blocked like pitchbook.com).
   Serious: should be mended (it is a visible contradiction that a reader will notice).

4. A careful investor would not trust much of the source list. The trend Facts and key Risk rows cite: S13 commercialbuildersandcontractors.com, S61 secondwatt.com, S2 gpuleaseindex.com, S7 gr1d.us, S8 avanzaenergy.substack.com, S83 aixenergy.io, S84 theloadatlas.com, S85 and S63 globaldatacenterhub.com (a Substack), S37 abacusnews.com, S39 and S41 savrn.com, S80 coradvisors.net, S54 pacificsoftwareventures.com, S18 tech-insider.org. S19's title "FERC RM26-4 Is Now Law" is false: FERC chose six show cause orders on 18 June 2026 instead of a final rule, and RM26-4 remains open (ferc.gov news release; Foley, McGuireWoods alerts of June 2026). Where a primary source exists the report should cite it: Berkeley Lab's Queued Up 2026 edition for the 2,061 GW (it is right: emp.lbl.gov/news, "Backlog of power plants seeking transmission grid connection eased somewhat in 2025"), and ERCOT's own monthly reports for the large-load figures.
   Tool at fault: search (it should prefer primary publishers) and checks (rank or block content-farm and blog domains; never cite a source whose title states something false).
   Serious: should be mended.

5. "Bloom Energy fuel cells once marketed with 90-day deployment now take 16 to 18 months for delivery, installation and commissioning of 50+ MW installations according to industry estimates." and the open question built on it.
   What is wrong: the only sources are a Substack post (S8) and a blog (S7). "According to industry estimates" names no one. An open question resting on two blogs is not one of this market's real questions in the form given.
   Tool at fault: checks (a Risk or open question needs at least one source a principal would trust).
   Serious: should be mended.

6. Trends 3 and 4: the ERCOT series end on 19 June 2026, though the table was retrieved on 8 December 2026.
   What is wrong: ERCOT kept publishing (its June 2026 operational overview gives the same 8,926 MW; later Interconnection and Grid Analysis updates appeared on ercot.com in September and November 2026), and ERCOT paused approvals to energize for data centers of 75 MW or more after 3 August. The six months a principal most wants (the effect of the pause) are not in the chart. The Fact and title still say "over the past year" as if current.
   Tool at fault: search (the ERW table's source refresh) and writer (state that the series stops before the pause).
   Serious: should be mended.

7. Trends 1 and 2 measure generation projects, not datacenter loads.
   What is wrong: the report says so honestly ("these are power plants in the US, not datacenter loads"), but that leaves half the trends on a neighbouring subject. They matter for co-located generation, which is in scope, but the niche's own measure (how long a large load waits for energization) has no series.
   Tool at fault: search (find a load-side series) and writer (link the generation series to the co-location sub-segment in the Fact).
   Serious: should be mended.

8. "Holds long-term power purchase agreements with hyperscalers." written for both Constellation Energy and NRG Energy, each as of 2025-10, from one S&P article.
   What is wrong: the same sentence twice reads machine-made. For NRG it is not what the record shows: NRG's contracted data center agreements (295 MW first announced August 2025, 445 MW by November 2025) were not described as hyperscaler PPAs, and its 1.2 GW hyperscaler deal, announced in August 2026, was "aligned on principal commercial terms" and not final (utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212). Constellation's role is true (Microsoft at Crane, Meta at Clinton) but says nothing specific.
   Tool at fault: writer (role must be specific to the company and drawn from its own record) and checks (no two rows with the same role sentence).
   Serious: should be mended.

9. "At another campus, Energy Transfer contracted 150 MMcf/d, enough for about 750 MW of engines ordered."
   What is wrong: "another campus" refers to nothing; the reader cannot tell whose campus or why it bears on financing. Base Electron is central to an open question and a Risk, yet has no Companies row, no explanation of what it is (an Applied Digital-founded power producer building a 1.2 GW gas plant in North Dakota), and no mention that it confidentially filed for a US IPO on 9 October 2026 (Reuters, carried by kfgo.com and others), which bears directly on its financial close.
   Tool at fault: writer (no dangling references; a company central to a Risk gets a row) and search.
   Serious: should be mended.

10. Two definitions of time to power: "from site commitment to firm, energized electrical capacity" in the Definition, and "from interconnection request to energization" in Terms.
   What is wrong: two starting points for the niche's one measure.
   Tool at fault: writer.
   Serious: minor.

11. Filler and repetition: "Delay lengthens the time to power the niche addresses." "A shortcut that takes longer than advertised narrows its advantage over grid connection." "This changes project cost for grid-connected datacenters." The BAAJA appears three times (Policy, Risks, timeline) in near-identical words; the Abbott directive twice, and in the timeline as "Governor Abbott directed on 3 August 2026 that approvals wait for a verification and audit" without saying approvals of what. "Prometheus Hyperscale: Exempt private placement (Form D), USD 30.3 million." as a key event of the year. Timing's "ERCOT reported 40 energized large-load requests" is undated and sourced to a blog, while ERCOT's April 2026 report gave 5.9 GW of observed energized large loads.
   Tool at fault: writer and checks (filler and duplicate detection).
   Serious: should be mended.

12. Open question: "five operators had filed responses by 16 November 2026, with the Southwest Power Pool's due 20 November."
   What is wrong: on 10 December that deadline is past; the sentence reads stale.
   Tool at fault: writer (a deadline before the build date must be restated as passed or checked).
   Serious: minor.

13. Out of scope: "Semiconductor fabrication funding: CHIPS Act funding for fabs ..." pads the scope; no one would think fabs are in this niche. "18 to 24 months from groundbreaking" is unsourced.
   Tool at fault: writer.
   Serious: minor.

The Policy section helps a little (the PUCT batch process of 18 June 2026 and DOE's SPARK reconductoring selections of 24 September 2026, 31 projects in 26 states, are real and relevant) but its lead sentence repeats the BAAJA Risk row nearly word for word.

## Company and capital rows

Capital:
- 2026-05 GridCARE, Series A, USD 64 million, Sutter Hill and John Doerr leads: right (Business Wire 14 May 2026; SiliconANGLE 15 May 2026).
- 2026-08-25 Emerald AI, Series A, USD 150 million, Energize Capital and DCVC: right (dcvc.com news; DCD; USD 1.05 billion valuation).
- 2026-03 Emerald AI, strategic round, USD 25 million, EIP lead with NVentures and others: right (Fortune 31 March 2026; ESG Today; the company called it a Strategic Expansion Round).
- 2026-03 ThinkLabs AI, Series A, USD 28 million, EIP lead, NVentures and Edison International: right (GlobeNewswire 31 March 2026).
- 2026-09-09 Prometheus Hyperscale, Form D, USD 30.3 million: right as a filing (Form D filed 9 September 2026); the Companies row names it differently (fault 3).
- 2026-02 Georgia Power and Alabama Power, USD 26.5 billion loan, DOE Office of Energy Dominance Financing: right (energy.gov, 25 February 2026; Utility Dive). Bears only loosely on time to power.

Companies:
- GridCARE, private: right.
- Emerald AI, private: right.
- ThinkLabs AI, private: right (GE Vernova spinout).
- Prometheus Hyperscale, private: status right; round label wrong ("Early Stage VC" is a vendor class; only a Form D is on record).
- Conduit Power, private, Grey Rock backed, partnership with Prometheus: right (Business Wire 3 September 2025); source should not be IndexBox.
- Applied Digital, public, Nasdaq APLD, Base Electron PPA and USD 1.49 billion notes proposed 7 December 2026: right (GlobeNewswire 7 December 2026; Applied Digital 10-Q).
- Talen Energy, public, Nasdaq TLN, up to 1,920 MW to AWS through 2042, front of the meter: right (revision announced June 2025; "supplies" overstates a ramp that reaches 1,920 MW in 2032).
- Constellation Energy, public, Nasdaq CEG: right, role generic.
- NRG Energy, public, NYSE NRG: status right, role not as the record shows (fault 8).
- Bloom Energy, public, NYSE BE, Brookfield expansion to USD 25 billion on 30 June 2026: right (Bloom Energy and Business Wire release 30 June 2026).
- FuelCell Energy, public, Nasdaq FCEL, first Capacity Reservation Agreement: right (a planned 75 MW Texas data center deployment, announced with its fiscal Q3 results in early September 2026); the row omits the 75 MW, the only useful fact.
- Portland General Electric, public, NYSE POR, five contracts for 430 MW: right (PGE Q4 2025 earnings call).
- Georgia Power and Alabama Power, subsidiaries of Southern Company (NYSE SO): right.

Missing companies a principal would expect: VoltaGrid (see fault 1), Base Electron (named but no row), and for the bridge-power side Solaris Energy Infrastructure or Fermi America; for grid equipment that sets lead times, GE Vernova or a transformer maker.

## What a principal would still want

1. The size and realism of ERCOT's large-load queue (Abbott cited about 474 GW, roughly 90 percent data centers) and what ERCOT's verification report, due 10 December 2026, does to it.
2. A load-side wait series: how long large loads actually wait from request to energization, by grid, not generator waits.
3. A clear map of who sells speed to power (bridge gas, fuel cells, flexibility software, grid-study software) with each one's latest round, including VoltaGrid.

## What is strong

1. Every trend figure equals the listed values, and the power-plant series is labelled honestly as not datacenter loads.
2. The Risks cover the right regulatory events with right dates: Abbott's directive of 3 August 2026, FERC's six show cause orders of 18 June 2026 with the 50 MW and 69 kV definition, and the BAAJA signed 3 December 2026 with its 3 March 2027 rule deadline.
3. The venture rows (GridCARE, Emerald AI twice, ThinkLabs AI) are all correct, with leads and months, from primary releases.
