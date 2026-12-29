# Version 8 of the geothermal thesis: the editor's note (session 40141, 29 December 2026; the one mend made the same day)
**Counts.** 24 pages; 26,397 words before the references after the mend (limit 26,400 for the mend alone; 25,999 at the hand-over, limit 26,000; version 7 had 23,958); 235 sources and 26 papers cited; 76 rows in `v8_added.md` (73 at the hand-over). Pages opened by the editor: 0. Web searches: 0.
**Checks.** `runs/c996/editor8/check8.py`: exit 0, 0 fails. `sums.py`: exit 0 (plain run and `--write8`). Neither was piped. Both were run again after the last build of the mend.
**Clock (UTC).** Start 08:55:12. First whole version 8 on disk 09:24:34. Whole read 09:51 to 09:54. Hand-over 10:05:32, about 70 minutes against a plan of 80. The mend: start 10:31:06; first build with it 10:42; the changed sentences read in place from 10:46; last build 10:47:32, after three mends found in that read (an "its" that pointed at the preprint, a clause of page 2 that said what a closed page holds, a shorter pointer on page 9), each read again.
**How it is made.** `runs/c996/editor8/tov8.py` rebuilds version 8 from version 7 by exact replacements and fails loudly; the mend's replacements are in `runs/c996/editor8/mend8.py`, which `tov8.py` runs; `sums.py --write8` writes the data files (run it before and after the build: the files index reads the thesis); `added8.py` writes `v8_added.md`; `mk_check8.py` makes the checker from version 7's.
## What changed, by page
1 to 3: 68 names tested, 29 left out, four sources of candidates, the eight candidates and two clauses of the rule. 4, 11: megawatts by buyer, each ours. 5: two unread records; two press sentences (R34, R36). 6, 9: weakest cover 0.72; the 5-year tax class; own money after tax; the preferred layer. 8: a bound that cannot hold; sources and uses by quarter. 10: Blue Mountain on two figures. 13, 14: Alberta's sums; the converted floor; reported investors. 15, 16: Mazama's reported cells. 18 to 24: three questions, GreenFire 55 months, the incumbents today, six kinds counted, Series B median 97.0, a fleet against the wells. No table of version 7 was shortened or moved.
## Part 2: the sixteen faults
All 16 done; fault 12 in the text, its figure the chart maker's. Detail by fault is in the hand-over's copy of this note (commit 2212fd4ec0).
## Part 3: the seven points
1, 2, 4 and 5 done. 3 in part: the count and the money on page 14, the names in `geothermal_2026_investors_reported.csv`, no column on the page.
6 in part: "where" and "whom to call" are lists and not tables (see the lapses); the second paper on the supplier with a run and a paragraph setting Nabors's words against belief V4 were left out for length.
7 in part: the incumbents today in one paragraph; the Gulf's wells a year (kept in the files) and the purchases since 2020 (F37, F38) left out for length.
## Part 6: the eleven rulings as applied
1 NOV's sheet out; page 20 has Baker Hughes's own page (S436) and the third party's list (S404). 2 ESG Today: no word copied; a check bars a quotation in a sentence citing R4 or R33. 3 gtcanalytics.com is cited (S432). 4 GW6 once, on page 5 (R36). 5 page 13, once, in no total. 6 pages 15, 16, 24. 7 page 8 and page 24. 8 and 9 applied. 10 page 3. 11 each said where it bears, but for XGS Energy's purchase (last section).
## What I cut
Repetition and sentences that restate a table on pages 4, 9, 12, 14, 17, 18, 19, 21, 22 and 24; shortened: pages 1, 3, 5, 7, 8, 10, 16, 21. Written and then left out: see Part 3, and a third paper (R35).
## Choices where a person might have been asked
24 pages kept. An established oilfield supplier is named and not counted. Sources and uses: payables paid from the cash, running costs the third quarter's operating loss less stock-based compensation, no revenue of Phase I. Quaise's offering listed as a Series B on Nabors's words, the median without it beside. GreenFire's months run from 3 May 2022. Figures were not touched by the editor.
## My lapses
- lapse: page 18's check reads every table row of that page as a supplier, so two of the three tables the directions ask for could not be tables. I left the check and made them lists.
- lapse: my first builds were 2,800 words over; an hour went to fitting. The whole read came before the last mends of the hand-over; after it only the changed sentences were re-read.
- lapse: three faults of my own were found in that read and mended (a "last row" pointer, a sentence left without its antecedent, a founder's sentence that said more than its page).
- lapse: a line on XGS Energy's purchase rested on the titles of search results alone; I took it out. I had numbered Part 3's points wrongly in my working notes for a time.
- lapse, found by the proof and the marks: 24 rows of the proof and 10 rows of `v8_added.md` were mine to have caught; among them a dropped condition (E21), a hedge dropped (E48), two headlines without their assumptions, and "the company said" for a preprint.
- Changes to version 7's checks: file names; the sums' output; 25 words and three figures a headline; 26 pages; 26,000 words, then 26,400 for the mend by the coordinator's ruling; a note of 80 lines; the current basis first. No check was narrowed otherwise and no exemption added.
## After the third reading
A third reader, r54, alone on a sheet of the sixteen rows changed or new in the mend (`v8_added_marks_c.md`): 13 right, 2 wrong, 1 not found. Synced by hand to the reader's wording, through `runs/c996/editor8/mend8.py` (its last two lines), by the orchestrating session and not the editor: page 3 says "the abstracts submitted for the workshop of February 2027" and not its programme (E4; `candidates_tests.csv` follows); page 1 says the preprint's pilot had run 6,200 hours "with no thermal decline", the preprint's words, and not "without a fall in temperature" (E75: the preprint itself records a slight reduction in July 2024). E16 stays as it is: its second half rests on this chain's own record that the state's host refused our reader, which the reader was not given. Not mended: the header lines of `memo_currency.csv` and `range_steps.csv`, written by earlier versions' writers, still say that no sum in another currency is in a total and that no step converts one, beside version 8's own note in `range_steps.csv` that one row does. After the sync: `check8.py`, `sums.py` and `figures.py` exit 0; 26,397 words.
## After the proof and the second read
The one mend, by `runs/c996/editor8/mend_rulings.md`: the proof's 24 rows, the marks, then the chart maker's six points. No page opened, no search, no new fact: three sentences were settled from rows already checked in the store (E74 to E76 and the rows named below).
- Proof 1: GreenFire 55 in the appendix line and in the line of `sums.py` (the part of version 6).
- Proof 2: the label, not the sum: "every step of this table but the second row's conversion, and that line", on page 13, in `range_steps.csv` and in the appendix.
- Proof 3: page 6 names the column by its heading and says what it holds, a page's own figure or, with a dagger, a sum of ours.
- Proof 4: page 9's headline says "over fifteen years, the credit sold"; the price of the credit stands in the first sentence under it.
- Proof 5: S323 is "a preprint, not peer reviewed, by three authors, two of them the founders" at its first use on pages 1 and 5, "the preprint" after; page 6's text does not use it; page 20 and the appendix follow.
- Proof 6: "4 of its 15 rows, and one row that is not in the file". Proof 7: page 19's closing sentence is marked our inference, on the pages read, and says no page says that developer buys from a company of the list.
- Proof 8: "the eight blocks it calls Cape Google 400" on pages 9 and 22 and in `beliefs_table.csv`.
- Proof 9: settled from the store's row D16: the quarterly report says "with commercial contracts in place" of the 466 alone; page 4 and the appendix say so in the same words.
- Proof 10: page 23's headline says the top stands "on assumed wells and price". Proof 11: `beliefs_table.csv`, V3, has lost the clause that ordered four companies.
- Proof 12: one account of 400C Energy's award on pages 2, 13 and 19 and in `firstcheck_table.csv`. Proof 13: `toolmakers_rows.csv` cites S261 for 400C Energy.
- Proof 14: settled from the store's row X25: the investor's own page names the chief executive (S215); pages 16 and 24 and `origins_place.csv` say so; place and year stay reported.
- Proof 15: page 15 keeps "not readable by us: its own site"; `startups_card.csv` holds the same words in `place_v8` and `founded_v8`.
- Proof 16: `seedlist_teams.csv`, column `tests_of_page_3_v8`. Proof 17 and 18: `companies_table.csv`, three columns ending `_v8`.
- Proof 19: page 7 gives the lowest close and the close of 23 December 2026 and calls 2.26 the ratio of those two.
- Proof 20: the appendix prints the parts before rounding (43.746, 29.946, 181.392, 18.686, 791.246, 429.672); the Rounding line covers a product and a chain; page 8 says so under its table.
- Proof 21: S238 is cited on page 1; S353, S231, S394 and S209 are off the Sources lines of pages 5, 13, 19 and 23.
- Proof 22: "whom to call" stays, with a clause; the two sentences now say that only the company can say. Proof 23: the three conclusions (pages 7, 20, 22) are marked our inference with the pages they rest on; page 22's is a condition.
- Proof 24: "Will Fleckenstein" as the school's page prints it, with the paper's "William" named on page 21 and in the file.
- E1, E4, E8, E21, E48, E54: the reader's wording, or the file's, as ruled. E6: "selected and in negotiations". E36: Coso's row, last of the printed table.
- E16: the sentence names the chain's own record and the plant months file; the row's address names each half. E3: the megawatts file's header line is mended.
- E30, E31, E34, E43, E44: the figures stand; proof 20's parts are printed. E55 and E72: true as printed; E72's row now shows the assumptions.
- Chart maker 1 and 2: two figure lines added word for word (pages 8, 9); page 9 says the figure draws both debts; the page takes the file's "negative".
- Chart maker 3 to 5: `fervo_funding.csv` has `label_on_page_8_v8`; `committee_page.csv` says five bases; `scope_counts.csv` has a note for page 13. Chart maker 6: three columns ending `_v8` in `contracts_buyers.csv` hold 511, 336 and 80.4, each called ours (the checker admits one file on a Data line).
- Not as ruled: proof 12's path is "closed to our reader", with no reason named, since the closed-hosts file gives another reason than a robots file; `v8_added.md` marks a changed row "changed in the mend", the checker's wording, with the proof's row in its last cell.
- Not done: `wells_tests.csv` and `startups_card.csv` keep their earlier cells (the new words are in columns ending `_v8`); the chart maker may need to redraw the figures of pages 9, 21 and 23 (two headlines and one cell changed).
- lapse of the mend: the first build was 4 words over and the first checker run had 20 fails (the first column's wording, one address, three page references without the page's word); each was mended in the line, the checker left as it was. The checker holds this section to 30 lines, so some rows share a line.
## For Samuel's ruling
- ESG Today: may it stand at all (ruling 2)? Hosts with no terms page: gtcanalytics.com is newly cited (ruling 3). geoexpro.com: one row is used; three of its pages were read against two allowed (ruling 4).
- XGS Energy's purchase is on no page read, so the thesis does not say its price was not found. Should a paper be opened for it?
- Should page 18's check be scoped to its own table, so that "where" and "whom to call" can be tables?
- The clause on established suppliers is the editor's wording of the rule: is twenty years in the trade the right line?
- 400C Energy's `/media` path: is it closed by the site's robots file, as the mend's ruling says, or for the reason the closed-hosts file gives? The thesis names no reason until this is settled. By the same ruling pages 13 and 19 say that the sum stands on that path, beside page 2's rule that the thesis never says what such a page holds: may that stand?
