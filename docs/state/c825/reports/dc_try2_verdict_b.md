NOT YET, 5/10

Report judged: runs/c825/reports/dc_try2.md (datacenter time to power, US, run 20261210T095215Z-d26cfb). Judged on 10 December 2026; "the last twelve months" read as December 2025 to December 2026. Web search was available and used (about 30 searches). Batteries are allowed in rows since 10 December 2026 and were not counted as a fault.

## 1. The bar, line by line

| # | Line | Verdict | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | Clear scope, three sensible sub-segments and useful terms. One wobble: "time to power" is defined two ways (from site commitment, and from interconnection request). |
| 2 | Every trend: real number, real series, source | Fail | The figures match the values listed, but two of the four trends (1 and 2) measure power plants in generator queues, a neighbouring subject; the report says so itself. Only the two ERCOT trends measure datacenter loads. |
| 3 | Companies right, true status, latest round | Pass, narrowly | Every listed or private status checks out, and every round in the capital table is real. But the NRG row overstates its role, Prometheus's company row uses a data vendor's deal label, and the largest private raises in the niche (VoltaGrid, Crusoe) are missing, so the Capital line "the largest private rounds are..." misleads. |
| 4 | Last twelve months stated | Fail | Every event listed is real and dated right. But the list gives a USD 30.3 million Form D its own line and leaves out VoltaGrid's USD 1.575 billion raise, Crusoe's USD 3.9 billion Series F, Base Electron's IPO filing, FERC's December 2025 PJM co-location order and the PUCT's Batch Zero approval. Some of those are in the report elsewhere, some are not in it at all. |
| 5 | Open questions named | Pass | Specific to this market: the Base Electron financial-close deadline, the grid operators' answers to FERC's show cause orders, and how much planned capacity arrives. The fuel cell question rests on two weak sources. |
| 6 | Neutral | Pass | No winner is picked and nothing is recommended. |
| 7 | None of the forbidden items | Fail | There are filler sentences (quoted below). I found no projection drawn as data, no syndicated market-size seller, no pitchbook.com and no figure from a held grid. |

## 2. Faults, most serious first

1. **Half the trends measure a neighbouring subject**
   - Quotes: Trend 1, "these are power plants in the US, not datacenter loads". Trend 2, "Generation and storage requests entering US interconnection queues".
   - What is wrong: the niche is the wait for a datacenter (a load) to get power. Berkeley Lab's generator-queue series tell you about supply-side congestion, which matters indirectly, but they do not measure the niche. The report's own caveat admits this. A partner reads half the chart section as a generic interconnection deck.
   - What is true: the numbers are right. 60.82, 62.71 and 46.06 months round to 61, 63 and 46. 549,988 MW is 2.5% above 2024 and 44.7% above 2020. 2,061 GW, down about 10%, matches Berkeley Lab's Queued Up 2026 edition (eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf).
   - Part at fault: search and the series chooser. It should prefer load-side series: ERCOT large-load approvals and observed peaks (it has these), utility large-load queue counts and CAISO or ERCOT load interconnection statistics. It should drop a generator series rather than caveat it.
   - Severity: blocks showing.

2. **The largest private capital in the niche is missing, so the capital summary misleads**
   - Quote: "The largest private rounds are Emerald AI's Series A of USD 150 million in August 2026 and GridCARE's Series A of USD 64 million in May 2026."
   - What is true: on 11 May 2026 VoltaGrid, a behind-the-meter gas power provider for datacenters (the report's own second sub-segment), closed USD 1.575 billion of equity: a USD 775 million primary round led by Blackstone Tactical Opportunities and Halliburton, plus a secondary sale (citybiz.co and energydigital.com, which carries the GlobeNewswire release). Crusoe announced the first close of a USD 3.9 billion Series F on 17 September 2026 (crusoe.ai newsroom, GlobeNewswire). Crusoe builds datacenters next to power it sources itself.
   - Why it matters: a venture reader knows both raises and will distrust the whole capital table when they are absent.
   - Part at fault: search. The capital search found software startups and missed the bridge and on-site power providers that the scope names in its second sub-segment.
   - Severity: blocks showing.

3. **The sources are mostly blogs and content sites**
   - What is wrong: the report cites many weak sources:
     - S13 (commercialbuildersandcontractors.com) and S61 (secondwatt.com) are cited for Berkeley Lab's own figures.
     - S58 (reslink.org, "EPC Guide") is cited for the FERC show cause orders.
     - S19 (build.inc) is headlined "FERC RM26-4 Is Now Law", which is false. FERC acted through six show cause orders on 18 June 2026 and left the RM26-4 docket open (ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration; hklaw.com, 17 April 2026).
     - S27 (theboldnews.com) is a copy of a SemiAnalysis post.
     - S57 is a Yahoo "which stock is the better bet" article, cited for Talen.
     - S54 (pacificsoftwareventures.com) and S55 (americanbuildout.com).
     - The 50% to 60% delivery figure rests on S37 (abacusnews.com) and S39 (savrn.com); the 30% to 50% figure rests on S80 (coradvisors.net).
     - S7 (gr1d.us) and S8 (a substack) carry the fuel cell 90-day versus 16 to 18 month claim.
     - S105 (caplight.com) is a private-market data vendor of the same kind as the ones the brief bars.
   - What a careful investor would expect: primary sources for these claims, namely FERC's orders, ERCOT's reports, Berkeley Lab, SEC filings and established press.
   - Part at fault: search (source ranking) and checks. A blocklist or downgrade for content farms is needed, and the publisher's own page should be required when the claim is the publisher's.
   - Severity: blocks showing.

4. **Companies named in the summary have no row**
   - Quote: "power producers (Base Electron, Vistra, Talen Energy, Constellation Energy, NRG Energy)".
   - What is wrong: Base Electron and Vistra have no row in the table. Base Electron also appears in the Risks and Open questions without ever being introduced ("Whether Base Electron reaches financial close by 31 March 2027").
   - What is true: Base Electron Corp., an Applied Digital affiliate led by Wes Cummins, confidentially submitted a draft S-1 for a US IPO on 9 October 2026. Its 1.2 GW North Dakota plant has a USD 2.4 billion Babcock and Wilcox contract with full notice to proceed (runtimewire.com, Reuters syndication; barchart.com). It belongs in the table with its status ("private, IPO filing pending"), and its IPO filing belongs in the last twelve months.
   - Part at fault: writer, and a check that every company named in the summary has a row.
   - Severity: should be mended.

5. **The Prometheus Hyperscale rows contradict each other, and one uses a vendor label**
   - Quotes: Capital row, "Exempt private placement (Form D) | 30.3 million USD". Company row, "Early Stage VC, USD 30.3 million, September 2026".
   - What is true: the Form D (accession 0002145894-26-000002) reports USD 30.3 million sold of a USD 34.8 million offering, first sale 30 June 2026, filed in early September 2026, with no lead named. "Early Stage VC" is Caplight's classification, not the filing's. The capital row is right; the company row is not.
   - Part at fault: writer (the mend made in commit 88748df31 reached the capital table but not the company table) and checks.
   - Severity: should be mended.

6. **The NRG row overstates its role**
   - Quote: "Holds long-term power purchase agreements with hyperscalers." (as of 2025-10, S26)
   - What is true:
     - In 2025 NRG had 295 MW of long-term retail agreements with data centers, served by grid power, with counterparties not named as hyperscalers (power-eng.com; Bloomberg Law).
     - Its hyperscaler deal, a 1.2 GW Texas combined-cycle plant under a "bring your own power" structure, was only "aligned on principal commercial terms" in August 2026 and was not final (utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/).
     - The row is also identical word for word to the Constellation row. Constellation's version is true (Microsoft and Meta nuclear deals) but stale.
   - Part at fault: search (stale October 2025 source) and writer (copied role text).
   - Severity: should be mended.

7. **The Policy section pads and repeats**
   - Quote: "The Bipartisan American Affordability and Jobs Act, signed on 3 December 2026, directs ..."
   - What is wrong:
     - The same law is described three times: in Policy, in Risks and in the last twelve months.
     - The Policy section lists only two items. It leaves out the FERC show cause orders of 18 June 2026, FERC's PJM co-location order of 18 December 2025 (accepted in part on 18 June 2026; ferc.gov EL25-49; foley.com, December 2025) and the Abbott directive. Those are the policy moves that set time to power.
   - What is true: the law was signed on 3 December 2026 (whitehouse.gov fact sheet, December 2026; ny1.com, 3 December 2026). The PUCT approved Batch Zero (PGRR 145 and NPRR 1325) on 18 June 2026 (ERCOT release 06182026). DOE announced Speed to Power funding for 31 projects in 26 states on 24 September 2026 (energy.gov). The dates in the report are right.
   - Part at fault: writer (no de-duplication across sections) and search (the PJM co-location order is missing everywhere).
   - Severity: should be mended.

8. **Filler sentences**
   - Quotes:
     - "Delay lengthens the time to power the niche addresses."
     - "This changes project cost for grid-connected datacenters."
     - "A shortcut that takes longer than advertised narrows its advantage over grid connection."
     - The out-of-scope line "Semiconductor fabrication funding: CHIPS Act funding for fabs serves the datacenter industry but does not deliver electrical capacity to a site." No reader would assume fabs were in scope.
   - Part at fault: writer, and a filler check.
   - Severity: should be mended.

9. **Dangling and stilted lines**
   - Quotes:
     - "At another campus, Energy Transfer contracted 150 MMcf/d, enough for about 750 MW of engines ordered." Another campus than what? Whose engines?
     - "2026-08-03: Governor Abbott directed on 3 August 2026 that approvals wait for a verification and audit." The date is repeated, and it does not say whose approvals, for what.
     - "ThinkLabs AI: Series A, USD 28 million, led by Energy Impact Partners (lead); NVentures, ..."
     - "FuelCell Energy ... Signed its first Capacity Reservation Agreement." It says neither for what nor how much. In truth it was a planned 75 MW datacenter deployment in Texas, disclosed with fiscal Q3 results around 2 September 2026 (business-news-today.com).
   - Part at fault: writer.
   - Severity: should be mended.

10. **The ERCOT peak trend is dated to report days and is close to a second metric**
    - Quote: "reached 3,675 MW at their highest hour together on 19 June 2026".
    - What is wrong: 19 June is the date ERCOT published the figure, not the hour it was observed.
    - Second metric: ERCOT's monthly operational overviews publish a non-simultaneous peak that is higher: 4,049 MW in January 2026 and 3,966 MW in June 2026 (ERCOT Monthly Operational Overview, June 2026). A partner who reads "the most these facilities have ever drawn at one time is under 4 gigawatts" next to ERCOT's 4,049 MW will think the report is wrong unless the two measures are told apart.
    - What checks out: the approved-to-energize total (8,926 MW in ERCOT's June overview, against 8,927 in the series).
    - Part at fault: writer. It should name the observation month and the metric.
    - Severity: minor.

11. **Two definitions of the same term**
    - Quotes: Definition, "from site commitment to firm, energized electrical capacity". Terms, "from interconnection request to energization".
    - Part at fault: writer, and a consistency check.
    - Severity: minor.

12. **"Equipment lead times" row**
    - Quote: "Substation transformer lead times were about 140 weeks in 2023, about 150 weeks in 2025 and now exceed 160 weeks."
    - What is true: Wood Mackenzie's Q2 2025 survey gave 128 weeks for power transformers and 144 weeks for generator step-up units; reports of "over 160 weeks" by Q1 2026 refer to step-up units (powermag.com, "Transformers in 2026"; woodmac.com). The report's sources are a trade article and a substack. The direction is right; the equipment class and the figures are loose.
    - Part at fault: search (secondary sources).
    - Severity: minor.

## 3. Company and capital rows

Capital table:
- GridCARE, Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr: right. Announced 14 May 2026 (businesswire.com/news/home/20260514546216).
- Emerald AI, Series A, USD 150 million, 25 August 2026, co-led by Energize Capital and DCVC: right. Valuation USD 1.05 billion (dcvc.com; cooley.com, 25 August 2026).
- Emerald AI, strategic round, USD 25 million, March 2026, led by Energy Impact Partners: right. Completed 31 March 2026 (fortune.com, 31 March 2026). Other outlets call it a seed extension.
- ThinkLabs AI, Series A, USD 28 million, March 2026, led by Energy Impact Partners with NVentures and Edison International: right (GlobeNewswire release, 31 March 2026).
- Prometheus Hyperscale, Form D, USD 30.3 million, 9 September 2026, investors not disclosed: right. USD 30.3 million sold of USD 34.8 million; first sale 30 June 2026.
- Georgia Power and Alabama Power, USD 26.5 billion DOE loan package, February 2026: right. Closed 25 February 2026 by the Office of Energy Dominance Financing (energy.gov fact sheet; ajc.com).

Company table:
- GridCARE: right (private, Series A as above).
- Emerald AI: right (private, Series A as above).
- ThinkLabs AI: right (private, Series A as above).
- Prometheus Hyperscale: wrong in part. Private is right, but "Early Stage VC" is a vendor label; the filing is a Form D exempt offering.
- Conduit Power: right. Private and backed by Grey Rock Investment Partners; partnership with Prometheus announced 3 September 2025 (businesswire.com/news/home/20250903895429).
- Applied Digital (APLD, Nasdaq): right. The USD 1.49 billion notes offering was proposed on 7 December 2026 (GlobeNewswire). The Base Electron agreement was signed in early October 2026; the 4 October date is consistent with the reports that Base Electron filed for its IPO five days later, on 9 October.
- Talen Energy (TLN, Nasdaq): right. Up to 1,920 MW to AWS through 2042, front of the meter (nasdaq.com; utilitydive.com). The deal dates from June 2025, not the last twelve months.
- Constellation Energy (CEG, Nasdaq): right, though the role line is generic and stale.
- NRG Energy (NRG, NYSE): wrong in part. Its role is overstated; see fault 6.
- Bloom Energy (BE, NYSE): right. Brookfield framework raised from USD 5 billion to USD 25 billion on 30 June 2026 (Business Wire, 30 June 2026).
- FuelCell Energy (FCEL, Nasdaq): right, but the role line is empty of substance.
- Portland General Electric (POR, NYSE): right. Five datacenter contracts for 430 MW across 2025 and early 2026 (the 8-K cited, sec.gov).
- Georgia Power and Alabama Power: right (subsidiaries of Southern Company, NYSE: SO).
- Missing, as weaknesses rather than failures:
  - VoltaGrid: private; USD 775 million primary round led by Blackstone and Halliburton, May 2026.
  - Crusoe: private; USD 3.9 billion Series F, September 2026.
  - Base Electron: private; IPO filing pending.
  - GE Vernova, the gas turbine maker whose order backlog sets the date for on-site gas power.
  - Williams, which builds dedicated gas power for datacenters.

## 4. What a principal would still want

- Load-side measures of the wait itself, such as months from a large-load request to energization by utility or grid, in place of the generator-queue charts.
- The on-site power providers with their capital (VoltaGrid, Crusoe, Base Electron), with turbine and engine lead times as the real constraint on that route.
- What ERCOT's Batch Zero verification report says. ERCOT scheduled it for filing with the PUCT on 10 December 2026, today, and it decides when Texas approvals resume.

## 5. What is strong (keep it)

- The two ERCOT trends: they are on the niche, the numbers match the values, and the gap between about 9 GW approved and under 4 GW drawn is a real insight.
- The policy and risk facts: the FERC show cause orders, the Abbott directive, the Act's 3 March 2027 FERC deadline and Base Electron's 31 March 2027 financial-close deadline are all real, correctly dated and the kind of thing an investor tracks.
- The capital rows: all six are verified, sourced to company releases or filings, and listed and private companies are never confused. Prometheus's Form D is named as the filing names it.
