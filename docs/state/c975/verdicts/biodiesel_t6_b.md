# Verdict: Renewable diesel and biodiesel made in the US (biodiesel_t6b), reader b, 21 December 2026

**NOT YET. Score 6 of 10.** The facts are unusually accurate. It is held back by one wrongly dated deal, a machine-made paragraph that repeats itself, and by leaving out two things an investor in this market asks first: the California credit price, and how full the renewable diesel plants are.

How it was checked: web search was refused on all three tries (the session's shared allowance was spent). I opened the primary pages directly with read_page.py: SEC filings, EPA, EIA, IRS, USTR, USDA, the California Air Resources Board, trade press and company pages. Without search I could not sweep for rounds or events the report does not mention, so "missing" below means missing from pages I could open.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Two fuels, US plants, clear in and out of scope. The report then breaks its own scope with LanzaJet (fault 4). |
| 2. Trends: number, chart, source | Pass, thin | The figures I recomputed match the values: biodiesel 26,362 for January to September; D4 credits 7,649,299,403 for January to November, 84% of 9.07 billion. No projection is drawn as data. But three of four trends are output counts, none is about feedstock price or margin, and the D4 source line names no publisher. |
| 3. Companies and rounds | Fail, narrowly | All 34 company rows hold on status. One capital row of ten has a wrong date (Southern Energy), and two rows leave out the terms that matter (LanzaJet, Montana Renewables). No listed company is given a venture round. |
| 4. Last twelve months | Pass, with a gap | The events I checked are real and dated right. Missing: the US Trade Representative's proposed tariffs of 25 November 2026 and the end of the emergency-powers tariffs in February 2026. |
| 5. Open questions | Pass | Specific to this market, with figures. The first one is mostly answered by its own numbers and leaves out exports (fault 6). |
| 6. Neutral | Pass | No winner, no recommendation. |
| 7. Forbidden things | Fail, on filler only | One restating sentence and one three-sentence block printed twice (fault 2). No market-report mill, no pitchbook.com, no storage trend, no held-grid figure. |

## 2. Faults, most serious first

1. **The state credit market is in scope and has no number.**
   - Words: scope says "the credits of state clean fuel standards"; the terms list has "Low Carbon Fuel Standard credit: A California credit, priced per tonne". No price appears anywhere.
   - True: the page the report cites for that definition (S2) shows an average of USD 90.93 a tonne for 7 to 13 December 2026. The Phillips 66 filing it also cites (S38) gives USD 80.82 for the third quarter of 2026 against USD 53.40 a year before, in the same table as the soybean oil price the report did take.
   - Why it matters: this is one of the three credits that pay for a gallon, and it rose by half in a year.
   - Part at fault: writer (it had the source open), then checks (an in-scope item with no fact). Should be mended before showing.

2. **One entry of the last twelve months is a dump, and repeats the report word for word.**
   - Words: the entry "2026-03-27: EPA counted 2,513,591,893 D4 and D5 credits left over from 2024..." runs to about fifteen sentences on four subjects: leftover credits, compliance deadlines, plant gate costs, and 45Z worth.
   - Repeated: "EPA projected what a gallon would cost at the plant gate in 2026, by raw material and before tax credits. For renewable diesel it put USD 4.37 from soybean oil, USD 3.80 from corn oil and USD 3.56 from waste fats and used cooking oil. For biodiesel it put USD 3.64, USD 3.10 and USD 2.88." It is printed twice, once under Evidence and once here.
   - Filler that restates the niche: "Biodiesel and renewable diesel are two fuels: they are made from the same fats and oils, but by a much different process." The definition already says this.
   - The figures I looked up are right (EPA document 420r26011). The placing is what a partner would wince at.
   - Part at fault: writer (joins every fact from one source under one date), checks (no test for a sentence printed twice). Should be mended before showing.

3. **The Southern Energy Renewables merger is dated wrong and its state is not given.**
   - Words: "2026-10-20 | Southern Energy Renewables | merger, all stock | not disclosed | XCF Global".
   - True: XCF announced completion on 16 October 2026; its 8-K gives that as the date of the event and the "Closing Date" (S41, S42, both cited by the report). The row does not say the deal is closed, though the rows around it say "not closed". It leaves out that Southern's former holders took about 20% of XCF, and that DevvStream was bought in the same deal.
   - It also sits last, out of date order. Southern is a developer of a gasification route from biomass, not of fuel from fats and oils, which the row does not say.
   - Part at fault: search (may have taken a filing date for the event date), checks (date against the cited page; table order). Blocks showing under bar line 3; small to mend.

4. **LanzaJet is out of the niche, takes two of ten capital rows, and its October financing is told without its meaning.**
   - Words: "Leaving aside the companies that make jet fuel from ethanol and not from fats and oils (LanzaJet)". The report excludes it in one sentence and then lists it three times. The scope puts ethanol outside and defines both fuels as made from fats and oils.
   - Missing: the company's own release (S114) calls the October notes part of "a broader recapitalization and deleveraging", supported by LanzaTech and Vinod Khosla, with LanzaTech's chief executive now interim chief executive of LanzaJet. The lender is tied to a large existing LanzaTech holder (S45). The February row leaves out the USD 650 million pre-money value, which is in the title of the page it cites (S80).
   - An investor would read this row as new money from an outside lender. It is a rescue by insiders eight months after a USD 650 million valuation.
   - Part at fault: search (scope filter), writer. Should be mended.

5. **The Montana Renewables exchange leaves out the price.**
   - Words: "Exchange of preferred units held since 2022 for new units with a preferred return of 11.5%, no new cash".
   - True (S24): Warburg Pincus also gave up its 13.17% common interest and took a warrant struck at a USD 750 million common equity value; the return rose from 8.0%. That strike is the only valuation marker for a pure producer in the report's sources, and the report does not give it. The company row has the 8.0% warrant and not the strike.
   - Part at fault: writer. Should be mended.

6. **The report never says how full the renewable diesel plants are, and its credit sum ignores exports.**
   - Words: "US plants could make 5,033 million gallons a year of renewable diesel and other biofuels", with no comparison to output, beside "ran at more than 90 percent of capacity" for biodiesel.
   - True: its own chart gives about 2,494 million gallons for January to September 2026, about two thirds of that capacity. Counting the other biofuels EIA puts in the same capacity figure (December outlook, 0.22 plus 0.04 million barrels a day for 2026) it is about 80%. Spare capacity in the larger fuel is the first question for anyone funding a new plant.
   - Also: "about 84% of the 9.07 billion" and the first open question set all credits made against the volume, but credits on exported gallons do not count toward it, and the report itself says about 20% of output was exported in the second half of 2025. It also does not say there that EPA's pending proposal would raise the 2026 volume.
   - Part at fault: writer. Should be mended.

7. **Trade policy is missing.**
   - True: on 25 November 2026 the US Trade Representative found against 14 economies, Singapore and the European Union among them, and proposed tariffs, with comments due 5 January and hearings from 25 January 2027 (ustr.gov). The producers' association answered on 30 November that current tariff policy has a loophole for foreign renewable diesel. I did not confirm whether these fuels are on an exempt list.
   - True: the Supreme Court struck down the emergency-powers tariffs on 20 February 2026, and Diamond Green Diesel filed a USD 51 million refund claim (Valero 10-Q, S20, cited by the report).
   - The report puts imports in scope and covers Neste, which makes the fuel in Singapore, but its Policy section has no tariff line.
   - Part at fault: search. Should be mended.

8. **Three of four trends count output.** Trends 1, 3 and 4 are renewable diesel gallons, biodiesel gallons, and the credits both earn. A reader learns "volumes are up" three times. Soybean oil at USD 0.70 against USD 0.53, and the producer margin of USD 1.81 against USD 0.26, are the stronger stories and are buried in Evidence. Part at fault: search and writer (choice of series). Should be mended.

9. **The D4 price source line names no publisher.** Words: "Source: ERW table epa_rin_prices_weekly, retrieved 22 December 2026." The other three lines say "EIA, via" or "EPA, via". The chart also starts in April 2022 while the Fact claims "the highest of any week since 2010", so the chart cannot show it. Part at fault: checks. Should be mended; trivial.

10. **Two peaks for one price.** Trend 2 says USD 2.24 in July is the highest week since 2010; the last twelve months says USD 2.41 on 4 June was "close to its record of 2021". The report explains the difference in five sentences, far from the trend. A reader of the trend alone will think one is wrong. Part at fault: writer. Minor.

11. **Dates in the future for tonight's reader.** "On 22 December 2026 Love's still described the plant as under construction"; Neste "2026-12-22"; D4 "retrieved 22 December 2026". The tool's clock is UTC. Part at fault: checks. Minor, but a reviewer will notice.

12. **Stilted wording.** "Leaving aside the companies that... the largest public commitment below with its amount stated in dollars, which was cut in the year, is Montana Renewables': federal loan"; "Also an owner or a backer of Terviva"; "Also an owner or a backer of Martinez Renewables" (Neste owns half, as the next row says); "XCF Global (letter addressed to its largest shareholder, EEME Energy SPV I)" as a company name, three times. Part at fault: writer. Minor.

13. **XCF fills five of ten capital rows.** They are correct and marked not closed. But the report leaves out that the lenders are special-purpose companies arranged by one advisory firm (CFDD), and that XCF's president and chief financial officer resigned on 10 December, the day the letters were accepted (S16, cited). A stock dropped by Nasdaq should not be the main impression of capital in this market. Part at fault: search and writer. Minor.

14. **Policy section.** Useful, with good dates. It pads in one place: the first paragraph, the July entry and the February entry each give the end of 2029 and the US, Mexico and Canada feedstock rule. Part at fault: writer. Minor.

References: SEC, EPA, EIA, IRS, USDA and company pages, with a few trade associations (Clean Fuels Alliance, Iowa Biodiesel Board, Renewable Fuels Association) mostly named as such. None I would distrust. Labels such as "EIA data page" and "Today in Energy" are too vague to follow.

## 3. Company rows

| Company | Mark | Note |
|---|---|---|
| Diamond Green Diesel | right | Half each Valero and Darling; about 1.2 billion gallons |
| Valero Energy | right | USD 353 million against a loss of 28; margin 1.62 against 0.50 |
| Darling Ingredients | right | NYSE: DAR; 314.9 million gallons |
| Phillips 66 | right | NYSE: PSX; USD 191 million against a loss of 43 |
| Marathon Petroleum | right | Dickinson 184 million gallons. Its Renewable Diesel segment (USD 254 million in the third quarter) is left out |
| Martinez Renewables | right | 50/50 with Neste, 730 million gallons |
| HF Sinclair | right | USD 123 million, of which 30 is inventory; sales volume not checked |
| Chevron Renewable Energy Group | right | 11 plants, eight, one and two idle; Geismar 7,000 to 22,000 |
| Calumet | right | Nasdaq: CLMT; USD 80.4 million, 1.86 a gallon |
| Montana Renewables | right, incomplete | Warrant strike and surrendered 13.17% missing |
| St. Bernard Renewables | right | 50-50 PBF and Enilive US; 19,156 barrels a day |
| PBF Energy | right | Ticker not read on a page |
| Hawaii Renewables | right | Partner is Alohi, owned by Mitsubishi and ENEOS, not named in the report |
| Par Pacific | right | NYSE: PARR; 63.5 percent |
| CVR Energy | right | NYSE: CVI; unit switched back December 2025 |
| XCF Global | right | Nasdaq trading suspended 25 November 2026; quoted over the counter as SAFX |
| Grapevine Energy Holdings | right | Term loan lenders and CTCI hold the equity, from August 2025 |
| FutureFuel | right | NYSE: FF; 12.5 million gallons |
| Seaboard Energy | right | Its renewable diesel plant went down for maintenance at the end of the quarter; not mentioned |
| Ag Processing (AGP) | right | 11, five and three plants |
| Western Dubuque Biodiesel | right | 45 million gallons nameplate |
| Heartwell Renewables | right | Love's took full ownership from a venture with Cargill (announced October 2025); Cargill still supplies the tallow. Worth saying |
| Bunge | right | NYSE: BG |
| Bunge Chevron Ag Renewables | right | |
| ADM | right | NYSE: ADM; plus USD 298 million, 82% |
| Topsoe | right | 68, 29 and 2 percent |
| Honeywell UOP | right | |
| LanzaJet | right on status, out of the niche | See fault 4 |
| Terviva | right | Nomura, August 2025; earlier Idemitsu and Chevron. A newer round could not be searched for |
| Etlas | right | 50:50 Vylor and bp; first supply 2027 |
| NXTClean Fuels | right | USD 499,000 of 500,000, first sale 29 December 2025; its federal permit is still shown as pending |
| Neste | right | Nasdaq Helsinki: NESTE; 5.5 million tons |
| CHS | right | Five preferred series on Nasdaq; building since early November 2026 |
| Delek US | right | NYSE: DK; two idle, Cleburne sold |

Missing names a principal would look for: Cargill (Heartwell's former partner and tallow supplier) and CoverCress, whose winter oilseed is in the title of a document the report cites (S60) and in no company row. A weakness, not a failure.

## 4. Capital rows

| Row | Mark | Note |
|---|---|---|
| XCF, New Rise Reno, up to USD 191 million | right | Commitment, not closed |
| XCF, Paramount, up to USD 110 million | right | Same |
| XCF, bridge loan USD 12,240,000 | right | 90 days; planned funding 30 December 2026 |
| Montana Renewables, Warburg Pincus | right, incomplete | USD 750 million strike and surrendered 13.17% left out |
| Air Products, Paramount sale | right | USD 10 million at closing confirmed; the 50 million not checked. Last date to close moved to 31 December 2026, not said |
| LanzaJet, USD 10.0 million notes | right, misleading by omission | Insider recapitalization; out of the niche |
| Montana Renewables, federal loan USD 815.8 million | right | 781.8 plus 34.0 |
| LanzaJet, Series A first close | right, incomplete | USD 650 million pre-money left out; out of the niche |
| NXTClean Fuels, USD 499,000 | right | Too small to inform anyone |
| Southern Energy Renewables merger | **wrong** | Completed 16 October 2026, not 20 October; not marked closed; out of order |

## 5. What a principal would still want

- What a gallon earns today, added up: D4, 45Z and the California credit, less feedstock, by raw material.
- How full renewable diesel plants are, and what that means for new ones.
- Where venture money fits: the report has two true start-ups in the niche (Terviva, NXTClean) and says nothing about how thin that is.

## 6. What is strong, and must survive a mend

- Accuracy: nearly every figure I opened a page for matched, status is right on all rows, and open deals are marked not closed.
- The risks table with its "Not known" column, and open questions tied to dated figures.
- The rule changes for 2027 and 2028 (credits a gallon, small refinery exemptions, no volumes after 2027) set out plainly with dates.

## What would take it to 8

Correct the Southern Energy date and state; give the California credit price; split the 27 March entry and drop the repeats; drop LanzaJet or tell its October financing as the insider recapitalization it was; state renewable diesel plant use; replace one output trend with soybean oil price or producer margin.
