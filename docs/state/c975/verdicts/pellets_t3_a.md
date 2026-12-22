# Verdict, reader A: US wood pellet production for export (pellets_t3b.md), read 21 December 2026

**NOT YET. Score 5 of 10** for "I would forward this to a partner".

How it was checked: three web searches ran, then the shared search allowance was spent. The rest was read page by page with `read_page.py`: about 35 of the report's own sources and some outside it. Rows I could not confirm are marked.

## What cost each point

| Points | Fault | Part that should have caught it |
|---|---|---|
| 2 | The reference numbers from S40 up are wrong in the text and in most company rows. A key risk opens RWE's share page. | assembly |
| 1.5 | The first trend's title rests on one month of one survey. US customs data shows the same month down, and the report's own two export figures cannot both be the whole picture. | series, writer |
| 1 | The largest US maker, Enviva, is described as of 2023, before its contracts were renegotiated in Chapter 11, and its row disagrees with the Timing section. | store, writer |
| 0.5 | No size of the market: no yearly US export total, no split by buyer country, nothing on Japan or the Netherlands, no capacity by maker. Fram is not a company row. | store |

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche sharply defined | pass | Scope, exclusions and terms are clear and useful. |
| 2. Trends: real number, series, source | fail | The values are real and match EIA, but the titles of trends 1 and 3 name September 2026 while the charts stop in May 2026, and trend 1's direction is contradicted by US customs. |
| 3. Companies right | pass, with weak rows | No status or round found wrong. Enviva, Orsted, Sumitomo and Mitsubishi rest on 2018 to 2023 facts. Fram is missing as a row. |
| 4. Last twelve months | pass | Dates checked are right. The list is mostly Drax corporate news; the Highland power and carbon capture project is missing. |
| 5. Open questions | pass | Real and specific. The best part of the report. The Enviva contract question is left in the risk table. |
| 6. Neutral | pass | No recommendation found. |
| 7. Forbidden items | pass, with padding | No mill, no held grid, no battery trend, no projection drawn as data. Some filler, quoted below. |

## Faults, most serious first

**1. References from S40 up point at the wrong pages. Blocks showing. Part: assembly.**
- "Enviva expected substantially all its revenue in 2023 from six customers, four of them in Europe" cites S54, which is RWE's "share at a glance" page. The true source is S57, Enviva's 2022 annual report, which does say it.
- "Enviva's production capacity for 2023 was contracted under long-term, take-or-pay contracts" cites S40, the Epes plant page, which says nothing of contracts. The true source is S43, the 2023 annual report.
- "Terminals that store pellets at a port and load them for export" cites S44, the Lightship Schedule 13D. S47, Woodville, fits.
- "Long contracts did not keep Enviva out of Chapter 11, which it left in December 2024" cites S41 and S40, two plant pages. S43 and S44 fit.
- The Timing stage line on Enviva's ten plants cites S58, an Orsted announcement, and S61, the page of the Ahoskie plant. The right pages, S41 (the plant list) and S40 (Epes, September 2025), are not cited there.
- Company rows carry strays: Drax cites S57 (Enviva's report), Highland S43 (Enviva's report), Lynemouth S46 and S47 (Highland and Woodville), TTEP S48 (Woodville), MGT S49 and S50 (Lynemouth).
- Most of these come right if 3 is added to the number, so a renumbering was applied to one part of the document and not to another. S45 and S60 are cited nowhere and are absent from the list. S54 is an orphan of a company that is not in the report.
- A check that each cited page holds the claim's own words or figures would have stopped this. An investor who clicks one of these stops trusting the rest, although the facts themselves are mostly right.

**2. "US wood pellet exports were higher in September 2026 than a year before". Blocks showing. Part: series and writer.**
- EIA's survey does say about 0.86 against 0.76 million short tons. US customs data (USDA Foreign Agricultural Service, by way of Biomass Magazine, 5 November 2026) says 857,136.9 tonnes in September, DOWN 1% from September 2025. The title's direction depends on the source, and the report does not say so.
- One month was chosen. In the same EIA reports, August 2026 was 0.71 million short tons against 785,142 in August 2025, about 10% lower, and July was level. My sum of EIA's months, January to September, is about 7.09 against 6.99 million short tons, up about 1.5%. That, and "down 0.3%" for January to May, is a flat trend, not a rise.
- The chart stops in May 2026. EIA's reports for June, July, August and September are public (the September one since 14 December), so the title names a month the reader cannot see on the chart.

**3. Two export figures side by side that do not fit, with no word on why. Blocks showing. Part: writer, series.**
- "UK customs counted 6.82 million tonnes ... in January to October 2026" is about 7.5 million short tons, to one country, in ten months. EIA's own total to all countries for nine months is about 7.1 million short tons. With an October of ordinary size, the UK alone would take nearly everything, leaving almost nothing for Japan, Denmark or the Netherlands.
- UK arrivals rose 12.4% over the ten months; EIA's exports were flat. A partner will ask which is true.
- The likely answer is that the EIA survey counts less than customs does: USDA gives 10.09 million tonnes for 2025; EIA's twelve months come to about 9.4 million short tons, or 8.5 million tonnes. The report needed one sentence on this, and a customs series beside the survey.
- Short tons and tonnes are mixed in one paragraph with no conversion.

**4. Enviva is described as it was in 2023. Should be mended. Part: store, writer.**
- "sells them under long-term take-or-pay contracts to customers in the United Kingdom, Europe and Japan; it made about 5.0 million tonnes in 2023, and its plant at Epes, Alabama, begun in 2022, is designed for more than one million tonnes a year."
- The same 2023 report (S43) says Enviva "renegotiated many of our long-term contracts" in Chapter 11 and was still negotiating others. The row leaves this out. It is the most important fact about the company's contracts.
- The Timing section says Epes began production in September 2025. The row still speaks of its design.
- The risk row gives the lesson "contracted volume alone does not show a sound business" but not the cause.

**5. "The price of US wood pellet exports was lower in September 2026 than a year before". Should be mended. Part: writer.**
- True for September (203.47 against 212.82) and August (203.25 against 207.09). False for June (209.46 against 207.73) and July (210.91 against 205.83), from EIA's own monthly reports. May was up 1.2%. The price has moved between about 203 and 213 for a year: flat.
- "Enviva's production capacity for 2023 was contracted under long-term, take-or-pay contracts" has no place in a price trend as written. It could have explained why the price hardly moves; it does not say so.

**6. "US utility pellet output is slightly above a year before". Should be mended. Part: writer.**
- One month (May, up 2.2%) is put in the title; the five months are 1.0% below. The Fact contradicts the title. The month is also seven months old.

**7. The biggest buyer's contract has no price. Should be mended. Part: store, writer.**
- The report gives Lynemouth's price (GBP 154 per MWh) but not that of Drax Power Station, although Drax's November 2026 presentation, S8, shows about GBP 110 per MWh in 2012 money and a 27% load factor on the same page as the 3 million tonnes the report quotes.
- It leaves out the rule in S14 that bears most on a US mill: the supply chain emission limit falls from 55.6 to 36.6 gCO2e per MJ, and wood from primary forest and old growth is excluded.
- It leaves out the government's statement in the same page that it "won't be extending subsidy to Lynemouth to run unabated after 2031".

**8. The last twelve months are a Drax diary. Should be mended. Part: writer (choice of events).**
- Nine of the fourteen entries are about Drax, among them the data centre, a job consultation, an NGO procedural review and an accounts investigation. The data centre line gives GBP 20 billion of figures and never says what it means for pellets.
- Missing: Highland Pellets' application, announced by the US Army Corps of Engineers on 23 March 2026, for a biomass power plant with carbon capture beside its mill (Biomass Magazine, 8 April 2026). It would be a home market for wood fibre and matters to a venture reader.
- Just outside the window but still decisive: Drax said on 11 December 2025 it had no near or medium term plan to add pellet capacity. The report has only the "paused Longview pellet project".

**9. Repetition and stilted lines. Minor. Part: writer.**
- Drax's 14.98 TWh against about 6 TWh appears in Risks, Open questions (as "less than half") and Timing. The Lynemouth terms appear in Policy, Timing and the event list. EIA's September figures appear in trend 1, trend 3 and Timing.
- "The publisher gives no value for 2019." appears twice inside a Fact. It is a chart note.
- "its tonnage rounded" and the repeated "(as of 21 December 2026)" read as machine words.
- The Ofgem Policy line gives no reason why it matters to a US mill; the misstatement was about Latvia.

## Capital and company rows

| Row | Result |
|---|---|
| Capital: Archer Forest Products, 80%, Albioma, 2 July 2026 | right (Albioma press release). The seller, Fram, keeps 20%. The table leaves out Fram; Timing names it. |
| Drax Group plc, LSE: DRX | right. About 2.3 million tonnes at US mills, two satellite plants closed: confirmed in S8 and S30. |
| Enviva, LLC, private | right on status and on December 2024: 43.0%, 35,834,243 and 13,070,810 shares stand in the Schedule 13D. Stale on business. |
| Woodville Pellets LLC, Graanul Invest | right (company page: 496,000 short tons, bought June 2019). |
| Northflare Energy, USTC | right (USTC, 29 September 2026). The row does not name its five US mills. |
| Archer Forest Products | right (Albioma site). |
| Highland Pellets, OIC, USD 135 million, 2020 | right on OIC's page. Whether any later financing exists: could not verify. Sources cell carries a stray. |
| TTEP Lynemouth Power Ltd | right (Companies House, TTEP UK&I). |
| TTEP | right (equal partnership of TotalEnergies and EPH). |
| MGT Teesside Ltd | right (Companies House; its own site names Enviva). Who stands behind Chaptre is not said. |
| Sumitomo, TSE: 8053 | the 2018 contract is right (Enviva Partners 2018 report). Whether it still stands: could not verify. |
| Mitsubishi, Tokyo: 8058 | the 2018 contract is right. The same report shows a further 450,000 tonnes a year through a joint venture, which the row omits. Whether either still stands: could not verify. |
| Orsted, Nasdaq Copenhagen | right for 2023. Whether it buys today: could not verify. |
| Missing | Fram Renewable Fuels: three mills besides its share of Archer. Smaller: Peak Renewables (Dothan), LJR. Marubeni, a contracted buyer in the same 2018 report. |

## Numbers a principal would miss, and the page that gives each

- US exports in 2025: more than 10.09 million tonnes, up more than 1%. USDA, in Biomass Magazine, 19 February 2026: https://biomassmagazine.com/tag/pellets/4 (listing; the article is "USDA: US wood pellet exports top 10.09 million metric tons in 2025"). With S38's 7.23 million tonnes, the UK took about 72%.
- October 2026: 879,452.8 tonnes, up nearly 6% on October 2025, a newer month than any in the report. https://biomassmagazine.com/articles/usda-us-wood-pellet-export-volumes-expand-in-october
- September 2026: 857,136.9 tonnes, down 1%. https://biomassmagazine.com/articles/usda-us-wood-pellet-exports-at-857137-tons-in-september
- UK demand: a record 10.35 million tonnes expected in 2026, with 10.15 million imported (a USDA forecast, to be labelled so). https://biomassmagazine.com/articles/report-uk-wood-pellet-consumption-expected-to-expand-4-in-2026
- Landed value in the UK, from the report's own S5 and S6: about GBP 172 a tonne in January to October 2026 against about GBP 185 a year before, down about 7% (my division). A better price fact than trend 3, and it was in the tool's hands.
- Capacity by maker, tonnes a year, my sums from the Southern Environmental Law Center's plant table of 13 May 2026 (an advocacy group; it should be labelled so): Enviva about 7.7 million at ten plants, Drax 3.0 million at five, Fram about 1.3 million at four, Archer among them. It also lists proposed mills at Adel, Georgia (1.2 million) and Grenada, Mississippi (0.75 million, Highland). https://www.selc.org/resource/southeast-u-s-wood-pellet-plants-exporting-to-europe/selc_woodpelletexportmap_2026_0513_maptable/
- Permit sizes the report has in its own sources and leaves out: Highland FR from 150,000 to 180,000 tonnes (S24).
- Drax's contract price, about GBP 110 per MWh in 2012 money (S8), and the 36.6 gCO2e per MJ limit (S14).

## What a principal would still want

1. The size and split of the trade: tonnes by buyer country and capacity by maker, on one unit.
2. What a tonne costs to make against what it sells for, and why Enviva failed on contracted volume.
3. Where demand could come from after March 2031, when both UK contracts end: Japan, carbon capture, aviation fuel, home power.

## What is strong, not to be broken by a mend

1. The open questions and the risk table: specific, sourced in substance, and tied to April 2027 and 30 December 2026.
2. The facts behind the bad reference numbers: nearly every figure I opened (Drax, Lynemouth, Albioma, UK customs, Alabama, Arkansas, Louisiana) is exact.
3. The honesty of "No new money of the twelve months was found" and the clear, neutral definitions.
