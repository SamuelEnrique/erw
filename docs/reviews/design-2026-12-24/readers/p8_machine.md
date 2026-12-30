# Reading across pages: US LNG export terminals (reader p8, machine-made words)

Read: `runs/c1012/lng/pages_words.json`, every line in order and then across pages, against `runs/c1012/lng/full_text.md`. Only those two files were read; the drawn pages and pictures were not. A key is the JSON key; "text L213" is line 213 of full_text.md. No file was changed, no command run.

## A. Finds, worst first

1. **Two different trios under one headline.** niche.stories[2].head: "Three plants still being built have sold about four fifths of their output" (Rio Grande, Commonwealth, Port Arthur Phase 1, by niche.sold). The sentence under it: "Three plants are due to start in 2027: first LNG is expected at Rio Grande in the second quarter, at CP2 around July and at Port Arthur near the end of the year". A reader takes them for the same three. CP2 has no sold figure (niche.sold.source says so) and Commonwealth is due in 2030. Mend: "First LNG is expected in 2027 at Rio Grande, in the second quarter, at CP2 around July and at Port Arthur near the end of the year".

2. **The eleventh year and the twenty years are the pages' own, and the headline says the wrong thing.** unit.head (repeated at niche.inside[2]): "Before interest and running costs, Rio Grande's fees match its cost in the eleventh year". A year's fees never match the cost (3.0 against 31.4); the running total passes it. The text has neither "eleventh" nor a term for Rio Grande's contracts: "20 years" stands only for Delfin and Expand (text L43) and for the twelve months' agreements (text L77). Yet the pages say "Rio Grande's twenty-year contracts" (unit.fee.text[1], niche.keeps.rows[1]), "Rio Grande's 20-year contracts" (unit.fees.rows[0]), "Twenty years of contract fees at Rio Grande" (unit.years.title) and "The same fees over twenty years, before any cost 2,000 †" (believe.of[3].draw). The text has only "9.6% of the plant's cost" (L16, L75). Mend: "Rio Grande's fees add up to its cost in the eleventh year", marked as the page's own sum; and either the text gains the term with its source or the pages drop "twenty-year".

3. **"Five newcomers" contradicts the capital page and the text.** companies.scale.head: "Five newcomers are building, and have shipped nothing yet". The five are NextDecade, Caturus, Woodside, Port Arthur LNG and Delfin. capital.owners.text[0] says "KKR controls Sempra Infrastructure, which holds half of Cameron and parts of both phases of Port Arthur": Port Arthur's owner ships today. The text never says "newcomer" (its heading, L237: "Building after a final investment decision"). Mend: "Five plants are being built by companies that have shipped nothing from them yet", or drop "newcomers".

4. **A general claim the same page refutes.** niche.stories[1].text: "The seller at the dock did not see it." The text says "Venture Global is the exception" (L12), and niche.investor on the same page gives its 6.46 and 21.00 to 22.00. trends.price.text[1] has it right: "A plant with every cargo sold saw none of it." Mend: "Sabine Pass did not see it."

5. **A figure that differs from the text.** believe.of[1].draw.rows[0]: "Peak capacity due in 2027" "7.82 †". Text L213: "EIA dates 7.02 Bcf/d of peak capacity to 2027". The 0.80 between them is Golden Pass Train 2, moved from 2026; the label does not say so. Mend: "Peak capacity due in 2027, with Golden Pass's late train". Other figures the text does not state, all arithmetic from its figures: 18.78 (niche.keeps.head, trends.deck), 38.71 (niche.hero.top, no mark), 100 and 2,000 (believe.of[3].draw).

6. **"Raised" on one page, "not closed" on another; "buys" where the text says agreed.** companies, Texas LNG, field "Raised since December 2025": "USD 500 million led by funds HPS manages, subject to closing; a USD 5.7 billion loan waits on the decision". capital.deals.groups[4] holds the same money under "Agreed or arranged, not closed". Mend the label: "Arranged since December 2025". companies, NextDecade, field "Next": "TotalEnergies buys more shares, for about USD 121 million"; text L322: "agreed, not closed". Mend: "TotalEnergies has agreed to buy more shares".

7. **A headline nobody would say, over a note that is wrong for its first row.** niche.keeps.head: "Of the USD 25.49 Europe paid, 18.78 never reached a plant that had sold its cargoes". niche.keeps.under: "These are other plants and months, so none is a part of the bar above." The bar is "at Sabine Pass's dock" and the first row is "What Sabine Pass kept of its revenue": the same plant. Mend the note: "These are other months, and two are other plants, so none is a part of the bar above." Mend the head: "Of the USD 25.49 gas cost in Europe, 18.78 was added after Sabine Pass's dock".

8. **A cargo for seven dollars.** trends.head (and niche.inside[1]): "Europe's gas price more than doubled while cargoes left Sabine Pass for under USD 7". The unit is missing, and it holds only from March: January left at 8.09 and February at 11.12 (text L133, L134). trends.price.head says nearly the same 150 words later: "Europe's price more than doubled after February, while cargoes left Sabine Pass at between USD 6 and 7". "cargoes left Sabine Pass" stands six times on niche and trends. Mend the page head: "...while gas left Sabine Pass at under USD 7 per MMBtu after February", and give Trend 2 another head.

9. **More certain than the text.** (a) niche.head: "The US is nearly doubling its LNG capacity, but most of the increase comes after 2027"; text L14: "The build would add 86%"; the hero itself says "38.71 if all is built". Mend: "is due after 2027". (b) believe.of[2].against[0]: "the year Qatar's trains return"; text L14: "are due back in 2029". Mend: "are due back". (c) niche.stories[2].text: "Buyers sign for twenty years"; text L77: "Each runs 20 years unless noted", and unit.sales.title says "ten years or more". Mend: "Most buyers sign for twenty years". (d) unknown.open[0]: "Long contracts pay 2.43"; text L369: "USD 2.43 to 3.00 in long-term contracts and assumptions", and 2.43 is Rio Grande's alone, "about" (L43). Mend: "Rio Grande's contracts pay about 2.43". (e) unit.against.text[0]: "bring a fixed USD 3.0 billion a year"; text L16: "are to bring about USD 3.0 billion". (f) unit.deck: "The one return an owner states is Cheniere's"; the text says only that Cheniere states one. (g) trends.price.text[0]: "then reached 28.42 in November"; October was higher, 28.63 (text L148). Mend: "and stood at 28.42 in November".

10. **Arbitration called a lawsuit and a court.** companies, Venture Global, line: "Customers sued; BP seeks USD 3.7 billion to more than 6.0 billion, heard in May 2027". unknown.deck: "the date a company, a court or EIA gives". The text has no suit and no court for this: "Tribunals found" (L12), "a tribunal found for Galp" (L360), and the May date is from Venture Global's own report [S20]. Mend: "Customers brought claims; BP seeks ..., in a hearing set for May 2027"; "a company, a tribunal or EIA".

11. **Niche has what Not known says is missing.** unknown.left.else.of[4]: "The share of Commonwealth's output sold at its decision". niche.sold.rows[1]: "about 84%, 8 of 9.5 Mt/y [S158]". Both follow the text (L217 "by 1 April 2026"; L384 "which its release does not state"), but the date that reconciles them sits only in niche's source line. Mend: "The share of Commonwealth's output sold at its decision in May; we have only 1 April's".

12. **Two sentences with no mark that the text does not say.** trends.price.text[1]: "Whoever held the cargo kept what the voyage left of the difference: the buyer who took it at the dock, or a seller with something left unsold." The text stops short: "before shipping and regasification, not priced here" (L41). niche.keeps.gap repeats it: "the voyage, and whoever held the cargo". Either the text says who kept it, or the page says "went to the voyage and to whoever held the cargo; the report does not price either".

13. **Workshop words on the page.** Worth mending, all cheap: "drawn" or "drawing" seven times (niche.hero.unit, niche.hero.source "is not drawn", trends.capacity.source "This drawing counts baseload", capital.rates.source "are not drawn", companies.scale.owners "is drawn under The capital", unknown.deck, unknown.calendar.unit): say "shown". "The file" with no word that it is EIA's list (niche.hero.source: "The file still lists", "decided after the file"; believe.of[1].against[1]: "EIA's file"): say "EIA's list". "columns" under a drawing of bars (trends.terminals.source: "the terminals' own columns add up to 809.3 after Freeport's fall"): say "figures". "the four decision loans" (capital.deals.text). "on this page" (companies.deck). Acceptable in a source line: "divided by 1.036 MMBtu per Mcf", though Mcf is glossed nowhere.

14. **Sentences nobody would say.** One line each, smallest mend after the colon.
 - niche.deck: "Qatar is already back to about two cargoes a day of its three"; niche.stories[0].head: "...two cargoes a day, of three before the war": "against three before the war" (the text's own words, L8).
 - niche.deck: "The plants being built come to 17.65 [T3], and EIA expects US exports to rise by only 1.5 in 2027": the unit is gone from both figures; add "Bcf/d" once.
 - niche.investor.rows[0]: "four builders" "of whole plants": "four listed companies that build plants".
 - niche.investor.rows[1]: "of owners' money went in with a published sum": "of owners' money has a published figure".
 - companies.deck: "Sixteen companies and plants are on this page. Seven run or are starting up, five are being built...": a count of the page's own boxes, and companies are not built. Cut the first sentence.
 - trends.terminals.head: "Plaquemines and Corpus Christi made 84% of the year's rise": "accounted for 84% of the rise to September".
 - unit.sales.text: "The list may lack an agreement.": "The list may be missing one."
 - unit.income.text: "Its income statement ... is set here over the gas EIA counts as shipped": "is divided here by".
 - believe.of[4].for[0]: "Loans were 68% of the three decisions with a known cost": "68% of the cost of the three decisions where a cost is known".
 - believe.of[3].for[1]: "Cheniere states about 10% unlevered on its own expansion": "states a return of about 10%, before debt,".
 - unknown.deck: "The price of an unsold cargo waits for Qatar's two damaged trains": "will not be known until".
 - unknown.open[4]: "Alaska LNG has a South Korean investment announced, on terms still unsettled on 13 October": "A South Korean investment in Alaska LNG was announced; its terms were unsettled on 13 October 2026".
 - unknown.open[0]: "the last unsold cargoes were expected to bring" (whose, by whom): "Venture Global expected its last unsold cargoes of 2026 to bring".
 - unknown.left.else.of[0]: "Freight rates, so what a seller nets after the voyage": "Freight rates, and so what a seller nets".
 - companies, Lake Charles, kind: "Public, NYSE: ET, as Energy Transfer": "Owned by Energy Transfer (NYSE: ET)".
 - believe.of[1].draw.title: "2027, Bcf/d of capacity and of exports"; capital.owners "of": "The plants the five hold parts of, with Port Arthur in its two phases"; trends.terminals.years.unit: "with the last one's figure over it". Captions, acceptable, but all three read as notes to the drawer.
 - trends.price.source: "The events: the year's list below." Acceptable in a source line.

## B. The template's marks, counted

- **Twin page headlines.** believe.head: "The case rests on six beliefs, and two of them can be judged by the middle of 2027". unknown.head: "Ten dates to watch in 2027, and none for the price of unsold LNG before 2029". One mold (a count, a comma, "and", a second count, a year), and they sit next to each other in niche.inside. Worth mending one.
- **Headlines that open with a count: 6** ("Three plants...", "Two companies...", "Five newcomers...", "Five investment firms...", "Eight of the ten issues...", "Ten dates..."). The two "Five" are on neighbouring pages and mean different fives, and capital then uses "the five" as a name ("Held or controlled by one of the five").
- **Headlines with a turn after a comma, "but" or "while": 9 of 29** (niche.head, trends.head, trends.capacity.head, trends.price.head, unit.income.head, capital.deals.head, companies.scale.head, believe.head, unknown.head).
- **Drawing titles that open with What, Where, Who, How or When: 13 of 21.** With kickers and labels, "What" opens about 19 lines. Plain and honest, but on the unit page it opens the kicker and four more labels. Vary three or four.
- **Kickers of "The" and one noun: 10** (The shock, The price, The contracts, The trends, The rules, The year, The build, The buyers, The deals, The companies). Acceptable as labels.
- **Source lines that end "our X [a]": 7, in five wordings** (calculations, sums, sum, divisions, shares). "NextDecade's fee is our sum" (unit.fees.source) is a division, and "our divisions" (unit.cost.source) is no one's phrase. One word for all: "our arithmetic".
- **"Everything drawn is on one scale." / "Everything here is on one scale."** (niche.hero.unit, niche.keeps.unit): twice on one page.
- trends.capacity: the head ("Exports stood still for two years") and the first sentence under it ("Exports stood still in 2023 and 2024") open with the same three words.

## C. Naming, units and dates

- The work has three names: "This thesis" (niche.covers), "The thesis has no such figure" (niche.sold.source), "The report behind these pages" (full.head), and "we" elsewhere ("We found no size", "we found no split"). Pick "we" for the gaps.
- Three pages go by two names each: "The capital" (niche.inside, companies.scale.owners) and "Where the capital went" (capital.kicker); "What a plant earns" and "What a plant earns and costs"; "Not known" and "What is not known".
- "Sempra Infrastructure" (capital, four times) and "Sempra Infrastructure Partners" (companies, twice); "Sempra" alone in niche.sold.source and believe.of[1].
- "running costs" (unit.head, unit.years.unit) and "operating costs" (unit.against, believe.of[3]); the head's list also drops the tax the other three keep, and unit.against adds "inflation", which the text does not (L75).
- "20-year" (unit.fees.rows[0]) and "twenty-year" (unit.fee.text, niche.keeps.rows[1]).
- EIA "expects" (niche.deck, niche.hero.rise, trends.share), "sees" (believe.of[0]), "forecasts" (believe.of[5]); the text says "forecasts".
- Dates: "First quarter 2027", "Second quarter 2027", "First quarter 2031" beside "First half of 2027", "Second half of 2027" (unknown.calendar); "signed 17 December" (companies, NextDecade) and "on 13 October" (unknown.open[4]) carry no year; "decided 30 November 2026" beside "decided on 3 June 2026".
- Relative time on pages that will be read in 2027: "this year's production" (trends.share.text[1]), "exported now" (believe.of[5]), "Runs today" (companies.scale.legend). Nine months called a year: "the year's rise" (trends.terminals.head), "shipped less in 2026 than the year before" (companies, Freeport).
- "American gas" and "American LNG" (trends.share.head, unit.sales.head, believe.of[5]) beside "US" everywhere else.
- "575.0 million" beside "USD 500 million" (companies); "13%" in capital.deals.head and "13.00%" in the sentence under it.
- One sentence, two source marks: "[S154, S161]" (niche.stories[0]) and "[S154]" (trends.qatar.text[0]); the text has [S154] (L211).
- Two titles for one drawing: "Cargoes Qatar loaded a day" (trends.qatar) and "Cargoes Qatar loads in a day" (believe.of[0].draw).
- niche.words, "Henry Hub": "The US gas price, in Louisiana." True, but "Louisiana" is not in the text (L33).
- Units: Bcf/d, Mt/y, MMBtu and USD are written one way throughout. Used and not glossed: Mcf, SOFR, "unlevered", "front month".

## D. Score

**6 out of 10.** Most sentences are plain, short and carry a real figure, and a few are a person's ("February's high at the dock is January's cold"), but the headlines come off three molds, workshop words ("drawn", "the file", "columns", "our divisions") stand on most pages, and about a dozen lines are compressed past what anyone would say or past what the text says.
