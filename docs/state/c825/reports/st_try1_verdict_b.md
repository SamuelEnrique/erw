NOT YET, 3 / 10

Verdict on runs/c825/reports/st_try1.md (battery storage where curtailment is rising, US; run 20261210T100854Z-052bef). Judged on 10 December 2026, so the last twelve months run from December 2025 to December 2026. Web search worked (about 25 searches). Batteries are allowed back into niches since 10 December 2026, so the battery titles are not counted as faults.

## 1. The seven bar lines

| # | Line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | FAIL | The definition and in-scope list cover every grid battery. "Where curtailment is rising" does nothing in Companies, Capital or Timing, and the report breaks its own scope: a residential battery company (Base Power), a thermal battery company (Antora) and a recycler (Redwood) all appear although their categories are out of scope. |
| 2 | Real number, real series, source per trend | PASS (weak) | All four Facts equal the values listed, and the CAISO April and May 2026 totals match CAISO's own Key Statistics. But the year-on-year comparison uses a single month of a strongly seasonal series, Trends 1 and 2 add stale side figures from 2024 and early 2025, and no trend links batteries to curtailment. |
| 3 | Companies right, status and latest round | FAIL | Natron Energy is listed as a private, producing sodium-ion maker, but it stopped operating in September 2025. Antora's USD 550 million Series C of July 2026 is shown as "[not confirmed]". The capital row lists Form Energy's investor as "T". Base Power and EnerVenue rows have no round name or lead. |
| 4 | Last twelve months stated | FAIL | The five events are real and dated right, but three are Form Energy, one (Redwood) is out of scope, and one is a research article. Missing: ERCOT RTC+B going live (5 Dec 2025), CAISO EDAM launching (1 May 2026), record CAISO curtailment in spring 2026, the Section 301 battery tariff at 25% (1 Jan 2026), FEOC Notice 2026-15 (Feb 2026), Fluence's collapse, and the Antora, Base Power and EnerVenue rounds. |
| 5 | Open questions named | FAIL | Question 1 has already been answered (2026 deployments are up, not down). The question at the centre of the niche is never asked: CAISO curtailment more than tripled year on year while the battery fleet grew, so are batteries absorbing curtailment at all? |
| 6 | Neutral | PASS | It never picks a winner or makes a recommendation. |
| 7 | None of the forbidden items | FAIL | It cites a market-report mill (S81, "Energy Storage Systems Market: $532Bn, 15.4% CAGR") three times, plus filler sentences. There are no figures from a held grid. |

## 2. Faults, most serious first

1. "Natron Energy | | Private | Sodium-ion battery maker | Produces sodium-ion batteries; North Carolina gigafactory broke ground in 2025 | Series F-II, USD 55.4 million, April 2025"
   - What is wrong: Natron is not operating. It ceased operations and began liquidating in early September 2025, and the North Carolina plant was cancelled (ess-news.com/2025/09/03/us-sodium-ion-specialist-natron-energy-ceases-operations; techcrunch.com/2025/09/05/natrons-liquidation-shows-why-the-us-isnt-ready-to-make-its-own-batteries; manufacturingdive.com/news/sodium-ion-battery-natron-energy-shutters-halts-nc-factory-plans/759479). It is also the only named company in the sodium-ion sub-segment, and the capital row "2024-01 | Natron Energy | Series F" offers a dead company as a funding signal. The source is a content site (S67, quickmarketpitch.com, "July 2025").
   - Part at fault: search (no status check for "ceased operations" or "liquidation") and checks (a company whose only source is over a year old should be re-verified before it is shown).
   - Seriousness: blocks showing.

2. "S81 (web): Energy Storage Systems Market: $532Bn, 15.4% CAGR https://www.nextmsc.com/..."
   - What is wrong: this is a syndicated market-size seller of the kind the bar forbids. It is cited in Timing ("S120, S61, S62, S81"), in Risks ("S10, S81") and in two open questions.
   - Part at fault: checks (the source blocklist does not catch nextmsc.com, or titles with "Market: $...Bn" and "CAGR").
   - Seriousness: blocks showing.

3. Scope against companies: "Out of scope: Residential behind-the-meter batteries" and "Pumped hydro, thermal storage..." and "Battery materials recycling...", yet the report lists "Base Power | Private | Energy storage company" and "Antora Energy | Private | Energy storage company", and names Redwood Materials in "The last twelve months".
   - What is true: Base Power sells home batteries in Texas, and energy-storage.news headlines its 2026 USD 1 billion Series D as being "for US residential BESS". Antora makes thermal batteries ("Antora Energy closes US$550 million Series C to scale US thermal battery deployment", energy-storage.news). Redwood is a battery recycler.
   - The report contradicts itself, and "Energy storage company" hides each company's real kind.
   - Part at fault: checks (a company's kind is not tested against the out-of-scope list) and writer (generic "Kind" labels).
   - Seriousness: blocks showing.

4. "| 2026-08 | Form Energy | Series G, iron-air long-duration battery production | 750 million USD | T | S105 |"
   - What is wrong: the investors cell is cut to one letter. The Companies table says "led by T. Rowe Price", which is right (energy-storage.news, techcrunch.com 2026/08/12). The writer's split on "." truncated it.
   - Part at fault: writer, with checks (a one-character investor field should fail).
   - Seriousness: blocks showing. A partner would stop reading here.

5. Open question 1: "Will utility-scale battery deployments fall in 2026 after the 2025 record?" and the Risks row "Utility-scale deployments are set to decline in 2026"
   - What is true: as of 10 December 2026 the year has nearly answered this. Q2 2026 was the largest quarter on record (seia.org/news/largest-quarter-on-record-for-energy-storage). The first nine months of 2026 reached 48.3 GWh, 20% more than a year earlier, with 40.8 GWh utility-scale (energy-storage.news, "US energy storage deployments for first nine months of 2026 up 20% from last year"; pv-magazine-usa.com 2026/11/30).
   - The risk rests on a 2025 Utility Dive forecast (S78), and the question itself says H1 2026 installations were a record. So the report contradicts itself and builds a risk on a forecast that turned out false.
   - Part at fault: search (no current-year deployment data was fetched) and checks (no test that a forecast's year has already passed).
   - Seriousness: blocks showing.

6. Antora row: "Latest round | [not confirmed]"
   - What is true: Antora closed a USD 550 million Series C in July 2026, co-led by G2 Venture Partners and Eclipse (energy-storage.news; pv-magazine-usa.com/2026/08/03/antora-raises-550-million-for-u-s-made-thermal-battery-storage). The Mercom source the report cites (S87, 9M 2026) almost certainly lists it.
   - Part at fault: search.
   - Seriousness: should be mended. It matters less once Antora leaves the list as out of scope.

7. The last twelve months misses the events that define this niche:
   - ERCOT went live with Real-Time Co-optimization plus Batteries on 5 December 2025 (ercot.com/news/release/12052025-ercot-goes-live). This is the biggest market-design change for Texas batteries in years, and the report's Texas revenue risk ignores it.
   - CAISO and PacifiCorp launched EDAM on 1 May 2026 (caiso.com news release, "EDAM is live"), which widens the market for California's midday surplus.
   - CAISO set curtailment records in spring 2026: about 1.46 million MWh in April, and 1,448,995 MWh in May, up 221% year on year (S&P Global; CAISO Key Statistics May 2026). The report's own series shows this, but Timing does not mention it.
   - Section 301 tariffs on Chinese non-EV lithium-ion batteries rose to 25% on 1 January 2026 (USTR notice of 18 Sep 2024; energy-storage.news).
   - FEOC interim guidance arrived in Notice 2026-15 on 12 February 2026. The FEOC risk speaks of "federal guidance" without naming it.
   - Fluence, a listed company in the table, fell about 77% in a year, cut its 2026 revenue guidance twice over problems at its Houston factory, and named an interim CEO and CFO (Trefis, Finviz items, 2026). Eos is down about 89% over a year (Fox Business quote, Oct 2026).
   - Rounds in the window: Base Power USD 1 billion Series D (mid-2026), Antora USD 550 million (July 2026), EnerVenue USD 300 million (31 Mar 2026).
   - Part at fault: search (event search is narrow and anchored on one company) and writer (three of five events are Form Energy).
   - Seriousness: blocks showing.

8. The central question of the niche is missing, and no trend links batteries to curtailment. The report shows CAISO curtailment more than tripling in spring 2026 and CAISO battery power at a record 17.3 GW in the same year, but never asks why both rise together. Possible answers include batteries saturating at midday, transmission limits, and the lack of price spread. There is no series of negative-price hours or of battery charging during curtailment hours.
   - Part at fault: search (series selection) and writer (open questions).
   - Seriousness: should be mended.

9. Three figures for one thing, the CAISO battery fleet:
   - "17,266 MW" at the end of October 2026 (EIA, Trend 3)
   - "As of mid-2026, CAISO's capacity has grown to 17,023 MW" (amperon quote, same paragraph)
   - "2026-08-13: CAISO's benchmarked battery fleet reached 16.2 GW" (Timing)
   - None is reconciled. The amperon quote also has a stray mark: "relative to grid size , still roughly 33%".
   - Part at fault: writer and checks (repeated quantities with different values).
   - Seriousness: should be mended.

10. Timing evidence: "The deployment of battery storage is heavily bifurcated and dominated almost entirely by CAISO and ERCOT. [S62]"
    - S62 is research.mental-momentum.ai, an AI-generated page titled "How Is Grid Battery Storage Changing in 2024".
    - It is also out of date. Through Q3 2026 Arizona (7.7 GWh) added more utility-scale storage than California (6.8 GWh), behind Texas (12.3 GWh) (pv-magazine-usa.com 2026/11/30).
    - The stage figure "48 GW / 128 GWh ... April 2026" comes from a Substack post (S120) when EIA or SEIA would serve.
    - Part at fault: checks (source trust) and search.
    - Seriousness: should be mended.

11. Other weak sources a careful investor would not trust:
    - Vendor blogs used to define the niche: S2 solarig.com, S3 deyeess.com, S31 tycorunenergy.com.
    - Content and listicle sites: S67 quickmarketpitch.com (Natron and the iron-air scope line), S69 fliarbi.com "KPIs & Analytics" (EnerVenue), S106 energystartups.org (Fluence).
    - Private-market data vendors used as event sources: S100 forgeglobal.com, S102 and S111 sacra.com.
    - A press-release syndication page: S93 lifestyle.capitolhilltimes.com.
    - Each fact has a better source available: the company's release, energy-storage.news, Utility Dive, EIA, CAISO.
    - Part at fault: checks.
    - Seriousness: should be mended.

12. Filler sentences:
    - "Makes energy storage technology solutions and services" (Fluence)
    - "Venture-backed energy storage company" (Antora and Base Power, twice)
    - "Among the public money found are a provisional grant ..." (stilted, and singular "grant" with plural "are")
    - The Companies paragraph names NextEra Energy Resources, "Vistra Energy" (the company is Vistra Corp), Peak Energy and FlexGen, none of which has a row.
    - Part at fault: writer.
    - Seriousness: should be mended.

13. Trends 1 and 2 pad the Fact with stale figures: "CAISO curtailed 3.4 million megawatthours ... in 2024" and "Wind curtailments rose by 26.3% in the first five months of 2025".
    - The headline comparison is November 2026 against November 2025 for a seasonal series. "747% more" and "2,346% more" are true to the values, but a principal would rather see a spring-on-spring or trailing-twelve-month comparison (May 2026 was up 221% year on year).
    - Neither title names CAISO, and the Source line says "CAISO, ERCOT and SPP" although each chart is CAISO only. The line names a held grid for no reason.
    - Part at fault: writer.
    - Seriousness: minor.

14. The Policy section pads more than it helps. The 48E sentence is correct: under the 2025 law storage keeps the full credit through construction start in 2033, then 75% in 2034 and 50% in 2035. But the only dated item is an ISO New England complaint, which concerns a held grid with little curtailment, so it does not bear on this niche. RTC+B, EDAM, Notice 2026-15 and the Section 301 step-up all belong here instead.
    - Part at fault: search.
    - Seriousness: should be mended.

15. Risks: the fire example is Gateway in May 2024, while Moss Landing (January 2025), the fire that drove most of the later moratoriums, is not mentioned.
    - Part at fault: search.
    - Seriousness: minor.

## 3. Company and capital rows

Companies:
- Eos Energy Enterprises, EOSE, Public: right. It trades on Nasdaq. The zinc BESS role is right per its FY2025 10-K.
- Fluence Energy, FLNC, Public: right. It trades on Nasdaq. The role text is filler, and its 2026 turmoil is missing.
- Energy Vault, NRGV, Public: right. It trades on NYSE. The extra 100 MW / 200 MWh for Jupiter Power in ERCOT is right (Business Wire, 4 June 2025).
- Form Energy, Private, Series G, USD 750 million, August 2026, led by T. Rowe Price: right (energy-storage.news; techcrunch.com 2026/08/12). The June 2026 IPO-bank report is right (Axios Pro, 17 June 2026).
- EnerVenue Holdings, Private, USD 300 million, Q1 2026: right but incomplete. It was a Series B extension announced 31 March 2026, led by Full Vision Capital (enervenue.com press; energy-storage.news).
- Antora Energy, Private, "[not confirmed]": wrong. The latest round is the USD 550 million Series C of July 2026, co-led by G2 Venture Partners and Eclipse. Antora makes thermal batteries, which are out of scope.
- Base Power, Private, USD 1 billion, 2026: right in amount and year, but incomplete. It was a Series D, reported in June to August 2026 (energy-storage.news "Base Power raises another US$1 billion in Series D"). No lead is given. Base Power is residential, which is out of scope.
- Natron Energy, Private, Series F-II, USD 55.4 million, April 2025: wrong. The company ceased operations in September 2025 and is being liquidated. The April 2025 round appears only on aggregator pages and could not be verified from a primary source.

Capital:
- 2026-08 Form Energy, Series G, USD 750 million, investors "T": wrong as written. The lead is T. Rowe Price. The amount and month are right.
- 2024-09 Form Energy, DOE grant, USD 150 million: right. Form was selected in September 2024 for award negotiation of up to USD 150 million (energy.senate.gov, Sept 2024). I found no report of cancellation. A grant database lists it as awarded in January 2025; I could not verify that against a DOE page.
- 2024-01 Natron Energy, Series F, USD 189 million: could not verify the round name. A Form D raise of about USD 189 million in January 2024 is reported only by aggregators. The company is now defunct, so the row misleads in any case.

## 4. What a principal would still want

- The link between the two halves of the niche: hours of negative or near-zero prices in CAISO and ERCOT, battery charging during curtailment hours, and the midday-to-evening spread, so the reader can see whether batteries are absorbing curtailment or saturating.
- The real deal flow of 2026 in this niche: developers and operators (Tesla Energy as the largest supplier, merchant developers such as Jupiter Power and Plus Power), optimisation software, and the long-duration challengers with live rounds. Natron, Base Power and Antora should not stand in for them.
- The market-design events of the year (RTC+B, EDAM, FEOC Notice 2026-15, the Section 301 step-up) and what each does to battery revenue.

## 5. What is strong, so a mend does not break it

- Each of the four trends draws a real, long public series (CAISO curtailment, EIA battery buildout) with the full values and a source line. The Facts' arithmetic is exact, and the April and May 2026 totals match CAISO's Key Statistics.
- The Form Energy work is accurate and well dated: the Series G, its lead and valuation, the IPO-bank report with its caveat, the 45X-backed credit facility and the DOE grant.
- It stays neutral throughout. The FEOC 55% threshold and the 48E phase-down are stated correctly.
