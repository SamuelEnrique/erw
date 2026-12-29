# Verdict of the market-map reader on the geothermal thesis, version 8

Reader: a senior analyst at a research firm that builds market maps and funding trackers. Read alone on 29 December 2026, begun at 10:59 UTC and ended at 11:09 UTC by the machine's clock (`date -u`, read at both ends). Files read: the thesis, its figures (four opened: scope_counts, scope_boxes, scope_year, investors_scope), its data files, the output of `sums.py` (exit 0, 825 lines), the brief and the closed-hosts list. Ten web searches made, all ten spent. Two pages opened through `read_page.py`, both on .gov hosts, both served from the reader's kept copy of 24 December 2026 (no fresh request was forced). My scratch: `runs/c996/readers8/map/` (rebuild.py, tests_rows.py and their outputs).

## 1. Would I pay

**Yes if.** For the data files with a refresh each quarter (the rounds file, the map file with its tests, the investors file, the sources list), not for the 24-page report: USD 3,000 to 6,000 a year, or USD 750 to 1,500 for this one edition, from the team's data and subscriptions line, the one that pays for the deal database and the trade newsletters. The condition: the rounds that stand only on closed hosts come in a marked third tier (a licensed database or a permission), and each refresh carries a list of what changed in ninety days.

I would forward it to the head of our energy transition practice and to the associate who keeps the geothermal sheet, with this note: "Every count and total here rebuilds from its files; I rebuilt 27, 1,898.0 and 53.3% myself. Quote the total only as a floor: it leaves out rounds our database holds (Mazama's Series A, Sage's Series A, Eavor's Canadian rounds), so our own figure will be several hundred million higher. Lift the rows and their source ids; do not lift the page 14 lead counts until Fervo's Series C and D rows are mended."

## 2. The first five minutes

1. Title and the line under it, 20 seconds. Landed on "27 companies in scope, 15 of them core", "a floor", "235 sources cited". A count with a definition in the title is what I look for first.
2. Page 1, the paragraph "The niche, by one rule", 70 seconds, read word by word. Landed on "three tests", "run over 68 names", "a 28th ... known by report only", "11 companies in another business ... in no count or total". I wrote 68 = 15 + 12 + 1 + 11 + 29 on paper to see whether 29 would turn up. It did, on page 3.
3. Skipped the five sentences of argument after their first clause ("The money has come"), 15 seconds. The megawatts and the share price are not my job.
4. Page 2's table of readers, 25 seconds. Landed on my row: "A market map: 3, 13, 14, 15, 16, 17" and "the file to open first: map_segments.csv". Good: it told me where to go and what to open.
5. Page 3, the status table, 60 seconds. Landed on the failing test named for each of the 12, and on "Looked at and left out 29" with its six reasons. Then opened `map_segments.csv` and filtered `status_v5`: 60 seconds. The counts were the file's.
6. Page 13, the class table and the table by year, 50 seconds. Landed on "58 rows", "30 rows", "kept out where they may repeat money already counted".

**Where I stopped:** page 13, at "The first tier in scope is 30 rows", at about five minutes. I stopped because my habit is to rebuild a total before reading what is said about it, and the page gave gross sums by class (1,685.3 and 451.1) and a net total (1,898.0) with no line joining them. I went to the rounds file to make the bridge myself.

## 3. What I can decide with it

- **A market map for a client.** Gives: a scope sentence and three tests, run over 68 names with the deciding source in each cell; four boxes with a sensitivity for the three companies that sit in two; an annex kept apart with its reason; the names left out and why. Leaves me: to add the names never put to the tests, to bring every status line inside ninety days (only 2 of 15 core cards are), and to draw the incumbents and oilfield majors as a layer, which the map only lists in a column.
- **A funding total quoted in a deck.** Gives: a floor that rebuilds (30 rows, each with a source id), a range with every step a row, and the leader's share at each step. Leaves me: the bridge to what a deal database shows. I cannot put "USD 1.9 billion" on a slide without "floor, own pages and filings only".
- **Rows lifted into my own sheet.** Gives: 86 rows with class, date, sum, lead, investors, the reason a row is kept out, and a source id that resolves to an address. This is the part I would pay for. Leaves me: stage labels on one basis, valuations (none but the leader's), and the mend of two lead cells.
- **An investor table for a client who asks who backs the niche.** Gives: 78 names by company with the basis of each (round page, portfolio page, agency list), oil and gas names marked, ten people with roles. Leaves me: cheque counts by year, lead counts by stage, and sums by investor.
- **A first call list for a corporate venture client.** Gives: the seed list of 17 with last round, lead, customer and months since the round. Leaves me: almost everything a call is for, since 10 of 17 show no sum.

## 4. What is missing, ranked

1. **Facts** (pages 13, 15, 24): Mazama Energy's Series A. By search result a database dates USD 36 million to 28 October 2025; the thesis calls the round unknown and rests "8.7 times" on its absence. With it the multiple is 5.6.
2. **Facts** (page 13, the range): a marked third tier, "by a licensed database, not opened", for what neither tier holds (Mazama's 36.0, TerraFerno's seed in US dollars, Eavor's commitment of 2025), and one bridge by company from 1,898.0 through the reported tier to a database's total.
3. **Form** (page 13): one lift-ready table of rounds (stage, date, sum, lead, investors, tier, address) and the printed bridge from gross to net: 2,136.4 gross of venture equity and Form D with a sum, less 238.3 kept out, is the 1,898.0 (1,898.1 on the rounded parts). I had to make it.
4. **Facts** (page 15, the cards): status inside ninety days. Only GA Drilling's and Sage's cards are dated after 30 September 2026; Eden GeoPower's is of February 2024, Eavor's of December 2025, XGS Energy's of February 2026, Rodatherm's says only "2026". No list of what changed in the quarter.
5. **Facts** (pages 13 and 24): a valuation column. No round but the leader's has one; by search result a database prints one for Mazama's Series A (USD 144 million, unsourced). Even a mostly blank column, with its tier, is what a tracker needs.
6. **Argument** (page 3, the rule): the product sentence passes Oriah Geothermal and Invenergy Geothermal Development on the Department's adjectives, with no page of their own read; the rule should say in its own sentence that a developer's federal project counts and a toolmaker's award does not.
7. **Facts** (pages 13 and 15, Eavor): the Canada Growth Fund's commitment of up to about C$138 million stands in the rounds file's note and on no page, and in no line of the range; the step "stated foreign-currency sums converted" converts only two sums in euros.
8. **Facts** (page 3, the 68 names): names I would expect put to the tests and do not find: AltaRock Energy (Newberry before Mazama), Chevron New Energies as a major beside the map, ResFrac, Factor2 Energy. Not checked on the web: my searches were spent.
9. **Argument** (page 14): investors by money, by stage and by year: who leads a Series A and who a Series B, new against repeat names in 2026. The table counts companies only.
10. **Argument** (page 1, the title): "in the United States" over a total that holds USD 22.0 million of a company with no US office or project on a page (TerraWave) and the money of three companies with head offices abroad; one line beside the headline would say it.
11. **Form** (page 15, the table): a reported figure that differs from the first tier carries no R id in its row (Fervo 1,020.5, Sage 126.0, Quaise 271.0); R10 to R13 and R18 are listed in the references and cited nowhere in the body.
12. **Argument** (page 13): rounds counted and median size by stage and year. The one stage median, of Series B, is on page 23, ten pages from the rounds.
13. **Facts** (page 16): origins. 13 of 24 are "no page says", Sage, XGS and Hephae among them; a founder's earlier employer is a standard field of any tracker.
14. **Form** (page 2, the whole): a map-only edition. Pages 1, 3 and 13 to 17 are about 330 of 1,463 lines; Part II's tables on one company bury the map for my reader.
15. **Form** (the files): stale notes. `map_segments.csv` opens with "The 36 companies of the thesis" and says the three names without a card "have a row on page 14" (it is page 15); Endurance Energy's `edge_kind` reads "in scope, not proven" beside a status of "known by report only", so a filter on the wrong column counts 13.

## 5. What is wrong, and what stood

**Stood, rebuilt by me from the files (rebuild.py, not `sums.py`):**
- 68 names: 15 core, 12 in scope and not proven, 1 by report only, 11 annex, 29 left out (15, 2, 2, 3, 4, 3 by reason). Page 3 stands.
- First tier 1,898.0 (unrounded 1,897.990) from 30 counted rows of 58; core 1,876.0; not proven 22.0; Fervo 1,012.6 and 53.3%. Each year of page 13's table stands (6.0, 92.3, 212.8, 12.0, 447.3, 526.6, 562.5, undated 38.4). Each company's first tier on page 15 equals the sum of its rows.
- The class table of page 13 stands (33, 9, 5, 6, 3, 1, 1 rows; 43 with a sum).
- The reported tier: 1,925.3 core, 44.0 not proven, 1,969.3, 2,032.3 with the 28th; the boxes' reported column sums to 1,969.3. By hand from the printed tables.
- Investors: 78 names, 8 in two or more, 7 private, 11 with the reported tier; the three private names in four companies. Page 14's table stands.
- The seed list: 141.1 among 7, 163.1 among 8 with the reported tier, 9.8 of public awards, 36.2 for three toolmakers in 2026.
- References: 229 S ids and 6 T ids make the 235 sources of the line under the title; 26 R ids make the 26 papers. Every id cited in the body is listed.
- `sums.py` ran plainly, exit 0; its lines for the scope, the years, the range and the investors match pages 1, 3, 13 and 14.

**Stood, on the web:**
- Quaise Energy's Form D amendment [S336]: total amount sold USD 179,265,022, date of first sale 2026-06-30, equity. Opened on sec.gov through the reader. The row of USD 179.3 million stands.
- The Department of Energy's list [S217]: the ten names of page 14 (Fervo, Zanskar, AlterG Resources, Quaise, GreenFire, TLS Geothermics, Oriah Geothermal, XGS Energy, Invenergy Geothermal Development, 400C Energy) all stand on it, with Oriah at Fort Worth, Texas. Opened on energy.gov through the reader.
- Endurance Energy: a Series A of USD 54 million led by Founders Fund, USD 63 million in all. By search result; not opened. Stands.
- Hephae: USD 17.8 million Series A, USD 24.7 million in all; Zanskar's Series C of USD 115 million; Sage's of over USD 97 million with Ormat; TerraWave's USD 22 million. By search result (headlines); not opened. All stand.
- Fervo's first block: commercial operation declared 30 September 2026, one day before its date; the other two due by 1 January 2027; no later news found. By search result; not opened. Stands.
- Quaise's status (a rig drilling at Project Obsidian since the summer): nothing later found. Eavor: no equity round of 2026 found. By search result; not opened.

**Wrong, or in doubt:**
1. **Mazama's earlier round** (pages 13, 15 and 24: "no round before September 2026 is on a page"; "the multiple turns on one round no page read shows"). By search result, two deal databases and a release service's page of the company carry a Series A of USD 36 million, dated 28 October 2025 by one, led by Khosla Ventures with Gates Frontier. All three hosts are on the closed list; not opened. If it stands, 2025 outside the leader is 100.6 and 2026 is 5.6 times it, not 8.7; the thesis's own assumed sums of 25 and 50 bracket it, which is to its credit, but the sentence "the private market outside the leader is one year old at its present size" leans on the higher figure. One database's headline also gives the Series B itself as USD 87.4 million of USD 140 million of new capital, against the thesis's 135.0, which page 23 puts whole into its median of Series B rounds (by search result; not opened; the figures conflict among themselves).
2. **A contradiction between pages 13 and 14 and the rounds file, on who led the leader's rounds.** Page 13 says, from first-tier pages, that a venture firm's own page says it led Fervo's Series C and that a release names Devon Energy as lead of USD 244 million [S395, S396]. The rounds file leaves the lead cell of both rows blank, and its Series D row says "it names no lead". Page 14 then counts "a lead on 12" of 30 rows and puts the Series C row (USD 140.8 million) among the 13 rows that "name none", crediting a paper for its investor. With S395, S396 and Helmerich & Payne's own page [S409] taken in, by my sum 12 rows name none and hold USD 388.3 million, 20.5% of the first tier, not 13 rows, 529.1 and 27.9%; and the leads are 14, not 12.
3. **TerraFerno's seed** (page 19: "$15.5 million, seed (no currency named)" [R16]). By search result the round is CAD 15.5 million, about USD 10.8 million by a database's headline. Closed hosts; not opened. The reported tier could carry about 10.8 where it carries 0.
4. **Critical Energy's raise** (page 15: USD 22 million, reported [R24]). A database's headline by search result says a seed of USD 19 million; a paper's headline says 22. Not opened; not settled.
5. **The rule against its own file** (page 3: "the product sentence is decided on the company's own page"). The map file passes Oriah Geothermal and Invenergy Geothermal Development on "the list's words" of the Department, and says of Invenergy "no page of the company's own was read". Two names for which only an agency's page was read (Downhole Emerging Technologies, Phase Advanced Sensor Systems) are left out as undecided. The difference may be meant (a developer's project against a toolmaker's award), but the page does not say so.
6. **Two bases in one total** (page 13: the first tier is "a sum in US dollars on the round's own page or filing"). Fervo's Series A, B and C (USD 182.3 million together) are in at carrying value net of issue costs, by the rounds file, and its Series D and E at gross proceeds. Page 8 and page 23 say "carrying value" in passing; page 13, where the total is defined, does not.
7. **Page 2's rule and page 15's column.** Page 2 says the reported tier "cites the paper by an R id". Page 15's reported column prints 1,020.5, 271.0 and 126.0 with no id in the row; the papers behind Fervo's and Sage's (R11 to R13, R18) are cited nowhere in the body.
8. **Page 16 drops what its files hold, on one address.** Page 16 puts TerraWave Energy under "no page says" for the place of its head office; the origins file's own cell adds "its terms name an Israeli company", and the map file's row calls it "an Israeli company by its site's terms". A small thing, but it is the company whose USD 22.0 million is all of the not-proven money.
9. **XGS Energy's Series B of 2026** (pages 13 and 15, from an investor's newsletter [S212]). My search found no report of such a round, only the sums of 2024 and 2025 and a paper's line that a growth round of USD 60 to 100 million was planned. Not opened; neither confirmed nor refuted.

**Could not check.** The investor's page behind "its investor ... names no round or sum" [S215, khoslaventures.com]: I had no address for its terms from a search result or a link, and my searches were spent, so nothing was opened there. No host's terms were read by me; the only pages opened were on sec.gov and energy.gov.

## 6. Thesis or report

A market report with an audit trail, and a thesis only in places. The parts that carry an argument for my reader: page 1's five sentences; page 3's "What the map shows" (no company sells reservoir monitoring, casing or cement as a line of its own; eight toolmakers have one customer in view) and its line on the three toolmakers that stopped; page 13's "What the table finds" (outside the leader, the market reached its present size in one year, and four companies took 526.3 of 562.5); pages 22 and 23. The parts that only list: pages 14 to 17. Page 16 (origins) says nothing I could put on a slide.

The voice is an auditor's, not a practitioner's. It knows filings, Forms D and how a SAFE conversion double counts, and that is the knowledge a map needs. It says what it could not check, to a fault and with a cost it admits: the seven company sites it may not open "hold most of the private money counted here". For a reader who pays for a deal database that candour cuts both ways: I trust every row it prints, and I know my database holds rows it does not.

It reads long. A venture firm's published thesis would give me the map and the money in four pages and the conviction in two; this gives me 24 pages of which six are mine.

## 7. Score and the next point

**7 out of 10.** Its scope rule produces its list, every count I tried rebuilt from the files, and the rows lift with their sources: for my trade that is rare and worth money. It is not an 8 because I would not forward the total without a note of caution (a floor that misses a known Series A and several known rounds), because two of its own pages disagree on who led the leader's rounds, and because most status lines are older than a quarter.

Three changes that would raise it one point:
1. Carry the rounds the closed hosts hide in a third, marked tier (a licensed database, or a permission asked of the seven companies), starting with Mazama's Series A, and reprint the 2026 multiple and the range with it.
2. Give one lift-ready round table with the bridge from gross to net printed, the lead cells of Fervo's Series C and D mended with page 14's counts, an R id on every reported figure, and the file notes brought up to version 8.
3. Bring every core card's status inside ninety days and add a quarter's change list (new rounds, new names tested, statuses moved), in a map-only edition of pages 1, 3 and 13 to 17.
