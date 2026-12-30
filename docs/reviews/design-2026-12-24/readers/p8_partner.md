# Reading across pages: US LNG export terminals (reader p8, venture partner)

Read: `runs/c1012/lng/pages_words.json` (every page key) against `runs/c1012/lng/full_text.md`, with `site/lib/thesis/paper.ts`, `Pages.tsx`, `Drawings.tsx` and `Rows.tsx` of erw-c1012 for how the charts read the tables. No web, no script; sums done by hand. "Text" below is full_text.md; s3 is its section 3.

Scope of the sums: I redid every figure marked [a] or with a dagger on the pages (about sixty). All but the ones below come out. The faults are mostly of naming and framing, not of arithmetic.

## Ranked finds, worst first

### 1. capital, believe, niche: "two thirds" stands on a cost that is not known, and on owners' money that is partly borrowed. Sure: high on the quotes, medium-high that it misleads.
- capital.head: "Lenders put up two thirds of the money for three new projects". capital.split.title: "Who paid for the three decided projects whose cost is known". believe: "Lenders keep paying two thirds of a project". niche.investor: "USD 2.61 billion of owners' money went in with a published sum".
- Text s3, cost table, Sabine Pass expansion: "about 6.5, worked out here: twice the USD 3.25 billion loan that funds \"approximately half\"". Delfin: "5, the sum raised at the decision". So one of the three costs is the loan doubled; its 50% is by construction.
- Text s3: "USD 800 million of Delfin's equity is itself borrowed, by its counsel's list [S153]". No page carries this. Text s7 calls the Delfin 1.41 "Equity commitments", not money that went in.
- My sums. As drawn: 16.55 / 24.5 = 67.6%. Without the doubled Sabine cost: (9.75 + 3.55) / (13 + 5) = 13.30 / 18 = 73.9%. Counting the borrowed 0.80 as debt: 17.35 / 24.5 = 70.8%; both: 14.10 / 18 = 78.3%. Owners' published money that is not itself borrowed: 2.61 - 0.80 = 1.81.
- Text s3 gives the three one by one: "75% at Commonwealth, 72% at Delfin by its filing and about half at the Sabine Pass phase". No single project is at two thirds, yet the belief says "two thirds of a project".

### 2. niche, story "The contracts": the headline's three plants are not the text's three plants. Sure: high.
- Head: "Three plants still being built have sold about four fifths of their output". First sentence under it: "Three plants are due to start in 2027: first LNG is expected at Rio Grande in the second quarter, at CP2 around July and at Port Arthur near the end of the year [S6]."
- The chart beside it (niche.sold) and niche.investor name the sold three as "Rio Grande, Commonwealth and Port Arthur Phase 1". CP2 is in the 2027 three and has no sold figure (niche.sold.source: "The thesis has no such figure for CP2"); Commonwealth is in the sold three and is "due in 2030" (companies). A reader takes CP2, the largest 2027 start (2.86 Bcf/d, text s5), as four fifths sold.

### 3. niche.investor: the fee on unsold LNG is given as its best case only. Sure: high.
- niche.investor row: "The fee on what is not" / "21.00 to 22.00" / "is what Venture Global expected on the last 1% [S19]."
- unit.fees, same subject: "Cheniere's assumption, unsold capacity" "2.50 to 3.00 [S13]". Text s10 item 1 gives both: "USD 21.00 to 22.00 per MMBtu, against USD 2.43 to 3.00 in long-term contracts and assumptions".
- 21.00 / 3.00 = 7 times, 22.00 / 2.50 = 8.8 times. The front page row shows one company's assumption for 1% of one year as the fee on what is unsold. Text s1 says "assumed", the pages say "expected" and (niche) "got 6.46" for an average stated on 10 November.

### 4. believe (belief 2) against text s5: 7.82 or 7.02 Bcf/d due in 2027. Sure: high on the figures.
- believe draw: "Peak capacity due in 2027" "7.82 †". Text s5: "EIA dates 7.02 Bcf/d of peak capacity to 2027".
- My sum of the s5 rows: 0.80 + 1.78 + 1.58 + 2.86 = 7.02 (EIA's 2027); with Golden Pass Train 2 ("2026, second half in the file; now 2027") 7.82. The niche hero explains the move in its source line; the belief card does not, and the same card says "Delfin and Sempra each give a later date than EIA's file does". Text s5: "Sempra expects Port Arthur's second train in 2028". So the page moves one train on a press report and leaves Port Arthur Phase 1 (1.78, two trains) whole in 2027. Text s5 also says of Golden Pass Train 2: "mechanical completion by the end of March 2027, with no request yet filed to bring in feed gas".

### 5. niche.keeps: a profit after every cost is drawn on one scale with two fees before any cost. Sure: medium-high.
- niche.keeps.under: "What a plant got for one MMBtu." Rows: "What Sabine Pass kept of its revenue, January to September 2026" 1.69; "The fee Rio Grande's twenty-year contracts pay" 2.43; "The fee Venture Global expected on its last unsold 1% of 2026" 21.00 to 22.00.
- Text s3 income table: 1.69 is "Net income, after USD 16 million of other income", after operating costs, depreciation and interest. 2.43 is a fee "before operating costs, interest, tax and inflation" (unit.against).
- The Sabine Pass line nearest to a fee is revenue less cost of sales: 7.47 - 4.10 = 3.37 (8,757 - 4,803 = 3,954; / 1,172.9 = 3.37). The row as drawn makes the running plant look paid less than Rio Grande's contracts.

### 6. unit, niche, believe: three bases for "per tonne", and a per-MMBtu fee the page's own conversion does not give. Sure: high on the arithmetic.
- unit.deck: "Rio Grande's contracts pay about USD 126 a year for each tonne sold". niche.sold: "84%, 25.3 of 30 Mt/y". 126 x 25.3 = 3.19 billion, not 3.0; 3.0 / 25.3 = 118.6. The 126 is per tonne under the fixed-fee contracts: 3.0 / 23.75 = 126.3 (text s3: "1.55 is sold on other terms").
- believe draw: "What its contracts pay in a year" "100 †" per tonne "it can make". 3.0 / 30 = 100. Right, but a reader meets 126 and 100 for one plant's yearly fees.
- 2.43 per MMBtu: 126.3 / 2.43 = 52.0 MMBtu a tonne. Text s2: "A tonne is taken here as FERC's, 52.0 MMBtu; EIA's gives 49.2, 5% less". The only conversion on the pages is niche.words: "EIA sets 40 Mt/y at 5.2 Bcf/d [S84]", which gives 126.3 / 49.2 = 2.57. companies.scale.source converts Golden Pass at EIA's rate. Two tonnes are in use and the pages name one.

### 7. trends.head against unit.income.head: "under USD 7" and "took in USD 7.47". Sure: high.
- trends.head (and niche.inside): "Europe's gas price more than doubled while cargoes left Sabine Pass for under USD 7". unit.income.head: "For each MMBtu it shipped, Sabine Pass took in USD 7.47".
- Text s4, Sabine Pass column: January 8.09, February 11.12, then 6.02 to 6.81. Mean of the nine months: 65.05 / 9 = 7.23 (the text's own 2026 row). "Under USD 7" holds for seven of nine months. In February, the month the doubling is counted from, the dock price was 11.12 against Europe's 11.19. The second headline (trends.price.head) says "after February"; the page headline does not. The dock series ends in September; the doubling runs to November.

### 8. niche story 3, unit.sales: "None publishes its fee" says more than the text. Sure: medium-high.
- niche: "none of the agreements since December 2025 publishes its fee [a]". unit.sales: "None publishes its fee."
- Text s3: "20, none with a published fee per MMBtu". The same section prices one of the 20 (22 April, Delfin and Expand Energy): "about USD 2.9 billion over 20 years for about 1.15 Mt/y, also USD 126 per tonne [a, S174]". 2.9 / 20 / 1.15 = 126.1. A fixed payment is published for one row; only "per MMBtu" makes the text's sentence true.
- Same story: "Buyers sign for twenty years". The table has "for 22 years", "2026 through 2050" and "the 10 years added".

### 9. companies against capital: "Raised" for money not closed, and one issue missing. Sure: high.
- companies, Texas LNG, field "Raised since December 2025": "USD 500 million led by funds HPS manages, subject to closing; a USD 5.7 billion loan waits on the decision". capital.deals puts both (rows 5 and 20) under "Agreed or arranged, not closed".
- companies, NextDecade: "TotalEnergies buys more shares, for about USD 121 million". Text s7: "agreed, not closed" (row 21, same capital group).
- companies, NextDecade "Raised": "USD 3.5 billion and 575.0 million of notes at Rio Grande; a USD 1.0 billion loan". Sum 5.075. capital rows 10 to 12 give 1.0 + 4.075 + 0.35 = 5.425: the Train 5 notes of "USD 350 million" (text s7) are missing.

### 10. capital.owners, Delfin: a stake the text says one of the five controls is drawn as "Another owner". Sure: medium-high.
- capital.owners: "Global Infrastructure Partners" 35.76 "named"; "Its co-investors" 15.38 "fund" (legend: "Another owner").
- Text s6: "a second vehicle it controls for co-investors 15.38%". 35.76 + 15.38 = 51.14% under GIP's control; the legend's first kind is "Held or controlled by one of the five".

### 11. companies against niche and capital: sizes that cannot be added, and "newcomers". Sure: medium.
- companies bars, "Runs today": 58 + 30 + 13.9 + 17 + 6.15 + 2.5 = 127.55 Mt/y (no size for Cove Point). niche hero: 14.27 + 6.79 = 21.06 Bcf/d; at the page's 40 Mt/y for 5.2 Bcf/d that is 162.0 Mt/y. Gap 34 Mt/y: one page is at EIA's peak, the other at owners' stated sizes (source line: "Venture Global's running plants are at nameplate, CP2 at peak"). Cheniere is drawn at 58 and 12, the tops of "about 56 to 58" and "11.5 to 12", and its 12 holds the Sabine Pass expansion that niche says "is not drawn".
- companies.scale.head: "Five newcomers are building, and have shipped nothing yet". One of the five is Port Arthur, "Controlled by KKR"; capital.owners: "KKR controls Sempra Infrastructure, which holds half of Cameron", a running plant.
- companies.deck: "five are being built". Text s5 counts eight projects under construction; three sit in rows of companies that already run.

### 12. Smaller, each sure: high on the quote, low in weight
- unit.income chart (Rows.tsx Income is a waterfall): 7.47 - 4.10 - 0.71 - 0.07 - 0.01 - 0.45 - 0.47 = 1.66, and the last bar is 1.69. The 0.03 is rounding and "USD 16 million of other income", which is not part of the 7.47 the head says 1.69 was "kept" from.
- capital.deals.listText: "Another USD 5.0 billion is in lines". Text s7: two are "renewed and raised from USD 1.0 billion" to 1.25 and "renewed and cut from USD 1.0 billion" to 0.75: 2.0 before, 2.0 after. New money in lines is at most the 3.
- niche.head: "nearly doubling". 17.65 / 21.06 = 84% more (text s1: "would add 86%"); on running alone, 14.27, it is far more than double. The base holds 6.79 still "Starting up".
- trends.price.text: "then reached 28.42 in November". Text s4: "28.63 in October and 28.42 in November". The peak was October.
- trends.terminals.head: "84% of the year's rise". It is January to September (692.6 / 822.3 = 84.2%).
- companies, Golden Pass: "completion now expected by the end of March 2027". Text s5 and unknown.calendar say mechanical completion, "no request yet filed to bring in feed gas".
- believe.head: "two of them can be judged by the middle of 2027". Belief 2's own dates run to "around July" (CP2) and "near the end of the year" (Port Arthur); only Rio Grande's falls by June. Belief 5 hangs on one decision that already "slipped from early 2026".
- niche.sold "Commonwealth" "about 84%, 8 of 9.5 Mt/y" and believe "Commonwealth, with 8 of 9.5" stand beside unknown.left: "The share of Commonwealth's output sold at its decision" (not found). The 8 is "by 1 April 2026"; the decision was 15 May, after "JERA's contract with Commonwealth was terminated on 3 March 2026" (text s3). The pages do not say which side of that the 8 stands on.
- niche hero and believe: the Strait's loss is "over 10" and is drawn as a bar of 10; "15% of what the Strait took" is 1.5 / 10, so at most 15%.
- capital.split: "Owners, not broken down" 5.34 holds the Sabine Pass 3.25, which text s7 says comes "from equity cash flow [S13]". 0.04 + 2.05 + 3.25 = 5.34.

## Score

6 out of 10. The sums are sound almost everywhere I redid them, but the front page's three plants, its fee on unsold LNG and the two-thirds headline each read kinder than the tables behind them, and I would want those three mended before acting on the pages.
