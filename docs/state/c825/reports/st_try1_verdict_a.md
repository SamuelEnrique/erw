NOT YET, 3/10

Verdict on runs/c825/reports/st_try1.md (battery storage where curtailment is rising, US), judged on 10 December 2026 with web search (about 20 searches and fetches). Under the owner's ruling of 10 December 2026, batteries in the niche, the trends or the company list are not a fault in themselves.

## The seven bar lines

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | fail | The sub-segments are chemistries taken from whatever the search found (zinc for "microgrid and C&I", FERC 841 resources "down to 100 kW"). It names no grid where curtailment is rising, and the company list breaks its own out-of-scope lines (residential, thermal, recycling). |
| 2 | Real number, real series, source | pass, with mends | Every Fact equals its listed values. CAISO May 2026 solar plus wind (1,361,346 + 87,639 MWh) matches S&P Global's reported 1.449 TWh record. But the titles leave out "CAISO", the source line names SPP for a CAISO-only series, and the 747% and 2,346% come from a low-base November. |
| 3 | Companies right, true status, latest round | fail | Natron Energy appears as an active private company with a gigafactory under way, but it ceased operations on 3 September 2025. Antora's USD 550 million Series C (July 2026) is given as "[not confirmed]". A capital row's investor is cut to "T". |
| 4 | Last twelve months stated | fail | Four of the five events are Form Energy. The fifth (Redwood) is a recycler, which the report itself puts out of scope. It misses the record CAISO curtailment of spring 2026, Treasury's FEOC guidance (Notice 2026-15), Q2 2026's record deployments, and the 2026 rounds of Antora, Base Power and EnerVenue. |
| 5 | Open questions named | fail | Question 1 asks whether deployments fall in 2026, but data through Q3 2026 already answer it (year to date up 20%). The FEOC question ignores the February 2026 guidance. The niche's central question is missing: why CAISO curtailment rose about 221% year on year while its battery fleet grew. |
| 6 | Neutral | pass | It states and compares and never recommends or picks a winner. |
| 7 | None of the forbidden items | fail | It cites a market-report mill (S81, "Energy Storage Systems Market: $532Bn, 15.4% CAGR"), uses filler role lines, and leans on private-market data vendor pages for facts. I found no held-grid figure. |

## Faults, most serious first

1. Natron Energy, a dead company, is presented as live.
   Report: "Natron Energy | | Private | Sodium-ion battery maker | Produces sodium-ion batteries; North Carolina gigafactory broke ground in 2025". The scope also leans on it for a whole sub-segment, and the capital table lists its January 2024 Series F.
   True: Natron ceased operations on 3 September 2025 after failing to raise new funding. The USD 1.4 billion North Carolina factory was halted and about 95 staff were laid off (ess-news.com/2025/09/03/us-sodium-ion-specialist-natron-energy-ceases-operations; techcrunch.com/2025/09/05/natrons-liquidation-shows-why-the-us-isnt-ready-to-make-its-own-batteries).
   At fault: checks (no status check that a company still operates) and search (the only source is S67, a July 2025 blog).
   Severity: blocks showing.

2. A market-report mill is cited, and in load-bearing places.
   Report: "S81 (web): Energy Storage Systems Market: $532Bn, 15.4% CAGR https://www.nextmsc.com/...", cited for the Timing stage, a Risk row and two open questions.
   At fault: checks (the mill blocklist does not catch nextmsc.com).
   Severity: blocks showing.

3. Antora's 2026 round is missed, and the round given for it is wrong.
   Report: "Antora Energy | | Private | Energy storage company | Venture-backed energy storage company | [not confirmed]".
   True: Antora closed a USD 550 million Series C, announced 30 July 2026 and co-led by Eclipse and G2 Venture Partners (energy-storage.news/antora-energy-closes-us550-million-series-c-to-scale-us-thermal-battery-deployment; pv-magazine-usa.com/2026/08/03). Antora also makes thermal batteries, which the report's own scope excludes ("Pumped hydro, thermal storage and electric vehicles").
   At fault: search (rounds) and checks (company against scope).
   Severity: blocks showing.

4. Companies and events contradict the report's own out-of-scope lines.
   Base Power: the scope excludes "Residential behind-the-meter batteries", yet Base Power, a residential home-battery company (Base Core, subscription, Texas), is listed.
   Redwood Materials: the scope excludes "Battery materials recycling", yet Redwood's Series E is one of the five events of the last twelve months.
   A partner reads this as a list padded with whatever raised money.
   At fault: checks (no rule that companies and events must sit inside the stated scope) and writer.
   Severity: should be mended. Together with fault 3, it blocks.

5. A stale forecast is presented as a live risk and an open question.
   Report: "Utility-scale deployments are set to decline in 2026" and "Will utility-scale battery deployments fall in 2026 after the 2025 record?"
   True: S78 is a Utility Dive article of 30 September 2025. By December 2026 the data are in. SEIA/Benchmark report 48.3 GWh in operation in the first nine months of 2026, up 20% (energy-storage.news/us-energy-storage-deployments-for-first-nine-months-of-2026-up-20-from-last-year), and a record 18.9 GWh in Q2 (pv-magazine-usa.com/2026/09/30). Wood Mackenzie withdrew its contraction forecast.
   At fault: checks (no age limit on a forecast source when actuals exist) and search.
   Severity: should be mended.

6. The niche's link is never drawn.
   Trends 1 and 2 show curtailment rising, and trends 3 and 4 show batteries rising. Nothing says whether batteries absorb curtailment, or why CAISO curtailment hit a record (1.449 TWh in May 2026, up 221% year on year, per S&P Global) while its fleet passed 16 GW. Grid Status reports that midday curtailment grew by about 2 GW despite more battery charging (blog.gridstatus.io/batteries-boom-but-solar-slides-in-caiso). That is the investment question of this niche, and it is absent from the trends, the risks and the open questions.
   At fault: writer (the open-question prompt) and search.
   Severity: should be mended.

7. The FEOC guidance is treated as still to come.
   Report: "Federal guidance on foreign-sourced battery materials, which one report says could shift deployment" is listed under "Not known".
   True: Treasury and the IRS issued Notice 2026-15 on 12 February 2026, interim FEOC material-assistance guidance covering storage (irs.gov newsroom; troutman.com/insights/treasury-and-irs-issue-feoc-material-assistance-guidance). The proposed regulations and safe-harbour tables are still pending. Neither the Policy section nor the twelve months mentions the notice.
   At fault: search.
   Severity: should be mended.

8. An investor name is truncated.
   Report: "| 2026-08 | Form Energy | Series G ... | 750 million USD | T | S105 |". It should read T. Rowe Price, as the Companies row says.
   At fault: writer, or the table formatter's checks.
   Severity: should be mended (a partner sees it at once).

9. Three CAISO battery figures appear with no explanation.
   Trend 3 gives 17,266 MW (EIA, end of October) and quotes Amperon's "17,023 MW" for mid-2026. Timing gives Modo's "16.2 GW" on 13 August 2026. The bases differ, but the report never says so.
   At fault: writer and checks (two figures for one thing).
   Severity: should be mended.

10. The trend titles and source lines mislead.
   "Monthly curtailed solar energy is well above a year earlier" does not say CAISO. The source line reads "CAISO, ERCOT and SPP" for a CAISO-only series, and SPP is a held grid. Picking one November against the last (22,747 MWh, the base behind the 747%) inflates the change: year to date is the honest comparison. The Facts also append older figures (CAISO 2024 annual, January to May 2025 wind) that compete with the 2026 numbers.
   At fault: writer.
   Severity: should be mended.

11. Policy pads.
   The one Policy item is a FERC comment notice on a complaint by five storage developers against ISO New England, a held grid with little wind and solar curtailment. It has no bearing on this niche. The 48E paragraph is correct (30% through 2033, then 75%, 50%, zero) and useful. The FEOC 55% threshold for storage that begins construction in 2026 is also correct, but it sits under Risks, not Policy.
   At fault: search (relevance filter) and writer.
   Severity: should be mended.

12. Filler and stilted lines.
   "Makes energy storage technology solutions and services" (Fluence). "Venture-backed energy storage company" (Antora and Base Power). "Energy storage company" (Kind, twice). "Among the public money found are a provisional grant" (grammar). The Amperon quote with " , " inside.
   At fault: writer.
   Severity: minor, but they add up.

13. Weak references.
   - S62 research.mental-momentum.ai (an AI-generated page, 2024) defines the main sub-segment.
   - S67 quickmarketpitch.com (a blog) is the source for the iron-air and Natron facts.
   - S69 fliarbi.com, S31 tycorunenergy.com (a vendor blog) and S3 deyeess.com (a vendor) are used for definitions.
   - S93 is a syndicated release on a "lifestyle" subdomain.
   - S120, a personal Substack, carries the stage figure (48 GW / 128 GWh).
   - S100 Forge and S102 and S111 Sacra are private-market data vendor pages, PitchBook in kind. The underlying facts check out against press releases (Kirkland and Latham on the credit facility, Redwood's own release), so cite those instead.
   At fault: search and checks.
   Severity: should be mended.

## Company and capital rows

Companies:
- Eos Energy Enterprises, EOSE, public: right (Nasdaq, EOSE quote pages; Q4 2025 results reported 26 February 2026).
- Fluence Energy, FLNC, public: right (Nasdaq; fiscal 2026 results of 23 November 2026, net loss USD 273.9 million after an August guidance cut). The role line is filler.
- Energy Vault, NRGV, public: right (NYSE). The Jupiter Power 100 MW/200 MWh ERCOT agreement is right (June 2025, Business Wire). Its 2026 turn toward AI data-centre power is not mentioned.
- Form Energy, private, Series G USD 750 million, August 2026, led by T. Rowe Price: right (announced 12 August 2026, techcrunch.com/2026/08/12; energy-storage.news). The June 2026 IPO bank report is right (Axios Pro, 17 June 2026), and no filing has been made.
- EnerVenue Holdings, private, USD 300 million, Q1 2026: right but incomplete. It was a USD 300 million extension of the Series B, announced 31 March 2026 and led by Full Vision Capital, with manufacturing in Changzhou, China, which matters for FEOC (enervenue.com/press/henning-rath-ceo-300m-series-b).
- Antora Energy, private, "[not confirmed]": wrong. It raised a USD 550 million Series C on 30 July 2026, co-led by Eclipse and G2. It is also out of the report's own scope (thermal).
- Base Power, private, USD 1 billion, 2026: right in amount but incomplete. It was a Series D announced 3 August 2026, led by Ribbit, Addition, Valor and JPMorganChase's Strategic Investment Group, at USD 13 billion post-money (businesswire.com/news/home/20260803203117). It is out of the report's own scope (residential).
- Natron Energy, private, Series F-II USD 55.4 million, April 2025: wrong as a live company (ceased operations September 2025). The F-II round itself (Intel Capital lead) is right as history.

Capital:
- 2026-08 Form Energy Series G USD 750 million: right, except the investor is truncated to "T".
- 2024-09 Form Energy DOE provisional grant USD 150 million, Weirton WV: right (capito.senate.gov). It falls outside the twelve months.
- 2024-01 Natron Energy Series F USD 189 million: could not verify from a primary source (aggregators agree on USD 189 million around January 2024). The company is defunct and the row is outside the window.

Named in prose with no row and no status: NextEra Energy Resources, Vistra, FlexGen, Peak Energy.

Missing obvious companies (a weakness, not a failure): Tesla (Megapack, the largest US supplier); the merchant developers who actually charge on curtailed hours in ERCOT and CAISO (Jupiter Power, Plus Power, Key Capture); and Peak Energy, now that Natron is gone.

## What a principal would still want

- A curtailment figure and a battery figure set side by side for the same grid, with the answer to why curtailment rose anyway (midday charging saturation, duration, transmission).
- The 2026 rounds in this niche in one capital table (Form, Antora, Base, EnerVenue and other 2026 raises), each with its lead and month.
- ERCOT curtailment (allowed) beside CAISO's, so the niche is not one grid.

## What is strong (keep it)

- The four trend Facts compute exactly from their listed values, and the CAISO curtailment series agrees with independent reporting (the May 2026 record of 1.449 TWh).
- Form Energy's coverage is accurate and well dated: Series G, valuation, credit facility, IPO report stated with its caveat.
- The 48E schedule and the 55% FEOC threshold are correct, and the tone stays neutral throughout.
