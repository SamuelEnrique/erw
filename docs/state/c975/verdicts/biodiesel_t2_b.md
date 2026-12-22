# Verdict, reader B: Renewable diesel and biodiesel made in the US (biodiesel_t2b.md)

**NOT YET. 6 out of 10** for "I would forward this to a partner".

How it was read: web search was refused (the shared allowance is spent), so I opened the report's own sources and a few agency and trade pages directly with read_page.py. All 79 cited pages opened. I searched the text of about 60 of them for the claims below; the rest were opened and not checked. No event was looked for by search, so an event missing from the pages I opened could be missing here too. "S" numbers are the report's references.

The report is accurate almost everywhere I checked. It loses its points on what it leaves out, and most of what it leaves out stands on pages it already cites.

## What cost each point

| Points lost | Fault | Part of the tool that should have caught it |
|---|---|---|
| 1.25 | The diesel price shock of 2026 is absent, and the year's profits are put down to the D4 credit alone | store (event and price never kept), series (no price line), writer (reason given from one row of a table that holds the other) |
| 1.0 | The credit balance is told through a trade association's run rate; the report's own monthly figures say 2026 will fall well short of its volume | writer (comparison not made), assembly (no check of a year to date against the target) |
| 0.75 | The credits are the subject of the report, yet the 45Z credit's value and the California credit's price are never given | store |
| 0.6 | Capital: the lead sentence misstates LanzaJet's round, and seven of nine rows are two companies at the edge of the market or outside its definition | writer (the sentence), assembly (scope check and balance) |
| 0.4 | Exports are asked as an open question although the cited table answers it for January to August 2026 | writer, store |

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Clear edges and useful terms. LanzaJet (ethanol) then breaks the report's own definition ("made from vegetable oils, animal fats and used cooking oil"). |
| 2. Trends with number, chart, source | Pass, weakly | The nine-month and eleven-month sums equal the values listed. But all three trends are one story, volume above a weak 2025. No trend on price, margin, feedstock or trade. |
| 3. Companies and rounds | Pass, with one error | No status found wrong. The lead capital sentence is wrong on LanzaJet, and its row omits the change of control. |
| 4. Last twelve months | Fail | The diesel price shock is missing. The 27 March volumes rule is not in the list. Six of 17 entries are XCF Global. One entry is not an event. |
| 5. Open questions | Pass, weakly | Real questions, but one is largely answered by a cited page and one rests on a claim that is too broad. |
| 6. Neutral | Pass | No winner picked, no recommendation. |
| 7. Forbidden items | Pass | No market-report seller, no pitchbook.com, no held grid, no battery trend, no projection drawn as data. |

## Faults, most serious first

**1. The largest fact of the year is not in the report. Blocks showing.**
Words: "The profits of 2026 came with a credit that averaged USD 2.23 in the third quarter, against USD 1.13 a year before".
- True as far as it goes. The same table in S15 (Valero, third quarter) gives the New York diesel price: USD 4.33 a gallon against USD 2.35 a year before, and USD 3.66 against USD 2.30 over nine months. The product these plants sell rose 84 percent.
- EIA's December 2026 outlook describes the cause: constrained flows through the Strait of Hormuz and production shut in across the Middle East since March (https://www.eia.gov/outlooks/steo/pdf/steo_text.pdf).
- ADM's release, S73, gives "higher global energy prices" beside the volumes rule as a cause of its gain. The report's ADM row keeps the biodiesel margins and drops that cause.
- The waiver petition, S9, is argued on near-record diesel prices. The report reports the petition without its reason.
- The words Hormuz, Middle East, ULSD and diesel price appear nowhere in the report. There is no risk row for a fall in the diesel price, though EIA expects Brent to ease through 2027.
- Fault: store first, then series, then writer.

**2. The credit surplus risk points the wrong way for 2026. Blocks showing.**
Words: "the producers' association already counts more credits than the year's volume needs at the pace since April 2026. A surplus of credits would lower their price."
- The report's own figures: 7.65 billion D4 credits in January to November 2026 against a volume of 9.07 billion. December would have to bring 1.42 billion; the best month listed for 2026 is 0.84 billion. At the association's own 764 million a month the year ends near 8.41 billion, about 0.66 billion short (my arithmetic).
- The gap would be met from credits carried over. EPA's rule, S35, projects "effectively 3.60 billion carryover RINs" across all classes after 2024 compliance. The report never mentions carryover credits.
- Output has also slid: 840.5 million credits in June, 724.8 million in November, down 14 percent. Trend 3 says only "18% more than in November 2025".
- The "Not known" cell, "How many D4 credits are generated for the whole of 2026", is nearly known: eleven of twelve months are in the report.
- The association's sentence is used three times (trend 3, the risk row, the first open question) and never set against the year to date.
- Fault: writer; assembly should compare any year to date with any annual target in the same report.

**3. The value of the 45Z credit is never stated. Should be mended before showing.**
- The definition, a policy line, a risk and an open question all rest on 45Z. Its size is missing: generally up to USD 1.00 a gallon for fuel made from 2026 (S44, Valero annual report).
- Also missing: the 2025 law takes indirect land use change out of the emissions rate (S43). That bears directly on crop oils such as soybean and canola.
- Also missing: the aviation rate fell from USD 1.75 to USD 1.00 a gallon (S36, FutureFuel). The report says only that the higher rate ends.
- Fault: store.

**4. The California credit has a definition and no price. Should be mended.**
- S15 gives USD 80.60 a metric ton in the third quarter of 2026 against USD 53.36 a year before. S48 (Phillips 66) gives USD 80.82 against USD 53.40.
- Policy covers a Hawaii programme that starts in 2029 and says nothing of California beyond a list of states.
- Fault: store, series.

**5. The lead capital sentence is wrong. Should be mended.**
Words: "The largest private round below ... is LanzaJet's: first close of an equity round, USD 47 million in February 2026, from IAG, Shell, Groupe ADP, LanzaTech, Mitsui, UK Department for Transport."
- S42 says the USD 47 million is the first close and a previously awarded UK government grant together, and calls the grant separate. The round's own size is not disclosed. The UK department is not an investor in a private round.
- The table row and the timeline say so correctly, so the report contradicts itself.
- S42 names IAG and Shell as co-leads and gives the USD 650 million as an enterprise value; the report gives no lead.
- The company row says shareholders "include" LanzaTech. After the October recapitalization, LanzaTech would own 66.67 percent on exercising its warrant (S18, S20). That is the fact an investor needs.
- Fault: writer (the sentence is built from the row and drops its qualifier); store (control).

**6. The capital table is not this market's capital. Should be mended.**
- Four rows of nine are XCF Global, a company with going-concern doubt whose plant has made 4.4 million gallons since July, against about 2,494 million gallons of national renewable diesel output in nine months. Three are LanzaJet, which makes fuel from ethanol.
- The three XCF letters are addressed to its largest shareholder, EEME Energy SPV I (S2). The table names the lenders and not this.
- Money going into the chain sits elsewhere or nowhere: AGP's USD 48 million is only in Timing; Montana Renewables' USD 137 million of remaining expansion capital is absent; CHS's USD 700 million soybean plant in Wisconsin is absent, though S6 names the plant and the report puts crushers in scope.
- The Montana loan cut reads as lost support. S55 says the remaining capital fell to USD 137 million from USD 1.2 billion, which is why less was needed. Of the USD 815.8 million, USD 781.8 million was paid out in February 2025; only USD 34.0 million is from August 2026.
- Fault: assembly (scope and concentration), store.

**7. An open question the cited page largely answers. Should be mended.**
Words: "How much US renewable diesel will go abroad while the federal volumes rise? About 20 percent ... was exported in the second half of 2025 ... before the 2026 and 2027 volumes were set."
- S14, cited for imports, holds exports in the next column: 9,989 thousand barrels in January to August 2026, 19 percent of output, against 14,888 thousand in all of 2025, 21 percent. The share barely moved after the rule.
- The report gives imports from that table for both periods and never the exports, which are 21 times larger in 2026.
- Fault: writer.

**8. Gains measured only against a weak year. Should be mended.**
- S14 and S13 give 2024 by month. Renewable diesel in January to September 2026 is about 7 percent above the same months of 2024, not only 15 percent above 2025. Biodiesel is about 11 percent below 2024, while the title says "climbs well above the year before".
- Annual 2024 figures appear far below in Timing, in gallons, while the trends are in barrels. A reader cannot join them.
- Fault: writer, assembly (one unit).

**9. The biodiesel maker shown as restarted is still losing money. Should be mended.**
Words: "it sold 12.5 million gallons in the third quarter of 2026 against 1.2 million a year before".
- The same filing, S36, reports a biofuels gross loss of USD 9.8 million in that quarter, wider than the USD 2.4 million a year before, with USD 8.7 million of derivative losses in it. Every other operator is given its profit; this one is given only its volume.
- Fault: writer.

**10. Too broad a negative. Should be mended.**
Words: "no company has shown its margin with the credits taken out."
- Calumet shows Montana Renewables with and without its tax credits: USD 44.6 million and USD 69.8 million after the minority interest (S54). The first still holds RIN value, so the claim may stand for all credits together, but not as written.
- Fault: writer; the checks should stop a "no company" sentence without a search behind it.

**11. An entry that is not an event. Minor.**
Words: "2026-11: US plants made 1,151 million gallons of biodiesel in 2025, down from 1,671 million in 2024".
- November 2026 is the month of the publication, not of anything that happened. It is annual 2025 data in a list of events.
- Fault: assembly.

**12. The one event that drove the year is missing from its list. Should be mended.**
- The final volumes rule of 27 March 2026 is in Timing and, for its side provisions only, in Policy. Policy never states the 9.07 and 9.20 billion. The list of the last twelve months does not hold the rule at all.
- The 31 August decision that exempted 1.76 billion credits for 29 small refineries (S26) is also not in the list, and its size appears nowhere.
- Fault: assembly.

**13. Smaller points. Minor.**
- Heartwell, "expected to start in the second half of 2026": the news page behind it is of October 2025 and the half year ends in ten days. The report should say that no start has been found.
- "a fall in revenue advantage over biodiesel ... from 13 percent to 6 percent" sits beside a default equal to biodiesel's. Six percent is the case of a plant approved at 1.6; at the default of 1.5 the advantage is nil. The row should say so.
- "Two lenders arranged by CFDD": CFDD is never explained.
- Bunge Chevron Ag Renewables: the plant at Cairo, Illinois, is left out (S52).
- Phillips 66: the 47 thousand barrels a day includes a UK refinery. S84 gives about 50,000 barrels a day at Rodeo alone.
- "Dahlia Investment" is Temasek (S76). Vylor is not explained.

## Company and capital rows

Method: "right" means the words I searched for stand on the page cited. "Not checked" means I opened no evidence for or against it.

| Row | Mark |
|---|---|
| Diamond Green Diesel; Valero; Darling; Phillips 66; Martinez Renewables | right |
| Marathon Petroleum; HF Sinclair; Calumet; Montana Renewables | right |
| Chevron Renewable Energy Group | right on its plants and Geismar |
| St. Bernard Renewables; PBF Energy; Hawaii Renewables; Par Pacific; CVR Energy | right |
| XCF Global (OTC: SAFX) | right; delisting and default told fairly |
| Grapevine Energy Holdings | right on ownership (S60); present output at Bakersfield could not verify |
| FutureFuel | right, but its loss is omitted |
| Seaboard Energy; AGP | right in the main; AGP's plant counts not checked |
| Western Dubuque Biodiesel | right on capacity and on unit transfers (S65, S67) |
| Heartwell Renewables | right as of October 2025; today's state could not verify |
| Bunge; ADM | right; ADM's cause is cut short |
| Bunge Chevron Ag Renewables | right but incomplete (Cairo, Illinois) |
| Topsoe; Honeywell UOP | right |
| LanzaJet | right on the June closing; incomplete on control; outside the definition |
| Terviva | right on Nomura, August 2025; whether a later round exists could not verify |
| Etlas | right |
| Capital: XCF three letters | right, not closed, addressee omitted |
| Capital: Montana preferred units, 4 November | right |
| Capital: Paramount purchase | right: USD 10 million at closing and a base amount of USD 50 million within 36 months (S7), date moved to 31 December (S16) |
| Capital: LanzaJet notes, October | right; up to USD 25 million allowed in total |
| Capital: Montana loan | right, but mostly money paid in 2025 |
| Capital: LanzaJet June closing | right |
| Capital: LanzaJet February | row right, lead sentence above the table wrong |

No listed company is given a venture round.

## Numbers a principal would miss, and the page that gives each

| Number | Page |
|---|---|
| Diesel at USD 4.33 a gallon in the third quarter of 2026, USD 2.35 a year before | S15, Valero release |
| Soybean oil at USD 0.70 a pound against USD 0.53 | S48, Phillips 66 quarterly report |
| California credit at USD 80.60 a metric ton against USD 53.36 | S15 |
| 45Z worth generally up to USD 1.00 a gallon from 2026 | S44, Valero annual report |
| Renewable diesel exports, 9,989 thousand barrels in January to August 2026 | S14, EIA table 10.4b |
| Carryover credits, effectively 3.60 billion after 2024 compliance | S35, EPA rule |
| 2025 exemptions, 1.76 billion credits for 29 refineries, against 990 million forecast | S26, EPA |
| Shortfall of D4 credits against 9.07 billion, about 0.66 billion at the recent pace | arithmetic on trend 3 and S38 |
| Montana Renewables' remaining expansion capital, USD 137 million against USD 1.2 billion | S55 |
| CHS crushing plant in Wisconsin, USD 700 million | https://cleanfuels.org/rfs-volumes-are-driving-rural-investment-securing-americas-energy-future/ |
| EIA forecast for 2027 (to be labelled a forecast): renewable diesel 0.27 million barrels a day against 0.22 in 2026 | https://www.eia.gov/outlooks/steo/tables/pdf/4dtab.pdf |

## What a principal would still want

1. What a gallon earns and costs: diesel price, D4, 45Z, California credit, less feedstock, this year and last. Nearly every number is on S15 and S44.
2. The credit balance for 2026 and 2027, with exports and carryover in it.
3. Where a small company could enter. The list is mostly refiners; Terviva, Etlas, LanzaJet and Grapevine are the only young or private technology names, and three of them have no figure of output or sales.

## What is strong, to be kept

1. Sourcing: filings, EPA, EIA and IRS pages, with figures that match them. Operator profit is given like for like against a year before.
2. Careful status words: "not closed", "not final", "as of". XCF's distress is told plainly.
3. The scope, the terms and the risk table with its "Not known" column are useful to a partner new to the subject.
