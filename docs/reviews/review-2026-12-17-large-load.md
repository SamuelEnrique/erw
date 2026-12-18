# The large-load dataset, finished as an internal table: for your review (chain 940, 17 December 2026)

1. **Rows:** 988 in `large_load_utility_filings`, from SEC filings of 2022 to 2026.
   - 969 figures: asked 358, in study 45, under agreement 369, in service 27, not stated 170; and 19 "none named".
   - Written internal under the data lock at 21:44 UTC (table138, mend 138). Validator PASS. All 751 of the generic reader's rows found again in the filing's text.
   - Read by eye: all 751 of the generic reader's rows, 750 of them at least twice (the 751st, FirstEnergy's WV 6 GW, a row since mend 131, in eye reads 108 and 110): 573 right, 131 of a kind the Known limits list holds, 47 not sure (Q4 42, Q5 1, Q6 4; C940-377), none not right (`docs/state/c940/settled_verdicts.csv`, C940-297 to C940-689). Every sentence of the extract that gave no row has been read too, every figure left out of a sentence that gave a row (166: 159 rightly, 7 of listed kinds, C940-337 to C940-339), and every row of chain 900's readers at least once (C940-312, C940-313).
2. **Utilities:** 52 parents on the list. 32 have rows (57 companies named); 19 name no large load with a figure; 1 not read.
3. **MW by stage, three largest utilities** (by 2025 retail sales; each stage's latest filing, its largest single figure, never added):
   - **Duke:** under agreement 7,600 (5 May 2026: "economic development projects secured under Electric Service Agreements"); no other stage in its SEC filings.
   - **Exelon:** asked 23,000 (30 October 2026); in study 16,000 (31 July 2025); under agreement 6,500, ComEd's "New TSAs of 6.5+ GW" (30 July 2026; a headline it dates 6 January 2026; the larger 18,000, "committed data center pipeline", is of 6 May 2026); not stated 11,000, "high probability load" (30 October 2026).
   - **Southern:** under agreement 20,000 (10-Q, 5 November 2026); no other stage.
4. **Could not be read:**
   - El Paso Electric: no SEC filings from 2024.
   - Twenty-two commissions:
     - Virginia: paused since 10 October.
     - Ohio, West Virginia, Wisconsin, Maryland, North Carolina: robots files name ClaudeBot.
     - Illinois, Iowa, South Carolina's documents, Nevada, Connecticut's dockets: closed to all agents.
     - Minnesota: documents disallowed.
     - Kentucky: refuses Python clients.
     - Florida: no robots file, script pages. Massachusetts: its file room is a script application.
     - South Dakota: its terms page is a script shell.
     - Michigan: refuses this client.
     - Wyoming: documents behind a session page.
     - Montana, Arkansas: a certificate fails (Arkansas's other host did not resolve).
     - Kansas: its docket system did not answer. New Mexico: its docket host did not resolve, and no terms page is linked.
   - Eight more states, the homes of smaller companies, with no row naming them: robots and terms read, dockets not searched (Maine, Rhode Island, Hawaii, Delaware, DC), or the site refused or did not answer (New Hampshire, Alaska, Tennessee). Delaware's docket system disallows every path.
   - New Jersey's document search refused its one form post.
   - Figures inside charts and images.
5. **Waits for you** (each default holds after 24 hours):
   - (Q1) May the table leave internal for the Datacenters page's grid view after the freeze (AF-C940-1 to 5)? Default: it stays internal.
   - (Q2) Duke files almost none of its data-center figures with the SEC (one figure in 93 documents). Should Duke's own investor site be read, as a new source with its license read first? Default: no, SEC filings only.
   - (Q3) Texas commission figures come from a site whose terms ask for written permission. Should they stay only in this review's internal sheet? Default: yes.
   - (Q4) NorthWestern's slides list each Montana data-center load with "Agreement Status: Development Agreement" (Sabey, Atlas Power, Quantica; since May 2026 the slides call the load "Study Load"). The table reads these 48 rows as under agreement. Is a development agreement an agreement for service? Default: yes, under agreement, as the slide's status says.
   - (Q5) NextEra's release of 21 October 2026: "The company has signed definitive agreements for three federal hub projects with two in Texas and one in Pennsylvania, totaling approximately 16.5 GW". It is under "its large-load opportunity set", but NextEra Energy Resources will "develop, build and operate the projects for fees". The words do not say whether 16.5 GW is load or the projects' generation. The table reads it as load under agreement (1 row). Default: it stays, marked here.
   - (Q6) AES's 8-K and 10-Q of 1 August 2024: "A 310 MW retail supply agreement to support data centers throughout Ohio, which is not included in the Company's PPA backlog"; its 8-K of 28 February 2025 and 10-K of 11 March 2025 repeat "310 MW of retail supply to support data centers throughout Ohio". The words do not say whose load the 310 MW is: AES Ohio's, or customers elsewhere that AES's retail business supplies. The table reads it as AES's load, under agreement in all four rows (the 2025 copies since mend 117, C940-207, from their lead-in "signed or awarded 6.8 GW of new contracts"). Eight eye reads marked it not sure. Default: it stays as read, marked here.
   - (Q7) Fortis's 6-K of 1 August 2025 says of TEP's data-center customer: "Further negotiations are ongoing for additional capacity to support a full build at the initial site for a total of 600 MW". TEP's own filings give its ~300 MW agreement but not the 600 MW. Fortis's filings are read for Central Hudson only. In all, 23 figures are left out on this ground (C940-215): for TEP also "500 MW to 700 MW at a second site"; for ITC, a transmission company, Big Cedar's 1,600 MW in two phases of 800 MW, "another 1,600 MW" for the Big Cedar Load Expansion (6 May 2026) and a substation "to support 300 megawatts" (March 2026). Big Cedar's load is that of IPL's customers there, which Alliant's own filings report (1.9 GW of agreements). Should a parent's figure for a company that files its own reports be taken, named to that company? Default: no; it is a Known limit (C940-194).

Every figure here is counted again from CSV files by `runs/c940/review_counts.py`, into `docs/state/c940/review_counts.csv`. Internal only; nothing under `site/` changed; model spend USD 0. Quotations are the documents' words: footnote marks and bullet characters are left out, "..." marks words left out, and words in square brackets are the review's. Newest first.

## 06:23 UTC

- **C940-689, eye read 411, drawn with `--fewest` (table138, seed 94411; `runs/c940/eye411/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (46 of companies with a listed limit) and the 6 dropped sentences of PSEG, PG&E and Fortis, each with its date and document. Then the key lookup with its "at:" lines, then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits. One is PSE&G's slides of 5 August 2025 ("d206274dex991.htm", the listed document). The other two are Fortis's reports of ITC, by Q7's default: "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (MD&A of 4 November 2025) and "the substation was completed to support 300 megawatts" (release of 6 May 2026).
  - Kept, first pass: 60 of 60 as settled, with 10 Known limits, each key on a list. From WEC Energy Group, each with no state: "Site potential up to 3.5 GW over time" (2 September and 7 November 2025), "Initial announcement expects 1 GW of load" (7 February 2025), "2.6 GW of Demand Forecasted through 2030" (1 June 2026) and "1.3 GW of Demand Forecasted through 2030" (6 February 2026). From CenterPoint: "Eligible as Studied Load(3) ~4 GWs" with TX (28 July 2026). From Oncor: "Demonstrate site control ✓ 27 GW" (6 August 2026) and "approximately 24 GW of large load has been classified as base load" (5 November 2026). From NorthWestern, on the slides with no state: Atlas's 150 MW (5 June 2025) and Sabey's 250 MW (3 September 2025).
  - Not sure, 4: NorthWestern's rows with the own statuses "Development Agreement" (Atlas's 150 MW of 27 May 2026, Sabey's 50 MW of 9 September 2026) and "Letter of Intent + Development Agreement" (Sabey's 50 MW of 10 November 2025), Q4; and AES's 10-K of 11 March 2025, "310 MW of retail supply to support data centers" (Q6). Read right, on no list: PPL's "approximately 4 GW of additional peak demand through 2032" with no state (6 November 2026), and WEC Energy Group's "1.3 GW of Demand Forecasted through 2030" with WI (4 September 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,936 reads.

## 06:22 UTC

- **C940-688, eye read 410, drawn with `--fewest` (table138, seed 94410; `runs/c940/eye410/`), both sides read blind (`close.out`): no change.** The first eye read with C940-687's words: each kept row was read and is described here by the "at:" line of `keys.out`. Read in full first: the digest's five parts, all 60 kept rows (41 of companies with a listed limit) and the 3 dropped sentences of PG&E and PSEG, each with its date and document. Then the key lookup, then the first pass.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Kept, first pass: 60 of 60 as settled, with 13 Known limits, each key on a list. From FirstEnergy: "Pipeline Contracted 5,650 14,365 MW" (30 July 2025). From Oncor's slide of 3 March 2025: "Utility: 73 Requests totaling 3 GW" and the chart's "3 GW 8 GW 4 GW 3 GW" (its 8 GW). From NorthWestern: Quantica's "Load: 175MW growing to 500MW by 2030" on the slide with no state (3 September 2025). From CenterPoint, each with no state: "Interconnection requests now stand at 57GWs" (29 September 2025), "nearly 60GWs" (23 October 2025), "~7.5GWs" of firmly committed load (23 April 2026) and "deliver 10 gigawatts of new load by the end of 2029" (19 February 2026). From WEC Energy Group: "Site potential up to 3.5 GW over time" (4 August 2025) and "1.3 GW of Demand Forecasted through 2030" (5 December 2025), each with no state, and the footnote's "Microsoft/SE WI 3,200 MW" (6 November 2026). From CMS Energy: "~200 MW" of new and expanding load (27 October 2022). From Oncor: "19 GW 14 GW" of Batch Zero eligible load (5 November 2026).
  - Not sure, 6: NorthWestern's slide rows with the own statuses "Development Agreement" (Atlas, 75 MW and 150 MW of 18 May 2026, and 75 MW of 6 November 2026) and "Letter of Intent + Development Agreement" (Sabey's 250 MW of 9 December 2025, Atlas's 150 MW of 12 February 2026), all Q4; and AES's "A 310 MW retail supply agreement" of 1 August 2024 (Q6). Read right: WEC Energy Group's "1.3 GW of Demand Forecasted through 2030" with WI (3 August 2026, the hand-settled right list), FirstEnergy's "11+ GWs beyond 2029" and PSE&G's "These inquiries grew to over 9,400 megawatts as of June 30, 2025" (5 August 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,876 reads.

## 06:21 UTC

- **C940-687, mend: the key lookup prints the words around each kept row's figure (`runs/c940/probe_ids/eye_keys.py`; before: `eye_keys_before_c687.py`), tested: no verdict changed.** Twice in two hours a row was read or described by the end of its printed line, cut at 230 characters, and not by its own figure. Eye read 404's slip was one (C940-679). The other was C940-686's first description of Oncor's 24 GW of 6 August 2024, by the slide's "Current $24B capital plan", where the figure's own words, after the cut, are "Includes 24 GW demand in the Permian Basin". Under each row's line the lookup now prints "at:", 90 characters before and 50 after each place (up to three) where the row's figure as written stands in its sentence.
  - Test, before and after over eye reads 380 to 409 (`keys_before_c687/`, `keys_after_c687/`, `keys_c687_check.out`): 30 files, 1,800 rows, one "at:" line each, and no row's key, list or own status line changed.
  - The first after-run (`keys_c687_check_first.out`) found no figure for 23 rows: the sentence puts a "+" after the value ("17+ GW", "6.5+ GW", "130+ GW", "11+ GWs", "6+ GWs", "10+ GWs") or a footnote mark after the unit ("~2,100 MW2"). The mend allows both; the rerun finds every figure, and C940-680's statuses are the same.
  - The words are a reading aid. They do not change the first pass's rule: a Known limit only where the key stands on a list.

## 06:19 UTC

- **C940-686, eye read 409, drawn with `--fewest` (table138, seed 94409; `runs/c940/eye409/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (42 of companies with a listed limit) and the 4 dropped sentences of PSEG and Fortis, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits: PSE&G's slides of 5 August 2025 ("d206274dex991.htm", the listed document), whose two columns run "rose to more than" and "9,400 megawatts as of June 30, 2025" apart; and by Q7's default, TEP's "full build at the initial site for a total of 600 MW" (MD&A of 1 August 2025) and ITC's "another 1,600 MW of new data center load" (release of 6 May 2026).
  - Kept, first pass: 60 of 60 as settled, with 5 Known limits, each key on a list: CenterPoint's "~4.2GWs Energized in 2029" with no state (23 April 2026); Sempra's "137 gigawatts of potential load" with no state (25 February 2025); WEC Energy Group's "2.6 GW of Demand Forecasted through 2030" with no state (3 August 2026) and its footnote's "Oracle 1,300 MW" (4 December 2026); Oncor's "Includes 24 GW demand in the Permian Basin" (6 August 2024; the printed line, cut at 230 characters, ends before it, at the slide's "Current $24B capital plan", and the digest's entry gives the words).
  - Not sure, all Q4 by the lookup's own status: NorthWestern's slide rows of 2 June and 27 May 2026 ("Development Agreement Filed") and 12 February 2026 ("Letter of Intent + Development Agreement"). Read right: DTE's "an additional 3-4 GW of new load" of 17 February 2026 (the hand-settled right list); NorthWestern's 10-K of 12 February 2026 under "these letters of intent"; and TEP's own 10-Qs of 6 May and 3 November 2026, "approximately 300 MW".
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,816 reads.

## 06:18 UTC

- **C940-685, eye read 408, drawn with `--fewest` (table138, seed 94408; `runs/c940/eye408/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (47 of companies with a listed limit) and the 8 dropped sentences of PSEG, Fortis and PG&E, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 Known limits. Three are Fortis's reports of ITC and TEP by Q7's default: "another 1,600 MW of new data center load" (release of 6 May 2026), the two 800 MW phases (MD&A of 3 November 2026), and TEP's "full build at the initial site for a total of 600 MW" (release of 1 August 2025). The fourth is PG&E's deck of 24 April 2025 ("q125earningspresentation.htm", the document the digest lists).
  - Kept, first pass: 60 of 60 as settled, with 13 Known limits, each key on a list. From CMS Energy: "450 MW Online" (30 October 2025 and 27 October 2026) and "1½ - 2 GW Qualified" (28 July 2026, the digest's entry). From Evergy: Digital Realty's "1.4 gigawatt expansion" under a letter of intent, with no state (5 November 2026). From CenterPoint: "~11GWs" with no state (27 October 2026). From the merger deck: FPL's "8 GW of large load" (18 May 2026). From NorthWestern: Quantica's "500MW by 2030" on the slide with no state (3 September 2025). From WEC Energy Group: "Microsoft/SE WI 3,200 MW" (4 December 2026) and "Adding 500 MW of new customer demand" (6 February 2026). From FirstEnergy's deck of 8 November 2024: "+30,000MW" with OH and "+17,500MW" with no state. From DTE: "an additional 3-4 GW of new load" (23 March 2026). From Oncor: "15 GW 25 GW" (6 August 2024).
  - Not sure, all Q4 by the lookup's own status: NorthWestern's slide rows of 18 May ("Development Agreement Filed"), 27 May and 9 September 2026 ("Development Agreement"). Read right: NorthWestern's 10-Q of 30 October 2025 and 10-K of 12 February 2026, "these letters of intent ... 175 megawatts ... up to 1,100 megawatts or more by 2030"; its slide rows whose own status is "Letter of Intent" (25 March 2025) or "Letter of Intent (Existing transmission customer)" (13 February 2025); and the merger release's "more than 130 GW of large-load opportunities", with no state.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,756 reads.

## 06:16 UTC

- **C940-684, probe: the quotes of C940-673 to C940-683 looked up in the extract (`runs/c940/probe_ids/review_quotes.py --first 673 --last 683`, `review_quotes_673_683.out`): 109 quotes, 92 found; 1 wording corrected.** The 17 not found are none of them a filing's words. They are 8 strings of the digest and lookup files (`listed_kinds_digest.out`, eye read 401's `keys.out`): C940-675's 5 key entries and "covers: ", and "sentences in:" twice (C940-676, C940-678); 7 document names of the digest and the eye reads' dropped samples (C940-676 4, C940-677 1, C940-681 2); and "own status:" and "none after the figure" of C940-680. Each was found in its own file but the last. "none after the figure" is the mend's own text in `eye_keys.py`; C940-680 says the first after-run printed it, but the rerun wrote over that run's files, and no file keeps it now. C940-680 now says so. No verdict changed.

## 06:15 UTC

- **C940-683, eye read 407, drawn with `--fewest` (table138, seed 94407; `runs/c940/eye407/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (39 of companies with a listed limit) and the 3 dropped sentences of Fortis and PSEG, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, D4, ITC's two phases in Fortis's MD&A of 7 May 2025 ("800 MW of new load with a targeted in-service date of 2027, and phase two requires an additional 800 MW").
  - Kept, first pass: 60 of 60 as settled, with 11 Known limits, each key on a list. From WEC Energy Group: the I-94 "2.6 GW through 2030" with WI and "1.3 GW of Demand Forecasted through 2030" with no state (1 April 2026), and the Cloverleaf 1 GW with no state (3 March and 16 May 2025). From CenterPoint: "~10GWs" of Batch Zero base load with TX (28 July 2026) and "8GWs of data center load" with no state (23 April 2026). From CMS Energy: "100 MW signed YTD" (30 October 2025) and "450 MW Online" (28 April 2026). From NorthWestern, two rows of slides with no state: Atlas's 150 MW (3 September 2025) and Sabey's 250 MW (5 June 2025). And FirstEnergy's "Pipeline demand at 19 GW" with no state (27 October 2026).
  - Not sure, 5, all Q4: the 4 NorthWestern slide rows of 12 February, 9 September (2) and 6 November 2026, own statuses "Letter of Intent + Development Agreement" and "Development Agreement", and its 10-Q of 5 November 2026, "our remaining development agreements ... up to approximately 1,250 megawatts or more by 2030". Read right, own status "Letter of Intent": Quantica's "500MW+ by 2030" (12 February 2026) and 175 MW (9 December 2025); and DTE's "Additional Pipeline 5-6 GW" (28 September 2026, the hand-settled right list).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,696 reads.

## 06:14 UTC

- **C940-682, eye read 406, drawn with `--fewest` (table138, seed 94406; `runs/c940/eye406/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (49 of companies with a listed limit) and the 2 dropped sentences of Fortis and PSEG, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, D50, Fortis's MD&A of 1 August 2025: "The developer has also indicated that additional capacity may be required for 500 MW to 700 MW at a second site."
  - Kept, first pass: 60 of 60 as settled, with 9 Known limits, each key on a list: DTE's "additional 3-4 GW of new load" (5 November 2026); the merger deck's "130+ GW data center opportunity" read as FPL's with no state (18 May 2026); CenterPoint's "~5GW Firmly Committed" (19 February 2026), "~2 GWs" eligible as studied load (27 October 2026) and "3.5 gigawatts already under construction" (23 April 2026), each with no state; PPL's "2,000 megawatts" of load growth with no state (28 February 2025); WEC Energy Group's "1.3 GW of Demand Forecasted through 2030" (1 June 2026), "an incremental 2.2 GWs" (10-Q of 30 October 2026) and "2.6 GW of Demand Forecasted through 2030" (11 May 2026), each with no state.
  - Not sure, both Q4 by the lookup's own status: NorthWestern's Quantica row of 18 May 2026 ("Development Agreement Filed") and Sabey row of 2 June 2026 ("Development Agreement"). Read right: Oncor's "5.2 gigawatts of medium load forecast data" (7 May 2026, the hand-settled right list); NorthWestern's Atlas row of 10 November 2025, 150 MW, own status "Letter of Intent (Existing transmission customer)", the row eye read 404 slipped on in its 75 MW form; TEP's own 10-Q of 1 August 2025, "approximately 300 MW".
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,636 reads.

## 06:14 UTC

- **C940-681, eye read 405, drawn with `--fewest` (table138, seed 94405; `runs/c940/eye405/`), both sides read blind (`close.out`): no change.** The first eye read with C940-680's lookup. Read in full first: the digest's five parts, all 60 kept rows (50 of companies with a listed limit) and the 4 dropped sentences of Con Edison, Fortis and PSEG, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, D6, Con Edison's release of 5 November 2026 ("a3q2026earningsreleasepr.htm", the document the digest lists), whose sentence holds Etihad Park's "growing from 6 to 50 MW". The same release's other sentence, kept as K12 (the Port Authority Bus Terminal, "growing from 5 to 47 MW"), and the release of 7 May 2026 (D48, "a1q2026earningsreleasepr.htm", 20 MW of fast-charging capacity alone) were read right. Fortis's sentence is TEP's ~300 MW in the MD&A of 1 August 2025, right by Q7's exception.
  - Kept, first pass: 60 of 60 as settled, with 12 Known limits, each key on a list. These are CenterPoint's "~5 GWs" of incremental demand with no state (27 October 2026), and CMS Energy's "4 - 5 GW" of the pipeline's advanced final stages (28 April and 28 July 2026). From Oncor: its "45 GW" slide's 19 GW (5 November 2026), the "Diversified Energy Demand" slide's 5 GW (5 November 2026), and its 27 GW of base load (6 August 2026). From WEC Energy Group: "1.3 GW of Demand Forecasted through 2030" with no state (11 May 2026). Also AES Indiana's 390 MW (3 November 2026); DTE's "additional 3-4 GW of new load" (15 May 2026); Black Hills's "pipeline exceeds 3 GW" with WY (4 February 2026); Cheyenne Light's "up to 75 megawatts" for the crypto mining customer (3 August 2022); and FirstEnergy's "~4 GW" in active contract negotiations (27 October 2026).
  - Not sure: K20, NorthWestern's Quantica row of 6 November 2026, the lookup's own status "Development Agreement" (Q4). Read right: DTE's 3-4 GW of 5 December 2025 (the hand-settled right list, C940-316) and NorthWestern's 10-Q of 31 July 2025, "up to 400 megawatts or more" under letters of intent.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,576 reads.

## 06:13 UTC

- **C940-680, mend: the key lookup prints each slide row's own agreement status (`runs/c940/probe_ids/eye_keys.py`; before: `eye_keys_before_c680.py`), tested: no verdict changed.** Eye read 404's slip (C940-679) came from a line cut where the status before the row's figure was another company's. For a row whose sentence holds "Agreement Status:", the lookup now adds "own status:", the first status after each place the row's figure as written stands, with or without a space before its unit; other rows print as before.
  - Test, before and after over eye reads 380 to 404 (`keys_before_c680/`, `keys_after_c680/`, `keys_c680.diff`): 124 lines change, all NorthWestern's, each only by the added status; no other line changes. The first after-run printed "none after the figure" (the mend's own words for a row with no status after its figure) for Quantica's "175MW growing to 500MW", written without a space; the mend allows both, and the rerun gives "Letter of Intent" for those rows. The rerun wrote over the first after-run's files, so no file keeps that first output (C940-684).
  - Test over all 94 NorthWestern rows of table138 (`nw_all/keys.out`, `nw_all/status_vs_settled.out`), of which 78 are among the 751 settled: each status agrees with its settled verdict. "Development Agreement" (22), "Development Agreement Filed" (6) and "Letter of Intent + Development Agreement" (8) are all settled not sure (Q4). "Letter of Intent" (16) and "Letter of Intent (Existing transmission customer)" (12) are right, or Known limits where the key stands on a list (10, the slides with no state). The 14 settled rows with no status in their sentence (8 right, 6 not sure) and the 16 rows outside the 751 print no status.
  - The status is a reading aid. The first pass still reads each row in full, and the lookup still gives no verdict.

## 06:09 UTC

- **C940-679, eye read 404, drawn with `--fewest` (table138, seed 94404; `runs/c940/eye404/`), both sides read blind (`close.out`): one first-pass slip, no change.** Read in full first: the digest's five parts, all 60 kept rows (46 of companies with a listed limit) and the 8 dropped sentences of PSEG, PG&E, Fortis and Con Edison, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 59 of 60 as settled. The one difference, K46, NorthWestern's Atlas Power row of 10 November 2025 (75 MW, settled right in 27 eye reads), was marked not sure under Q4. The printed line, cut at 230 characters, ended "Agreement Status: Letter of Intent + Development Agreement ✓ Announced: December 19, 2024 ▪ Company: Atlas Power ▪ Load: 75 MW expect": the status there is Sabey's, the row before. Atlas's own, read in full, is "Agreement Status: Letter of Intent (Existing transmission customer)", a Letter of Intent alone, asked, right. Eye read 403 read the same slide of 9 December 2025 right for both Atlas rows (K4 and K42). The next item tests a mend.
  - Kept, as settled: 5 Known limits, each key on a list (CenterPoint Houston Electric's "approximately two gigawatts" of studied load, 27 October 2026; Dominion's "130+ GW large load" with VA, 18 May 2026; CMS Energy's "~660 MW", 28 April 2026; CenterPoint's "7.5GWs" and "~3 GWs" with no state, 19 February and 27 October 2026); 3 not sure: NorthWestern's "Development Agreement" rows of 2 June 2026 (Atlas and Sabey, Q4) and AES's "310 MW retail supply agreement" of 1 August 2024 (Q6). Read right on the hand-settled right list: Dominion's 132 GW and 21 GW, DTE's "5-6 GW", CenterPoint Houston Electric's "8 gigawatts of data center load to be energized by 2029".
  - After the full read: 52 right, 5 Known limits, 3 not sure.
  - Dropped, read blind: 60 of 60 as settled, all right. Fortis's sentence is TEP's ~300 MW, dropped right by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,456 reads.

## 06:08 UTC

- **C940-678, eye read 403, drawn with `--fewest` (table138, seed 94403; `runs/c940/eye403/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (44 of companies with a listed limit) and the 4 dropped sentences of Central Hudson (Fortis), PG&E and PSEG, each with its date and document. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled, with 12 Known limits, each key on a list: WEC Energy Group's I-94 "2.6 GW through 2030" and "Adding 500 MW of new customer demand" (2 March 2026) and its Port Washington "3.5 GW" with no state (6 February, 2 March and 11 May 2026); NorthWestern's Atlas slide with no state, 75 MW (5 June 2025); CenterPoint's "~8 GWs" and "~10GWs" with no state (27 October 2026); Alliant's 900 megawatts for QTS with no state (7 November 2025); DTE's "additional 3-4 GW of new load" (28 September 2026); Oncor's 24 GW of base load (5 November 2026); Black Hills's "3 GW+ of data center load requests" with WY (5 November 2025).
  - Read right beside listed keys: Black Hills's other 3 GW of 5 November 2025, "expanding our data center load pipeline to more than 3 GW", with no state (the right row of the pair C940-663 found); Oncor's slide 4 GW of 5 November 2026, on no list since C940-675; Oncor's "proposed 300 MW data center" at the Hutto Megasite (3 March 2025), asked by Samuel's ruling on "proposed".
  - After the full read: 47 right, 12 Known limits, 1 not sure (Q4, NorthWestern's Sabey row of 12 February 2026 with "Letter of Intent + Development Agreement").
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's two copies of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025, its release and its MD&A, both on the digest's "sentences in:" line).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,456 reads.

## 06:07 UTC

- **C940-677, eye read 402, drawn with `--fewest` (table138, seed 94402; `runs/c940/eye402/`), both sides read blind (`close.out`): no change.** The first eye read after C940-676. Read in full first: the digest's five parts, all 60 kept rows (41 of companies with a listed limit) and the 3 dropped sentences of Con Edison and PG&E, each with its filing date and document from the sample file, whose verdict column is empty. Con Edison's sentence is in its release of 7 May 2026 ("a1q2026earningsreleasepr.htm"), not the listed one of 5 November 2026, so it was read right with no verdict looked up. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled, with 8 Known limits, each key on a list: CenterPoint's "~13GWs" of Batch Zero submissions with TX (28 July 2026); FirstEnergy's "in active contract negotiations with ~4 GW" with no state (27 October 2026); WEC Energy Group's Port Washington "3.5 GW" with no state (1 June 2026) and its footnote "Oracle 1,300 MW" (6 November 2026); AES Indiana's "390 MW of new load" (5 May 2026); CMS Energy's "~100 MWb signed in 2025" (27 October 2026); DTE's "additional 3-4 GW of new load" (30 April 2026); Oncor's request chart's 4 GW (3 March 2025).
  - After the full read: 46 right, 8 Known limits, 6 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 18 May, 2 June, twice, 9 September and 6 November 2026, and its 10-Q's "these development agreements" of 30 April 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,396 reads.

## 06:06 UTC

- **C940-676, the digest's dropped list names each sentence's filing date and document (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`; before: `runs/c940/probe_ids/listed_kinds_digest_before_c676.out`): no verdict changed.**
  - Each rule of the dropped side's list now carries a line "sentences in:" with the filing date and the document's file name of every sentence it covers: the 9 of Fortis (Central Hudson's CIK) in its MD&A exhibits and releases of 7 May 2025 to 3 November 2026; Con Edison's one, "2026-11-05 a3q2026earningsreleasepr.htm"; PG&E's one, "2025-04-24 q125earningspresentation.htm"; PSEG's one, "2025-08-05 d206274dex991.htm". The diff against the digest before adds these four lines and changes nothing else.
  - The test is eye read 401's case (C940-674): its D44 is in Con Edison's release of 5 November 2026, the listed document, and its D8, the same bullets in the release of 6 August 2026 ("a2q2026earningsreleasepr.htm"), is in none. With the line, a blind read tells the two apart without a settled verdict.
  - The 9 of Fortis read as Q7 gives: ITC's "up to 1,600 MW", its two phases of 800 MW, "another 1,600 MW" and the substation's 300 MW, and TEP's "full build at the initial site for a total of 600 MW" (in the release and in the MD&A of 1 August 2025) and its "500 MW to 700 MW at a second site".

## 06:05 UTC

- **C940-675, the key lookup matches a key only where a list's entry starts (`runs/c940/probe_ids/eye_keys.py`): no verdict changed.** The lookup of C940-666 found a key anywhere in a part of the digest, so a key could stand inside a longer figure's entry: eye read 401's "4 GW (2026-11-05 8-K, Oncor Electric Delivery, TX)" was found inside "24 GW (2026-11-05 8-K, ...)" and "14 GW (2026-11-05 8-K, ...)" (C940-674). A key now matches only after "covers: ", after "; " in a covers list, or at the start of a list line.
  - The test: the lookup was run over eye reads 394 to 401 before and after the mend, with the same digest (`runs/c940/probe_ids/keys_before_c675/`, `runs/c940/probe_ids/keys_after_c675/`, `runs/c940/probe_ids/keys_c675.diff`). Three lines changed. Eye read 401's K59 is now on no list. Eye read 400's K24 (NorthWestern's 50 MW of 3 September 2025) and eye read 401's K8 (CenterPoint's 3 GWs of 28 July 2026) each lose one part, where they had stood inside the entries "250 MW (2025-09-03 8-K, NorthWestern Energy Group Inc, no state)" and "13 GWs (2026-07-28 8-K, CenterPoint Energy Inc, TX)", and keep the eye-read list they stand on as entries. No other key of the 480 kept rows changed its parts.

- **C940-674, eye read 401, drawn with `--fewest` (table138, seed 94401; `runs/c940/eye401/`), closed by `close.out`: no change; one first-pass slip and one dropped sentence not read blind.** Read in full first: the digest's five parts, all 60 kept rows (46 of companies with a listed limit) and the 5 dropped sentences of Central Hudson (Fortis), Con Edison and PG&E. Then the key lookup (`keys.out`), then the first pass.
  - Not blind: before the dropped side's blind file was written, the settled verdict of D44 was looked up, to learn whether Con Edison's listed Known limit (its Etihad Park "growing from 6 to 50 MW", one sentence of 5 November 2026) is that one or the 6 August 2026 copy that is D8. It is D44, a Known limit, and D44 was then marked so; its line in `dropped_60_blind.csv` says it was not blind. The dropped side's list in the digest names no date or document, which C940-676 adds.
  - Kept, first pass: 59 of 60 as settled. One slip, K59: Oncor's slide "Diversified Energy Demand Across Texas ... A broad mix of industries beyond data centers is seeking new or expanded grid" connections, 4 GW (5 November 2026), was marked a Known limit because the lookup found its key inside longer entries (C940-675). Settled right; read right by every earlier eye read but eye290 (eye117 to eye379).
  - After the full read: 49 right, 8 Known limits, 3 not sure (Q4 NorthWestern's 10-Q "these development agreements" of 30 April 2026 and its Sabey row of 12 February 2026 with "Letter of Intent + Development Agreement"; Q6 AES's 10-K copy of "310 MW of retail supply to support data centers throughout Ohio", 11 March 2025). The 8 Known limits: CenterPoint's "~3 GWs" with TX (28 July 2026), "~12.2GWs" (23 April 2026) and "~2.5GW Under Construction" (19 February 2026), the last two with no state; WEC Energy Group's Port Washington and I-94 copies with no state, 1 GW (3 March 2025), 3.5 GW (2 September 2025), 2.1 GW (5 December 2025) and 2.6 GW (3 August 2026); NorthWestern's Atlas slide with no state, 150 MW (5 June 2025).
  - Dropped: 60 of 60 as settled; 57 right and 3 Known limits: Fortis's reports of ITC's two phases of 800 MW (7 May 2025 and 3 November 2026), by Q7's default, and D44.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,336 reads.

## 06:03 UTC

- **C940-673, eye read 400, drawn with `--fewest` (table138, seed 94400; `runs/c940/eye400/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's five parts, all 60 kept rows (46 of companies with a listed limit) and the 4 dropped sentences of Central Hudson (Fortis), PG&E and PSEG. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled. 15 keys stand on a list: 14 Known limits and DTE's 3-4 GW of 17 February 2026, right by the hand-settled list (C940-316).
  - The 14 Known limits: Oncor's slide of 2 April 2024, whose text runs another column into "Facilities in queue range in ... size from 300 MW to 2.6 GW"; WEC Energy Group's I-94 "2.6 GW through 2030" (1 April 2026) and its Port Washington "3.5 GW" with no state (5 December 2025 and 11 May 2026); Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026); DTE's "additional 3-4 GW of new load" (28 September 2026); FirstEnergy's "+17,500MW" (8 November 2024) and "+30,000MW" with OH (the same deck); CenterPoint's Batch Zero values "~11GWs" and "~10GWs" with no state (27 October 2026) and its 10-Q's "approximately two gigawatts of its previously submitted studied load demand" (27 October 2026); NorthWestern's Sabey slide with no state (3 September 2025); NextEra's "15 GW of large load hubs by 2035" with VA (18 May 2026); CMS Energy's chart value "4 - 5 GW" (28 April 2026).
  - After the full read: 43 right, 14 Known limits, 3 not sure, all Q4 (NorthWestern's 10-Q "these development agreements" of 30 July 2026, its Sabey "Development Agreement" row of 2 June 2026 and its Sabey row of 9 December 2025 with "Letter of Intent + Development Agreement").
  - Dropped, read blind: 60 of 60 as settled, all right. Among them Fortis's "agreement to provide ~300 MW to a data center" at TEP (1 August 2025), rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,276 reads.

## 06:01 UTC

- **C940-672, the quote probe over C940-659 to C940-671 (`runs/c940/probe_ids/review_quotes.py --first 659 --last 671`, `runs/c940/probe_ids/review_quotes_659_671.out`): no misquote.** 139 quoted strings of 8 characters or more, 133 found in the extract's sentences. The other 6 are no document's words: three entries of the digest as it prints them ("1.2 GW (2024-08-01)" in C940-662, and with form, filer and state "1.2 GW (2024-08-01 10-Q, AES Corp, no state)" in C940-663 and "19 GW (2026-11-05 8-K, Oncor Electric Delivery, TX)" in C940-665, whose lines stand in `runs/c940/probe_ids/listed_kinds_digest.out`) and three of the key lookup ("on no list" and the eye read 394 line in C940-666, the eye read 398 line in C940-670), each checked against its file when the item was written.

## 06:00 UTC

- **C940-671, eye read 399, drawn with `--fewest` (table138, seed 94399; `runs/c940/eye399/`), both sides read blind (`close.out`): no change.** The first eye read after C940-670. Read in full first: the digest's five parts, all 60 kept rows (43 of companies with a listed limit) and the 8 dropped sentences of Central Hudson (Fortis), PG&E and PSEG. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled, with 7 Known limits, each key on a list: Alliant's "electric service agreement (ESA) for 900 megawatts for the QTS" with no state (7 November 2025); NorthWestern's slides with no state, Sabey's "50 MW expected to grow to 250 MW" (5 June 2025) and Atlas's "75 MW expected to grow to 150 MW" (3 September 2025); Oncor's request chart of 3 March 2025, its 3 GW and 4 GW; WEC Energy Group's "Adding 500 MW of new customer demand" (1 April 2026) and its Cloverleaf copy with no state, 1 GW (16 May 2025).
  - Read right with no key on a list: AEP's "proposed 10.4 GW data center campus" (28 October 2026), asked by Samuel's ruling on "proposed"; NorthWestern's slide of 13 February 2025, "Load: 50 MW expected to grow to 250 MW" with "Letter of Intent" and MT.
  - After the full read: 49 right, 7 Known limits, 4 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 18 May 2026, twice, 27 May 2026 and 6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default: Fortis's reports of ITC's "up to 1,600 MW" and its two phases of 800 MW (7 May 2025), and of TEP's negotiations "to support a full build at the initial site for a total of 600 MW" (1 August 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,216 reads.

## 05:59 UTC

- **C940-670, the digest lists the kept rows settled not sure by eye reads alone (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Of the 47 rows settled not sure, 45 are settled by hand and stand on the digest's not-sure list with their rule. The other 2 are settled by the eye reads' agreement alone, and until now no list held them: AES's 10-Q of 1 August 2024, "A 310 MW retail supply agreement to support data centers throughout Ohio", whose 8-K copy of that day is on the hand list under Q6; and NorthWestern's slide of 27 May 2026, "Study Load: 50 MW ramping to 200 MW" with "Development Agreement", under Q4.
  - Eye read 398 read the first under Q6 with no key on a list (C940-669). A fifth part of the digest now lists both with their keys, and the key lookup finds it: on eye read 398, "K29 310 MW (2024-08-01 10-Q, AES Corp, OH) -> Kept rows settled not sure by eye reads alone (2)" (`runs/c940/eye398/keys_c670.out`).
  - The fourth part's note now says that rows settled right by eye reads alone are not listed, and that those settled not sure are in the fifth part.

## 05:59 UTC

- **C940-669, eye read 398, drawn with `--fewest` (table138, seed 94398; `runs/c940/eye398/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's four parts, all 60 kept rows (45 of companies with a listed limit) and the 3 dropped sentences of Central Hudson (Fortis) and PG&E. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled, with 14 Known limits, each key on a list: Dominion's copy of the merger deck's "130+ GW large load" with VA (18 May 2026); DTE's "additional 3-4 GW of new load" (30 April 2026); Black Hills's "option to expand service to up to 75 megawatts" (3 August 2022); AES Indiana's "390 MW of new load" (4 August and 3 November 2026); WEC Energy Group's 10-Q "incremental 2.2 GWs" (4 August 2026) and its Port Washington copies with no state, 3.5 GW (7 November 2025) and 1.3 GW (2 March 2026); CMS Energy's chart value "4 - 5 GW" (30 October 2025) and its "New & Expanding Load YTD 2022 ~200 MW" (27 October 2022); Oncor's slide's 24 GW (6 August 2024) and its "approximately 27 GW of base load" (6 August 2026); NorthWestern's Sabey slide with no state, "50 MW expected to grow to 250 MW" (3 September 2025); FirstEnergy's "14,365 MW" after a legend of two stage labels (30 July 2025).
  - One row read not sure with no key on a list: AES's 10-Q of 1 August 2024, "A 310 MW retail supply agreement to support data centers throughout Ohio", read under Q6 as its 8-K copy of that day is. Settled not sure by 26 earlier eye reads; the digest lists only the three AES rows settled by hand. C940-670 lists the rows settled not sure by eye reads alone.
  - After the full read: 39 right, 14 Known limits, 7 not sure: Q6 that row, and Q4 six NorthWestern rows (the Sabey "Letter of Intent + Development Agreement" rows of 10 November 2025, twice, and 12 February 2026; "Development Agreement" rows of 18 May, 2 June and 6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's substation "to support 300 megawatts ("MW") of load growth" (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,156 reads.

## 05:58 UTC

- **C940-668, eye read 397, drawn with `--fewest` (table138, seed 94397; `runs/c940/eye397/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's four parts, all 60 kept rows (47 of companies with a listed limit) and the 4 dropped sentences of Central Hudson (Fortis), PG&E and PSEG. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled. 11 keys stand on a list:
    - 7 Known limits: WEC Energy Group's I-94 "2.6 GW of Demand Forecasted through 2030" with no state (11 May and 4 September 2026), its Port Washington "1.3 GW" with no state (7 November 2025 and 1 June 2026), and its footnote "Oracle 1,300 MW" (6 November 2026); FirstEnergy's "~95GWs in large load studies" (30 July 2025); DTE's "additional 3-4 GW of new load" (23 March 2026).
    - 4 on the hand-settled list: Oncor's "5.2 gigawatts of medium load forecast data" (7 May 2026), the merger slide's 21 GW (18 May 2026) and Wisconsin Electric's 1.3 GW with WI (3 August 2026), all right; AES's "310 MW retail supply agreement" (1 August 2024), not sure under Q6.
  - DTE's 3-4 GW of 7 November 2025, the deck that settled the rule right (C940-316), has no key on a list and was read right.
  - After the full read: 47 right, 7 Known limits, 6 not sure: Q6 that row, and Q4 five NorthWestern rows (the "Letter of Intent + Development Agreement" deck of 12 February 2026; "Development Agreement" rows of 18 May, 9 September, twice, and 6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default: Fortis's reports of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (4 November 2025) and of the substation "to support 300 megawatts ("MW") of load growth" (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,096 reads.

## 05:57 UTC

- **C940-667, eye read 396, drawn with `--fewest` (table138, seed 94396; `runs/c940/eye396/`), both sides read blind (`close.out`): no change.** Read in full first: the digest's four parts, all 60 kept rows (43 of companies with a listed limit) and the 2 dropped sentences of PG&E. Then the key lookup (`keys.out`), then the first pass.
  - Kept, first pass: 60 of 60 as settled. 8 keys stand on a list: 7 Known limits and DTE's "5-6 GW of additional opportunities" (28 July 2026), right by the hand-settled list (a range keeps its upper figure).
  - The 7 Known limits: CenterPoint's "10 gigawatts of new load by the end of 2029" (19 February 2026), its "3.5 gigawatts already under construction" (23 April 2026) and its Batch Zero "~2 GWs" eligible as studied load (27 October 2026), each with no state; CMS Energy's chart values "~1 - 2 GW" (28 April 2026) and "~450 MW a Online" (30 October 2025); WEC Energy Group's "1.3 GW of Demand Forecasted through 2030" with no state (1 April 2026); NextEra's copy for Florida Power & Light of the "130+ GW data center opportunity" (18 May 2026).
  - Rows read right that sit beside listed ones: CenterPoint's "10 gigawatts of new industrial load" of 23 April 2026 with TX (no key on a list); WEC Energy Group's "1.3 GW of Demand Forecasted Through 2031" of 6 November 2026 with WI; CMS Energy's "~110 MW b signed YTD" (28 April 2026).
  - After the full read: 52 right, 7 Known limits, 1 not sure (Q4, NorthWestern's Quantica "Development Agreement" row of 27 May 2026).
  - Dropped, read blind: 60 of 60 as settled, all right. Among them PG&E's "10 GW data center pipeline" of its key takeaways (31 July 2025), a figure chain 900's table gives.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 22,036 reads.

## 05:56 UTC

- **C940-666, eye read 395, drawn with `--fewest` (table138, seed 94395; `runs/c940/eye395/`), both sides read blind (`close.out`): no change; and a lookup of each kept row's key on the digest's lists (`runs/c940/probe_ids/eye_keys.py`, `runs/c940/eye395/keys.out`).**
  - The lookup prints each kept row's key, the same the digest prints since C940-663 (figure as written, filing date, form, filer, state as read), and the digest parts that hold it, or "on no list". It says where a key is listed, not the row's verdict. Run on eye read 394, it gives "K58 19 gigawatts (2026-11-05 8-K, Oncor Electric Delivery, TX) -> on no list", the row C940-665 marked a Known limit in error.
  - Eye read 395 was read in full first: the digest's four parts, all 60 kept rows (45 of companies with a listed limit) and the 3 dropped sentences of Central Hudson (Fortis), PG&E and PSEG. The lookup was then run, and the first pass written.
  - Kept, first pass: 60 of 60 as settled. 11 keys stand on a list:
    - 9 Known limits: WEC Energy Group's footnote "Microsoft/SE WI 3,200 MW" (6 November and 4 December 2026), its "Adding 500 MW of new customer demand" (6 February 2026), and its Port Washington copies with no state, 3.5 GW (4 August 2025) and 1 GW (4 April 2025); CenterPoint's Batch Zero values "~4 GWs" (28 July 2026) and "~5 GWs" (27 October 2026); Oncor's 24 GW of base load (5 November 2026) and its slide's 25 GW (6 August 2024).
    - 2 on the hand-settled list: CenterPoint Houston Electric's "expecting 8 gigawatts of data center load to be energized by 2029" (23 April 2026), right; AES's "310 MW of retail supply to support data centers throughout Ohio" (28 February 2025), not sure under Q6.
  - After the full read: 49 right, 9 Known limits, 2 not sure (Q6 that row; Q4 NorthWestern's Sabey "Development Agreement" row of 9 September 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's two phases of 800 MW (3 November 2026, the second now "an expected in-service date of 2029").
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,976 reads.

## 05:54 UTC

- **C940-665, eye read 394, drawn with `--fewest` (table138, seed 94394; `runs/c940/eye394/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (44 of companies with a listed limit) and the 3 dropped sentences of Con Edison and PSEG in full. Each candidate's filing date, form and filer were looked up on the digest's lists before the first pass was written.
  - Kept, first pass: 59 of 60 as settled. One slip, K58: Oncor's "approximately 19 gigawatts of load from various other industrial sectors" (5 November 2026) was marked a Known limit because the covers line of the Batch Zero rule holds "19 GW (2026-11-05 8-K, Oncor Electric Delivery, TX)". That entry is the same filing's slide, "Eligible Load Conditional Load 19 GW 14 GW Base Load", and the figure as written differs: "19 gigawatts" against "19 GW". Settled right, and every one of 26 earlier reads (eye80 to eye378) read it right. The lookup had matched the date and filer and only the number; from here the figure as written is matched too, unit word included.
  - After the full read: 44 right, 12 Known limits, 4 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 18 May, 2 June, twice, and 9 September 2026). The 12 Known limits, each on a list as written: WEC Energy Group's I-94 2.6 GW with WI (6 February 2026) and with no state (1 June 2026); its Port Washington copies with no state, 1.3 GW (6 February 2026), 1 GW (7 February 2025) and 3.5 GW (6 February and 1 April 2026); its 10-Q's "incremental 2.2 GWs" (30 October 2026); NorthWestern's "175MW growing to 500MW" slide with no state (3 September 2025); AES Indiana's "390 MW of new load" (5 May 2026); CMS Energy's chart values "~660 MW" (28 April 2026) and "900 MW" (30 October 2025); Oncor's "approximately 24 GW of large load has been classified as base load" (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right. Among them Con Edison's "exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin over a capability, and PPL's "If all 13 GW come online" (17 July 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,916 reads.

## 05:53 UTC

- **C940-664, eye read 393, drawn with `--fewest` (table138, seed 94393; `runs/c940/eye393/`), both sides read blind (`close.out`): no change.** The first eye read after C940-663: the digest's four parts were read, each entry with its form, filer and state, then all 60 kept rows in full (45 of companies with a listed limit) and the 6 dropped sentences of Central Hudson (Fortis), Con Edison and PG&E in full.
  - Kept, first pass: 60 of 60 as settled, with 17 Known limits, the most in one draw since C940-641; each stood on a list by figure, date, form, filer and state. The draw held all three of CMS Energy's figures of its slide of 27 October 2026: "~100 MWb signed in 2025" and "450 MW Onlineb" on the chart rule's covers line, "~195 MWb signed YTD" on none and right.
  - After the full read: 40 right, 17 Known limits, 3 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 27 May and 6 November 2026 and its "Letter of Intent + Development Agreement" row of 12 February 2026). The 17 Known limits: Black Hills's 3 GW with WY (4 February 2026 and 5 November 2025); Oncor's 14 GW and 27 GW of Batch Zero (5 November and 6 August 2026); CMS Energy's chart values 2 GW (28 July 2026), 100 MW (30 October 2025 and 27 October 2026) and 450 MW (27 October 2026); WEC Energy Group's footnote "Oracle 1,300 MW" (4 December 2026) and its Port Washington copy with no state (25 June 2025); CenterPoint's base load of 10 GW in its 10-Q (27 October 2026) and its slide (28 July 2026); NorthWestern's slides with no state (3 September and 5 June 2025); DTE's "additional 3-4 GW of new load" (5 November 2026); NextEra's copy of FPL's 8 GW with no state (18 May 2026); FirstEnergy's "Pipeline demand at 19 GW" (27 October 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's two phases of 800 MW (7 May 2025). Right among the drops: the ACC's approval of TEP's "Energy Supply Agreement for approximately 300 megawatts" (12 February 2026), by Q7's exception; AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024), power sold.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,856 reads.

## 05:52 UTC

- **C940-663, each entry of the digest's lists names its form, filer and state as read (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Eye read 392 found that a figure and a filing date do not part two filings of one day (C940-662). A count over the 751 settled rows, grouped by company, figure as written, date and form, found six groups that hold rows settled differently, and the filer and the state as read part every one:
    - Black Hills's 3 GW of 5 November 2025: with WY a Known limit, with no state right;
    - the merger deck's "130+ GW" of 18 May 2026: Dominion's copy with VA a Known limit, its copy with no state right; NextEra's copy filed for Florida Power & Light a Known limit, NextEra Energy's own right;
    - Sempra's 137 gigawatts of 25 February 2025: Sempra's filing with no state a Known limit, Oncor's with TX right;
    - the 2.2 GWs of WEC's 10-Qs of 4 August and 30 October 2026: WEC Energy Group's with no state a Known limit, Wisconsin Electric's with WI right.
  - So each covers entry and each entry of the eye reads' list now reads, for instance, "1.2 GW (2024-08-01 10-Q, AES Corp, no state)", which leaves out AES's 8-K of that day. Still no event id is printed.

## 05:51 UTC

- **C940-662, eye read 392, drawn with `--fewest` (table138, seed 94392; `runs/c940/eye392/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (48 of companies with a listed limit) and the 3 dropped sentences of Central Hudson (Fortis) and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. One row came near a slip: AES's 8-K of 1 August 2024, "Signed agreements to support 1.2 GW of new data center load at US utilities", read under agreement, is settled right, while the digest's covers line "1.2 GW (2024-08-01)" belongs to AES's 10-Q of the same day, the sub-bullet with no stage; a figure and a date do not part the two filings. C940-663 adds the form to each covers entry.
  - After the full read: 46 right, 11 Known limits, 3 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 27 May 2026, twice, and its 10-Q's "these development agreements", 30 July 2026). The 11 Known limits, each on a list: CenterPoint's "~5GW Firmly Committed(2)" (19 February 2026) and "Interconnection requests now stand at 57GWs" (29 September 2025), with no state; WEC Energy Group's "Adding 500 MW of new customer demand" (2 March 2026) and its "1.3 GW of Demand Forecasted through 2030" with no state (11 May 2026); Oncor's 27 gigawatts of base load (6 August 2026), its Oil + Gas 5 GW "Potential" (5 November 2026) and its slide's 15 GW (6 August 2024); Sempra's "137 gigawatts of potential load" with no state (25 February 2025); CMS Energy's "~100 MW b signed in 2025" and "450 MW Online b" (28 April 2026); DTE's "additional 3-4 GW of new load" (15 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default: Fortis's reports of ITC's project "to serve up to 1,600 MW of new data center load at the Big Cedar Industrial Center" and its two phases of 800 MW (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,796 reads.

## 05:50 UTC

- **C940-661, eye read 391, drawn with `--fewest` (table138, seed 94391; `runs/c940/eye391/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (47 of companies with a listed limit); the draw held no dropped sentence of Central Hudson, Con Edison, PSEG or PG&E.
  - Kept, first pass: 60 of 60 as settled. CenterPoint's release and deck of 23 April 2026 gave four rows, each a Known limit on a list: "more than 12 gigawatts of firmly committed industrial load" and "8GWs of data center load expected to be energized by 2029" on the hand rule's covers line (a city named alone gives no state), "~7.5GWs" on the eye reads' list; its 27 October 2026 "~8 GWs" of cumulative energization and its 19 February 2026 "7.5GWs" are on the eye reads' list too. Black Hills's "data center pipeline of more than 3 GW" with no state (6 May 2026) and its "additional load requests of 2.5 GW+" (5 November 2025) are on no list and settled right.
  - After the full read: 45 right, 10 Known limits, 5 not sure: Q4 4 (NorthWestern's 10-Qs of 30 April and 5 November 2026 and its "Development Agreement" slide rows of 27 May and 2 June 2026) and Q5 1 (NextEra's "totaling approximately 16.5 GW", 21 October 2026). The other Known limits: NorthWestern's slide with no state (5 June 2025); Oncor's request chart's 8 GW (3 March 2025); CMS Energy's chart value 5 GW (28 July 2026); WEC Energy Group's "Demand Update" 2.6 GW (2 March 2026); AES's "1.2 GW of new data center load at U.S. utilities" (1 August 2024).
  - Dropped, read blind: 60 of 60 as settled, all 60 right; among them NextEra's merger deck footnote "Assumes 5,000 MW project", a hypothetical (18 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,736 reads.

## 05:49 UTC

- **C940-660, eye read 390, drawn with `--fewest` (table138, seed 94390; `runs/c940/eye390/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (41 of companies with a listed limit) and the 8 dropped sentences of Central Hudson (Fortis), Con Edison, PSEG and PG&E in full.
  - Kept, first pass: 60 of 60 as settled, a Known limit marked only for a figure and date on the digest's lists. WEC Energy Group's deck of 4 September 2026 shows how the lists part the rows of one deck: its "Site potential up to 3.5 GW over time" and its "1.3 GW of Demand Forecasted through 2030", both with WI, are on no list and settled right, as its 2.6 GW, on the eye reads' list, is not.
  - After the full read: 46 right, 10 Known limits, 4 not sure, all Q4 (NorthWestern's "Letter of Intent + Development Agreement" read under agreement, 9 December 2025, its 10-Q's "our remaining development agreements", 5 November 2026, and its "Development Agreement" slide rows of 18 May and 9 September 2026). The 10 Known limits, each on a list: Black Hills's "Our pipeline exceeds 3 GW" with WY (4 February 2026); NorthWestern's slide with no state (3 September 2025); WEC Energy Group's I-94 2.1 GW (7 November 2025), its "1.3 GW of Demand Forecasted through 2030" (5 December 2025) and its "Site potential up to 3.5 GW" (2 March 2026), each with no state; the merger deck's Dominion VA 51 GW (18 May 2026); PPL's 2,000 megawatts (28 February 2025); CenterPoint's "~4.2GWs Energized in 2029+" (23 April 2026) and "~3 GWs" of cumulative energization (27 October 2026); Oncor's 19 GW of Batch Zero (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits: Con Edison's list of commercial customers, "Etihad Park Major League Soccer stadium and Metropolitan Park entertainment complex in Queens, growing from 6 to 50 MW" (5 November 2026, listed), and by Q7's default Fortis's reports of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (7 May 2025) and its phases of 800 MW (3 November 2026). Right among the drops: Fortis's reports of TEP's agreement "requiring potential power demand of approximately 300 MW" (1 August 2025) and of the ACC's approval (12 February 2026), by Q7's exception; NorthWestern's release on Quantica's "proposed 500 megawatt project in Montana" (31 July 2025), read by chain 900's reader.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,676 reads.

## 05:48 UTC

- **C940-659, eye read 389, drawn with `--fewest` (table138, seed 94389; `runs/c940/eye389/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (45 of companies with a listed limit) and the 10 dropped sentences of Central Hudson (Fortis), Con Edison, PSEG and PG&E in full.
  - Kept, first pass: 60 of 60 as settled, the third in a row since C940-655. Since that item the digest's two lists of Known limits hold all 131 (81 settled by hand with their rules and covers lines, 50 by eye reads with their words), so the pass marked a row a Known limit only when its figure and date stand on one of them; five rows of the same decks as listed figures were read for themselves and are settled right: CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings" with TX (23 April 2026), Oncor's "proposed 300 MW data center" (3 March 2025) and that slide's "Government: 4 requests totaling to 14MW", WEC Energy Group's "1.3 GW of Demand Forecasted through 2030" with WI (4 September 2026) and Black Hills's "up to 45 megawatts" for the crypto mining customer (3 August 2022), whose option to 75 MW is the listed figure.
  - After the full read: 45 right, 12 Known limits, 3 not sure: Q4 2 (NorthWestern's "Development Agreement" slide rows of 27 May and 9 September 2026) and Q6 1 (AES's 10-Q "A 310 MW retail supply agreement to support data centers throughout Ohio", 1 August 2024). The 12 Known limits, each on a list: Alliant Energy's QTS Madison 900 megawatts (7 November 2025); CenterPoint's "~3 GWs" of cumulative energization (27 October 2026), its "~2.5GW Under Construction" (19 February 2026) and its "Interconnection requests of nearly 60GWs" (23 October 2025), each with no state; Oncor's Oil + Gas 5 GW "Potential" (5 November 2026) and its slide's "growing 15 GW 25 GW", the 25 GW (6 August 2024); Sempra's "137 gigawatts of potential load" with no state (25 February 2025); CMS Energy's chart values 5 GW (28 April 2026) and 2 GW (30 October 2025); AES's "1.2 GW of new data center load at U.S. utilities" (1 August 2024); Black Hills's "3 GW+ of data center load requests" with WY (5 November 2025); WEC Energy Group's Port Washington copy with no state (1 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default: Fortis's reports of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025) and of ITC's "another 1,600 MW of new data center load" (6 May 2026). Right among the drops: Fortis's report of the ACC's approval of "an Energy Supply Agreement for approximately 300 megawatts" (12 February 2026), by Q7's exception; PG&E's deck of 7 November 2024, "Incremental Load 1,000 MW", a model; Con Edison's projected peak demands "CECONY 12,610 MW" and "O&R 1,600 MW" (20 February 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,616 reads.

## 05:45 UTC

- **C940-658, the quote probe over C940-646 to C940-657 (`runs/c940/probe_ids/review_quotes.py --first 646 --last 657`, `runs/c940/probe_ids/review_quotes_646_657.out`): 143 quotes, 131 found in the extract; the other 12 are not quotes of a filing.** Eleven quote a settled basis (`docs/state/c940/settled_verdicts.csv`: "a figure after a legend of two stage labels is not stated", "the merger slide's 132 GW and 21 GW read another body's, asked, since mend 116", "between two figures, the words up to the last comma go to the earlier one ...", "a range keeps its upper figure and says so", the basis forms "listed since C940-297:" and "listed (...):") or a line of the digest's output (`runs/c940/probe_ids/listed_kinds_digest.out`: the rule "WEC's Microsoft 500 MW, DTE's 3-4 GW, ..." and the two covers lines). One is a filing's words with a footnote mark left out, as the page-head rule allows: C940-648's "High-Quality Data Center Pipeline of 3 GW+", where Black Hills's slides of 4 February 2026 read "Pipeline1 of 3 GW+". No item is mended.

## 05:45 UTC

- **C940-657, eye read 388, drawn with `--fewest` (table138, seed 94388; `runs/c940/eye388/`), both sides read blind (`close.out`): no change.** The digest's four parts were read, then all 60 kept rows in full (47 of companies with a listed limit) and the 3 dropped sentences of PSEG and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. The covers lines decided four rows of the same decks: CMS Energy's "~195 MWb signed YTD" (27 October 2026), not on the chart rule's line, is right, and the same chart's "~100 MWb signed in 2025" is on it; Wisconsin Electric's "potential to add an incremental 2.2 GWs" with WI (4 August 2026) is right, and WEC Energy Group's copy with no state (30 October 2026) is on the list.
  - After the full read: 49 right, 9 Known limits, 2 not sure, both Q4 (NorthWestern's "Letter of Intent + Development Agreement" read under agreement, 9 December 2025, and its 10-Q's "these development agreements", 30 July 2026). The 9 Known limits: CMS Energy's chart values 2 GW (30 October 2025 and 28 July 2026) and 100 MW (27 October 2026); WEC Energy Group's Vantage copy with no state (1 April 2026) and its 2.2 GWs with no state (30 October 2026); NorthWestern's slides with no state (5 June 2025, twice); Oncor's slide of 2 April 2024, "Facilities in queue range in ... size from 300 MW to 2.6 GW"; CenterPoint's "~4.2GWs Energized in 2029+" with no state (23 April 2026).
  - Right, read in full: the merger slide's 21 GW read another body's, asked (18 May 2026, settled by hand); Oncor's "137 GWs of potential load" with TX (3 March 2025); DTE's "Multiple other opportunities provide an additional 3-4 GW of new load" (17 February 2026), by C940-316; NorthWestern's Atlas Power "Letter of Intent" rows of 9 December 2025, read asked.
  - Dropped, read blind: 60 of 60 as settled, all 60 right; among them PG&E's deck of 13 February 2025 ("5.5 GW 3.5 GW"), whose figures chain 900's table gives, and AEP's 10-Q "For the balance of the approximately 10.4 GW" (28 October 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,556 reads.

## 05:44 UTC

- **C940-656, eye read 387, drawn with `--fewest` (table138, seed 94387; `runs/c940/eye387/`), both sides read blind (`close.out`): no change.** The first eye read after C940-654 and C940-655: the digest's four parts were read, covers lines and the Known limits settled by eye reads included, then all 60 kept rows in full (43 of companies with a listed limit) and the 4 dropped sentences of Central Hudson (Fortis), Con Edison and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. Two rows the covers lines decided: WEC Energy Group's 10-Q of 4 August 2026, "This site has the potential to add an incremental 2.2 GWs" with no state, is on the eye reads' list (a Known limit), and Wisconsin Electric's copy of the same sentence of 30 October 2026, with WI, is not (right); DTE's "3-4 GW" of 30 April 2026 is on the list, and its 4 GW of 28 July 2026, read from "pipeline", is not (right).
  - After the full read: 45 right, 9 Known limits, 6 not sure, all Q4 (NorthWestern's "Development Agreement" slide rows of 18 May, 27 May and 6 November 2026). The 9 Known limits: CMS Energy's chart value 2 GW (28 April 2026); CenterPoint's 10-Q "approximately two gigawatts of its previously submitted studied load demand" (27 October 2026) and its release's "3.5 gigawatts already under construction" with no state (23 April 2026); WEC Energy Group's "Demand Update" 2.6 GW (1 April 2026), its Vantage copy with no state (2 March 2026), its footnote's "Oracle 1,300 MW" (6 November 2026) and its 2.2 GWs with no state; DTE's "additional 3-4 GW of new load" (30 April 2026); FirstEnergy's Ohio "42 large load studies >500MW in 2024 estimated at +30,000MW" (8 November 2024).
  - Right, read in full: Black Hills's "1.8 GW data center project in Wyoming" (5 August 2026); NextEra's copy of the merger deck's 11.1 GW (18 May 2026); Exelon's 1 GW of Illinois (30 October 2026); Oncor's "~10 GW with technical studies awaiting ERCOT validation" (6 August 2026); Avista's "500MW data center developer" with no state (12 June 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default: Fortis's reports of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025) and of ITC's "another 1,600 MW of new data center load" (6 May 2026). Right among the drops: Con Edison's "20 MW of fast-charging capacity" (7 May 2026), and PG&E's "Every 1 GW of new data center load could help customers save 1% or more" (23 April 2026), a sensitivity.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,496 reads.

## 05:43 UTC

- **C940-655, the digest prints the 50 Known limits settled by eye reads alone (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Until now the sheet printed only the Known limits settled by hand, each with its rule (81 rows). The 50 settled by the eye reads' agreement have no rule a basis words, so a first pass had no line for them: WEC Energy Group's Cloverleaf copies ("Initial announcement referenced 1 GW of load", four decks of 2025) were known only from memory of earlier reads.
  - A new section lists them by company, WEC Energy Group 18, CenterPoint 11, Oncor 5, DTE 4, NorthWestern 4, CMS Energy 3, FirstEnergy 2, NextEra 2 and Dominion 1: each figure as written, its filing date and the words around it in its sentence, taken from `runs/c925/extract/<slug>.jsonl` by the row's sentence hash and found by its number and unit (a first try that took the first match of the number alone landed on a slide's page number or "$24B" for six of them). Still no event id is printed.

## 05:42 UTC

- **C940-654, the digest prints under each rule the figures it covers (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Eye read 386's first pass stretched two rules past the figures they settle (C940-653): WEC Energy Group's footnote rule, which covers "500 MW (2026-04-01); 1,300 MW (2026-11-06); 1,300 MW (2026-12-04); 3,200 MW (2026-12-04)" and not the same footnote's 400 MW, and Oncor's slide rule, which covers "2.6 GW (2024-04-02); 25 GW (2024-08-06); 5 GW (2026-11-05)" and not the 2 April 2024 slide's 26 GW. Each rule of the kept side, Known limit, right or not sure, is now followed by a line of the figures its rows give, as written with their unit, and the filing date (42 lines; a not sure rule of more than 12 rows, NorthWestern's Q4, keeps its count alone). Still no event id is printed.
  - The first passes from eye read 387 read these lines: a figure of the same deck that is not on its rule's line is read for itself.

## 05:41 UTC

- **C940-653, eye read 386, drawn with `--fewest` (table138, seed 94386; `runs/c940/eye386/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (46 of companies with a listed limit) and the 3 dropped sentences of Central Hudson (Fortis) and PG&E in full.
  - Kept, first pass: 57 of 60 as settled. The three differences are the pass's, and two of them stretch a rule past the figures it names:
    - K12, WEC Energy Group's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth." (4 December 2026), its 400 MW, marked a Known limit, is settled right: the listed footnote rule is for Microsoft's and Oracle's figures, and the 400 MW is neither (first passes 19 right, 2 Known limits: eye175, eye386).
    - K39, Oncor's slide of 2 April 2024, "to increase demand ~4x to more ... than 26 GW by 2040", marked a Known limit, is settled right: the list names that deck's 24 GW of the Permian, not its 26 GW (first passes 19 right, 4 Known limits: eye169, eye203, eye280, eye386).
    - K13, FirstEnergy's "in active contract negotiations with ~4 GW" (27 October 2026), marked right, is a Known limit settled by hand, which the digest prints: "between two figures, the words up to the last comma go to the earlier one (FirstEnergy's ~4 GW, C940-280)"; the pass took it for the release's 4 GW in negotiations, a different row settled right (first passes 19 Known limits, 4 right: eye146, eye154, eye226, eye386).
  - A rule of the digest covers the figures it names; a figure of the same deck it does not name is read for itself.
  - After the full read: 46 right, 12 Known limits, 2 not sure, both Q4 (NorthWestern's "Development Agreement" slide row of 2 June 2026 and its 10-Q's "our remaining development agreements", 5 November 2026). The 12 Known limits, each a rule of the digest: WEC Energy Group's footnote "Oracle 1,300 MW" (4 December 2026), its Cloverleaf copy (4 April 2025) and its "Adding 500 MW of new customer demand" (2 March 2026); CenterPoint's cumulative chart "~8 GWs" (27 October 2026) and its "Interconnection requests now stand at 57GWs" with no state (29 September 2025); Oncor's base load read asked (27 GW, 6 August 2026) and its request chart of 3 March 2025; AES Indiana's 390 MW (5 May 2026); CMS Energy's pipeline chart value 5 GW (30 October 2025); the merger deck's "130+ GW data center opportunity" footnote (18 May 2026); NorthWestern's slide with no state (3 September 2025); FirstEnergy's ~4 GW.
  - Right, read in full: Dominion's own copy of "11.1 GW under Construction Letter of Authorization" and "10.4 GW under Electric Service Agreements" (18 May 2026); DTE's "~3 GW data center opportunities" (7 November 2025) and "5-6 GW of additional opportunities" (28 July 2026); Black Hills's "data center load pipeline to more than 3 GW" with no state (5 November 2025); PPL's Kentucky "approximately 14.7 GW through 2032" (6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default: Fortis's reports of ITC's phases "800 MW of new load" and "an additional 800 MW" (3 November 2026) and of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025). Right among the drops: PG&E's deck of 25 July 2024, "Incremental Load 1,000 MW", a model; ERCOT's upgrades "to enable approximately 4 gigawatts of new load" (7 May 2026), what transmission can carry.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,436 reads.

## 05:39 UTC

- **C940-652, eye read 385, drawn with `--fewest` (table138, seed 94385; `runs/c940/eye385/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (40 of companies with a listed limit) and the 5 dropped sentences of Central Hudson (Fortis), Con Edison and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 12 Known limits, 2 not sure, both Q4 (NorthWestern's 10-Q "these development agreements", 30 April 2026, and its "Development Agreement" slide row of 9 September 2026). The 12 Known limits, each a rule of the digest: PPL's "2,000 megawatts" (28 February 2025); NextEra's copy of the merger deck's "8 GW of large load at FPL" with no state (18 May 2026); NorthWestern's slide with no state (3 September 2025); DTE's "additional 3-4 GW of new load" in a deck of 2026 (28 September 2026); Oncor's base load read asked (27 GW, twice, 6 August 2026; 24 GW, 5 November 2026); WEC Energy Group's Vantage copy with no state (1 June 2026), its Cloverleaf copy (3 March 2025) and its footnote "Includes Microsoft/SE WI 3,200 MW" (6 November 2026); CenterPoint's "Interconnection requests of nearly 60GWs" with no state (23 October 2025) and its slide's "Eligible as Studied Load(3) ~2 GWs" (27 October 2026).
  - Right, read in full: DTE's "Multiple other co-locator opportunities for an additional 3-4 GW of new load" (5 December 2025), by C940-316; NextEra's copy of "Dominion VA includes 10.4 GW under Electric Service Agreements" (18 May 2026); Oncor's request tables of 5 November 2025 and 26 February 2026 by category; FirstEnergy's "Up to 5.6 GW" (1 June 2026); Con Edison's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits: Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default, and PG&E's deck of 24 April 2025 (listed). Right among the drops: PG&E's deck of 31 July 2025, "10 GW data center pipeline", whose figure chain 900's table gives; Con Edison's Idlewild project, load that "will exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,376 reads.

## 05:38 UTC

- **C940-651, eye read 384, drawn with `--fewest` (table138, seed 94384; `runs/c940/eye384/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (46 of companies with a listed limit) and the one dropped sentence of PSEG in full.
  - Kept, first pass: 59 of 60 as settled. The difference is the pass's: K54, CenterPoint Houston Electric's 10-Q of 27 October 2026, "10 gigawatts of its previously submitted base load demand", marked right, is a Known limit settled by hand (ERCOT's Batch Zero classes are read by the words nearest each figure, base load read asked), a rule the digest prints under CenterPoint with this very figure named; the pass read the rule for the slide's "Eligible as Base Load(2) ~10GWs" and not for the 10-Q's words (first passes 19 Known limits, 3 right: eye160, eye183, eye384).
  - After the full read: 47 right, 12 Known limits, 1 not sure (Q5, NextEra's "totaling approximately 16.5 GW", 21 October 2026). The 12 Known limits, each a rule of the digest: CMS Energy's "~100 MW b signed in 2025" (28 April 2026) and "100 MW signed YTD" (30 October 2025); NorthWestern's slides with no state (5 June 2025, twice, and 3 September 2025); CenterPoint's "~13GWs" of cumulative energization (28 July 2026) and its 10-Q's 10 GW of base load; WEC Energy Group's "Adding 500 MW of new customer demand" (1 April 2026) and its "Demand Update" 2.6 GW (6 February 2026); CMS Energy's pipeline chart value 5 GW (28 July 2026); AES Indiana's 390 MW (4 August 2026); Oncor's slide of 6 August 2024, "growing 15 GW 25 GW".
  - Right, read in full: Wisconsin Electric's and WEC Energy Group's Port Washington copies with WI ("forecasted to add 1.3 GWs of demand", 7 May, 4 August and 30 October 2026); FirstEnergy's Pennsylvania "9 large load studies >500MW in 2024 estimated at +8,800MW" and Ohio "+1,100MW under agreement" (8 November 2024); Oncor's "5.2 gigawatts of medium load forecast data" (7 May 2026), settled right by hand; DTE's "~3 GW data center opportunities" (7 November 2025).
  - Dropped, read blind: 60 of 60 as settled, all 60 right; among them PSEG's capacity auction lines of 6 November 2026 ("3,500 MW*" cleared) and PPL's "If all 13 GW come online, PPL estimates a 6 GW generation shortfall" (17 July 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,316 reads.

## 05:37 UTC

- **C940-650, eye read 383, drawn with `--fewest` (table138, seed 94383; `runs/c940/eye383/`), both sides read blind (`close.out`): no change.** The first eye read after C940-649: the digest's three parts were read, then all 60 kept rows in full (42 of companies with a listed limit) and the 6 dropped sentences of Central Hudson (Fortis), PSEG and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 6 Known limits, 5 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 27 May, 2 June, 9 September and 6 November 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement (10 November 2025). The 6 Known limits, each a rule of the digest: FirstEnergy's Maryland "22 large load studies >500MW in 2024 estimated at +17,500MW" (8 November 2024), data centers from the next bullet; CenterPoint's category mix with TX (3 GW, 28 July 2026) and its "~5GW Firmly Committed(2)" with no state (19 February 2026); WEC Energy Group's Port Washington copy with no state (2 September 2025); NorthWestern's slide with no state (3 September 2025); Oncor's "Utility: 73 Requests totaling 3 GW" (3 March 2025).
  - Right, read in full: WEC Energy Group's Port Washington slide with WI (6 November 2026); CMS Energy's "~9 GW Pipeline" (28 July 2026) and "Switch ~230 MW contracted" (6 February 2025); Oncor's chart "21 GW 10 GW Studied Load Energized", 10 GW energized and 21 GW studied (5 November 2026); CenterPoint's "12.2 gigawatts of firmly committed industrial load at Houston Electric" with TX (23 April 2026); FirstEnergy's "expect 1.5 GW to be contracted in the next two weeks" (28 July 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right. Among them: Fortis's report of TEP's agreement "requiring potential power demand of approximately 300 MW" (1 August 2025), by Q7's exception; PG&E's "every one GW of new data center load could help customers save 1% or more" (23 July 2026), a sensitivity; FirstEnergy's "Over 100 large load studies since January 2024; representing 80+ GW" (23 April 2025), whose figure chain 900's reader takes.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,256 reads.

## 05:36 UTC

- **C940-649, the digest ends with the rules of kept rows settled right or not sure by hand (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Eye read 382's first pass marked the merger slide's 132 GW a Known limit, a row settled right by hand (C940-648). The sheet now also prints, by verdict and company, the first clause of each basis settled by hand as right (9 rows) or not sure (45), with no row named: right, DTE 4 (its "3-4 GW" reading its own "opportunities", C940-316, and "a range keeps its upper figure and says so", DTE's 5-6 GW), Dominion 2 ("the merger slide's 132 GW and 21 GW read another body's, asked, since mend 116"), CenterPoint, Oncor and WEC Energy Group one each; not sure, NorthWestern 41 (Q4), AES 3 (Q6) and NextEra 1 (Q5).
  - The first patch of this change, typed into a shell heredoc, failed and emptied the script; it was restored from its committed copy (C940-647) before the change was made with the editor, and the output above is the restored script's.

## 05:35 UTC

- **C940-648, eye read 382, drawn with `--fewest` (table138, seed 94382; `runs/c940/eye382/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (43 of companies with a listed limit) and the 7 dropped sentences of Central Hudson (Fortis), Con Edison, PSEG and PG&E in full.
  - Kept, first pass: 59 of 60 as settled. The difference is the pass's, the other way from most: K24, the merger slide's "Large Load Pipeline GW ... 132 GW" (18 May 2026), marked a Known limit for the slide's template text that runs through it, is settled right by hand (C940-299: read another body's, asked, since mend 116; the list holds no Known limit for the template text; first passes 17 right, 3 Known limits: eye128, eye255, eye382). The digest lists only the rules of Known limits; C940-649 adds the rules of rows settled right or not sure by hand.
  - After the full read: 46 right, 11 Known limits, 3 not sure: Q4 2 (NorthWestern's 10-Q "these development agreements", 30 April 2026, and its "Development Agreement" slide row of 2 June 2026) and Q6 1 (AES's 10-K "310 MW of retail supply to support data centers throughout Ohio", 11 March 2025). The 11 Known limits, each a rule of the digest: WEC Energy Group's Vantage copies (7 November 2025 and 6 February 2026), its Port Washington copy (25 June 2025), its I-94 copies (2.1 GW, 7 November 2025; 2.6 GW, 11 May 2026) and its Cloverleaf copy (7 February 2025), each with no state, and its footnote "Includes Microsoft/SE WI 3,200 MW" (4 December 2026); the merger deck's Dominion VA 51 GW with no state (18 May 2026); Black Hills's "High-Quality Data Center Pipeline of 3 GW+" with WY (4 February 2026; a footnote mark left out); Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026); CenterPoint's "7.5GWs" with no state (19 February 2026).
  - Right, read in full: Black Hills's "large-load demand pipeline of more than 3 GW in Wyoming" (5 August 2026); FirstEnergy's "Contracted data center demand nearly doubled at ~8 GW" and its "WV Pipeline demand increased ~6x to ~6 GW" (27 October 2026); PG&E's "Evaluating 10+ GWs of pre-application interest" (23 April 2026) and "Large load beyond initial 1.8 GWs" (22 October 2026); Oncor's "122 gigawatts of large load forecast data" (7 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 Known limits: PSE&G's slides of 5 August 2025 with their "9,400 megawatts" (listed), and Fortis's reports of TEP's "full build at the initial site for a total of 600 MW" and "500 MW to 700 MW at a second site" (1 August 2025) and of ITC's substation "completed to support 300 megawatts" (6 May 2026), by Q7's default. Right among the drops: Fortis's report of TEP's Energy Supply Agreement "for approximately 300 megawatts" (12 February 2026), by Q7's exception; PG&E's deck of 25 July 2024, "Incremental Load 1,000 MW" in its "Beneficial Load Modeling Guidelines", a model.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,196 reads.

## 05:33 UTC

- **C940-647, the listed-kinds digest mended to read every hand-settled basis (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Eye read 381's first pass missed FirstEnergy's 14,365 MW (C940-646), whose basis begins "listed since C940-297:", a form the digest's match ("listed:" or "listed (...):") left out. Four other hand-settled Known limits were left out the same way: the blind second read of eye read 100 (C940-301), whose basis names its rule after its first colon without the word "listed" ("WEC's Microsoft 500 MW, DTE's 3-4 GW, WEC Energy Group's Port Washington copy with no state, CenterPoint's deck naming no state").
  - The digest now takes the rule from any basis settled by hand, after "listed" in any of its forms or after the first colon: 81 of 81 hand-settled Known limits on the kept side (76 before), and 12 of 12 on the dropped side, as before. The new lines: FirstEnergy, "a figure after a legend of two stage labels is not stated (FirstEnergy's 14,365 MW, C940-72; the deck's bars say pipeline)"; WEC Energy Group 2, CenterPoint 1 and DTE 1, the rule of eye read 100. The 50 Known limits settled by eye reads alone are still only counted.

## 05:32 UTC

- **C940-646, eye read 381, drawn with `--fewest` (table138, seed 94381; `runs/c940/eye381/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (46 of companies with a listed limit; three DTE rows the print cut short read from the extract) and the 4 dropped sentences of PSEG and PG&E in full.
  - Kept, first pass: 59 of 60 as settled. The difference is the pass's: K32, FirstEnergy's chart "Pipeline Contracted 5,650 14,365 MW" (30 July 2025), marked right, is a Known limit listed since C940-297 ("a figure after a legend of two stage labels is not stated"; first passes 18 Known limits, 3 right: eye132, eye167, eye381). Its basis begins "listed since C940-297:", a form the digest of C940-640 did not match, so the rule was not on the sheet; C940-647 mends the digest.
  - After the full read: 42 right, 15 Known limits, 3 not sure: Q4 2 (NorthWestern's "Development Agreement" slide row of 9 September 2026 and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (AES's "A 310 MW retail supply agreement to support data centers throughout Ohio", 1 August 2024). Besides K32, the Known limits are each a rule of the digest: WEC Energy Group's I-94 copy with no state (1 June 2026), its Vantage copies with no state (5 December 2025 and 11 May 2026), its Port Washington copies with no state (4 August and 5 December 2025) and its "Adding 500 MW of new customer demand" (6 February 2026); CenterPoint's cumulative energization chart (~11GWs, 27 October 2026), its "Firmly Committed Large Industrial Load(2) ~12.2GWs ~7.5GWs" (two rows) and "more than 12 gigawatts of firmly committed industrial load" with no state (23 April 2026) and its "10 gigawatts of new load by the end of 2029" (19 February 2026); DTE's ~4 GW "discussions" (15 May and 5 November 2026); FirstEnergy's "~95GWs in" large load studies (30 July 2025).
  - Right, read in full: DTE's "6 GW pipeline provides additional capital" (17 February 2026); CenterPoint's "12 GWs of Batch Zero demand" with TX (27 October 2026) and its 10-Q "originally submitted approximately 14 gigawatts" (27 October 2026); Oncor's "over 40 gigawatts of potential load" (6 August 2024); FirstEnergy's "2024 Data Center Peak load 70MW+" on its slide naming WV and MD (8 November 2024); AEP's "The initial 800 MWs of load" in Piketon read asked (28 October 2026), by Samuel's ruling.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, PSE&G's slides of 5 August 2025, whose two columns run together so that "9,400 megawatts" is dropped there (listed). Right among the drops: PG&E's deck of 31 July 2025, "1 GW = 1%-2% Electric Bill Reduction", a sensitivity; Oncor's transmission projects "supporting approximately 16 GW of new electric demand" (6 August 2026), what transmission can carry.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,136 reads.

## 05:23 UTC

- **C940-645, the quote probe over C940-631 to C940-644 (`runs/c940/probe_ids/review_quotes.py --first 631 --last 644`, `runs/c940/probe_ids/review_quotes_631_644.out`): nothing to mend.**
  - 177 quotes, 171 found in the extract. Of the other 6, three are CMS Energy's chart words with a footnote mark left out by the page-head rule: "~100 MW signed in 2025" (C940-631 and C940-637; the extract's "~100 MWb signed in 2025" and "~100 MW b signed in 2025") and "~110 MW signed YTD" (C940-633; the extract's "~110 MW b signed YTD"). The other three quote settled bases, not documents: "a place named only by its city, or a slide naming no state, gives no state" and "a chart's values with no label in the text are read by the words nearest them" (C940-640; 17 and 10 bases in `settled_verdicts.csv`) and "listed, and Q7's default" (C940-643; 9 bases in `settled_dropped.csv`).

## 05:23 UTC

- **C940-644, eye read 380, drawn with `--fewest` (table138, seed 94380; `runs/c940/eye380/`), both sides read blind (`close.out`): no change.** The first eye read after C940-643: the digest's two sides were read, then all 60 kept rows in full (41 of companies with a listed limit) and the 8 dropped sentences of Central Hudson (Fortis), Con Edison, PSEG and PG&E in full.
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 9 Known limits, 7 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 18 and 27 May and 2 June 2026, its slide's "Letter of Intent + Development Agreement" read under agreement (9 December 2025 and two of 12 February 2026), and its 10-Q's "these development agreements" (30 July 2026). The 9 Known limits: Oncor's 24 GW in the Permian Basin (6 August 2024), its request chart's 8 GW (3 March 2025) and its Batch Zero 14 GW read "Eligible" (5 November 2026); Black Hills's 2022 option "to expand service to up to 75 megawatts" (3 August 2022); WEC Energy Group's I-94 copies with no state, 2.6 GW (4 September 2026) and 2.1 GW (5 December 2025); CMS Energy's "450 MW Online" on its new-load chart (28 April 2026); NorthWestern's slide with no state (3 September 2025); CenterPoint's category mix with TX (4 GW, 28 July 2026).
  - Right, read in full: Oncor's "LC&I interconnection queue of customer requests ... exceeded 137 gigawatts" with TX (25 February 2025), its "~9 GW with technical studies validated by ERCOT" (6 August 2026) and its "21 GW as studied load" (5 November 2026); Exelon's "IL: Tract plans for 1GW Data Center" (30 July 2026), a plan with no stage; PPL's "approximately 4 GW of additional peak demand through 2032" (6 November 2026); FirstEnergy's Pennsylvania "2024 Data Center Peak load 160MW+" (8 November 2024); Black Hills's "Includes 600 MW of data center pipeline" with no state (4 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 55 right and 5 Known limits, each on the digest's dropped side: Fortis's reports of ITC's substation "completed to support 300 megawatts" (6 May 2026) and "up to 1,600 MW" (7 May 2025) and of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default; Con Edison's "Etihad Park Major League Soccer stadium and Metropolitan Park entertainment complex in Queens, growing from 6 to 50 MW" (5 November 2026); PG&E's deck of 24 April 2025 ("Final Engineering: Load Ramp As of March 2025 1.4 GW"). Right among the drops: Con Edison's "20 MW of fast-charging capacity" (7 May 2026) alone; PSEG's "PJM Capacity Auction Results" (8 November 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,076 reads.

## 05:21 UTC

- **C940-643, the listed-kinds digest extended to the dropped side (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): no verdict changed.**
  - Eye read 379's blind read marked PG&E's deck of 24 April 2025 right from its head (C940-642); the digest of C940-640 read only `settled_verdicts.csv`, so a blind read of the dropped side had no rule sheet. It now also prints, by company, each distinct reason after "listed" among the dropped sentences settled as Known limits in `settled_dropped.csv` (a basis worded "listed, and Q7's default" included), again with no row named.
  - The dropped side has 12 such sentences, all listed: Fortis's reports of sister companies that file their own reports, 9 (Q7's default); Con Edison's list of commercial customers with Etihad Park's 6 to 50 MW, PG&E's deck of 24 April 2025 and PSE&G's slides of 5 August 2025, one each. The kept side's lines are unchanged (76 listed Known limits).
  - From eye read 380 a blind read takes every dropped sentence of a company the digest names (cenhud, coned, pge, pseg) in full, as the kept side's rows are taken.

## 05:21 UTC

- **C940-642, eye read 379, drawn with `--fewest` (table138, seed 94379; `runs/c940/eye379/`), both sides read blind (`close.out`): no change.** The digest was read, then all 60 kept rows in full (44 of companies with a listed limit).
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 10 Known limits, 3 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 18 and 27 May 2026, and its 10-Q's "remaining development agreements" (5 November 2026). The 10 Known limits, each a rule of the digest: NorthWestern's slide with no state (3 September 2025); CenterPoint's "8GWs of data center load" with no state (23 April 2026) and its category mix ~10GWs with TX (28 July 2026); WEC Energy Group's Port Washington copies with no state (6 February and 11 May 2026); Oncor's "approximately 24 GW of large load has been classified as base load" read asked (5 November 2026); Black Hills's "Our pipeline exceeds 3 GW" with WY from the tariff (4 February 2026); CMS Energy's "Corning Inc. ~660 MW" (28 April 2026) and its "New & Expanding Load YTD 2022 ~200 MW" (27 October 2022); AES Indiana's generation "sufficient to provide 390 MW of new load" (3 November 2026).
  - Right, read in full: CenterPoint's "2030E load growth totals 14 GWs" with TX (27 October 2026) and its 10-Q "approximately 14 gigawatts of its potential large-load customers are eligible" (28 July 2026); Oncor's "potential incremental load of 45 GW" (5 November 2026); FirstEnergy's Maryland "Projected data center growth through 2033 of +3,000MW" (8 November 2024); Black Hills's "data center pipeline of more than 3 GW includes 600 MW" with no state (6 May 2026).
  - Dropped, read blind: 59 of 60 as settled, all 60 written right. The one difference is the blind read's: PG&E's deck of 24 April 2025, "Final Engineering: Load Ramp As of March 2025 1.4 GW", a settled Known limit (listed, C940-222: a deck outside chain 900's table whose March 2025 figures stand from the July 2025 deck's earlier column), read from its head and not in full (blind reads of the sentence: 16 Known limits, 4 right: eye183, eye241, eye264, eye379). The digest of C940-640 covers kept rows only; C940-643 extends it to the dropped side. Right among the drops: Fortis's report of TEP's Energy Supply Agreement "for approximately 300 megawatts" (12 February 2026), by Q7's exception; NorthWestern's release on Quantica's "proposed 500 megawatt project in Montana" (31 July 2025), chain 900's reader's.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 21,016 reads.

## 05:19 UTC

- **C940-641, eye read 378, drawn with `--fewest` (table138, seed 94378; `runs/c940/eye378/`), both sides read blind (`close.out`): no change.** The first eye read after C940-640: the digest was read, then all 60 kept rows with their kind, stage and state (44 of them of companies with a listed limit).
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 8 Known limits, 8 not sure: Q4 7 (NorthWestern's "Development Agreement" slide rows of 18 May (two), 2 June (two) and 9 September 2026 (two), and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (AES's "310 MW of retail supply to support data centers throughout Ohio", 28 February 2025). The 8 Known limits, each a rule of the digest: WEC Energy Group's "Demand Update" 2.6 GW (2 March 2026), its Cloverleaf, I-94 and Port Washington copies with no state (16 May 2025, 3 August and 2 March 2026); CMS Energy's pipeline chart "(In Plan) 900 MW" (30 October 2025); the merger deck's "15 GW of large load hubs by 2035" with VA and, in Dominion's copy, its "130+ GW large load" (18 May 2026); CenterPoint's category mix "Incremental Demand(4) ~5 GWs" with no state (27 October 2026).
  - Right, read in full: the merger deck's Dominion copy of "includes 8 GW of large load at FPL through 2032" with FL and its "29.5 GW under Substation Engineering Letter of Authorization" (18 May 2026); CenterPoint's footnote "~14 GWs of new large load requests expected to be eligible for base load or studied load" (28 July 2026); CMS Energy's "Large Data Center Expansion ~230 MW contracted" (31 October 2024), a list of projects, not its charts; FirstEnergy's 10-K "up to 16,985 MWs through 2035" (18 February 2026); DTE's "Multiple other co-locator opportunities for an additional 3-4 GW" (7 November 2025); Black Hills's "data center pipeline of more than 3 GW" with no state (6 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (7 May 2025), by Q7's default. Right among the drops: the merger deck's Dominion copy of its footnote "Includes 8 GW at FPL less 1.9 GW from TYSP through 2032" (18 May 2026), figures the filing subtracts; Con Edison's load forecast that "will exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin over a capability.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,956 reads.

## 05:18 UTC

- **C940-640, a digest of the listed kinds of Known limit, by company (`runs/c940/probe_ids/listed_kinds_digest.py`, `runs/c940/probe_ids/listed_kinds_digest.out`): a rule sheet for the first pass, no verdict changed.**
  - Of the 131 settled Known limits, 76 were settled by hand as a listed kind, 50 by eye reads alone and 5 by hand for another reason. The script prints each distinct reason that follows "listed" in a basis, by company, with the number of rows it settles, and no event id: WEC Energy Group 19 (11 of them "a place named only by its city, or a slide naming no state, gives no state"), CenterPoint 12, CMS Energy 12 (10 of them "a chart's values with no label in the text are read by the words nearest them"), Oncor 11, NorthWestern 6, AES 4, Black Hills 4, FirstEnergy 3, and Alliant, Dominion, Evergy, NextEra and PPL one each.
  - It refines C940-639's step: before a first pass, the digest is read, not the review grepped for each drawn row's figure, so the pass reads the rules and still looks up no drawn row's verdict. The 50 Known limits settled by eye reads alone carry no worded reason; the pass meets them only through the method's own lists, as before.

## 05:16 UTC

- **C940-639, eye read 377, drawn with `--fewest` (table138, seed 94377; `runs/c940/eye377/`), both sides read blind (`close.out`): no change.** The 42 kept rows of companies with a listed limit were read in full first.
  - Kept, first pass: 54 of 60 as settled, the worst first pass since C940-631's rule. All six differences are the pass's own, and none puts a settled verdict in doubt:
    - five settled Known limits marked right: PPL's "anticipated economic load growth increases by 2,000 megawatts" (28 February 2025), whose company is named only before the sentence (listed; first passes 18 Known limits, 2 right: eye207, eye377); FirstEnergy's "Pipeline demand at 19 GW; in active contract negotiations with ~4 GW" (27 October 2026), the 19 GW read with the ~4 GW's stage (listed, C940-280; 20 Known limits, 4 right: eye150, eye163, eye188, eye377); CMS Energy's "Corning Inc. ~450 MW a Online" (30 October 2025; 22 Known limits, 1 right: eye377) and "450 MW Online" (27 October 2026; 21 Known limits, 2 right: eye112, eye377), on its new-load chart (listed); DTE's ~4 GW "discussions" (23 March 2026; 23 Known limits, 1 right: eye377), the same row eye read 374 marked rightly;
    - one settled right row marked a Known limit: the merger deck's NextEra copy of "11.1 GW under Construction Letter of Authorization" in Dominion VA (18 May 2026; 16 right, 1 Known limit: eye377).
  - The CMS Energy rows were marked from memory of the review's lists, and the memory was wrong: C940-631's rule asks for the sentence read in full, but a row of a listed chart is settled by the list, not the sentence. From eye read 378 each listed company's row is checked against the review's listed kinds (grep the review for the figure) before it is marked right.
  - After the full read: 46 right, 11 Known limits, 3 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 27 May and 6 November 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement (10 November 2025). Besides the five above, the Known limits are CenterPoint's "more than 12 gigawatts of firmly committed industrial load" (23 April 2026), Houston's with no state, and its category mix ~10GWs with no state (27 October 2026); the merger deck's "15 GW of large load hubs by 2035" with VA (18 May 2026); Oncor's Batch Zero 19 GW read "Eligible" (5 November 2026); WEC Energy Group's Port Washington "Site potential up to 3.5 GW over time" with no state (7 November 2025 and 1 June 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's "another 1,600 MW of new data center load" (6 May 2026) and of its two phases of "800 MW of new load" (3 November 2026). Right among the drops: AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024), new power sales; PSEG's "Capacity uprate potential at Salem of nearly 200 MW" (4 August 2026), generation.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,896 reads.

## 05:11 UTC

- **C940-638, eye read 376, drawn with `--fewest` (table138, seed 94376; `runs/c940/eye376/`), both sides read blind (`close.out`): no change.** The 49 kept rows of companies with a listed limit were read in full first.
  - Kept, first pass: 58 of 60 as settled. Both others are FirstEnergy rows the pass marked right, each a settled Known limit that the sentence was read for but the row's kind was not: K33, "Since January 2024, received over ~95GWs in" large load studies (30 July 2025), data centers from the next item on the slide (listed, C940-318; first passes 20 Known limits, 3 right: eye110, eye197, eye376); K41, Ohio's "42 large load studies >500MW in 2024 estimated at +30,000MW" (8 November 2024), data centers from "2024 Data Center Peak load 160MW+" before it (first passes 18 Known limits, 1 not sure, 4 right: eye151, eye188, eye249, eye376). The same slide's Pennsylvania "+8,800MW", whose kind is large load, is right (eye374).
  - After the full read: 45 right, 12 Known limits, 3 not sure, all Q4: NorthWestern's 10-Q "remaining development agreements" (5 November 2026) and "these development agreements" (30 April 2026), and its "Development Agreement" slide row of 9 September 2026. The other 10 Known limits are each listed: WEC Energy Group's Port Washington "Site potential up to 3.5 GW over time" with no state (7 November 2025 and 6 February 2026), its Vantage copies with no state (5 December 2025, 6 February and 11 May 2026) and its I-94 2.6 GW with no state (3 August 2026); CenterPoint's 10-Q "approximately two gigawatts of its previously submitted studied load demand" read asked and its category mix ~10GWs with no state (27 October 2026); CMS Energy's pipeline chart 5 GW (28 July 2026); Oncor's 24 GW in the Permian Basin (6 August 2024).
  - Right, read in full: the merger release's "more than 130 GW of large-load opportunities in its pipeline" (18 May 2026); CenterPoint's release, "approximately 14 gigawatts are expected to be eligible as base load or studied load" (28 July 2026); Oncor's "137 GWs of potential load" with TX (3 March 2025) and its 5.2 gigawatts of medium load forecast data (7 May 2026, mend 52); FirstEnergy's "Up to 5.6 GW" (1 June 2026); DTE's "Additional Pipeline 5-6 GW (upside to plan)" (28 September 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of TEP's "500 MW to 700 MW at a second site" (1 August 2025) and of ITC's substation "completed to support 300 megawatts" (6 May 2026). Right among the drops: Fortis's report of TEP's ~300 MW (1 August 2025), by Q7's exception; CenterPoint's "connecting 10 gigawatts of new industrial load" (23 April 2026), a sensitivity.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,836 reads.

## 05:08 UTC

- **C940-637, eye read 375, drawn with `--fewest` (table138, seed 94375; `runs/c940/eye375/`), both sides read blind (`close.out`): no change.** The 37 kept rows of companies with a listed limit were read in full first.
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 11 Known limits, 5 not sure: Q4 4 (NorthWestern's "Development Agreement" slide rows of 18 May, 2 June and 9 September 2026, and its 10-Q's "these development agreements", 30 April 2026) and Q6 1 (AES's 10-K "310 MW of retail supply to support data centers throughout Ohio", 11 March 2025). The 11 Known limits are each listed: NorthWestern's slide with no state of 3 September 2025 (two rows); WEC Energy Group's "2.6 GW of Demand Forecasted through 2030" along I-94 with no state (11 May and 4 September 2026); CMS Energy's pipeline chart (2 GW and 5 GW, 30 October 2025) and its "~100 MW signed in 2025" in its deck of 27 October 2026; CenterPoint's cumulative energization chart with no state (8 GW, 27 October 2026) and its "Interconnection requests now stand at 57GWs" (29 September 2025); the merger deck's "includes 8 GW of large load at FPL" in its NextEra copy, with the state blank (18 May 2026); Oncor's "Facilities in queue range in ... size from 300 MW to 2.6 GW" (2 April 2024).
  - Right, read in full: Oncor's "Utility: 90 requests totaling 3 GW" (26 February 2026) and the same deck's 5 GW and 6 GW table rows and its "At least 38 GW of large load"; WEC Energy Group's 10-Q "up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor through 2031" (30 October 2026); NorthWestern's slide rows under "Letter of Intent" (10 November and 9 December 2025, 12 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "transmission upgrades to serve up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (7 May 2025), by Q7's default. Right among the drops: Fortis's report of TEP's ~300 MW (1 August 2025), by Q7's exception; NorthWestern's "Signed third letter of intent with Quantica for a 500+ megawatt data center" (12 February 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,776 reads.

## 05:07 UTC

- **C940-636, the first-pass probe run again, to eye read 374 (`runs/c940/probe_ids/firstpass_misses.py`, `runs/c940/probe_ids/firstpass_misses138g.out`): no settled verdict to change.**
  - 263 eye reads with a first pass (eye107 to eye374), 15,751 row reads: 15,508 as settled (98.5%), 243 differing; against the verdicts as they stood at each read, 232 of 15,750 differing (98.5% as settled then). By settled verdict: Known limits 176 of 2,771 row reads differing (6.4%), not sure 6 of 979 (0.6%), right 61 of 12,001 (0.5%).
  - The 24 reads since the last run (eye351 to eye374, C940-609) add 1,440 row reads and 8 differences, each a settled Known limit that a first pass marked right: CenterPoint's 10-Q ~2 GW of studied load and NorthWestern's slide of 5 June 2025 (eye351, C940-610); Oncor's Oil + Gas 5 GW (eye356, C940-615); CMS Energy's two "100 MW signed YTD" (eye364, C940-624); DTE's ~4 GW "discussions" (eye369, C940-629); Alliant Energy's QTS Madison 900 MW and Sempra's 137 GW (eye370, C940-631); Oncor's request chart's 3 GW (eye372, C940-633). None differed in a settled right or not sure row.
  - Rows read differently at least twice: 57 (56 at the last run); the new one is CenterPoint's 10-Q ~2 GW of studied load (`c925:19ce3c03e20c36fb`), now 2 of 19 reads. Rows read differently at least once: 126 of 751 (125).
  - Since C940-631's rule (every kept row of a listed company read in full before it is marked right), four reads (eye371 to eye374) have one difference, eye372's K30, a hand-settled row whose basis the row's own words do not show (C940-633).

## 05:06 UTC

- **C940-635, eye read 374, drawn with `--fewest` (table138, seed 94374; `runs/c940/eye374/`), both sides read blind (`close.out`): no change.** The 46 kept rows of companies with a listed limit were read in full first.
  - Kept, first pass: 60 of 60 as settled. After the full read: 43 right, 14 Known limits, 3 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 6 November and 18 May 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement (9 December 2025). The 14 Known limits are each listed: the merger deck's footnote "the 130+ GW data center opportunity" (18 May 2026); CenterPoint's category mix with TX (4 GW, 28 July 2026), its "~5GW Firmly Committed(2)" with no state and its "10 gigawatts of new load by the end of 2029" (19 February 2026), and its "8GWs of data center load" with no state (23 April 2026); CMS Energy's "Corning Inc. ~660 MW" (28 April 2026); DTE's ~4 GW "discussions" (23 March 2026); Oncor's "approximately 24 GW of large load has been classified as base load" read asked and its Oil + Gas 5 GW "Potential" (5 November 2026), and its request chart's 4 GW (3 March 2025); NorthWestern's slide with no state of 3 September 2025; WEC Energy Group's Cloverleaf and Vantage copies with no state (7 February and 7 November 2025) and its footnote "Includes Microsoft/SE WI 3,200 MW" (4 December 2026).
  - Right, read in full: FirstEnergy's Ohio slide "Projected data center growth through 2033 of +4,000MW" (8 November 2024), its West Virginia "demand up 137% to 4.3 GW" (28 July 2026) and "Advancing discussions with 3 GW of potential load" (27 October 2026); DTE's deck of 30 October 2025, "Potential upside to plan with over 6 GW of opportunities"; Oncor's "17 GW Studied Load" (6 August 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them CenterPoint's "current interconnection queue is up ~6GWs" (24 July 2025), a change from an earlier figure.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,716 reads.

## 05:05 UTC

- **C940-634, eye read 373, drawn with `--fewest` (table138, seed 94373; `runs/c940/eye373/`), both sides read blind (`close.out`): no change.** The 41 kept rows of companies with a listed limit (Evergy now among them, C940-622) were read in full first.
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 10 Known limits, 2 not sure, both Q4: NorthWestern's "Development Agreement" slide rows of 18 and 27 May 2026 (Sabey's 75 MW). The 10 Known limits are each listed: CenterPoint's "7.5GWs" with no state (19 February 2026); Oncor's "approximately 27 GW of base load" read asked (6 August 2026); WEC Energy Group's "Demand Update" 2.6 GW (6 February 2026) and its Port Washington "Site potential up to 3.5 GW over time" with no state (11 May 2026); CMS Energy's pipeline chart 2 GW (28 July 2026) and its "450 MW Online" (30 October 2025 and 27 October 2026); AES Indiana's "390 MW of new load by the end of 2029" (3 November 2026); Black Hills's option "to expand service to up to 75 megawatts" (3 August 2022); DTE's ~4 GW "discussions" (15 May 2026).
  - Right, read in full: the merger deck's footnote "includes 8 GW of large load at FPL through 2032" in its Dominion copy, with FL (18 May 2026); Dominion's "over 8,500MW (not shown) of requests for detailed engineering" (1 March 2024); FirstEnergy's WV slide row of 6 GW (27 October 2026); NorthWestern's slide row "Load: 175MW growing to 500MW+ by 2030" under "Letter of Intent" (12 February 2026); DTE's "an additional 3-4 GW of new load" read under "opportunities" (5 December 2025, C940-316).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them, by Q7's exception, Fortis's reports of TEP's ~300 MW (1 August 2025 and 6 May 2026), and AES's 10-K/A row "(ESA/CSA) MW" (30 April 2026), as eye read 355 settled it.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,656 reads.

## 05:04 UTC

- **C940-633, eye read 372, drawn with `--fewest` (table138, seed 94372; `runs/c940/eye372/`), both sides read blind (`close.out`): no change; one first-pass slip.** The 47 kept rows of companies with a listed limit were read in full first (C940-631's rule).
  - Kept, first pass: 59 of 60 as settled. The one difference is K30 (`c925:410807efaf450ba5`), Oncor's 3 GW in Sempra's deck of 3 March 2025. Read in full, the row quotes the footnote "Government: 4 requests totaling to 14MW; Utility: 73 Requests totaling 3 GW", whose label is beside its value, and the first pass marked it right. The row is the listed Known limit of the deck's request chart, settled by hand: the repeat rule joined the chart's 3 GW, whose label is set apart from it, to the footnote's 3 GW as one row (C940-538, C940-151). It is a first-pass slip, and the settled Known limit stands. Its first passes so far: 15 Known limits (from eye read 160 to 358) and 7 right (eye reads 157, 164, 175, 189, 250, 286 and 372), the most divided of this period's slips; its basis is the hand settlement, which a reader of the row alone does not see.
  - After the full read: 46 right, 8 Known limits, 6 not sure: Q4 5 (NorthWestern's "Development Agreement" slide rows of 27 May, 2 June, two, and 6 November 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (the 10-Q copy of AES's "A 310 MW retail supply agreement to support data centers throughout Ohio", 1 August 2024). The other 7 Known limits are each listed: the same request chart's 8 GW (3 March 2025); CMS Energy's pipeline chart 5 GW (28 April 2026); Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026); WEC Energy Group's Cloverleaf 1,000 MW with no state (16 May and 3 March 2025); the merger deck's "130+ GW large load" template text (18 May 2026); CenterPoint's 10-Q "10 gigawatts of its previously submitted base load demand" read asked (27 October 2026).
  - Right, read in full: Black Hills's "additional load requests of 2.5 GW+" (5 November 2025); Oncor's Oil + Gas 4 GW in the table of 26 February 2026 and its 6 GW row on the slide "Diversified Energy Demand Across Texas" (5 November 2026); AES's "in advanced negotiations for up to another 3 GW over the next 12 months" (1 August 2024); CMS Energy's "~110 MW signed YTD" (28 April 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them, by Q7's exception, Fortis's report of the ACC's approval of "an Energy Supply Agreement for approximately 300 megawatts" in TEP's territory (12 February 2026), and Black Hills's repeats of its 600 MW and 3 GW (4 February 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,596 reads.

## 05:02 UTC

- **C940-632, eye read 371, drawn with `--fewest` (table138, seed 94371; `runs/c940/eye371/`), both sides read blind (`close.out`): no change.** The first eye read under C940-631's rule: the 43 kept rows of companies with a listed limit (CenterPoint, WEC Energy Group, Sempra, CMS Energy, DTE, NorthWestern, FirstEnergy, Black Hills, AES, Dominion, NextEra, Alliant Energy and Exelon) were each read in full before the first pass was written.
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 6 Known limits, 7 not sure: Q4 4 (NorthWestern's "Development Agreement" slide rows of 2 June, two, and 9 September 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026), Q6 2 (AES's 310 MW of 1 August 2024 and 28 February 2025) and Q5 1 (NextEra's "signed definitive agreements for three federal hub projects ... totaling approximately 16.5 GW", 21 October 2026). The 6 Known limits are each listed: CenterPoint's category mix, "Eligible as Base Load(2) ~10GWs" (28 July 2026); Oncor's "approximately 24 GW of large load has been classified as base load" read asked (5 November 2026); FirstEnergy's "Pipeline demand at 19 GW" (27 October 2026); CMS Energy's "450 MW Online" (28 April 2026); Black Hills's "Our pipeline exceeds 3 GW" (4 February 2026); WEC Energy Group's "Adding 500 MW of new customer demand" (6 February 2026).
  - Right, read in full: Oncor's "4 gigawatts of crypto-mining facilities" (5 November 2026); WEC Energy Group's 10-Q "up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor through 2031" (30 October 2026), not the footnote; Black Hills's "600 MW of data center pipeline" (4 February 2026); DTE's "Additional Pipeline 5-6 GW (upside to plan)" (6 November 2026) and its "In advanced discussions with multiple Hyperscalers for over 3 GW of new load" (29 July 2025).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them CenterPoint's "~68GW" beside its peak loads (24 April 2025) and ConEd's "20 MW of fast-charging capacity" (6 August 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,536 reads.

## 05:01 UTC

- **C940-631, eye read 370, drawn with `--fewest` (table138, seed 94370; `runs/c940/eye370/`), both sides read blind (`close.out`): no change; two first-pass slips.**
  - Kept, first pass: 58 of 60 as settled. Both differences are listed limits the first pass marked right from the row's head, without the full read:
    - K16 (`c925:c38ace06bf67cae4`), Alliant Energy's "recently executed electric service agreement (ESA) for 900 megawatts for the QTS Madison site" (7 November 2025): a place named only by its city gives no state. Its first passes so far: 16 Known limits (from eye read 125 to 354) and 5 right (eye reads 124, 153, 165, 195 and 370).
    - K38 (`c925:37938ae9e555944c`), Sempra's "137 gigawatts of potential load active in its interconnection queue" (25 February 2025), with no state. Its first passes so far: 20 Known limits (from eye read 143 to 363) and 3 right (eye reads 161, 196 and 370).
  - With eye reads 364 (C940-624) and 369 (C940-629), this makes four first-pass slips in seven reads, each on a listed limit; from eye read 371 the first pass reads in full every kept row of a company with a listed limit before it marks the row right.
  - After the full read: 42 right, 15 Known limits, 3 not sure, all Q4: NorthWestern's 10-Q "these development agreements" with "growth of up to approximately 1,500 megawatts or more by 2030" (30 July 2026), and its "Development Agreement" slide rows of 6 November and 27 May 2026. The other 13 Known limits are each listed: CenterPoint's cumulative energization charts (with and without TX, 28 July and 27 October 2026, three rows) and its Houston figures with no state (~12.2 GW and ~4.2 GW, 23 April 2026); WEC Energy Group's Vantage 1.3 GW, Port Washington 3.5 GW and 10-Q 2.2 GW with no state (1 April, 1 June and 4 August 2026); NorthWestern's slide with no state of 5 June 2025 (two rows); DTE's ~4 GW "discussions" (28 September 2026); CMS Energy's "~100 MW signed in 2025" in its deck of 28 April 2026 and its pipeline chart (2 GW, the same deck).
  - Right, read in full: CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings for Texas residential & commercial customers" (23 April 2026); FirstEnergy's "Contracted Demand 7.9 GW" (27 October 2026) and its "+3,000MW" (8 November 2024); Ameren Missouri's 2026 IRP range (28 September 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "transmission upgrades to serve up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (4 November 2025), by Q7's default. Right among the drops: AES's 10-K/A table row "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW | 107% |" (30 April 2026), with no context and no load word, as eye read 355 settled it.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,476 reads.

## 05:00 UTC

- **C940-630, quote probe over C940-617 to C940-629 (`runs/c940/probe_ids/review_quotes.py --first 617 --last 629`, `runs/c940/probe_ids/review_quotes_617_629.out`): nothing to mend.** Of the 155 double-quoted strings of 8 characters or more in these items, all 155 are found in the extract's sentences and contexts. Two quotes were mended before their items were committed, each found missing by a check against the eye read's print: C940-621's Oncor quote ("approximately 27 GW of base load") and C940-622's ITC quote ("completed to support 300 megawatts", where a typed escape had landed as text); C940-625's and C940-629's quotes of slide text were rewritten with "..." where the slide's words are interleaved.

## 04:59 UTC

- **C940-629, eye read 369, drawn with `--fewest` (table138, seed 94369; `runs/c940/eye369/`), both sides read blind (`close.out`): no change; one first-pass slip.**
  - Kept, first pass: 59 of 60 as settled. The one difference is K47 (`c925:a1c2761928ee921e`), DTE's deck of 5 November 2026, its ~4 GW read under "discussions" ("Advanced discussions with additional hyperscalers for ~2 GW of additional load"; "an additional 3-4 GW of new load"): the listed limit, DTE's ~4 GW "discussions" of 2026. The first pass marked it right from its head without the full read; it is a first-pass slip, and the settled Known limit stands. Its first passes so far: 20 Known limits (from eye read 110 to 359) and 3 right (eye reads 107, 152 and 369).
  - After the full read: 43 right, 13 Known limits, 4 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 10 November 2025, 27 May, 18 May (Quantica's "25 MW ramping to 1,100 MW") and 9 September 2026. The other 12 Known limits are each listed: Oncor's base load read asked, "approximately 27 gigawatts of base load" in the release and "27 GW" ... "Base Load" on the slide (6 August 2026), and its 14 GW "Eligible" (5 November 2026); CMS Energy's pipeline chart (900 MW, 30 October 2025); WEC Energy Group's I-94 2.1 GW and 2.6 GW with no state (7 November 2025 and 1 June 2026), its "Demand Update" 2.6 GW (1 April 2026) and its Port Washington 3.5 GW with no state (4 August and 5 December 2025); NorthWestern's slide with no state of 3 September 2025; Black Hills's 3 GW of 4 February 2026; AES Indiana's 390 MW (5 May 2026).
  - Right, read in full: ConEd's Port Authority Bus Terminal "growing from 5 to 47 MW" (5 November 2026); PSE&G's "large load inquiries for new service connections rose to ~11,800 megawatts" (26 February 2026); FirstEnergy's "2024 Data Center Peak load 70MW+" (8 November 2024); Oncor's "~8 GW already energized" (6 August 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: PSE&G's Salem "Capacity uprate potential ... of nearly 200 MW total" (6 November 2026), generation.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,416 reads.

## 04:58 UTC

- **C940-628, eye read 368, drawn with `--fewest` (table138, seed 94368; `runs/c940/eye368/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 6 Known limits, 5 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 10 November 2025, 18 May 2026 (two) and 9 September 2026 (Atlas Power's "75 MW ramping to 150 MW"), and its 10-Q's "these development agreements" (30 July 2026). The 6 Known limits are each listed: CenterPoint's "Interconnection requests of nearly 60GWs" with no state (23 October 2025); CMS Energy's 2022 "~200 MW" (27 October 2022); Black Hills's slide "3 GW+ of data center load requests" (5 November 2025); WEC Energy Group's Port Washington 3.5 GW and Vantage 1.3 GW with no state (1 April and 2 March 2026); DTE's ~4 GW "discussions" (30 April 2026).
  - Right, read in full: FirstEnergy's state table of 17 February 2026 ("FE Contracted 2,130 4,085 4,085 Pipeline - 6,540 12,900"); its "Additional 1.35 GWs of Contracted demand by 2035" (1 June 2026); its "11+ GWs beyond 2029" (30 July 2025); CMS Energy's ">360 MW of incremental load" (6 February 2025); PSE&G's release "These inquiries grew to over 9,400 megawatts" (5 August 2025), not the slides on the dropped side.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "800 MW of new load" phases (3 November 2026), by Q7's default. Right among the drops, by Q7's exception: Fortis's report of the ACC's approval of "an Energy Supply Agreement for approximately 300 megawatts" in TEP's territory (12 February 2026). Right also: CenterPoint's "~61GW" beside its peak loads (20 February 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,356 reads.

## 04:57 UTC

- **C940-627, eye read 367, drawn with `--fewest` (table138, seed 94367; `runs/c940/eye367/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. One row was not read blind: K11 (`c925:10160fa8a8ef6122`), CMS Energy's two "100 MW signed YTD" of 30 October 2025, drawn again after eye read 364 (C940-624) showed its settled Known limit; its first pass here, a Known limit, is not counted in its slip history.
  - After the full read: 48 right, 10 Known limits, 2 not sure, both Q4: NorthWestern's 10-Q "remaining development agreements" (5 November 2026) and its "Development Agreement" slide row of 9 December 2025. The other 9 Known limits are each listed: WEC Energy Group's Cloverleaf 1,000 MW with no state (4 April 2025) and its footnote "Oracle 1,300 MW" (6 November and 4 December 2026); the merger deck's 51 GW (18 May 2026); CenterPoint's Houston 3.5 GW with no state (23 April 2026) and its category mix (27 October 2026); NorthWestern's slides with no state of 5 June and 3 September 2025; FirstEnergy's +17,500MW (8 November 2024).
  - Right, read in full: WEC Energy Group's footnote "400 MW of additional growth" (4 December 2026); FirstEnergy's release "in active negotiations for approximately 4 gigawatts of additional load" (27 October 2026), not the deck's listed ~4 GW; CMS Energy's ">1,300 MW of new or expanding load since 2015" (25 July 2024); Exelon's "large load pipeline of 17+ GW" (31 July 2025); Oncor's Q3 2025 table, Oil + Gas 4 GW (5 November 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "800 MW of new load" phases (7 May 2025), by Q7's default. Right among the drops: NorthWestern's release on Quantica's "proposed 500 megawatt project in Montana" (31 July 2025); ConEd's projected hourly peak demand of 12,610 MW (20 February 2025); the merger deck's "Assumes 5,000 MW project" (18 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,296 reads.

## 04:56 UTC

- **C940-626, eye read 366, drawn with `--fewest` (table138, seed 94366; `runs/c940/eye366/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 45 right, 12 Known limits, 3 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 12 February, 27 May and 9 September 2026. The 12 Known limits are each listed: WEC Energy Group's copies with no state (Vantage 1.3 GW, 1 June 2026; Port Washington 3.5 GW, 2 March 2026 and 25 June 2025; I-94 2.1 GW, 5 December 2025; the 10-Q 2.2 GW, 30 October 2026); AES Indiana's 390 MW (4 August 2026) and AES's 10-Q sub-bullet "1.2 GW of new data center load at U.S. utilities" (1 August 2024); CenterPoint's cumulative energization chart with TX (13 GW, 28 July 2026), its category mix (27 October 2026) and its Houston 7.5 GW with no state (23 April 2026); NorthWestern's slide with no state of 5 June 2025; FirstEnergy's deck "in active contract negotiations with ~4 GW" (27 October 2026).
  - Right, read in full: Oncor's "~10 GW with technical studies awaiting ERCOT validation" (6 August 2026); PG&E's "Large load beyond initial 1.8 GWs" (22 October 2026); FirstEnergy's pipeline table, "Pipeline - 6,540 12,900" (17 February 2026); Black Hills's "data center load pipeline to more than 3 GW" (5 November 2025), the release, not the slide's listed "3 GW+"; Oncor's "approximately 82 gigawatts of the potential load" from data centers (6 November 2024).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them PSE&G's 3,500 MW rows of capacity cleared in an auction (5 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,236 reads.

## 04:55 UTC

- **C940-625, eye read 365, drawn with `--fewest` (table138, seed 94365; `runs/c940/eye365/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 10 Known limits, 2 not sure, both Q4: NorthWestern's "Development Agreement" slide rows of 2 June and 27 May 2026 (50 MW). The 10 Known limits are each listed: WEC Energy Group's Port Washington 3.5 GW with no state (2 September 2025), its footnote "Microsoft/SE WI 3,200 MW" (6 November 2026), its "Demand Update" 2.6 GW (2 March 2026) and its "Adding 500 MW of new customer demand" (2 March and 1 April 2026); Oncor's slide of 6 August 2024 (15 GW) and its 19 GW "Eligible" (5 November 2026); NorthWestern's slide with no state of 3 September 2025; CenterPoint's "~2.5GW Under Construction" with no state (19 February 2026); FirstEnergy's 14,365 MW (30 July 2025).
  - Right, read in full: Oncor's slide "Transmission-Only Counties to increase demand ~4x to more ... than 26 GW by 2040" (2 April 2024); its "proposed 300 MW data center" at the Hutto Megasite (3 March 2025); "Oncor's overall interconnection queue increases to 298 GW" (6 August 2026); "over 40 gigawatts of potential load" (6 August 2024); its Q3 2025 table, "Oil + Gas 101 4 GW" beside "Utility + Government 93 3" (5 November 2025); PPL's "over 13 GW in advanced stages of planning" (17 July 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's substation "completed to support 300 megawatts" at the Big Cedar Industrial Center (6 May 2026), by Q7's default. Right among the drops: Ameren Missouri's "2.2 gigawatts of demand" (10-K of 18 February 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,176 reads.

## 04:54 UTC

- **C940-624, eye read 364, drawn with `--fewest` (table138, seed 94364; `runs/c940/eye364/`), both sides read blind (`close.out`): no change; one first-pass slip.**
  - Kept, first pass: 59 of 60 as settled. The one difference is K11 (`c925:10160fa8a8ef6122`), CMS Energy's deck of 30 October 2025, whose chart reads "100 MW signed YTD 100 MW signed YTD": two items of one chart with the same value, a listed limit. The first pass read the row in full and marked it right; it is a first-pass slip, and the settled Known limit stands. Its first passes so far: 17 Known limits (from eye read 112 to 342) and 3 right (eye reads 126, 294 and 364).
  - After the full read: 50 right, 8 Known limits, 2 not sure: Q6 1 (AES's "A 310 MW retail supply agreement to support data centers throughout Ohio", 1 August 2024) and Q4 1 (NorthWestern's slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026). The other 7 Known limits are each listed: Black Hills's 3 GW of 4 February 2026; NorthWestern's slide with no state of 3 September 2025; Oncor's slides of 6 August 2024 (24 GW and 25 GW); WEC Energy Group's Port Washington 3.5 GW with no state (11 May 2026); CenterPoint's 10-Q 10 GW of base load read asked (27 October 2026); FirstEnergy's 14,365 MW (30 July 2025).
  - Right, read in full: Oncor's "10 GW" energized on the Batch Zero chart (5 November 2026); Oncor's "606 active requests totaling 226 GW" (5 November 2025); FirstEnergy's EEI chart of 8 November 2024, "Under Agreement" and "Pipeline" by year (2,000 MW and 7,000 MW rows).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "transmission upgrades to serve up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (7 May 2025), by Q7's default. Right among the drops, by Q7's exception: Fortis's reports of TEP's ~300 MW, "requiring potential power demand of approximately 300 MW" (1 August 2025) and "initial potential power demand of approximately 300 MW" (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,116 reads.

## 04:53 UTC

- **C940-623, eye read 363, drawn with `--fewest` (table138, seed 94363; `runs/c940/eye363/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 41 right, 15 Known limits, 4 not sure: Q4 3 (NorthWestern's "Development Agreement" slide rows of 18 May and 6 November 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (AES's "310 MW of retail supply to support data centers throughout Ohio" in the 8-K of 28 February 2025). The 15 Known limits are each listed: CMS Energy's "450 MW Online" (28 April 2026); CenterPoint's category mix ~2 GW (27 October 2026), its cumulative energization chart with TX (3 GW, 28 July 2026) and its Houston figures with no state (~4.2 GW and 3.5 GW, 23 April 2026); NorthWestern's slide with no state (5 June 2025); DTE's ~4 GW "discussions" (30 April 2026); WEC Energy Group's Vantage 1.3 GW and Port Washington 3.5 GW with no state (6 February 2026, two; 25 June 2025); FirstEnergy's 19 GW (27 October 2026); PPL's 2,000 MW of 28 February 2025; Oncor's 137 GW with no state (25 February 2025) and its 19 GW "Eligible" (5 November 2026); the merger deck's 15 GW VA (18 May 2026).
  - Right, read in full: Oncor's 4 GW row on the slide "Diversified Energy Demand Across Texas" (5 November 2026), whose Oil + Gas 5 GW is the listed limit; FirstEnergy's "Long-term Pipeline demand of 12.9 GW" (17 February 2026); Oncor's "122 gigawatts of large load forecast data" (7 May 2026); CenterPoint's "2030E load growth totals 14 GWs" (27 October 2026); FirstEnergy's 10-K "up to 5,575 MWs through 2029" (27 February 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: AES's "we completed the construction of 1.2 GW of new projects" (31 October 2024), generation.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 20,056 reads.

## 04:52 UTC

- **C940-622, eye read 362, drawn with `--fewest` (table138, seed 94362; `runs/c940/eye362/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 8 Known limits, 4 not sure, all Q4: NorthWestern's "Development Agreement" slide rows (Quantica's 1,100 MW on 27 May, 2 June and 6 November 2026; 50 MW on 27 May 2026). The 8 Known limits are each listed: CenterPoint's "~5GW Firmly Committed" with no state (19 February 2026) and its category mix ~10 GW (28 July 2026, with TX, and 27 October 2026); DTE's ~4 GW "discussions" (28 September 2026); FirstEnergy's +17,500MW (8 November 2024); Evergy's letter of intent "with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026); WEC Energy Group's Vantage 1.3 GW and Port Washington 3.5 GW with no state (1 June 2026 and 7 November 2025).
  - Right, read in full: CMS Energy's "~9 GW pipeline opportunity, including data centers" (31 July 2025); DTE's 4 GW pipeline of 6 November 2026; Black Hills's "large-load demand pipeline of more than 3 GW in Wyoming" (5 August 2026); Otter Tail's "Demand from this new customer is expected to be 100 MW" (3 May 2022); the merger deck's 132 GW and Dominion VA's 29.5 GW (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits, by Q7's default: Fortis's reports of ITC's substation "completed to support 300 megawatts" at the Big Cedar Industrial Center (6 May 2026), ITC's "800 MW of new load" phases (3 November 2026) and TEP's "full build at the initial site for a total of 600 MW" (1 August 2025). Right among the drops: the merger deck's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" (18 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,996 reads.

## 04:51 UTC

- **C940-621, eye read 361, drawn with `--fewest` (table138, seed 94361; `runs/c940/eye361/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 8 Known limits, 4 not sure, all Q4: NorthWestern's slide's "Letter of Intent + Development Agreement" read under agreement (10 November 2025), its "Development Agreement" slide rows of 18 May and 2 June 2026, and the 10-Q's "remaining development agreements" (5 November 2026). The 8 Known limits are each listed: Oncor's base load read asked, "approximately 27 GW of base load" (6 August 2026) and "approximately 24 GW of large load has been classified as base load" (5 November 2026), and its request chart of 3 March 2025 (8 GW); CenterPoint's deck figures with no state, "~12.2GWs" of "Firmly Committed Large Industrial Load" and "8GWs of data center load expected to be energized by 2029" (23 April 2026), and its cumulative energization chart with TX (4 GW, 28 July 2026); CMS Energy's pipeline chart 5 GW (28 April 2026); WEC Energy Group's 10-Q 2.2 GW with no state (4 August 2026).
  - Right, read in full: FirstEnergy's MD slide "+3,000MW, with +1,200MW under agreement" (8 November 2024), with no state; DTE's 4 GW of "3-4 GW" opportunities (5 December 2025, C940-316); AES's 8-K "Signed agreements to support 1.2 GW of new data center load at US utilities" (1 August 2024); AEP's 63 GW with no state (5 May 2026); Dominion VA's 10.4 GW (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them ConEd's Idlewild margin of "over 50 MW by 2032" (2 November 2023), a margin over a capability.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,936 reads.

## 04:50 UTC

- **C940-620, eye read 360, drawn with `--fewest` (table138, seed 94360; `runs/c940/eye360/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 6 Known limits, 5 not sure: Q4 4 (the 10-Q's "development agreements" of 30 April 2026; NorthWestern's "Development Agreement" slide rows of 27 May and 9 September 2026; its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (AES's "310 MW retail supply agreement to support data centers throughout Ohio" in the 10-Q of 1 August 2024). The 6 Known limits are each listed: AES's 10-Q 1.2 GW sub-bullet (1 August 2024); CMS Energy's pipeline chart 2 GW (28 July 2026); Black Hills's slide of 5 November 2025 (3 GW, WY); WEC Energy Group's I-94 2.6 GW with no state (1 June and 4 September 2026); Oncor's "approximately 27 gigawatts of base load" read asked (6 August 2026).
  - Right, read in full: FirstEnergy's 10-K "load obligations of these data centers, which could be up to 16,985 MWs through 2035" (18 February 2026); CenterPoint's "12 GWs of Batch Zero demand" (27 October 2026); Black Hills's release "expanding our data center load pipeline to more than 3 GW" (5 November 2025), with no state; AES's "advanced negotiations for up to another 3 GW over the next 12 months" (1 August 2024).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (7 May 2025), by Q7's default. Right among the drops: PG&E's "10 GW data center pipeline" (31 July 2025), a deck figure chain 900's table gives; PG&E's "every one GW of new data center load could help customers save 1% or more" (23 July 2026), a sensitivity; the NextEra copy's "130+ GW" under "Large Load Pipeline" (18 May 2026), a repeat.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,876 reads.

## 04:49 UTC

- **C940-619, eye read 359, drawn with `--fewest` (table138, seed 94359; `runs/c940/eye359/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 39 right, 16 Known limits, 5 not sure, all Q4: NorthWestern's "Development Agreement" slide rows (18 May, 2 June and 9 September 2026, two) and the 10-Q's "development agreements" (30 July 2026). The 16 Known limits are each listed: CenterPoint's cumulative energization chart (11 GW and 8 GW, 27 October 2026) and its 7.5 GW with no state (23 April 2026); CMS Energy's Corning ~660 MW and pipeline chart 2 GW (28 April 2026 and 30 October 2025) and its "450 MW Online" (27 October 2026); WEC Energy Group's Cloverleaf 1,000 MW with no state (3 March 2025), its Port Washington 3.5 GW with no state (2 September 2025 and 1 April 2026), its I-94 2.1 GW with no state (7 November 2025) and its footnote "Microsoft/SE WI 3,200 MW" (4 December 2026); Oncor's 2.6 GW of 2 April 2024 and its "approximately 24 GW of large load has been classified as base load" read asked (5 November 2026); AES Indiana's 390 MW (5 May 2026); NorthWestern's slide with no state (5 June 2025); DTE's ~4 GW "discussions" (5 November 2026).
  - Right, read in full: Oncor's "44 GW of customer requests are under ERCOT evaluation in Batch Zero" (6 August 2026); DTE's 4 GW pipeline of 28 July 2026; Black Hills's "up to 45 megawatts of electric service" to the crypto mining customer in Cheyenne (3 August 2022), the option to 75 MW in the same sentence being the listed Known limit; FirstEnergy's 5.6 GW contracted (1 June 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (4 November 2025), by Q7's default. Right among the drops: Fortis's copy of TEP's "approximately 300 MW" agreement (1 August 2025), by Q7's exception; Oncor's footnote dating its "at least 38 GW" ("identified is as of 2/20/2026", 26 February 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,816 reads.

## 04:48 UTC

- **C940-618, eye read 358, drawn with `--fewest` (table138, seed 94358; `runs/c940/eye358/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 38 right, 15 Known limits, 7 not sure, all Q4: NorthWestern's "Development Agreement" slide rows (18 May, 27 May, 2 June and 9 September 2026), its slides' "Letter of Intent + Development Agreement" read under agreement (9 December 2025 and 12 February 2026) and the 10-Q's "remaining development agreements" (5 November 2026). The 15 Known limits are each listed: WEC Energy Group's Cloverleaf 1,000 MW with no state (4 April and 16 May 2025) and its Vantage 1.3 GW with no state (7 November 2025, 5 December 2025 and 2 March 2026); AES Indiana's 390 MW (3 November 2026); CenterPoint's 7.5 GW "Under Construction" with no state (19 February 2026); the merger deck's 130 GW template in the Dominion VA copy and FPL's 8 GW with no state in the NextEra copy (18 May 2026); NorthWestern's slides with no state (5 June and 3 September 2025); Oncor's 14 GW "Eligible" (5 November 2026) and its request chart of 3 March 2025 (3 GW and 4 GW); CMS Energy's pipeline chart 2 GW (28 April 2026).
  - Right, read in full: FirstEnergy's deck "Contracted Demand 7.9 GW Nearly doubled since YE25" (27 October 2026), with no state, and its WV "Advancing discussions with 3 GW of potential load"; WEC Energy Group's Vantage 1.3 GW with WI (6 November 2026 and 3 August 2026); Oncor's LC&I table rows of 5 November 2025 (5 GW and 4 GW).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them AEP's "For the balance of the approximately 10.4 GW" (10-Q of 28 October 2026), the figure kept from the sentence before; PG&E's "Derisked 3.6 GW" (12 February 2026), no load word beside the figure; Exelon's "Three 115/13kV substations accommodating 100 MWs of new and existing customer load" (1 August 2024), what transmission can carry.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,756 reads.

## 04:47 UTC

- **C940-617, eye read 357, drawn with `--fewest` (table138, seed 94357; `runs/c940/eye357/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 9 Known limits, 4 not sure: Q4 3 (NorthWestern's "Development Agreement" slide rows of 27 May and 2 June 2026, two) and Q6 1 (AES's "310 MW of retail supply to support data centers throughout Ohio" in the 10-K of 11 March 2025). The 9 Known limits are each listed: NorthWestern's slides with no state (5 June and 3 September 2025); CenterPoint's Houston figures with no state (60 GW, 23 October 2025; 2.5 GW "Under Construction", 19 February 2026) and its cumulative energization chart with TX (28 July 2026); WEC Energy Group's "Adding 500 MW" (6 February 2026) and its footnote "Microsoft/SE WI 3,200 MW" (6 November 2026); the merger deck's 51 GW (18 May 2026); Black Hills's 3 GW of 4 February 2026.
  - Right, read in full: Oncor's "5.2 gigawatts of medium load forecast data" (7 May 2026), not stated as the method has it (mend 52, C940-72); FirstEnergy's "2035F Pipeline demand of 14.9 GW" (28 April 2026) and its WV 6 GW pipeline (27 October 2026); Avista's "Memorandum of Understanding (MOU) with the new 500MW data center developer" (12 June 2026), read asked; NextEra's copy of "Dominion VA includes 10.4 GW under Electric Service Agreements" (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "another 1,600 MW of new data center load" (6 May 2026), by Q7's default. Right among the drops: CenterPoint's "Highlights over 17 gigawatts of Batch Zero submissions" (28 July 2026); the merger deck's "Assumes 5,000 MW project" and "Assumes 200 MW renewable project" (18 May 2026), hypotheticals.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,696 reads.

## 04:45 UTC

- **C940-616, the quote probe run over items C940-598 to C940-615 (`runs/c940/probe_ids/review_quotes.py --first 598 --last 615`, `runs/c940/probe_ids/review_quotes_598_615.out`): 208 quotes, 205 found in the extract; nothing to mend.** The 3 not found are CMS Energy's deck words with the footnote mark left out, as this page's rule for quotations has it: "~100 MW signed in 2025" (C940-612 and C940-615), which the extract holds as "~100 MW b signed in 2025" and "~100 MWb signed in 2025", and "~195 MW signed YTD" (C940-612), held as "~195 MWb signed YTD".

## 04:44 UTC

- **C940-615, eye read 356, drawn with `--fewest` (table138, seed 94356; `runs/c940/eye356/`), both sides read blind (`close.out`): no change; one first-pass slip, a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. K2, Oncor's Oil + Gas 5 GW on the slide "Diversified Energy Demand Across Texas" (5 November 2026; c925:6a3c912b0c7e0ff0), read right; the list has it as a Known limit, the figure taking the next label's "Potential" on a slide whose text runs together. Its first passes: 13 Known limits, 7 right (eye114, eye125, eye136, eye160, eye210, eye330 and this one). The row was not read in full on the first pass.
  - After the full read: 41 right, 14 Known limits, 5 not sure, all Q4: NorthWestern's "Development Agreement" slide rows (Quantica's 25 MW and Atlas Power's "75 MW ramping to 150 MW", each on the slides of 9 September and 6 November 2026) and the 10-Q's "development agreements" (30 July 2026). The other 13 Known limits are each listed: CMS Energy's "~100 MW signed in 2025" in the deck of 27 October 2026, its "450 MW Online" (30 October 2025) and its pipeline chart 5 GW (30 October 2025); CenterPoint's category mix ~5 GW and its cumulative energization chart 3 GW (27 October 2026); WEC Energy Group's "Demand Update" 2.6 GW and "Adding 500 MW" (1 April 2026) and its I-94 2.6 GW and 2.1 GW with no state (11 May 2026 and 5 December 2025); Oncor's 27 GW of base load read asked (6 August 2026) and its slides of 6 August 2024 (25 GW); NorthWestern's slide with no state (3 September 2025); Black Hills's 2022 option to 75 MW.
  - Right, read in full: FirstEnergy's "Projected data center growth through 2033 of +3,000MW" (8 November 2024) and its "11+ GWs beyond 2029" (30 July 2025); NorthWestern's Quantica "Load: 175MW growing to 500MW by 2030", read asked (9 December 2025); Black Hills's "Includes 600 MW of data center pipeline" with no state (4 February 2026); WEC Energy Group's footnote 400 MW (4 December 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's reports of ITC's "800 MW of new load" phases (7 May 2025) and "another 1,600 MW of new data center load" for the Big Cedar Load Expansion (6 May 2026), by Q7's default. Right among the drops: AES's "assets in operation grew to 17.8 GW" (2 March 2026), generation.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,636 reads.

## 04:43 UTC

- **C940-614, eye read 355, drawn with `--fewest` (table138, seed 94355; `runs/c940/eye355/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2: NorthWestern's slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026, and its "Development Agreement" slide row of 18 May 2026). The 10 Known limits are each listed: CenterPoint's 10 GW of the release of 19 February 2026; WEC Energy Group's Vantage 1.3 GW with no state (11 May 2026), its Port Washington 3.5 GW with no state (1 June 2026 and 5 December 2025), its "Demand Update" 2.6 GW (2 March 2026) and its footnote "Oracle 1,300 MW" (6 November 2026); Oncor's slides of 6 August 2024 (15 GW); NorthWestern's slides with no state (3 September 2025, two); CMS Energy's pipeline chart 900 MW (30 October 2025).
  - Right, read in full: DTE's "Advanced discussions with additional hyperscalers for ~2 GW of additional load" (15 May 2026) and its 2 GW of 5 November 2026; Black Hills's "additional load requests of 2.5 GW+" with no state (5 November 2025); Evergy's ESAs "with a projected peak steady state load of approximately 1,900 MWs" (10-K of 19 February 2026); Dominion's "over 8,500MW (not shown) of requests for detailed engineering" (1 March 2024); FirstEnergy's data center growth chart of 8 November 2024 (2,000 MW); the merger deck's 21 GW and Dominion VA's 11.1 GW (18 May 2026); ConEd's Port Authority Bus Terminal 47 MW (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, ConEd's "Etihad Park Major League Soccer stadium and Metropolitan Park entertainment complex in Queens, growing from 6 to 50 MW" (5 November 2026). Right among the drops: AES's "up to 90 GW by 2030" (11 March 2025), a national figure; FirstEnergy's fragment "YE25: +5.0 GW vs." (27 October 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,576 reads.

## 04:42 UTC

- **C940-613, eye read 354, drawn with `--fewest` (table138, seed 94354; `runs/c940/eye354/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 12 Known limits, none not sure. The 12 Known limits are each listed: CenterPoint Houston Electric's 10-Q "approximately two gigawatts of its previously submitted studied load demand" (27 October 2026), the row eye read 351 slipped on (C940-610), read as listed here; WEC Energy Group's Cloverleaf 1,000 MW with no state (7 February 2025), its "Adding 500 MW" and "Demand Update" 2.6 GW (2 March and 6 February 2026), its Vantage 1.3 GW and Port Washington 3.5 GW with no state (1 April and 2 March 2026); FirstEnergy's +30,000MW OH (8 November 2024), ~95 GW (30 July 2025) and deck ~4 GW (27 October 2026); Alliant's QTS Madison 900 MW (7 November 2025); DTE's ~4 GW "discussions" (15 May 2026); CMS Energy's pipeline chart 5 GW (28 July 2026).
  - Right, read in full: PG&E's "Large load beyond initial 1.8 GWs" (22 October 2026); Ameren Missouri's 2026 IRP "6 to 9 GW by 2045" (28 September 2026); AES Ohio's "additional 900 MW of new load growth" (31 October 2024); the merger release's "more than 130 GW" (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them Fortis's copy of TEP's "approximately 300 MW" agreement (1 August 2025), by Q7's exception; ERCOT's transmission projects "supporting approximately 16 GW of new electric demand" (6 August 2026), what transmission can carry; ConEd's Idlewild project, where the load forecast "will exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin over a capability.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,516 reads.

## 04:41 UTC

- **C940-612, eye read 353, drawn with `--fewest` (table138, seed 94353; `runs/c940/eye353/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 51 right, 6 Known limits, 3 not sure: Q4 2 (NorthWestern's 10-Q "development agreements" with "growth of up to approximately 1,500 megawatts or more by 2030", 30 April 2026, and its "Development Agreement" slide row of 18 May 2026) and Q5 1 (NextEra's "three federal hub projects ... totaling approximately 16.5 GW", 21 October 2026). The 6 Known limits are each listed: WEC Energy Group's Port Washington "Site potential up to 3.5 GW over time" with no state (4 August 2025), its I-94 2.6 GW with no state (3 August 2026) and its 10-Q 2.2 GW with no state (30 October 2026); CenterPoint's Houston figures with no state, "more than 12 gigawatts of firmly committed industrial load" (23 April 2026) and 57 GW (29 September 2025); CMS Energy's "~100 MW signed in 2025" in the deck of 28 April 2026.
  - Right, read in full: CMS Energy's "~195 MW signed YTD" (27 October 2026; the footnote mark left out); WEC Energy Group's Vantage 1.3 GW with WI (4 December 2026); Ameren's "estimated total load growth of 1.5 gigawatts by 2032" (10-Q of 5 May 2025 and 10-K of 18 February 2026); AEP's "More than 20 gigawatts of new power demand" (9 June 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: PPL's "If all 13 GW come online" (17 July 2025), no load word beside the figure; FirstEnergy's slide "Our WV data center demand (contracted + pipeline) increased to 4.3 GW in July" (28 July 2026), a total of two stages, the WV 4.3 GW kept from the same deck.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,456 reads.

## 04:40 UTC

- **C940-611, eye read 352, drawn with `--fewest` (table138, seed 94352; `runs/c940/eye352/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 27 May 2026). The 10 Known limits are each listed: AES Indiana's 390 MW (4 August and 3 November 2026); the merger deck's 15 GW VA and its 130 GW template in the NextEra copy (18 May 2026); DTE's ~4 GW "discussions" (23 March and 5 November 2026); NorthWestern's slide with no state (3 September 2025); Oncor's "approximately 24 GW of large load has been classified as base load" read asked (5 November 2026), the row eye read 341 slipped on (C940-599), read as listed here; WEC Energy Group's footnote "Oracle 1,300 MW" (4 December 2026); CMS Energy's 2022 ~200 MW.
  - Right, read in full: DTE's "Multiple other opportunities provide an additional 3-4 GW of new load" (17 February 2026); FirstEnergy's OH "+1,100MW under agreement" (8 November 2024) and "expect 1.5 GW to be contracted in the next two weeks" (28 July 2026); AEP's "28 GW of new load backed by customer agreements" (29 October 2025); CMS Energy's "~9 GW Pipeline" (28 July 2026); Black Hills's "data center pipeline of more than 3 GW" (6 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's reports of TEP's "full build at the initial site for a total of 600 MW" and "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: Fortis's copies of TEP's ~300 MW (1 August 2025, and the ACC approval of an Energy Supply Agreement "for approximately 300 megawatts" in the copy of 12 February 2026), by Q7's exception; Ameren Missouri's 2.2 gigawatts (18 February 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,396 reads.

## 04:38 UTC

- **C940-610, eye read 351, drawn with `--fewest` (table138, seed 94351; `runs/c940/eye351/`), both sides read blind (`close.out`): no change; two first-pass slips, each a listed Known limit.**
  - Kept, first pass: 58 of 60 as settled. K5, CenterPoint Houston Electric's 10-Q of 27 October 2026, "approximately two gigawatts of its previously submitted studied load demand remain as part of ERCOT's Batch Zero process" (c925:19ce3c03e20c36fb), read right; the list has ERCOT's Batch Zero classes read by the words nearest each figure, studied load read asked, as a Known limit. Its first passes: 16 Known limits, 2 right (eye141 and this one). K16, NorthWestern's slide of 5 June 2025 (c925:de716dd18ddcb361), read right; the slide names no state, a listed Known limit. Its first passes: 14 Known limits, this one right. Both were rows not read in full on the first pass.
  - After the full read: 44 right, 10 Known limits, 6 not sure, all Q4: NorthWestern's "Development Agreement" slide rows of 2 June, 9 September and 6 November 2026 (Quantica's "Study Load: 25 MW ramping to 1,100 MW": the 1,100 MW in each of the three, and the 25 MW in that of 6 November 2026), its slide's "Letter of Intent + Development Agreement" read under agreement (9 December 2025), and the 10-Q's "remaining development agreements" with "growth of up to approximately 1,250 megawatts or more by 2030" (5 November 2026). The other 8 Known limits are each listed: Black Hills's 3 GW of 4 February 2026; WEC Energy Group's I-94 2.6 GW and Port Washington 3.5 GW with no state (1 June and 2 March 2026), its "Demand Update" 2.6 GW (1 April 2026) and its footnote "Microsoft/SE WI 3,200 MW" (6 November and 4 December 2026); CenterPoint's cumulative energization chart with TX (28 July 2026); CMS Energy's pipeline chart 5 GW (28 April 2026).
  - Right, read in full: NorthWestern's 10-K "letters of intent" with "growth of up to 1,100 megawatts or more by 2030" (12 February 2026), read asked; FirstEnergy's 8 GW contracted (27 October 2026); Oncor's 21 GW of studied load in the chart of 5 November 2026 and its "4 gigawatts of crypto-mining facilities"; AEP Texas's "13 GW to 36 GW all backed by signed letters of agreement"; Exelon's "18 GW Commitments with Customer Protections" (12 February 2026).
  - Dropped, read blind: 60 of 60 as settled, all 60 right, among them Fortis's copy of TEP's "agreement to provide ~300 MW to a data center" (1 August 2025), rightly dropped by Q7's exception, and CenterPoint's queue "up ~6GWs since the 2025 first quarter earnings call" (24 July 2025), a change from an earlier figure.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,336 reads.

## 04:37 UTC

- **C940-609, the first-pass probe run again, to eye read 350 (`runs/c940/probe_ids/firstpass_misses.py`, `runs/c940/probe_ids/firstpass_misses138f.out`): no settled verdict to change.**
  - 239 eye reads with a first pass (eye107 to eye350), 14,311 row reads: 14,076 as settled (98.4%), 235 differing; against the verdicts as they stood at each read, 224 of 14,310 differing (98.4% as settled then). By settled verdict: Known limits 168 of 2,520 row reads differing (6.7%), not sure 6 of 889 (0.7%), right 61 of 10,902 (0.6%).
  - The 16 reads since the last run (eye335 to eye350, C940-591) add 960 row reads and one difference, eye read 341's K28 (C940-599), Oncor's 24 GW of base load read asked (c925:0135840eb8d18ca2), which is the one new row among the 56 now read differently at least twice (55 at the last run). The 27 row reads whose settled verdict changed after the read are the same as before.
  - Rows read differently at least once: 125 of 751, unchanged.

## 04:36 UTC

- **C940-608, eye read 350, drawn with `--fewest` (table138, seed 94350; `runs/c940/eye350/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 13 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 27 May and 9 September 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026). The 13 Known limits are each listed: WEC Energy Group's "Adding 500 MW" (2 March 2026), its "Demand Update" 2.6 GW (6 February 2026), its footnote "Oracle 1,300 MW" (4 December 2026), its Port Washington copy with no state (1 June 2026) and its Vantage copy with no state (5 December 2025); Oncor's 27 GW of base load read asked (6 August 2026), its 14 GW "Eligible" (5 November 2026) and its slides of 6 August 2024 (15 GW); FirstEnergy's deck ~4 GW (27 October 2026); CenterPoint's 10 GW of the release of 19 February 2026; AES's 10-Q 1.2 GW sub-bullet (1 August 2024); NorthWestern's slides with no state (5 June 2025 and 3 September 2025).
  - Right, read in full: Exelon's "Q4 large load pipeline of 17+ GW(1)" (31 July 2025), with no state; CMS Energy's ">1,300 MW of new or expanding load since 2015" (25 July 2024); Oncor's 137 GW in its copy with TX (3 March 2025); FirstEnergy's OH +4,000MW (8 November 2024).
  - Dropped, read blind: 60 of 60 as settled, all 60 right. Among them: ERCOT's south DFW upgrades "to enable approximately 4 gigawatts of new load" (7 May 2026), what transmission can carry; Exelon's "~11 GW of high probability load" (30 October 2026), whose figure chain 900's reader takes; the merger deck's "Combined large-load customer pipeline of 130+ GW" (18 May 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,276 reads.

## 04:35 UTC

- **C940-607, eye read 349, drawn with `--fewest` (table138, seed 94349; `runs/c940/eye349/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 11 Known limits, 5 not sure: Q4 4 (NorthWestern's slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026, and its "Development Agreement" slide rows of 27 May 2026, two, and 9 September 2026) and Q6 1 (AES's "310 MW of retail supply to support data centers throughout Ohio" in the 8-K of 28 February 2025). The 11 Known limits are each listed: Black Hills's 3 GW in the slides of 4 February 2026; CenterPoint's cumulative energization charts (11 GW and 3 GW, 27 October 2026; 3 GW with TX, 28 July 2026) and its release's Houston figures with no state, "more than 12 gigawatts of firmly committed industrial load" and "3.5 gigawatts already under construction" (23 April 2026); Oncor's 27 GW of base load in the slide copy (6 August 2026) and its slides of 6 August 2024 (24 GW); the merger deck's 130 GW template in the Dominion VA copy and its footnote "130+ GW" in the NextEra copy (18 May 2026); WEC Energy Group's Vantage copy with no state (1 June 2026).
  - Right, read in full: NorthWestern's "Letter of Intent + Development Agreement" read asked (10 November 2025); DTE's 3 GW of negotiations (30 October 2025); PPL's "approximately 4 GW of additional peak demand through 2032" from projects with "a probability of success of 50% or greater" (6 November 2026); Black Hills's 600 MW with no state (6 May 2026); FirstEnergy's WV 4.3 GW (28 July 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits: Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default, and PSE&G's 9,400 MW slides (5 August 2025, C940-291). Right among the drops: NorthWestern's release on Quantica's "proposed 500 megawatt project in Montana" (31 July 2025), which chain 900's reader takes; PGE's "maximum output of more than 1 gigawatt of wind energy" (26 April 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,216 reads.

## 04:34 UTC

- **C940-606, eye read 348, drawn with `--fewest` (table138, seed 94348; `runs/c940/eye348/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 40 right, 19 Known limits, 1 not sure (Q4 1: NorthWestern's "Development Agreement" slide row of 18 May 2026). The 19 Known limits are each listed: CenterPoint's chart and category mix of 28 July 2026 (4 GW, and ~10 GW with TX), its category mix ~10 GW of 27 October 2026 and its Houston figures with no state (8 GW and 7.5 GW, 23 April 2026); Oncor's request chart of 3 March 2025 (8 GW) and its 19 GW "Eligible" (5 November 2026); CMS Energy's pipeline chart (5 GW, 28 July 2026) and its "450 MW Onlineb" (27 October 2026); NorthWestern's slide with no state (3 September 2025); DTE's ~4 GW "discussions" (30 April and 15 May 2026); WEC Energy Group's I-94 2.1 GW with no state (7 November 2025), its Cloverleaf 1,000 MW (7 February 2025) and its Port Washington copy with no state (1 April 2026); PPL's 2,000 MW (28 February 2025); FirstEnergy's +17,500MW (8 November 2024) and 14,365 MW (30 July 2025); AES Indiana's 390 MW (4 August 2026).
  - Right, read in full: FirstEnergy's "additional interest of 6+ GWs not yet in pipeline" (1 June 2026); Evergy's "~250 megawatts of incremental load" from three amendments (5 November 2026); CenterPoint's footnote "~14 GWs of new large load requests expected to be eligible for base load or studied load" (28 July 2026), TX; Black Hills's 2.5 GW requests with no state (5 November 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026). Right among the drops: Fortis's report of TEP's "potential power demand of approximately 300 MW" (1 August 2025), Q7's exception; the merger deck's footnote "Includes 8 GW at FPL less 1.9 GW from TYSP through 2032; Dominion Energy ESA of 10.4 GW as of March 31, 2026, less ~6 GW coincident demand" (18 May 2026); ConEd's Idlewild need, "exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,156 reads.

## 04:33 UTC

- **C940-605, eye read 347, drawn with `--fewest` (table138, seed 94347; `runs/c940/eye347/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 12 February, 27 May and 2 June 2026, and its 10-Q "development agreements" of 30 April 2026). The 9 Known limits are each listed: WEC Energy Group's footnote "Oracle 1,300 MW" (6 November 2026), its Port Washington copies with no state (25 June and 5 December 2025) and its Cloverleaf 1,000 MW (16 May 2025); CenterPoint's 12.2 GW in the deck of 23 April 2026 with no state and its category mix ~2 GW (27 October 2026); DTE's ~4 GW "discussions" (23 March 2026); NorthWestern's slide with no state (5 June 2025); FirstEnergy's ~95 GW (30 July 2025).
  - Right, read in full: FirstEnergy's "Additional 1.35 GWs of Contracted demand by 2035" (1 June 2026); Oncor's "increase demand ~4x to more ... than 26 GW by 2040" (2 April 2024), TX, not stated; the merger slide's 132 GW, read another body's and asked since mend 116 (C940-299); Black Hills's 1.8 GW in Wyoming (6 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's two phases of "800 MW of new load" (3 November 2026), by Q7's default. Right among the drops: NorthWestern's "Avista's 222 MW share of Colstrip Units 3 & 4" (10-K of 12 February 2026), generation; FirstEnergy's footnote "Detailed Load Studies (DLS) / Conceptual Load Studies (CLS) greater than 500 MWs" (27 October 2026), a threshold; Exelon's "Pipeline of 19+ GW(2) of large load" (4 November 2025), whose figure chain 900's reader takes.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,096 reads.

## 04:32 UTC

- **C940-604, eye read 346, drawn with `--fewest` (table138, seed 94346; `runs/c940/eye346/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 7 Known limits, 5 not sure: Q4 4 (NorthWestern's 10-Q "development agreements" of 30 April and 30 July 2026, its slide's "Letter of Intent + Development Agreement" read under agreement of 10 November 2025, and its "Development Agreement" slide row of 6 November 2026) and Q6 1 (AES's "310 MW retail supply agreement" in the 8-K of 1 August 2024). The 7 Known limits are each listed: the merger deck's FPL 8 GW with no state in the NextEra copy (18 May 2026); Oncor's request chart of 3 March 2025 ("Utility: 73 Requests totaling 3 GW"); FirstEnergy's OH +30,000MW (8 November 2024); Black Hills's slide "3 GW+ of data center load requests" with WY (5 November 2025); CenterPoint's category mix ~5 GW and its 10-Q 10 GW of base load read asked (27 October 2026); CMS Energy's pipeline chart (900 MW, 30 October 2025).
  - Right, read in full: PSE&G's release "These inquiries grew to over 9,400 megawatts as of June 30, 2025" (5 August 2025), not the listed slides; FirstEnergy's release of 27 October 2026 with its ~4 GW of active negotiations; NextEra's copy of "more than 130 GW" (18 May 2026); CenterPoint's "2030E load growth totals 14 GWs" (27 October 2026), TX; AES's "in advanced negotiations for up to another 3 GW over the next 12 months" (1 August 2024).
  - Dropped, read blind: 60 of 60 as settled, all 60 right. Among them: Black Hills's "Battery storage for Colorado emission reduction requirements (50 MW in 2027)" and its repeat of 600 MW (4 February 2026); NorthWestern's "$300M (131MW) South Dakota natural gas project" and its repeat of the Quantica "500+ megawatt data center" (12 February 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 19,036 reads.

## 04:31 UTC

- **C940-603, eye read 345, drawn with `--fewest` (table138, seed 94345; `runs/c940/eye345/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 9 Known limits, 5 not sure (Q4 5: NorthWestern's "Development Agreement" slide rows of 18 May 2026, two, and 9 September 2026, two, and its 10-Q "development agreements" of 30 July 2026). The 9 Known limits are each listed: Oncor's Oil + Gas 5 GW "Potential" (5 November 2026); WEC Energy Group's I-94 copies with no state (2.1 GW, 5 December 2025; 2.6 GW, 3 August and 4 September 2026), its "Adding 500 MW" (6 February and 1 April 2026) and its Port Washington copy with no state (7 November 2025); Alliant's "electric service agreement (ESA) for 900 megawatts for the QTS Madison site" (7 November 2025); CMS Energy's Corning "~100 MW b signed in" 2025 in the deck of 28 April 2026.
  - Right, read in full: DTE's "3-4 GW of additional pipeline opportunities" (6 November 2026), the upper figure taken; NorthWestern's 10-Q "growth of up to 1,100 megawatts or more by 2030" (30 October 2025); Idaho Power's "approximately 2,000 MW of potential customer interest" (17 February 2022); CenterPoint's "10 gigawatts of new industrial load" (23 April 2026), TX.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, by Q7's default: Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025) and of ITC's two phases of "800 MW of new load" (3 November 2026). Right among the drops: two copies of Fortis's report of TEP's ~300 MW (1 August 2025), Q7's exception; FirstEnergy's bare "YE25: +5.0 GW vs." (27 October 2026); Dominion's "Assumes 200 MW renewable project" (18 May 2026), a hypothetical; Oncor's footnote "The "at least 38 GW" identified is as of 2/20/2026" (26 February 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,976 reads.

## 04:30 UTC

- **C940-602, eye read 344, drawn with `--fewest` (table138, seed 94344; `runs/c940/eye344/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 41 right, 13 Known limits, 6 not sure: Q4 5 (NorthWestern's "Development Agreement" slide rows of 18 May, 27 May, 2 June and 6 November 2026, and its 10-Q "remaining development agreements" of 5 November 2026) and Q6 1 (AES's "310 MW retail supply agreement to support data centers throughout Ohio" in the 10-Q of 1 August 2024). The 13 Known limits are each listed: NorthWestern's slides with no state (5 June 2025 and 3 September 2025); WEC Energy Group's Port Washington copy with no state (11 May 2026), its Vantage copies with no state (7 November 2025 and 1 April 2026) and its Cloverleaf 1,000 MW (4 April 2025); CenterPoint's 57 GW of Houston with no state (29 September 2025); Oncor's slides of 6 August 2024 (25 GW) and its 2.6 GW of 2 April 2024; Black Hills's option to 75 MW (3 August 2022); CMS Energy's pipeline chart (2 GW and 5 GW, 30 October 2025); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026).
  - Right, read in full: ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026), kept; PG&E's "Large load beyond initial 1.8 GWs" (22 October 2026); Oncor's Hutto "proposed 300 MW data center" (3 March 2025) and its "overall interconnection queue increases to 298 GW" (6 August 2026); Pinnacle West's "~4.9GW Not Yet Served" (3 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (4 November 2025), by Q7's default. Right among the drops: two copies of Fortis's report of TEP's ~300 MW (1 August 2025), Q7's exception; PSEG's Salem "Capacity uprate potential ... of nearly 200 MW" (4 August 2026); PGE's "customer actions reduced electricity demand by ~109 MW" (26 July 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,916 reads.

## 04:29 UTC

- **C940-601, eye read 343, drawn with `--fewest` (table138, seed 94343; `runs/c940/eye343/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 12 February 2026 and 18 May 2026). The 8 Known limits are each listed: CMS Energy's Corning "~100 MWb signed in 2025" in the deck of 27 October 2026 and Corning's ~660 MW (28 April 2026); Oncor's 137 GW with no state (25 February 2025); WEC Energy Group's 10-Q 2.2 GW with no state (4 August 2026), its Cloverleaf 1,000 MW (3 March 2025) and its Port Washington copy with no state (4 August 2025); NorthWestern's slide with no state (3 September 2025); CenterPoint's ~2.5 GW "Under Construction" of Houston with no state (19 February 2026).
  - Right, read in full: NorthWestern's "Letter of Intent + Development Agreement" rows read asked (9 December 2025 and 12 February 2026); Oncor's active requests table row "Manufacturing 29 5 GW" (5 November 2025) and its "over 40 gigawatts of potential load" (7 May 2024); FirstEnergy's OH "2024 Data Center Peak load 160MW+" (8 November 2024).
  - Dropped, read blind: 60 of 60 as settled, all 60 right. Among them: PG&E's deck of 13 February 2025 (5.5 GW and 3.5 GW), whose figures chain 900's reader takes; CenterPoint's "over 17 gigawatts of Batch Zero submissions" (28 July 2026), with no load word beside the figure; ERCOT's transmission projects "supporting approximately 16 GW of new electric demand" (6 August 2026), what transmission can carry.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,856 reads.

## 04:21 UTC

- **C940-600, eye read 342, drawn with `--fewest` (table138, seed 94342; `runs/c940/eye342/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 9 September 2026). The 8 Known limits are each listed: WEC Energy Group's Vantage copies with no state (6 February 2026 and 2 March 2026); CMS Energy's "100 MW signed YTD" (30 October 2025); DTE's ~4 GW "discussions" (28 September 2026); CenterPoint's Houston figures with no state, 60 GW (23 October 2025), ~4.2 GW (23 April 2026) and 7.5 GW (19 February 2026); the merger slide's 51 GW (18 May 2026).
  - Right, read in full: the Dominion copy's "29.5 GW" with no state (18 May 2026); FirstEnergy's PA "9 large load studies >500MW in 2024 estimated at +8,800MW" (8 November 2024) and its "2035F Contracted demand of 4.3 GW" (28 April 2026); Oncor's "approximately 82 gigawatts of the potential load" (6 November 2024); Exelon's list item "IL: ComEd Announces New TSAs of 6.5+ GW" (12 February 2026); CenterPoint's release "expecting 8 gigawatts of data center load to be energized by 2029" (23 April 2026), TX, not stated.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits: ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and PG&E's deck of 24 April 2025, "Final Engineering: Load Ramp As of March 2025 1.4 GW" (C940-222). Right among the drops: AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024), a power sale; FirstEnergy's "Total (pipeline + contracted) data center demand of 24.8 GW" and "WV data center demand (contracted + pipeline) increased to 4.3 GW in July" (28 July 2026), totals of two stages.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,796 reads.

## 04:20 UTC

- **C940-599, eye read 341, drawn with `--fewest` (table138, seed 94341; `runs/c940/eye341/`), both sides read blind (`close.out`): one first-pass slip, no change.**
  - Kept, first pass: 59 of 60 as settled. The slip, K28 (c925:0135840eb8d18ca2): Oncor's "approximately 24 GW of large load has been classified as base load" (5 November 2026), read asked, which the list holds as a Known limit (C940-316); the first pass called it right without reading the row in full. Of the first passes that drew this row on table138, eye134 and this one said right and 16 (eye142 to eye331) said Known limits; eye80, eye84, eye91 and eye98 drew it before first-pass files were kept.
  - After the full read: 48 right, 9 Known limits, 3 not sure (Q4 1, NorthWestern's "Development Agreement" slide row of 2 June 2026; Q5 1, NextEra's "approximately 16.5 GW" of 21 October 2026; Q6 1, AES's "310 MW of retail supply to support data centers throughout Ohio" in the 10-K of 11 March 2025). The 9 Known limits are each listed: Oncor's 24 GW and its 27 GW of base load read asked (5 November 2026; "consisting of approximately 27 gigawatts of base load", 6 August 2026) and its request chart of 3 March 2025 (4 GW); CMS Energy's pipeline chart (2 GW, 28 April 2026); WEC Energy Group's "Demand Update" 2.6 GW (2 March 2026) and its Vantage copy with no state (11 May 2026); CenterPoint's ~5 GW "Firmly Committed" with no state (19 February 2026) and its cumulative energization chart's 8 GW (27 October 2026); NorthWestern's slide with no state (3 September 2025).
  - Right, read in full: FirstEnergy's "Up to 5.6 GW" of contracted demand (1 June 2026); Black Hills's release "expanding our data center load pipeline to more than 3 GW" (5 November 2025), with no state; DTE's 3 GW of recent discussions (5 December 2025); AES Ohio's "2.1 GW of data center growth" (11 March 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's substation "to support 300 megawatts ("MW") of load growth for the first data center at the Big Cedar Industrial Center" (6 May 2026), by Q7's default. Right among the drops: PPL's land sites "capable of supporting 8 GW to 14 GW of new generation capacity" (7 August 2026); PPL's "If all 13 GW come online, PPL estimates a 6 GW generation shortfall" (17 July 2025); CenterPoint's bare "~14GWs" (28 July 2026); NextEra's "Assumes 5,000 MW project" (18 May 2026), a hypothetical.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,736 reads.

## 04:19 UTC

- **C940-598, eye read 340, drawn with `--fewest` (table138, seed 94340; `runs/c940/eye340/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 8 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 18 May 2026 and 2 June 2026, two). The 8 Known limits are each listed: AES Indiana's 390 MW (5 May 2026); CMS Energy's "450 MW Online" (28 April 2026), its pipeline chart (2 GW, 28 July 2026) and its ~200 MW of 2022 (27 October 2022); FirstEnergy's 19 GW (27 October 2026); WEC Energy Group's Port Washington copies with no state (2 September 2025 and 6 February 2026) and its I-94 2.6 GW with no state (11 May 2026).
  - Right, read in full: FirstEnergy's state pages of 8 November 2024, PA "2024 Data Center Peak load 160MW+" and NJ "4 large load studies >500MW in 2024 estimated at +2,700MW", and its 10-Q "active negotiations" ~4 GW (28 October 2026); PPL's "over 60 gigawatts (GW) of potential projects" in Pennsylvania (17 July 2025); Exelon's IL slide of 30 July 2026.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits: PSE&G's 9,400 MW slides (5 August 2025, C940-291) and Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: Fortis's report of the ACC's approval of TEP's "Energy Supply Agreement for approximately 300 megawatts" (12 February 2026), Q7's exception; NextEra Energy Resources' "adding 3.2 gigawatts (GW) to its backlog, including over 1 GW serving hyperscalers" (23 July 2025), a generation backlog; CenterPoint's "current interconnection queue is up ~7GWs since the end of 2024" (24 April 2025), a change.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,676 reads.

## 04:18 UTC

- **C940-597, the quote probe run over items C940-586 to C940-596 (`runs/c940/probe_ids/review_quotes.py --first 586 --last 596`, `runs/c940/probe_ids/review_quotes_586_596.out`): 123 quotes, 121 found in the extract; nothing to mend.** The 2 not found are quotes of settled bases, not of filings, and each is in `docs/state/c940/settled_verdicts.csv` as quoted: "the 5 GW of 5 November 2026 takes the next label's 'Potential'" (C940-586) and "FirstEnergy's ~4 GW, C940-280" (C940-590).

## 04:17 UTC

- **C940-596, eye read 339, drawn with `--fewest` (table138, seed 94339; `runs/c940/eye339/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 53 right, 4 Known limits, 3 not sure: Q4 2 (NorthWestern's 10-Q "remaining development agreements", 5 November 2026, and its slide's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026) and Q6 1 (AES's "310 MW of retail supply to support data centers throughout Ohio" in the 10-K of 11 March 2025). The 4 Known limits are each listed: Oncor's 27 GW of base load in the slide copy of 6 August 2026, read asked; CMS Energy's pipeline chart (2 GW, 28 April 2026) and its "450 MW Online" (30 October 2025); WEC Energy Group's 10-Q 2.2 GW with no state (30 October 2026).
  - Right, read in full: Oncor's active requests table row "Oil + Gas 114 4 GW" (26 February 2026) and the same table's 4 GW row of 5 November 2025; Ameren Missouri's IRP "6 to 9 GW by 2045" (28 September 2026); Dominion's copy of "8 GW of large load at FPL through 2032" (18 May 2026), FL; Evergy's ESAs "approximately 2,600 MWs" (6 August 2026), with no state; PG&E's "Energized first 40 MW data center under historic San Jose Implementation Agreement" (12 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits: ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: Oncor's transmission projects "expected to support approximately 14 gigawatts of new large load" (26 February 2026), what transmission can carry; PNM's "two 150 MW ESAs" (9 May 2025) and "Two 150 MW ESAs" (the 10-K of 28 February 2025), with no load word beside the figure; FirstEnergy's "+500 MW since 1Q26 +1,350 MW since 1Q26" (1 June 2026), changes from earlier figures.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,616 reads.

## 04:16 UTC

- **C940-595, eye read 338, drawn with `--fewest` (table138, seed 94338; `runs/c940/eye338/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 8 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 18 May 2026, 2 June 2026 and 9 September 2026, two). The 8 Known limits are each listed: NorthWestern's slides with no state, of 5 June 2025 (two) and 3 September 2025 (two); CMS Energy's pipeline chart (2 GW, 30 October 2025); Oncor's slides of 6 August 2024 (25 GW); CenterPoint's 7.5 GW of Houston with no state (23 April 2026); DTE's ~4 GW "discussions" (5 November 2026).
  - Right, read in full: AEP's "over 20 gigawatts of new power demand we expect by the end of the decade" (6 May 2025), with no state; FirstEnergy's "2035F Contracted demand of 4.3 GW" (28 April 2026), its WV "Advancing discussions with 3 GW of potential load" (27 October 2026), its "~13GWs of data center demand in the pipeline" beside the pipeline table (17 February 2026) and its "2024 Data Center Peak load 70MW+" (8 November 2024); TEP's own 10-K row of ~300 MW (12 February 2026), which Q7 does not touch.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits: PG&E's deck of 24 April 2025, "Final Engineering: Load Ramp As of March 2025 1.4 GW" (C940-222); Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default; ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026). Right among the drops: CenterPoint's footnote "approximately 12 GWs of new large load requests" (27 October 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,556 reads.

## 04:15 UTC

- **C940-594, eye read 337, drawn with `--fewest` (table138, seed 94337; `runs/c940/eye337/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 43 right, 12 Known limits, 5 not sure (Q4 5: NorthWestern's "Development Agreement" slide rows of 9 December 2025, 12 February 2026, 27 May 2026, 2 June 2026 and 9 September 2026). The 12 Known limits are each listed: AES Indiana's 390 MW (3 November 2026); WEC Energy Group's Cloverleaf 1,000 MW (3 March 2025), its copies with no state (Vantage, 7 November 2025; I-94 2.6 GW, 1 June 2026) and its "Demand Update" 2.6 GW (1 April 2026); Oncor's base load read asked, 24 GW (5 November 2026) and 27 GW (6 August 2026), and its slides of 6 August 2024 (15 GW); FirstEnergy's ~4 GW of the deck of 27 October 2026 ("Pipeline demand at 19 GW; in active contract negotiations with ~4 GW") and its +17,500MW (8 November 2024); CenterPoint's 10 GW of Houston with no state (19 February 2026); Black Hills's 3 GW in the slides of 4 February 2026.
  - Right, read in full: Black Hills's "large-load demand pipeline of more than 3 GW in Wyoming" (5 August 2026); Oncor's active requests table row "Non-Data Center Load Manufacturing 32 6 GW" (26 February 2026); FirstEnergy's "Over 7GWs of projected data center demand through 2033" (8 November 2024); WEC Energy Group's Vantage 1.3 GW of 4 September 2026 with WI named; the NextEra copy of "11.1 GW under Construction Letter of Authorization" (18 May 2026), another company's, with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026). Right among the drops: Black Hills's "data center pipeline of more than 3 GW, including 600 MW in five-year plan" (4 February 2026), a repeat of the same figures in the same document; DTE's "In advanced discussions with multiple Hyperscalers for over 3 GW of new load" (29 July 2025), a repeat.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,496 reads.

## 04:13 UTC

- **C940-593, eye read 336, drawn with `--fewest` (table138, seed 94336; `runs/c940/eye336/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 45 right, 11 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 18 May 2026, two, 9 September 2026 and 6 November 2026). The 11 Known limits are each listed: WEC Energy Group's Port Washington copies with no state (7 November 2025 and 1 April 2026) and its footnote "Microsoft/SE WI 3,200 MW" (4 December 2026); CenterPoint's 10-Q 10 GW of base load read asked (27 October 2026), its Houston figures with no state, ~5 GW "Firmly Committed" (19 February 2026) and 12.2 GW in the deck of 23 April 2026, and its cumulative energization chart's 3 GW (27 October 2026); NorthWestern's slide with no state (3 September 2025); Black Hills's release "Our pipeline exceeds 3 GW" (4 February 2026), WY; PPL's 2,000 MW (28 February 2025); DTE's ~4 GW "discussions" (30 April 2026).
  - Right, read in full: Black Hills's 600 MW of the same release (4 February 2026), with no state; Oncor's 137 GW in its copy of 3 March 2025 with TX; PG&E's "Evaluating 10+ GWs of pre-application interest" (23 April 2026); Exelon's "18 GW Commitments with Customer Protections" (12 February 2026); the merger slide's 21 GW, read another body's and asked since mend 116 (C940-299).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default, and ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026). Right among the drops: two sentences of Fortis's report of TEP's ~300 MW (1 August 2025), "an agreement to provide ~300 MW to a data center" and "requiring potential power demand of approximately 300 MW", Q7's exception; FirstEnergy's decks of 23 April and 22 October 2025, whose figures chain 900's reader takes.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,436 reads.

## 04:12 UTC

- **C940-592, eye read 335, drawn with `--fewest` (table138, seed 94335; `runs/c940/eye335/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 13 Known limits, 1 not sure (Q4 1: NorthWestern's "Development Agreement" slide row of 27 May 2026). The 13 Known limits are each listed: WEC Energy Group's copies with no state (Port Washington, 25 June 2025, 4 August 2025, 6 February 2026 and 2 March 2026; Vantage, 5 December 2025 and 1 April 2026; I-94 2.1 GW, 7 November 2025; Cloverleaf 1,000 MW, 16 May 2025); CMS's pipeline chart 5 GW (30 October 2025) and its ~200 MW of 2022 (27 October 2022); Oncor's slides of 6 August 2024 (24 GW); AES Indiana's 390 MW (5 May 2026); NorthWestern's slide with no state (3 September 2025).
  - Right, read in full: Oncor's active requests table of 5 November 2025, "Utility + Government 93 3" GW; NorthWestern's 10-Q letters of intent "with growth of up to 1,100 megawatts or more by 2030" (30 October 2025); ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026); FirstEnergy's "expect 1.5 GW to be contracted in the next two weeks" (28 July 2026); CenterPoint's "expecting 8 gigawatts of data" center load (23 April 2026), not stated, TX from the filer.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default, and PG&E's deck of 24 April 2025 (1.4 GW), outside chain 900's table (C940-222). Right among the drops: Fortis's report of TEP's ~300 MW (1 August 2025), Q7's exception; ERCOT's forecast "over 150,000 MW of peak summer demand for 2030" in Sempra's 10-K (25 February 2025), a peak; WEC's Renewable Pathway Pilot "for up to 125 MWs at WE and 40 MWs at WPS" (22 February 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,376 reads.

## 04:11 UTC

- **C940-591, the first-pass probe run again to eye read 334 (`runs/c940/probe_ids/firstpass_misses.py`, `firstpass_misses138e.out`): no change.**
  - 223 eye reads with a first pass (eye107 to eye334), 13,351 row reads: 13,117 as settled today (98.2%), and 98.3% as the verdicts stood at each read. C940-564's run, to eye310, gave 98.1% and 98.2%.
  - The 24 reads since (eye311 to eye334, 1,440 row reads) differ from the settled verdict in 5 row reads at close (99.7% as settled), each named in its item: four listed Known limits the first pass took as right, Oncor's 27 GW of base load of 6 August 2026 (eye317 K42, C940-571), CenterPoint's 10 GW of Houston of 19 February 2026 (eye321 K28, C940-576), Oncor's 5 GW that takes the next label's "Potential" (eye330 K42, C940-586) and Oncor's 2.6 GW of 2 April 2024 (eye332 K48, C940-588); and one right row the first pass took as listed, FirstEnergy's release 4 GW of 27 October 2026 (eye334 K55, C940-590).
  - By settled verdict: Known limits 167 differing of 2,358 row reads (7.1%), right 61 of 10,160 (0.6%), not sure 6 of 833 (0.7%). As in C940-564, the first pass misses on Known limits, not on right rows.
  - The rows a first pass missed most often are each a listed Known limit, the same as at C940-564: Black Hills's 3 GW of 4 February 2026, release and slides (9 of 18 reads and 6 of 19); Oncor's 5 GW of 5 November 2026 that takes the next label's "Potential" (6 of 18); Oncor's request chart row of 3 March 2025, 3 GW (6 of 19); CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026 (5 of 13); Oncor's 27 GW of 6 August 2026 read asked (5 of 18). Of the 751 rows, 125 were read differently by a first pass at least once and 55 at least twice (53 at C940-564; the two new are FirstEnergy's release 4 GW of 27 October 2026, 2 of 15, and the other copy of Oncor's 27 GW of 6 August 2026, 2 of 15).
  - Settled verdicts that changed after a read are the same 27 row reads as in C940-502's, C940-549's and C940-564's runs (right to Known limits: 7 first passes as now, 18 as then, 2 other): no verdict has changed since.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 04:10 UTC

- **C940-590, eye read 334, drawn with `--fewest` (table138, seed 94334; `runs/c940/eye334/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one slip, K55, is a right row read as a listed Known limit: FirstEnergy's release of 27 October 2026, "is in active negotiations for approximately 4 gigawatts of additional load", whose 4 GW reads its own sentence's "negotiations". The listed limit is the deck's ~4 GW of the same day, another row ("FirstEnergy's ~4 GW, C940-280" in its settled basis). Of the first passes that drew this row, the 13 of eye reads 119, 133, 174, 176, 211, 216, 261, 262, 276, 286, 297, 307 and 325 took it as right and that of eye read 172 as listed (eye reads 67, 69, 76, 79, 82, 83 and 89 kept no first-pass file).
  - After the full read: 49 right, 9 Known limits, 2 not sure (Q4 1: NorthWestern's "Development Agreement" slide row of 18 May 2026; Q5 1: NextEra's 16.5 GW, 21 October 2026). The 9 Known limits are each listed: WEC Energy Group's Port Washington copies with no state (5 December 2025 and 1 June 2026) and its "Adding 500 MW" (1 April 2026); Oncor's 19 GW "Eligible" (5 November 2026) and its request chart of 3 March 2025 (8 GW); FirstEnergy's ~95 GW (30 July 2025); CMS's "450 MW Online" and Corning's ~660 MW (28 April 2026); CenterPoint's cumulative energization chart's 3 GW with TX (28 July 2026).
  - Right, read in full: DTE's "Multiple other co-locator data center opportunities for an additional 3-4 GW of new load" (30 October 2025), the upper figure taken; CenterPoint's "~14 GWs of new large load requests expected to be eligible for base load or studied load" (28 July 2026), TX; Oncor's 137 GW of 25 February 2025 in its copy with TX, not the listed copy with no state.
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's "we now have clear line of sight to 12.2 gigawatts of firmly committed industrial load" (23 April 2026), a repeat of the same figure in the same document.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,316 reads.

## 04:08 UTC

- **C940-589, eye read 333, drawn with `--fewest` (table138, seed 94333; `runs/c940/eye333/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 27 May 2026, two, and 9 September 2026; Q6 1: the 10-Q copy of AES's "A 310 MW retail supply agreement to support data centers throughout Ohio", 1 August 2024). The 9 Known limits are each listed: WEC Energy Group's 10-Q 2.2 GW with no state (30 October 2026) and its copies with no state (Vantage, 6 February 2026; I-94 2.1 GW, 5 December 2025); DTE's ~4 GW "discussions" (15 May 2026); CMS's pipeline chart 900 MW and its "100 MW signed YTD" (30 October 2025); CenterPoint's 8 GW of Houston with no state in the deck of 23 April 2026; Oncor's request chart of 3 March 2025 (4 GW, continuing "Utility: 73 Requests totaling 3 GW"); NorthWestern's slide with no state (3 September 2025).
  - Right, read in full: FirstEnergy's "West Virginia demand up 137% to 4.3 GW" (28 July 2026); Black Hills's "additional load requests of 2.5 GW+" (5 November 2025), with no state; NorthWestern's "Letter of Intent + Development Agreement" row of 9 December 2025 read asked; Exelon's list item "IL: Tract plans for 1GW Data Center" (30 July and 30 October 2026, two copies), IL from the item's state label.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's second site, "500 MW to 700 MW" (1 August 2025), by Q7's default. Right among the drops: CenterPoint's "over 17 gigawatts of Batch Zero submissions, of which approximately 14 gigawatts are expected to be eligible" (28 July 2026), the release's rows given elsewhere; Oncor's transmission projects "expected to support approximately 14 gigawatts of new large load" (26 February 2026); PGE's "customer actions reduced electricity demand by ~109 MW" (26 July 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,256 reads.

## 04:07 UTC

- **C940-588, eye read 332, drawn with `--fewest` (table138, seed 94332; `runs/c940/eye332/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one slip, K48, is a listed Known limit read right: Oncor's slide of 2 April 2024, whose columns run together in the extract ("Facilities in queue range in ... size from 300 MW to 2.6 GW"), so the 2.6 GW, the top of a range of facility sizes, is read as a queue's (Oncor's slides of 2 April and 6 August 2024 in its settled basis). The first pass did not read the row in full. Of the first passes that drew it, those of eye reads 141, 148 and 204 took it as right and the 15 of eye reads 119, 129, 187, 191, 199, 225, 247, 249, 261, 264, 274, 290, 300, 310 and 318 took it as listed (eye reads 56, 83, 91, 97 and 105 kept no first-pass file).
  - After the full read: 43 right, 14 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 2 June and 6 November 2026 and its 10-Q "development agreements" row of 1,500 MW, 30 July 2026). The other 13 Known limits are each listed: Black Hills's 2022 "option to expand service to up to 75 megawatts" (3 August 2022); Oncor's 137 GW with no state (25 February 2025); the merger deck's FPL 8 GW with no state in the NextEra copy, its 15 GW in VA and its 51 GW (18 May 2026); CenterPoint's category mix 5 GW (27 October 2026), its cumulative energization chart's 13 GW (28 July 2026) and its 60 GW with no state (23 October 2025); NorthWestern's slides with no state (5 June 2025, two); FirstEnergy's 19 GW (27 October 2026); WEC Energy Group's Cloverleaf 1,000 MW (7 February 2025) and its "Adding 500 MW" (2 March 2026).
  - Right, read in full: PG&E's "Large load beyond initial 1.8 GWs" (22 October 2026); NorthWestern's Quantica "175MW growing to 500MW+ by 2030" under "Letter of Intent" (12 February 2026); WEC Energy Group's Port Washington 3.5 GW with WI (4 September 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of the ACC's approval of an "Energy Supply Agreement for approximately 300 megawatts" (12 February 2026), Q7's exception; CenterPoint's "current interconnection queue is up ~6GWs since the 2025 first quarter earnings call" (24 July 2025), a change from an earlier figure; PNM's application "seeking approval of two 150 MW ESAs" (9 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,196 reads.

## 04:06 UTC

- **C940-587, eye read 331, drawn with `--fewest` (table138, seed 94331; `runs/c940/eye331/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 11 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 10 November 2025 and 2 June 2026). The 11 Known limits are each listed: CenterPoint's 12 GW of Houston with no state (23 April 2026), its category mix ~10 GW (27 October 2026) and its cumulative energization chart's 4 GW with TX (28 July 2026); Oncor's base load read asked, "approximately 27 gigawatts of base load" (6 August 2026) and "approximately 24 GW of large load has been classified as base load" (5 November 2026), and its 14 GW "Eligible" (5 November 2026); AES's 10-Q sub-bullet of 1.2 GW (1 August 2024); Alliant's ESA "for 900 megawatts for the QTS Madison site" (7 November 2025); WEC Energy Group's Vantage copy with no state (11 May 2026), its "Demand Update" 2.6 GW (6 February 2026) and its 10-Q 2.2 GW with no state (4 August 2026).
  - Right, read in full: AES's "in advanced negotiations for up to another 3 GW over the next 12 months" (1 August 2024); FirstEnergy's "Since April, contracted 2.1 GW of new demand" (28 July 2026); Oncor's "Transmission-Only Counties to increase demand ~4x to more ... than 26 GW by 2040" (2 April 2024), the slide's columns run together in the extract; the NextEra copy of "Dominion VA includes 10.4 GW under Electric Service Agreements" (18 May 2026), another company's, with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, PG&E's deck of 24 April 2025 (1.4 GW), outside chain 900's table (C940-222). Right among the drops: CenterPoint's footnote on "connecting 10 gigawatts of new industrial load to the existing ERCOT system" (23 April 2026), a customer benefit worked out from it; PG&E's deck of 13 February 2025, whose pipeline figures chain 900's table gives.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,136 reads.

## 03:57 UTC

- **C940-586, eye read 330, drawn with `--fewest` (table138, seed 94330; `runs/c940/eye330/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one slip, K42, is a listed Known limit read right: Oncor's slide of non-data center demand (5 November 2026), whose text runs "Oil + Gas 5 GW Potential increase to current", so the 5 GW takes the next label's "Potential" as its stage ("the 5 GW of 5 November 2026 takes the next label's 'Potential'" in its settled basis). The first pass did not read the row in full. Of the first passes that drew it, those of eye reads 114, 125, 136, 160 and 210 took it as right and the 12 of eye reads 190, 212, 220, 248, 249, 260, 268, 274, 289, 302, 306 and 318 took it as listed (eye reads 80, 89, 97 and 98 kept no first-pass file).
  - After the full read: 41 right, 15 Known limits, 4 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 18 May and 2 June 2026, two; Q6 1: AES's "A 310 MW retail supply agreement to support data centers throughout Ohio" of 1 August 2024). The other 14 Known limits are each listed: CMS's pipeline chart 5 GW (28 April 2026); the merger deck's 130 GW template in its Dominion VA copy (18 May 2026); WEC Energy Group's footnotes "Microsoft/SE WI 3,200 MW" (6 November 2026) and "Oracle 1,300 MW" (4 December 2026), its "Demand Update" 2.6 GW (2 March 2026), its "Adding 500 MW" (6 February 2026) and its Vantage copy with no state (2 March 2026); Black Hills's "3 GW+ of data center load requests" on the slide that takes WY from "Ready Wyoming" (5 November 2025); CenterPoint's Houston figures with no state, 3.5 GW and ~4.2 GW (23 April 2026), and its cumulative energization chart's 11 GW (27 October 2026); FirstEnergy's 14,365 MW (30 July 2025); Oncor's request chart of 3 March 2025 (3 GW); DTE's ~4 GW "discussions" (28 September 2026).
  - Right, read in full: Oncor's "5.2 gigawatts of medium load forecast data" (7 May 2026), not stated by the method (mend 52, C940-72); FirstEnergy's 10-Q "in active negotiations concerning approximately 4 GWs of additional load" (28 October 2026); its "11+ GWs beyond 2029" (30 July 2025); Dominion's "over 8,500MW (not shown) of requests for detailed engineering" (1 March 2024).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, two copies of Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: TXNM's "Two 150 MW ESAs" (28 February 2025); AEP's Indiana tariff row "New load of 150 MW or more/70 MW for individual site" (30 July 2025), a threshold.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,076 reads.

## 03:55 UTC

- **C940-585, C940-575's probe of the quotations run again over items C940-576 to C940-584 (`runs/c940/probe_ids/review_quotes_576_584.out`): no misquote; nothing mended; no verdict, row or table changed.**
  - 91 quotations, 87 found as written in the extract. The 4 others: C940-576 quotes this page's own Known limits list ("decks and releases of 29 September 2025 to 23 April 2026 (12 rows, C940-229, C940-315)", found there word for word); C940-579, C940-583 and C940-584 quote CMS's Corning line "~100 MW signed in 2025" without its footnote mark, as the page's rule says (the decks read "~100 MW b signed in 2025" or "~100 MWb signed in 2025").
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 03:54 UTC

- **C940-584, eye read 329, drawn with `--fewest` (table138, seed 94329; `runs/c940/eye329/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 13 Known limits, 3 not sure (Q4 3: NorthWestern's "Letter of Intent + Development Agreement" row of 12 February 2026 read under agreement, its "Development Agreement" slide row of 9 September 2026 and its 10-Q "development agreements" row of 30 July 2026). The 13 Known limits are each listed: CMS's "450 MW Online" (27 October 2026), Corning's "~100 MW signed in 2025" in the deck of 28 April 2026 and the pipeline chart's 5 GW (28 July 2026); WEC Energy Group's copies with no state (Vantage, 1 June 2026; Port Washington, 2 September 2025 and 11 May 2026; I-94 2.6 GW, 11 May 2026; Cloverleaf 1,000 MW, 4 April 2025) and its footnote "Oracle 1,300 MW" (6 November 2026); CenterPoint's Houston figures with no state, 2.5 GW and 7.5 GW (19 February 2026), its cumulative energization chart's 8 GW (27 October 2026) and its 10-Q's two gigawatts studied read asked (27 October 2026).
  - Right, read in full: CenterPoint's "12 GWs of Batch Zero demand" within "2030E load growth totals 14 GWs" (27 October 2026); Oncor's "Hutto Megasite: 1,400-acre development including proposed 300 MW data center" (3 March 2025); FirstEnergy's "+3,000MW, with +1,200MW under agreement" (8 November 2024); Wyoming Electric's "prospective data center customer seeking to construct a 1.8 GW data center" (6 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: Fortis's report of TEP's agreement "requiring potential power demand of approximately 300 MW" (1 August 2025), Q7's exception; NorthWestern's threshold "for the largest commitments, 50 megawatts or greater" (30 April 2026); TXNM's application with "three ESAs of 100 MW, 100 MW, and 50 MW" (28 February 2025), each with no load word beside it.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 18,016 reads.

## 03:53 UTC

- **C940-583, eye read 328, drawn with `--fewest` (table138, seed 94328; `runs/c940/eye328/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 4: NorthWestern's 10-Q "development agreements" row of 1,500 MW, 30 April 2026, and its "Development Agreement" slide rows of 9 December 2025, 27 May 2026 and 6 November 2026; the last is Quantica's "Study Load: 25 MW ramping to 1,100 MW", the slide's number 25 standing just before it in the text read). The 9 Known limits are each listed: FirstEnergy's +30,000MW in Ohio (8 November 2024); Evergy's letter of intent with Digital Realty for 1.4 GW (5 November 2026); CenterPoint's category mix, ~10 GW (28 July 2026) and ~2 GW (27 October 2026); CMS's pipeline chart 2 GW (28 July 2026) and Corning's "~100 MW signed in 2025" in the deck of 27 October 2026; the merger deck's footnote "130+ GW" (18 May 2026); WEC Energy Group's I-94 2.6 GW with no state (4 September 2026); NorthWestern's slide with no state (3 September 2025).
  - Right, read in full: Exelon's "Q4 large load pipeline of 17+ GW" (31 July 2025), the whole company's with no state; FirstEnergy's Pennsylvania "2024 Data Center Peak load 160MW+" (8 November 2024); DTE's "Multiple other opportunities provide an additional 3-4 GW of new load" (17 February 2026), settled right at C940-316; ComEd's "New TSAs of 6.5+ GW" (30 July 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: the merger deck's footnote "Dominion Energy ESA of 10.4 GW as of March 31, 2026, less ~6 GW coincident demand in forecast through 2032" (18 May 2026), whose 10.4 GW is a row from the deck's own slide; FirstEnergy's "+500 MW since 1Q26 +1,350 MW since 1Q26" (1 June 2026), changes from an earlier figure.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,956 reads.

## 03:52 UTC

- **C940-582, eye read 327, drawn with `--fewest` (table138, seed 94327; `runs/c940/eye327/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 5 Known limits, 7 not sure (Q4 6: NorthWestern's 10-Q "development agreements" rows of 30 April 2026, 150 MW and 1,500 MW, and its "Development Agreement" slide rows of 18 May, 27 May, 2 June and 6 November 2026; Q6 1: AES's "310 MW of retail supply" of 28 February 2025). The 5 Known limits are each listed: CenterPoint's category mix ~2 GW (27 October 2026) and its Houston figures with no state, 7.5 GW (19 February 2026) and 57 GW (29 September 2025); DTE's ~4 GW "discussions" (23 March 2026); CMS's "450 MW Online" (30 October 2025).
  - Right, read in full: FirstEnergy's "Projected data center growth through 2033 of +4,000MW, with +1,100MW under agreement" in Ohio (8 November 2024); Bright Horizon's "data center load pipeline to more than 3 GW" (5 November 2025); Oncor's chart label "Studied Load" in its place for 21 GW (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and PSE&G's slides of 5 August 2025 (9,400 MW, C940-291). FirstEnergy's fragment "YE25: +5.0 GW vs." (27 October 2026) is rightly dropped: no load word stands beside it.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,896 reads.

## 03:51 UTC

- **C940-581, eye read 326, drawn with `--fewest` (table138, seed 94326; `runs/c940/eye326/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3: NorthWestern's "Letter of Intent + Development Agreement" row of 12 February 2026 read under agreement, and its "Development Agreement" slide rows of 2 June and 6 November 2026). The 11 Known limits are each listed: CMS's "450 MW Online" and pipeline chart 2 GW (28 April 2026); NorthWestern's slide with no state (3 September 2025); FirstEnergy's 19 GW (27 October 2026); AES's 10-Q sub-bullet of 1.2 GW (1 August 2024); CenterPoint's 60 GW with no state (23 October 2025), its 10-Q's two gigawatts studied read asked (27 October 2026) and its cumulative energization chart's 13 GW with TX (28 July 2026); WEC Energy Group's 10-Q 2.2 GW with no state (30 October 2026) and its copies with no state (Vantage, 5 December 2025; Port Washington, 25 June 2025).
  - Right, read in full: Oncor's "Utility + Government" 4 GW (5 November 2026), the label right before the figure; CenterPoint's "2030E load growth totals 14 GWs" (27 October 2026), TX; FirstEnergy's "Contracted Demand 7.9 GW" in the deck of 27 October 2026, not its listed ~4 GW; AES's release "Signed agreements to support 1.2 GW of new data center load at US utilities" (1 August 2024), not the 10-Q's sub-bullet.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's 1,600 MW (7 May 2025), by Q7's default. Right among the drops: PPL's "If all 13 GW come online, PPL estimates a 6 GW generation shortfall" (17 July 2025); the merger deck's "Assumes 200 MW renewable project" (18 May 2026), a hypothetical.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,836 reads.

## 03:50 UTC

- **C940-580, eye read 325, drawn with `--fewest` (table138, seed 94325; `runs/c940/eye325/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 11 Known limits, 2 not sure (Q4 1: NorthWestern's "Letter of Intent + Development Agreement" row of 12 February 2026 read under agreement; Q6 1: AES's "310 MW of retail supply" of 28 February 2025). The 11 Known limits are each listed: CenterPoint's 3.5 GW of Houston with no state (23 April 2026) and its cumulative energization chart's 4 GW with TX (28 July 2026); DTE's ~4 GW "discussions" (28 September 2026); CMS's "450 MW Online" (27 October 2026) and "100 MW signed YTD" (30 October 2025); WEC's copies with no state (Port Washington, 4 August 2025; Vantage, 6 February 2026; I-94 2.1 GW, 5 December 2025) and its "Adding 500 MW" (6 February 2026); Oncor's request chart of 3 March 2025 (3 GW "Utility: 73 Requests" and 8 GW).
  - Right, read in full: CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings for Texas residential & commercial customers" (23 April 2026), TX named in the sentence; FirstEnergy's West Virginia pipeline of ~6 GW in the deck of 27 October 2026, WV from its bullet's postal code; the Dominion FL copy of FPL's 8 GW (18 May 2026); Evergy's three amendments "expected to drive ~250 megawatts of incremental load" (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of the ACC's approval of TEP's "Energy Supply Agreement for approximately 300 megawatts" (12 February 2026), Q7's exception; PG&E's "Incremental Load 1,000 MW" in its modelling of customer benefit (25 July and 7 November 2024); PGE's "Group B - 885 MW BESS" (25 October 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,776 reads.

## 03:49 UTC

- **C940-579, eye read 324, drawn with `--fewest` (table138, seed 94324; `runs/c940/eye324/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 45 right, 13 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 18 May 2026). The 13 Known limits are each listed: Black Hills's 3 GW of 4 February 2026, release and slides; CenterPoint's category mix's ~10 GW and its cumulative energization charts' 8 GW and 3 GW (27 October 2026) and 3 GW with TX (28 July 2026), and its deck's 12.2 GW of Houston with no state (23 April 2026); CMS's pipeline chart 5 GW (28 July 2026) and 900 MW (30 October 2025), and Corning's "~100 MW signed in 2025" in the deck of 27 October 2026; WEC's Cloverleaf 1,000 MW (16 May 2025) and its "Demand Update" 2.6 GW (1 April 2026); the merger deck's 130 GW template in the Dominion VA copy (18 May 2026).
  - Right, read in full: Oncor's footnote "Utility: 90 requests totaling 3 GW" (26 February 2026), not the listed request chart of 3 March 2025; WEC's "expecting to add 4.9 GW*" (4 December 2026), WI; Exelon's 17 GW pipeline with no state (31 July 2025); Black Hills's 600 MW of 6 May 2026, with no state.
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of TEP's ~300 MW (1 August 2025), Q7's exception; ERCOT's forecast in Sempra's deck of 7 May 2024 (152 GW in 2030), another body's; NorthWestern's "Avista's 222 MW share of Colstrip Units 3 & 4" (12 February 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,716 reads.

## 03:48 UTC

- **C940-578, eye read 323, drawn with `--fewest` (table138, seed 94323; `runs/c940/eye323/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 43 right, 16 Known limits, 1 not sure (Q4 1: NorthWestern's "Development Agreement" slide row of 6 November 2026). The 16 Known limits are each listed: WEC's footnotes "Microsoft/SE WI 3,200 MW" (6 November and 4 December 2026) and "Oracle 1,300 MW" (4 December 2026), with WI; WEC Energy Group's 10-Q 2.2 GW with no state (4 August 2026); WEC's copies with no state (Port Washington, 11 May 2026; Vantage, 2 March 2026; I-94 2.6 GW, 1 June 2026) and its Cloverleaf "Incremental Data Center Demand" 1,000 MW (3 March 2025); CenterPoint's 10-Q 10 GW of base load read asked (27 October 2026); the merger deck's 51 GW (18 May 2026); AES Indiana's 390 MW (3 November 2026); CMS's pipeline chart 5 GW (30 October 2025); Oncor's 137 GW with no state (25 February 2025); DTE's ~4 GW "discussions" (5 November 2026); NorthWestern's slide with no state (3 September 2025); Alliant's QTS Madison 900 MW (7 November 2025).
  - Right, read in full: the merger slide's 132 GW, another body's, asked (C940-299); FirstEnergy's "Projected data center growth through 2033 of +3,000MW" (8 November 2024), not its "+17,500MW" beside it; PG&E's "Large load beyond initial 1.8 GWs" among work delayed or deferred (22 October 2026), CA, not stated; PSE&G's release "These inquiries grew to over 9,400 megawatts as of June 30, 2025" (5 August 2025), the row its slides of the same day drop.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each listed: PSE&G's slides of 5 August 2025, which run two columns together so the 9,400 MW is dropped there (C940-291); Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: PG&E's deck of 13 February 2025, whose pipeline figures chain 900's table gives; Exelon's Maryland slide of 1 May 2025, its 3 GW of generation and its storage.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,656 reads.

## 03:47 UTC

- **C940-577, eye read 322, drawn with `--fewest` (table138, seed 94322; `runs/c940/eye322/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 43 right, 13 Known limits, 4 not sure (Q5 1: NextEra's 16.5 GW of 21 October 2026; Q4 3: NorthWestern's "Development Agreement" slide rows of 9 December 2025, 18 May and 9 September 2026). The 13 Known limits are each listed: Oncor's slides of 6 August 2024 (15 GW and 25 GW) and its 24 GW of base load read asked (5 November 2026); FirstEnergy's 14,365 MW (30 July 2025) and "+17,500MW" (8 November 2024); Black Hills's option to 75 MW (3 August 2022; its 45 MW crypto in the same text is right); CenterPoint's 8 GW of Houston with no state (23 April 2026); WEC's Port Washington copies with no state (7 November 2025, 1 April and 1 June 2026) and its "Adding 500 MW" (1 April 2026); NorthWestern's slide with no state (3 September 2025); PPL's 2,000 MW (28 February 2025).
  - Right, read in full: CenterPoint's release of 23 April 2026, "expecting 8 gigawatts of data center load to be energized by 2029", TX from the filer and not stated, while the deck's 8 GW of the same day with no state is the listed one; WEC's footnote's "400 MW of additional growth" (6 November 2026), not one of the two listed footnote figures; FirstEnergy's 5,600 MW contracted (1 June 2026) and its 11 GW pipeline (30 July 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's two phases of 800 MW (7 May 2025), by Q7's default. Right among the drops: Fortis's report of TEP's "~300 MW to a data center" (1 August 2025), Q7's exception; NorthWestern's "Puget's 592 MW of additional Colstrip capacity" (10 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,596 reads.

## 03:45 UTC

- **C940-576, eye read 321, drawn with `--fewest` (table138, seed 94321; `runs/c940/eye321/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one slip, K28, is a listed Known limit read right: CenterPoint's "Today, we're updating our projections that we will deliver 10 gigawatts of new load by the end of 2029, two full years ahead of our previous forecasts." (19 February 2026), one of its figures of Houston whose text read before names only Houston, so no state ("decks and releases of 29 September 2025 to 23 April 2026 (12 rows, C940-229, C940-315)" in the Known limits list). The sentence itself names no place, which is why the first pass took it as right; the 12 first passes that drew it from eye read 136 to eye read 218 took it as listed (eye reads 118 and 126 took it as right; eye reads 60 to 101 kept no first-pass file).
  - After the full read: 47 right, 11 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 10 November 2025 and 9 September 2026). The other 10 Known limits are each listed: CenterPoint's Houston figures with no state (2.5 GW and 5 GW of 19 February 2026, 7.5 GW of 23 April 2026) and its category mix's 5 GW (27 October 2026); CMS's pipeline chart 5 GW (28 April 2026); WEC's footnote "Oracle 1,300 MW" with WI (6 November 2026), its "Adding 500 MW" (2 March 2026) and its Port Washington copy with no state (6 February 2026); NorthWestern's slide with no state (3 September 2025); FirstEnergy's ~95 GW (30 July 2025).
  - Right, read in full: WEC's 10-Q of 30 October 2026, "we expect up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor through 2031", WI, not the deck's footnote; FirstEnergy's 2035F "Pipeline demand of 14.9 GW" (28 April 2026), its chart's 12,900 MW pipeline (17 February 2026) and its "expect 1.5 GW to be contracted in the next two weeks" (28 July 2026); the merger slide's 21 GW, another body's, asked (C940-299).
  - Dropped, read blind: 60 of 60 as settled, all right; among them the merger deck's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" (18 May 2026), fleet sizes; AES's national "up to 90 GW by 2030" (11 March 2025); the merger deck's "Assumes 5,000 MW project" (18 May 2026), a hypothetical.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,536 reads.

## 03:44 UTC

- **C940-575, a probe of the quotations in this page's items (`runs/c940/probe_ids/review_quotes.py`, `review_quotes.out` and `review_quotes_297_553.out`): one misquote mended, in two items; no verdict, row or table changed.**
  - The probe takes each double-quoted string of 8 characters or more in the items of a range and looks for it, spaces evened out and "..." read as a gap, in the extract's sentences and contexts (`runs/c925/extract/*.jsonl`). It pairs every quote mark first, short quotes too, so a short quote does not shift the pairs. C940-308's `runs/c940/quote_check.py` checked the whole page and the method note against the raw documents too; this probe looks only in the extract, so a quotation it does not find is read by hand against the page's rule at its head: "footnote marks and bullet characters are left out, "..." marks words left out, and words in square brackets are the review's."
  - Items C940-554 to C940-574: 197 quotations; 193 found as written. Mended: the merger deck's footnote, quoted in C940-550 and C940-555 as "48.5 GW at Dominion Energy, 21 GW at FPL, >60 GW at NEER", is "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" (18 May 2026). Under the page's rule: CMS's Corning "~100 MW signed in 2025" in C940-556 and C940-564 (the decks' "~100 MWb" of 27 October 2026 and "~100 MW b" of 28 April 2026, the "b" a footnote mark); C940-559 kept the mark, quoting the whole chart line, and says so. Left: C940-571's footnote of 26 February 2026, whose own double quotes that item gives as single ones and says so.
  - Items C940-297 to C940-553, read and not mended: 1,089 quotations, 985 found as written. Most of the 104 others quote no document: a field's value ("none named" 7 times), a verdict or a ruling's words, or this page's own terms. The ones that quote a document leave out a footnote mark or number, as the page's rule says: CMS's Corning line (19 times, once "~100 MW signed") and its "~110 MW signed YTD" (9 times, the deck's "~110 MW b signed YTD"); Oncor's request chart of 2025 ("Large Load3", "Government2"). Oncor's "Facilities in queue range in size from 300 MW to 2.6 GW" (2 April 2024) is the slide's two columns read apart; C940-308's run found it in the raw document with the columns run together (`runs/c940/probe_ns/quote_raw.out`).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 03:41 UTC

- **C940-574, eye read 320, drawn with `--fewest` (table138, seed 94320; `runs/c940/eye320/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 52 right, 7 Known limits, 1 not sure (Q4 1: NorthWestern's "Development Agreement" slide row of 9 September 2026). The 7 Known limits are each listed: WEC's "Demand Update" 2.6 GW (6 February and 2 March 2026); Oncor's 19 GW "Eligible" (5 November 2026), its request chart of 3 March 2025 (4 GW) and the slide copy of its 27 GW of base load (6 August 2026), read asked; NorthWestern's slide with no state (3 September 2025); FirstEnergy's ~4 GW of the deck of 27 October 2026.
  - Right, read in full: FirstEnergy's "Advancing discussions with 3 GW of potential load" (27 October 2026), WV named in the sentence; Black Hills's "additional load requests of 2.5 GW+" (5 November 2025), with no state, not the listed WY slide of the same day; CMS's ">1,300 MW of new or expanding load since 2015" (25 July 2024); Oncor's "21 GW has been classified as studied load" (5 November 2026), in study.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's reports of TEP's "full build at the initial site for a total of 600 MW" and its "500 MW to 700 MW at a second site" (both 1 August 2025), by Q7's default. Right among the drops: FirstEnergy's 4.3 GW of the deck of 28 July 2026, a total of two stages (C940-541).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,476 reads.

## 03:40 UTC

- **C940-573, eye read 319, drawn with `--fewest` (table138, seed 94319; `runs/c940/eye319/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 6 Known limits, 6 not sure (Q4 6: NorthWestern's "Development Agreement" slide rows of 12 February, two of 27 May, two of 2 June and 9 September 2026). The 6 Known limits are each listed: CMS's pipeline chart 2 GW (28 July 2026) and Corning's ~660 MW (28 April 2026), chart values read by the words nearest them; WEC's Cloverleaf "Incremental Data Center Demand" 1,000 MW (4 April 2025); CenterPoint's "Eligible as Base Load(2) ~10GWs" (28 July 2026, C940-423) and its cumulative energization chart's 11 GW (27 October 2026); the merger deck's footnote "130+ GW" (18 May 2026).
  - Right, read in full: CenterPoint's "12.2 gigawatts of firmly committed industrial load at Houston Electric" (23 April 2026), TX from the named company's one state; the Vantage slide of 4 December 2026, whose WI comes from the state commission the sentence names; NorthWestern's "Letter of Intent + Development Agreement" row of 12 February 2026, read asked, and its 10-K's letters of intent "with growth of up to 1,100 megawatts or more by 2030" (12 February 2026); Black Hills's slide "Includes 600 MW of data center pipeline" (4 February 2026), with no state, not the listed 3 GW of the same day.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's 1,600 MW (7 May 2025), by Q7's default. Right among the drops: NorthWestern's threshold "for the largest commitments, 50 megawatts or greater" (30 April 2026); Evergy's 2,500 MWs (7 May 2026), a repeat in the same 10-Q; AES's ratio table row "1810.0MW | 1945.0MW | 107%" (30 April 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,416 reads.

## 03:39 UTC

- **C940-572, eye read 318, drawn with `--fewest` (table138, seed 94318; `runs/c940/eye318/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 42 right, 12 Known limits, 6 not sure (Q4 6: NorthWestern's "Development Agreement" slide rows of 2 June, two of 9 September and 6 November 2026, and its 10-Q's "these development agreements" of 30 April and 30 July 2026). The 12 Known limits are each listed: WEC's I-94 2.6 GW with no state (11 May 2026); Oncor's 5 GW that takes the next label's "Potential" (5 November 2026), its 2.6 GW of 2 April 2024 and its slide of 6 August 2024 (24 GW); the merger deck's 15 GW in VA (18 May 2026); NorthWestern's slides with no state (two rows, 5 June 2025); CenterPoint's ~4.2 GW (23 April 2026) and its 57 GW (29 September 2025), each with no state; CMS's "450 MW Online" (30 October 2025); DTE's ~4 GW "discussions" (23 March and 15 May 2026).
  - Right, read in full: Oncor's "4 gigawatts of crypto-mining facilities" (5 November 2026) and its Active Requests table row of 4 GW (26 February 2026); FirstEnergy's "Contracted Demand 6.4 GW" (28 July 2026), no state; Exelon's "18 GW Commitments with Customer Protections" (12 February 2026), no state; Black Hills's pipeline "exceeding one gigawatt" (5 February 2025) and "500 megawatts of data center demand" (8 May 2025), neither a listed limit.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each listed: PSE&G's slides of 5 August 2025, which run two columns together so its 9,400 MW of large load inquiries is dropped there (the release of the same day gives it as a row, C940-291); Fortis's report of ITC's 1,600 MW (4 November 2025), by Q7's default. Right among the drops: Oncor's transmission projects "expected to support approximately 14 gigawatts of new large load" (26 February 2026); the merger deck's footnote "Includes 8 GW at FPL less 1.9 GW from TYSP through 2032" (18 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,356 reads.

## 03:31 UTC

- **C940-571, eye read 317, drawn with `--fewest` (table138, seed 94317; `runs/c940/eye317/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one slip, K42, is a listed Known limit read right: Oncor's "approximately 27 GW of base load and 17 GW of studied load" (6 August 2026), its 27 GW of base load read asked. Eye read 310 drew the same row and read it as listed (K17); eye read 308's slip was the other copy of the same figure (C940-561). After the full read: 53 right, 6 Known limits, 1 not sure (Q4 1: NorthWestern's 10-Q of 30 July 2026, "these development agreements", MT). The other 5 Known limits are each listed: WEC's Port Washington copy with no state (5 December 2025) and its "Incremental Data Center Demand" 1,000 MW (7 February 2025); Oncor's 14 GW "Eligible" (5 November 2026); CMS's ~200 MW of 2022 (27 October 2022); AES Indiana's 390 MW (5 May 2026).
  - Right, read in full: Avista's "Memorandum of Understanding (MOU) with the new 500MW data center developer" (12 June 2026), asked, no state; PPL's "approximately 4 GW of additional peak demand through 2032" from projects "with a probability of success of 50% or greater" (6 November 2026), not stated; ConEd's Port Authority Bus Terminal "growing from 5 to 47 MW" (5 November 2026); PG&E's "10+ GWs of pre-application interest" (23 April 2026); Oncor's footnote "Government: 4 requests totaling to 14 MW" (26 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025), by Q7's default. Right among the drops: Oncor's footnote "The 'at least 38 GW' identified is as of 2/20/2026." (its own words have double quotes) (26 February 2026); NorthWestern's release on Quantica's "proposed 500 megawatt project in Montana" (31 July 2025), chain 900's reader's; PNM's "three ESAs of 100 MW, 100 MW, and 50 MW" (28 February 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,296 reads.

## 03:30 UTC

- **C940-570, eye read 316, drawn with `--fewest` (table138, seed 94316; `runs/c940/eye316/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 42 right, 14 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 18 May (two), 27 May and 2 June 2026). The 14 Known limits are each listed: NorthWestern's slides with no state (three rows: 5 June and 3 September 2025); WEC's copies with no state (I-94 2.6 GW, 4 September 2026; Port Washington 3.5 GW, 2 March 2026; Vantage 1.3 GW, 7 November 2025); the NextEra copy of FPL's 8 GW with no state (18 May 2026); CMS's pipeline chart 2 GW (30 October 2025) and Corning's "~100 MW b signed in 2025" (28 April 2026); CenterPoint's 12 GW with no state (23 April 2026); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026); Black Hills's slide of 5 November 2025 taking WY from "Ready Wyoming"; Oncor's 24 GW of base load read asked (5 November 2026); DTE's ~4 GW "discussions" (30 April 2026).
  - Right, read in full: the merger release's "more than 130 GW of large-load opportunities in its pipeline" (18 May 2026), the combined company's with no state; FirstEnergy's "additional interest of 6+ GWs not yet in pipeline" and its "Additional 1.35 GWs of Contracted demand by 2035" (1 June 2026); Ameren's "estimated total load growth of 1.5 gigawatts by 2032 and 2.5 gigawatts by 2040" (3 August 2026), not stated; TEP's own 10-Q of 1 August 2025, its agreement to serve a data center campus, AZ.
  - Dropped, read blind: 60 of 60 as settled, all right; among them PNM's "Two 150 MW ESAs" (28 February 2025), as listed; Fortis's two reports of TEP's ~300 MW (1 August 2025 and 6 May 2026, Q7's exception); ConEd's "exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin; AES's "1 GW of Bellefield 2" among its signed PPAs (2 May 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,236 reads.

## 03:29 UTC

- **C940-569, eye read 315, drawn with `--fewest` (table138, seed 94315; `runs/c940/eye315/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 42 right, 11 Known limits, 7 not sure (Q4 6: NorthWestern's "Development Agreement" slide rows of 18 May, two of 27 May, 2 June and 6 November 2026, and its 10-Q's 1,250 MW of 5 November 2026; Q6 1: AES's 310 MW of 1 August 2024). The 11 Known limits are each listed: WEC's copies with no state (the I-94 decks' 2.1 GW, 7 November and 5 December 2025; Vantage 1.3 GW, 11 May and 1 June 2026; Port Washington 3.5 GW, 2 September 2025); CMS's ~660 MW and "450 MW Online" (28 April 2026); Oncor's 19 GW "Eligible" (5 November 2026, C940-316) and its 27 GW of base load read asked (6 August 2026) (the row eye read 308 slipped on, C940-561); the merger deck's 15 GW in VA (18 May 2026); FirstEnergy's "+30,000MW" OH (8 November 2024).
  - Right, read in full: FirstEnergy's release of 28 July 2026 with its West Virginia 4.3 GW, WV named in the sentence (the deck's total of two stages is the right drop, C940-541); the Port Washington slide of 6 November 2026, whose WI comes from the state commission the sentence names; Oncor's 6 GW of 5 November 2026 from its "Diversified Energy Demand Across Texas" slide.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's 1,600 MW at the Big Cedar Industrial Center (4 November 2025), by Q7's default. Right among the drops: CenterPoint's "over 17 gigawatts of Batch Zero submissions" (28 July 2026), a repeat; PGE's ~109 MW of demand reduced in the July 2024 heat event (26 July 2024).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,176 reads.

## 03:28 UTC

- **C940-568, eye read 314, drawn with `--fewest` (table138, seed 94314; `runs/c940/eye314/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 8 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 27 May and 9 September 2026, and its 10-Q's "our remaining development agreements ... up to approximately 1,250 megawatts or more by 2030" of 5 November 2026). The 8 Known limits are each listed: WEC's Port Washington copies with no state (5 December 2025, 2 March 2026); FirstEnergy's 14,365 MW (30 July 2025); Oncor's 24 GW of base load read asked (5 November 2026) and its request chart of 3 March 2025 (4 GW); DTE's ~4 GW "discussions" (30 April 2026); CMS's pipeline chart 2 GW (28 July 2026); AES Indiana's 390 MW (3 November 2026).
  - Right, read in full: Dominion's "over 8,500MW (not shown) of requests for detailed engineering (at customer expense)" (1 March 2024), in study; Otter Tail's new customer whose "Demand ... is expected to be 100 MW" (3 May 2022), not stated, no state; the Vantage slide of 3 August 2026, whose WI is named in its sentence; Black Hills's 600 MW (4 February 2026) and its 3 GW of 6 May 2026, neither the listed 3 GW of 4 February 2026.
  - Dropped, read blind: 60 of 60 as settled, all right; among them PNM's "two 150 MW ESAs" (9 May 2025), as listed; Fortis's report of TEP's ~300 MW (1 August 2025, Q7's exception); AEP's "the balance of the approximately 10.4 GW" (28 October 2026), a repeat; ConEd's projected peaks (20 February 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,116 reads.

## 03:27 UTC

- **C940-567, eye read 313, drawn with `--fewest` (table138, seed 94313; `runs/c940/eye313/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 8 Known limits, 3 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 27 May and 6 November 2026; Q6 1: AES's "310 MW of retail supply to support data centers throughout Ohio" of 28 February 2025). The 8 Known limits are each listed: WEC's copies with no state (Vantage 1.3 GW, 5 December 2025; Port Washington 3.5 GW and the I-94 deck's 2.6 GW, 11 May and 1 June 2026); CenterPoint's "Interconnection requests now stand at 57GWs" with no state (29 September 2025); DTE's ~4 GW "discussions" (23 March 2026); Black Hills's slide of 5 November 2025 that takes WY from "Ready Wyoming"; Oncor's request chart of 3 March 2025 ("Utility: 73 Requests totaling 3 GW") and its 24 GW of base load read asked (5 November 2026).
  - Right, read in full: Oncor's 26 GW of 2 April 2024 and its 137 GW of 3 March 2025, TX, as listed; the Port Washington slide of 4 September 2026, whose WI is named in its sentence; PPL's "approximately 4 GW of additional peak demand through 2032" from projects with a probability of success of 50% or greater (6 November 2026), not stated; Black Hills's prospective customer "seeking to construct a 1.8 GW data center" (6 May 2026), WY.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's 600 MW full build (1 August 2025), by Q7's default. Right among the drops: CenterPoint's slide heads ~68GW (24 April 2025) and ~74GW (24 July 2025), by the listed rule; PNM's 100 MW energy storage facility (28 February 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 17,056 reads.

## 03:26 UTC

- **C940-566, eye read 312, drawn with `--fewest` (table138, seed 94312; `runs/c940/eye312/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 44 right, 13 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 6 November 2026 and its "Letter of Intent + Development Agreement" row read under agreement of 10 November 2025). The 13 Known limits are each listed: Black Hills's 3 GW of 4 February 2026 in the slides; WEC's copies with no state (Vantage 1.3 GW, 6 February and 2 March 2026; Port Washington 3.5 GW, 6 February 2026), its "Demand Update" 2.6 GW (6 February 2026) and its Cloverleaf slide (4 April 2025); CMS's pipeline chart 900 MW and one of its two "100 MW signed YTD" (30 October 2025); Oncor's request chart of 3 March 2025 (8 GW) and its slide's 27 GW of 6 August 2026 (C940-316); DTE's ~4 GW "discussions" (15 May 2026); FirstEnergy's ~95 GW (30 July 2025); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026, C940-318).
  - Right, read in full: DTE's ~4 GW of 6 November 2026, which the extract's sentence gives as "3-4 GW of additional pipeline opportunities", not the "discussions" of the listed rows; Oncor's "including 4 gigawatts of crypto-mining facilities" (5 November 2026), not data centers, and its Active Requests table row "Oil + Gas 114 4 GW" (26 February 2026); AES's "in advanced negotiations for up to another 3 GW" (1 August 2024), as listed.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's 800 MW in two phases (7 May 2025), by Q7's default. Right among the drops: NorthWestern's "50 megawatts or greater" for the largest commitments (30 April 2026), a threshold; FirstEnergy's "YE25: +5.0 GW vs." (27 October 2026), a change.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,996 reads.

## 03:24 UTC

- **C940-565, eye read 311, drawn with `--fewest` (table138, seed 94311; `runs/c940/eye311/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 10 Known limits, 3 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 9 September and 6 November 2026; Q5 1: NextEra's 16.5 GW of 21 October 2026). The 10 Known limits are each listed: FirstEnergy's ~4 GW of the 27 October 2026 deck; WEC's Vantage 1.3 GW with no state (11 May and 1 June 2026) and its "Incremental Data Center Demand" 1,000 MW (3 March 2025); Oncor's slides of 6 August 2024 (25 GW); CMS's pipeline chart 5 GW (28 July 2026); NorthWestern's slide with no state (5 June 2025); Black Hills's 2022 option to 75 MW (3 August 2022); CenterPoint's Houston figures with no state (~4.2 GW, 23 April 2026; 7.5 GW, 19 February 2026).
  - Right, read in full: DTE's "Multiple other co-locator opportunities for an additional 3-4 GW of new load" (7 November and 5 December 2025) and "Multiple other opportunities provide an additional 3-4 GW of new load" (17 February 2026), which take "opportunities", not the "discussions" of the listed 2026 rows; Black Hills's 2022 crypto mining customer "up to 45 megawatts of electric service", under agreement, beside its listed option to 75 MW.
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's slide heads ~61GW (20 February 2025) and ~74GW (24 July 2025), by the listed rule.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,936 reads.

## 03:24 UTC

- **C940-564, the first-pass probe run again to eye read 310 (`runs/c940/probe_ids/firstpass_misses.py`, `firstpass_misses138d.out`): no change.**
  - 199 eye reads with a first pass (eye107 to eye310), 11,911 row reads: 11,682 as settled today (98.1%), and 98.2% as the verdicts stood at each read. C940-549's run, to eye296, gave 98.0% and 98.1%.
  - The 14 reads since (eye297 to eye310, 840 row reads) differ from the settled verdict in 3 row reads at close (99.6% as settled), each named in its item and each a listed Known limit the first pass took as right: Black Hills's 3 GW release of 4 February 2026 (eye305 K22, C940-558), CMS's Corning "~100 MW signed in 2025" of 28 April 2026 (eye306 K26, C940-559), Oncor's 27 GW of base load of 6 August 2026 (eye308 K15, C940-561).
  - By settled verdict: Known limits 163 differing of 2,103 row reads (7.8%), right 60 of 9,055 (0.7%), not sure 6 of 753 (0.8%). As in C940-549, the first pass misses on Known limits, not on right rows.
  - The rows a first pass missed most often are still each a listed Known limit, and the three slips since add to the same ones: Black Hills's 3 GW of 4 February 2026, release and slides (9 of 17 reads and 6 of 17); Oncor's request chart row of 3 March 2025, 3 GW (6 of 16); CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026 (5 of 11, C940-423); Oncor's 27 GW of 6 August 2026 read asked (5 of 16, C940-316) and its 5 GW of 5 November 2026 that takes the next label's "Potential" (5 of 16). Of the 751 rows, 125 were read differently by a first pass at least once and 53 at least twice.
  - Settled verdicts that changed after a read are the same 27 row reads as in C940-502's and C940-549's runs (right to Known limits: 7 first passes as now, 18 as then, 2 other): no verdict has changed since.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 03:22 UTC

- **C940-563, eye read 310, drawn with `--fewest` (table138, seed 94310; `runs/c940/eye310/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 10 Known limits, 3 not sure (Q4 2: NorthWestern's "Development Agreement" slide row of 27 May 2026 and its "Letter of Intent + Development Agreement" row read under agreement of 12 February 2026; Q6 1: AES's "310 MW retail supply agreement to support data centers throughout Ohio" of 1 August 2024). The 10 Known limits are each listed: WEC's Port Washington copies with no state (4 August and 2 September 2025) and its footnote "Oracle 1,300 MW" (4 December 2026); Oncor's 2.6 GW queue of 2 April 2024, its 27 GW of base load read asked (6 August 2026, a copy other than eye read 308's K15) and its 14 GW "Eligible" (5 November 2026, C940-316); CenterPoint's cumulative energization chart's ~3 GW (27 October 2026) and its 60 GW with no state (23 October 2025); AES Indiana's 390 MW (5 May 2026); CMS's "450 MW Onlineb" (27 October 2026).
  - Right, read in full: the Vantage slide of 4 September 2026, whose WI is named in its sentence; Oncor's "non-data center customers representing 18 GW of that LC&I interconnection queue" (25 February 2025); Exelon's "Q4 large load pipeline of 17+ GW" (31 July 2025); AEP Texas's "executed Letters of Agreement for approximately 49 gigawatts of incremental load by 2031" (28 October 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each by Q7's default: Fortis's reports of ITC's 1,600 MW at the Big Cedar Industrial Center (7 May 2025) and of TEP's 600 MW full build (1 August 2025). Right among the drops: PG&E's final engineering "Increased by 100 MWs during Q3" (23 October 2025), a change; NorthWestern's "500+ megawatt" Quantica letter of intent of 12 February 2026, a repeat in the same deck.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,876 reads.

## 03:21 UTC

- **C940-562, eye read 309, drawn with `--fewest` (table138, seed 94309; `runs/c940/eye309/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 41 right, 12 Known limits, 7 not sure (Q4 7: NorthWestern's "Development Agreement" slide rows of 9 December 2025, two of 18 May, 2 June and two of 9 September 2026, and its 10-Q's "these development agreements" of 30 April 2026). The 12 Known limits are each listed: CMS's pipeline chart 2 GW (30 October 2025 and 28 April 2026) and its Corning "~100 MWb signed in 2025" in a 2026 deck (27 October 2026); CenterPoint's category mix's ~5 GW and its 10-Q's 10 GW of base load read asked (27 October 2026), and its cumulative energization chart's 4 GW (28 July 2026); the merger deck's 51 GW (18 May 2026); WEC's footnote "Oracle 1,300 MW" (6 November 2026); PPL's 2,000 MW of 28 February 2025; FirstEnergy's "+30,000MW" OH (8 November 2024); NorthWestern's slides with no state (5 June and 3 September 2025).
  - Right, read in full: the Vantage slide of 6 November 2026, "1.3 GW of Demand Forecasted Through 2031", whose WI comes from the state commission the sentence names; PG&E's "Large load beyond initial 1.8 GWs" among work to be delayed or deferred (22 October 2026), not stated, CA; AES Ohio's 900 MW of new data center load, in the 10-Q's "signed agreements" sentence and in the release's sub-bullet under "Signed or awarded 2.2 GW of new contracts" (31 October 2024); Kentucky Power's "amended agreement with TeraWulf Inc., for 1 GW of contracted demand" (28 October 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them FirstEnergy's "Total (pipeline + contracted) data center demand of 24.8 GW" (28 July 2026), a total the filing gives of what it lists; Fortis's report of TEP's ~300 MW with credit support obtained in April 2026 (6 May 2026), Q7's exception; AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024), power sales.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,816 reads.

## 03:20 UTC

- **C940-561, eye read 308, drawn with `--fewest` (table138, seed 94308; `runs/c940/eye308/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference, K15, is a first-pass slip on a listed Known limit: Oncor's "approximately 27 gigawatts of base load" (6 August 2026), read asked (C940-316), which the first pass took as right; eye read 302 drew the same row and read it as listed (C940-555, K44). After the full read: 55 right, 5 Known limits, none not sure. The other 4 Known limits are each listed: CMS's pipeline chart 5 GW (30 October 2025); CenterPoint's 10-Q "approximately two gigawatts" of studied load read asked (27 October 2026) and its Houston figures with no state (the 12.2 GW chart and ~3.5 GW under construction, 23 April 2026).
  - Right, read in full: the merger deck's Dominion copy of FPL's "8 GW of large load at FPL through 2032" with FL (18 May 2026), beside the NextEra copy with no state listed as a Known limit; the Port Washington slide of 4 December 2026, "Site potential up to 3.5 GW over time", with WI; AEP's "nearly 180 gigawatts of energy demand looking to connect" (9 June 2025), asked; Exelon's "18 GW Commitments with Customer Protections" (12 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, PG&E's deck of 24 April 2025 (C940-222). Right among the drops: Oncor's record peak of 33.3 GW (5 November 2026); CenterPoint's slide head ~74GW (24 July 2025), by the listed rule; Fortis's report of TEP's ~300 MW (1 August 2025, Q7's exception).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,756 reads.

## 03:19 UTC

- **C940-560, eye read 307, drawn with `--fewest` (table138, seed 94307; `runs/c940/eye307/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 2 June and 9 September 2026, its "Letter of Intent + Development Agreement" row read under agreement of 12 February 2026, and its 10-Q's "these development agreements" of 30 July 2026). The 13 Known limits are each listed: WEC's "Demand Update" 2.6 GW (2 March 2026), its copies with no state (Vantage 1.3 GW, 7 November 2025; Port Washington 3.5 GW, 25 June 2025 and 1 April 2026; the I-94 decks' 2.6 GW, 11 May and 4 September 2026); CenterPoint's cumulative energization chart (~8 GW and ~11 GW, 27 October 2026) and its category mix's ~2 GW (27 October 2026); CMS's "450 MW Online" (30 October 2025) and 2022's ~200 MW (27 October 2022); Alliant's QTS Madison 900 MW (7 November 2025); FirstEnergy's 19 GW (27 October 2026).
  - Right, read in full: FirstEnergy's release prose "in active negotiations for approximately 4 gigawatts of additional load" (27 October 2026), as listed; Oncor's request chart footnote of 3 March 2025, "Government: 4 requests totaling to 14MW"; FPL's "roughly 21 gigawatts (GW) of large-load interest" (24 July 2026); AEP Texas's "41 GW of new load commitments" (5 May 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025), by Q7's default. Right among the drops: ERCOT's endorsed upgrades "to enable approximately 4 gigawatts of new load" in south Dallas-Fort Worth (7 May 2026), what transmission can carry; PPL's "If all 13 GW come online" (17 July 2025), a repeat.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,696 reads.

## 03:12 UTC

- **C940-559, eye read 306, drawn with `--fewest` (table138, seed 94306; `runs/c940/eye306/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference, K26, is a first-pass slip on a listed Known limit: CMS's chart line "Corning Inc. ~660 MW b ~100 MW b signed in 2025" (the "b" a footnote mark) in a 2026 deck (28 April 2026), which the first pass took as right. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 2 June 2026). The other 9 Known limits are each listed: WEC's "Demand Update" 2.6 GW (1 April 2026), its "Incremental Data Center Demand" 1,000 MW (7 February 2025), WEC Energy Group's 10-Q 2.2 GW with no state (4 August and 30 October 2026) and its footnote "Microsoft/SE WI 3,200 MW" (4 December 2026); Oncor's slides of 6 August 2024 (24 GW) and its 5 GW that takes "Potential" (5 November 2026); NorthWestern's slide with no state (3 September 2025); the merger deck's 130 GW template in Dominion's VA copy (18 May 2026).
  - Right, read in full: the Port Washington slide of 3 August 2026, "Site potential up to 3.5 GW over time", whose state is named in the sentence; Oncor's "Utility + Government" 4 GW (5 November 2026); DTE's ~4 GW of 30 October 2025 from its "opportunities" slide (DTE's ~4 GW "discussions" of 2026 are the listed Known limits); FirstEnergy's "11+ GWs beyond 2029" (30 July 2025).
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's "interconnection queue is up ~7GWs since the end of 2024" (24 April 2025), a change from an earlier figure, and AES's national "up to 90 GW by 2030" (11 March 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,636 reads.

## 03:11 UTC

- **C940-558, eye read 305, drawn with `--fewest` (table138, seed 94305; `runs/c940/eye305/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference, K22, is a first-pass slip on a listed Known limit, the same as eye read 291's (C940-543): Black Hills's 3 GW pipeline of 4 February 2026 takes WY from the tariff its 600 MW is served under, not from where the pipeline is (C940-153, C940-188, C940-454). After the full read: 38 right, 15 Known limits, 7 not sure (Q4 7: NorthWestern's "Development Agreement" slide rows of 12 February, two of 18 May and 2 June 2026, its "Letter of Intent + Development Agreement" row read under agreement of 9 December 2025, and its 10-Q's "these development agreements" 1,500 MW of 30 April and 30 July 2026). The other 14 Known limits are each listed: CenterPoint's Houston figures with no state (2.5 GW and 5 GW, 19 February 2026; 12 GW and 8 GW, 23 April 2026) and its cumulative energization chart's 3 GW (28 July 2026); NorthWestern's slides with no state (5 June 2025, and two rows of 3 September 2025); WEC's Port Washington copy with no state (7 November 2025), its Cloverleaf slide (16 May 2025) and "Adding 500 MW" (6 February 2026); FirstEnergy's "+17,500MW" (8 November 2024); the merger deck's NextEra copy of FPL's 8 GW with no state and its footnote "130+ GW data center opportunity" (18 May 2026, C940-175).
  - Right, read in full: Cleco's electric service agreement "expected to support approximately 430 MW of load" (6 November 2026), LA; NIPSCO's Microsoft Contract rising "to 788 MW commencing in 2031" (28 October 2026), IN; PPL's "over 60 gigawatts (GW) of potential projects" in Pennsylvania (17 July 2025).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each by Q7's default: Fortis's reports of ITC's "another 1,600 MW" (6 May 2026) and of its 800 MW (3 November 2026). Right among the drops: Fortis's report of TEP's ~300 MW (1 August 2025, Q7's exception); NorthWestern's release on Quantica's "proposed 500 megawatt project" (31 July 2025), whose releases are chain 900's reader's; CenterPoint's slide head ~61GW (20 February 2025), by the listed rule.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,576 reads.

## 03:10 UTC

- **C940-557, eye read 304, drawn with `--fewest` (table138, seed 94304; `runs/c940/eye304/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 12 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 18 and 27 May 2026, among them Quantica's "Study Load: 25 MW ramping to 1,100 MW"). The 12 Known limits are each listed: DTE's ~4 GW "discussions" (28 September and 5 November 2026); WEC's "Adding 500 MW" (2 March 2026), its footnote "Microsoft/SE WI 3,200 MW" (6 November 2026) and the I-94 deck's 2.1 GW with no state (7 November 2025); NorthWestern's slides with no state (5 June 2025, and two rows of 3 September 2025); CenterPoint's category mix's ~10 GW (27 October 2026); Oncor's 137 GW of 25 February 2025 in the copy with no state; CMS's pipeline chart 5 GW (28 April 2026); AES's 10-Q sub-bullet "1.2 GW of new data center load at U.S. utilities" (1 August 2024).
  - Right, read in full: PG&E's "Data center projects in final engineering now 4.6 GWs" (23 April 2026), in study, CA; AEP Texas's "45 gigawatts of prospective load seeking consideration for participation in the Batch Zero process through 2032" (28 October 2026), asked.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each by Q7's default: Fortis's reports of ITC's 800 MW (7 May 2025) and of TEP's 600 MW full build (1 August 2025). Right among the drops: PG&E's "10 GW data center pipeline" (31 July 2025), a figure chain 900's table gives; Oncor's ~16 GW that ERCOT's transmission projects support (6 August 2026); AEP's tariff thresholds (150 MW and the individual sites' 100 MW and 70 MW).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,516 reads.

## 03:09 UTC

- **C940-556, eye read 303, drawn with `--fewest` (table138, seed 94303; `runs/c940/eye303/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2: NorthWestern's "Development Agreement" slide rows of 2 June and 9 September 2026). The 10 Known limits are each listed: WEC's copies with no state (Port Washington 3.5 GW, 6 February 2026; Vantage 1.3 GW, 1 June 2026) and its "Adding 500 MW" (1 April 2026); FirstEnergy's "+30,000MW" OH (8 November 2024); CMS's pipeline chart 5 GW (28 July 2026) and its Corning "~100 MW signed in 2025" (27 October 2026); Oncor's slides of 6 August 2024 (15 GW) and its request chart of 3 March 2025 (4 GW); CenterPoint's Houston 7.5 GW with no state (23 April 2026) and its cumulative energization chart's 13 GW (28 July 2026).
  - Right, read in full: Duke's "7.6 GW of economic development projects secured under Electric Service Agreements" (5 May 2026); Ameren's construction agreements "representing an additional 1.2 gigawatts" (6 November 2026); MDU's "280 MW of Applied Digital's data center load is currently online" (6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits, each by Q7's default: Fortis's reports of TEP's 600 MW full build (1 August 2025), of ITC's 800 MW in two phases (7 May 2025) and of ITC's 1,600 MW at the Big Cedar Industrial Center (4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,456 reads.

## 03:08 UTC

- **C940-555, eye read 302, drawn with `--fewest` (table138, seed 94302; `runs/c940/eye302/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 50 right, 9 Known limits, 1 not sure (Q4 1: NorthWestern's 10-Q's "these development agreements", 30 April 2026). The 9 Known limits are each listed: the merger deck's 15 GW of large load hubs in VA (18 May 2026); FirstEnergy's ~4 GW of the 27 October 2026 deck; WEC's Cloverleaf slide with no state (16 May 2025), its "Demand Update" 2.6 GW (6 February 2026) and "Adding 500 MW" (1 April 2026), and the I-94 deck's 2.6 GW with no state (11 May 2026); NorthWestern's slide with no state (3 September 2025); Oncor's 27 GW of base load read asked (6 August 2026) and its 5 GW that takes "Potential" (5 November 2026).
  - Right, read in full: CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings for Texas residential & commercial customers" (23 April 2026), TX, as listed; FirstEnergy's 10-K "up to 16,985 MWs through 2035" (18 February 2026), like its "5,575 MWs through 2029" (27 February 2025), also drawn; NorthWestern's 10-K "growth of up to 1,100 megawatts or more by 2030" under letters of intent (12 February 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of TEP's ~300 MW agreement (1 August 2025, Q7's exception), PG&E's "Incremental Load 1,000 MW" in its modelling of customer benefit (25 July 2024) and the merger deck's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources".
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,396 reads.

## 03:07 UTC

- **C940-554, eye read 301, drawn with `--fewest` (table138, seed 94301; `runs/c940/eye301/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 12 February, 27 May, 2 June and 9 September 2026). The 9 Known limits are each listed: FirstEnergy's "+17,500MW" (8 November 2024) and 14,365 MW (30 July 2025); WEC's Port Washington copy with no state (1 April 2026); CenterPoint's Houston figures with no state (2.5 GW, 19 February 2026; the 12.2 GW chart, 23 April 2026) and its category mix's ~2 GW (27 October 2026); DTE's ~4 GW "discussions" (28 September 2026); NorthWestern's slides with no state (5 June and 3 September 2025).
  - Right, read in full: Oncor's "5.2 gigawatts of medium load forecast data" submitted to ERCOT (7 May 2026), not stated; its "8 GW of existing interconnected large load that is ramping up" (6 August 2026), in service; PSE&G's large load inquiries "over 9,400 megawatts as of June 30, 2025" (5 August 2025), the kept sentence beside the dropped copy listed as a Known limit.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, PG&E's deck of 24 April 2025 (C940-222), whose "Final Engineering: Load Ramp As of March 2025 1.4 GW" neither reader takes. PG&E's "Derisked 3.6 GW" (12 February 2026) has no load word.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,336 reads.

## 03:06 UTC

- **C940-553, eye read 300, drawn with `--fewest` (table138, seed 94300; `runs/c940/eye300/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 42 right, 15 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 2 June, 9 September and 6 November 2026). The 15 Known limits are each listed: WEC's Cloverleaf slide with no state (1,000 MW, 4 April 2025), its Port Washington copies with no state (2 September and 7 November 2025), the I-94 deck's 2.6 GW with no state (1 June 2026) and the footnote's Microsoft/SE WI 3,200 MW (6 November 2026); Oncor's 2.6 GW queue of 2 April 2024, its slides of 6 August 2024 (24 GW) and its 27 GW base load read asked (6 August 2026); CenterPoint's cumulative energization chart (4 GW, 28 July 2026), its category mix (5 GW, 27 October 2026) and its 10-Q's 10 GW base load (27 October 2026); DTE's ~4 GW "discussions" (30 April 2026); NorthWestern's slides with no state (5 June 2025, and 3 September 2025 twice).
  - Right, read in full: AES's "in advanced negotiations for up to another 3 GW" (1 August 2024), asked, the 8-K bullet beside its "Signed agreements to support 1.2 GW" (the listed Known limit is the 10-Q's sub-bullet); WEC's Vantage slide of 6 November 2026 with WI.
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 Known limits, each listed: Fortis's reports of TEP's full build of 600 MW and its 500 to 700 MW at a second site (1 August 2025) and of ITC's further 1,600 MW (6 May 2026), Q7's default; ConEd's Etihad Park, 6 to 50 MW (5 November 2026). Oncor's slide of ERCOT's forecast, "Permian Load 152 GW in 2030" (7 May 2024), is another body's.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,276 reads.

## 03:05 UTC

- **C940-552, eye read 299, drawn with `--fewest` (table138, seed 94299; `runs/c940/eye299/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 52 right, 5 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 18 May, 27 May and 2 June 2026). The 5 Known limits are each listed: WEC's I-94 deck with no state (2.1 GW, 5 December 2025) and its Vantage 3.5 GW with no state (4 August 2025); CenterPoint's Houston 3.5 GW under construction with no state (23 April 2026); CMS's pipeline chart (2 GW and 5 GW, 28 April 2026).
  - Right, read in full: FirstEnergy's "expect 1.5 GW to be contracted in the next two weeks" (28 July 2026), asked; Oncor's footnote "Government: 4 requests totaling to 14MW" (3 March 2025, C940-532).
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's "~68GW" slide head (listed rule) and SCE's 10-year load growth forecasts, "+4.2 GW +5.6 GW EV Load Non-EV Load" (30 October 2024, 28 February 2025), a system forecast.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,216 reads.

## 03:04 UTC

- **C940-551, eye read 298, drawn with `--fewest` (table138, seed 94298; `runs/c940/eye298/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3: NorthWestern's 10-Q's "these development agreements", two rows of 30 July 2026, and its slide's "Development Agreement" row of 6 November 2026). The 11 Known limits are each listed: FirstEnergy's ~95 GW (30 July 2025); Sempra's 137 GW of 25 February 2025 in the copy with no state; CenterPoint's Houston figures with no state (60 GW, 23 October 2025; 7.5 GW, 23 April 2026); Black Hills's 3 GW of 4 February 2026 (the release); WEC Energy Group's 10-Q 2.2 GW with no state (4 August 2026) and its Port Washington copies with no state (2 March and 11 May 2026); the merger deck's NextEra footnote "130+ GW data center opportunity" (C940-175), its Dominion VA copy of the 130 GW template text and its NextEra copy of FPL's 8 GW with no state (all 18 May 2026).
  - Right, read in full: PG&E's "Large load beyond initial 1.8 GWs" among work that "Will Be Delayed or Deferred" (22 October 2026), not stated, CA; Ameren's 10-Q figures of total load growth, 2.5 GW by 2040 (3 August 2026) and 2.9 GW by 2030 and 5 GW by 2035 (6 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's full build of 600 MW (1 August 2025, Q7's default). Fortis's report of TEP's ~300 MW agreement (6 May 2026) is rightly dropped by Q7's exception; AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024) are PPAs, a listed right drop.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,156 reads.

## 03:03 UTC

- **C940-550, eye read 297, drawn with `--fewest` (table138, seed 94297; `runs/c940/eye297/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 42 right, 14 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 9 September (two) and 6 November 2026, and its 10-Q's "remaining development agreements", 5 November 2026). The 14 Known limits are each listed: Oncor's slides of 6 August 2024 (15 GW and 25 GW), its request chart's "Utility: 73 Requests totaling 3 GW" (3 March 2025) and its 24 GW base load read asked (5 November 2026); CenterPoint's Houston figures with no state (7.5 GW, 19 February 2026; 12 GW, 23 April 2026) and its cumulative energization chart's 3 GW (27 October 2026); WEC's Port Washington copy with no state (5 December 2025), its "Demand Update" 2.6 GW (2 March and 1 April 2026) and the I-94 deck's 2.6 GW with no state (4 September 2026); CMS's pipeline chart (2 GW, 28 July 2026); Black Hills's 2022 option to expand to 75 MW (3 August 2022); Alliant's QTS Madison 900 MW (7 November 2025).
  - Right, read in full: FirstEnergy's NJ panel, "4 large load studies >500MW in 2024 estimated at +2,700MW", in study (8 November 2024), whose kind is large load, unlike the OH panel's +30,000MW that takes data centers from the next bullet; its "Since April, contracted 2.1 GW of new demand" (28 July 2026); Oncor's footnote "Utility: 90 requests totaling 3 GW" (26 February 2026), the row that stands for that figure.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's reports of ITC's further 1,600 MW at Big Cedar (6 May 2026) and of TEP's full build of 600 MW (1 August 2025), both Q7's default. The same 6-K's TEP ~300 MW is rightly dropped (Q7's exception), and so is the merger deck's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" (18 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,096 reads.

## 03:02 UTC

- **C940-549, the first-pass probe run again to eye read 296 (`runs/c940/probe_ids/firstpass_misses.py`, `firstpass_misses138c.out`): no change.**
  - 185 eye reads with a first pass (eye107 to eye296), 11,071 row reads: 10,845 as settled today (98.0%), and 98.1% as the verdicts stood at each read. C940-502's run, to eye252, gave 97.6% and 97.7%.
  - The 44 reads since (eye253 to eye296, 2,640 row reads) differ from the settled verdict in 21 row reads at close (99.2% as settled), each one named in its item, each a listed Known limit or a ruling already made.
  - By settled verdict: Known limits 160 differing of 1,953 row reads (8.2%), right 60 of 8,410 (0.7%), not sure 6 of 708 (0.8%). The first pass misses on Known limits, not on right rows: a listed limit has to be remembered, a right row only read.
  - The rows a first pass missed most often are each a listed Known limit: Black Hills's 3 GW of 4 February 2026, release and slides (8 of 15 reads and 6 of 17); Oncor's request chart row of 3 March 2025, 3 GW (6 of 15); CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026 (5 of 11, C940-423); Oncor's 5 GW of 5 November 2026 that takes the next label's "Potential" (5 of 14).
  - Settled verdicts that changed after a read are the same 27 row reads as in C940-502's run (right to Known limits: 7 first passes as now, 18 as then, 2 other): no verdict has changed since.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 03:01 UTC

- **C940-548, eye read 296, drawn with `--fewest` (table138, seed 94296; `runs/c940/eye296/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 49 right, 7 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 10 November 2025 and 12 February, 27 May and 2 June 2026, the one of 12 February under "Letter of Intent + Development Agreement" read under agreement). The 7 Known limits are each listed: PPL's 2,000 MW of 28 February 2025; WEC's I-94 deck with no state (2.1 GW, 7 November 2025) and its footnote's Oracle 1,300 MW (6 November 2026); Black Hills's slide copy of 5 November 2025 that takes WY from "Ready Wyoming" ("3 GW+ of data center load requests"); FirstEnergy's 19 GW (27 October 2026); AES Indiana's 390 MW (3 November 2026); CenterPoint's Houston ~4.2 GW with no state (23 April 2026).
  - Right, read in full: WEC's slide of 4 September 2026, "1.3 GW of Demand Forecasted through 2030" for Vantage, with WI named in its sentence (the listed Known limits are the copies with no state); FirstEnergy's 2024 state panels, "+1,200MW under agreement" with the state blank and "2024 Data Center Peak load 160MW+" in PA (8 November 2024).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of ITC's 1,600 MW (7 May 2025, Q7's default). Black Hills's peaks of 439 MW and 379 MW (4 November 2026) and CenterPoint's customer benefit of "connecting 10 gigawatts of new industrial load" (23 April 2026) are rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 16,036 reads.

## 03:00 UTC

- **C940-547, eye read 295, drawn with `--fewest` (table138, seed 94295; `runs/c940/eye295/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 45 right, 10 Known limits, 5 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 18 and 27 May 2026, and its 10-Q's "these development agreements", 30 April 2026; Q5 1: NextEra's 16.5 GW, 21 October 2026). The 10 Known limits are each listed: WEC's copies with no state (Vantage 3.5 GW, 25 June 2025; Vantage 1.3 GW, 7 November 2025; the "Incremental Data Center Demand" slide's 1,000 MW, 3 March 2025) and its footnote's Oracle 1,300 MW (4 December 2026); CMS's 2022 ~200 MW (27 October 2022), "450 MW Online" (30 October 2025) and the Corning chart's "~100 MW signed in 2025" (28 April 2026); CenterPoint's Houston 8 GW with no state (23 April 2026) and its category mix's ~10 GWs (27 October 2026); NorthWestern's slide with no state (5 June 2025).
  - Right, read in full: FirstEnergy's "Advancing discussions with 3 GW of potential load" in WV (27 October 2026); Oncor's "submitted 122 gigawatts of large load forecast data" (7 May 2026), not stated; the merger deck's NextEra copy of Dominion's 11.1 GW (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled, all right. PPL's "If all 13 GW come online" (17 July 2025) repeats the same release's "over 13 GW in advanced stages of planning"; I&M's tariff line "New load of 150 MW or more/70 MW for individual site" (AEP 10-Qs of 30 July and 29 October 2025) is a threshold.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,976 reads.

## 02:59 UTC

- **C940-546, eye read 294, drawn with `--fewest` (table138, seed 94294; `runs/c940/eye294/`), both sides read blind (`close.out`): no change; one first-pass slip, mine, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The slip: K44, CMS's "100 MW signed YTD" on the new-load chart of 30 October 2025, read right. The chart gives "100 MW signed YTD 100 MW signed YTD", two projects, and the repeat rule keeps one row for both; listed (C940-151, C940-165).
  - After the full read: 42 right, 14 Known limits, 4 not sure (Q4 4: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 18 May, 2 June and 9 September 2026). The other 13 Known limits are each listed: WEC's Vantage copies with no state (6 February and 11 May 2026), WEC Energy Group's 10-Q 2.2 GW with no state (30 October 2026) and the footnote's Microsoft/SE WI 3,200 MW (4 December 2026); CenterPoint's cumulative energization charts (13 GW, 28 July 2026; 11 GW, 27 October 2026); Oncor's 24 GW base load read asked (5 November 2026); DTE's ~4 GW "discussions" (15 May and 5 November 2026); the merger deck's 51 GW (18 May 2026); NorthWestern's slide with no state (5 June 2025); CMS's ~660 MW (28 April 2026) and the pipeline chart's 900 MW (30 October 2025).
  - Right, read in full: FirstEnergy's 10-Q "in active negotiations concerning approximately 4 GWs of additional load" (28 October 2026), prose like the release's sentence, not the deck's ~4 GW; Oncor's "Utility + Government 4 GW" (5 November 2026), as C940-542 read it.
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's "~61GW" slide head (listed rule), Fortis's report of TEP's ~300 MW (1 August 2025, Q7's exception) and the merger deck's "Assumes 5,000 MW project".
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,916 reads.

## 02:57 UTC

- **C940-545, eye read 293, drawn with `--fewest` (table138, seed 94293; `runs/c940/eye293/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 47 right, 11 Known limits, 2 not sure (Q4 1: NorthWestern's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026; Q6 1: AES's 310 MW, 28 February 2025). The 11 Known limits are each listed: CenterPoint's Houston figures with no state (57 GW, 29 September 2025; 5 GW, 19 February 2026), its cumulative energization chart (~3 GWs, 28 July 2026) and its 10-Q's two gigawatts of studied load read asked (27 October 2026); Oncor's 14 GW "Eligible" (5 November 2026, C940-316); Black Hills's 3 GW of 4 February 2026 (the slides); WEC's "Adding 500 MW" (6 February 2026); CMS's pipeline chart (5 GW, 30 October 2025) and "450 MW Online" (28 April 2026); NorthWestern's slide with no state (3 September 2025); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026, C940-318).
  - Right, read in full: CenterPoint's "2030E load growth totals 14 GWs" in TX (27 October 2026); FirstEnergy's "additional interest of 6+ GWs not yet in pipeline", asked (1 June 2026); NorthWestern's row of 12 February 2026 at 175 MW under "Letter of Intent + Development Agreement", read as asked.
  - Dropped, read blind: 60 of 60 as settled, all right; among them the merger deck's "130+ GW" (a repeat), Dominion's "Assumes 200 MW renewable project" and CenterPoint's "~14GWs" endnote line.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,856 reads.

## 02:56 UTC

- **C940-544, eye read 292, drawn with `--fewest` (table138, seed 94292; `runs/c940/eye292/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. Before it was written, the review was grepped for two rows not in the list of Known limits, PPL's 4 GW of "projects with a probability of success of 50% or greater" (6 November 2026) and Ameren's "estimated total load growth of 1.5 gigawatts by 2032" (10-K of 18 February 2026); the grep found PPL's read right twice (C940-80, C940-305) and nothing on Ameren's. So PPL's verdict here is not blind; Ameren's is.
  - After the full read: 47 right, 10 Known limits, 3 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 18 and 27 May 2026). The 10 Known limits are each listed: Oncor's 19 GW "Eligible" (5 November 2026) and its 3 March 2025 request chart's 8 GW; AES's 10-Q 1.2 GW sub-bullet (1 August 2024); WEC's Vantage copies with no state (5 December 2025, 2 March 2026) and "Adding 500 MW" (2 March 2026); CMS's pipeline chart (2 GW, 30 October 2025) and "450 MW Online" (27 October 2026); NorthWestern's slide with no state (3 September 2025); DTE's ~4 GW "discussions" (23 March 2026).
  - Right, read in full: Evergy's "three amendments to previously signed electric service agreements" for ~250 MW (5 November 2026), under agreement; FirstEnergy's "2035F Pipeline demand of 14.9 GW" (28 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each listed: ConEd's Etihad Park, 6 to 50 MW (5 November 2026), and Fortis's report of ITC's 800 MW (7 May 2025, Q7's default). Oncor's note that "at least 38 GW" is "as of 2/20/2026" dates a figure that is a row from its own filing.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,796 reads.

## 02:55 UTC

- **C940-543, eye read 291, drawn with `--fewest` (table138, seed 94291; `runs/c940/eye291/`), both sides read blind (`close.out`): no change; one first-pass slip, mine, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The slip: K25, Black Hills's "Our pipeline exceeds 3 GW" of 4 February 2026 (WY), read right; it is the listed Known limit of that day (C940-153, C940-188, C940-454): the state comes from the tariff its 600 MW is served under, and no sentence puts the pipeline in Wyoming.
  - After the full read: 45 right, 11 Known limits, 4 not sure (Q4 4: three NorthWestern slide rows, two of 12 February 2026 and one of 9 September 2026, one of them under "Letter of Intent + Development Agreement" and read under agreement, and its 10-Q's "remaining development agreements", 1,250 MW, 5 November 2026). The other 10 Known limits are each listed: WEC's Port Washington copy with no state (7 November 2025) and "Adding 500 MW" (6 February and 1 April 2026); DTE's ~4 GW "discussions" (30 April 2026); CMS's Corning chart, "~100 MW signed in 2025" (28 April 2026); FirstEnergy's 14,365 MW (30 July 2025) and 19 GW (27 October 2026); NorthWestern's slide with no state (3 September 2025); PPL's 2,000 MW of 28 February 2025; the merger deck's 51 GW (18 May 2026).
  - Right, read in full: FirstEnergy's "Projected data center growth through 2033 of +4,000MW" in OH and "2024 Data Center Peak load 70MW+" (8 November 2024); Oncor's "Manufacturing 6 GW" by its label (5 November 2026); WEC's 10-Q "up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor" (30 October 2026), prose with WI, not the footnote.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's reports of ITC's Big Cedar transmission for 1,600 MW and for 800 MW in each of two phases (7 May 2025, Q7's default). PNM's "Two 150 MW ESAs" (10-K of 28 February 2025), rightly dropped: the raw 10-K puts them in a resource application, beside a PPA and a solar and battery CCN.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,736 reads.

## 02:53 UTC

- **C940-542, eye read 290, drawn with `--fewest` (table138, seed 94290; `runs/c940/eye290/`), both sides read blind (`close.out`): no change; one first-pass slip, mine.**
  - Kept, first pass: 59 of 60 as settled. The slip: K10, Oncor's "Utility + Government 4 GW" on the slide of non-data-center requests (5 November 2026), read as a Known limit for a joined chart figure. It is right as settled: the row stands, not data centers by its own label (mend 67; C940-186; C940-282). The joined Known limit of C940-150 is the "Other" 4 GW of the same chart, which is no row of its own.
  - After the full read: 50 right, 6 Known limits, 4 not sure (Q4 3: NorthWestern's "Development Agreement" slide rows of 9 December 2025 and 27 May 2026 and its 10-Q's "development agreements", 30 July 2026; Q5 1: NextEra's 16.5 GW, 21 October 2026). The 6 Known limits are each listed: CMS's pipeline chart (2 GW, 28 April 2026); CenterPoint's Houston figures with no state (12 GW, 23 April 2026; 57 GW, 29 September 2025); Oncor's 2.6 GW queue of 2 April 2024; WEC's I-94 deck with no state (2.6 GW, 11 May 2026); the merger deck's NextEra copy of FPL's 8 GW with no state (18 May 2026).
  - Dropped, read blind: 60 of 60 as settled. The blind file's first draft noted D19 as TEP's ~300 MW; the sentence is ITC's substation completed "to support 300 megawatts" (Fortis, 6 May 2026), Q7's default, a Known limit. Corrected before any settled verdict was looked up; the verdict written is Known limit, as settled. D18 and D49 are TEP's ~300 MW (1 August 2025, 12 February 2026), rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,676 reads.

## 02:46 UTC

- **C940-541, eye read 289, drawn with `--fewest` (table138, seed 94289; `runs/c940/eye289/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 12 Known limits, 2 not sure (Q4 2). The 12 Known limits are each listed: FirstEnergy's ~4 GW of the 27 October 2026 deck; AES Indiana's 390 MW (3 November 2026); WEC's footnote's Microsoft/SE WI 3,200 MW (6 November 2026) and its copies with no state (the I-94 deck's 2.1 GW, 5 December 2025; Port Washington, 11 May 2026; Vantage, 25 June 2025); Black Hills's 2022 option to expand to 75 MW (3 August 2022, C940-318); Oncor's 5 GW "Potential" (5 November 2026); CenterPoint's 10-Q "approximately two gigawatts of ... studied load" read asked (27 October 2026) and its Houston ~4.2 GW with no state (23 April 2026); CMS's pipeline chart (5 GW) and "450 MW Online", both 30 October 2025.
  - One figure on both sides: FirstEnergy's 4.3 GW of West Virginia data center demand, "contracted and pipeline" (28 July 2026). The release's sentence is a kept row with WV, read right (K59); the deck's "Our WV data center demand (contracted + pipeline) increased to 4.3 GW in July" is dropped as a total of two stages (D39), right as settled. The two documents give one total; the table keeps it once, from the release.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,616 reads.

## 02:45 UTC

- **C940-540, eye read 288, drawn with `--fewest` (table138, seed 94288; `runs/c940/eye288/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; among the rows read right, Oncor's slide of 2 April 2024 "to more ... than 26 GW by 2040" (C940-531's slip). After the full read: 46 right, 9 Known limits, 5 not sure (Q4 5: three NorthWestern slide rows read "Development Agreement" and two of its 10-Q rows reading "these development agreements", 30 April and 30 July 2026). The 9 Known limits are each listed: WEC's "Incremental Data Center Demand" slide with no state (1,000 MW, 3 March 2025) and its Vantage copy with no state (6 February 2026); CenterPoint's Houston figures with no state (12.2 GW chart and 8 GW, 23 April 2026; 2.5 GW, 19 February 2026); FirstEnergy's "+30,000MW" in OH (8 November 2024); NorthWestern's slides with no state (50 MW, 5 June 2025; 175 MW, 3 September 2025); Alliant's QTS Madison 900 MW (7 November 2025).
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's reports of TEP's ~300 MW (12 February 2026, 1 August 2025), rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,556 reads.

## 02:44 UTC

- **C940-539, eye read 287, drawn with `--fewest` (table138, seed 94287; `runs/c940/eye287/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; among the rows read right, Oncor's footnote "Government: 4 requests totaling to 14MW" (3 March 2025, C940-532's row). After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2). The 10 Known limits are each listed: Oncor's slide of 6 August 2024 whose text runs together (24 GW) and its 14 GW "Eligible" (5 November 2026); WEC Energy Group's 10-Q 2.2 GW with no state (4 August 2026), its footnotes' Microsoft/SE WI 3,200 MW and Oracle 1,300 MW (4 December 2026) and its Cloverleaf copy with no state (4 April 2025); CMS's ~660 MW (28 April 2026); NorthWestern's slide with no state (250 MW, 5 June 2025); CenterPoint's 10-Q 10 GW of base load (27 October 2026); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026, C940-318).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of TEP's "500 MW to 700 MW at a second site" (1 August 2025). Fortis's reports of TEP's ~300 MW (1 August 2025, 6 May 2026) are rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,496 reads.

## 02:43 UTC

- **C940-538, eye read 286, drawn with `--fewest` (table138, seed 94286; `runs/c940/eye286/`), both sides read blind (`close.out`): no change; one first-pass slip, mine, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Oncor's row of 3 GW in Sempra's deck of 3 March 2025 (K12, c925:410807efaf450ba5) quotes the footnote "Utility: 73 Requests totaling 3 GW", whose label is beside it, and the pass read it right. The row is the listed Known limit of the deck's chart (settled by hand): the repeat rule joined the chart's crypto 3 GW to the utility's 3 GW as one row (C940-151), so the row stands for a chart value whose label is set apart. The footnote's "Government: 4 requests totaling to 14MW" has no such twin and is right (C940-532). Of the deck's six rows (`settled_verdicts.csv`), the three request-chart rows (3, 4 and 8 GW) are Known limits; the 137 GW, the 14 MW and the 300 MW are right.
  - After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3). The other 10 Known limits are each listed: the merger deck's 15 GW given VA (18 May 2026); CMS's 2022 ~200 MW (27 October 2022) and its pipeline chart (900 MW, 30 October 2025); NorthWestern's slide with no state (250 MW, 3 September 2025); CenterPoint's Houston figures with no state (3.5 GW and 7.5 GW, 23 April 2026) and its cumulative chart (13 GW, 28 July 2026); WEC's footnote's Oracle 1,300 MW (6 November 2026) and its copies with no state (the I-94 deck's 2.6 GW, 4 September 2026; Vantage, 2 March 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of TEP's "full build at the initial site for a total of 600 MW" (1 August 2025). Fortis's report of TEP's ~300 MW (1 August 2025) is rightly dropped by Q7's exception; FirstEnergy's "WV data center demand (contracted + pipeline) increased to 4.3 GW" (28 July 2026) is a total of two stages.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,436 reads.

## 02:42 UTC

- **C940-537, eye read 285, drawn with `--fewest` (table138, seed 94285; `runs/c940/eye285/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; it drew both rows of one of C940-534's pairs and read them apart (Sempra's 137 GW of 25 February 2025: the release's TX row, K2, right; the earnings deck's row with no state, K26, a Known limit), and one row of another (Black Hills's 3 GW of 5 November 2025: the slides' WY row, K6, a Known limit).
  - After the full read: 41 right, 14 Known limits, 5 not sure (Q4 4; Q6 1, AES's "310 MW of retail supply to support data centers throughout Ohio", 28 February 2025). The 14 Known limits are each listed: the two above; CenterPoint's cumulative chart (3 GW) and category mix (~10 GW), both 27 October 2026; WEC's copies with no state (Vantage, 11 May 2026; the I-94 deck's 2.6 GW, 1 June 2026), its "Adding 500 MW" (2 March 2026) and its "Demand Update" 2.6 GW (1 April 2026); NorthWestern's slides with no state (150 MW, 5 June 2025; 75 MW, 3 September 2025); CMS's Corning "~100 MW signed in 2025" (27 October 2026); FirstEnergy's "+17,500MW" (8 November 2024); Oncor's base load read asked (24 GW, 5 November 2026; 27 GW, 6 August 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them CenterPoint's slide head "~61GW" (20 February 2025), out by the listed reading of C940-536.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,376 reads.

## 02:41 UTC

- **C940-536, eye read 284, drawn with `--fewest` (table138, seed 94284; `runs/c940/eye284/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 9 Known limits, 5 not sure (Q4 5: four NorthWestern slide rows read "Development Agreement" and its 10-Q's "these development agreements", 150 MW, 30 April 2026). The 9 Known limits are each listed: Black Hills's 3 GW of 4 February 2026; CenterPoint's cumulative chart (4 GW and 3 GW, 28 July 2026) and its category mix (5 GW, 27 October 2026); WEC's Vantage copy with no state (7 November 2025) and its "Demand Update" 2.6 GW (2 March 2026); CMS's pipeline chart (2 GW, 30 October 2025); AES's 10-Q sub-bullet of 1.2 GW (1 August 2024); Oncor's 19 GW "Eligible" (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's 1,600 MW (4 November 2025 and 6 May 2026) and 800 MW (3 November 2026). Fortis's reports of TEP's ~300 MW (1 August 2025, 6 May 2026) are rightly dropped by Q7's exception. The blind read marked CenterPoint's slide head "~68GW" (24 April 2025) right with a doubt; the listed reading answers it: its label is not in the extracted text (the next words are "Logistics & Transport"), and it matches none of the queue figures CenterPoint gives in words, so it stays out (the rule names "~61GW", "~68GW" and "~74GW").
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,316 reads.

## 02:40 UTC

- **C940-535, eye read 283, drawn with `--fewest` (table138, seed 94283; `runs/c940/eye283/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 45 right, 11 Known limits, 4 not sure (Q4 4). The 11 Known limits are each listed: Oncor's 24 GW of base load read asked (5 November 2026) and its request chart of 3 March 2025 (4 GW); CenterPoint's category mix (~2 GW, 27 October 2026) and its Houston 7.5 GW with no state (19 February 2026); DTE's 4 GW reading "discussions" (15 May and 28 September 2026); the merger deck's 130 GW template text in Dominion's copy given VA (18 May 2026); WEC Energy Group's 10-Q 2.2 GW with no state (30 October 2026, one of C940-534's pairs) and its copies with no state (Port Washington, 2 March 2026; Vantage, 1 June 2026); FirstEnergy's ~95 GW (30 July 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 1,600 MW (4 November 2025). Fortis's report of TEP's ~300 MW (1 August 2025) is rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,256 reads.

## 02:39 UTC

- **C940-534, rows of one company, filing day and figure whose settled verdicts differ (`runs/c940/probe_ids/same_day_figure.py`, `same_day_figure138.out`): all 13 explained; no change.**
  - Why: eye reads 279 and 281 each slipped on a row that shares its company, day and figure with a listed Known limit in another document of that day (C940-530, Black Hills's 3 GW; C940-532, Oncor's chart of 3 March 2025). The copy probes (C940-342, C940-359, C940-425) group rows by their words, so a release's sentence and a slide's label of one figure were never set side by side. This groups the 751 settled rows by company, filing day and MW.
  - 88 groups hold more than one row; 13 have differing verdicts. Each differs in a field a verdict judges, under a listed ruling:
    - State, a slide or copy with none beside a release or sister filing that gives one: CenterPoint's 12.2 GW and 8 GW (23 April 2026, the slides naming only Houston); Sempra's 137 GW (25 February 2025, the earnings deck with no state, the release TX); WEC Energy Group's 10-Q 2.2 GW beside Wisconsin Electric's (4 August and 30 October 2026).
    - State taken from a slide: Black Hills's 3 GW (5 November 2025, the slides' WY from "Ready Wyoming"; the release right); the merger deck's 130 GW (18 May 2026, Dominion's ex99-2 copy given VA a Known limit, its ex99-1 prose right).
    - Stage: AES's 1.2 GW (1 August 2024, the 10-Q's sub-bullet with no stage; the release's "Signed agreements" right); FirstEnergy's 4 GW (27 October 2026, the deck's words up to the last comma; the release right).
    - Kind or whose: NextEra's 130 GW (18 May 2026, the slide footnote's "130+ GW data center opportunity", C940-175; the release right); Oncor's 19 GW (5 November 2026, the slide's 19 GW "Eligible", C940-316, beside the release's "approximately 19 gigawatts of load from various other industrial sectors", a different quantity); WEC's 1,300 MW (6 November and 4 December 2026, the footnote's "Oracle 1,300 MW", a data-center company named without "data center", beside Vantage's 1.3 GW in prose).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 02:38 UTC

- **C940-533, eye read 282, drawn with `--fewest` (table138, seed 94282; `runs/c940/eye282/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. One note on the method: before the first pass I read C940-462 (the listed ruling on Sempra's decks of 2 April and 6 August 2024, row by row), not any row's settled verdict, to place the two Oncor slide rows of 6 August 2024 drawn here.
  - After the full read: 44 right, 15 Known limits, 1 not sure (Q4 1). The 15 Known limits are each listed: Oncor's slide of 6 August 2024 whose text runs together (15 GW and 25 GW) and its 27 GW "Eligible" (6 August 2026); NorthWestern's slides with no state (50 MW, 3 September 2025; 75 MW, 5 June 2025); WEC's copies with no state (the I-94 deck's 2.1 GW, 7 November 2025; Cloverleaf, 16 May 2025; Vantage, 4 August 2025) and its "Demand Update" 2.6 GW (6 February 2026); CMS's "450 MW Online" (27 October 2026) and its pipeline chart (5 GW, 28 April 2026); the merger deck's footnote in NextEra's copy, "130+ GW data center opportunity" (18 May 2026, C940-175); CenterPoint's Houston 5 GW with no state (19 February 2026); DTE's 4 GW reading "discussions" (23 March and 5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them three of Fortis's reports of TEP's ~300 MW (1 August 2025, 12 February and 6 May 2026), rightly dropped by Q7's exception, and ConEd's "exceed current capabilities by over 50 MW by 2032" (2 November 2023), a margin over a capability.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,196 reads.

## 02:37 UTC

- **C940-532, eye read 281, drawn with `--fewest` (table138, seed 94281; `runs/c940/eye281/`), both sides read blind (`close.out`): no change; one first-pass slip, mine.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Oncor's footnote in Sempra's deck of 3 March 2025, "Government: 4 requests totaling to 14MW" (K10), carries its label beside its figure and is right, as 16 reads agree. The pass took it for the same deck's listed chart, whose labels stand apart from its values ("Crypto Other Large Load Oil + Gas Utility / Government 3 GW 8 GW 4 GW 3 GW"); the chart's 8 GW, drawn here too (K25), is that Known limit.
  - After the full read: 52 right, 6 Known limits 2 not sure (Q4 2). The 6 Known limits are each listed: FirstEnergy's 14,365 MW (30 July 2025); Oncor's chart of 3 March 2025 (8 GW); DTE's 4 GW reading "discussions" (23 March 2026); NorthWestern's slide with no state (150 MW, 3 September 2025); CenterPoint's ~60 GW of requests with no state (23 October 2025); WEC's Port Washington copy with no state (1 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's 800 MW (7 May 2025 and 3 November 2026) and of TEP's "500 MW to 700 MW at a second site" (1 August 2025). Fortis's report of TEP's ~300 MW (6 May 2026) is rightly dropped by Q7's exception.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,136 reads.

## 02:36 UTC

- **C940-531, eye read 280, drawn with `--fewest` (table138, seed 94280; `runs/c940/eye280/`), both sides read blind (`close.out`): no change; two first-pass slips, both mine, each a ruling already made.**
  - Kept, first pass: 58 of 60 as settled. CenterPoint's cumulative energization chart of 28 July 2026 ("Batch Zero eligible submissions ... ~3 GWs", K8) is the listed Known limit of that chart; the pass read it right. Oncor's slide in Sempra's deck of 2 April 2024 ("to increase demand ~4x to more ... than 26 GW by 2040", K23) is right, not stated, since mend 129 (C940-462: the same slide's 2.6 GW queue is the listed limit); the pass took it for the listed kind, the slip of C940-408 and C940-447.
  - After the full read: 37 right, 20 Known limits, 3 not sure (Q4 3). The 20 Known limits are each listed: NorthWestern's slides with no state (500 MW and 50 MW, 3 September 2025; 150 MW, 5 June 2025); WEC's copies with no state (Vantage, 2 March 2026; Port Washington, 11 May 2026; Cloverleaf, 16 May 2025; the I-94 deck's 2.1 GW, 5 December 2025; the 10-Q 2.2 GW, 30 October 2026), its "Demand Update" 2.6 GW (1 April 2026) and its footnote's Oracle 1,300 MW (6 November 2026); CenterPoint's Houston 3.5 GW with no state (23 April 2026), its cumulative charts (~3 GW, 28 July and 27 October 2026) and its category mix (~2 GW, 27 October 2026); AES Indiana's 390 MW (3 November 2026); CMS's ~660 MW (28 April 2026) and "450 MW Online" (27 October 2026); DTE's 4 GW reading "discussions" (28 September 2026); Oncor's 19 GW "Eligible" (5 November 2026) and its request chart of 3 March 2025 (4 GW).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,076 reads.

## 02:35 UTC

- **C940-530, eye read 279, drawn with `--fewest` (table138, seed 94279; `runs/c940/eye279/`), both sides read blind (`close.out`): no change; one first-pass slip, mine.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Black Hills's release of 5 November 2025, "expanding our data center load pipeline to more than 3 GW" with no state (K18, c925:123ad5d30cb16d43), is right, as 16 reads agree. The first pass took it for the Known limit of the same date and figure, the slide's copy that takes WY from "Ready Wyoming" (c925:3f0f8f49d15903f0, settled by hand). Two rows of one figure and day, one right and one a Known limit; the event id tells them apart.
  - After the full read: 51 right, 5 Known limits, 4 not sure (Q4 4: three NorthWestern slide rows read "Development Agreement" and its 10-Q's "these development agreements", 150 MW, 30 July 2026). The 5 Known limits are each listed: CenterPoint's 12.2 GW chart with no state (23 April 2026) and its 10-Q's 10 GW of base load (27 October 2026); WEC's I-94 deck's 2.6 GW with no state (4 September 2026) and its "Adding 500 MW" (1 April 2026); Oncor's 27 GW of base load read asked (6 August 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of TEP's ~300 MW (1 August 2025), rightly dropped by Q7's exception (TEP's own 10-Q row stands).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 15,016 reads.

## 02:34 UTC

- **C940-529, eye read 278, drawn with `--fewest` (table138, seed 94278; `runs/c940/eye278/`), both sides read blind (`close.out`): no change; two first-pass slips, each on a listed Known limit.**
  - Kept, first pass: 58 of 60 as settled. Both differences are this pass's. Oncor's "approximately 27 gigawatts of base load" read asked (6 August 2026, K38) is listed at C940-316 (Oncor's base load figures read asked). The merger deck's footnote in NextEra's copy (18 May 2026, K45), whose "130+ GW data center opportunity" runs into the template text, is the listed limit of C940-175; eye reads 168 (C940-407) and 225 (C940-471) first read it right too.
  - After the full read: 47 right, 7 Known limits, 6 not sure (Q4 6, the five NorthWestern slide rows read "Development Agreement" and its 10-Q's "remaining development agreements", 1,250 MW, 5 November 2026). The other 5 Known limits are each listed: CMS's 2022 ~200 MW (27 October 2022); DTE's 4 GW reading "discussions" (30 April 2026); FirstEnergy's 19 GW (27 October 2026); WEC's footnote's Oracle 1,300 MW (4 December 2026); PPL's 2,000 MW of 28 February 2025.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's 1,600 MW (4 November 2025 and 6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,956 reads.

## 02:32 UTC

- **C940-528, eye read 277, drawn with `--fewest` (table138, seed 94277; `runs/c940/eye277/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled. After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3). The 11 Known limits are each listed: Oncor's 14 GW "Eligible" and 24 GW of base load read asked (5 November 2026) and Sempra's 137 GW with no state (25 February 2025); CenterPoint's category mix (5 GW, 27 October 2026); WEC's copies with no state (the I-94 deck's 2.6 GW, 1 June 2026; Vantage, 11 May 2026; Port Washington, 4 August 2025); CMS's 450 MW Online (30 October 2025) and its pipeline chart (5 GW, 28 April 2026); FirstEnergy's ~4 GW of the 27 October 2026 deck; Alliant's QTS Madison 900 MW (7 November 2025).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,896 reads.

## 02:32 UTC

- **C940-527, eye read 276, drawn with `--fewest` (table138, seed 94276; `runs/c940/eye276/`), both sides read blind (`close.out`): no change; one first-pass slip, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Black Hills's 2022 agreement with "the crypto mining customer in Cheyenne, Wyoming, up to 45 megawatts" and its option to expand to 75 MW (3 August 2022, K40), the 75 MW read under agreement from the agreement that holds it, is the Known limit listed at C940-318 (the list's own entry, C940-191); the first pass read it right, as reads before C940-318 did.
  - After the full read: 39 right, 17 Known limits, 4 not sure (Q4 4). The other 16 Known limits are each listed: CenterPoint's Houston figures with no state (2.5 GW and 5 GW of 19 February 2026; 12 GW of 23 April 2026; ~60 GW of requests, 23 October 2025) and its category mix (~10 GW, 27 October 2026); WEC's copies with no state (Vantage, 6 February 2026; Port Washington, 7 November 2025; Cloverleaf, 4 April 2025; the I-94 decks' 2.6 GW of 11 May 2026 and 2.1 GW of 7 November 2025) and its "Adding 500 MW" (6 February 2026); CMS's Corning "~100 MW signed in 2025" and its pipeline chart (2 GW, 30 October 2025); DTE's 4 GW reading "discussions" (5 November 2026); Oncor's 24 GW of base load read asked (5 November 2026) and its request chart of 3 March 2025 (3 GW).
  - Drawn here and read right, beside the listed kinds: WEC's Port Washington copies that give WI (3 August, 6 November and 4 December 2026); FirstEnergy's 8-K sentence on ~4 GW in negotiations (27 October 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 1,600 MW (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,836 reads.

## 02:30 UTC

- **C940-526, eye read 275, drawn with `--fewest` (table138, seed 94275; `runs/c940/eye275/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3). The 11 Known limits are each listed: CenterPoint's 10-Q "approximately two gigawatts of its previously submitted studied load demand" read asked (27 October 2026, beside the 10 GW of base load) and its Houston 8 GW with no state (23 April 2026); WEC's copies with no state (Port Washington, 2 March 2026; Vantage, 1 June 2026; the 10-Q 2.2 GW, 4 August 2026) and its footnote's Microsoft/SE WI 3,200 MW (4 December 2026); the merger deck's Dominion 51 GW and 15 GW given VA; DTE's 4 GW reading "discussions" (15 May 2026); NorthWestern's slide with no state (250 MW, 3 September 2025); CMS's pipeline chart (900 MW, 30 October 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 800 MW (7 May 2025). The blind read marked NextEra's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" (18 May 2026) right with a doubt: the deck's text (`runs/c925/raw/nextera/...tm2614888d1_ex99_2.htm.txt.gz`) prints footnote 4 but not the mark that places it. The listed rule already answers it: "A footnote that splits a slide's pipeline by company, with no load word beside the figures, is not taken" (the combined 132 GW, eye read 32), and the three figures come to more than 129.5 GW (48.5 + 21 + more than 60), near the combined 132 GW. The note is in `close.out`; nothing changes.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,776 reads.

## 02:28 UTC

- **C940-525, eye read 274, drawn with `--fewest` (table138, seed 94274; `runs/c940/eye274/`), both sides read blind (`close.out`): no change; one first-pass slip, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: NextEra's copy of the merger deck's "FPL: Internal forecast, includes 8 GW of large load at FPL through 2032" (18 May 2026, K30), its state blank, is the listed Known limit "a slide naming no state gives no state" (the merger deck's FPL 8 GW and Dominion VA's 51 GW); the first pass read it right.
  - After the full read: 45 right, 14 Known limits, 1 not sure (Q4 1). The other 13 Known limits are each listed: CenterPoint's Houston 7.5 GW with no state (19 February and 23 April 2026) and its cumulative chart (13 GW and 4 GW, 28 July 2026); Oncor's 5 GW "Potential" (5 November 2026) and its slides of 2 April 2024 (2.6 GW) and 6 August 2024 (24 GW); NorthWestern's slide with no state (150 MW and 175 MW, 3 September 2025); WEC's "Demand Update" 2.6 GW (6 February 2026) and "Adding 500 MW" (2 March 2026); FirstEnergy's Ohio "+30,000MW" (8 November 2024); CMS's pipeline chart (5 GW, 30 October 2025).
  - Drawn here and read right, beside the listed kinds: Black Hills's "large-load demand pipeline of more than 3 GW in Wyoming" (5 August 2026), WY from its own words; WEC's Vantage copies that give WI (4 September and 4 December 2026); ConEd's 47 MW.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, each listed: PG&E's deck of 24 April 2025 (C940-222); Fortis's report of ITC's 800 MW (3 November 2026), by Q7's default. Its report of TEP's ~300 MW approved by the ACC (12 February 2026) is rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,716 reads.

## 02:27 UTC

- **C940-524, eye read 273, drawn with `--fewest` (table138, seed 94273; `runs/c940/eye273/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. Black Hills's 3 GW of 4 February 2026 was drawn in both its rows (the release, K15, and the slides, K3), the two rows first passes read right at C940-518 and C940-521; this pass read both as the listed Known limit, and its 3 GW WY of 5 November 2025 (K50) too.
  - After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2). The other 7 Known limits are each listed: WEC's "Demand Update" 2.6 GW (2 March 2026) and its copies with no state (Vantage, 7 November 2025 and 25 June 2025; Cloverleaf, 3 March 2025); AES's 10-Q sub-bullet (1.2 GW, 1 August 2024); CenterPoint's Houston ~4.2 GW with no state (23 April 2026); FirstEnergy's "+17,500MW" of load studies (8 November 2024).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's 1,600 MW and 800 MW (7 May 2025) and of TEP's 500 to 700 MW (1 August 2025). Its report of TEP's ~300 MW (6 May 2026) is rightly dropped, TEP's own 10-Q rows standing (two drawn here, K4 and K23).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,656 reads.

## 02:26 UTC

- **C940-523, eye read 272, drawn with `--fewest` (table138, seed 94272; `runs/c940/eye272/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 55 right, 2 Known limits, 3 not sure (Q4 2; Q6 1, AES's 310 MW of retail supply, 28 February 2025). The 2 Known limits are each listed: NorthWestern's slide with no state (75 MW, 3 September 2025); CMS's Corning "~100 MW signed in 2025" (27 October 2026), the row eye266's first pass read right (C940-517) and this one did not.
  - Drawn here and read right, beside the listed kinds: CMS's "~110 MW signed YTD" (28 April 2026); NorthWestern's "Letter of Intent + Development Agreement" rows read as asked (150 MW of 9 December 2025, 500 MW of 12 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of TEP's 500 to 700 MW (1 August 2025) and of ITC's 1,600 MW (6 May 2026). AES's 10-K/A pay table, "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW | 107%" (30 April 2026), the blind read marked right with a doubt; it is settled right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,596 reads.

## 02:20 UTC

- **C940-522, eye read 271, drawn with `--fewest` (table138, seed 94271; `runs/c940/eye271/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 43 right, 12 Known limits, 5 not sure (Q4 4; Q5 1, NextEra's 16.5 GW of 21 October 2026). The 12 Known limits are each listed: CenterPoint's 10-Q 10 GW of base load (27 October 2026) and its ~57 GW of requests with no state (29 September 2025); WEC's Oracle 1,300 MW footnote (6 November 2026); PPL's 2,000 MW (28 February 2025); NorthWestern's slides with no state (50 MW, 3 September 2025 and 5 June 2025); AES Indiana's 390 MW (3 November 2026); Oncor's 27 GW (6 August 2026) and its slide of 6 August 2024 (15 GW); CMS's pipeline chart (2 GW, 28 April 2026); Evergy's 1.4 GW letter of intent with Digital Realty (5 November 2026, C940-318); the merger deck's 130 GW template text, Dominion's VA copy.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits, each listed: Fortis's reports of ITC's 1,600 MW (7 May 2025) and of its 800 MW (3 November 2026), by Q7's default; PG&E's deck of 24 April 2025 (C940-222).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,536 reads.

## 02:19 UTC

- **C940-521, eye read 270, drawn with `--fewest` (table138, seed 94270; `runs/c940/eye270/`), both sides read blind (`close.out`): no change; three first-pass slips, each on a listed Known limit.**
  - Kept, first pass: 57 of 60 as settled. The three differences are this pass's, each a listed Known limit the first pass read right: WEC's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth" (4 December 2026, K6), its 3,200 MW the kind limit listed for a data-center company named without "data center" (WEC's footnotes naming Microsoft and Oracle); CMS's pipeline chart, 5 GW (28 April 2026, K34); Black Hills's 3 GW of 4 February 2026 in the slides' copy (K51, "BKH | 2025 Fourth Quarter and Full Year Review"), the Known limit listed at C940-454, whose other row of that filing ("Our pipeline exceeds 3 GW", eye267 K13) the first pass of eye267 also read right (C940-518).
  - After the full read: 47 right, 10 Known limits, 3 not sure (Q4 2; Q6 1, AES's "310 MW of retail supply to support data centers throughout Ohio", 28 February 2025). The other 7 Known limits are each listed: Oncor's 14 GW "Eligible" (5 November 2026); WEC's I-94 decks' 2.6 GW with no state (1 June and 4 September 2026), its Cloverleaf copy with no state (16 May 2025) and "Adding 500 MW" (2 March 2026); FirstEnergy's "+17,500MW" of load studies (8 November 2024); CenterPoint's 12.2 GW chart with no state (23 April 2026).
  - Drawn here and read right, beside the listed kinds: CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings for Texas residential & commercial customers" (23 April 2026), TX from the sentence; its 12.2 GW and 8 GW of the same day's release, TX.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's 800 MW (3 November 2026) and of ITC's substation for 300 MW (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,476 reads.

## 02:18 UTC

- **C940-520, eye read 269, drawn with `--fewest` (table138, seed 94269; `runs/c940/eye269/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 37 right, 18 Known limits, 5 not sure (Q4 5). The 18 Known limits, the most of the 45 eye reads 225 to 269 (each `close.out`; eye261 had 17), are each listed: CenterPoint's Houston figures with no state (7.5 GW of 19 February 2026; 7.5 GW and ~4.2 GW of 23 April 2026; ~60 GW of requests of 23 October 2025) and its cumulative chart (3 GW, 28 July 2026); CMS's pipeline chart (5 GW, 30 October 2025), Corning's ~660 MW (28 April 2026) and 2022's ~200 MW; Oncor's 24 GW of base load read asked (5 November 2026) and its request chart of 3 March 2025 (4 GW); Sempra's 137 GW of 25 February 2025 with no state; NorthWestern's slides with no state (175 MW, 3 September 2025; 50 MW, 5 June 2025); WEC's copies with no state (Vantage, 4 August 2025; Cloverleaf, 3 March 2025) and its "Demand Update" 2.6 GW (2 March 2026); DTE's 4 GW reading "discussions" (15 May 2026); Alliant's QTS Madison site, 900 MW (7 November 2025).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of TEP's 500 to 700 MW at a second site (1 August 2025) and of ITC's 800 MW (3 November 2026). Its report of TEP's ~300 MW (1 August 2025) is rightly dropped, TEP's own 10-Q row standing (K26, 4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,416 reads.

## 02:17 UTC

- **C940-519, eye read 268, drawn with `--fewest` (table138, seed 94268; `runs/c940/eye268/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 8 Known limits, 5 not sure (Q4 5, NorthWestern's development agreements read under agreement, one of them, 12 February 2026, under "Letter of Intent + Development Agreement"). The 8 Known limits are each listed: CenterPoint's Houston figures with no state (3.5 GW and 8 GW, 23 April 2026) and its category mix (5 GW, 27 October 2026); Oncor's 5 GW "Potential" (5 November 2026); CMS's pipeline chart (900 MW, 30 October 2025); WEC's copies with no state (Vantage, 2 March 2026; Port Washington, 11 May 2026; the I-94 deck's 2.1 GW, 5 December 2025).
  - Drawn here and read right, beside the listed kinds: WEC's copies that give WI (Vantage, 6 November 2026; Port Washington, 6 November 2026; the 10-Q 2.2 GW of 7 May and 4 August 2026); NextEra's copy of Dominion VA's 10.4 GW with the state blank (C940-298).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits, each listed: PSE&G's 9,400 MW of large load inquiries (5 August 2025); PG&E's deck of 24 April 2025 (C940-222); Fortis's report of TEP's 600 MW (1 August 2025), by Q7's default.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,356 reads.

## 02:16 UTC

- **C940-518, eye read 267, drawn with `--fewest` (table138, seed 94267; `runs/c940/eye267/`), both sides read blind (`close.out`): no change; one first-pass slip, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Black Hills's "pipeline exceeds 3 GW" of 4 February 2026 (K13), WY taken from the tariff its 600 MW is served under, is the Known limit listed at C940-454; the first pass read it right, as reads before C940-454 did.
  - After the full read: 45 right, 11 Known limits, 4 not sure (Q4 4: NorthWestern's slides of 9 December 2025, 27 May and 9 September 2026, and its 10-Q of 5 November 2026, "remaining development agreements", 75 MW growing to about 1,250 MW, state blank). The other 10 Known limits are each listed: WEC's Vantage copies with no state (7 November 2025, 11 May 2026), its 10-Q 2.2 GW with no state (30 October 2026) and its "Adding 500 MW" (1 April 2026); CenterPoint's category mix (~2 GW, 27 October 2026) and its cumulative chart (13 GW, 28 July 2026); CMS's "450 MW Online" (27 October 2026) and its pipeline chart (2 GW, 30 October 2025); DTE's 4 GW reading "discussions" (23 March 2026); the merger deck's Dominion 51 GW.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 1,600 MW (6 May 2026). The blind read marked CenterPoint's slide heads "~68GW" (24 April 2025) and "~74GW" (24 July 2025) right with a doubt, the slide's label for them not being in the text read; both are settled right (`settled_dropped.csv`).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,296 reads.

## 02:15 UTC

- **C940-517, eye read 266, drawn with `--fewest` (table138, seed 94266; `runs/c940/eye266/`), both sides read blind (`close.out`): no change; one first-pass slip, on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: CMS's new-load chart of 27 October 2026, Corning's "~100 MW signed in 2025" (K18), is the listed Known limit ("a chart's values with no label in the text are read by the words nearest them"); the first pass read it right.
  - After the full read: 43 right, 12 Known limits, 5 not sure (Q4 5). The other 11 Known limits are each listed: FirstEnergy's 19 GW and its ~4 GW of the deck of 27 October 2026; NorthWestern's slide with no state (150 MW, 3 September 2025); WEC's 10-Q 2.2 GW with no state (4 August 2026), its "Demand Update" 2.6 GW and "Adding 500 MW" (6 February 2026) and its Oracle 1,300 MW footnote (4 December 2026); the merger deck's 15 GW given VA and its 130 GW template text (18 May 2026); Oncor's slide of 6 August 2024 (24 GW) and its request chart of 3 March 2025 (3 GW).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's substation for 300 MW (6 May 2026), of ITC's 800 MW (7 May 2025) and of TEP's 600 MW (1 August 2025). Its report of TEP's ~300 MW (1 August 2025) is rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,236 reads.

## 02:14 UTC

- **C940-516, eye read 265, drawn with `--fewest` (table138, seed 94265; `runs/c940/eye265/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2). The 8 Known limits are each listed: CenterPoint's category mix (~10 GW, 27 October 2026) and its Houston 5 GW with no state (19 February 2026); WEC's copies with no state (Vantage, 6 February 2026; the I-94 deck's 2.6 GW, 11 May 2026) and its "Demand Update" 2.6 GW (1 April 2026); CMS's "450 MW Online" (30 October 2025); Oncor's slide of 6 August 2024 (15 GW); the merger deck's 130 GW template text, Dominion's VA copy (18 May 2026).
  - Drawn here and read right, beside the listed kinds: ConEd's 47 MW (K30, the row C940-512 names); WEC's copies that give WI (the 10-K's Vantage 1.3 GW of 20 February 2026, the 10-Q's 2.6 GW of 7 May 2026); FirstEnergy's "2024 Data Center Peak load 70MW+" with the state blank (8 November 2024).
  - Dropped, read blind: 60 of 60 as settled, all right; Fortis's report of TEP's ~300 MW (1 August 2025) among them, rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,176 reads.

## 02:13 UTC

- **C940-515, eye read 264, drawn with `--fewest` (table138, seed 94264; `runs/c940/eye264/`), both sides read blind (`close.out`): no change; three first-pass slips, each on a listed Known limit.**
  - Kept, first pass: 59 of 60 as settled. The difference is this pass's: Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026, K19), large load with data centers not named though the sentence names a data-center company, is the Known limit listed at C940-318; the first pass read it right, as reads before C940-318 did.
  - After the full read: 44 right, 14 Known limits, 2 not sure (Q4 2). The other 13 Known limits are each listed: DTE's 4 GW reading "discussions" (30 April and 28 September 2026); Oncor's 24 GW of base load read asked and its 19 GW "Eligible" (5 November 2026); Oncor's slide of 2 April 2024 (2.6 GW); CenterPoint's Houston figures with no state (2.5 GW of 19 February 2026, 12 GW of 23 April 2026) and its cumulative chart (4 GW, 28 July 2026); WEC's copies with no state (Vantage 1 June 2026, Cloverleaf 4 April 2025, Port Washington 7 November 2025); AES's 10-Q sub-bullet (1.2 GW, 1 August 2024); NorthWestern's slide with no state (250 MW, 3 September 2025).
  - Dropped, read blind: 58 of 60 as settled; the two differences this pass's, each a listed Known limit the blind pass read right: ConEd's list of commercial customers, Etihad Park's 6 to 50 MW left out (5 November 2026, D6); PG&E's deck of 24 April 2025, outside chain 900's table (D36, C940-222). The third Known limit is Fortis's report of ITC's substation for 300 MW (6 May 2026), by Q7's default; its reports of TEP's ~300 MW (1 August 2025 and 6 May 2026) are rightly dropped, TEP's own 10-Q rows standing (two drawn here, K1 and K28).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,116 reads.

## 02:12 UTC

- **C940-514, eye read 263, drawn with `--fewest` (table138, seed 94263; `runs/c940/eye263/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 9 Known limits, 3 not sure (Q4 2; Q5 1, NextEra's 16.5 GW of "definitive agreements for three federal hub projects with two in Texas and one in Pennsylvania", 21 October 2026). The 9 Known limits are each listed: WEC's Port Washington copy with no state (2 March 2026); FirstEnergy's Ohio "+30,000MW" (8 November 2024, C940-334); Oncor's 27 GW of base load read asked (6 August 2026); CMS's pipeline chart (2 GW, 28 April 2026) and Corning's "~100 MW signed in 2025" (28 April 2026); CenterPoint's Houston "57GWs" of requests with no state (29 September 2025); NorthWestern's slides with no state (5 June and 3 September 2025); DTE's 4 GW reading "discussions" (5 November 2026). WEC's Port Washington copy that gives WI (3 August 2026, K60) and CMS's "~110 MW signed YTD" (K37), the right rows beside two of them, are read right.
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 Known limits by Q7's default, Fortis's reports of ITC's 1,600 MW (7 May and 4 November 2025, 6 May 2026) and of its 800 MW (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 14,056 reads.

## 02:11 UTC

- **C940-513, eye read 262, drawn with `--fewest` (table138, seed 94262; `runs/c940/eye262/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 7 Known limits, 6 not sure (Q4 6, NorthWestern's development agreements read under agreement). The 7 Known limits are each listed: CMS's pipeline chart (5 GW, 30 October 2025); WEC's Vantage copy with no state (6 February 2026); AES Indiana's 390 MW (3 November 2026); CenterPoint's cumulative chart (3 GW, 28 July 2026); the merger deck's 130 GW template text (NextEra's copy, 18 May 2026); DTE's 4 GW reading "discussions" (15 May 2026); Black Hills's 3 GW of 5 November 2025, its state taken from the slide.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 800 MW (3 November 2026). Its report of TEP's ~300 MW (12 February 2026) is rightly dropped, TEP's own 10-Q row standing (drawn here too, K51).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,996 reads.

## 02:10 UTC

- **C940-512, probe: the generic reader's rows that leave the state blank (`runs/c940/probe_ids/blank_state.py`, `blank_state138.out`): no verdict changes.**
  - Why: the first-pass slips of C940-502 fall most on rows whose words read right and whose state column is empty. This probe takes every row of the 751 whose state is blank (193) and asks whether its own sentence, or the text read before it, names a US state, by full name or by a postal code standing alone. Codes that are also common words (IN, OR, ME and the like) count only by full name.
  - By settled verdict: 120 right (a state named in the sentence 28, in the text before only 6, none 86); 70 Known limits (37, 3, 30); 3 not sure (1, 0, 2).
  - The 28 right rows whose sentence names a state are each a figure the sentence sets over more than one state, or a state word that is part of a company's name: AEP's "primarily in Ohio, Texas and Indiana" and "primarily in Texas" (6 rows); FirstEnergy's decks and releases that name states beside a company-wide figure, by state column or by another bullet ("West Virginia demand up 137% to 4.3 GW" beside the 6.4 GW contracted, 28 July 2026) (15); Alliant's "Interstate Power and Light Company (IPL) and Wisconsin Power and Light Company (WPL)" and its 3.4 GW total after "an approximately 370 MW electric service agreement in Iowa" (3); Idaho Power's 2,000 MW, the state word in the company's name (4). None is a figure the document gives to one state.
  - The 30 Known limits whose sentence and text before name no state are the listed kinds: CenterPoint's Houston figures and its Batch Zero charts (18), WEC's I-94 decks (6), the merger deck's Dominion VA 51 GW, Sempra's 137 GW of 25 February 2025, PPL's 2,000 MW (a company named only before), AES's 1.2 GW sub-bullet and FirstEnergy's 14,365 MW and ~95 GW (each listed for its stage or kind).
  - A second check takes the listed kind "a place named only by its city gives no state" and looks for a named place (a hand list of 44 cities and sites these filings name) in the right rows that name no state. It finds one: ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026), settled right in 15 reads. Its text names a site, not a city, and no state. The row is the parent's, and Consolidated Edison's companies serve NY and NJ in EIA-861 (`docs/state/c925/utility_list.csv`), so the reader leaves the state blank, as it does for Dominion VA's figures (C940-298). The listed kind names a city; this row names none, and its settled verdict stands. It is the one right row of the 120 whose state a gazetteer, not its text, would give.
  - The settled counts do not move: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 02:07 UTC

- **C940-511, eye read 261, drawn with `--fewest` (table138, seed 94261; `runs/c940/eye261/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 40 right, 17 Known limits, 3 not sure (Q4 3). The 17 Known limits are each listed: WEC's decks with no state (2.6 GW, 1 June 2026; Port Washington, 2 March 2026; Vantage, 11 May 2026), its "Adding 500 MW" (6 February 2026) and "Demand Update" 2.6 GW (2 March 2026); CenterPoint's cumulative chart (4 and 13 GW, 28 July 2026); NorthWestern's slide of 3 September 2025 with no state (two rows, 500 and 50 MW); DTE's 4 GW reading "discussions" (23 March 2026); FirstEnergy's ~4 GW of the deck of 27 October 2026 (C940-280) and its Ohio "+30,000MW" (8 November 2024, C940-334); Oncor's 24 GW of base load read asked (5 November 2026) and its slide of 2 April 2024 (2.6 GW); CMS's pipeline chart (900 MW, 30 October 2025) and its 660 MW (28 April 2026); Black Hills's 3 GW of 5 November 2025, its state taken from the slide. FirstEnergy's 8-K sentence of the same day, "in active negotiations for approximately 4 gigawatts of additional load", drawn here too (K56), is right.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's substation for 300 MW (6 May 2026). Its report of TEP's ~300 MW (1 August 2025) is rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,936 reads.

## 02:06 UTC

- **C940-510, eye read 260, drawn with `--fewest` (table138, seed 94260; `runs/c940/eye260/`), both sides read blind (`close.out`; no settled verdict looked up before both files were written): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 3; Q6 1, AES's "310 MW of retail supply to support data centers throughout Ohio", 28 February 2025). The 9 Known limits are each listed: CenterPoint's Houston figures with no state (5 GW "Committed", 19 February 2026; 8 GW of data centers on the deck of 23 April 2026) and its category mix (5 GW, 27 October 2026); FirstEnergy's "+17,500MW" (8 November 2024); NorthWestern's slide with no state (5 June 2025); WEC's "Demand Update" 2.6 GW (1 April 2026); Oncor's 5 GW taking the next label's "Potential" (5 November 2026); the merger deck's 15 GW given VA from a list (NextEra's copy, 18 May 2026); CMS's pipeline chart (2 GW, 28 April 2026). WEC's Port Washington copy that gives WI (6 November 2026, K14; the kind of copy C940-509's slip was, there of 3 August 2026) and CMS's "~110 MW signed YTD" (28 April 2026, K49; a first-pass slip at C940-392 and C940-474) are right.
  - Dropped, read blind: 60 of 60 as settled, all right, among them Fortis's two reports of TEP's ~300 MW (1 August 2025), rightly dropped because TEP's own 10-Q row stands (drawn here too, K19).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,876 reads.

## 02:05 UTC

- **C940-509, eye read 259, drawn with `--fewest` (table138, seed 94259; `runs/c940/eye259/`): one first-pass slip on the kept side, and one dropped sentence not read blind; no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K19, WEC's Port Washington "potential" 3.5 GW of 3 August 2026, which I marked a Known limit. That copy gives WI and is right; only the Port Washington copies with no state are the listed limit. Eye read 250 (C940-499) drew both, the copy with no state (K5, a Known limit) and this row (K23), which that pass read as right. The settled verdict stands.
  - After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2). The 8 Known limits are each listed: Alliant's QTS Madison site (900 MW, 7 November 2025); CMS's pipeline chart (5 GW, 28 April 2026); DTE's 4 GW reading "discussions" (30 April and 28 September 2026); Black Hills's 3 GW of 4 February 2026; NorthWestern's slide of 3 September 2025 with no state; WEC's footnote figure (Oracle's 1,300 MW, 6 November 2026); FirstEnergy's 19 GW (27 October 2026).
  - Dropped: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's report of TEP's 500 to 700 MW (1 August 2025, Q7's default) and D40, PG&E's deck of 24 April 2025 (C940-222). D40 was not read blind. Before writing the dropped file I checked that it is the same sentence as D33 of eye read 241 (C940-489), and the check printed its settled verdict. I had already taken it for that deck from its head, but the record does not show that, so `close.out` carries D40 as a note. Its "differences ['40']" lists that note; the blind file and the settled verdict agree. From here on, a check that a sentence was read before is made only after the dropped file is written. Fortis's report of TEP's ~300 MW (1 August 2025) is rightly dropped.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,816 reads.

## 02:03 UTC

- **C940-508, eye read 258, drawn with `--fewest` (table138, seed 94258; `runs/c940/eye258/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 10 Known limits, 4 not sure (Q4 4). The 10 Known limits are each listed: Sempra's 137 GW of 25 February 2025 with no state; Oncor's request chart of 3 March 2025 (4 GW); the merger deck's Dominion VA 51 GW (18 May 2026), settled as "a slide naming no state gives no state"; WEC's copies with no state (Cloverleaf, 4 April 2025; WEC Energy Group's 10-Q copy of the 2.2 GW, 30 October 2026), its "Demand Update" 2.6 GW (6 February 2026) and its footnote figure (Oracle's 1,300 MW, 4 December 2026); CMS's 2022 ~200 MW (27 October 2022) and its 450 MW Online (27 October 2026); CenterPoint's Houston 2.5 GW under construction with no state (19 February 2026). The merger slide's 21 GW, drawn here too (K51), reads another body's, asked, and is right (C940-299).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 800 MW (3 November 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,756 reads.

## 02:03 UTC

- **C940-507, eye read 257, drawn with `--fewest` (table138, seed 94257; `runs/c940/eye257/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 10 Known limits, 4 not sure (Q4 4). The 10 Known limits are each listed: Oncor's slides of 6 August 2024 whose text runs together (24 GW and 15 GW), its 27 GW of base load read asked (6 August 2026) and the 14 GW "Eligible" of its Batch Zero chart (5 November 2026), each class read by the words nearest it; CenterPoint's category mix (10 and 2 GW, 27 October 2026) and its 10-Q's 10 GW of base load read asked (27 October 2026); AES's 10-Q 1.2 GW, a sub-bullet whose lead-in the extract did not keep (1 August 2024, C940-315); DTE's 4 GW reading "discussions" (5 November 2026); NorthWestern's slide with no state (5 June 2025). The same 1.2 GW in AES's 8-K of that day ("Signed agreements to support 1.2 GW of new data center load at US utilities"), drawn here too (K21), is right.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of TEP's 600 MW (1 August 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,696 reads.

## 02:02 UTC

- **C940-506, eye read 256, drawn with `--fewest` (table138, seed 94256; `runs/c940/eye256/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. This draw held three rows that caught earlier first passes (NorthWestern's slide of 3 September 2025, C940-500; CenterPoint's Houston ~4.2 GW, C940-487; Oncor's request chart of 3 March 2025, C940-499), each read here as the Known limit it is.
  - After the full read: 40 right, 16 Known limits, 4 not sure (Q4 4). The 16 Known limits are each listed: WEC's decks with no state (2.6 GW, 11 May and 4 September 2026; 2.1 GW, 5 December 2025; Cloverleaf, 3 March and 16 May 2025); CenterPoint's Houston figures with no state (60 GW of requests, 23 October 2025; ~4.2 GW "Committed" and the 12.2 GW chart, 23 April 2026; 7.5 GW under construction, 19 February 2026); CMS's 450 MW Online (30 October 2025), its pipeline chart (2 GW, 30 October 2025) and Corning's "~100 MW signed in 2025" (28 April and 27 October 2026); NorthWestern's slide of 3 September 2025 with no state; PPL's 2,000 MW of 28 February 2025; Oncor's request chart of 3 March 2025 (3 GW).
  - Dropped, read blind: 60 of 60 as settled, all right, among them Fortis's report of TEP's ~300 MW (1 August 2025), rightly dropped because TEP's own 10-Q row stands (drawn here too, K3).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,636 reads.

## 02:01 UTC

- **C940-505, eye read 255, drawn with `--fewest` (table138, seed 94255; `runs/c940/eye255/`), both sides read blind (`close.out`): one first-pass slip, no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K38, the merger slide's "Large Load Pipeline GW ... 132 GW" (Dominion's copy, 18 May 2026), which I marked a Known limit for the template text that runs through it. The 132 GW reads another body's, asked, settled right since mend 116, and the template text is not a listed limit for it (C940-299); the settled verdict stands. The same deck's 130 GW given VA, drawn here too (K25), is the listed Known limit.
  - After the full read: 49 right, 10 Known limits, 1 not sure (Q4, NorthWestern's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026). The other 9 Known limits are each listed: CenterPoint's Houston figures with no state (more than 12 GW firmly committed and 3.5 GW under construction, 23 April 2026; "57GWs" of interconnection requests, 29 September 2025); WEC's copies with no state (Port Washington, 7 November 2025 and 11 May 2026; Vantage, 2 March and 1 June 2026) and its "Adding 500 MW" (2 March 2026); Black Hills's 3 GW of 4 February 2026. WEC's copies that give WI (its two 10-Q copies of Vantage's 1.3 GW, 30 October 2026, and the decks of 4 September and 4 December 2026) are right.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of TEP's 500 to 700 MW (1 August 2025) and of ITC's 1,600 MW (7 May and 4 November 2025). Its two reports of TEP's ~300 MW agreement (1 August 2025 and 6 May 2026) are rightly dropped, TEP's own 10-Q row standing (drawn here too, K60).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,576 reads.

## 02:00 UTC

- **C940-504, eye read 254, drawn with `--fewest` (table138, seed 94254; `runs/c940/eye254/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 9 Known limits, 3 not sure (Q4 3). The 9 Known limits are each listed: CMS's 450 MW Online (30 October 2025) and its 2022 ~200 MW (27 October 2022); CenterPoint's cumulative chart (4 GW, 28 July 2026); WEC's copies with no state (Port Washington, 2 March 2026; the 2.1 GW deck, 5 December 2025; WEC Energy Group's 10-Q copy of the 2.2 GW, 30 October 2026) and its "Demand Update" 2.6 GW (1 April 2026); the merger deck's 130 GW template text given VA (18 May 2026); DTE's 4 GW reading "discussions" (28 September 2026). Dominion's own 10.4 GW under electric service agreements and NextEra's copy of it (18 May 2026), and the merger deck's FPL 8 GW given FL, are right as listed.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's 800 MW (3 November 2026) and of TEP's 600 MW and 500 to 700 MW (1 August 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,516 reads.

## 01:59 UTC

- **C940-503, eye read 253, drawn with `--fewest` (table138, seed 94253; `runs/c940/eye253/`), both sides read blind (`close.out`): one first-pass slip, no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K7, DTE's 4 GW of 30 April 2026 ("Multiple other opportunities with hyperscalers and other customers for an additional 3-4 GW of new load"), which I read as right. The row takes "discussions" from the ~2 GW bullet before it, a listed Known limit, and the settled verdict stands. The ~2 GW of "discussions" of the same deck, drawn here too (K41), is right.
  - After the full read: 41 right, 15 Known limits, 4 not sure (Q4 4). The other 14 Known limits are each listed: CenterPoint's category mix of 27 October 2026 (10, 5 and 2 GW) and its Houston figures with no state (5 GW "Committed" and 2.5 GW under construction, 19 February 2026); WEC's footnote figure (Oracle's 1,300 MW, 4 December 2026) and its copies with no state (Cloverleaf, 16 May 2025; Vantage, 11 May 2026); the merger deck's 130 GW template text (18 May 2026); FirstEnergy's 19 GW (27 October 2026); CMS's 450 MW Online (27 October 2026); NorthWestern's slide with no state (5 June 2025); AES Indiana's 390 MW (3 November 2026); Oncor's 24 GW of base load read asked (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,456 reads.

## 01:58 UTC

- **C940-502, probe: C940-475's first-pass probe run again over 24 more eye reads (`runs/c940/probe_ids/firstpass_misses.py`, `firstpass_misses138b.out`): no verdict changes.**
  - It now reads 141 eye reads with a first pass (eye107 to eye252), 8,431 row reads: 8,226 (97.6%) as settled today, 205 differing. By settled verdict: Known limits, 145 of 1,477 reads differ (9.8%); not sure, 6 of 555 (1.1%); right, 54 of 6,399 (0.8%). Against the verdicts as they stood at each read, 194 differ (97.7% agree). 119 rows have been read differently at least once (111 at C940-475), and 48 at least twice (48 then).
  - The 24 reads since C940-475 (eye229 to eye252) differ in 10 of 1,440 row reads (0.7%), against 195 of 6,991 (2.8%) before. Eight of the 10 fall in the 16 `--fewest` draws (eye237 to eye252, 8 of 960): 6 a listed Known limit read as right (6 of the 192 Known-limit row reads in those draws, 3.1%, against 11.5% at C940-475), 2 a right row read as a Known limit (FirstEnergy's 10-Q ~4 GWs, C940-487; Dominion VA's 11.1 GW, C940-501). The other two are of eye229 (a not sure read as right, a Known limit read as right).
  - The 6 Known limits read as right: NorthWestern's slide of 3 September 2025 with no state (three rows, its 500, 150 and 50 MW: C940-487, C940-500 and C940-501), CenterPoint's Houston ~4.2 GW with no state (C940-487), FirstEnergy's Ohio "+30,000MW" (C940-498) and Oncor's request chart of 3 March 2025 (C940-499). Each is a row whose words read right and whose limit shows only in one column (the blank state, or a kind or stage taken from the label beside it), the same kind C940-475 found most often missed.
  - What it means: the first passes miss fewer Known limits as the list is read more often, but not none, so each eye read is still closed against the settled verdicts and each difference read in full. The settled counts do not move: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 01:57 UTC

- **C940-501, eye read 252, drawn with `--fewest` (table138, seed 94252; `runs/c940/eye252/`), both sides read blind (`close.out`): two first-pass slips, no settled verdict changed.**
  - Kept, first pass: 58 of 60 as settled; both differences are mine. K42, NorthWestern's slide of 3 September 2025 (a 50 MW Letter of Intent), I read as right: the slide names no state, a listed Known limit. The draw held three rows of that slide (K16, K19, K42) and I marked the other two; it is the third of these reads in which this slide has caught a first pass (C940-487 and C940-500 before it). K50, Dominion's "Dominion VA includes 10.4 GW under Electric Service Agreements, 11.1 GW under Construction Letter of Authorization" (18 May 2026), I marked a Known limit for its blank state; the blank was decided as right ("Dominion VA" a company serving VA and NC, C940-298; Virginia Electric serves two states in EIA-861). Both settled verdicts stand.
  - After the full read: 43 right, 12 Known limits, 5 not sure (Q4 5, NorthWestern's development agreements read under agreement, among them its 10-Q of 30 April 2026, "150 megawatts beginning in late 2027, with growth of up to approximately 1,500 megawatts or more by 2030"). The 12 Known limits are each listed: Sempra's 137 GW of 25 February 2025 with no state; Oncor's 27 GW of base load read asked (6 August 2026); CenterPoint's 10-Q 10 GW of base load (27 October 2026), its Houston figures with no state ("57GWs" of interconnection requests, 29 September 2025) and its 12.2 GW chart (23 April 2026); NorthWestern's slide of 3 September 2025 (three rows); CMS's pipeline chart (2 GW, 28 April 2026); Black Hills's 3 GW of 4 February 2026; WEC's decks with no state (2.6 GW, 4 September 2026; Vantage 1.3 GW, 1 June 2026).
  - Dropped, read blind: 60 of 60 as settled, all right, among them Fortis's report of TEP's ~300 MW (6 May 2026), rightly dropped because TEP's own 10-Q row stands.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,396 reads.

## 01:55 UTC

- **C940-500, eye read 251, drawn with `--fewest` (table138, seed 94251; `runs/c940/eye251/`), both sides read blind (`close.out`): one first-pass slip, no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K44, NorthWestern's slide of 3 September 2025 ("Load: 50 MW expected to grow to 250 MW ... Agreement Status: Letter of Intent"), which I read as right. The slide names no state, a listed Known limit, and the settled verdict stands. It is the second time in these reads that this slide has caught a first pass (K17 of C940-487 was its 500 MW): its Letter of Intent reads as the right "asked", and only the empty state column shows the limit.
  - After the full read: 43 right, 12 Known limits, 5 not sure (Q4 5). The other 11 Known limits are each listed: CenterPoint's cumulative chart (13 GW eligible, 28 July 2026); CMS's pipeline chart (5 GW, 30 October 2025 and 28 April 2026) and its 660 MW (28 April 2026); PPL's 2,000 MW of 28 February 2025; Alliant's QTS Madison site (900 MW, 7 November 2025); Black Hills's 3 GW of 4 February 2026 (its 600 MW of the same sentence is right); WEC's Vantage copy with no state (6 February 2026); DTE's 4 GW reading "discussions" (5 November 2026); FirstEnergy's Ohio "+30,000MW" (C940-334, the slip of C940-498, read rightly this time); Sempra's slide of 6 August 2024 (15 GW).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,336 reads.

## 01:54 UTC

- **C940-499, eye read 250, drawn with `--fewest` (table138, seed 94250; `runs/c940/eye250/`), both sides read blind (`close.out`): one first-pass slip, no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K40, a 3 GW on Oncor's request chart of 3 March 2025, which I read as right. The chart sets its labels apart from its values, a listed Known limit, and the settled verdict stands; the 14 MW of the same chart's "Government: 4 requests totaling to 14MW", drawn here too (K20), is right.
  - After the full read: 47 right, 11 Known limits, 2 not sure (Q4 2, among them NorthWestern's "Letter of Intent + Development Agreement" read under agreement, 12 February 2026; the same slide's 500 MW, read asked, is right). The other 10 Known limits are each listed: WEC's Port Washington copy with no state (11 May 2026) and its "Demand Update" 2.6 GW (2 March 2026); FirstEnergy's ~4 GW of the deck of 27 October 2026; CenterPoint's Houston figures with no state ("nearly 60GWs", 23 October 2025; "~4.2GWs", 23 April 2026; "7.5GWs", 19 February 2026); DTE's 4 GW reading "discussions" (23 March and 15 May 2026); Black Hills's slide "3 GW+" of 5 November 2025; CMS's Corning "~100 MW signed in 2025" (28 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and PSE&G's slides of 5 August 2025 (9,400 MW, C940-291). AES's 10-K/A table row "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW | 107%" (30 April 2026), whose extract keeps no text around the row, is rightly dropped: no load word stands beside either figure.
  - Landing row C940-88 (replacing C940-87) asks for reviews to C940-498.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,276 reads.

## 01:49 UTC

- **C940-498, eye read 249, drawn with `--fewest` (table138, seed 94249; `runs/c940/eye249/`), both sides read blind (`close.out`): one first-pass slip, no settled verdict changed.**
  - Kept, first pass: 59 of 60 as settled. The one difference is mine: K7, FirstEnergy's Ohio slide of 8 November 2024, "42 large load studies >500MW in 2024 estimated at +30,000MW", which I read as right. The row takes "data centers" from the next bullet ("Projected data center growth through 2033 of +4,000MW"), a listed Known limit (C940-334), and the settled verdict stands. The +4,000MW of that next bullet, drawn here too (K51), is right.
  - After the full read: 45 right, 12 Known limits, 3 not sure (Q4 2; Q6 1, AES's "310 MW of retail supply to support data centers throughout Ohio"). The other 11 Known limits are each listed: DTE's 4 GW reading "discussions" (28 September 2026); Sempra's 2.6 GW of 2 April 2024 and its request chart of 3 March 2025 (4 GW); Oncor's 5 GW taking "Potential" (5 November 2026); WEC's footnote figure (Oracle's 1,300 MW, 6 November 2026) and its decks with no state (the 2.6 GW deck, 11 May 2026; Vantage, 2 March 2026; Cloverleaf, 3 March 2025); NorthWestern's slide with no state (5 June 2025); CMS's Corning "~100 MW signed in 2025" (27 October 2026); CenterPoint's Houston "3.5 gigawatts already under construction" with no state (23 April 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,216 reads.

## 01:47 UTC

- **C940-497, eye read 248, drawn with `--fewest` (table138, seed 94248; `runs/c940/eye248/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 14 Known limits, 2 not sure (Q4 2). The 14 Known limits are each listed: DTE's 4 GW reading "discussions" (23 March 2026); WEC's Vantage copy with no state (11 May 2026; the copy with WI of 4 December 2026 is right) and its "Demand Update" 2.6 GW (1 April 2026); CMS's 660 MW (28 April 2026) and "450 MW Online" (27 October 2026); CenterPoint's "~10GWs" eligible as base load (27 October 2026) and its Houston figures with no state ("~2.5GW Under Construction" and "7.5GWs", 19 February 2026; the 12.2 GW chart value, 23 April 2026); NorthWestern's slides with no state (3 September 2025, two rows); FirstEnergy's 19 GW and its ~4 GW of the deck of 27 October 2026 (the 10-Q's ~4 GWs is right); Oncor's 5 GW taking the next label's "Potential" (5 November 2026).
  - CenterPoint's footnote of 27 October 2026, "2030E load growth totals 14 GWs comprised of 12 GWs of Batch Zero demand plus 2 GWs ...", with TX, is right as settled, one of the 14 GW rows.
  - Dropped, read blind: 60 of 60 as settled, all right (Fortis's two reports of TEP's ~300 MW among them).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,156 reads.

## 01:46 UTC

- **C940-496, the review items the hand-settled verdicts cite (`runs/c940/probe_ids/hand_cites.py`, `hand_cites138.out`): every citation resolves; no change.**
  - 152 verdicts are settled by hand (135 of kept rows, 17 of dropped sentences); 43 of them cite review items by number, 90 citations in all. Each cited item is in this review, which holds 495 items before this one.
  - The probe also asks whether each cited item names the row's company. Three citations do not, and each was read: C940-297 and C940-316, cited with C940-423 for CenterPoint's 10 GW of base load (28 July 2026), are the items that set the base-load kind for every company ("base load" and "Batch Zero" are in both); C940-72, cited for Oncor's 5.2 GW of medium load forecast data, is mend 52 itself, which the basis names. Each citation is apt.
  - The other 109 hand-settled verdicts give their reason in words without a number: 54 Known limits and 4 right of kept rows, 45 not sure (Q4, Q5 and Q6, each named), and 5 right and 1 Known limit of dropped sentences. Every settled Known limit of a kept row was read against the Known limits section at C940-445 and again at C940-454, each covered.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 01:45 UTC

- **C940-495, eye read 247, drawn with `--fewest` (table138, seed 94247; `runs/c940/eye247/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4). The 13 Known limits are each listed: CMS's Corning "~100 MW signed in 2025" (28 April 2026), its "450 MW Online" (30 October 2025) and its ~200 MW of 2022; Sempra's 2.6 GW of 2 April 2024; WEC's decks with no state (2.1 GW, 5 December 2025; Port Washington, 11 May 2026); Black Hills's two rows of 3 GW of 4 February 2026 (C940-454); NorthWestern's slides with no state (5 June and 3 September 2025); DTE's 4 GW reading "discussions" (30 April 2026); CenterPoint's "~4.2GWs" with no state (23 April 2026) and its category mix (2 GW, 27 October 2026).
  - NorthWestern's "Letter of Intent + Development Agreement" (12 February 2026, 500 MW), read as asked, is right as settled; Q4 is only the rows read under agreement.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and Fortis's report of TEP's second site, "500 MW to 700 MW" (1 August 2025, Q7's default).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,096 reads.

## 01:45 UTC

- **C940-494, eye read 246, drawn with `--fewest` (table138, seed 94246; `runs/c940/eye246/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 11 Known limits, 2 not sure (Q4 2). The 11 Known limits are each listed: DTE's 4 GW reading "discussions" (5 November 2026); Sempra's "137 gigawatts of potential load" with no state (25 February 2025), its request chart of 3 March 2025 (4 GW) and its slide of 6 August 2024 (15 GW); Oncor's base load read asked (27 GW, 6 August 2026; 24 GW, 5 November 2026); PPL's 2,000 MW of 28 February 2025; CenterPoint's cumulative chart (4 GW, 28 July 2026) and its 10 GW of base load read asked (10-Q of 27 October 2026); WEC's copies with no state (Vantage, 1 June 2026; the 2.6 GW deck, 11 May 2026).
  - Black Hills's sentence of 5 November 2025, "expanding our data center load pipeline to more than 3 GW", is right as settled; the listed Known limit of that day is the slide's "3 GW+".
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's 800 MW (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 13,036 reads.

## 01:44 UTC

- **C940-493, eye read 245, drawn with `--fewest` (table138, seed 94245; `runs/c940/eye245/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 49 right, 7 Known limits, 4 not sure (Q4 4). The 7 Known limits are each listed: AES Indiana's 390 MW; WEC's Port Washington copy with no state (2 March 2026); DTE's 4 GW reading "discussions" (15 May 2026); the merger deck's "130+ GW large load" template text in its VA copy (18 May 2026); CenterPoint's Houston "~5GW Firmly Committed" with no state (19 February 2026); CMS's pipeline chart (5 GW, 28 April 2026) and Corning's "~100 MW signed in 2025" (27 October 2026).
  - Dropped, read blind: 60 of 60 as settled, all right (NextEra's and Dominion's "Assumes 5,000 MW project" among them, a hypothetical).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,976 reads.

## 01:43 UTC

- **C940-492, eye read 244, drawn with `--fewest` (table138, seed 94244; `runs/c940/eye244/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 40 right, 16 Known limits, 4 not sure (Q4 4: three NorthWestern slides reading "Development Agreement" and its 10-Q's 150 MW of "development agreements", 30 April 2026). The 16 Known limits are each listed: FirstEnergy's 19 GW (27 October 2026); DTE's 4 GW reading "discussions" (23 March and 30 April 2026; its "2 GW in advanced discussions" of 5 November 2026, read asked, is right); NorthWestern's slides with no state (3 September 2025, two rows); Oncor's 27 GW of base load read asked (6 August 2026); CenterPoint's "~10GWs" eligible as base load and its category mix (2 GW and 5 GW, 27 October 2026) and its Houston "nearly 60GWs" with no state (23 October 2025); CMS's Corning "~100 MW signed in 2025", its pipeline chart (2 GW, both 28 April 2026) and its "450 MW Online" (30 October 2025); WEC's copies with no state (the 2.2 GW in WEC Energy Group's 10-Q, 30 October 2026; Cloverleaf, 16 May 2025; Vantage, 6 February 2026; Vantage with WI, 6 November 2026, is right).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,916 reads.

## 01:42 UTC

- **C940-491, eye read 243, drawn with `--fewest` (table138, seed 94243; `runs/c940/eye243/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4). The 13 Known limits are each listed: CenterPoint's Houston figures with no state ("~2.5GW Under Construction" and "7.5GWs", 19 February 2026; "nearly 60GWs" of requests, 23 October 2025), its cumulative chart (4 GW, 28 July 2026) and its 10 GW of base load read asked (10-Q of 27 October 2026); WEC's copies with no state (Port Washington, 2 March 2026; the 2.6 GW deck, 11 May 2026; the 2.2 GW in WEC Energy Group's 10-Q, 30 October 2026) and its "Demand Update" 2.6 GW (1 April 2026); CMS's pipeline chart (2 GW) and 660 MW (both 28 April 2026) and its ~200 MW of 2022; Sempra's request chart of 3 March 2025 (4 GW).
  - Two rows read with care, both right as settled: DTE's 4 GW of 6 November 2026 is the top of "3-4 GW of additional pipeline opportunities", read asked under "pipeline", not the 4 GW reading "discussions" that is listed; Black Hills's "additional load requests of 2.5 GW+" (5 November 2025) is not the listed "3 GW+" of that day.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,856 reads.

## 01:41 UTC

- **C940-490, eye read 242, drawn with `--fewest` (table138, seed 94242; `runs/c940/eye242/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 9 Known limits, 3 not sure (Q4 3). The 9 Known limits are each listed: DTE's 4 GW reading "discussions" (28 September and 5 November 2026); Black Hills's 3 GW of 4 February 2026; NorthWestern's slide with no state (3 September 2025); PPL's 2,000 MW of 28 February 2025; Oncor's "approximately 24 GW of large load has been classified as base load", read asked (5 November 2026, C940-316); WEC's Port Washington copy with no state (11 May 2026); CMS's pipeline chart (5 GW, 28 April 2026); CenterPoint's "~4.2GWs" with no state (23 April 2026), the row C940-487's K29 slipped on.
  - Dropped, read blind: 60 of 60 as settled, all right (Fortis's report of TEP's ~300 MW, 1 August 2025, among them).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,796 reads.

## 01:40 UTC

- **C940-489, eye read 241, drawn with `--fewest` (table138, seed 94241; `runs/c940/eye241/`), both sides read blind (`close.out`), and the same-sentence probe run again: one blind slip, no settled verdict changed.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 12 Known limits, 4 not sure (Q4 4). The 12 Known limits are each listed: CenterPoint's Houston figures with no state ("~2.5GW Under Construction", 19 February 2026; "Interconnection requests of nearly 60GWs", 23 October 2025) and its Batch Zero category mix (5 GW, 27 October 2026); Sempra's "137 gigawatts of potential load" with no state (25 February 2025; the same 8-K's other sentence, with TX, "its LC&I interconnection queue of customer requests ... exceeded 137 gigawatts", is right) and its slide of 6 August 2024 (15 GW); AES Indiana's 390 MW; CMS's Corning "~100 MW signed in 2025" (27 October 2026); WEC's copies with no state (Vantage, 11 May 2026; Cloverleaf, 16 May 2025); FirstEnergy's ~4 GW in the deck of 27 October 2026 (C940-280; the 10-Q's sentence of 28 October, right, is drawn here too); Black Hills's 3 GW of 4 February 2026; NorthWestern's slide with no state (3 September 2025).
  - Dropped, read blind: 59 of 60 as settled. The one difference is mine: D33, PG&E's deck of 24 April 2025 ("Data Center Pipeline ... March 2025 Total 8,700"), which I read as rightly dropped. It is outside chain 900's table, a listed Known limit (C940-222), and the settled verdict stands. After the full read: 57 right, 3 Known limits (D33 and Fortis's two reports of ITC's 1,600 MW, 7 May and 4 November 2025). Fortis's two reports of TEP's ~300 MW (1 August 2025, 6 May 2026) are dropped rightly, TEP's own row being the exception Q7's default names.
  - Same sentence, same figure (`runs/c940/probe_ids/same_text_verdicts.py` again, `same_text_verdicts138b.out`): 95 groups of two rows or more. As at C940-342, the verdicts differ in one, where a field the verdict judges differs: WEC's "potential to add an incremental 2.2 GWs", right in Wisconsin Electric's copies (WI) and a Known limit in WEC Energy Group's (no state). Apart from the eye-read counts, the output is the same as before.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,736 reads.

## 01:39 UTC

- **C940-488, eye read 240, drawn with `--fewest` (table138, seed 94240; `runs/c940/eye240/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 12 Known limits, 4 not sure (Q4 4). The 12 Known limits are each listed: WEC's copies with no state (Port Washington, 2 March 2026; Cloverleaf, 16 May 2025; Vantage and the 2.6 GW deck, 11 May 2026); CMS's "450 MW Online" (30 October 2025); Black Hills's 3 GW of 4 February 2026 (C940-454); CenterPoint's "~10GWs" eligible as base load and its Batch Zero category mix (2 GW and 5 GW, all 27 October 2026, C940-423); NorthWestern's slide with no state (3 September 2025, the kind C940-487's K17 slipped on); Sempra's 137 GW of 25 February 2025; AES Indiana's 390 MW.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of TEP's 600 MW (1 August 2025) and of ITC's 1,600 MW (7 May 2025).
  - After four draws by `--fewest` (eye reads 237 to 240, C940-485 to C940-488) every row has been read at least 9 times: 1 row 9 times, 12 rows 10, 183 rows 11.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,676 reads.

## 01:38 UTC

- **C940-487, eye read 239, drawn with `--fewest` (table138, seed 94239; `runs/c940/eye239/`), both sides read blind (`close.out`): three first-pass slips, no settled verdict changed.**
  - Kept, first pass: 57 of 60 as settled. The three differences, each read in full, are mine; each settled verdict stands:
    - K17: I read NorthWestern's Quantica slide of 3 September 2025 as right. The slide gives no state, a listed Known limit.
    - K29: I read CenterPoint's "~4.2GWs Energized in 2029+" (23 April 2026) as right. It is a Houston figure with no state, a listed Known limit.
    - K38: I read FirstEnergy's 10-Q sentence of 28 October 2026 as a Known limit. Its sentence is plain: "FirstEnergy has contracted approximately 8 GWs of capacity and was in active negotiations concerning approximately 4 GWs of additional load", so it is right. The Known limit is the copy in the deck of 27 October 2026 (C940-280), drawn in this read too (K44) and read as settled.
  - After the full read: 41 right, 13 Known limits, 6 not sure (Q4 6, NorthWestern's Development Agreement rows).
  - Dropped, read blind: 60 of 60 as settled, all right. Fortis's report of TEP's ~300 MW (6 May 2026) is dropped rightly: TEP's own 10-Q gives the row (K45 here, right), the exception Q7's default names.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,616 reads.

## 01:37 UTC

- **C940-486, eye read 238, drawn with `--fewest` (table138, seed 94238; `runs/c940/eye238/`), both sides read blind (`close.out`): no change.**
  - Before this read the 60 rows drawn had been read 6 to 10 times (1 row 6 times, 7 rows 7, 8 rows 8, 26 rows 9, 18 rows 10). Now the fewest any row has is 7 (1 row), then 8 (7 rows) and 9 (8 rows); 93 rows have 10.
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 45 right, 11 Known limits, 4 not sure (Q4 4, NorthWestern's Development Agreement rows). The 11 Known limits are each listed: AES Indiana's 390 MW; CenterPoint's "~10GWs" eligible as base load and its Batch Zero category mix (27 October 2026, C940-423); CMS's "450 MW Online" (30 October 2025) and Corning's "~100 MW signed in 2025" (28 April 2026); WEC's copies with no state (Port Washington, 2 March 2026; Vantage and the 2.6 GW deck, 11 May 2026); PPL's 2,000 MW of 28 February 2025; Sempra's slide of 6 August 2024 (15 GW, C940-462); DTE's 4 GW reading "discussions" (30 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, PSE&G's slides of 5 August 2025 (9,400 MW, C940-291) and Fortis's report of ITC's 800 MW (7 May 2025, Q7's default).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,556 reads.

## 01:36 UTC

- **C940-485, eye read 237, the first drawn with `--fewest` (table138, seed 94237; `runs/c940/eye237/`), both sides read blind (`close.out`): no change.**
  - The 60 rows drawn had been read 5 to 9 times (1 row 5 times, 7 rows 6, 8 rows 7, 16 rows 8, 28 rows 9). After this read the fewest any row has is 6 (1 row), then 7 (7 rows), 8 (8 rows) and 9 (26 rows).
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 42 right, 14 Known limits, 4 not sure (Q4 4). The 14 Known limits are each listed: CMS's "450 MW Online" (30 October 2025), its Corning "~100 MW signed in 2025" (28 April 2026, C940-360) and its ~200 MW of 2022 (C940-326); WEC's copies with no state (Port Washington, 2 March 2026; Vantage and the 2.6 GW deck, 11 May 2026; Cloverleaf, 16 May 2025); AES Indiana's 390 MW (C940-317); CenterPoint's "~10GWs" eligible as base load and its Batch Zero category mix (5 GW, both 27 October 2026, C940-423); FirstEnergy's 19 GW and its ~4 GW (27 October 2026, C940-280); Black Hills's 3 GW on the slides of 4 February 2026 (C940-454); DTE's 4 GW reading "discussions" (23 March 2026). The merger deck's FPL 8 GW in Dominion's copy, which reads FL, is settled right, unlike the NextEra copy with no state.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's "up to 1,600 MW" (7 May and 4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,496 reads.

## 01:35 UTC

- **C940-484, a draw of the least-read rows (`runs/c940/sample_eye.py --fewest SETTLED_CSV`), with a test; no table write.**
  - Why: every one of the 751 rows has been read in at least 5 eye reads (C940-475), and a uniform draw keeps returning to rows read 15 times or more. With `--fewest docs/state/c940/settled_verdicts.csv` the draw takes the N rows with the fewest eye reads (counted from each row's `eye_reads`, "eye\d+:" so that "known limits" with its space counts once), ties in the seed's order. Without the option the draw is as before: seed 94236 redrawn gives eye read 236's two samples byte for byte. `eye_draw.sh` now passes options after N on to the draw.
  - Test: `tests/test_session26023_c940_sample_fewest.py` (4 cases: the least-read rows come first, the order follows the reads, a tie follows the seed and repeats, and the draw without the option is unchanged). It copies the script into a temporary tree with its own small extract and table. On the script before this change 3 of the 4 fail; on this one all pass. Added to `runs/c940/chain_tests.txt`: 363 tests pass (`runs/c940/tests_c484.out`). The 81 test files that walk the tree pass too (1,138 passed, 68 skipped, `runs/c940/tests_walk_c484.out`).
  - The settled counts do not move: 751 rows, 573 right, 131 Known limits, 47 not sure. Next: eye reads drawn with `--fewest`.

## 01:31 UTC

- **C940-483, eye read 236 (table138, seed 94236; `runs/c940/eye236/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 43 right, 15 Known limits, 2 not sure (Q4 2). The 15 Known limits are each listed: WEC's 2.2 GW in WEC Energy Group's 10-Q with no state (30 October 2026), its footnote's Oracle 1,300 MW (4 December 2026) and 3,200 MW (6 November 2026, C940-316), and its 2.6 GW deck with no state (3 August 2026); CMS's pipeline chart (2 GW, 28 July 2026) and its "450 MW Online" (28 April and 27 October 2026, C940-360); CenterPoint's "two gigawatts" studied and its 10 GW of base load, both read asked (10-Q of 27 October 2026, C940-423), and its chart of Batch Zero eligible submissions by year (4 GW, 28 July 2026); NorthWestern's slides with no state (3 September 2025, two rows); Black Hills's "pipeline exceeds 3 GW" of 4 February 2026 (C940-454); DTE's 4 GW reading "discussions" (23 March and 5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,436 reads.

## 01:30 UTC

- **C940-482, eye read 235 (table138, seed 94235; `runs/c940/eye235/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 9 Known limits, 5 not sure (Q4 5). The 9 Known limits are each listed: CenterPoint's Houston figures with no state (7.5 GW and 12 GW, 23 April 2026; 5 GW "Committed", 19 February 2026); Oncor's request chart of 3 March 2025 (8 GW); Black Hills's 2022 option to expand to 75 MW (C940-318); WEC's "Demand Update" 2.6 GW (1 April 2026, C940-323), its footnote 3,200 MW (6 November 2026, C940-316), its Vantage copy with no state (4 August 2025) and its 2.2 GW in WEC Energy Group's 10-Q with no state (30 October 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits, Fortis's report of ITC's "up to 1,600 MW" (4 November 2025, Q7's default) and PSE&G's slides of 5 August 2025, whose two columns run together so that the 9,400 MW is dropped there (the release of that day gives it as a row, C940-291).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,376 reads.

## 01:29 UTC

- **C940-481, eye read 234 (table138, seed 94234; `runs/c940/eye234/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 49 right, 9 Known limits, 2 not sure (Q4 2). The 9 Known limits are each listed: CenterPoint's "two gigawatts" studied, read asked (10-Q of 27 October 2026), its chart of cumulative energization (27 October 2026) and its Houston 7.5 GW with no state (19 February 2026); WEC's copies with no state (Cloverleaf, 7 February 2025; Port Washington, 6 February 2026); FirstEnergy's "~95GWs in large load studies" (30 July 2025); the merger deck's 130 GW template text; Oncor's 25 GW on Sempra's slide of 6 August 2024 (C940-462); Black Hills's "pipeline exceeds 3 GW" of 4 February 2026 (C940-454).
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC's two phases of 800 MW (3 November 2026) and its "up to 1,600 MW of new data center load" (4 November 2025), and of TEP's talks for "a total of 600 MW" at the initial site (1 August 2025), which is not the ~300 MW agreement Q7's exception covers.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,316 reads.

## 01:28 UTC

- **C940-480, eye read 233 (table138, seed 94233; `runs/c940/eye233/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2). The 10 Known limits are each listed: CMS's pipeline chart (5 GW, 28 July 2026); WEC's copies with no state (the 2.6 GW deck of 11 May 2026; Port Washington, 4 August and 2 September 2025); FirstEnergy's "+17,500MW" (8 November 2024); CenterPoint's "two gigawatts" studied, read asked (10-Q of 27 October 2026), its chart of Batch Zero eligible submissions by year (13 GW, 28 July 2026) and its Houston 3.5 GW under construction with no state (23 April 2026); Oncor's request chart of 3 March 2025 (4 GW) and its 24 GW of base load read asked (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right; every sentence with more than one figure read.
  - Landing row C940-87 (replacing C940-86) asks for reviews to C940-479.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,256 reads.

## 01:23 UTC

- **C940-479, eye read 232 (table138, seed 94232; `runs/c940/eye232/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 13 Known limits, 3 not sure (Q4 3). The 13 Known limits are each listed: WEC's footnote 3,200 MW (4 December 2026, C940-316), its "Adding 500 MW" (1 April 2026, C940-288) and its 2.2 GW in WEC Energy Group's 10-Q with no state (4 August 2026); the merger deck's FPL 8 GW; AES's 1.2 GW sub-bullet (C940-315) and AES Indiana's 390 MW (C940-317); CenterPoint's chart of cumulative energization (8 GW, 27 October 2026); DTE's 4 GW reading "discussions" (15 May 2026); CMS's 660 MW (28 April 2026, C940-360) and its pipeline chart (5 GW, 28 July 2026; 900 MW, 30 October 2025); NorthWestern's slides with no state (3 September 2025, two rows).
  - Dropped, read blind: 60 of 60 as settled, all right. From this read on, the list of dropped heads I read first keeps every sentence with more than one figure, whatever its first figure's reason (in reads 230 and 231 I had set aside heads whose first reason was plainly generation, a threshold or a peak; before them I read every head), so that a sentence like ConEd's (its first figure charging, its second a listed limit) is not passed over.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,196 reads.

## 01:22 UTC

- **C940-478, eye read 231 (table138, seed 94231; `runs/c940/eye231/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2). The 8 Known limits are each listed: FirstEnergy's "+17,500MW" (8 November 2024) and its "~95GWs in large load studies" (30 July 2025); the merger deck's Dominion VA 51 GW; NorthWestern's slide with no state (3 September 2025); AES's 1.2 GW sub-bullet (10-Q of 1 August 2024, C940-315); Oncor's request chart of 3 March 2025 (3 GW); CenterPoint's Houston 8 GW with no state (23 April 2026); WEC's footnote 3,200 MW (4 December 2026, C940-316).
  - Dropped, read blind: 59 of 60 as settled. The difference is this pass's: ConEd's list of commercial customers (5 November 2026), whose Etihad Park "6 to 50 MW" is left out for no load word, a listed limit. I had read only the sentence's other figure, 20 MW of fast-charging capacity, rightly not load. After the full read: 59 right, 1 Known limit.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,136 reads.

## 01:21 UTC

- **C940-477, eye read 230 (table138, seed 94230; `runs/c940/eye230/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 10 Known limits, 4 not sure (Q4 4). The 10 Known limits are each listed: DTE's 4 GW reading "discussions" (30 April and 15 May 2026); WEC's copies with no state (Vantage, 1 June 2026; Port Washington, 1 April 2026); CMS's Corning "~100 MW signed in 2025" (27 October 2026, C940-360); Oncor's 27 GW of base load read asked (6 August 2026); CenterPoint's "two gigawatts" studied, read asked (10-Q of 27 October 2026), and its Batch Zero category mix (2 GW "Eligible", 27 October 2026); Alliant's QTS Madison site (900 MW, 7 November 2025); FirstEnergy's ~4 GW (27 October 2026, C940-280).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,076 reads.

## 01:19 UTC

- **C940-476, eye read 229 (table138, seed 94229; `runs/c940/eye229/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled. Both differences are this pass's. Quantica's 25 MW (2 June 2026), whose "Agreement Status" is "Development Agreement" alone, is Q4 like every other such row; I read it as right. WEC's footnote "Oracle 1,300 MW" (6 November 2026) names a data-center company without "data center", a listed limit. To check the first, I listed every row of the generic reader for NorthWestern whose stage words begin "Development Agreement": all 42 are settled not sure (Q4), copies of each deck alike. The table holds 6 more such rows, the 8-K copies of NorthWestern's release sentences ("development agreements", 30 April, 30 July and 5 November 2026: 150 and 1,500 MW, 150 and 1,500 MW, 75 and 1,250 MW). They are under agreement, outside the draws, which take only the generic reader's rows; C940-312 read two of them, the 1,500 MW of 30 July and the 1,250 MW of 5 November 2026, as not sure (Q4). After the full read: 45 right, 9 Known limits, 6 not sure (Q4 6). The other 8 Known limits are each listed: the merger deck's Dominion VA 51 GW; Black Hills's "3 GW+" of 5 November 2025 (C940-188); WEC's "Adding 500 MW" (1 April 2026, C940-288) and its Vantage copy with no state (5 December 2025); CenterPoint's Houston 7.5 GW with no state (23 April 2026) and its chart of cumulative energization (27 October 2026); NorthWestern's slide with no state (3 September 2025); PPL's 2,000 MW of 28 February 2025.
  - Dropped, read blind: 60 of 60 as settled, all right. Fortis's report of TEP's ~300 MW agreement (1 August 2025) is right, as Q7's exception has it.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 12,016 reads.

## 01:18 UTC

- **C940-475, probe: how often a first pass differs from the settled verdict (`runs/c940/probe_ids/firstpass_misses.py`, `firstpass_misses138.out`): no verdict changes.**
  - Every row of table138 has been read in at least 5 eye reads. More draws now say little about the rows, so this probe asks instead what a first pass misses. It reads the 117 eye reads that kept their first pass (eye107 to eye228; 116 of 60 rows and one of 31), 6,991 row reads in all, every one of the 751 rows at least once.
  - Against today's settled verdicts, 6,796 row reads (97.2%) agree and 195 differ. By settled verdict: Known limits, 138 of 1,202 reads differ (11.5%); not sure, 5 of 469 (1.1%); right, 52 of 5,320 (1.0%). Known limits settled by hand differ more often (105 of 750 reads, 14.0%) than those settled by eye reads (33 of 452, 7.3%).
  - Today's verdicts include some settled after the read. Against the verdicts as they stood when each read was closed (the settled file in the commit before the one that added its first pass), 184 of 6,990 row reads differ (97.4% agree). 27 row reads had a verdict settled later from right to Known limit: in 7 the first pass had already read the limit, in 18 it read right as the file then did, in 2 it read not sure. Checked against the 97 reads that kept a `close.out`: the method finds 124 differences where those files record 123. The extra one is eye read 210's Black Hills row, settled by hand within that same item (C940-454) before `close_eye.py` ran.
  - 111 rows were read differently at least once and 48 at least twice. The Known limits a first pass most often reads as right: Black Hills's 3 GW of 4 February 2026 (two rows, 6 of 6 and 5 of 7 reads, settled only at C940-454); Oncor's 5 GW taking the next label's "Potential" (5 November 2026, 5 of 8); FirstEnergy's ~4 GW (27 October 2026, 3 of 5, C940-280); Alliant's QTS Madison site, 900 MW (7 November 2025, 4 of 8). The right rows most often read otherwise: CMS's "~110 MW signed YTD" (28 April 2026, 3 of 9, read as a chart value), Dominion VA's 29.5 GW (18 May 2026, 2 of 8), and ConEd's 47 MW (5 November 2026, 2 of 10).
  - What it means: a first pass that knows the list still reads about one Known-limit row read in nine as right. That is why each eye read is closed against the settled verdicts and each difference is read in full, not counted as a first pass gives it. The settled counts do not move: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,956 reads.

## 01:15 UTC

- **C940-474, eye read 228 (table138, seed 94228; `runs/c940/eye228/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: CMS's "~110 MW signed YTD" (28 April 2026), which I took for the new-load chart's limit, has its own words after it and is right (C940-341; C940-392 found the same slip of a first pass). After the full read: 48 right, 8 Known limits, 4 not sure (Q4 3, Q6 1). The 8 Known limits are each listed: WEC's Port Washington copy with no state (2 September 2025); Black Hills's "3 GW+" of 5 November 2025 (C940-188); DTE's 4 GW reading "discussions" (28 September 2026); CMS's pipeline chart (2 GW, 30 October 2025); FirstEnergy's 19 GW (27 October 2026); NorthWestern's slide with no state (3 September 2025); Oncor's 27 GW of base load read asked (6 August 2026); CenterPoint's Houston 7.5 GW with no state (19 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's substation for 300 MW (6 May 2026) and of TEP's second site, 500 to 700 MW (1 August 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,956 reads.

## 01:14 UTC

- **C940-473, eye read 227 (table138, seed 94227; `runs/c940/eye227/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled. Both differences are this pass's, each a listed limit I read as right: CMS's pipeline chart (5 GW, 28 July 2026), a chart's values read by the words nearest them; Oncor's 19 GW "Eligible" of 5 November 2026, ERCOT's Batch Zero classes read by the words nearest each figure (C940-316). After the full read: 45 right, 11 Known limits, 4 not sure (Q4 3, Q6 1). The other 9 Known limits are each listed: CMS's charts (100 MW signed, 900 MW of the pipeline, 30 October 2025); CenterPoint's Houston figures with no state (5 GW "Committed", 19 February 2026; 12.2 GW on the chart of 23 April 2026); WEC's Vantage copy with no state (5 December 2025); Oncor's request chart of 3 March 2025 (8 GW); FirstEnergy's 14,365 MW (C940-72); the merger deck's 15 GW given VA from a list; NorthWestern's slide with no state (5 June 2025).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,896 reads.
  - My first passes of reads 225 to 227 missed five listed limits, none new; the settled verdicts already held each, so the reader's figures do not move.

## 01:14 UTC

- **C940-472, eye read 226 (table138, seed 94226; `runs/c940/eye226/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled. Both differences are this pass's, each a listed limit I read as right: Black Hills's "pipeline exceeds 3 GW" of 4 February 2026, which takes WY from the tariff its 600 MW is served under (C940-454); FirstEnergy's "in active contract negotiations with ~4 GW" of 27 October 2026, which takes "Pipeline" from the words before it (C940-280). After the full read: 42 right, 13 Known limits, 5 not sure (Q4 3, Q5 1, Q6 1). The other 11 Known limits are each listed: WEC's copies with no state (Port Washington and Vantage, 4 August 2025; Cloverleaf, 3 March 2025), its "Adding 500 MW" (6 February 2026, C940-288) and its footnote 3,200 MW (6 November and 4 December 2026, C940-316); NorthWestern's slides with no state (5 June and 3 September 2025); CMS's pipeline chart (5 GW, 28 July 2026) and its ~200 MW of 2022 (C940-326); Oncor's request chart of 3 March 2025 (3 GW); AES Indiana's 390 MW (C940-317).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's "up to 1,600 MW of new data center load" (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,836 reads.

## 01:12 UTC

- **C940-471, eye read 225 (table138, seed 94225; `runs/c940/eye225/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: the merger deck's footnote in NextEra's copy (18 May 2026), whose "130+ GW data center opportunity" runs into the template text ("NextEra Energy + Dominion Energy World leader in storage"), a listed limit that eye read 168 had also first read as right (C940-407); I read it as right. After the full read: 43 right, 14 Known limits, 3 not sure (Q4 2, Q5 1). The 14 Known limits are each listed: that footnote; CMS's "450 MW Online" (28 April 2026, C940-360); WEC's copies with no state (Cloverleaf, 4 April 2025; the 2.6 GW deck of 3 August 2026); Oncor's 27 GW of base load read asked (6 August 2026), its 25 GW and 24 GW on Sempra's slide of 6 August 2024 and its 2.6 GW queue of 2 April 2024 (C940-462); CenterPoint's chart of cumulative energization (28 July 2026) and its "~10GWs" eligible as base load (27 October 2026); NorthWestern's slides with no state (5 June and 3 September 2025); DTE's 4 GW reading "discussions" (30 April and 5 November 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,776 reads.

## 01:12 UTC

- **C940-470, eye read 224 (table138, seed 94224; `runs/c940/eye224/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 10 Known limits, 6 not sure (Q4 5, Q6 1). The 10 Known limits are each listed: WEC's copies with no state (Cloverleaf, 7 February 2025; Port Washington, 2 September and 5 December 2025; Vantage, 7 November 2025) and its "Demand Update" 2.6 GW (2 March 2026, C940-323); NorthWestern's slide with no state (5 June 2025); Black Hills's "3 GW+" reading WY from the "Ready Wyoming" project's name (5 November 2025, C940-188); CenterPoint's 8 GW of 23 April 2026, of Houston, and its chart of cumulative energization (27 October 2026); FirstEnergy's "~95GWs in large load studies" (30 July 2025).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC ("up to 1,600 MW of new data center load", 7 May 2025; the substation for 300 MW of load growth, 6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,716 reads.

## 01:11 UTC

- **C940-469, eye read 223 (table138, seed 94223; `runs/c940/eye223/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 52 right, 6 Known limits, 2 not sure (Q4 1, Q6 1). The 6 Known limits are each listed: Oncor's request chart of 3 March 2025; the merger deck's FPL 8 GW with no state; FirstEnergy's 14,365 MW after a two-label legend (C940-72) and its "~95GWs in large load studies" (30 July 2025); PPL's 2,000 MW of 28 February 2025 (the company named only before); WEC's Port Washington copy with no state (6 February 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,656 reads.

## 01:10 UTC

- **C940-468, eye read 222 (table138, seed 94222; `runs/c940/eye222/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. The draw took Black Hills's slide of 4 February 2026 ("Pipeline1 of 3 GW+", WY from the LPCS tariff's footnote), settled a Known limit by hand in C940-454; the blind first pass read it so, the first read since. After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4). The 13 Known limits are each listed: that slide; WEC's copies with no state (Port Washington, 1 June and 1 April 2026; Vantage's 3.5 GW of 25 June 2025; Cloverleaf, 4 April 2025) and its footnote's 3,200 MW (6 November 2026, C940-316); NorthWestern's slides with no state (two of 5 June 2025, one of 3 September 2025); CenterPoint's Batch Zero chart of 27 October 2026 (the 5 GW under "Eligible") and its 8 GW of 23 April 2026, of Houston; CMS's pipeline chart (30 October 2025); AES Indiana's 390 MW (C940-317).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC ("another 1,600 MW", 6 May 2026; "800 MW of new load", 7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,596 reads.

## 01:09 UTC

- **C940-467, eye read 221 (table138, seed 94221; `runs/c940/eye221/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 10 Known limits, 6 not sure (Q4 5, Q6 1). The 10 Known limits are each listed: CenterPoint's "~10GWs" of base load of 28 July 2026 (C940-423), its Batch Zero chart of 27 October 2026 (the ~2 GWs under "Eligible", no state) and its Houston figures naming no state (the 12 GW of 23 April 2026, the 5 GW of 19 February 2026); Oncor's 24 GW and 15 GW on Sempra's slide of 6 August 2024 (C940-462); WEC's copies with no state (the 2.2 GW of WEC Energy Group's 10-Q of 4 August 2026, Port Washington on 5 December 2025, the 2.1 GW deck of 7 November 2025); DTE's 4 GW reading "discussions" (23 March 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's "up to 1,600 MW of new data center load" (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,536 reads.

## 01:09 UTC

- **C940-466, eye read 220 (table138, seed 94220; `runs/c940/eye220/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 40 right, 14 Known limits, 6 not sure (Q4 5, Q6 1). The 14 Known limits are each listed: WEC's copies with no state (Port Washington twice, the 2.6 GW deck of 3 August 2026, the 2.1 GW deck of 7 November 2025); CMS's pipeline chart read by the nearest words (two values); NorthWestern's slides with no state (two of 3 September 2025); Oncor's 5 GW of 5 November 2026 under "Potential" and its request chart of 3 March 2025; Sempra's line of Oncor's 137 GW (25 February 2025, C940-276); FirstEnergy's "+17,500MW" taking its kind from the next bullet (8 November 2024); AES Indiana's 390 MW (C940-317); CenterPoint's 12 GW of firmly committed load of 23 April 2026, of Houston.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's "800 MW of new load" (3 November 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,476 reads.

## 01:08 UTC

- **C940-465, eye read 219 (table138, seed 94219; `runs/c940/eye219/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 7 Known limits, 7 not sure (Q4 6, Q6 1). The 7 Known limits are each listed: Oncor's 24 GW of base load read asked (5 November 2026) and its 25 GW on Sempra's slide of 6 August 2024 (C940-462); WEC's copies with no state (Port Washington, 1 April 2026; the 2.1 GW deck of 5 December 2025) and its footnote's Oracle 1,300 MW (4 December 2026, C940-397); CenterPoint's figures of Houston naming no state (the 2.5 GW of 19 February 2026, the "~60GW" of 23 October 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's "up to 1,600 MW of new data center load" (4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,416 reads.

## 01:07 UTC

- **C940-464, eye read 218 (table138, seed 94218; `runs/c940/eye218/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: FirstEnergy's 2 GW of 8 November 2024, which I took for a point of the "Data Center Growth" chart the eye print begins with. The row is the slide's own sentence after the chart, "Over 7GWs of projected data center demand through 2033, with over 2GWs under agreement" (read in the extract), and is right, as ten reads found; the chart's points are not rows. After the full read: 49 right, 9 Known limits, 2 not sure (Q4 2). The 9 Known limits are each listed: WEC's copies with no state (Cloverleaf, 7 February 2025; Port Washington, 5 December 2025); CenterPoint's "10 gigawatts of new load by the end of 2029" of Houston (19 February 2026, C940-443) and its chart of cumulative energization (27 October 2026); FirstEnergy's "~95GWs in large load studies" (30 July 2025); the merger deck's Dominion VA 51 GW; CMS's new-load chart (its 100 MW of 27 October 2026 and "~660 MW" of 28 April 2026, C940-360); Oncor's 24 GW of base load read asked (5 November 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of TEP's "500 MW to 700 MW at a second site" (1 August 2025) and of ITC's "up to 1,600 MW of new data center load" (4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,356 reads.

## 01:06 UTC

- **C940-463, eye read 217 (table138, seed 94217; `runs/c940/eye217/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 7 Known limits, 5 not sure (Q4 3, Q6 2). The 7 Known limits are each listed: WEC's copies with no state (the 2.6 GW deck of 3 August 2026, Vantage on 5 December 2025, Cloverleaf on 7 February 2025); CenterPoint's Batch Zero chart of 27 October 2026 (its ~2 GWs under "Eligible", no state) and its 12 GW of firmly committed load of 23 April 2026, of Houston; Oncor's base load read asked (two of 6 August 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's "up to 1,600 MW of new data center load" (7 May 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,296 reads.

## 01:05 UTC

- **C940-462, Sempra's decks of 2 April and 6 August 2024 row by row (`runs/c940/probe_ids/deck_rows.py`, `deck_rows_oncor2024.out`): settled alike; no change.**
  - Why: C940-459 and C940-461 each had a first-pass slip on the same deck of 6 August 2024. This lists every row the two filings give, with its settled verdict, to see that the deck's rows are settled alike and that no slide row is left right.
  - 6 August 2024, 4 rows: the prose sentence's 40 gigawatts (TX, "potential") is right; the slide's 25 GW, 24 GW and 15 GW are Known limits, the listed slides whose text runs together, one by hand and two by agreeing reads.
  - 2 April 2024, 2 rows: the slide's 2.6 GW queue is the same listed limit; its 26 GW is right, read not stated since mend 129.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 01:05 UTC

- **C940-461, eye read 216 (table138, seed 94216; `runs/c940/eye216/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: Oncor's 15 GW on Sempra's slide of 6 August 2024, one of the listed slides whose text runs together, which I read as right (the same slip as C940-459). After the full read: 44 right, 10 Known limits, 6 not sure (Q4 6). The 10 Known limits are each listed: that slide; CMS's pipeline chart read by the nearest words (28 July 2026); WEC's Port Washington copies with no state (5 December 2025, 11 May 2026), its footnote's 3,200 MW (6 November 2026, C940-316) and its "Demand Update" 2.6 GW (6 February 2026, C940-323); AES's 1.2 GW sub-bullet of its 10-Q of 1 August 2024 (C940-207); CenterPoint's 12 GW of firmly committed load of 23 April 2026, of Houston; DTE's 4 GW reading "discussions" (23 March and 30 April 2026).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, Fortis's reports of ITC's "800 MW of new load" (7 May 2025, 3 November 2026). Fortis's report that credit support was obtained for TEP's energy supply agreement of 2025 (6 May 2026) is TEP's ~300 MW agreement, right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,236 reads.

## 01:04 UTC

- **C940-460, eye read 215 (table138, seed 94215; `runs/c940/eye215/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 8 Known limits, 5 not sure (Q4 5). The 8 Known limits are each listed: the merger deck's "15 GW of large load hubs" reading VA (C940-75); NorthWestern's slide with no state (3 September 2025); Oncor's base load read asked (6 August 2026); WEC's "Adding 500 MW" (C940-288), its 2.2 GW copy with no state (WEC Energy Group's 10-Q of 4 August 2026) and its Port Washington copy with no state (2 September 2025); CMS's pipeline chart read by the nearest words (28 July 2026); CenterPoint's Batch Zero chart of 27 October 2026 (the 5 GW under "Eligible", no state).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,176 reads.

## 01:03 UTC

- **C940-459, eye read 214 (table138, seed 94214; `runs/c940/eye214/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: Oncor's 25 GW on Sempra's slide of 6 August 2024, one of the listed slides whose text runs together, which I read as right. After the full read: 38 right, 18 Known limits, 4 not sure (Q4 4). The 18 Known limits are each listed: that slide; WEC's copies with no state (Port Washington twice, Vantage, Cloverleaf, a 2.2 GW copy of WEC Energy Group's 10-Q), its "Adding 500 MW" (C940-288) and its footnote's 3,200 MW (4 December 2026, C940-316); CenterPoint's Houston figures naming no state (two values of 23 April 2026, its "~60GW" of 23 October 2025); Oncor's base load read asked (two of 6 August 2026, the 14 GW of 5 November 2026); CMS's "450 MW Online" and its two items of one value (30 October 2025); NorthWestern's slide with no state (3 September 2025); the merger deck's FPL 8 GW with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, Fortis's report of ITC's Big Cedar expansion "to serve another 1,600 MW" (6 May 2026).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,116 reads.

## 01:02 UTC

- **C940-458, eye read 213 (table138, seed 94213; `runs/c940/eye213/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion Global EV Battery Manufacturer" (27 October 2022) reads not data centers from the next entry's label, a Known limit listed in C940-326, which I read as right. After the full read: 44 right, 11 Known limits, 5 not sure (Q4 5). The 11 Known limits are each listed: that slide; CenterPoint's chart of cumulative energization (28 July 2026), its Houston figures naming no state (the 5 GW of 19 February 2026, a value of 23 April 2026) and its "two gigawatts" of studied load read asked (27 October 2026); NorthWestern's slide with no state (5 June 2025); FirstEnergy's "+30,000MW" read OH (8 November 2024); WEC's Port Washington copies with no state (7 November 2025, 1 June 2026) and its "Demand Update" 2.6 GW (2 March 2026, C940-323); Oncor's request chart of 3 March 2025.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default, Fortis's reports of ITC (the substation for 300 MW of load growth, 6 May 2026, and "up to 1,600 MW of new data center load" at Big Cedar, 7 May and 4 November 2025).
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 11,056 reads.

## 01:01 UTC

- **C940-457, eye read 212 (table138, seed 94212; `runs/c940/eye212/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 45 right, 10 Known limits, 5 not sure (Q4 3, Q6 2). The 10 Known limits are each listed: CenterPoint's Houston figures naming no state (its 4.2 GW of 23 April 2026 and the request chart of 29 September 2025); FirstEnergy's "+30,000MW" read OH (8 November 2024); Oncor's 5 GW of 5 November 2026 under "Potential"; NorthWestern's slides with no state (5 June and 3 September 2025); the merger deck's FPL 8 GW with no state; WEC's footnote "Microsoft/SE WI 3,200 MW" (4 December 2026, C940-316) and its "Adding 500 MW" (C940-288); DTE's 4 GW reading "discussions" (30 April 2026).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 10,996 reads.

## 01:00 UTC

- **C940-456, eye read 211 (table138, seed 94211; `runs/c940/eye211/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 12 Known limits, 2 not sure (Q4 2). The 12 Known limits are each listed: CenterPoint's chart of cumulative energization (two values of 27 October 2026) and its Houston slide of 23 April 2026 (the 3.5 GW under construction); WEC's copies with no state (Port Washington, Vantage, the 2.6 GW deck of 4 September 2026), its "Demand Update" 2.6 GW (C940-323) and its footnote's "Microsoft/SE WI 3,200 MW" (4 December 2026, C940-316); CMS's two items of one value ("100 MW signed YTD", 30 October 2025); the merger deck's template "130+ GW" reading VA (C940-175); Oncor's slide of 6 August 2024 (its 24 GW); a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, ITC's "800 MW of new load" in Fortis's report of 3 November 2026.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 10,936 reads.

## 00:51 UTC

- **C940-455, settled verdicts against the review's own rulings (`runs/c940/probe_ids/rulings_vs_settled.py`, `rulings_vs_settled_near.py`; table138): no further conflict; no change.**
  - Why: C940-454 found two rows settled right by agreeing eye reads though C940-153 and C940-188 had called the same figure of the same day a Known limit. This looks for others: for each settled row, a place in the review's items (not the Known limits list) that names its figure, as written with its unit, and its date, and rules the other way ("Known limit" beside a row settled right; "right" beside a row settled a Known limit or not sure).
  - By sentence (`rulings_vs_settled138.out`): 72 hits on 51 rows (31 settled right, 20 Known limits). By bullet (`rulings_vs_settled138_bullet.out`), since a ruling can stand in another sentence of its bullet, as C940-188's does: 271 hits on 144 rows. Narrowed to the figure, its date and the ruling's words within 300 characters of one another (`rulings_vs_settled138_near.out`): 72 rows settled right and 16 settled a Known limit or not sure, each read.
  - None is a conflict. The windows are another company's figure of the same day (CenterPoint's ~4 GWs beside DTE's 4 GW of 28 July 2026, Fortis's report of ITC's 300 MW beside TEP's and NiSource's of 6 May 2026); a ruling on another copy of the figure (AES's 1.2 GW sub-bullet of the 10-Q against the 8-K's "Signed agreements"; the merger slide's template "130+ GW" against its sentence "more than 130 GW", C940-424; FirstEnergy's slide "~4 GW" against its release's "approximately 4 gigawatts", C940-411; WEC Energy Group's copy of the 2.2 GWs with no state against Wisconsin Electric's, C940-375); an earlier item whose row a later mend changed (Oncor's tables, mend 69; its "Other 26 5 GW", mend 97; the slide grids of 5 November 2026, now read by position); or a row already settled by hand as the later item says (CenterPoint's "~10GWs" of 28 July 2026, C940-423; CMS's new-load chart, C940-374).
  - Tested on the settled verdicts as they stood before C940-454 (`git show` of the commit before it): the bullet narrowing lists both Black Hills rows of 4 February 2026 from C940-188's bullet alone; the sentence pass would not have, as C940-188's "Known limits" stands in another sentence than the figure and date.
  - Settled, unchanged: 751 rows, 573 right, 131 Known limits, 47 not sure.

## 00:47 UTC

- **C940-454, eye read 210 (table138, seed 94210; `runs/c940/eye210/`), both sides read blind (`close.out`); two rows settled by hand as a listed Known limit: 573 right, 131 Known limits, 47 not sure.**
  - The blind first pass called Black Hills's slide of 4 February 2026 ("High-Quality Data Center Pipeline1 of 3 GW+ ... 2 Large Power Contract Service (LPCS) tariff in Wyoming") a Known limit; it was settled right, seven reads agreeing. Its WY comes from footnote 2, which is the tariff's, not the pipeline's (footnote 1: "Pipeline includes large-load requests under non-disclosure agreements"): a slide's state named anywhere on the slide, the list's entry.
  - The same filing's release gives the same figure in another row: "Our pipeline exceeds 3 GW, with 600 MW in our five-year plan by 2030 ... through our innovative tariff in Wyoming" (WY, settled right, eight reads agreeing). C940-153 and C940-188 called this one a Known limit (a state named beside another figure; "Neither sentence says the whole pipeline is in Wyoming"), and the copy of 5 November 2025, whose WY comes from "Ready Wyoming", is settled so by hand. No later item revisited the two rows of 4 February 2026; the reads that called them right gave no reason against those rulings. Both are now settled by hand as that Known limit (`runs/c940/settle_hand.py`, the old file kept as `settle_hand.before454.py`; `runs/c940/probe_ns/settle_verdicts138cl.out`), and the list's entry names them. Black Hills's release of 5 August 2026 does put the pipeline in Wyoming ("our large-load demand pipeline of more than 3 GW in Wyoming"); that row stays right. Its other two rows of 3 GW (5 November 2025 and 6 May 2026) name no state and are right.
  - Kept, first pass against the verdicts so settled: 59 of 60; the difference mine. Oncor's 5 GW in Sempra's deck of 5 November 2026 is the listed slide whose text runs together (it takes the next label's "Potential").
  - After the full read: 48 right, 8 Known limits, 4 not sure (Q4 4). The 8 Known limits are each listed: the slide above, and the two of the first bullet's kind; CenterPoint's Houston slides naming no state (the 3.5 GW and 5 GW of 23 April and 19 February 2026) and its "~60GW" read from Houston alone (23 October 2025); CMS's "~100 MW b signed in 2025" (C940-360); WEC's 2.6 GW deck with no state (3 August 2026); WEC's "Adding 500 MW of new customer demand" (C940-288).
  - Dropped, read blind: 59 of 60 as settled; the difference mine. ConEd's list of commercial customers of 5 November 2026 (Etihad Park's 6 to 50 MW) is listed. After the full read: 57 right and 3 Known limits, the third and fourth Fortis reports of ITC (the 1,600 MW and the substation of 300 MW, 6 May 2026, Q7's default).
  - The Known-limits coverage probe rerun (`runs/c940/probe_ids/kl_settled138.out`; before, `kl_settled138.before454.out`): 131 rows, 105 whose figure the section names (103 before, the two rows above added) and 26 whose company it names with the kind in words, none with neither.
  - Settled: 751 rows, 573 right, 131 Known limits, 47 not sure; dropped, 607 sentences in 10,876 reads, unchanged.

## 00:43 UTC

- **C940-453, eye read 209 (table138, seed 94209; `runs/c940/eye209/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. The merger slide's 21 GW ("Largest, most experienced developer 21 GW", 18 May 2026) reads another body's, asked, since mend 116 and is right; the slide's template text runs through it, which the list does not hold as a Known limit (C940-299).
  - After the full read: 49 right, 7 Known limits, 4 not sure (Q4 4). The 7 Known limits are each listed: CenterPoint's Houston slide of 23 April 2026 naming no state; CMS's pipeline chart and its "~100 MW b signed in 2025" (C940-360); FirstEnergy's 30 GW of studies in Ohio (the "+30,000MW" of C940-334); WEC's Port Washington copy with no state; AES Indiana's 390 MW, what the generation would serve (C940-317); NextEra's "15 GW of large load hubs" reading VA from elsewhere on the slide.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,816 reads.

## 00:42 UTC

- **C940-452, eye read 208 (table138, seed 94208; `runs/c940/eye208/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine, each listed. AES Indiana's 10-Q of 4 August 2026 ("additional generation resources ... sufficient to provide 390 MW of new load by the end of 2029") is the list's own entry, what the generation would serve (C940-317). Oncor's slide in Sempra's deck of 6 August 2024 (its 24 GW read asked from "Opportunities") is one of the listed slides of 2 April and 6 August 2024.
  - After the full read: 46 right, 11 Known limits, 3 not sure (Q4 3). The 11 Known limits are each listed: the two above; ERCOT's Batch Zero classes read asked on Oncor's slide of 5 November 2026 (an "Eligible" 19 GW) and in its line of the same day ("approximately 24 GW of large load has been classified as base load"); CenterPoint's "two gigawatts" of studied load read asked (27 October 2026) and its Houston slide of 23 April 2026 naming no state (the 3.5 GW under construction); the merger deck's slides naming no state (FPL's 8 GW, Dominion VA's 51 GW); FirstEnergy's 14,365 MW (C940-72); WEC's Cloverleaf copy with no state; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,756 reads.

## 00:41 UTC

- **C940-451, eye read 207 (table138, seed 94207; `runs/c940/eye207/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. PPL's release of 28 February 2025 ("given the anticipated economic load growth increases by 2,000 megawatts between now and 2032, the companies plan to install 400 megawatts of battery energy storage") is a listed Known limit: "the companies" are named only before the sentence, so it is read with no state.
  - After the full read: 46 right, 7 Known limits, 7 not sure (Q4 6, Q6 1). The 7 Known limits are each listed: the row above; WEC's copies with no state (Cloverleaf, Vantage, Port Washington); DTE's 4 GW reading "discussions" (28 September 2026); NextEra's "15 GW of large load hubs" reading VA from elsewhere on the slide; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, TEP's "total of 600 MW" in Fortis's report of 1 August 2025.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,696 reads.

## 00:40 UTC

- **C940-450, eye read 206 (table138, seed 94206; `runs/c940/eye206/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 45 right, 7 Known limits, 8 not sure (Q4 7, Q6 1). The 7 Known limits are each listed: Oncor's base load read asked (24 GW on 5 November 2026, the "Eligible" 27 GW of 6 August 2026, and the 14 GW of 5 November 2026: ERCOT's Batch Zero classes); CMS's pipeline chart and its "450 MW Online" twice (C940-360); FirstEnergy's "~95GWs in large load studies" (C940-318).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 Known limits by Q7's default, ITC's 1,600 MW and 800 MW in Fortis's report of 7 May 2025.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,636 reads.

## 00:39 UTC

- **C940-449, eye read 205 (table138, seed 94205; `runs/c940/eye205/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 49 right, 9 Known limits, 2 not sure (Q4 1, Q6 1). The 9 Known limits are each listed: CenterPoint's chart of cumulative energization (28 July 2026), its "two gigawatts" of studied load read asked (27 October 2026) and its Houston slide of 23 April 2026 naming no state; WEC's copies with no state (Port Washington, Cloverleaf, the 2.6 GW deck); a NorthWestern slide with no state; the merger deck's FPL 8 GW with no state; Black Hills's "3 GW+" reading WY from "Ready Wyoming".
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default, ITC's "800 MW of new load" in Fortis's report of 7 May 2025.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,576 reads.

## 00:38 UTC

- **C940-448, eye read 204 (table138, seed 94204; `runs/c940/eye204/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 57 of 60 as settled; the 3 differences mine, each a ruling already made. NorthWestern's 10-Q of 31 July 2025 ("two separate nonbinding letters of intent ... 75 megawatts beginning in early 2026"), read asked in MT, is right: Q4 holds the rows read under "development agreements", not these. Oncor's "Facilities in queue range in ... size from 300 MW to 2.6 GW" on Sempra's slide of 2 April 2024 is a listed Known limit, a slide whose text runs together. Oncor's own line of 25 February 2025 ("its LC&I interconnection queue of customer requests ... exceeded 137 gigawatts") gives the row in TX and is right; the Known limit is Sempra's line of the same figure (C940-276).
  - After the full read: 43 right, 12 Known limits, 5 not sure (Q4 4, Q6 1). The 12 Known limits are each listed: the slide above; the merger deck's FPL 8 GW with no state; CenterPoint's "two gigawatts" of studied load read asked (27 October 2026) and its chart of cumulative energization; WEC's copies with no state (Vantage twice, Cloverleaf twice); FirstEnergy's 19 GW (C940-280); NorthWestern's slides with no state (2); CMS's pipeline chart.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,516 reads.

## 00:37 UTC

- **C940-447, eye read 203 (table138, seed 94203; `runs/c940/eye203/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine, and the same as C940-408's. Oncor's slide in Sempra's deck of 2 April 2024 ("Electrification effort projected ... to increase demand ~4x to more ... than 26 GW by 2040") is right, not stated, since mend 129; the list has not held it since C940-279. The pass took it for the listed kind of that deck.
  - After the full read: 43 right, 11 Known limits, 6 not sure (Q4 4, Q6 2: AES's 310 MW in two filings). The 11 Known limits are each listed: CenterPoint's "~4 GWs" of studied load read asked (28 July 2026) and its 10-Q's "10 gigawatts of its previously submitted base load demand" (C940-297); WEC's "Demand Update" 2.6 GW of 6 February 2026 (C940-323) and its 2.2 GW site and Port Washington copies with no state; CMS's pipeline chart; DTE's 4 GW reading "discussions" (28 September 2026); FirstEnergy's 14,365 MW after a legend (C940-72); a NorthWestern slide with no state; the merger deck's template 130+ GW reading VA (C940-175); Oncor's request chart of 3 March 2025.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 Known limits by Q7's default: TEP's "total of 600 MW" (1 August 2025), and ITC's "800 MW ... an additional 800 MW" (3 November 2026) and "another 1,600 MW" (6 May 2026) in Fortis's reports.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,456 reads.

## 00:36 UTC

- **C940-446, eye read 202 (table138, seed 94202; `runs/c940/eye202/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine, each listed. The merger deck's "FPL: Internal forecast, includes 8 GW of large load at FPL through 2032" (18 May 2026) is a slide naming no state, so it gives none. Black Hills's "Engaged with high-quality partners representing 3 GW+ of data center load requests" (5 November 2025) reads WY from a project's name elsewhere on the slide ("Ready Wyoming"), a slide's state taken from anywhere on it.
  - After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2). The 10 Known limits are each listed: the two above; CenterPoint's 10-Q of 27 October 2026, "10 gigawatts of its previously submitted base load demand and approximately two gigawatts of its previously submitted" studied load, both read asked (ERCOT's Batch Zero classes, C940-297); CMS's pipeline chart (2); Black Hills's 2022 option to 75 MW (C940-191); WEC's Vantage and Port Washington copies with no state; DTE's 4 GW reading "discussions" (28 September 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, TEP's second site's "500 MW to 700 MW" in Fortis's report of 1 August 2025 (Q7's default).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,396 reads.

## 00:35 UTC

- **C940-445, every settled Known-limits row against the Known limits section, again (`runs/c940/probe_ids/kl_settled.py`, `kl_settled138.out`; the run of C940-360 kept as `kl_settled138.before444.out`): 129 rows, each covered; no change.**
  - A repeat by design: C940-360 ran it on 128 rows, before C940-423 settled CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026 a Known limit by hand. Each blind first pass since C940-431 that differed from the settled verdict missed a listed Known limit (QTS Madison, Sempra's 137 GW, FirstEnergy's ~95 GW, WEC's footnote, NextEra's 15 GW of hubs), so the check is whether the section still names every one.
  - Of 129: 103 have their figure named in the section; 26 have their company named and their kind described in words, not the figure; 0 have neither. The 26 are NorthWestern's and WEC's slides with no state (5 and 13), ERCOT's Batch Zero classes read asked (Oncor's 27 GW three times and 14 GW, CenterPoint's "two" GW), CenterPoint's 57 GW naming only Houston, and the merger deck's "130+ GW" twice, whose "+" the probe does not read.
  - Since C940-360's run the section names 12 more of these figures (91 then, 103 now).

## 00:34 UTC

- **C940-444, eye read 201 (table138, seed 94201; `runs/c940/eye201/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. NextEra's "which includes 15 GW of large load hubs by 2035" (18 May 2026) takes VA from elsewhere on the slide ("Increased CapEx at Dominion E..."): listed, as C940-393 and nine reads found.
  - After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4). The 13 Known limits are each listed: the row above; FirstEnergy's "~95GWs in large load studies" (C940-318); WEC's copies with no state (Port Washington, Cloverleaf) and its "Adding 500 MW" (C940-288); the merger deck's template 130+ GW reading VA (C940-175); CMS's pipeline chart (2); Oncor's slide of 6 August 2024 and its request chart of 3 March 2025; CenterPoint's "10 gigawatts of new load by the end of 2029" naming only Houston; Sempra's line of Oncor's 137 GW (C940-276); a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled, all right; among them Fortis's report of credit support for TEP's agreement "of approximately 300 MW" (6 May 2026), TEP's, right (C940-437), and AES's "Signed a 310 MW retail supply agreement" (1 August 2024), its row's repeat.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,336 reads.

## 00:33 UTC

- **C940-443, eye read 200 (table138, seed 94200; `runs/c940/eye200/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. WEC's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth" (6 November 2026) names a data-center company without the words "data center", so its 3,200 MW reads data centers not named: listed (C940-316), as its copy of 4 December 2026. Its 400 MW is right, as C940-433 read the copy of 4 December 2026.
  - After the full read: 49 right, 9 Known limits, 2 not sure (Q4 2). The 9 Known limits are each listed: the row above; Oncor's "approximately 24 GW" of base load read asked (5 November 2026); CenterPoint's Houston figures naming no state (its 2.5 GW of 19 February 2026, its "10 gigawatts of new load by the end of 2029" of the same day, its 4.2 GW of 23 April 2026); WEC's "Adding 500 MW" (C940-288, two decks), its 2.2 GW site and its Port Washington copy, each with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, TEP's second site's "500 MW to 700 MW" in Fortis's report of 1 August 2025 (Q7's default).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,276 reads.

## 00:33 UTC

- **C940-442, eye read 199 (table138, seed 94199; `runs/c940/eye199/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 9 Known limits, 3 not sure (Q4 3). The 9 Known limits are each listed: Oncor's slide of 6 August 2026 whose "27 GW" of "Base Load" reads "Eligible" (ERCOT's Batch Zero classes read asked) and its slide of 2 April 2024; WEC's "Demand Update" 2.6 GW of 2 March 2026 (C940-323), its 2.6 GW of 1 June 2026 and its Port Washington copy of 25 June 2025, each naming no state; CenterPoint's Houston deck's 7.5 GW (23 April 2026); CMS's "450 MW Online" (C940-360); a NorthWestern slide with no state; the merger deck's template 130+ GW (C940-175), while its sentence "more than 130 GW of large-load opportunities" is right.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits: PG&E's deck of 24 April 2025 (C940-222) and Fortis's report of ITC's "800 MW ... an additional 800 MW" (7 May 2025, Q7's default).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,216 reads. Landing row C940-85 (replacing C940-84) asks for reviews to C940-441.

## 00:27 UTC

- **C940-441, eye read 198 (table138, seed 94198; `runs/c940/eye198/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 40 right, 11 Known limits, 9 not sure (Q4 7, Q5 1, Q6 1: NextEra's 16.5 GW and AES's 310 MW). The 11 Known limits are each listed: NorthWestern's slides with no state (3); CenterPoint's cumulative chart (2) and its Houston deck's 7.5 GW of 23 April 2026 naming no state; WEC's Vantage copy with no state and its "Adding 500 MW" (C940-288); Oncor's "approximately 27 gigawatts of base load" read asked (6 August 2026) and its slide of 6 August 2024; the merger deck's template 130+ GW (C940-175). DTE's 4 GW reading "opportunities" (5 December 2025) is right (C940-316).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,156 reads.

## 00:26 UTC

- **C940-440, eye read 197 (table138, seed 94197; `runs/c940/eye197/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. FirstEnergy's "~95GWs in large load studies" (30 July 2025) takes "data centers" from the next item on the slide, "Cumulative Data Center Demand": listed (C940-318, after C940-163).
  - After the full read: 45 right, 13 Known limits, 2 not sure (Q4 2). The 13 Known limits are each listed: the row above; WEC's copies with no state (Port Washington twice, Vantage twice, its 2.2 GW site, the 2.1 GW of 7 November 2025); Sempra's line of Oncor's 137 GW (C940-276); Oncor's "approximately 27 gigawatts of base load" read asked (6 August 2026); CenterPoint's "~2 GWs" of studied load read asked and its cumulative chart; CMS's "450 MW Online" and its ~100 MW signed in 2025 (C940-360). DTE's "additional 3-4 GW of new load" read "opportunities" in its deck of 7 November 2025 is right: the listed limit is the 4 GW that reads "discussions" (five decks, 23 March to 5 November 2026), and C940-316 settled those reading "opportunities" right (to 17 February 2026).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, TEP's second site's "500 MW to 700 MW" in Fortis's report of 1 August 2025 (Q7's default).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,096 reads.

## 00:25 UTC

- **C940-439, eye read 196 (table138, seed 94196; `runs/c940/eye196/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine, and the same row C940-399 recorded. Sempra's line "representing 137 gigawatts of potential load active in its interconnection queue" (25 February 2025) is a sentence cut at a line in lower case, so it reads as Sempra's with no state: listed (C940-276), six reads agreeing.
  - After the full read: 49 right, 7 Known limits, 4 not sure (Q4 4). The 7 Known limits are each listed: the row above; CMS's pipeline chart (two figures); Oncor's "approximately 24 GW" of base load read asked (5 November 2026); WEC's Cloverleaf copy with no state; DTE's 4 GW reading "discussions" (15 May 2026); CenterPoint's Houston deck naming no state (23 October 2025).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026). Fortis's report that the ACC "approved an Energy Supply Agreement for approximately 300 megawatts" (12 February 2026) is TEP's, right (C940-437).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 10,036 reads.

## 00:24 UTC

- **C940-438, eye read 195 (table138, seed 94195; `runs/c940/eye195/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. Alliant's "recently executed electric service agreement (ESA) for 900 megawatts for the QTS Madison site" (7 November 2025) names a place by its city only, so it takes no state: listed, as C940-404 read it.
  - After the full read: 48 right, 9 Known limits, 3 not sure (Q4 3). The 9 Known limits are each listed: the one above; CMS's "450 MW Online" (C940-360, two decks); Oncor's slide of 6 August 2024 (its 25 GW) and its request chart of 3 March 2025; Evergy's letter of intent with Digital Realty (C940-318); DTE's 4 GW reading "discussions" (15 May 2026); AES's 1.2 GW sub-bullet (C940-315); WEC's 2.6 GW of 3 August 2026 naming no state. AES's "Signed agreements to support 1.2 GW of new data center load at US utilities" (1 August 2024), under agreement, is right.
  - Dropped, read blind: 60 of 60 as settled; 57 right and 3 listed Known limits: Fortis's report of ITC's 1,600 MW (4 November 2025) and of TEP's second site's "500 MW to 700 MW" (1 August 2025), both Q7's default, and PSE&G's 9,400 MW (C940-291).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,976 reads.

## 00:23 UTC

- **C940-437, every settled dropped sentence of Fortis's reports by the company it names (`runs/c940/probe_ids/fortis_reports.py`, `fortis_reports138.out`): 14 sentences, each settled by Q7's rule; no change.**
  - Not run before in this form: C940-429 grouped dropped copies by their text, so Fortis's sentences on TEP and on ITC were never set side by side by company. Two blind reads mistook whose an ITC figure is: C940-361's took ITC's 1,600 MW at Big Cedar as Alliant's to give, and C940-436's took the substation "to support 300 megawatts" for TEP's agreement.
  - Right, 5: each is TEP's ~300 MW agreement, the settled exception (TEP's own filings give the row). Three name TEP (1 August 2025, 12 February 2026, 6 May 2026); two say only "The agreement, requiring potential power demand of approximately 300 MW, is subject to approval by the" ACC (1 August 2025), the sentence after the one that names TEP.
  - Known limits, 9, by Q7's default: TEP's "total of 600 MW" (two sentences) and "500 MW to 700 MW at a second site" (1 August 2025); ITC's Big Cedar figures, "up to 1,600 MW" (7 May and 4 November 2025), "another 1,600 MW" (6 May 2026), "800 MW ... an additional 800 MW" (7 May 2025 and 3 November 2026) and the substation "to support 300 megawatts" (6 May 2026), the one 300 MW figure that is not TEP's.
  - The read for the next blind pass: a Fortis 300 MW is right only when it is TEP's agreement; ITC's substation of 300 MW is a Known limit.

## 00:22 UTC

- **C940-436, eye read 194 (table138, seed 94194; `runs/c940/eye194/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 6 Known limits, 6 not sure (Q4 6). The 6 Known limits are each listed: WEC's copies with no state (Port Washington, Cloverleaf, the 2.6 GW of 1 June 2026); a NorthWestern slide with no state; Oncor's slide of 6 August 2024 (its 25 GW); Oncor's "approximately 27 gigawatts of base load" read asked (6 August 2026).
  - Dropped, read blind: 59 of 60 as settled; the difference mine. Fortis's report of 6 May 2026 that at ITC "the substation was completed to support 300 megawatts ("MW") of load growth" is ITC's, a sister company that files its own reports: Q7's default, a Known limit, settled so by hand with ITC's other figures ("substation of 300 MW"; C940-194, C940-215). I took it for TEP's ~300 MW agreement, the settled exception, which it is not. After the full read: 59 right and 1 Known limit, this one.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,916 reads.

## 00:21 UTC

- **C940-435, eye read 193 (table138, seed 94193; `runs/c940/eye193/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 49 right, 7 Known limits, 4 not sure (Q4 4). The 7 Known limits are each listed: WEC's copies with no state (Cloverleaf, Port Washington, Vantage); a NorthWestern slide with no state; Black Hills's 2022 option to 75 MW (C940-191); the merger deck's template 130+ GW (C940-175); DTE's 4 GW reading "discussions" (28 September 2026). WEC's 10-Q of 30 October 2026, "we expect up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor through 2031" after Microsoft's plans "in southeastern Wisconsin", WI, is right: the listed limit is the deck's footnote (C940-316), not this sentence.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, TEP's second site's "500 MW to 700 MW" in Fortis's report of 1 August 2025.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,856 reads.

## 00:20 UTC

- **C940-434, eye read 192 (table138, seed 94192; `runs/c940/eye192/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 9 Known limits, 4 not sure (Q4 4). The 9 Known limits are each listed: WEC's copies with no state (Port Washington, the 2.6 GW of 4 September 2026 and the 2.1 GW of 7 November 2025) and its "Adding 500 MW" (C940-288); CenterPoint's 3.5 GW of Houston naming no state (C940-229) and its cumulative chart; a NorthWestern slide with no state; AES's 1.2 GW sub-bullet (C940-315); CMS's ~100 MW signed in 2025 (C940-360).
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 listed Known limits: TEP's 600 MW and its second site's "500 MW to 700 MW" in Fortis's report of 1 August 2025, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and PG&E's deck of 24 April 2025 (C940-222).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,796 reads.

## 00:19 UTC

- **C940-433, eye read 191 (table138, seed 94191; `runs/c940/eye191/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 48 right, 8 Known limits, 4 not sure (Q4 4). The 8 Known limits are each listed: Oncor's base load (24 GW, 19 GW) and its slide of 2 April 2024; CenterPoint's base load on its slide of 27 October 2026, naming no state; FirstEnergy's 14,365 MW after a legend (C940-72); the merger deck's template 130+ GW reading VA from a list (C940-175); CMS's pipeline chart; DTE's 4 GW of "3-4 GW" reading "discussions" from the bullet before (C940-316). WEC's footnote "400 MW of additional growth" (4 December 2026) is right.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, PSE&G's slide of 5 August 2025 whose two columns run together (9,400 MW, C940-291).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,736 reads.

## 00:18 UTC

- **C940-432, eye read 190 (table138, seed 94190; `runs/c940/eye190/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026), not stated, not data centers, is right, as nine reads found: the listed limit on ConEd's list of customers is the figures left out of it (Etihad Park's 50 MW, JFK's 166 MW), not the 47 MW kept (C940-371 recorded the same).
  - After the full read: 46 right, 13 Known limits, 1 not sure (Q4 1). The 13 Known limits are each listed: WEC's copies with no state (Port Washington twice, Vantage, its 2.2 GW site, Cloverleaf); CenterPoint's 12 GW of Houston naming no state (C940-315) and its cumulative chart; FirstEnergy's 19 GW (C940-280); Oncor's 5 GW taking the next label's "Potential" and its slide of 6 August 2024 (C940-99a); AES's 1.2 GW sub-bullet (C940-315); CMS's ~200 MW of 2022 (C940-326); Evergy's letter of intent with Digital Realty (C940-318).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (4 November 2025; Q7's default). Fortis's report of TEP's ~300 MW agreement (1 August 2025) is right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,676 reads.

## 00:18 UTC

- **C940-431, eye read 189 (table138, seed 94189; `runs/c940/eye189/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. Oncor's request chart of 3 March 2025 ("Government: 4 requests ... Utility: ... 3 GW"), whose 3 GW row also stands for the crypto 3 GW joined to it, is the listed chart whose labels are set apart from its values (C940-151); I had taken it for the sentence of 26 February 2026 ("Utility: 90 requests totaling 3 GW"), which is right.
  - After the full read: 41 right, 16 Known limits, 3 not sure (Q4 3). The 16 Known limits are each listed: the chart above; WEC's copies with no state (Port Washington twice), its "Adding 500 MW" (C940-288, twice) and its footnote's "Microsoft/SE WI 3,200 MW" (C940-316); CMS's pipeline chart (3) and its "450 MW Online" (C940-360); CenterPoint's base load on its slide of 27 October 2026, its cumulative chart and its 4.2 GW of Houston, each naming no state; FirstEnergy's "+30,000MW" of studies (C940-334); Sempra's 137 GW naming no state; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits, ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026) and Fortis's report of ITC's 1,600 MW (4 November 2025; Q7's default).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,616 reads.

## 00:17 UTC

- **C940-430, eye read 188 (table138, seed 94188; `runs/c940/eye188/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine, each a listed kind the review has met before. FirstEnergy's 19 GW of 27 October 2026 ("Pipeline demand at 19 GW; in active contract negotiations with ~4 GW") is drawn beside the ~4 GW and listed (C940-280). FirstEnergy's Ohio slide of 8 November 2024, "42 large load studies >500MW in 2024 estimated at +30,000MW", takes "data centers" from the next bullet, listed (C940-334). I had read both right.
  - The draw took CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026, the row C940-423 settled a Known limit by hand; the blind first pass read it a Known limit, the first read since.
  - After the full read: 44 right, 11 Known limits, 5 not sure (Q4 5). The 11 Known limits are each listed: the two above; CenterPoint's base load and its studied "~4 GWs" read asked, and its cumulative chart naming no state; WEC's copies with no state (its 2.2 GW site, the I-94 corridor, Cloverleaf); CMS's "~100 MW signed in 2025" (C940-360); Oncor's request chart of 3 March 2025; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,556 reads.

## 00:16 UTC

- **C940-429, copies of one dropped sentence in other filings (`runs/c940/probe_ids/dropped_copies.py`, `dropped_copies138.out`): no correction.**
  - Not run before in this form: C940-321's `dropped_likes.out` set the reads of one dropped sentence side by side, not one sentence beside its copies in other filings. The probe groups the 607 settled dropped sentences by company and text (lower case, digits masked, spaces folded): 30 groups of copies hold 72 sentences, and no group is settled two ways. A second pass takes near copies, two sentences of one company whose folded texts are at least 85% alike (difflib's ratio): 6 pairs are settled two ways, and each holds.
    - CMS's slide of new load (6 February and 24 April 2025, the same text): "mended" and "a row now" both give a row on table138.
    - AES's sub-bullets "◦ 900 MW of new data center load growth at AES Ohio" (31 October 2024) and "◦ 2.1 GW of data center growth at AES Ohio" (28 February 2025): the 900 MW is a row from its own sub-bullet; the 2.1 GW is a row from another sentence of its filing ("signed agreements"), so its sub-bullet is rightly its repeat.
    - Black Hills's "1.8 GW data center" (8-Ks of 6 May and 5 August 2026): the first is a row from its own sentence; the second is a row from another sentence of its filing, so this copy is its repeat.
    - ConEd's slide "Broad electric growth across our service territory" (7 May, 6 August and 5 November 2026): only the deck of 5 November lists Etihad Park "growing from 6 to 50 MW", the listed kind; the earlier two give only "20 MW of fast-charging capacity" and are right.
    - Exelon's chart "18 GW Commitments with Customer Protections" (12 February and 6 May 2026): on 12 February the generic reader's 18 GW is a row, under agreement, settled right by 10 reads, beside chain 900's 19 GW; on 6 May chain 900's reader has the 18 GW, so the chart's copy is left out as its figure. Both follow the method's rule on figures chain 900's readers have.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences.

## 00:14 UTC

- **C940-428, eye read 187 (table138, seed 94187; `runs/c940/eye187/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 10 Known limits, 4 not sure (Q4 4). The 10 Known limits are each listed: WEC's copies with no state (Vantage, Port Washington) and its "Demand Update" 2.6 GW (C940-323); CenterPoint's figures of Houston with no state, its 8 GW and 3.5 GW of 23 April 2026 (C940-229, C940-315); Oncor's 19 GW of base load, its request chart of 3 March 2025 and its slide of 2 April 2024; CMS's pipeline chart; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled, all right. Fortis's report of TEP's ~300 MW agreement (1 August 2025) is right; PG&E's 3.6 GW of 12 February 2026 with no load word beside it is the deck's copy of the row "approximately 3.6 GW now in final engineering".
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,496 reads.

## 00:14 UTC

- **C940-427, eye read 186 (table138, seed 94186; `runs/c940/eye186/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 42 right, 12 Known limits, 6 not sure (Q4 6). The 12 Known limits are each listed: WEC's copies with no state (Port Washington, Cloverleaf, the I-94 corridor twice); Oncor's base load (27 GW twice, 14 GW) and its slide of 6 August 2024 (C940-99a); CenterPoint's "Eligible as Studied Load(3) ~4 GWs" read asked; CMS's pipeline chart; a NorthWestern slide with no state; Evergy's letter of intent with Digital Realty (C940-318).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits, Fortis's reports of ITC's 800 MW (3 November 2026; Q7's default) and of TEP's "500 MW to 700 MW at a second site" (1 August 2025). Fortis's report of TEP's ~300 MW agreement (6 May 2026) is right.
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,436 reads.

## 00:13 UTC

- **C940-426, eye read 185 (table138, seed 94185; `runs/c940/eye185/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. NorthWestern's 10-Q of 5 November 2026 ("The combined energy service requirement associated with our remaining development agreements is currently expected to be 75 megawatts", under agreement, no state) is settled not sure: the list's entry names its missing state (C940-234), and Q4, still open, holds its stage. The rows that are both, this 10-Q's 75 MW and 1,250 MW, are the only two, and both are settled not sure, so Q4 is applied first throughout; I had called it the listed limit.
  - After the full read: 45 right, 12 Known limits, 3 not sure (Q4 2, Q6 1). The 12 Known limits are each listed: WEC's copies with no state (Port Washington, Vantage, the I-94 corridor twice), its "Demand Update" 2.6 GW (C940-323) and its footnote's "Microsoft/SE WI 3,200 MW" (C940-316); FirstEnergy's 14,365 MW after a legend (C940-72); CenterPoint's cumulative chart; Oncor's base load, 27 GW and 24 GW; the merger deck's template 130+ GW (C940-175); CMS's ~200 MW of 2022 (C940-326).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, PSE&G's slide of 5 August 2025 whose two columns run together (9,400 MW, C940-291).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,376 reads.

## 00:07 UTC

- **C940-425, copies of one figure matched by the words on one side of it (`runs/c940/probe_ids/verdict_likes_side.py`, `verdict_likes_side138.out`): no correction.**
  - Not run before in this form: C940-316's probe matched copies by 60 characters on both sides of the figure, and C940-423's pair (CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July and 27 October 2026) had different neighbours on its right. This groups the settled rows by company, value as written and 25 characters before the figure, and again by 25 characters after it (lower case, digits masked), and prints each group whose verdicts differ.
  - 16 groups; the CenterPoint pair is no longer among them. Groups 4 to 16 are NorthWestern's slides of announced customers and WEC Energy Group's copies of Vantage's 1.3 GW, its 2.2 GW site and its 3.5 GW: their 63 rows were checked by script against the two rules that split them, and all 63 hold. Each of the 30 with no state is a Known limit (listed), and every row with a state (MT or WI) is right, or not sure where it reads under agreement from "Development Agreement" (Q4).
  - Groups 1 to 3 are listed entries. AES's 1.2 GW of 1 August 2024 is under agreement in the release ("Signed agreements") and not stated in the 10-Q, whose sub-bullet's lead-in the extract did not keep (C940-315). DTE's 4 GW of "3-4 GW" reads its own "opportunities" in the decks of 7 November 2025 to 17 February 2026, and "discussions" from the bullet before in the five of 2026 after it (C940-316).
  - Settled, unchanged: 751 rows, 575 right, 129 Known limits, 47 not sure.
  - Landing row C940-84 requested at 80d9e606b or later. It replaces C940-83 and covers C940-415 to C940-425, the settled verdict of C940-423 included. Chain 925's and 940's 359 tests pass (`runs/c940/tests_c425.out`); the nine landing-file tests pass with the row, 137 passed and 2 skipped (`runs/c940/tests_landing_c425.out`). No file the branch changes holds an em dash, and none is under `site/` (3,727 files).

## 00:05 UTC

- **C940-424, eye read 184 (table138, seed 94184; `runs/c940/eye184/`), both sides read blind (`close.out`), closed on the verdicts of C940-423: no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine. CenterPoint's "Eligible as Base Load(2) ~10GWs" of 27 October 2026, on a slide naming no state, is a Known limit (settled so since C940-297); I had read it right, and reading it beside the 28 July copy began C940-423. The merger deck's sentence "more than 130 GW of large-load opportunities in its pipeline" (18 May 2026) is right, as 16 reads found: it is another row than the template's 130+ GW (C940-396); I had called it the template.
  - After the full read: 45 right, 10 Known limits, 5 not sure (Q4 3, Q6 2). The 10 Known limits are each listed: WEC's copies with no state (Vantage three times, the I-94 corridor); CMS's 450 MW Online (C940-360) and its pipeline chart; Oncor's 27 GW of base load (C940-316) and its request chart of 3 March 2025; CenterPoint's base load above; AES Indiana's 390 MW.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, PSE&G's slide of 5 August 2025 whose two columns run together (9,400 MW, C940-291). Fortis's report of TEP's ~300 MW agreement (1 August 2025) is right.
  - Settled: 751 rows, 575 right, 129 Known limits, 47 not sure; dropped, 607 sentences in 9,316 reads.

- **C940-423, ERCOT's Batch Zero base-load and studied-load figures set side by side (`runs/c940/probe_ids/base_load_side.py`, `base_load_side138.out`): 1 settled verdict corrected; no mend.**
  - Not run before in this form: C940-316 grouped copies of one figure by their fields (company, MW, stage, state, measure words, stage words), so copies whose state or stage words differ were never set side by side. The probe takes every settled row whose figure has "base load", "studied load" or "Batch Zero" within 160 characters of its sentence (the sentence read from the extract by its sha1): 54 rows, all settled.
  - CenterPoint's 10 GW of base load is 3 rows settled two ways. The 10-Q of 27 October 2026 ("Houston Electric estimates that 10 gigawatts of its previously submitted base load demand and approximately two gigawatts of its previously submitted studied load demand remain as part of ERCOT's Batch Zero process", asked, TX) and the slide of the same day ("Eligible as Base Load(2) ~10GWs", asked, no state) are Known limits by hand since C940-297, whose reads differed (3 right and 5 Known limits; 1 and 2). The slide of 28 July 2026 ("Eligible as Base Load(2) ~10GWs", asked, TX) was settled right by its 18 reads, all right, so no hand group took it. It is the same figure, read asked by the words nearest it, the kind the list names; as C940-315 and C940-316 settled copies of one figure one way (CenterPoint's 57 GW, Oncor's 27 GW and 24 GW), it is now a Known limit by hand (`runs/c940/settle_hand.py`, the group of C940-423; `settle_hand.before423.py` kept). The list's entry now names CenterPoint's base load beside Oncor's.
  - The rest hold (AEP Texas 4 rows, CenterPoint 19, DTE 8, Oncor 23). Every studied-load figure read asked is a Known limit (CenterPoint's "~4 GWs" and "~2 GWs" on its slides and the 10-Q's "two gigawatts"), and every one read in study by its own words is right (Oncor's 17 GW and 21 GW of studied load, its ~9 GW and ~10 GW of technical studies). Every base-load figure is read asked, and every one is now a Known limit (Oncor's 27 GW, 24 GW, 19 GW and 14 GW; CenterPoint's 10 GW). CenterPoint's charts of cumulative energization and the figures of its slide of 27 October 2026 naming no state are Known limits as listed (C940-337, C940-315). The totals of both classes, or of none, are right: CenterPoint's 14 GW ("expected to be eligible as base load or studied load", 28 July 2026, and its copies) and 17 GW submitted, its 12 GW of Batch Zero demand (footnote of 27 October 2026); Oncor's 44 GW and 45 GW, its 10 GW already energized and its 298 GW queue; AEP Texas's 40 GW, 45 GW and 49 GW of "prospective load seeking consideration" for Batch Zero. DTE's eight 4 GW rows came in by "baseload generation" in their decks, not by Batch Zero, and stand as C940-316 settled them.
  - Settled now (`runs/c940/probe_ns/settle_verdicts138bk.out`): 751 rows, 575 right, 129 Known limits, 47 not sure, none not right; the opening's line and the method note are corrected.

## 00:01 UTC

- **C940-422, eye read 183 (table138, seed 94183; `runs/c940/eye183/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference was mine: CenterPoint's 10-Q of 27 October 2026, "10 gigawatts of its previously submitted base load demand", read as asked, is the listed Batch Zero limit (base load read asked, C940-316); I had read it right. After the full read: 48 right, 10 Known limits, 2 not sure (Q4 2). The 10 Known limits are each listed: WEC's copies with no state (Port Washington, the I-94 corridor) and its "Adding 500 MW" (C940-288); the merger deck's 51 GW; a NorthWestern slide with no state; Black Hills's 2022 option to 75 MW (C940-191); CenterPoint's cumulative chart and its 57 GW naming no state; Evergy's letter of intent with Digital Realty (C940-318); the Batch Zero base load above.
  - Dropped, read blind: 59 of 60 as settled. The one difference was mine: PG&E's deck of 24 April 2025 is a listed Known limit (outside chain 900's table, C940-222); I had read it right. After the full read: 59 right, 1 Known limit.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 9,256 reads.

## 23:59 UTC

- **C940-421, eye read 182 (table138, seed 94182; `runs/c940/eye182/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 45 right, 12 Known limits, 3 not sure (Q4 2, Q6 1). The 12 Known limits are each listed: WEC's copies with no state (4: Port Washington twice, its 2.2 GW site, the I-94 corridor) and its "Demand Update" 2.6 GW (C940-323); CMS's pipeline chart (2); NorthWestern's slides with no state (2); CenterPoint's cumulative chart; Oncor's request chart of 3 March 2025; AES Indiana's 390 MW.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (4 November 2025; Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 9,196 reads.

## 23:59 UTC

- **C940-420, eye read 181 (table138, seed 94181; `runs/c940/eye181/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 41 right, 11 Known limits, 8 not sure (Q4 6, Q6 2). The 11 Known limits are each listed: WEC's copies with no state (Port Washington, Cloverleaf, the I-94 corridor, Vantage) and its "Adding 500 MW" (C940-288); CenterPoint's cumulative chart and its 3.5 GW naming no state; Oncor's 27 GW of base load (C940-316); DTE's "3-4 GW" (C940-334); Alliant's QTS Madison site; a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of TEP's "total of 600 MW" (1 August 2025). Fortis's report of TEP's ~300 MW agreement, in the same filing, is right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 9,136 reads.

## 23:58 UTC

- **C940-419, eye read 180 (table138, seed 94180; `runs/c940/eye180/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 44 right, 14 Known limits, 2 not sure (Q4 2). The 14 Known limits are each listed: WEC's copies with no state (4) and its "Adding 500 MW" (C940-288); CMS's new-load chart, "~100 MW b signed in 2025" and "450 MW Online" (C940-360); Oncor's Batch Zero slide of 6 August 2026 (C940-316), its slide of 6 August 2024 and its request chart of 3 March 2025; FirstEnergy's 14,365 MW after a two-label legend (C940-72); CenterPoint's cumulative chart; Evergy's letter of intent with Digital Realty (C940-318); a NorthWestern slide with no state.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (7 May 2025; Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 9,076 reads.

## 23:57 UTC

- **C940-418, eye read 179 (table138, seed 94179; `runs/c940/eye179/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the 1 difference mine. Black Hills's slide of 5 November 2025, "Engaged with high-quality partners representing 3 GW+ of data center load requests", gives no state in its sentence; WY comes from "Ready Wyoming" elsewhere on the slide: the listed limit of a slide's state taken from anywhere on it.
  - After the full read: 45 right, 11 Known limits, 4 not sure (Q4 3, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 9,016 reads.

## 23:56 UTC

- **C940-417, eye read 178 (table138, seed 94178; `runs/c940/eye178/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 43 right, 15 Known limits, 2 not sure (Q4 2). The 15 Known limits are each listed: WEC's copies with no state (3), its "Adding 500 MW" and "Demand Update" 2.6 GW (C940-288, C940-323) and its Oracle footnote; CMS's pipeline chart (2) and "450 MW Online"; the merger deck's 130 GW template text and its 15 GW given VA from a list; CenterPoint's cumulative chart; Oncor's slide of 6 August 2024; DTE's "3-4 GW" (C940-334); Alliant's QTS Madison site.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (7 May 2025; Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,956 reads.

## 23:55 UTC

- **C940-416, eye read 177 (table138, seed 94177; `runs/c940/eye177/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 47 right, 10 Known limits, 3 not sure (Q4 3). The Known limits are each listed: WEC's copies with no state (Vantage, Port Washington, Cloverleaf, the I-94 corridor), CenterPoint's two charts and its 12 GW naming no state (3), Oncor's 19 GW of Batch Zero eligible load (5 November 2026), AES Indiana's 390 MW, and CMS's pipeline chart.
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (4 November 2025; Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,896 reads.

## 23:55 UTC

- **C940-415, eye read 176 (table138, seed 94176; `runs/c940/eye176/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the 1 difference mine. WEC's "Demand Update" of 2 March 2026, "bringing forecasted demand in I-94 corridor to 2.6 GW", data centers not named: listed (C940-323), as the 500 MW of the same sentence is (C940-288).
  - After the full read: 43 right, 16 Known limits, 1 not sure (Q4 1).
  - Dropped, read blind: 59 of 60 as settled; the 1 difference mine. PSE&G's slide of 5 August 2025 runs two columns together, so its 9,400 MW is dropped there; the release of the same day gives the row: listed (C940-291). After the full read: 57 right, 3 listed Known limits (that slide; Fortis's report of TEP's second site, "500 MW to 700 MW", 1 August 2025; ConEd's "growing from 6 to 50 MW", 5 November 2026). Fortis's report of TEP's ~300 MW agreement (1 August 2025) is right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,836 reads.

## 23:49 UTC

- **C940-414, eye read 175 (table138, seed 94175; `runs/c940/eye175/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine.
    - Oncor's "Utility: 73 Requests totaling 3 GW" (3 March 2025) looks right on its own words, but its one row also stands for the chart's crypto 3 GW, joined to it by the repeat rule (C940-151): the listed request chart of 3 March 2025. Its "Government: 4 requests totaling to 14MW" is right.
    - WEC's footnote of 4 December 2026, "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth": the 400 MW is right, as 11 reads found; the listed limits are the footnote's 3,200 MW and 1,300 MW.
  - After the full read: 43 right, 15 Known limits, 2 not sure (Q4 1, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,776 reads.

## 23:48 UTC

- **C940-413, eye read 174 (table138, seed 94174; `runs/c940/eye174/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the 1 difference mine. Sempra's release of 6 August 2026, "consisting of approximately 27 gigawatts of base load and approximately 17 gigawatts of studied load": the 27 GW of base load is read asked from the nearest words, the listed limit of C940-316. The 17 GW beside it, read in study, is right.
  - After the full read: 48 right, 7 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, ConEd's "growing from 6 to 50 MW" (5 November 2026).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,716 reads.

## 23:47 UTC

- **C940-412, eye read 173 (table138, seed 94173; `runs/c940/eye173/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the 1 difference mine. CenterPoint's "~10GWs" of 28 July 2026 carries its own label, "Eligible as Base Load", in the category mix beside the chart: right, as 17 reads found. The listed limit of C940-337 is the values of the cumulative energization chart ("~3 GWs ~9 GWs ~11GWs ~13GWs"), not this one.
  - After the full read: 47 right, 8 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,656 reads.

## 23:46 UTC

- **C940-411, eye read 172 (table138, seed 94172; `runs/c940/eye172/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the 1 difference mine. FirstEnergy's release of 27 October 2026, "is in active negotiations for approximately 4 gigawatts of additional load", is read asked from its own sentence: right, as 9 reads found. The listed limit of C940-280 is the slide's ~4 GW, whose "negotiations" went to the 19 GW beside it, not this sentence.
  - After the full read: 42 right, 11 Known limits, 7 not sure (Q4 7).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, ConEd's stadium and park "growing from 6 to 50 MW" (5 November 2026).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,596 reads.

## 23:45 UTC

- **C940-410, eye read 171 (table138, seed 94171; `runs/c940/eye171/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 50 right, 9 Known limits, 1 not sure (Q4 1). The Known limits are each listed: CenterPoint's Houston figures and charts with no state (3), Oncor's Batch Zero chart (2), CMS's Corning "~100 MW b signed in 2025", a NorthWestern slide naming no state, WEC's footnote naming Oracle, and Black Hills's 2022 option to 75 MW.
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,536 reads.

## 23:44 UTC

- **C940-409, eye read 170 (table138, seed 94170; `runs/c940/eye170/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 57 of 60 as settled; all 3 differences mine.
    - Black Hills's 2022 "option to expand" to 75 MW for the crypto mining customer in Cheyenne, under agreement from the agreement that holds it: listed (C940-191, C940-318).
    - NorthWestern's two cards of 9 December 2025 and 12 February 2026 reading "Agreement Status: Letter of Intent + Development Agreement", asked from the letter of intent: right, as 6 and 10 reads found. Q4 holds the rows read under agreement from "Development Agreement" alone, like eye read 167's card of 12 February 2026, which stays not sure.
  - After the full read: 42 right, 13 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (Q7's default). Fortis's report of TEP's ~300 MW agreement (6 May 2026) is right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,476 reads.

## 23:44 UTC

- **C940-408, eye read 169 (table138, seed 94169; `runs/c940/eye169/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The difference is mine. Oncor's slide in Sempra's deck of 2 April 2024 ("Electrification effort projected ... to increase demand ~4x to more ... than 26 GW by 2040") is right, not stated, as seven reads found. It was a listed Known limit, read asked from "Home to robust data center pipeline" three bullets on, until mend 129; the list has not held it since (C940-279). The pass read from an older line of the review.
  - After the full read: 46 right, 10 Known limits, 4 not sure (Q4 4).
  - Dropped, read blind: 60 of 60 as settled, all right. They include both of Fortis's reports of TEP's ~300 MW agreement (6-Ks of 1 August 2025 and 6 May 2026), right because TEP's own filings give the row.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,416 reads.

## 23:42 UTC

- **C940-407, eye read 168 (table138, seed 94168; `runs/c940/eye168/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The difference is mine, and listed: the merger deck's footnote in NextEra's copy (18 May 2026), whose "130+ GW data center opportunity" runs into the template text ("NextEra Energy + Dominion Energy World leader in storage"). The template text's 130 GW is a Known limit (C940-175). C940-263 corrected that entry only for the 132 GW and 21 GW in Dominion's copy.
  - After the full read: 42 right, 13 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,356 reads.

## 23:41 UTC

- **C940-406, eye read 167 (table138, seed 94167; `runs/c940/eye167/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The difference is mine, and listed: FirstEnergy's deck of 30 July 2025 ("Pipeline Contracted 5,650 14,365 MW"). Its 14,365 MW follows a legend of two stage labels, so it is not stated (C940-72, C940-297).
  - After the full read: 44 right, 12 Known limits, 4 not sure (Q4 4).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW (Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,296 reads.

## 23:41 UTC

- **C940-405, eye read 166 (table138, seed 94166; `runs/c940/eye166/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine, each listed.
    - Corning's "~100 MWb signed in 2025" on CMS's new-load chart (27 October 2026), read by the words nearest it (C940-360). The chart's "~195 MWb signed YTD" is right.
    - AES's "1.2 GW of new data center load at U.S. utilities" (10-Q of 1 August 2024), a sub-bullet whose lead-in the extract did not keep, so it has no stage (C940-315).
  - After the full read: 51 right, 8 Known limits, 1 not sure (Q4 1).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,236 reads.

## 23:40 UTC

- **C940-404, eye read 165 (table138, seed 94165; `runs/c940/eye165/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine.
    - Alliant's "recently executed electric service agreement (ESA) for 900 megawatts for the QTS Madison site" (7 November 2025) names a place by its city only, so it takes no state: listed.
    - Dominion's "Dominion VA includes ... 29.5 GW under Substation Engineering Letter of Authorization" (18 May 2026), with no state, is right. "Dominion VA" is a company serving VA and NC (C940-298), as seven reads found.
  - After the full read: 49 right, 8 Known limits, 3 not sure (Q4 2, Q5 1).
  - Dropped, read blind: 60 of 60 as settled, all right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,176 reads.

## 23:39 UTC

- **C940-403, eye read 164 (table138, seed 94164; `runs/c940/eye164/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 54 of 60 as settled; all 6 differences mine, each a listed Known limit the pass read right:
    - Oncor's slide of 6 August 2024 ("growing 15 GW 25 GW interconnection"), its text run together (C940-99a). Eye reads 129 and 157 also called it right on a first pass.
    - FirstEnergy's +17,500 MW, its kind taken from the next bullet.
    - WEC Energy Group's Port Washington copy with no state (C940-342).
    - CenterPoint's "more than 12 gigawatts of firmly committed industrial load", which names only Houston (C940-315).
    - Black Hills's slide, whose state is taken from "Ready Wyoming".
    - Oncor's request chart of 3 March 2025.
  - After the full read: 39 right, 18 Known limits, 3 not sure (Q4 3).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits: Fortis's report of ITC's 800 MW (Q7's default) and ConEd's Etihad Park "growing from 6 to 50 MW".
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,116 reads.

## 23:38 UTC

- **C940-402, rows of one sentence and figure whose verdicts agree but whose fields differ (table138; `runs/c940/probe_ids/same_text_fields.py`, `.out`): a repeat of C940-351, no change.**
  - Of 95 groups, 94 agree in verdict; 12 of these differ in a field. With the one group whose verdicts differ (C940-342), these are the 13 groups C940-351's `like_rows.py` read, and they read the same: 8 differ in the company only, WEC Energy Group's and Wisconsin Electric's own filings of the same day (C940-351's correction) and the merger deck filed by Dominion and NextEra (18 May 2026); MDU's two 50 MW of one sentence of 7 May 2026 ("Approximately 50 MW ... is currently online with an additional 50 MW expected to be fully online by the end of the second quarter of 2026") and Oncor's "Oil + Gas" and "Other" 4 GW (5 November 2025) are two figures each; Ameren's 3.4 GW differs only in how the kind is worded; Otter Tail's 100 MW differs by the text before it (C940-329).
  - The probe was written because the grep before it looked for words C940-329 and C940-351 do not use. It is kept as run, and nothing is changed on its account.

## 23:32 UTC

- **C940-401, eye read 163 (table138, seed 94163; `runs/c940/eye163/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 55 of 60 as settled; all 5 differences mine, each listed or settled before.
    - Listed: FirstEnergy's 19 GW beside "in active contract negotiations with ~4 GW" (27 October 2026; C940-280), and Oncor's Batch Zero classes read by the nearest words (6 August 2026; C940-316).
    - Right as settled: WEC's 10-Q sentence of 30 October 2026 ("we expect up to 3.2 GWs of load growth in the Milwaukee-to-Chicago corridor through 2031"). Listed are the slides' footnotes, not this sentence. Also CMS's "~195 MWb signed YTD" (27 October 2026), as "~110 MW signed YTD" is, and NorthWestern's letter of intent with Quantica (9 December 2025): Q4 is the development agreements, not the letters of intent.
  - After the full read: 45 right, 10 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 listed Known limits: Fortis's three reports of ITC's projects, by Q7's default, and ConEd's Etihad Park "growing from 6 to 50 MW" (5 November 2026).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 8,056 reads.

## 23:31 UTC

- **C940-400, eye read 162 (table138, seed 94162; `runs/c940/eye162/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine.
    - Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026) names a data-center company without "data center": listed (C940-318).
    - Oncor's Q3-2026 "21 GW" of studied load on the chart of 5 November 2026 (mend 138's row) is right, as five reads found. Sempra's earnings release of the same day gives the same 21 GW as studied in a sentence (K31 of this draw).
  - After the full read: 41 right, 14 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled; 56 right and 4 Known limits by Q7's default. All four are Fortis's reports of sister companies: ITC's 800 MW and 1,600 MW, and TEP's 600 MW and "500 MW to 700 MW at a second site" (6-K of 1 August 2025). Fortis's report of TEP's ~300 MW agreement is right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,996 reads.

## 23:30 UTC

- **C940-399, eye read 161 (table138, seed 94161; `runs/c940/eye161/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. Oncor's 137 GW in Sempra's release of 25 February 2025 ("representing 137 gigawatts of potential load active in its interconnection queue") is read as Sempra's with no state, the line before it cut off. That is listed, and Oncor's own release of the day gives the row in TX.
  - After the full read: 49 right, 8 Known limits, 3 not sure (Q4 3).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit by Q7's default. That one is Fortis's report that negotiations go on with TEP's developer "for additional capacity to support a full build at the initial site for a total of 600 MW" (6-K of 1 August 2025), a figure TEP's own filings do not give.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,936 reads.

## 23:28 UTC

- **C940-398, the method note's counts that named an older table, checked on table138 and brought to it.**
  - Exhibit pairs (`runs/c940/exhibit_pairs.py`, `runs/c940/exhibit_pairs_table138.out`): 28 figures that two documents of one filing both give, 56 rows in 16 filings. The output is the same as on table135. The note now names the table of mends 85 to 138.
  - The verdicts: the note said they were given "on the table of mends 85 to 133 (whose rows mends 134 and 135 leave as they are)". Mends 136 to 138 have since changed one qualifier (mend 136, `diff_fields_135_136.out`), 33 grid bases (mend 137, `diff_fields_136_137.out`) and one row's measure words (mend 138, C940-340). None of these is a field a verdict is checked against. `settle_verdicts.py` checks each read's fields against table138 itself, and it settles all 751 rows there. The note now says the verdicts are given on the table written (mends 85 to 138).
  - The 166 figures left out beside rows: the note adds that table138 gives the same 166 (C940-395).
  - The note's line on repeats was brought to table138 in C940-397. Its opening says its counts are of the table written at 21:44 UTC (table138).

## 23:27 UTC

- **C940-397, repeats counted again on table138 (`runs/c940/repeats_count.py`, `runs/c940/repeats_count138.out`): as on table131; method note names table138.**
  - Within one document, rows with the same company, stage and MW: of 969 figures, the generic reader's extra rows are 18. They differ in service date 15, state 1, both 1, and another period or grid 1. Chain 900's readers' extra rows are 27 (another year, measure or quarter of a slide). These are the counts of `repeats_count131.out`.
  - The 22 document-and-figure pairs the generic reader gives twice or more were each read. Examples: AEP's "24 gigawatts of incremental load by 2030" beside "new load by end of decade" (30 July 2025), and WEC's "1,800 MW of Additional Demand through 2029" beside its sales-forecast copy. Their 45 rows are all settled: 43 right and 2 listed Known limits. The two are WEC's Oracle 1,300 MW in the footnotes of 6 November and 4 December 2026, which name a data-center company without "data center". Each copy is kept as the method note's repeat rule says: a figure restated under another service date is a row of its own.
  - The method note's sentence on these counts now names the table of mends 85 to 138, the table written.

## 23:26 UTC

- **C940-396, eye read 160 (table138, seed 94160; `runs/c940/eye160/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 56 of 60 as settled; all four differences mine.
    - Oncor's "17 GW Studied Load" (6 August 2026) has its label beside it and is right, as six reads found. The Batch Zero limit (C940-316) covers figures read by the nearest words.
    - CenterPoint's "10 gigawatts of its previously submitted base load demand" (10-Q of 27 October 2026) falls under that limit.
    - Oncor's 5 GW (5 November 2026) takes the next label's "Potential": listed.
    - The merger slide's "130+ GW large load ... (FL, VA, NC, SC - and across America)" (18 May 2026) reads VA from a list of states: listed, as five reads found. The sentence form of the same figure ("more than 130 GW of large-load opportunities"), drawn in eye read 155, is another row and right.
  - After the full read: 42 right, 15 Known limits, 3 not sure (Q4 3).
  - Dropped, read blind: 60 of 60 as settled, all right. ComEd's "proposed tariff for large load (50 MW+) customers" (31 July 2025) is a threshold.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,876 reads.

## 23:25 UTC

- **C940-395, the read frames checked again on table138: every figure and sentence the eye reads draw from has been read and settled.**
  - The kept side: the generic reader's 751 rows, all in `docs/state/c940/settled_verdicts.csv`.
  - The dropped side: the extract's 967 sentences, of which 387 give a generic row and 580 give none. All 580 are in `docs/state/c940/settled_dropped.csv`. Its 607 also hold 27 sentences that now give a row (17 mended, 10 a row now), as C940-302 found on table132.
  - The figures left out of the 387 sentences that give a row: `runs/c940/sample_partial.py` on table138 (`runs/c940/partial138/counts.out`) finds the same 166, by the same reasons, as on table137. Leaving out eye reads 120 to 122 leaves none to draw, so all 166 were read (C940-337 to C940-339).
  - So eye reads from here are re-reads of settled rows and sentences. They test the verdicts, not the coverage.

## 23:24 UTC

- **C940-394, eye read 159 (table138, seed 94159; `runs/c940/eye159/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. CMS's "~9 GW Pipeline" (28 April 2026) is the chart's own total and right, as eight reads found. Only the chart's segments, read by the words nearest them, are the listed limit.
  - After the full read: 52 right, 6 Known limits, 2 not sure (Q4 2).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits. Those two are Fortis's report of ITC's 800 MW phases (6-K of 7 May 2025) and ConEd's Etihad Park, "growing from 6 to 50 MW" (5 November 2026).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,816 reads.

## 23:23 UTC

- **C940-393, eye read 158 (table138, seed 94158; `runs/c940/eye158/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine, each listed.
    - NextEra's "which includes 15 GW of large load hubs by 2035" (18 May 2026) takes VA from elsewhere on the slide.
    - CenterPoint's 4 GW (28 July 2026) stands on its chart of cumulative energization (C940-337).
  - After the full read: 50 right, 8 Known limits, 2 not sure (Q4 2).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit. That one is PSE&G's slide of 5 August 2025 ("PSE&G large load inquires for new service connections rose to more than", its 9,400 megawatts set in another column), whose release gives the row (C940-291).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,756 reads.

## 23:22 UTC

- **C940-392, eye read 157 (table138, seed 94157; `runs/c940/eye157/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 56 of 60 as settled; all four differences mine.
    - CMS's "~110 MW b signed YTD" (28 April 2026) is right, as five reads found; I had taken it for the new-load chart's limit.
    - Black Hills's 3 GW (5 November 2025) takes WY from the slide: listed.
    - Oncor's slides of 6 August 2024 ("growing 15 GW 25 GW interconnection") and 3 March 2025 (its request chart) set labels apart from values: listed.
  - After the full read: 50 right, 8 Known limits, 2 not sure (Q4 1, Q5 1).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit, Fortis's report of ITC's 1,600 MW.
    - The NextEra and Dominion merger deck's footnote (18 May 2026, "Includes 8 GW at FPL less 1.9 GW from TYSP through 2032; Dominion Energy ESA of 10.4 GW as of March 31, 2026, less ~6 GW coincident demand") is arithmetic behind a slide figure. Its 10.4 GW is a row from the deck's own sentence.
    - Exelon's "large load customers (30+ GW)" (6 May 2026) is a threshold in a Delaware bill.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,696 reads.

## 23:21 UTC

- **C940-391, two probes on table138's own consistency: no change.**
  - `runs/c940/probe_ids/mw_written.py` (`mw_written138.out`) checks every row's `mw` against the figure and unit as written. A figure in words is counted, and a unit in GW is multiplied by 1,000.
    - The table has 988 rows: 19 name no figure and 969 have one, and no row differs.
    - The units are written eight ways: GW 315, gigawatts 112, GWs 62, gigawatt 9, MW 392, megawatts 57, MWs 19, megawatt 3. Seven figures are written in words.
    - A range keeps its upper figure, and `x_qualifier` says so ("range from 3 (the upper figure taken)", DTE's "3-4 GW"). There are 24 such rows.
  - These repeat checks already run: C940-331 and C940-349 checked every MW against its value (on table135, and again on table138), and C940-332 read the 24 ranged rows. This run finds the same.
  - Of the 751 settled rows, 132 had eye reads that disagree, and every one of the 132 is settled by hand with its basis written (`docs/state/c940/settled_verdicts.csv`). No split row is settled by a count of reads alone.

## 23:20 UTC

- **C940-390, eye read 156 (table138, seed 94156; `runs/c940/eye156/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine. They are Oncor's Batch Zero figures: "approximately 27 gigawatts of base load" (6 August 2026) and the 19 GW of the deck of 5 November 2026. Both fall under the listed limit of C940-316, which I had read right.
  - After the full read: 49 right, 7 Known limits, 4 not sure (Q4 3, Q5 1).
  - Dropped, read blind: 60 of 60 as settled, all right. CenterPoint's "~74GW" (24 July 2025) stays out, its label not in the slide's text (C940-135).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,636 reads.

## 23:15 UTC

- **C940-389, eye read 155 (table138, seed 94155; `runs/c940/eye155/`; dropped side summarised by the new `runs/c940/eye_dropped_summary.py`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 56 of 60 as settled; all four differences mine.
    - DTE's "an additional 3-4 GW of new load" (decks of 15 May and 28 September 2026) takes "discussions" from the bullet before it: the listed limit of C940-334, which I read right twice.
    - WEC's "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW" (4 December 2026) names a data-center company without "data center": listed.
    - CenterPoint's "Eligible as Base Load(2) ~10GWs" (28 July 2026) is right, as 14 eye reads found; I had called the chart a Known limit.
  - After the full read: 48 right, 7 Known limits, 5 not sure (Q4 3, Q6 2).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 listed Known limit. That one is Fortis's report of ITC's project, "transmission upgrades to support 800 MW of new load with a targeted in-service date of 2027" (6-K of 3 November 2026).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,576 reads.

## 23:14 UTC

- **C940-388, eye read 154 (table138, seed 94154; `runs/c940/eye154/`, drawn and printed by the new `runs/c940/eye_draw.sh`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; both differences mine.
    - Oncor's slide of 5 November 2026 ("Sources of New Non-Data Center Demand Non-data center requests Manufacturing 6 GW") is a labelled breakdown of requests, kept as not data centers. It is right, as six eye reads found. I had marked it a Known limit before reading the slide's text.
    - FirstEnergy's "in active contract negotiations with ~4 GW" (27 October 2026) takes "Pipeline" from the words before it: the listed limit of C940-280.
  - After the full read: 49 right, 8 Known limits, 3 not sure (Q4 3).
  - Dropped, read blind: 60 of 60 as settled; 58 right and 2 listed Known limits. Those two are Fortis's report of ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (6-K of 4 November 2025) and PG&E's deck of 24 April 2025 (C940-222).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,516 reads.

## 23:13 UTC

- **C940-387, eye read 153 (table138, seed 94153; `runs/c940/eye153/`; dropped side printed from table139), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. Alliant's "recently executed electric service agreement (ESA) for 900 megawatts for the QTS Madison site" (7 November 2025) names a place only by its city, the listed kind, so no state. After the full read: 46 right, 9 Known limits, 5 not sure (Q4 3, Q6 2).
  - Dropped, read blind: 60 of 60 as settled, all right. Fortis's report that the ACC "approved an Energy Supply Agreement for approximately 300 megawatts" (6-K of 12 February 2026) is TEP's agreement, a row from TEP's own filings, as in C940-382. Exelon's slide of 30 October 2026 ("ComEd ~9 GW ... MidAtlantic ~2 GW ~11 GW High Probability Load ComEd ~14 GW ... ~23 GW") gives each figure from chain 900's reader, and the printout now says so for each (mend 139).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,456 reads.

## 23:12 UTC

- **C940-386, the not-load scans run again on table138 (outputs `runs/c940/probe_ns/*138.out`): no change.**
  - Why: C940-385's Alliant 3 GW ("Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand") is the case these scans look for: a figure left out as "not load: X" whose own words say load and a stage. They last ran on tables of the morning (C940-251, C940-285, C940-286). Since then mends 132 to 139 have changed the reader and the builder.
  - `notload_after_scan.py` finds load and a stage before the figure, a not-load word after it, and no row of the document. It now finds 17, against 18 on its first run. The one gone is FirstEnergy's "WV Pipeline demand increased ~6x to ~6 GW" (27 October 2026), a row since mend 132 (C940-298). The 17 are the ones C940-285 read right.
  - `notload_before_bullet_scan.py` and `notload_before_footnote_scan.py` (a not-load word before the figure, across a bullet or a footnote mark): 0 each, as before. `notload_across_sep_scan.py`: 1, CMS's "storage deployment (IRP opportunity - 550 MW)" of 27 October 2022, storage, as C940-286 found. `notload_other_bullet.py` (the not-load word in another bullet than the figure's): the same output as on table123 (C940-251).

## 23:10 UTC

- **C940-385, eye read 152 (table138, seed 94152; `runs/c940/eye152/`; dropped side printed from table139), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 57 of 60 as settled; the 3 differences mine, each a listed kind I read right. CMS's pipeline chart of 28 July 2026 ("Advanced Final Stages 4 - 5 GW"), its values read by the words nearest them. Oncor's slide of 6 August 2024 ("growing 15 GW 25 GW interconnection"), whose text runs together. DTE's "an additional 3-4 GW of new load" (5 November 2026), which takes "discussions" from the ~2 GW bullet before it (C940-334). After the full read: 45 right, 10 Known limits, 5 not sure (Q4 5).
  - Dropped, read blind: 60 of 60 as settled, all right. Alliant's "Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand by 2030" (8-K of 7 November 2025) is left out as "not load: peak". The same exhibit's "contracted demand from data centers" gives the 3,000 MW row, under agreement, so the reason recorded is the reader's and the outcome is right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,396 reads.

## 23:08 UTC

- **C940-384, every PG&E earnings deck against chain 900's PG&E table (`runs/c940/probe_ids/pge_decks_all.py`, `pge_decks_all.out`): no change.**
  - Why: mend 139 showed that the builder leaves out the generic rows of a PG&E deck the table does not read. This asks whether any such deck holds stage figures that no row gives.
  - The fetch read 19 PG&E decks, 10 February 2022 to 22 October 2026. The kept text of the 11 up to 7 November 2024 has no "data center pipeline" slide. Their only figure near a load word is "Incremental Load 1,000 MW" of 25 July and 7 November 2024, a worked example.
  - 8 decks, 13 February 2025 to 22 October 2026, have the slide. The table reads 7 of them, each with its own column and the quarter before. The one it does not read is the deck of 24 April 2025, the listed Known limit (C940-222): its March 2025 column ("Total 8,700 ... 1.4 GW") is given by the July 2025 deck's earlier column.
  - The deck of 13 February 2025 also prints "Pipeline as of June 2024 ... 3.5 GW", an earlier total it compares with. Left out by the rule on earlier values; no other PG&E document in the fetch states a June 2024 pipeline: of the 91 PG&E documents kept, only this deck has "3.5 GW", "3.5 gigawatts" or "3,500 MW" with "pipeline", "data center" or "June 2024" in the 200 characters before it or the 80 after (searched by hand; the hits are the deck's two copies of the slide).

## 23:07 UTC

- **C940-383, eye read 151 (table138, seed 94151; `runs/c940/eye151/`; dropped side printed from table139), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled; the difference mine. FirstEnergy's Ohio slide, "42 large load studies >500MW in 2024 estimated at +30,000MW" (8 November 2024), takes "data centers" from the next bullet, a listed kind (C940-334). After the full read: 44 right, 9 Known limits, 7 not sure (Q4 5, Q5 1, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all right. Exelon's "DPL working with DE PSC & DPA to implement large load (25+ GW) tariff" (4 November 2025) is a tariff's threshold.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,336 reads.

## 23:06 UTC

- **C940-382, eye read 150 (table138, seed 94150; `runs/c940/eye150/`; dropped side printed from table139, with a window round each later figure since C940-381), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled; the 2 differences mine. The merger slide's 51 GW (18 May 2026) prints its values before its labels, and is listed (a slide naming no state). FirstEnergy's "Pipeline demand at 19 GW; in active contract negotiations with ~4 GW" (27 October 2026) is listed (C940-280). After the full read: 50 right, 6 Known limits, 4 not sure (Q4 3, Q6 1).
  - The merger deck's rows with no state, side by side: "Dominion VA includes 10.4 GW ..., 11.1 GW ... and 29.5 GW ..." is settled right with no state ("Dominion VA" a company serving VA and NC, C940-298). The 51 GW is a Known limit because the slide's text does not put its label beside it. These are two kinds, not two verdicts on one kind.
  - Dropped, read blind: 59 of 60 as settled; after the full read 58 right and 2 Known limits, Fortis's reports of ITC's 1,600 MW and 300 MW substation (Q7's default). The difference is mine: Fortis's report of TEP's agreement "requiring potential power demand of approximately 300 MW" (6-K of 1 August 2025) is settled right, because TEP's own filings give the row.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,276 reads.

## 23:05 UTC

- **C940-381, eye read 149 (table138, seed 94149; `runs/c940/eye149/`; dropped side printed from table139), both sides read blind (`close.out`), and landing row C940-80: no change.**
  - Kept, first pass: 58 of 60 as settled; the 2 differences mine, each a listed kind I read right. CenterPoint's chart of cumulative energization ("Batch Zero eligible submissions ... ~3 GWs", 28 July 2026; C940-337). CMS's new-load chart of 27 October 2026, whose 100 MW is read by the words nearest it (the entry on charts whose values have no label in the text). After the full read: 44 right, 13 Known limits, 3 not sure (Q4 2, Q6 1).
  - Dropped, read blind: 59 of 60 as settled; after the full read 59 right and 1 Known limit. The difference is mine: ConEd's slide of 5 November 2026 lists "Etihad Park Major League Soccer stadium and Metropolitan Park entertainment complex in Queens, growing from 6 to 50 MW", which the entry on ConEd's list of commercial customers holds. The printout's window, centred on the first figure, cut that line off, and the blind read took the sentence's 50 MW for the 20 MW's neighbour.
  - Landing row C940-80 requested at 77f100000 or later. It replaces C940-79 and covers C940-373 to C940-380, mend 139 included. Chain 925's and 940's 359 tests pass (`runs/c940/tests_c380.out`); the nine landing-file tests pass with the row, 137 passed and 2 skipped (`runs/c940/tests_landing_c380.out`). No file the branch changes holds an em dash, and none is under `site/`.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,216 reads.

## 23:00 UTC

- **C940-380, eye read 148 (table138, seed 94148; `runs/c940/eye148/`; dropped side printed from table139, mend 139), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 55 of 60 as settled; the 5 differences mine, each a ruling already made. Four I read right that are settled as listed kinds: WEC's "Adding 500 MW of new customer demand" beside Microsoft's name (C940-288); Oncor's "approximately 24 GW of large load has been classified as base load" (C940-316); Oncor's chart of requests (31 December 2024), its values in order; Oncor's slide of 2 April 2024, whose text runs together ("Facilities in queue range in size from 300 MW to 2.6 GW"). One I listed that is settled right: "Dominion VA includes ... 29.5 GW under Substation Engineering Letter of Authorization" has no state, and that is right because "Dominion VA" is a company name serving VA and NC (C940-298). After the full read: 43 right, 14 Known limits, 3 not sure (Q4 2, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all right. With mend 139 the printout gives every figure a reason, chain 900's included: Exelon's ComEd "~9 GW" (30 July 2026) and its 19 GW (12 February 2026) are figures chain 900's reader takes; PG&E's "Incremental Load 1,000 MW" (7 November 2024) is a figure of a deck chain 900's table does not read.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,156 reads.

## 22:58 UTC

- **C940-379, figures of the dropped sentences with no reason in `not_taken.csv` (`runs/c940/probe_ids/no_reason_figs.py`, `pge_decks_dropped.py`), and mend 139: no row changes.**
  - On table138, of 988 figures in the 580 sentences no generic row comes from, 53 had no line in `not_taken.csv` by their exact words (the probe's first run): 45 with a row of the same value in the same document, 8 with none, all in PG&E's decks. Matched without spaces or "+", 47 (`no_reason_figs138.out`): 39 and the same 8.
  - `runs/c925/build_table.py` left out a generic row with no line when the figure was chain 900's: an Exelon or FirstEnergy deck figure its reader takes, any figure of NorthWestern's releases, or a PG&E deck figure. For PG&E, the generic rows of a deck chain 900's table does not read were left out too (`pge_decks_dropped138.out`). That is 3 rows of 3 decks: "Incremental Load 1,000 MW" of 25 July and 7 November 2024, and the 1.4 GW of 24 April 2025. Each sentence was already settled: the two 1,000 MW right (a worked example), the April deck a Known limit (C940-222).
  - **Mend 139:** each such row is listed in `not_taken.csv` with its reason, once a document and figure. Built as table139 (`runs/c940/table139/`, not written internal): `large_load_utility_filings.csv` and `coverage.csv` the same as table138's but for the build time; `not_taken.csv` 1,741 lines against 1,686, the 55 new being 24 Exelon, 10 FirstEnergy, 15 NorthWestern and 6 PG&E. Test: `tests/test_session24115_c925_table.py` (`test_left_out_for_chain_900_is_listed`), which fails on the builder before the mend (`runs/c940/tests_mend139_before.out`) and passes after it (5 passed, `runs/c940/tests_mend139a.out`).
  - On table139, 17 still had no line by their exact words, each listed under another spelling: the "+" goes in its own column ("17+ GW" is listed as "17 GW"), and "2.6GW" as "2.6 GW". `runs/c940/eye_dropped_print.py` and the probe now also match the figure without spaces or "+". So matched, on table139 no figure is left with no reason (`no_reason_figs139.out`); eye read 147's printout had 4 "(no reason recorded)" and has none on table139 (`runs/c940/eye147/dropped_print139.txt`).
  - Further eye reads print their dropped side from table139, whose rows are table138's.

## 22:52 UTC

- **C940-378, eye read 147 (table138, seed 94147; `runs/c940/eye147/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 52 right, 3 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all 60 right. FirstEnergy's slide "Our WV data center demand (contracted + pipeline) increased to 4.3 GW" is dropped as a total of two stages while its release's "West Virginia demand up 137% to 4.3 GW" is a row, as C940-141 found; NiSource's "one-time option ... to halve the committed capacity under the Data Center Contract to 1,200 MW" (29 October 2025) is an option to reduce a contract, rightly left out.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,096 reads.

## 22:51 UTC

- **C940-377, the 47 settled not-sure rows by the open question each waits on (`runs/c940/probe_ids/not_sure_split.py`, `not_sure_split138.out`): no verdict change; the split written into this page's opening line.**
  - Q4 (NorthWestern's development agreements, read as under agreement): 42 rows, every not-sure row of NorthWestern. Q6 (AES's retail supply agreement whose load is not said): 4. Q5 (NextEra's 16.5 GW of federal hubs): 1. No not-sure row is of any other company or question.
  - 45 bases name their question. Two give only the count of reads that agree, and each is its company's question by its words: AES's "A 310 MW retail supply agreement to support data centers throughout Ohio" (10-Q of 1 August 2024; nine reads, Q6) and NorthWestern's "Study Load: 50 MW ramping to 200 MW ... Agreement Status: Development Agreement" (27 May 2026; five reads, Q4).

## 22:51 UTC

- **C940-376, eye read 146 (table138, seed 94146; `runs/c940/eye146/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: FirstEnergy's ~4 GW of 27 October 2026 ("Pipeline demand at 19 GW; in active contract negotiations with ~4 GW") is a listed limit (C940-280), as is the 19 GW drawn beside it. After the full read: 44 right, 10 Known limits, 6 not sure (Q4 5, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, 58 right and 2 Known limits, both Fortis's reports of sister companies (ITC's 800 MW phase; "a full build at the initial site for a total of 600 MW", the 6-K of 1 August 2025 the section's entry quotes).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 7,036 reads.

## 22:49 UTC

- **C940-375, eye read 145 (table138, seed 94145; `runs/c940/eye145/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 49 right, 5 Known limits, 6 not sure (Q4 5, Q6 1). WEC's "This site has the potential to add an incremental 2.2 GWs" (30 October 2026) is drawn twice: Wisconsin Electric's copy (WI, from the filer) right, WEC Energy Group's (no state) a Known limit, as C940-372 counted.
  - Dropped, read blind: 60 of 60 as settled, all 60 right (among them PNM's "three ESAs of 100 MW, 100 MW, and 50 MW" and "Two 150 MW ESAs", the resource plan's agreements beside "a 100 MW solar PPA" and its generation capacity, as C940-311 read them, and FirstEnergy's "increased 137%, or 2.5 GW, since 1Q26", a change).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,976 reads.

## 22:48 UTC

- **C940-374, eye read 144 (table138, seed 94144; `runs/c940/eye144/`), both sides read blind (`close.out`): no change; and CMS's new-load chart across its three decks.**
  - Kept, first pass: 60 of 60 as settled, no difference. After the full read: 46 right, 10 Known limits, 4 not sure (Q4 3, Q6 1). NextEra's copy of "Dominion VA includes 10.4 GW under Electric Service Agreements, 11.1 GW under Construction Letter of Authorization" reads another company's, its whose naming Virginia Electric, as decided (mend 49, C940-65; C940-255).
  - Dropped, read blind: 60 of 60 as settled, 58 right and 2 Known limits (Fortis's report of ITC's second site, "500 MW to 700 MW"; PG&E's deck of 24 April 2025). Entergy's "power island equipment by an additional 4.5 gigawatts" (29 October 2025) is equipment, rightly left out.
  - After C940-373: CMS's new-load chart gives 9 rows in its decks of 30 October 2025, 28 April 2026 and 27 October 2026. The year-to-date totals are right ("~110 MW signed YTD", "~195 MWb signed YTD"); Corning's "~100 MW signed in 2025", the "450 MW Online" and the 660 MW are the 6 Known-limit rows the section's entry names (C940-360); the first deck's "100 MW signed YTD" is the entry on two items of one value. Each row's settled verdict agrees with the entry that holds it.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,916 reads.

## 22:47 UTC

- **C940-373, eye read 143 (table138, seed 94143; `runs/c940/eye143/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: CMS's "~195 MWb signed YTD" (27 October 2026), in the new-load chart, has its own words beside it and has been a row, under agreement, since mend 109; it is right (six reads agree), not one of the chart's values with no label. After the full read: 48 right, 8 Known limits, 4 not sure (Q4 3, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, all 60 right.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,856 reads.

## 22:40 UTC

- **C940-372, each Known limits entry's claim about a named figure against table138 (`runs/c940/probe_ids/kl_entries.py`, `kl_entries138.out`; the section as read, `kl_section.txt`): every claim holds; no change.**
  - Not done before in this direction: C940-360 took each settled Known-limits row to the section; this takes the section's own claims to the table. 36 claims of 25 of the section's 41 entries name a company, a filing and a figure, and say what table138 does with it (a row or none, its stage, state, kind or company). Each was compared by hand with the rows printed.
  - All 36 hold. Among them: the mended entries read as mended (FirstEnergy's 6.4 GW of 28 July 2026 now has no state, mend 101; its "~6 GW" of 27 October 2026 is a row, WV, mend 131; Oncor's "Other 26 5 GW" is a row, asked, TX, mend 97; PPL's 2.3 GW is PPL Corp's, KY, mend 123), and the standing ones stand (ConEd's 47 MW the only row of its list; NiSource's 2,400 MW of 11 February 2026 and Cleco's 430 MW of 7 August 2026 no row; AES Indiana's 390 MW not stated in three 10-Qs; CenterPoint's chart of 27 October 2026 with 3, 8 and 11 GW not stated).
  - Black Hills's two rows of 600 MW of 4 February 2026 are the copy asked from "pipeline" the sentence before (WY) and the guidance slide's "Includes 600 MW of data center pipeline" (no state, C940-370); neither is the Colorado copy entries 11 and 30 say is no longer a row. Oncor's two rows of 4 GW of 5 November 2026 are the chart's "Utility + Government" and a sentence's crypto-mining requests, so entry 37's "only the first is a row" holds for the chart.
  - A second script (`kl_entries2.py`, `kl_entries2_138.out`) takes the entries the first left out that name a figure or a count (7, 8, 13, 17, 18, 19, 27, 31, 32, 34 and 36), and entry 39 was read by hand. All hold. Three needed a second look, each the script's own fault, not the entry's: entry 32's one row of PPL's release of 28 February 2025 is the sentence's 2,000 megawatts, not its 400 megawatts of battery storage; entry 31's 19 rows of Port Washington are 17 whose kept sentence names Vantage or Port Washington and 2 of "This site has the potential to add an incremental 2.2 GWs" (4 August and 30 October 2026), whose campus is named only in the text before (with the I-94 corridor's 6 and Cloverleaf's 4, WEC's 29 rows with no state, the same on table135 and table138); and CenterPoint's 18 rows with no state are entry 31's 12 and the 6 of 27 October 2026, the Batch Zero and cumulative-energization slides of entries 28 and 45 (C940-315). Entry 39's 5 rows reading "discussions" are the decks of 23 March, 30 April, 15 May, 28 September and 5 November 2026; the deck of 17 February 2026 words its bullet "Multiple other opportunities provide an additional 3-4 GW" and reads its own "opportunities".
  - Not taken: entries 4 and 5 are of dropped sentences, read in C940-360; entry 23 names rows of chain 900's Exelon reader, which this table does not reread; entries 26 and 33 state a rule with no figure of their own.

## 22:38 UTC

- **C940-371, eye read 142 (table138, seed 94142; `runs/c940/eye142/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The one difference is this pass's: ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026) is right; the listed limit on ConEd's list is the 50 MW and 166 MW left out, not the 47 MW kept (six reads agree). After the full read: 48 right, 8 Known limits, 4 not sure (Q4 3, Q5 1).
  - Dropped, read blind: 60 of 60 as settled, all 60 right (among them Exelon's "Excludes 1 GW of other large load projects", a row of chain 900's Exelon reader, and Fortis's report of TEP's 300 megawatts, which TEP's own filings give).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,796 reads.

## 22:37 UTC

- **C940-370, the blind first passes against the settled verdicts (`runs/c940/probe_ids/blind_vs_settled.py`, `.out`): no change.**
  - Read: the kept side's 30 blind first passes (eye107 to eye141), 1,771 reads of 683 settled rows. 1,688 read as settled: right 1,329 of 1,358, Known limits 248 of 298, not sure 111 of 115.
  - The 83 differences: a Known limit read right 41 times and not sure 9; a right row read not sure 15 times and a Known limit 14; a not-sure row read right 3 times and a Known limit 1. A blind pass misses a listed limit far more often than it finds a fault the settled verdicts lack.
  - 32 rows were read differently by a blind pass at least as often as it read them as settled (two or more reads). 8 are settled right. Seven were read again in full and hold (Exelon's "IL: Tract plans for 1GW Data Center" of 30 July 2026, Black Hills's "600 MW of data center pipeline", CenterPoint's "10 gigawatts of new industrial load", WEC's "400 MW of additional growth", FirstEnergy's "2024 Data Center Peak load 70MW+", Oncor's "Manufacturing 6 GW" in its LC&I queue of 5 November 2026, and Oncor's 14 MW, C940-369); the eighth is the merger slide's 132 GW, a ruling (C940-299). The rest are listed limits or rulings (Oncor's "Potential" 5 GW, read right by all three blind passes that drew it; AES's 310 MW, Q6, read right twice).
  - What it shows: a row's "N eye read(s) agree" counts each read after its full read, not its first pass, so it can stand beside blind passes that went the other way. The settled verdicts stand; the blind passes are this window's own misses.

## 22:36 UTC

- **C940-369, eye read 141 (table138, seed 94141; `runs/c940/eye141/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 52 of 60 as settled; all 8 differences this pass's, each a listed limit or a settled ruling. Six listed rows read right: Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (C940-318), two rows of ERCOT's Batch Zero classes (C940-316), Oncor's slides of 2 April 2024 whose text runs together, FirstEnergy's +17,500MW taking its kind from the next bullet, and the merger deck's 130 GW of template text (C940-175). Two rows read Known limits are right: "Dominion VA includes 10.4 GW under Electric Service Agreements" has no state because Dominion VA is a company name (VA and NC; C940-298), and Oncor's "Government: 4 requests totaling to 14MW" has its label beside its value, unlike the chart of 3 March 2025's other figures (five reads agree).
  - After the full read: 39 right, 17 Known limits, 4 not sure (Q4 4). Dropped, read blind: 60 of 60 as settled, 59 right and 1 Known limit (Fortis's report of ITC's 800 MW phase).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,736 reads.

## 22:34 UTC

- **C940-368, eye read 140 (table138, seed 94140; `runs/c940/eye140/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled, both differences this pass's. AES's "1.2 GW of new data center load at U.S. utilities" (10-Q of 1 August 2024) is the listed sub-bullet whose lead-in the extract did not keep (C940-315); Oncor's request chart of 3 March 2025 ("Government: 4 requests totaling"), whose labels stand apart from its values, is listed and five reads agree. After the full read: 42 right, 12 Known limits, 6 not sure (Q4 6).
  - Dropped, read blind: 60 of 60 as settled, 58 right and 2 Known limits (Fortis's report of ITC's 1,600 MW; PSE&G's slides of 5 August 2025).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,676 reads.

## 22:33 UTC

- **C940-367, eye read 139 (table138, seed 94139; `runs/c940/eye139/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; after the full read 51 right, 4 Known limits, 5 not sure (Q4 4, Q6 1). Dropped, read blind: 60 of 60 as settled, 59 right and 1 Known limit (PG&E's deck of 24 April 2025). The third eye read in a row with no difference on either side.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,616 reads.

## 22:32 UTC

- **C940-366, eye read 138 (table138, seed 94138; `runs/c940/eye138/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; after the full read 46 right, 7 Known limits, 7 not sure (Q4 6, Q6 1). Dropped, read blind: 60 of 60 as settled, all right. The second eye read in a row with no difference on either side.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,556 reads.

## 22:30 UTC

- **C940-365, every quotation of C940-309 to C940-364 looked for in the documents (`runs/c940/quote_check.py` from the section of 22:29 UTC to that of 20:32 UTC; `runs/c940/probe_ns/quote_check_c364.out`): 4 quotations corrected to their documents' words; no table change.**
  - C940-308 checked every quotation then on the page; the 56 items written since had not been checked. 205 quotations; 28 not found as written. 23 of these quote no document: field values and bases ("named in the text read before it", "Exelon Corp (Mid-Atlantic)"), headings of the method note and of the Known limits section, open questions, and this page's own words.
  - 5 looked loose; 4 were, each now written as the document gives it:
    - CMS's chart of 30 October 2025: "100 MW signed YTD", not "~100 MW signed" (C940-346's line).
    - CMS's chart of 28 April 2026, "~110 MW signed YTD" (C940-341's line), was not: its text's "b" is a footnote mark, which this page's quotations leave out (the note at its head). It was first changed to keep the mark, then put back.
    - Oncor's slide: "range in ... size from 300 MW to 2.6 GW", the gap holding another bullet's words ("Tyler Texas saw largest growth of"), as the Known limits section already wrote it.
    - ConEd's release of 5 November 2026: "Kennedy (JFK) International Airport construction and modernization, growing from 73 to 166 MW".
    - Oncor's slide of 5 November 2026: "Eligible Load Conditional Load 19 GW 14 GW Base Load"; "19 GW Base Load" does not stand together in it.
  - No figure, count or verdict changes: each is a figure's words, not the figure.
  - The method note, checked whole (`runs/c940/probe_ns/quote_check_method_c365.out`): 83 quotations, 8 not found as written. 5 are those C940-308's run of the note found (`quote_check_method.out`). The 3 new ones quote no document: two of the note's own headings ("How a figure becomes a row", "Utility, state, grid") and a field value, chain 900's measure "cumulative data center demand, contracted" (72 rows).

## 22:29 UTC

- **C940-364, eye read 137 (table138, seed 94137; `runs/c940/eye137/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 60 of 60 as settled; after the full read 46 right, 11 Known limits, 3 not sure (Q4 2, Q6 1). Dropped, read blind: 60 of 60 as settled, 57 right and 3 Known limits (Fortis's reports of ITC's 1,600 MW and 300 MW substation, with Q7's default; PG&E's deck of 24 April 2025). The first eye read with no difference on either side.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,496 reads.

## 22:28 UTC

- **C940-363, the 27 dropped sentences settled "mended" or "a row now", held on table138 (`runs/c940/probe_ids/mended_rows.py`, `mended_rows138.out`): all hold; no change.**
  - C940-321 checked on table135 that each mended sentence gives the very figure its read named as missed; `settle_dropped.py`, run on table138 since, asks only whether the sentence gives some row. This probe lists each sentence's rows on table138 against C940-321's list.
  - All 17 mended give their named figure: AES's 310 MW, Alliant's 2.1 GW and 370 MW, Ameren's 2.9, 5 and 6 GW (one sentence), Black Hills's "one gigawatt" and 600 MW, CMS's 200 MW and 230 MW, FirstEnergy's 3 GW, MDU's 350 MW, FPL's 12 GW, NiSource's 300 MW, PG&E's 10 GWs, Pinnacle West's 640 MW, PPL's 4 GW, PSE&G's 9,400 megawatts (the release's sentence; the slides' copy of that day is the listed Known limit) and WEC's 2.2 GWs. All 10 that are a row now give theirs: AES Ohio's 900 MW, Black Hills's 1.8 GW, CMS's 230 MW, Exelon's 18 GW and 6.5 GW, FirstEnergy's 14,365 MW and 11 GWs, PG&E's 40 MW, 4.6 GWs and 1.8 GWs. Mends 136 to 138 took none away.

## 22:27 UTC

- **C940-362, eye read 136 (table138, seed 94136; `runs/c940/eye136/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 58 of 60 as settled, both differences this pass's. CenterPoint's "Eligible as Base Load(2) ~10GWs" (28 July 2026) is read by its own label, asked, with TX, and twelve reads call it right; the pass took the chart's run of values before it ("~3 GWs ~9 GWs ~11GWs ~13GWs") for the row's. Oncor's 5 GW of 5 November 2026 is the listed slide whose text runs together (it takes the next label's "Potential"). After the full read: 45 right, 13 Known limits, 2 not sure (Q4 2).
  - Dropped, read blind: 60 of 60 as settled; 59 right and 1 Known limit, Fortis's report of TEP's 600 MW (Q7's default).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,436 reads.

## 22:22 UTC

- **C940-361, eye read 135 (table138, seed 94135; `runs/c940/eye135/`), both sides read blind (`close.out`): no change; C940-360 corrected.**
  - Kept, first pass: 60 of 60 as settled, the first blind read with no difference; after the full read 45 right, 9 Known limits, 6 not sure (Q4 5, Q6 1). The Known limits are CMS's new-load chart of 30 October 2025 (its 450 MW and 900 MW, as the entry names them since C940-360), CenterPoint's Houston deck and chart of cumulative energization, ERCOT's Batch Zero classes, WEC's Oracle footnote, FirstEnergy's +17,500MW and NextEra's 15 GW of large load hubs.
  - Dropped, read blind: 58 of 60 as settled, both differences this pass's: Fortis's reports of ITC's 1,600 MW at Big Cedar (4 November 2025 and 6 May 2026), which the blind read took as Alliant's to give; the list holds them with Q7's default (C940-194, C940-215). After the full read: 58 right, 2 Known limits.
  - The same entry shows C940-360's new line was wrong: it named Fortis's reports of TEP alone, while 6 of the 9 sentences are ITC's. Corrected there.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,376 reads.

## 22:20 UTC

- **C940-360, each settled Known-limits row of table138 against this review's Known limits section (`runs/c940/probe_ids/kl_settled.py`, `kl_settled138.out`): one entry widened to name the rows it holds; no verdict and no table change.**
  - Not done before in this form: C940-206 took the cases eye reads called Known limits (table116) to the section; this takes the 128 rows settled so on table138, each by its figure (value and unit as written, commas dropped) and its company.
  - 91 rows have their figure in the section. The other 37 have their company named there, and each is a kind the section describes in words: CenterPoint's figures of Houston and ERCOT's Batch Zero classes (CenterPoint's and Oncor's), NorthWestern's slides of announced customers with no state, WEC Energy Group's copies of Port Washington, the I-94 corridor and Cloverleaf with no state, the merger deck's 130+ GW (NextEra's named to FPL; Dominion's reading VA), and CMS's charts.
  - CMS's were the one gap. The entry "A chart's values with no label in the text" names one example, CMS's "(In Plan) 900 MW" of 30 October 2025, while 12 more CMS rows settled under it come from the same two charts in other decks: the pipeline chart's 5 GW and 2 GW (6 rows) and the new-load chart's 450 MW, 660 MW and 100 MW (6 rows). The entry now names both charts, their words and their decks. CMS's other two Known limits have entries of their own (the two "100 MW signed YTD"; the 200 MW of 2022, C940-326).
  - The 12 dropped sentences settled as Known limits (`docs/state/c940/settled_dropped.csv`), checked by hand against the section: four kinds, each an entry there. Fortis's reports of its sister companies TEP (3 sentences) and ITC (6: the Big Cedar 800 MW phases, 1,600 MW and 300 MW substation), with Q7's default (this line first said TEP's alone; corrected in C940-361), ConEd's list of customers' growth (Etihad Park's 6 to 50 MW), PG&E's deck of 24 April 2025, and PSE&G's slides of 5 August 2025 (the 9,400 MW).

## 22:18 UTC

- **C940-359, the word-matched probe of C940-317 kept as a script and run on table138 (`runs/c940/probe_ids/verdict_likes.py`, `verdict_likes138.out`): no change.**
  - A repeat by design, not a new probe: C940-317 ran it inline, so nothing could run it again. The script groups settled rows by company, value as written, and 60 characters each side of the figure in the sentence (read from `runs/c925/extract`, digits masked), and prints each group whose settled verdicts differ with the fields a verdict judges. The first version looked for the figure in `x_text`, which holds the kind of text ("prose"), not the sentence, and grouped nothing; it now reads the sentence by `x_sentence_sha1`, as `eye_print.py` does.
  - On table138: 751 settled rows grouped, every figure found in its sentence (0 not found); 111 groups of several rows; 9 with differing verdicts, the same 9 as C940-317. Each differs by a field: the Known limits have no state (NorthWestern's slides of announced customers of 5 June and 3 September 2025, WEC Energy Group's Port Washington copies), the rows that are right read MT or WI, and NorthWestern's Sabey 50 and 250 MW also differ in stage (Q4).

## 22:16 UTC

- **C940-358, eye read 134 (table138, seed 94134; `runs/c940/eye134/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 52 of 60 as settled, the lowest of the four reads with both sides blind (eye reads 131 to 134 gave 59, 59, 59 and 52; eye reads 110 and 117, whose dropped side was not blind, gave 49 and 31 against today's settled verdicts); every difference was this pass's. Five are listed Known limits the pass did not recall: AES Indiana's 390 MW (C940-317), WEC's Microsoft 500 MW, Oncor's 24 GW of Batch Zero (C940-316), CenterPoint's 12 GW of Houston with no state (C940-315), and FPL's 8 GW on a slide naming no state. One more is a Known limit five reads agree on (WEC's 2.2 GW with no state). Two the pass marked down are right by seven and four reads: Oncor's "already energized" 10 GW is in service, and NorthWestern's Atlas Power slide of 9 December 2025 reads asked by its Letter of Intent, so Q4 does not reach it. After the full read: 44 right, 11 Known limits, 5 not sure (Q4 4, Q6 1).
  - Dropped, read blind: 58 of 60 as settled, both differences this pass's: Fortis's report of TEP's agreement is right, TEP's own filings giving the row; PSE&G's 9,400 MW of 5 August 2025 is a listed Known limit (C940-291). After the full read: 59 right, 1 Known limit.
  - What it shows: a blind pass misses listed limits it has not read lately; the settled verdicts, not the pass, carry them, and `close_eye.py` refuses a close until each difference is named.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,316 reads.

## 22:14 UTC

- **C940-357, eye read 133 (table138, seed 94133; `runs/c940/eye133/`), both sides read blind (`close.out`): no change.**
  - Kept, first pass: 59 of 60 as settled. The difference was this pass's: CMS's "~100 MWb signed in 2025" on the new-load chart of 27 October 2026, whose values with no label in the text are read by the words nearest them (listed). After the full read: 43 right, 13 Known limits, 4 not sure (Q4 4).
  - Dropped, read blind: 59 of 60 as settled. The difference was this pass's: ConEd's list of commercial customers of 5 November 2026, whose Etihad Park "6 to 50 MW" is left out for no load word, a listed kind the blind read called right. After the full read: 59 right, 1 Known limit. (This line first said 60 of 60, written before `close.out` was read; `close_eye.py` now takes a dropped difference as `DN=NOTE` and stops on one it is not given.) One worth naming: AES's 10-K/A table "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW | 107% |", a target and a result of agreements signed, not load.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,256 reads.

## 22:13 UTC

- **C940-356, eye read 132 (table138, seed 94132; `runs/c940/eye132/`), both sides read blind, closed by `runs/c940/close_eye.py` (which prints the counts quoted here): no change.**
  - Kept, first pass: 59 of 60 as settled. The difference was this pass's: FirstEnergy's 14,365 MW of 30 July 2025, a figure after a legend of two stage labels, not stated (listed since C940-297). After the full read: 45 right, 9 Known limits, 6 not sure (Q4 5, Q6 1).
  - Dropped, read blind: 60 of 60 as settled, 59 right and 1 Known limit (Central Hudson's report in Fortis's 6-K of "up to 1,600 MW of new data center load at the Big Cedar Industrial Center", Q7's default). Two were checked against the table before writing: PPL's "If all 13 GW come online" (17 July 2025) is left out beside the same filing's 13 GW row; PG&E's "2025 MWs" is a year.
  - `close_eye.py` was written after two counts typed by hand this hour were wrong (C940-347's draft, C940-355's first wording); each was corrected before its commit.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,196 reads.

## 22:12 UTC

- **C940-355, eye read 131 (table138, seed 94131; `runs/c940/eye131/`), both sides read blind: no change.**
  - Kept, first pass: 59 of 60 as settled. The difference was this pass's: CMS's "New & Expanding Load YTD 2022 ~200 MW" (27 October 2022), which reads not data centers from the next entry's label on a slide whose text runs together (listed, C940-326). After the full read: 48 right, 7 Known limits, 5 not sure (Q4).
  - Dropped, read blind in the print before the settled verdicts were opened (`dropped_60_blind.csv`): 60 of 60 as settled, all right. The nearest calls were AES's totals that join renewables contracts and data-center load ("6.8 GW of new contracts, including renewables PPAs, data center load growth ...", "2.2 GW of long-term contracts for renewables or new data center load growth"), left out as not load of one kind, and TXNM's "three ESAs of 100 MW, 100 MW, and 50 MW" beside a solar PPA, energy storage agreements.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,136 reads.

## 22:11 UTC

- **C940-354, the blank `entity_ids` against the company directory (table138; `runs/c940/probe_ids/entity_link.py`, `.out`; the directory of 26 November 2026 in the main checkout): no change.**
  - `entity_ids` is blank on all 988 rows; the data standard makes it optional (`entities.entity_id` values, separated by ";").
  - The 76 company names, taken without a deck column's state or region, are 70. By the directory's own normalized names and aliases, 29 of them name exactly one company id and 41 none; no name names several. The 29 cover 262 rows (Oncor, PG&E's utility, Union Electric, DTE Electric, Wisconsin Electric, ComEd and 23 more); the 41 cover 726, most of them the parents' own names (FirstEnergy Corp 175 rows, NorthWestern Energy Group Inc 94, WEC Energy Group Inc 93, DTE Energy Co 68).
  - The parents are in the directory under other names, often more than one: "WEC Energy Group" (`company:eia-64517`) and "WEC Energy" (`company:wec-energy`); "FirstEnergy" (`company:firstenergy`) beside FirstEnergy Generation Corp, FirstEnergy Pennsylvania Electric Co and FirstEnergy Nuclear Operating Co., among others; "DTE Energy" beside DTE Energy Services. Which id is a parent's is the directory's question, not this table's, so the column stays blank and these counts are recorded.

## 22:09 UTC

- **C940-353, eye read 130 (table138, seed 94130; `runs/c940/eye130/`), and what five blind first passes on table138 show: no change.**
  - Eye read 130, first pass: 59 of 60 as settled. The one difference was this pass's: Oncor's request chart of 3 March 2025 (4 GW), whose labels and values stand apart, a listed kind. Kept rows after the full read: 44 right, 9 Known limits, 7 not sure (Q4). Dropped sentences: 59 right, 1 Known limit (ConEd's list of commercial customers), all settled before.
  - Eye reads 126 to 130, each first pass written before the settled verdicts were opened: 288 of 300 rows as settled (58, 59, 54, 58, 59). All 12 differences were the first pass's own: 8 listed kinds it did not recognise, 3 rows it called Known limits that are right by the method's rules (Black Hills's 600 MW, the merger slide's 132 GW, Oncor's 17 GW of studied load), and 1 row that rests on a question (AES's 310 MW, Q6). None found a fault in a settled verdict. None of the 300 dropped sentences drawn was new; each agrees with its settled verdict in its print (`dropped_print.txt`). For eye reads 127 to 130 those prints were read only after this item was first written, which already said so; they were then read, and the statement holds.
  - So a single blind read errs on about one row in 25 here, mostly by missing an entry of a long Known limits list; the settled verdicts rest on two reads or more, and differences settled by hand.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,076 reads.

## 22:07 UTC

- **C940-352, measure words read on their own (table138; `runs/c940/probe_ids/measure_thin.py`, `.out`), and a Columns section for the method note: no row changes.**
  - Of the 969 rows with a figure, 98 have two measure words or fewer; 20 of them hold no word of load, demand, a pipeline, an agreement or the like. All 20 are settled (14 right, 4 Known limits, 2 not sure: AES's 310 MW, Q6), and each is what the rule gives: the words after the figure when they begin with "of", else up to eight words before it in its own part of the sentence, else up to eight after. Some are thin because a slide's label is short ("Manufacturing", "Oil Gas", "Other") or the figure follows a sign or a connective (AEP's "from 13 GW to 36 GW": "to"; FirstEnergy's "+3,000MW, with +1,200MW": "with"; AES's "A 310 MW retail supply agreement": "A").
  - The method note named no column but `mw`, `status` and a few `x_` columns, and the rule above for `x_measure_words`, which Part D's sheet reads, was written nowhere but the reader's code. The note now has a "Columns" section (before "A parent that names none"): each column, what fills it and how often on table138, every count taken from the table and every rule from the reader's or the builder's code (event ids, the filing date, the period by form, the cell-or-number test for `x_text`, the found-again test by reader).

## 22:04 UTC

- **C940-351, rows of one sentence and value that read differently (table138; `runs/c940/probe_ids/like_rows.py`, `.out`), and which of this hour's reads repeat earlier ones: no change; one wording corrected.**
  - This read, the service years of C940-350 and the MW check of C940-349 repeat C940-329, C940-330 and C940-331, run on table135. On table138 they find the same: 13 groups of 95 differ in some field (C940-329: 13 of 99); the one service year before its filing; every MW its value. C940-349's leading "+" is new: C940-331's qualifier read did not take a sign before the figure.
  - The 13 groups: 9 differ in the company only, 8 of them WEC's and 1 the merger deck Dominion and NextEra both filed (18 May 2026); MDU's two 50 MW of one sentence and Oncor's "Oil + Gas" and "Other" 4 GW are two figures each; Ameren's 3.4 GW and Otter Tail's 100 MW differ by the text before them, as C940-329 gives.
  - A correction to C940-329: WEC's pairs are not one joint filing. WEC Energy Group and Wisconsin Electric each filed its own 10-K or 10-Q on the same day under its own accession (on 20 February 2026, 0000783325-26-000018 and 0000107815-26-000003; likewise on 7 May, 4 August and 30 October), and each gives the figure, so each is a row of its own company.

## 22:02 UTC

- **C940-350, eye read 129 (table138, seed 94129; `runs/c940/eye129/`) and service years against their words (`runs/c940/probe_ids/service_year_check.py`, `.out`): no change.**
  - Eye read 129, first pass: 58 of 60 as settled. Both differences were this pass's: Oncor's slide of 6 August 2024 ("15 GW 25 GW interconnection and premise count"), whose text runs together, a listed kind; and AES's 310 MW retail supply agreement for data centers in Ohio (1 August 2024), which rests on Q6. Kept rows after the full read: 39 right, 12 Known limits, 9 not sure (Q4 eight, Q6 one). Dropped sentences: 59 right, 1 Known limit (Fortis's report, Q7's default), all settled before.
  - Service years: 333 rows carry service-date words (the generic reader 195, chain 900's FirstEnergy reader 122, its NorthWestern reader 16). Every year stands in its words, and no row has a year without words. One year is earlier than its filing: Oncor's 2.6 GW on the slide of 2 April 2024 ("Facilities in queue range in", then another bullet, then "size from 300 MW to 2.6 GW") takes "in 2023" from a neighbouring bullet ("residential additions in 2023"); the row is already a Known limit (slides whose text runs together, Oncor's of 2 April and 6 August 2024).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 6,016 reads.

## 22:01 UTC

- **C940-349, figures and qualifiers against the sentence (table138; `runs/c940/probe_ids/qualifier_check.py`, `.out`): no row changes; one sentence added to the method note.**
  - Every row's MW against its value and unit as written: all 969 figures agree (GW times 1,000; "two gigawatts" and the like as words).
  - The generic reader's 751 rows, each value found in its sentence: 298 carry a qualifier, and each stands by the value (a range's low figure before it); 453 carry none. Of those, 436 have no qualifier word or sign before the value, 9 have one before only one of the places the value stands, and 8 have one before every place: all 8 are FirstEnergy's deck of 8 November 2024, whose "+" stands before the figure ("estimated at +17,500MW", "+8,800MW", "+2,700MW", "+30,000MW"; "of +4,000MW, with +1,100MW under agreement", and the like for +3,000MW and +1,200MW).
  - A "+" after a figure is read as "more than" and kept ("6.5+ GW", "17+ GW", "130+ GW": 9 rows). One before it is the slide's sign of added load, not a bound; the reader keeps no qualifier for it, which this read finds right, but the method note did not say so. It now does, under "The figure".
  - Chain 900's readers' 218 rows come from text outside the extract and are not read here (their rows were each read by eye at least once, C940-312, C940-313).

## 22:00 UTC

- **C940-348, eye read 128 (table138, seed 94128; `runs/c940/eye128/`): 54 of 60 as settled on the first pass; all six differences this pass's; no change.**
  - Four were listed kinds the first pass missed: FirstEnergy's "+17,500MW" of 8 November 2024, whose kind comes from the next bullet; Black Hills's 2022 option to expand to 75 MW (C940-318); WEC's I-94 corridor 2.6 GW in the decks of 6 February and 2 March 2026 (C940-323).
  - Two the first pass called Known limits are right as settled: the merger slide's 132 GW of 18 May 2026, read as another body's since mend 116, whose template text the Known limits list does not hold; and Oncor's 17 GW of 6 August 2026, which reads in study from "studied", while the Batch Zero entry is of base and studied load read as asked.
  - Kept rows after the full read: 44 right, 14 Known limits, 2 not sure (Q4). Dropped sentences: all 60 right, settled before.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 5,956 reads.

## 21:59 UTC

- **C940-347, eye read 127 (table138, seed 94127; `runs/c940/eye127/`): 59 of 60 as settled on the first pass; no change.**
  - The one difference was this pass's: Black Hills's "Our current financial plan includes 600 MW by 2030" (5 August 2026) takes its stage, asked, from "pipeline" in the sentence before, which the reader is meant to do (Known limits: "A figure with no stage of its own can take one from the sentence before, and its row says so"); the first pass marked it a Known limit, and it is right.
  - Kept rows after the full read: 47 right, 8 Known limits, 5 not sure (Q4 four, Q6 one). Dropped sentences: 58 right, 2 Known limits (Fortis's reports, Q7's default), all settled before.
  - The review's opening summary now gives table138's write time (21:44 UTC) and the 166 figures read beside rows; its counts were checked against table138 again and are unchanged.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 5,896 reads.

## 21:57 UTC

- **C940-346, eye read 126 (table138, seed 94126; `runs/c940/eye126/`), stage words against status, and checks for the landing: no change.**
  - First pass (`kept_60_firstpass.csv`): 58 of 60 as settled. Both others were the reader's of this pass, listed kinds it missed: CenterPoint's "we will deliver 10 gigawatts of new load by the end of 2029" (19 February 2026) names only Houston in the text read before it, so no state (C940-229, C940-315); CMS's "100 MW signed YTD" (30 October 2025) is one of the chart's two like items joined into one row. Kept rows after the full read: 44 right, 14 Known limits, 2 not sure (Q4, Q5). Dropped sentences: 57 right and 3 Known limits (Fortis's reports, Q7's default), all settled before.
  - Each stage word against the statuses its rows read (`runs/c940/probe_ids/stage_status.py`): 119 stage words, none reading two statuses.
  - For the landing rows: the nine tests that read `docs/state/landing_request_window1.md` (sessions 12210 to 15008) pass on the branch, 137 passed and 2 skipped (`runs/c940/tests_landing_c346.out`); no other test or site script names a file the branch changes, apart from the chain's own tests; none of the 3,001 files the branch changes against origin/main holds an em dash. Nothing else was building, so the whole suite was not needed for these checks and was not run.
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 5,836 reads.

## 21:52 UTC

- **C940-345, eye read 125 (table138, seed 94125; `runs/c940/eye125/`), first pass blind, and C940-167's scan again: no change.**
  - First pass (`kept_60_firstpass.csv`): 59 of 60 as settled. The other was the reader's of this pass: Oncor's 5 GW of 5 November 2026 ("Diversified Energy Demand Across Texas"), written right, takes "Potential" from the next label, settled by hand as the listed kind of slides whose text runs together.
  - Kept rows after the full read: 47 right, 11 Known limits, 2 not sure (Q4, Q6). Dropped sentences: 59 right and 1 Known limit (Fortis's report of TEP's figures, Q7's default), all settled before.
  - C940-167's scan of the saved text for sentences with a load figure that the extract left out for want of a key word (`runs/c940/unkeyed_sentences.py`), run again after mend 125 widened the key words: the same 51 sentences (`runs/c940/probe_ns/unkeyed_sentences138.out`).
  - Settled, unchanged: 751 rows; dropped, 607 sentences in 5,776 reads.

## 21:50 UTC

- **C940-344, eye read 124 (table138, seed 94124; `runs/c940/eye124/`), first pass blind: no change.**
  - First pass (`kept_60_firstpass.csv`): 56 of 60 as settled; the 4 others were the reader's of this pass, each read again in full. CenterPoint's "Eligible as Base Load(2) ~10GWs" (28 July 2026), written a Known limit, reads asked as base-load submissions are (the listed limit is the studied load's ~4 GWs read asked; ten reads had it right). DTE's 4 GW of "an additional 3-4 GW" (17 February 2026), written a Known limit, reads its own "opportunities" (settled by hand, C940-316). NorthWestern's Atlas Power 75 MW (9 December 2025), written not sure, reads asked by its letter of intent; Q4 is the development agreements read under agreement. Alliant's 900 MW electric service agreement (7 November 2025), written right, has no state, from "QTS Madison site", a listed kind the pass missed.
  - Kept rows after the full read: 41 right, 14 Known limits, 5 not sure (Q4, Q5). Dropped sentences: 58 right and 2 Known limits (PG&E's deck of 24 April 2025; Fortis's report of a sister company), all settled before.
  - Settled, unchanged: 751 rows (576 right, 128 Known limits, 47 not sure); dropped, 607 sentences in 5,716 reads.

## 21:49 UTC

- **C940-343, the parts' sheets built again from table138: no figure changes.** Part B's notes, Part D's first figures and growth by quarter, Part E's commission facts and Part F's check sheet were built from table138 into `runs/c940/preview138/` by their own scripts (`runs/c940/partb/notes.py`, `partd/first_and_growth.py`, `parte/commission_facts.py`, `partf/check_sheet.py`) and compared with the copies in `docs/state/c940/`, last built from table135: every data line is the same, and so is the coverage sheet against table138's. Mends 136 to 138 change a qualifier, 33 grid bases and one measure; of these only the measure words are read by a sheet (Part D's first figures), and Oncor's 21 GW of November 2026 is not a first figure. The three sheets whose header names the table (Part D's two, Part F's) now carry table138's header.

## 21:47 UTC

- **C940-342, the settled verdicts against each other on table138: no change.**
  - The 47 rows settled not sure each rest on an open question, by the notes of the reads that called them so: Q4 (NorthWestern's development agreements) 42, Q6 (AES's 310 MW) 4, Q5 (NextEra's 16.5 GW) 1. None is not sure for a reason no question holds.
  - Rows of one sentence and figure (`runs/c940/probe_ids/same_text_verdicts.py`): 95 groups of two rows or more; in one the settled verdicts differ, Wisconsin's "potential to add an incremental 2.2 GWs" at Port Washington (8 rows). Six read WI and are right; WEC Energy Group's copies in the 10-Qs of 4 August and 30 October 2026 read no state and are Known limits. The difference is in the filings: the 10-K of 20 February and the 10-Q of 7 May name "southern Wisconsin" (or "southeastern") in the sentences before it; the two later 10-Qs name only Port Washington there, the listed kind of a place named only by its city. Wisconsin Electric's copies take WI as the filer in all four.

## 21:47 UTC

- **C940-341, eye read 123 (table138, seed 94123; `runs/c940/eye123/`), first pass blind: no change.**
  - First pass (`kept_60_firstpass.csv`): 58 of 60 as settled. Both others were the reader's of this pass: Oncor's 24 GW in the Permian (6 August 2024), written right, reads data centers from "Hyperscalers" beside it, a listed kind the pass missed (Known limit, as three reads had it); CMS's "~110 MW signed YTD" (28 April 2026), written a Known limit as a chart value, has its own words after it (right, as three reads had it).
  - Kept rows after the full read: 44 right, 12 Known limits, 4 not sure (Q4, Q6). Dropped sentences: 60 of 60 right, all settled before.
  - Settled, unchanged: 751 rows (576 right, 128 Known limits, 47 not sure); dropped, 607 sentences.

## 21:45 UTC

- **C940-340, identifiers against each other on table137 (`runs/c940/probe_ids/ids_check.py`), and mend 138.**
  - Every row's accession is the one in its address, and every event date's year is its accession's. 86 rows' addresses sit under another CIK than the parent's, each a company that files apart from its parent: Oncor under Sempra (71), Wisconsin Electric under WEC Energy Group (12), AES Indiana under AES (3).
  - One row has no parent CIK: Central Hudson's "none named" row, as `runs/c925/parents.csv` records (the CIK first written there was Duke Energy Progress's and was removed). The 16 rows with no period are NorthWestern's release sentences (C940-335's check). The one row not found again is chain 900's PG&E slide value it explains ("taken because Total less the other ...").
  - One row had no measure words: Oncor's 21 GW of studied load (5 November 2026), a value between two values in "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized ...", taken by mend 104 with no words of its own. **Mend 138** (`runs/c925/large_load_rows.py`): such a value takes the chart's label in its place as its measure, "(the chart's label in its place) Studied Load". Over the whole extract it changes that one field; two tests in `tests/test_session26020_c940_mend13.py` (fails without the mend). table138 written to the main checkout's `warehouse/output/analysis_internal/` (sha256 0b308ffa...): 988 rows, 751 found again, the validator passed, one field changed from table137. Chain tests 358 passed (`runs/c940/tests_c340.out`), tree tests 40 passed, 6 skipped.

## 21:40 UTC

- **C940-339, eye read 122 (table137, seed 94122; `runs/c940/eye122/`, `sample_partial.py --exclude runs/c940/eye120,runs/c940/eye121`): the last 46 figures left out beside rows. All 166 are now read.**
  - 45 rightly left out: earlier values (MDU's "from 225 MW to 350 MW"), resources (PPL's "400 megawatts of battery energy storage", Black Hills's "99 MW Lange II generation project"), what generation can serve (PPL's "generation additions ... capable of supporting about 2.4 GW of this demand"), peaks, thresholds, and the filing's own totals (FirstEnergy's "Total Demand 24.8 GW" and "Total Demand 27 GW"; Oncor's 226 GW, itself a row of the sentence). Oncor's "range in ... size from 300 MW to 2.6 GW" leaves out the lower end, a facility's size.
  - 1 Known limit, listed: ConEd's "Kennedy (JFK) International Airport construction and modernization, growing from 73 to 166 MW" (5 November 2026), left out for no load word.
  - All three draws (C940-337 to C940-339): of the 166 figures left out of sentences that give a row on table137, 159 are rightly left out and 7 are of kinds the list holds: NextEra's copy of the merger slide (51, 21 and 132 GW, rows in Dominion's copy), CenterPoint's chart of cumulative energization (its 2027 ~3 GWs, 9 GW and 11 GW) and ConEd's 166 MW. None is a fault without its entry, so no mend.

## 21:39 UTC

- **C940-338, eye read 121 (table137, seed 94121; `runs/c940/eye121/`, `sample_partial.py --exclude runs/c940/eye120`): 60 more of the figures left out beside rows, of the 106 not drawn; and a correction to C940-337.**
  - 57 rightly left out. Thresholds (Southern's "each contract individually representing a maximum ... load greater than 100 MWs", FirstEnergy's studies "greater than 500 MWs"), peaks, earlier values and changes ("an increase of 1 GW from the prior quarter"), resources (NIPSCO's "up to 3,000 MW of dispatchable generation"), totals of two stages (FirstEnergy's "Total contracted and pipeline demand of 1.8 GW"), and parts of a chart's total (CenterPoint's ~3.5 and ~4.5 GWs of 23 April 2026). Four are a figure the same document gives as a row: Oncor's "457 LC&I requests totaling to 137 GW" (3 March 2025; left out here as a peak, from "Oncor's current peak demand" after it, while the deck's 137 GWs is a row), Oncor's "The referenced 44 GW" (6 August 2026), DTE's second ~1.4 GW (two decks) and Oncor's 273 GW.
  - 3 Known limits, each listed: CenterPoint's chart of cumulative energization, 9 GW and 11 GW (28 July 2026), and NextEra's copy of the merger slide, its combined 132 GW (C940-337).
  - Correction: eye read 120's P22, that chart's 2027 ~3 GWs, was written right; it is the same listed kind as the 9 and 11 GW, so a Known limit. Eye read 120 is 57 right and 3 Known limits; with this draw, 114 of 120 right and 6 Known limits, 46 of the 166 not drawn.

## 21:38 UTC

- **C940-337, eye read 120 (table137, seed 94120; `runs/c940/eye120/`, `runs/c940/sample_partial.py`): the figures left out of sentences that give a row.** The eye reads so far drew kept rows and sentences giving no row; a figure dropped from a sentence that also gives a row was read only beside that row. The new script runs the reader on each of the 387 sentences that give the generic reader's rows (table137) and lists every figure it leaves out: 166, the largest reasons an earlier value the filing compares with (28), no load word beside the figure (21), a threshold (15) and a peak (12). It drew 60 (`partial_60_sample.csv`, `partial_print.txt`, verdicts in `partial_60.csv`).
  - 58 rightly left out (57: P22 is corrected in C940-338): generation, storage, demand response and renewables beside DTE's, CMS's and Exelon's load (DTE's "up to 1,600 MW of renewable generation, 480 MW of energy storage and 350 MW of demand response", 12 of the 60 as drawn); earlier values ("up from 28 GW in October"); thresholds ("large load studies >500MW"); peaks; totals and changes. Three are the same figure as another row of the same document: NextEra's footnote "Dominion Energy ESA of 10.4 GW ... Includes 8 GW at FPL" (both rows of the deck) and Oncor's "The approximately 44 gigawatts also include ..." (the sentence before gives the 44 GW). CenterPoint's ~5 GWs of 23 April 2026 is a part of the 7.5 GW its chart totals. NextEra's copy of the merger chart's 60 GW is NextEra Energy Resources', not load by its rule, as in Dominion's copy.
  - 2 Known limits: NextEra's copy of the merger slide (18 May 2026) prints its values before its labels ("60 GW 51 GW 21 GW 132 GW NextEra Energy Resources Dominion VA FPL Large Load Pipeline"), so Dominion VA's 51 GW and FPL's 21 GW give no row there (and its 132 GW is left out as NextEra Energy Resources'); Dominion's copy of the same slide gives all three. The list's entry on charts whose labels follow their values now says so. No mend: the figures are rows of Dominion's filing, and reading this one slide by position would be a rule for one sentence.
  - The draw also corrects the list's entry on CenterPoint's chart of cumulative energization (28 July 2026): on table137 the chart's own ~3 GWs (2027) is left out with its 9 and 11 GW, and the slide's 3 GW row is its "Incremental Demand(4) ~3 GWs" (taking the second copy out of the sentence leaves no 3 GW row; taking the first out leaves the row). The entry said the chart kept 3 GW.

## 21:33 UTC

- **C940-336, eye read 119 (table137, seed 94119; `runs/c940/eye119/`), first pass blind, and the rows marked another's: no change.**
  - First pass (`kept_60_firstpass.csv`): 59 of 60 as settled. The other was the reader's: CMS's "450 MW Online" (28 April 2026), called not sure, is on the new-load chart whose values the Known limits list holds as read by the words nearest them.
  - Kept rows after the full read: 52 right, 7 Known limits, 1 not sure (Q4). Dropped sentences: 59 right and 1 Known limit (Fortis's report of TEP's 600 MW, Q7's default). One sentence had never been drawn: Oncor's "ERCOT endorsed a series of high-voltage transmission projects ... supporting approximately 16 GW of new electric demand" (6 August 2026), dropped as what transmission can carry; right, as every read of that rule has said (Oncor's ~14 GW and ~4 GW, Exelon's substations).
  - Rows whose `x_whose` is another's (table137): 9, all of the merger deck of 18 May 2026 (8) and Oncor's "ERCOT forecasts" (1), each settled (6 right, 3 Known limits).
  - Settled: 751 rows unchanged (576 right, 128 Known limits, 47 not sure); dropped, 607 sentences: 568 right, 12 Known limits, 17 mended, 10 a row now.
  - With that sentence every one of the extract's 967 sentences has been read by eye: 387 give the generic reader's rows, whose 751 rows are each settled (a figure such a sentence drops is read only beside its row, not drawn), and the 580 that give none are each drawn and settled; the other 27 settled dropped sentences give a row on table137 (17 mended, 10 a row now).

## 21:32 UTC

- **C940-335, periods against forms and filing dates (`runs/c940/period_check.py`, `runs/c940/probe_ns/period_check.out`; table137): 812 rows with a dated period, no change.**
  - Each 10-Q's period is a quarter's end at most 60 days before it was filed, each 10-K's 31 December at most 100 days before, and each 8-K's within 7 days before, but 43. 42 are chain 900's PG&E slide rows, whose period is the date the deck reports for its column ("As of 2/4/2025", or the quarter before that a deck repeats), as the method note says of chain 900's readers. 1 is Fortis's 6-K of 3 November 2026, a quarterly report whose period is 30 September (a "none named" row of Central Hudson).

## 21:31 UTC

- **C940-334, eye read 118 (table137, seed 94118; `runs/c940/eye118/`), first pass blind: no change.**
  - First pass (`kept_60_firstpass.csv`): 55 of 60 as settled; all 5 others the reader's, each a listed kind the first pass missed. DTE's "an additional 3-4 GW" (15 May 2026) takes its stage word, "discussions", from the ~2 GW bullet before it. FirstEnergy's Ohio slide, "42 large load studies >500MW in 2024 estimated at +30,000MW" (8 November 2024), reads data centers from the next bullet. Oncor's request chart of 3 March 2025 sets its labels apart from its values. The merger deck's 51 GW (18 May 2026) is on a slide that names no state. CenterPoint's "we will deliver 10 gigawatts of new load by the end of 2029" (19 February 2026) names only Houston, so no state (C940-229).
  - Kept rows after the full read: 47 right, 11 Known limits, 2 not sure (Q4). Dropped sentences: 59 right and 1 Known limit (Fortis's report of ITC's Big Cedar phases), each drawn before and settled so.
  - Settled: unchanged, 751 rows, 576 right, 128 Known limits, 47 not sure; dropped, 606 sentences.

## 21:29 UTC

- **C940-333, grids against states and where an ISO is named (table136; `runs/c940/probe_ns/grid_state.out`, `runs/c940/grid_named_where.py`, `runs/c940/probe_ns/grid_named_where.out`); mend 137; table137 written.**
  - Grid by state: each state's rows carry its grid (TX ERCOT, CA CISO, MI and WI MISO, MT NWMT, WY WACM, AZ AZPS and TEPC, OR PGE, WA AVA). KY's one PJM row is Kentucky Power's (PJM in EIA-861), the other six LG&E and KU's (LGEE). ND and SD rows are all MDU's: Montana-Dakota Utilities has three balancing authorities in EIA-861 (MISO, SWPP, WACM), so 33 have no grid and 17 read MISO by name.
  - Not right, mended (33 rows, a basis only): the reader looks for an ISO in the sentence and the text read before it together, and called both "named in the sentence". 90 rows had that basis on table136; for 33 the ISO is named only before the sentence. Each grid is right: MDU's 17 ("Applied Digital's load is purchased from the MISO market"), Oncor's 12 and AEP Texas's 2 (ERCOT's Batch Zero process), Evergy's 2 ("record peak demand for both Evergy and the Southwest Power Pool").
  - **Mend 137** (`runs/c925/large_load_rows.py`): the basis is "named in the text read before it" when the ISO is not in the sentence; mend 100's rule (a grid named gives its one state) reads both. Tests `TestMendHundredThirtySeven` (2: MDU's MISO before the sentence, which fails before the mend, and CenterPoint's ERCOT in it); mend 86's Evergy test had asserted "named in the sentence" for a release whose SPP is in the quote before the sentence, and now asserts the new basis.
  - **table137**, under `lock.py run` at 21:28 UTC: 988 rows (19 "none named"), 751 found again, validator PASS; sha256 15288770cf183dcc07d77c379529ca6530f4f83d471bf9f1f49617ee0d28b96a, copied to the main checkout's `warehouse/output/analysis_internal/`. Against table136: no row gone or new; 33 fields changed, each `x_grid_basis` of the 33 rows above (`runs/c940/probe_ns/diff_fields_136_137.out`). Settled unchanged (751: 576 right, 128 Known limits, 47 not sure). Chain 925's and 940's tests: 356 passed (`runs/c940/tests_c333.out`); tree tests 40 passed, 6 skipped.

## 21:26 UTC

- **C940-332, ranged rows (`runs/c940/range_check.py`, `runs/c940/probe_ns/range_check.out`; table136): 24, no change.**
  - Each row's "range from N" is below its figure and is the range's low end as written: Ameren's three scenarios of 28 September 2026 ("approximately 2.9 to 3.9 gigawatts ... by 2030, 5 to 6 GW by 2035, and 6 to 9 GW"), DTE's "3-4 GW" and "5-6 GW" (15 rows), CMS's pipeline chart (6 rows).
  - The extract's only fraction (`runs/c940/probe_ns/fractions_extract.out`) is in CMS's chart: "4 - 5 GW 1½ - 2 GW 1 - 2 GW" (30 October 2025) and "4 - 5 GW 1½ - 2 GW Qualified Data Centers Manufacturing ~1 - 2 GW" (28 April and 28 July 2026). The reader does not take "1½ -" as a range's low end, so that 2 GW reads no range (`rows_of`, run by hand), but it is the copy the repeat rule joins away, as the Known limit for two equal values of one chart says; the row each deck keeps is the "1 - 2 GW", "range from 1", as written. No row carries the 1½, so no mend.

## 21:25 UTC

- **C940-331, MW and qualifiers against the words as written (table135); mend 136; table136 written.**
  - MW against value and unit as written (`runs/c940/mw_from_words.py`, `runs/c940/probe_ns/mw_from_words.out`): 969 rows with a figure, every MW its value (a GW value times 1,000, a range's top); none differs.
  - Qualifiers (`runs/c940/qualifier_before.py`, `runs/c940/qualifier_gap.py`; `runs/c940/probe_ns/qualifier_before.out`, `qualifier_gap.out`): the reader takes a qualifier only when it ends right before the figure. Of the generic reader's rows with none, 7 have a qualifier word within the three words before the figure. 6 are not the figure's: the "~" of "~2.5GW Under Construction 7.5GWs" and "~12.2GWs ~7.5GWs 8GWs" (CenterPoint), "over a decade(4) 10 gigawatts", "~12% CAGR 473 MW" (Portland General), "nearly doubled year-over-year to 273 GW" (Oncor), and MDU's "with an additional 50 MW", whose "Approximately" is the first 50 MW's. 1 is: AES's release of 1 August 2024, "in advanced negotiations for up to another 3 GW over the next 12 months", gave the 3 GW no qualifier. In the whole extract it is the only qualifier set apart from its figure by "another", "an additional" or the like (`runs/c940/probe_ns/qualifier_another_extract.out`).
  - **Mend 136** (`runs/c925/large_load_rows.py`, `QUAL_APART`): a qualifier followed by "another", "an additional" or "a further" right before the figure is the figure's. Tests `TestMendHundredThirtySix` (2): the 3 GW reads "up to" and the 1.2 GW of the same sentence none (fails before the mend, `runs/c940/tests_m136_before.out`); MDU's two 50 MW read "Approximately" and none.
  - **table136**, under `lock.py run` at 21:23 UTC: 988 rows (19 "none named"), 751 found again, validator PASS; sha256 84145b8a14c2d75b9490896ac180b15870f1ba7440bce20942e52a416deb3348, copied to the main checkout's `warehouse/output/analysis_internal/`. Against table135: no row gone or new, one field changed, AES's 3 GW `x_qualifier` "" to "up to" (`runs/c940/probe_ns/diff_fields_135_136.out`); `not_taken.csv` the same; `coverage.csv` differs only in its build time.
  - Settled on table136: 751 rows, 576 right, 128 Known limits, 47 not sure (the AES row stays right: its status, state and kind were right); dropped, 606 sentences as before. Chain 925's and 940's tests: 354 passed (`runs/c940/tests_c331.out`); tree tests 40 passed, 6 skipped.

## 21:21 UTC

- **C940-330, service years against their filings and their words (table135; `runs/c940/probe_ns/service_year_before_filing.out`, `runs/c940/probe_ns/service_year_words.out`): no change.**
  - 332 rows carry a service year, 2023 to 2045. One is before its filing's year: Oncor's "in 2023" of the deck of 2 April 2024, the year of Tyler's growth in another column, already in the Known limit for slides whose text runs together.
  - Every year is in its row's date words. One row has date words and no year: chain 900's FirstEnergy row of 30 July 2025, "beyond 2029F", which names no year of service.

## 21:20 UTC

- **C940-329, rows of one sentence and one figure in several filings whose fields differ (`runs/c940/same_sentence_fields.py`, `runs/c940/probe_ns/same_sentence_fields.out`; table135): 13 groups of 99, no change.**
  - 8 differ in the company only: WEC Energy Group's and Wisconsin Electric's joint 10-K and 10-Qs (7 groups), and the merger deck both Dominion and NextEra filed (18 May 2026).
  - 2 are two figures of equal value in one sentence, each its own row: MDU's "Approximately 50 MW ... currently online with an additional 50 MW expected" (in service, and under the agreement of the sentence before), and Oncor's "Oil + Gas" and "Other" 4 GW of 5 November 2025.
  - 2 differ by the text read before the sentence, each as its own filing gives it: Ameren's "Construction agreements have been signed with developers representing 3.4 gigawatts" reads data centers named before it in the 10-K of 18 February and the 10-Q of 8 May 2026, and not in the 10-Q of 3 August, whose window before it names none; Otter Tail's "Demand from this new customer is expected to be 100 MW" follows "regulatory approval ... crypto mining" on 15 February 2022 (under agreement, not data centers) and "added new load with a customer that is a builder and operator of next-generation data centers" on 3 May 2022 (not stated, data centers named).
  - 1 is WEC's "potential to add an incremental 2.2 GWs" (8 rows): WI on six, no state on WEC Energy Group's rows of 4 August and 30 October 2026, which are in the Known limit for WEC's rows with no state.

## 21:19 UTC

- **C940-328, tests for the settlement of dropped sentences (`tests/test_session26023_c940_settle_dropped.py`, 9 tests): no change to any verdict.**
  - `runs/c940/settle_dropped.py` (C940-321) had no test. Eight tests build eye reads in a temporary folder and check its rules: the newest read wins by its number (eye read 10 after eye read 9, though "eye10" sorts first as text); a newest fault whose sentence gives a row is "mended", and one whose sentence gives none stays as read; a sentence read right that gives a row now is "a row now"; a hand entry wins, matched by the start of the sha1; a blank verdict is not counted; a read written with its own sha1 column is read; a read whose verdicts and draw differ in length is skipped. A ninth reads the committed `docs/state/c940/settled_dropped.csv`: one row a sentence, and each hand entry on exactly one sentence with its verdict.
  - Chain 925's and 940's tests: 352 passed (`runs/c940/tests_c328.out`); tree tests 40 passed, 6 skipped (`runs/c940/tests_tree_c328.out`).

## 21:17 UTC

- **C940-327, eye read 117: a blind third read of the other 31 rows on two eye reads (table135, seed 94117; `runs/c940/eye117/`): 31 of 31 as settled; no change.**
  - The 30 rows of C940-326's 90 not drawn there, and the row that had one read (now on two). All 31 settled right, and all 31 read right blind. Read in full: DTE's "3-4 GW of additional pipeline opportunities" (6 November 2026), the range's top; FirstEnergy's "Over 7GWs of projected data center demand through 2033, with over 2GWs under agreement" (8 November 2024), asked from the chart's "pipeline, including projects under agreement"; Oncor's "Utility + Government 4 GW" and "Other 26 5 GW" (5 November and 26 February 2026), each its label's; Dominion's "Dominion VA includes 10.4 GW under Electric Service Agreements" with no state, Virginia Electric and Power serving two states.
  - Every settled row now has at least three eye reads but 3, each settled by hand (a listed kind, Q4, and one of WEC's 2.6 GW of C940-323): 226 rows on three, 136 on four, 386 on five or more.
  - Settled: unchanged, 751 rows, 576 right, 128 Known limits, 47 not sure.

## 21:16 UTC

- **C940-326, eye read 116: a blind third read of rows two eye reads had settled (table135, seed 94116; `runs/c940/sample_tworead.py`, `runs/c940/eye116/`): one row settled as a Known limit; no mend.**
  - Why: of the 751 settled rows, 1 rested on one eye read and 92 on two; of those 93, 3 are settled by hand, which leaves 90. 60 of the 90 drawn, the one-read row among them (a first count here said not: it was taken after that row's second read); kept rows only, so no dropped side. 31 remained on two reads (C940-327).
  - First pass (`kept_60_firstpass.csv`): 59 of 60 as settled (all 60 settled right). The other, CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion Global EV Battery Manufacturer" (27 October 2022), called not sure for its status. Its status was decided in C940-301 (not stated: the agreements are counted, not said to cover the 200 MW), and stands. But its kind, "not data centers (the words after it: Manufacturer)", is Gotion's label, the next entry of the slide: the year's new and expanding load is not said to be of any kind. That is the Known limit for slides whose text runs together, which now names it; C940-202 had listed it among CMS's chart columns, and reads 82 and 100 judged its status only. Settled by hand as a Known limit.
  - A probe of every row whose kind is "not data centers" read from the words after it (`runs/c940/notdc_after_scan.py`, `runs/c940/probe_ns/notdc_after_scan.out`): 11 rows. 9 are Oncor's "load from diverse industrial sectors" and "4 gigawatts of crypto-mining facilities", each the figure's own words, right; 1 is chain 900's Exelon row (the reader's measure, no figure in a sentence); and the CMS row above is the only one whose label is another entry's.
  - Settled now: 751 rows, 576 right, 128 Known limits, 47 not sure, none not right.

## 21:14 UTC

- **C940-325, eye read 115 (table135, seed 94115; `runs/c940/eye115/`), first pass blind: no change.**
  - First pass (`kept_60_firstpass.csv`): 58 of 60 as settled; both others the reader's. Oncor's Batch Zero "Eligible Load ... 19 GW ... Base Load" (5 November 2026), called right, is the listed kind whose base load figures read asked (C940-316). DTE's 4 GW (30 October 2025), called not sure because the line read gives 1.4 and 6 GW, is the top of "Multiple other co-locator data center opportunities for an additional 3-4 GW of new load" in the same sentence.
  - Kept rows after the full read: 47 right, 10 Known limits, 3 not sure (Q4). Dropped sentences: 59 right and 1 Known limit (Fortis's report of ITC's substation "to support 300 megawatts", Q7's default), each drawn before and settled so.
  - Settled: unchanged, 751 rows, 577 right, 127 Known limits, 47 not sure; dropped, 606 sentences.

## 21:12 UTC

- **C940-324, eye read 114 (table135, seed 94114; `runs/c940/eye114/`), first pass blind: no change.**
  - First pass (`kept_60_firstpass.csv`): 58 of 60 as settled; both others the reader's. Oncor's "Oil + Gas 5 GW Potential increase to current ... peak load" (5 November 2026), called right, takes the next label's "Potential", the listed kind (settled by hand). CenterPoint's "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings" (23 April 2026), called not sure as a sensitivity, is its own plan of new load, not stated, TX from "Texas residential & commercial customers"; the footnote that gives the savings' basis is the dropped sensitivity (eye read 112 D41).
  - Kept rows after the full read: 50 right, 8 Known limits, 2 not sure (Q4, Q5). Dropped sentences: 60 of 60 right, each drawn before and settled so (C940-321).
  - Settled: unchanged, 751 rows, 577 right, 127 Known limits, 47 not sure; dropped, 606 sentences.

## 21:10 UTC

- **C940-323, eye read 113 (table135, seed 94113; `runs/c940/eye113/`), first pass blind: WEC's 2.6 GW of three decks settled as a Known limit; no mend.**
  - First pass (`kept_60_firstpass.csv`): 58 of 60 as settled. One difference was the reader's: CMS's pipeline chart, "Qualified Data Centers Manufacturing ~1 - 2 GW" (28 July 2026), called not sure, is the listed chart whose values have no label in the text (five reads agree).
  - The other was the settled verdict's: WEC's decks of 6 February, 2 March and 1 April 2026 give "Demand Update Based on Microsoft's new update in January 2026: ▪ Adding 500 MW of new customer demand, bringing forecasted demand in I-94 corridor to 2.6 GW through 2030". The 500 MW is in the list (a data-center company named without the words "data center", C940-288), and the 2.6 GW of the same sentence reads the same kind, "data centers not named", but C940-288 counted the 500 MW only, and the 2.6 GW's reads (2 to 3 each) had called it right. The 3 rows are now Known limits by hand, and the list's entry counts 11 rows. The 2.6 GW in the 10-Qs' sentences, which name "data centers", read so and are right.
  - C940-288's scan looked for a data-center company within 120 characters of the figure. Run again over the whole sentence and the text read before it (`runs/c940/probe_ns/dc_company_kind_scan2.out`), it finds no row beyond those 120 characters but these 3.
  - Kept rows after the full read: 44 right, 14 Known limits, 2 not sure (Q4). Dropped sentences: 55 right, 5 Known limits, each as settled in C940-321 (Fortis's reports of ITC's Big Cedar phases, 1,600 MW and substation; ConEd's Etihad Park), all drawn before.
  - Settled now: 751 rows, 577 right, 127 Known limits, 47 not sure, none not right. Dropped: 606 sentences, unchanged.

## 21:09 UTC

- **C940-322, stage words taken from before the figure across a bullet mark (`runs/c940/probe_ns/stage_across_bullet.out`, table135): 10 rows, none new; no change.** Of the generic reader's 770 rows, 65 take their stage from "the figure before it". In 10 a bullet mark (•, ✓, ▪, ◦, ■, ➢) lies between those stage words and the figure.
  - 8 are settled Known limits, each listed: DTE's "3-4 GW" with "discussions" from the bullet before (5 rows of 2026); the merger slide's 51 GW (its template text); Oncor's 24 GW in the Permian Basin under ERCOT's forecast (6 August 2024); Oncor's Batch Zero "Eligible Load ... 27 GW" (6 August 2026).
  - 2 are settled right, as decided before: the merger slide's 21 GW, whose "Pipeline" is the slide's title (C940-299); Oncor's "At least 38 GW of large load currently expected to be included in" the 2026 RTP (26 February 2026), asked, as the release of the same filing gives "38 gigawatts of large load interconnection requests".

## 21:08 UTC

- **C940-321, one verdict for each dropped sentence the eye reads drew (`runs/c940/settle_dropped.py`, `docs/state/c940/settled_dropped.csv`, `runs/c940/probe_ns/dropped_likes.out`, `settle_dropped.out`): 606 sentences, 5,296 reads; no mend.** The kept rows have had one settled verdict each since C940-297; the dropped sentences had none, and reads of one sentence differed.
  - The rule: a hand entry wins (the Known limits list's own kinds, and Q7's default); otherwise the newest read's verdict. A sentence whose newest read found a fault and which gives a row on table135 is "mended": once a sentence gives a row it is no longer drawn as dropped, so no later read could see it. Any other sentence that gives a row now is "a row now", its row read with the kept rows. Reads with no verdict (eye reads 16 and 20 read kept rows only) are not counted.
  - Settled: 567 right, 12 Known limits, 17 mended, 10 a row now. The 579 that are right or Known limits are the extract's sentences that give no row, all but one (C940-302: 580).
  - The 17 mended were each found by the newest read that drew them (from the first eye read to eye read 64), and each now gives the very figure the read named as missed: AES's 310 MW retail supply agreement, Alliant's 2.1 GW and 370 MW, Ameren's 2.9, 5 and 6 GW, Black Hills's "exceeding one gigawatt" and 600 MW, CMS's ~200 MW and ~230 MW, FirstEnergy's 3 GW of potential load, MDU's 350 MW, FPL's 12 GW, NiSource's 300 MW, PG&E's 10+ GW, Pinnacle West's 640 MW, PPL's 4 GW, PSE&G's 9,400 MW and WEC's 2.2 GW.
  - The 10 that give a row now were read right as dropped on earlier tables and became rows by later mends or chain 900's readers (AES Ohio's 900 MW, Black Hills's 1.8 GW, CMS's ~230 MW, Exelon's 18 GW and 6.5 GW, FirstEnergy's 14,365 MW and 11 GW, PG&E's 40 MW, 4.6 GW and 1.8 GW); each row has its settled kept verdict (9 right, 1 Known limit, FirstEnergy's 14,365 MW).
  - Settled by hand (12 Known limits, and 5 right as their reads said):
    - Fortis's reports of sister companies that file their own (9 sentences: TEP's 600 MW and 500 to 700 MW, ITC's Big Cedar 800 MW phases, 1,600 MW and substation of 300 MW): readers called them right with "Q7" beside, eye reads 62 and 111 a Known limit. Q7's default is "no; it is a Known limit", so Known limits. Fortis's sentences on TEP's ~300 MW agreement (5) are right: TEP's own filings give that row.
    - ConEd's sentence of 5 November 2026 with Etihad Park's 6 to 50 MW (listed, left out for no load word): seven reads judged its other figure, 20 MW of fast-charging capacity, and called it right; three read the 50 MW. Known limits.
    - PG&E's deck of 24 April 2025 (C940-222) and PSE&G's slides of 5 August 2025 (C940-291): listed; Known limits, as the list holds them (PG&E's: 5 of the 7 reads since the listing; PSE&G's: 1 of 2).
  - Two early "not sure" verdicts are now right by the newest read, as later reads decided: Idaho Power's Lamb Weston service "to exceed 20 MW" (a threshold) and NextEra's footnote splitting the 132 GW by company (eye read 32).

## 21:05 UTC

- **C940-320, eye read 112 (table135, seed 94112; `runs/c940/eye112/`), first pass blind; and the dropped sentences of eye reads 110 and 111, not read when C940-315 and C940-317 were written: no mend.**
  - Correction: C940-315 and C940-317 gave the kept rows only. The 60 dropped sentences each draw took were not read then (no `dropped_60.csv` was written). They are read now, below.
  - First pass (`kept_60_firstpass.csv`): 55 of 60 as settled. All 5 others were the reader's: two prints cut short (Exelon's news timeline, "IL: Tract plans for 1GW Data Center", not stated; DTE's "3-4 GW of additional pipeline opportunities" of 28 July 2026, its own words); Oncor's "Eligible Load Conditional Load 19 GW 14 GW Base Load" of 5 November 2026, read asked, called right though C940-316 settled the base load figures as the listed limit; NorthWestern's remaining development agreements in its 10-Q of 5 November 2026, Q4 before its listed state; CMS's "450 MW Online" among a chart's labels (listed).
  - Kept rows after the full read: 43 right, 13 Known limits, 4 not sure (Q4), each the settled verdict.
  - Dropped sentences: eye read 112, 60 of 60 right (CenterPoint's "over 17 gigawatts of Batch Zero submissions" and Exelon's ~11 GW, 18 GW and 17+ GW have rows from other sentences; AES's 310 MW is the repeat of its own row, Q6). Eye read 111, 58 right and 2 Known limits: Fortis's 6-K of 7 May 2025 gives ITC's Big Cedar phases (800 MW and another 800 MW) and its 1,600 MW, a sister company that files its own reports (the list's entry; Q7). Eye read 110, 59 right and 1 Known limit: PG&E's deck of 24 April 2025, outside chain 900's table (C940-222). Fortis's 300 MW of 1 August 2025 is TEP's, a row from TEP's own filings.
  - Settled: unchanged, 751 rows, 580 right, 124 Known limits, 47 not sure, none not right.

## 21:02 UTC

- **C940-319, the Known limits list read again on table135 (`runs/c940/probe_ns/kl_entries.out`, `kl_reread135.out`, `kl_reread135b.out`, `kl_reread135c.out`): 38 entries; 2 counts corrected and 1 entry made exact; no mend.** The last full reading was on table66 (C940-96).
  - Each figure an entry names was looked up on table135 by date and value, with its stage, stage words, state, kind, owner and the sentence it came from. The entries on mended rows say so and read so: Sempra's "Other 26 5 GW" (mend 97), FirstEnergy's 6.4 GW with no state (mend 101), its WV 6 GW (mends 131, 132), the 21 GW of studied load (mend 104), the merger slide's 132 GW and 21 GW (mend 116), PPL's 2.3 GW (mend 123, C940-318), CenterPoint's 8 GW (mend 106), Black Hills's 600 MW in CO (mend 103).
  - The counts that hold: the data-center company names, 5 and 8 rows; NorthWestern's slides, 14 with no state named, 10 with MT and SD, and 2 of the 10-Q of 5 November 2026 (26 rows with no state in all); CenterPoint's Houston figures, 12 rows of 29 September 2025 to 23 April 2026; Cloverleaf's 1,000 MW, 4 rows; DTE's 4 GW with "discussions", 5 rows; AES Indiana's 390 MW, 3 rows.
  - Corrected: WEC Energy Group's copies of Port Washington with no state are 19 rows, not 21 (19 on every table read from table95; 25 before), and those of the I-94 corridor 6, not 9: since mend 125 (table125) the decks of 6 February, 2 March and 1 April 2026 give the 2.6 GW from their "Demand Update" slide, which reads WI, and the copy with no state is its repeat. WEC's 29 rows with no state on table135 are these 19, 6 and 4.
  - Made exact: PG&E's March 2025 figures in the deck of 31 July 2025 are its stages (7,250, 1,400 and 50 MW); the total, 8,700 MW, is not a row.
  - Checked and holding without a count: Oncor's "300 MW to 2.6 GW" is the 2.6 GW of 2 April 2024; CenterPoint's 3.5 GW of 23 April 2026 is a row from the release's "3.5 gigawatts already under construction", not the chart's segment, and the chart's 2.5, 5 and 4.5 GW are not rows; PSE&G's 9,400 MW is one row, from the release; the figures the extract leaves out (Fortis's 600 MW, ALLETE's PolyMet 45 to 50 MW, PPL's 8,000 MW, NiSource's 10-K 2,400 MW, Cleco's 430 MW, National Grid's 13.5 MW, NextEra's 48.5 GW and >60 GW) are not rows.

## 20:59 UTC

- **C940-318, rows settled right whose company and figure an entry of the Known limits list names (`runs/c940/probe_ns/right_in_list.out`, `right_in_list_read.out`): 3 settled as Known limits; the list's PPL entry marked mended; no mend.**
  - The probe: for each of the 583 rows settled right, every entry of the list that names the row's company and its figure (as written, or in MW or GW). 76 rows matched; most because an entry names the figure in passing (Oncor's Batch Zero classes, WEC's Port Washington and Microsoft figures read in other sentences, TEP's ~300 MW, the entries that say a row was mended). 15 were read in full against their entries.
  - 3 are the entry's own kind, called right by every read before: Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026), large load with data centers not named (the two entries on data-center companies, C940-170 and C940-288; eye reads 75, 76 and 89); FirstEnergy's "~95GWs in large load studies Cumulative Data Center Demand" (30 July 2025), data centers from the next item (C940-163; eye reads 80, 85 and 110), as its +17,500MW is already settled; and Black Hills's 2022 option to expand to 75 MW, under agreement from the agreement that holds it (C940-191; eye reads 99 to 101). The three are Known limits by hand.
  - 1 entry no longer holds: PPL's "2.3 GW of this load", which the list still named to KU, is PPL Corp's since mend 123 (C940-245); the row reads so on table135. The entry now says it was mended, as Sempra's "Other 26 5 GW" entry does.
  - The other 11 hold as settled: CenterPoint's 8 GW of 23 April 2026 is not stated (mend 106); its 12 GW of Batch Zero demand of 27 October 2026 is a footnote, not the chart; FPL's 8 GW in Dominion's copy has FL (the entry is of the copy with no state); Oncor's "proposed 300 MW data center" at Hutto is not the queue's 300 MW; Oncor's two 5 GW cells read Manufacturing and Other (mend 97); WEC's 1,400 MW of August 2024 and the 10-Qs' 3.2 GW and 1.3 GW name data centers in their own sentences.
  - Settled now: 751 rows, 580 right, 124 Known limits, 47 not sure, none not right.

## 20:57 UTC

- **C940-317, eye read 111 (table135, seed 94111; `runs/c940/eye111/`), first pass blind, and a looser probe of like rows: AES Indiana's 390 MW settled as the list's own entry; no mend.**
  - The probe of C940-316 run again with copies matched by their words (60 characters each side of the figure, digits masked) instead of their fields (`runs/c940/probe_ns/verdict_likes3.out`): 9 groups differ, each by a field that differs. The copies with no state of NorthWestern's slides of announced customers and WEC Energy Group's Port Washington copies are the listed limit; those with a state are right; and NorthWestern's Sabey 50 and 250 MW read a letter of intent until the slides of November 2025 add "Development Agreement" (Q4). No correction.
  - First pass (`kept_60_firstpass.csv`): 53 of 60 as settled. 6 of the 7 others were the reader's: not sure on FirstEnergy's slide of West Virginia and Maryland (its 70 MW of peak load is of both, so no one state is right; its 17,500 MW is the listed kind from the next bullet), on FirstEnergy's "expect 1.5 GW to be contracted in the next two weeks" (asked), on MDU's second 50 MW ("expected to be fully online"; the first, "currently online", is a row in service), and on two prints cut short (FirstEnergy's "~13GWs of data center demand in the pipeline"; Oncor's "Non-data center requests Manufacturing 6 GW").
  - The seventh was the settled verdict's: AES Indiana's generation "sufficient to provide 390 MW of new load by the end of 2029" (10-Qs of 5 May, 4 August and 3 November 2026), not stated, is the Known limits list's own entry ("kept as load not stated ... what the generation would serve"), read as a Known limit when the list was read again (C940-96), but eight reads had called it right. The 3 rows are now Known limits by hand.
  - Kept rows after the full read: 50 right, 7 Known limits, 3 not sure (Q4). Settled now: 751 rows, 583 right, 121 Known limits, 47 not sure, none not right.

## 20:54 UTC

- **C940-316, the settled verdicts of like rows set side by side (`runs/c940/probe_ns/verdict_likes.out`, `verdict_likes2.out`): 6 more settled verdicts corrected; no mend.**
  - The probe groups the settled rows that are copies of one figure (the same company, MW, stage, state, measure words and stage words, in other filings or other exhibits) and prints each group whose verdicts differ. After C940-315, four groups differed:
    - DTE's 4 GW of "3-4 GW": the listed limit is of the 5 rows of 2026 whose 4 GW reads "discussions" from the bullet before. The decks of 5 December 2025 ("Multiple other co-locator opportunities for an additional 3-4 GW of new load") and 17 February 2026 ("Multiple other opportunities provide an additional 3-4 GW") read their own "opportunities", as the deck of 7 November 2025, settled right, does; they had been settled by hand as the listed limit. Now right.
    - Oncor's "base load", which the Batch Zero limit names ("Oncor's 'base load' figures read asked"): of six such rows, three were settled Known limits and three right, among them the two copies of the 27 GW of 6 August 2026 ("approximately 27 GW of base load and 17 GW of studied load") and of the 24 GW of 5 November 2026 ("approximately 24 GW of large load has been classified as base load"), one each way. The 3 right (the release's 27 GW and 24 GW, and the slide's 19 GW of "Eligible Load ... Base Load") are now Known limits. The 17 GW and 21 GW of studied load read in study and stay right.
    - WEC's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth": the 3,200 MW of 4 December 2026 was settled the listed limit (a data-center company named without "data center"), that of 6 November 2026, the same words, right. Now a Known limit. The 400 MW names no company and stays right.
    - Oncor's 3 GW of utility requests: the chart of 3 March 2025 is the listed limit (its crypto and utility 3 GW, labels apart from values, are one row); "Utility: 90 requests totaling 3 GW" of 26 February 2026 is a sentence of its own and right. This difference stands.
  - Settled now (`runs/c940/settle_hand.py`, `runs/c940/settle_hand.before316.py` kept): 751 rows, 586 right, 118 Known limits, 47 not sure, none not right; the opening's line and the method note are corrected. Rows of one sentence with different verdicts (CMS's and DTE's charts, Oncor's Batch Zero sentences) are different figures with different limits, read one by one in the probe's second list.

## 20:51 UTC

- **C940-315, eye read 110 (table135, seed 94110; `runs/c940/eye110/`), first pass written blind, and four settled verdicts corrected to the Known limits list: no mend.**
  - First pass (`kept_60_firstpass.csv`): 50 of 59 settled rows the same (K25, FirstEnergy's WV 6 GW, had no settled verdict). Of the 9 others, 8 were the reader's: three ranges called Known limits where the method's rule keeps a range's upper figure (DTE's 5-6 GW twice, Ameren's "6 to 9 GW by 2045"); WEC's "400 MW of additional growth" called its footnote's limit, though it names no data-center company; 2 not sure on a print cut short (DTE's "Additional Pipeline ~5 GW", Exelon's "IL: Tract plans for 1GW Data Center"); NextEra's 130+ GW called not sure, and CenterPoint's "Interconnection requests of nearly 60GWs" (23 October 2025) called right, both listed limits. In C940-311 the reason given for DTE's "3-4 GW" was wrong: its limit is the stage its 4 GW takes from the bullet before, not the range (the list's own words).
  - The ninth was the settled verdict's (AES's, below); and reading the 60 GW beside its like found 3 more settled verdicts to correct:
    - CenterPoint's "Interconnection requests now stand at 57GWs" (29 September 2025), on the slide "Houston's Load Growth", was settled right by six reads, while the 60 GW, the same chart a month later naming no place, was settled a Known limit. Of CenterPoint's 18 rows with no state, 12 are figures of Houston whose words, or the text read before them, name only Houston, or whose Houston chart names no place; 9 were settled Known limits and 3 right: the 57 GW, the 10 GW of the release of 19 February 2026 ("we will deliver 10 gigawatts of new load by the end of 2029", after a sentence naming Houston), and the 12 GW of the release of 23 April 2026, whose sentence ("more than 12 gigawatts of firmly committed industrial load ... in the Greater Houston area ... with 3.5 gigawatts already under construction") gives the 3.5 GW settled a Known limit (eye read 67, C940-229). The 3 are now settled Known limits by hand (`runs/c940/settle_hand.py`), and the list names the 12 rows (C940-229 had said 5). The other 6 (27 October 2026) are the listed Batch Zero and cumulative-energization limits.
    - AES's 1.2 GW of the 10-Q of 1 August 2024, not stated (K30, the ninth difference, called not sure), is the listed sub-bullet whose lead-in was not kept, word for word, but two reads had settled it right; now a Known limit by hand.
  - Kept rows after the full read: 46 right, 11 Known limits, 3 not sure (Q4); each the settled verdict. Settled now: all 751 drawn rows, 588 right, 116 Known limits, 47 not sure, none not right (the opening's line is corrected).

## 20:47 UTC

- **C940-314, what was read, against the fetch's own record (`runs/c940/cover_only.py`, `docs/state/c940/cover_only_8k.csv`): 114 Forms 8-K of which no document was read; mends 134 and 135 (the coverage sheet only); table134 and table135 written, rows unchanged.**
  - Of the 2,080 Forms 8-K whose documents were found from the filing's index (`runs/c925/extract/manifest.csv`), 113 list no document but the 8-K itself: 106 under Item 7.01 and 7 under Item 2.02, filed 2022 to 2026, of 28 parents (most: DTE 12, PPL 11, BHE 10, Entergy 9, Sempra 7). The rule of what is read leaves the 8-K itself out as the cover, so their own text is not read; the method note now says so and the sheet lists each, for a machine with the SEC connector's contact string (none on this one, so nothing is fetched).
  - One more, Tampa Electric's 8-K of 1 February 2024 (Items 1.01, 2.03, 8.01 and 9.01), was not read because its index answered 502, and the coverage sheet counted Tampa's failed documents as 0. **Mend 134** (`runs/c925/build_table.py`): an index not answered counts as one failed document. Tampa's line: 24 read, 1 failed. Test `test_index_not_answered_is_failed` (`tests/test_session24115_c925_table.py`): fails before, passes after.
  - The coverage sheet's notes (`docs/state/c940/partb_notes.csv`, written by `runs/c940/partb/notes.py` in session 26016) had not been built again since Part D read the filings of 2022 and 2023: 18 notes gave the old count of documents (Xcel's "161 documents read" beside 209 in its column; Algonquin's and National Grid's "its three are read" where five are); Entergy, Edison and TXNM, which have no rows, had no note; and Otter Tail, with 2 rows, still read "none with a MW or GW figure". **Mend 135**: the two notes written by hand say "its five from 2022 are read", and the notes are built again from table134. Test `TestMendHundredThirtyFive` reads the sheet in `docs/state/c940/` and checks each note's count against its column, a note for each parent with no rows, and none saying "none with a MW or GW figure" beside rows: fails on table133's sheet, passes on table135's.
  - Written under `lock.py run`: table134 at 20:44 UTC (sha256 `244ac746...`) and table135 at 20:46 UTC (sha256 `b3885521...`); each 988 rows, the same as table133's; 751 found again; PASS; not_taken unchanged; the main checkout unchanged. Coverage: 21 lines differ from table133's (Tampa's failed count and the notes). Parts D, E and F and the exhibit pairs: unchanged but for the table's name. 343 tests pass; tests 78 and 103: 40 passed, 6 skipped.

## 20:40 UTC

- **C940-313, PG&E's 18 deck rows no eye read had drawn (eye read 109, `runs/c940/eye109/`): 18 of 18 right; with C940-312, every figure row of table133 has now been read by eye at least once.**
  - C940-312 first said every row had been read; counting by event id, eye reads 17 and 103 had drawn 24 of the 42 rows of chain 900's PG&E slide reader, not all. The 18 others, each against its slide: every figure is the cell of its column (the month the slide names) and line (Intake, later Application, & Preliminary Engineering asked, Final Engineering in study, Construction under agreement), from the decks of 13 February 2025 to 22 October 2026.
  - One cell stands apart in the text: the deck of 13 February 2025 gives "Final Engineering" with no figure beside it, and the 1,400 MW later in the slide; 4,050 + 1,400 + 50 is the slide's "Total 5,500", so the row's 1,400 MW in study is that cell.
  - Rows a later deck repeats under an earlier month (8,450 MW asked at June 2025, in the decks of 31 July and 23 October 2025) are two rows with the same period; they are not the earlier values mend 133 leaves out of FirstEnergy's decks, which carry no period of their own.

## 20:39 UTC

- **C940-312, the rows of table133 no eye read had drawn, read (eye read 108, `runs/c940/eye108/`; `eye_c900.py --never-drawn`): 6 rows, 4 right, 2 not sure (Q4).** (Corrected in C940-313: PG&E's rows were not all read; 18 were then.)
  - The draws take only the generic reader's rows; 238 rows of table133 have no settled verdict: 19 "none named" rows and the rows of chain 900's readers and NorthWestern's release sentences. Eye reads 18 and 19 (on table60) read FirstEnergy's 131 deck rows and 27 of Exelon's 29 and 13 of NorthWestern's 16 by their words (matched by company, date and figure, since those reads name no event id); of PG&E's 42, eye reads 17 and 103 drew 24 (the other 18 are read in C940-313). The six left of the others, read now against the kept raw text:
    - Exelon, 30 October 2024: "11+ GW of identified potential data center growth within Exelon's service territory", asked, right.
    - Exelon, 30 July 2026: "Future Pipeline ~25 GW" (ComEd ~17 GW and MidAtlantic ~8 GW beside it on the slide), asked, right.
    - NorthWestern, 31 July 2025: "growth of up to 400 megawatts or more by 2030" for data centers "being developed in Montana", asked, MT, right.
    - NorthWestern, 30 July 2026 ("approximately 1,500 megawatts") and 5 November 2026 ("approximately 1,250 megawatts or more by 2030", after "Our previously disclosed development agreement with Sabey Data Centers has been terminated"): under agreement by "development agreements", not sure (Q4).
    - FirstEnergy, 27 October 2026: "WV Pipeline demand increased ~6x to ~6 GW", asked, WV, right (a deck figure the generic reader takes beside chain 900's).
  - `eye_c900.py` gains `--never-drawn` and `--readers` (`runs/c940/eye_c900.before108.py` kept). The 19 "none named" rows carry no figure.

## 20:37 UTC

- **C940-311, eye read 107 (table133, seed 94107; `runs/c940/eye107/`), written before the settled verdicts were opened: no mend.**
  - First pass (`kept_60_firstpass.csv`): 54 of 60 the same as the settled verdict. The 6 others were the reader's, each found on reading the row in full: 2 called not sure on a print cut short (Black Hills's "Includes 600 MW of data center pipeline" and Atlas Power's "Agreement Status: Letter of Intent (Existing transmission customer)", both right); 2 listed Known limits missed (DTE's "an additional 3-4 GW of new load", a range at its top; WEC's footnote "Microsoft/SE WI 3,200 MW"); 2 rows of AES's 310 MW called right, where Q6 is open.
  - Kept rows after the full read: 47 right, 7 Known limits (CenterPoint's chart of cumulative energization and its Houston deck, CMS's and DTE's ranges at their top, WEC's Port Washington copies, WEC's Microsoft footnote), 6 not sure (Q4, Q6); each the settled verdict.
  - Dropped sentences: 60 of 60 right. CenterPoint's "~68GW" (24 April 2025) and "~74GW" (24 July 2025) stand on a slide whose text gives them no label (the next words are "Logistics & Transport"); TXNM's "Two 150 MW ESAs" are in its approved resource plan, beside "a generation capacity of 910 MW".

## 20:35 UTC

- **C940-310, Part F's check sheet on table133 against the one C940-181 read line by line on table113: every change by a recorded mend; no change made.** One figure a utility and stage, 116 then and 111 now (`docs/state/c940/part_f_check_sheet.csv` against `runs/c940/preview113/part_f_check_sheet.csv`):
  - Exelon's columns are now the parent's ("Exelon" and "Mid-Atlantic" become "Exelon Corp" and "Exelon Corp (Mid-Atlantic)", mend 122, C940-243), so its asked, in-study, not-stated and under-agreement lines are the parent's largest (23,000, 16,000, 11,000 and 18,000 MW) and Mid-Atlantic keeps its 9,000 and 2,000 MW.
  - AES's 310 MW and Dayton Power & Light's 2.1 GW take their stage from "signed 6.8 GW of new contracts" (mend 117, C940-207): AES's under-agreement line is the 310 MW and its not-stated line the 1,200 MW of August 2024.
  - Dominion's asked 132 GW leaves (the merger slide's combined figure is another body's, mend 116, C940-205).
  - Cheyenne Light's crypto customer, 75 MW under agreement, leaves: the option figure takes the kind of the 45 MW it continues, not data centers (mend 114, C940-191).
  - PPL's "Approximately 2.3 GW of this load is now under signed reimbursement agreements" (6 November 2026) is PPL Corp's, not Kentucky Utilities': the sentence before names Louisville Gas and Electric and Kentucky Utilities together (mend 123, C940-245), so PPL Corp's under-agreement line is 2,300 MW.
  - PG&E: its asked line is now the 10 GW of pre-application interest (23 April 2026, mend 119), its in-study line that release's "approximately 4.6 gigawatts (GW) now in final engineering", and its not-stated line the 1.8 GW of 22 October 2026.
  - Sempra's copy of Oncor's 137 GW (25 February 2025) is a line of Sempra's own, the Known limit of a sentence cut at a line in lower case (C940-276).

## 20:34 UTC

- **C940-309, eye read 106 (table133, seed 94106; `runs/c940/eye106/`): no mend.**
  - Kept rows: 51 of 60 right; 6 Known limits, each listed (WEC's Port Washington copies with no state, CMS's range at its top, CenterPoint's Houston deck and its chart of cumulative energization, a NorthWestern slide naming no state); 3 not sure (Q4). Every verdict agrees with the row's settled one, after one correction: CenterPoint's "Eligible as Base Load(2) ~10GWs" (28 July 2026, K18), first called a Batch Zero Known limit, takes "Eligible" from its own label before it and is right, as eight reads found. The comparison of reads 104 to 106 with the settled verdicts was first run on files not yet closed, so it saw nothing; run again, reads 101, 104 and 105 agree in full. Right, read in full: Exelon's 8-K of 31 July 2025, "Continued upside to Q4 large load pipeline of 17+", asked; CenterPoint's "Interconnection requests now stand at 57GWs" (29 September 2025), asked, no state; Avista's customer "seeking an initial load demand of 125 megawatts (MW) starting in 2029", asked, WA.
  - Dropped sentences: 60 of 60 right. Exelon's "Three 115/13kV substations accommodating 100 MWs of new and existing customer load" is what substations can carry; Oncor's "The "at least 38 GW" identified is as of 2/20/2026" dates a figure that is a row from its own sentence; AES's "assets in operation grew to 17.8 GW" is generation.

## 20:32 UTC

- **C940-308, every quotation on this page and in the method note, looked for in the documents (`runs/c940/quote_check.py`, `quote_raw.py`, `quote_loose.py`; outputs in `runs/c940/probe_ns/quote_*.out`): 16 quotations corrected, no figure changed.**
  - Of 1,296 quoted passages here and 76 in the method note, 146 distinct ones are not in the extract's sentences. In the kept raw documents, 22 are found word for word and 16 once footnote marks ("Load(2)", "MW a Online"), bullet characters or a bracketed word ("[ERCOT's]") are set aside; that is now said once at the head of this page. The rest are the table's own field values and reasons, this page's headings, test strings named as guards, or the commission documents of Part E (Alabama's minutes, Washington's and Idaho's notices, Rocky Mountain Power's application), which are not SEC text.
  - 16 were not the documents' words (3 found first in the Known limits list, 13 among the 124 found in no document), each now corrected where it stands: a footnote mark kept as part of the words ("Eligible as Studied Load(3) ~4 GWs", "Expected Batch Zero large load demand(1) ..."); a comma added or dropped (FirstEnergy's "by 2035 up 32% since 1Q26" and "through 2033, with over 2GWs"); words left out with no "..." (DTE's "CCGT (CCS capable) developments"); a sign or word changed ("6+ GW of expected data center growth", CMS's "more than 1 GW of incremental load growth", "100 MW signed YTD" with no "~"); an abbreviation put inside the marks (Evergy's "secured under Electric Service Agreements", DTE's "Michigan Public Service Commission (MPSC) ... 1 gigawatt (GW)", Alliant's and PPL's company names); DTE's "Google 1.0 GW (approved and in plan)", whose words stood in another order; and three slides whose columns run together, quoted as if they ran on (Oncor's "Facilities in queue range in ... size from 300 MW to 2.6 GW", five places, and "Electrification effort projected ... to increase demand ~4x to more ... than 26 GW by 2040"; NextEra's "15 ... GW of large load hubs"). Every figure stands as the document gives it.

## 20:26 UTC

- **C940-307, eye read 105 (table133, seed 94105; `runs/c940/eye105/`): no mend.**
  - Kept rows: 49 of 60 right; 6 Known limits, each listed (CMS's chart, Oncor's "15 GW 25 GW" chart, Oncor's 2.6 GW "in 2023" of 2 April 2024, WEC's Port Washington and Cloverleaf copies with no state, DTE's 3-4 GW); 5 not sure (Q4 three, Q6 two). Every verdict agrees with the row's settled one. Right, read in full: MDU's amendment "increasing the service provided from 225 MW to 350 MW", the 350 MW under agreement, ND (the 225 MW is the earlier value, not a row); Black Hills's Wyoming Electric customer "seeking to construct a 1.8 GW data center", asked, WY; Evergy's "projected peak steady state load of approximately 2,600 MWs" under ESAs, under agreement, no state (Evergy's companies are in Kansas and Missouri, EIA-861).
  - Dropped sentences: 60 of 60 right. CenterPoint's table line "Highlights over 17 gigawatts of Batch Zero submissions" (28 July 2026) gives no row, and its release sentence "submitted over 17 gigawatts of large load projects" does (as C940-296); its chart of Houston's sectors and peaks (24 July 2025) is not large load.

## 20:24 UTC

- **C940-306, two probes on table133: no mend.**
  - An earlier value taken as a row by the generic reader (`runs/c940/compare_scan.py`, `runs/c940/probe_ns/compare_scan.out`): of its 751 rows, the figure stands after a word of comparison ("vs.", "compared to", "up from", "from", "since ... (") or before "to" and a figure in 1 only: Ameren Missouri's IRP, "5 to 6 GW by 2035, and 6 to 9 GW by 2045", a range, whose three rows each take the upper figure with its own year (3.9, 6 and 9 GW). No earlier value is a row.
  - State against grid, each pair of the 969 figures (`runs/c940/probe_ns/state_grid.out`): every pair is a grid the state's companies belong to. The one that looks odd, Kentucky in PJM, is Kentucky Power's 1,000 MW (AEP, 28 October 2026), a PJM company. MDU's rows in North and South Dakota name a grid only where the sentence names one (MISO, 17): MDU has three balancing authorities in EIA-861 (MISO, SWPP, WACM), so the other 33 name none.

## 20:23 UTC

- **C940-305, eye read 104 (table133, seed 94104; `runs/c940/eye104/`) and chain 900's other readers' figures of an earlier date: no mend.**
  - Kept rows: 51 of 60 right; 5 Known limits, each listed (WEC's Port Washington and I-94 copies with no state, ERCOT's Batch Zero classes, CMS's "(In Plan) 900 MW" chart column, FPL's 8 GW with no state); 4 not sure (Q4 three, Q6 one). Every verdict agrees with the row's settled one. Right, read in full: Ameren Missouri's IRP, "approximately 2.9 to 3.9 gigawatts ... by 2030", not stated; PPL's "approximately 4 GW of additional peak demand through 2032" for projects "with a probability of success of 50% or greater", not stated; Portland General's "five contracts with data center customers for 430 MW", under agreement, OR.
  - Dropped sentences: 60 of 60 right. PPL's "If all 13 GW come online, PPL estimates a 6 GW generation shortfall" is a supposition and a shortfall of generation; PG&E's "Incremental Load 1,000 MW" is a modelling example.
  - After mend 133, chain 900's Exelon and NorthWestern readers' rows were read for a figure of an earlier date (`as of`, `from`, `vs.` in the measure). Two Exelon measures name an earlier quarter, and both stand: the deck of 1 May 2025, "Q4 pipeline of 17+ GW(1) of anticipated large load remains robust", restates the figure as still current; the deck of 6 May 2026's note, "Committed data center pipeline of ~18 GW (excludes 1 GW of other large load projects) with ~45% secured with TSAs as of Q4 2025 call", gives it as the reference it reports against. Neither compares it with a later value. NorthWestern's "beginning in late 2027, or earlier" is a service date.

## 20:22 UTC

- **C940-304, eye read 103: chain 900's FirstEnergy and PG&E rows checked until now only against their cells; mend 133; table133 written** (table132; `runs/c940/eye103/kept_c900.csv`, drawn by `runs/c940/eye_c900.py --cells-only`, seed 94103: 60 of the 124 such rows):
  - 59 of 60 right against the deck's own text: FirstEnergy's state table (contracted under agreement, pipeline asked, each state's column its state) and PG&E's stage labels; the April 2026 deck's December 2025 column (C27) and the October 2025 deck's June 2025 column (C33) are rows with their own period, as the method note says of a deck's quarter before. FirstEnergy's "2025-2029 plan includes 2.6GW of active or contracted demand" (23 April 2025) reads under agreement by "contracted" on the fixed list, its words kept, as eye read 19 found.
  - 1 not right (C32): FirstEnergy's deck of 30 July 2025, "Contracted demand in 2029F increased by ~25% since February 2025 (2,695 MW vs. 2,190 MW)", gave the 2,190 MW a row. It is the earlier value the deck compares with, which rule 2 leaves out ("11,130 MW vs. 6,115 MW" is the rule's own example, and the 6,115 MW was a row too). Chain 900's FirstEnergy reader had three such measures, each marked "(as the deck of ... states it)": the 2,190 and 6,115 MW of February 2025 and the "70+ GW at 12/31/24" of the deck of 23 April 2025. Each was dated by the later deck's quarter.
  - **Mend 133** (`runs/c925/build_table.py`, `fe_rows`): a measure of chain 900's FirstEnergy reader that a later deck states of an earlier date is left out, "an earlier value the filing compares with (chain 900's reader)", and listed in `not_taken.csv`. Test `TestMendHundredThirtyThree` fails before and passes after; mend 59's test no longer expects the 6,115 MW, and chain 925's count of chain 900's readers' rows goes from 179 to 176 (`tests/test_session24115_c925_table.py`), each line saying why. 341 tests pass; tree tests 40 passed, 6 skipped.
  - **table133**, under `lock.py run` at 20:19 UTC: 988 rows; 969 figures (asked 358, in study 45, under agreement 369, in service 27, not stated 170) and 19 "none named"; 751 found again; validator PASS; sha256 56bd83c781103cc981ff0ec302aa19caf1b5b50ff128da55107233a2b5ded0c7. Against table132: those 3 rows gone, none new, no field of the other 988 changed (`runs/c940/probe_ns/diff_132_133.out`, `diff_fields_132_133.out`); `not_taken.csv` gains the 3. Part D: FirstEnergy's rows 178 to 175, its first figure and every quarter's largest figure as before (each stage's largest is the deck's own value: 80 GW, 2,695 MW, 11,130 MW); Parts E and F as before. The settled verdicts stand (750 rows; the 3 are chain 900's). The main checkout's status is unchanged.

## 20:15 UTC

- **C940-303, eye reads 101 and 102 (table132; `runs/c940/eye101/`, seed 94101, and `runs/c940/eye102/`, the rows one eye read alone had judged); a correction to C940-301.**
  - Correction: C940-301 said every row had been read at least twice. It was not so: the count split each read on spaces, and "known limits" and "not sure" hold one, so 21 rows read once (20 Known limits, 1 not sure) counted as read twice, and eye read 100's draw left them out. `sample_eye.py` and `review_counts.py` now count the reads by their labels (eyeN:).
  - Eye read 101, a fresh draw: kept rows 50 of 60 right; 6 Known limits, each listed (WEC's Cloverleaf and Port Washington copies with no state, ERCOT's Batch Zero classes, Oncor's 24 GW of Permian demand, DTE's 3-4 GW, NextEra's 15 GW of large load hubs reading VA from elsewhere on the slide); 4 not sure (Q4 three, Q5 one). Right, read in full: Exelon's timeline slide of 30 July 2026, "IL: Tract plans for 1GW Data Center", not stated, IL; Otter Tail's "added new load" of 100 MW (3 May 2022), not stated; Oncor's "approximately 27 gigawatts of base load" within 44 GW of requests, asked. Dropped sentences: 60 of 60 right.
  - Eye read 102, the 19 rows still read once (eye read 101 drew the other two): 18 Known limits, each listed, and 1 not sure (Q4); all 19 agree with the earlier read. Dropped sentences: 60 of 60 right; FirstEnergy's slide "WV data center demand (contracted + pipeline) increased to 4.3 GW" is two stages, and the same 4.3 GW is a row from its release's sentence (as C940-141 found).
  - Settled on table132: 750 rows, each now read at least twice: 591 right (78.8%), 112 Known limits, 47 not sure, none not right.

## 20:11 UTC

- **C940-302, every sentence of the extract that gives no row, against the eye reads' draws (`runs/c940/dropped_coverage.py`, `runs/c940/probe_ns/dropped_coverage.out`; table132): all read.** Of the extract's 967 sentences, 580 give no row of the generic reader; eye reads drew 579 of them. The one never drawn, Sempra's release of 6 August 2026 ("ERCOT endorsed a series of high-voltage transmission projects ... supporting approximately 16 GW of new electric demand"), entered the extract with mend 126 and was read when mend 128 left it out as what transmission can carry (C940-276).

## 20:09 UTC

- **C940-301, eye read 100: a blind second read of the 102 rows only one eye read had judged (table132; `runs/c940/eye100/`, drawn by `sample_eye.py --reads-once` against `runs/c940/settled_verdicts_at_eye100.csv`, judged before the earlier verdicts were looked at).**
  - Kept rows: 94 of 102 right; 4 Known limits; 4 not sure (Q4 three, Q6 one). The second read agrees with the first on 98 of 102.
  - The 4 that differ are each a listed Known limit the one earlier read had called right: WEC's Microsoft 500 MW (K50, eye read 94); DTE's 4 GW of "3-4 GW" (K54, eye read 98); WEC Energy Group's copy of the Port Washington site with no state (K65, eye read 68); CenterPoint's deck of 23 October 2025, "Interconnection requests of nearly 60GWs", which names no state (K90, eye read 66). Each is settled a Known limit (`settle_hand.py`).
  - Right, read in full: DTE's "~3 GW data center opportunities provide upside to plan" and "6 GW pipeline provides additional capital opportunity" (5 December 2025); FirstEnergy's "additional interest of 6+ GWs not yet in pipeline", asked; Oncor's "8 GW of existing interconnected large load that is ramping up", in service; ComEd's "New TSAs of 6.5+ GW", IL. CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements" stays not stated: the agreements are counted, not said to cover the 200 MW.
  - Dropped sentences: 60 of 60 right. FirstEnergy's "YE25: +5.0 GW vs." is a change; AEP's "New load of 150 MW or more/100 MW for individual site" a tariff's threshold; PPL's joint venture's "land sites capable of supporting 8 GW to 14 GW of new generation capacity" generation.
  - Settled on table132: 750 rows, every one now read at least twice; 591 right (78.8%), 112 Known limits, 47 not sure.

## 20:07 UTC

- **C940-300, the table's edges (`runs/c940/outlier_scan.py`, `runs/c940/probe_ns/outlier_scan.out`; table132): no mend.**
  - Every figure's MW matches its value and unit as written (MW or GW): no unit misread.
  - The smallest and largest of each status are as their documents give them. Smallest: NorthWestern's "Phase 1 need of 5 megawatts", asked; Oncor's "Government: 4 requests totaling to 14MW" (two decks); ALLETE's 10 MW for ST Paper, under agreement; ConEd's 47 MW, not stated; FirstEnergy's "2024 Data Center Peak load 30MW", in service. Largest: Oncor's queue (298 GW), FirstEnergy's 117 GW of load studies, AEP's 84 GW "contracted loa", Oncor's 122 GW of forecast data (not stated, mend 52) and its 10 GW "already energized".
  - Service years before the filing year or more than 15 years after: four, each as written. Ameren's "by 2045" (two filings) and Sempra's 26 GW "by 2040" are the documents' own years; Oncor's 2.6 GW "in 2023" is the Known limit of its slide of 2 April 2024.

## 20:06 UTC

- **C940-299, eye read 99: the 45 rows of the generic reader no eye read had judged (table131; `runs/c940/eye99/`, drawn by `sample_eye.py --exclude-settled`); the settled verdicts again, on table132.**
  - Kept rows: 29 of 45 right; 14 Known limits, each in the list: DTE's 3-4 GW (K1, K16, K40); ERCOT's Batch Zero classes (K3, K18, K38); CenterPoint's chart of cumulative energization (K4) and its Houston deck's "7.5GWs 50% load growth" (K31); WEC's I-94 copy with no state (K9) and its Microsoft 500 MW (K27); Oncor's 24 GW in the Permian Basin (K39); the merger deck's 130+ GW with VA (K42) and named to FPL (K44); Sempra's copy of Oncor's 137 GW (K45). 1 not sure, Q4 (K2). 1 not right on table131: FirstEnergy's WV 6 GW had no state (K10), mended by mend 132 (C940-298).
  - Right, read in full: AEP's "56 GW of incremental load by 2030, up from 28 GW in October, all backed by signed agreements" (K5); Black Hills's "Progressing toward completion of multiple definitive agreements for a 1.8 GW data center project in Wyoming", asked (K8); PPL's 12.8 GW of data centers in LG&E's and KU's territories, KY (K29); Oncor's "Utility + Government 4 GW" (K30, C940-282).
  - Dropped sentences: 60 of 60 right. PSEG's "Capacity uprate potential at Salem of nearly 200 MW total (~112 MW PSEG share)" is generation (D9, D26); AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (1 August 2024) is power sold (D25); CenterPoint's "~14GWs" is a row from another sentence of the filing (D60).
  - Settled verdicts on table132 (`settle_verdicts.py` fixed): the check that a verdict's row is unchanged compared the draw's copy of the owner field, cut to 30 characters, as if the field had changed. 28 more verdicts count now (rows marked another body's or another company's, and the like); "row changed since" falls from 58 to 30.
  - Of the generic reader's 751 rows, 750 now have one verdict: 595 right (79.3%), 108 Known limits, 47 not sure (Q4 42, Q6 4, Q5 1). The 751st is the WV 6 GW, read and mended.
  - Two more rows settled by hand, the merger slide's 132 GW and 21 GW in Dominion's copy. Eye reads 56, 57, 75 and 76 called its template text ("Level 1: Keep bold and remove bullet ...") a Known limit, but the list does not hold it, and both rows read right since mend 116: right. C940-263's count of "the merger deck's template text 3" among the Known limits is corrected by this.
  - Every agreed Known-limits verdict (50 rows) names a kind the list holds, except WEC's copies of Cloverleaf Infrastructure's 1,000 MW campus with no state (4 rows), which is added now to the list's item on a place named only by its city.

## 20:03 UTC

- **C940-298, mend 132 and table132 written (eye read 99's K10, the rows no eye read had judged; `runs/c940/code_lead_scan.py`, `runs/c940/probe_ns/code_lead_scan.out`).** FirstEnergy's "WV Pipeline demand increased ~6x to ~6 GW" (27 October 2026), a row since mend 131, had no state: the reader does not read a postal code as a state, because a code may belong to another figure or a company name (C940-139).
  - Scan: of the rows with no state, 10 have a state's postal code in the figure's own bullet. 9 are right with none: "Dominion VA" (a company name, VA and NC) in five rows of the merger deck, and FirstEnergy's slides listing several states ("OH PA MD WV NJ"). Only the 6 GW's bullet begins with one state's code and names no other.
  - **Mend 132:** a figure whose own bullet begins with one state's postal code, followed by a word, and names no other code takes that state (basis "the figure's bullet begins with the state's postal code"). It applies only where the sentence names no state in words and no state commission.
  - Test: `TestMendHundredThirtyTwo`, two tests: FirstEnergy's 6 GW reads WV; guard, the same deck's 7.9 GW of contracted demand beside "OH PA MD WV NJ" keeps no state. The first fails on the reader before the mend and passes after. 340 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table132, written under the data lock at 20:02 UTC: 991 rows, 972 figures (asked 359, in study 46, under agreement 370, in service 27, not stated 170; plus 19 none named); all 751 found again; validator PASS; sha256 a04e0fd718b53b0c5d8fa2221c1d46bcbb747b4f77f51f63000fd5b183beb4f5. Against table131 one field changed, that row's state; the figures not taken are the same. The main checkout's status is unchanged.
  - The Known limit on a next bullet naming generation (FirstEnergy's 6 GW) now says it was mended by mend 131, and its state by mend 132.

## 19:58 UTC

- **C940-297, one verdict for each kept row the eye reads drew, on table131 (`runs/c940/verdict_conflicts.py`, `runs/c940/settle_verdicts.py`, `runs/c940/settle_hand.py`; `runs/c940/probe_ns/verdict_conflicts.out`, `settle_verdicts131.out`; `docs/state/c940/settled_verdicts.csv`): eye reads 56 to 98 (42 of them; eye read 58 kept no copy of its draw) drew 724 distinct rows, and 101 were judged differently from one read to another.**
  - A verdict counts for a row of table131 only where the row it judged has the same fields now: 58 verdicts were given to rows a mend has since changed, and 9 to rows no longer in the table. That leaves 706 rows of table131 with a verdict.
  - Of these, 92 differ between reads. Each is settled by the Known limits list and the open questions as they stand (`settle_hand.py`, one reason a group). 16 more rows whose reads agreed were judged right before Q4 or Q6 was raised, and are settled not sure.
  - Settled: 566 right (80.2%), 94 Known limits, 46 not sure (Q4 41, Q6 4, Q5 1), none not right. Each eye read's own count stands as written; the settled file is the one count of table131's drawn rows.
  - Why they differed. Most of the drift is in reading, not in the table:
    - Q4 and Q6 were raised partway (eye reads 88 and 74): NorthWestern's development agreements and AES's 310 MW were called right before.
    - The same slide fault was called right in one read and a Known limit in another: WEC's copies with no state; NorthWestern's slides naming no state; CMS's charts; Oncor's charts of 3 March 2025 and 2 April 2024; ERCOT's Batch Zero base load read asked; WEC's footnotes naming Microsoft and Oracle.
  - Corrections to earlier eye reads, which called these "Known limits, each listed" though the list did not hold them:
    - Oncor's 5.2 GW of medium load forecast data, not stated since mend 52 (eye reads 76, 90 and 96): right, by the method.
    - DTE's 5-6 GW range kept at its top (eye reads 93 and 96): right; a range keeps its upper figure and says so, a rule and not a limit. CMS's "ranges at their top" (eye reads 93, 95, 97) stay Known limits as CMS's pipeline chart, which the list holds.
    - FirstEnergy's 14,365 MW (eye reads 73, 94, 96 and 97, C940-72): a limit the list did not hold. It is added now: a figure right after a legend of two stage labels is not stated, though the deck's bars say pipeline.
    - Wisconsin Electric's copy of 3 August 2026 (1,300 MW) takes WI as the filer; eye read 93's "no state" did not fit it: right.
  - The method note's section on how often the reading is right now gives the settled count after the 19 draws' paragraph.

## 19:54 UTC

- **C940-296, eye read 98 on table131 (seed 94098, `runs/c940/eye98/`): no mend.** The verdicts earlier eye reads gave the same rows are now listed beside each draw (`runs/c940/past_verdicts.py`); a row given two verdicts before now takes the one the Known limits list holds.
  - Kept rows: 51 of 60 right; 6 Known limits, each listed: WEC's Vantage copies with no state (K1, K37); WEC's footnote "Includes Microsoft/SE WI 3,200 MW" (K8, C940-288); Oncor's request chart of 3 March 2025 (K35); CMS's "(In Plan) 900 MW" chart column (K36); a NorthWestern slide naming no state (K44). 3 not sure, Q4 (K10, K18, K53).
  - Right, read in full: DTE's "Additional Pipeline ~5 GW (upside to plan)" of 15 May 2026, asked (K20); PPL's "8.5 GW under construction", PA (K14); AEP Ohio's "initial 800 MWs of load", asked as the Piketon ruling (K29).
  - Dropped sentences: 60 of 60 right. PNM's "Two 150 MW ESAs" and "three ESAs of 100 MW, 100 MW, and 50 MW" are energy storage agreements (D9, D33); CenterPoint's "~61GW" has no label in the text (D30, as C940-135); CenterPoint's "over 17 gigawatts of Batch Zero submissions" (28 July 2026), NextEra's 130+ GW and FirstEnergy's 2.6 GW are rows from another sentence or reader of the same filing (D35, D23, D37).

## 19:50 UTC

- **C940-295, every row that differs between table113 (whose rows were all read whole, C940-175 and C940-176) and table131 (`runs/c940/diff_tables.py`, `runs/c940/diff_fields.py`; `runs/c940/probe_ns/diff113_131.out`, `diff_fields_113_131.out`, `diff_fields_113_131_substantive.out`): no mend.**
  - 5 rows gone, 22 new, and of the 969 rows in both, 239 with a column changed. 221 of those changes only fill in the accession, and 23 the parties and utility basis, of chain 900's readers' rows ("Exelon" to "Exelon Corp", "Mid-Atlantic" to "Exelon Corp (Mid-Atlantic)", mend 122).
  - 19 rows changed in class, stage, kind, owner, qualifier or state basis, each by a mend this review records: AES's 310 MW and 2.1 GW under "signed 6.8 GW of new contracts" (mend 117); Sempra's 26 GW of 2 April 2024 (mend 129) and its 2.6 GW's stage words; the merger slide's 132 GW and 21 GW, another body's (mend 116); DTE's 4 GW of "3-4 GW", whose stage word moved to "discussions" (the Known limit on a range's upper figure); Ameren's ranges of 28 September 2026, now with the qualifier "the upper figure taken"; Black Hills's option to 75 MW (mend 114); Exelon's 17 GW of 12 February 2025, asked (mend 120); PPL's 2.3 GW, whose state now comes from the companies named together.
  - The 22 new rows are mends 117 to 131's, each read when made, and two read now: CMS's "105 MW of new or expanding load - estimated to create ~4,000 jobs" (3 February 2022), not stated, MI; PG&E's "Energized first 40 MW data center under historic San Jose Implementation Agreement" (12 February 2026), in service, CA. Both right.

## 19:49 UTC

- **C940-294, eye read 97 on table131 (seed 94097, `runs/c940/eye97/`): no mend.**
  - Kept rows: 42 of 60 right; 13 Known limits, each listed: DTE's "additional 3-4 GW" whose 4 GW takes the bullet's stage (K9, K38); WEC's copies with no state (Vantage K10, K39, K43; Cloverleaf K59); CMS's ranges at their top (K16, K40) and "450 MW Online" (K51); FirstEnergy's 14,365 MW (K21); Oncor's slide of 2 April 2024, "Facilities in queue range in ... size from 300 MW to 2.6 GW" (K24); CenterPoint's chart of cumulative energization (K32); WEC's Microsoft 500 MW (K17, C940-288). 5 not sure, Q4 (K1, K30, K46, K49, K58).
  - Right, read in full: FirstEnergy's "7.9 gigawatts of contracted demand from large-load customers" (K34); AES's "in advanced negotiations for up to another 3 GW over the next 12 months", asked (K18); PPL's "11.4 GW under signed electric service agreements", PA (K55).
  - Dropped sentences: 60 of 60 right. FirstEnergy's "+500 MW since 1Q26 +1,350 MW since 1Q26" (1 June 2026) are changes (D38); AES's "approximately 2 GW of other innovative structures with various customers on a bilateral basis" is power sold (D3).

## 19:48 UTC

- **C940-293, figures dropped for any reason that no document of the same company and day keeps, with load and stage words in the 60 characters before and no resource word within 60 characters (`runs/c940/anydrop_near_scan.py`, `runs/c940/probe_ns/anydrop_near_scan.out`; table131): no mend.**
  - 51, each left out by a rule the method note gives: 23 thresholds (FirstEnergy's "Load study requests of 500MW+", Ameren Missouri's "customers requesting 75 MWs or more", Oncor's "requests over 100MW"); 8 sensitivities (PG&E's "1 GW = 1%-2% Electric Bill Reduction"); 11 earlier values a filing compares with (Black Hills's "previously disclosed pipeline of more than 1 GW", Exelon's "from 6+ GW to 17+ GW", FirstEnergy's "(12.9 GW)", "(4.1 GW)" and "(2.9 GW)", Oncor's chart's earlier quarter); 5 totals of two stages (FirstEnergy's "Total contracted and pipeline demand of 1.8 GW", "Total (pipeline + contracted) data center demand of 24.8 GW", the 27 GW total); FirstEnergy's "Notable Increases vs. 1Q26", whose "+2,475 MW" and "+1,550 MW" are increases (read as two stages, left out either way); PG&E's "Increased by 100 MWs during Q3", a change; Exelon's storage of 30 October 2026 (500 MW, 1.5-3.5 GW); NiSource's option to halve its contract.

## 19:47 UTC

- **C940-292, figures dropped with "no load word beside the figure" that no document of the same company and day keeps, with load and stage words in the 200 characters before (`runs/c940/noloadword_far_scan.py`, `runs/c940/probe_ns/noloadword_far_scan.out`; table131): no mend.**
  - Why: PSE&G's slides (C940-291) lost their 9,400 MW to another column's words; the release kept it. This probe asks whether any figure is lost that way with no other copy.
  - 23, all right to leave out: Edison's utility-owned storage ("SCE commissioned ~310 MW and commissioning additional ~225 MW", nine decks); DTE's "~800 MW ... of renewables per year"; CMS's Voluntary Green Pricing Program "to >690 MW"; Exelon's storage "500 MW Not included in plan"; NorthWestern's Colstrip shares "222 MW 222 MW 370 MW" (six); FirstEnergy's "Notable Increases vs. 1Q26: MD Contracted +1,365 MW", a change; PNM's "100 MW solar PPA and three ESAs of 100 MW, 100 MW, and 50 MW", energy storage agreements; and "2025 MWs" in PG&E's deck, a year.

## 19:46 UTC

- **C940-291, eye read 96 on table131 (seed 94096, `runs/c940/eye96/`): no mend; one Known limit extended.**
  - Kept rows: 48 of 60 right; 8 Known limits, each listed: WEC's I-94 corridor with no state (K24); DTE's 5-6 GW range at its top (K29, K40); CenterPoint's chart of cumulative energization (K39); WEC's "Oracle 1,300 MW", a data-center company named without "data center" (K41, C940-288); Oncor's medium load forecast (K45); CMS's 4-5 GW at its top (K46); FirstEnergy's 14,365 MW (K47). 4 not sure: Q4 (K12, K13, K43) and Q6, AES's "310 MW of retail supply to support data centers throughout Ohio" (K3).
  - Right, read in full: AEP Texas's "signed Letters of Agreement for an incremental 36 gigawatts of load by 2030", under agreement (K48); FirstEnergy's "Advancing discussions with 3 GW of potential load", asked, WV (K14); Oncor's chart, 21 GW of studied load in Q3-2026, in study (K6).
  - Dropped sentences: 59 of 60 right, 1 Known limit: PSE&G's slides of 5 August 2025 run two columns together ("PSE&G large load inquires for new service connections rose to more than • CIP minimizes margin volatility ... regardless of the 9,400 megawatts as of June 30, 2025"), so the slides' 9,400 MW has no load word beside it and is dropped; the release of the same day gives it as a row (D2). Added to the Known limit on slides whose text runs together. PG&E's "10 GW data center pipeline" (31 July 2025) is a row from the release of that day (D9); the rest are chain 900's readers' rows, repeats, generation and thresholds.

## 19:45 UTC

- **C940-290, rows with no state whose sentence names one state, again on table131 (`runs/c940/nostate_onestate.py`, `runs/c940/probe_ns/nostate_onestate131.out`): no mend.**
  - 23 distinct of 264 rows with no state (the first run, `runs/c940/nostate_onestate.out`, had 31 of 385). Gone since: MDU's, PPL's, Black Hills's and three of WEC's, now with their state.
  - New on the list, each right or already decided: Alliant's 3.4 GW of 1 May 2026, whose sentence's "Iowa" is the 370 MW's ("the state named is another figure's"); FirstEnergy's "Data Center demand in the pipeline continues to increase; 11+ GWs beyond 2029" (30 July 2025), the slide's Pennsylvania another bullet's, so no state since mend 105 (the correction to C940-153); FirstEnergy's "Up to 5.6 GW" of 1 June 2026 after "Ohio: On May 22, filed Three-Year Rate Plan" (mend 105).
  - The rest as before: AEP's "six GW of signed load agreements during the second quarter, primarily in Texas" ("primarily" is not one state); Wisconsin, Idaho and Washington only in "Wisconsin Power and Light", "Idaho Power" and "Port Washington".

## 19:44 UTC

- **C940-289, eye read 95 on table131 (seed 94095, `runs/c940/eye95/`): no mend.**
  - Kept rows: 54 of 60 right; 3 Known limits, each listed: WEC's copy of Vantage's campus with no state (K7); Oncor's "15 GW 25 GW interconnection and premise count" (K21); CMS's "1½ - 2 GW" at its top (K22). 3 not sure: Q4 (K6, K37) and Q6, AES's 310 MW retail supply agreement (K33).
  - Right, read in full: ComEd's "New TSAs of 6.5+ GW", under agreement, IL (K8, K12); CenterPoint's "2030E load growth totals 14 GWs", not stated (K34); Avista's developer "seeking an initial load demand of 125 MW starting in 2029, with a pathway to expand to 500 MW by 2032", both asked (K17, K60); FirstEnergy's release of 28 July 2026, "West Virginia demand up 137% to 4.3 GW", not stated, as C940-225 decided, while the deck's "(contracted + pipeline) increased to 4.3 GW" is dropped as two stages (K27, D8).
  - Dropped sentences: 59 of 60 right, 1 Known limit: ConEd's Etihad Park, 6 to 50 MW (D38, listed). FirstEnergy's 11.7, 3.8 and 38 GW of 22 October 2025, Exelon's 6 GW of 1 August 2024 and PG&E's pipeline stages of 13 February 2025 are rows of chain 900's readers (D18, D39, D52).

## 19:43 UTC

- **C940-288, rows whose kind reads "data centers not named" beside a data-center company's name (`runs/c940/dc_company_kind_scan.py`, `runs/c940/probe_ns/dc_company_kind_scan.out`; table131): no mend, a Known limit.**
  - Why: eye read 94's K53, WEC's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth" (6 November 2026), whose 1,300 MW reads large load with data centers not named.
  - 14 rows. 6 are right as they stand: WEC's 1,800 MW whose footnote says it "Does not include incremental sales or load growth from Vantage development" (2), the "400 MW of additional growth" (2) and the 4.9 GW total (2).
  - 8 name a company that builds or runs data centers, without the words "data center": Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026); WEC's "Demand Update Based on Microsoft's new update in January 2026: Adding 500 MW of new customer demand" (3 decks); WEC's "Microsoft/SE WI 3,200 MW" and "Oracle 1,300 MW" (2 decks each). The kind is a reading of words, and the reader keeps no list of companies, so these read "data centers not named". A Known limit; a list of companies would be a judgment the filings do not make.

## 19:42 UTC

- **C940-287, eye read 94 on table131 (seed 94094, `runs/c940/eye94/`): no mend.**
  - Kept rows: 54 of 60 right; 3 Known limits, each listed: NextEra's 15 GW of large load hubs with VA from elsewhere on the slide (K18); WEC's copy of Vantage's site with no state (K40); FirstEnergy's 14,365 MW (K58, C940-72). 3 not sure, Q4 (K11, K17, K32).
  - Right, read in full: AEP Ohio's 10-Q of 28 October 2026, "The initial 800 MWs of load is expected to be served utilizing existing transmission capacity", after "a proposed 10.4 GW data center campus in Piketon, Ohio": asked, as Samuel's ruling on "proposed" reads (K1); Pinnacle West's "~0.9 GW Currently Served", in service (K45); Exelon's "IL: Tract plans for 1GW Data Center", not stated, IL (K42).
  - Dropped sentences: 59 of 60 right, 1 Known limit: ConEd's "Etihad Park ... growing from 6 to 50 MW" (D57, listed). NorthWestern's "Signed third letter of intent with Quantica for a 500+ megawatt data center" repeats the deck's 500 MW row (D46).

## 19:41 UTC

- **C940-286, eye read 93, the first on table131 (seed 94093, `runs/c940/eye93/`), and three probes of words read across a bullet or a footnote mark: no mend.**
  - Kept rows: 49 of 60 right; 9 Known limits, each listed: WEC's copies with no state (Vantage's site K6, K54 and K58, Cloverleaf K16, the I-94 corridor K27); DTE's 5-6 GW range at its top (K19, K40); CMS's "1½ - 2 GW" at its top (K20); CenterPoint's chart of cumulative energization, labels and values apart (K26). 2 not sure, Q4 (K35, K49).
  - Dropped sentences: 60 of 60 right. CenterPoint's "(7) Represents ~14 GWs of new large load requests" of 28 July 2026 shows the reason "natural gas" from "Natural Gas businesses (6)" in the footnote before; read alone the sentence gives the 14 GW as asked, and the 14 GW is a row from the same deck (D32).
  - Probes (`runs/c940/notload_before_bullet_scan.py`, `notload_before_footnote_scan.py`, `notload_across_sep_scan.py`; outputs in `runs/c940/probe_ns/`): a figure dropped for a not-load word that stands before it with a bullet or a footnote mark between, the words from the mark on naming load. None is lost. The one figure the widest scan names, CMS's "storage deployment (IRP opportunity - 550 MW)" of 27 October 2022, is storage: the scan took " - " for a bullet.

## 19:37 UTC

- **C940-285, dropped figures with load and a stage before them and a not-load word after (`runs/c940/notload_after_scan.py`, `runs/c940/probe_ns/notload_after_scan.out`); mend 131; table131 written.**
  - Why: C940-284 found load dropped for "peak" in the words after it. This probe takes every figure dropped for a not-load word whose 70 characters before name load and a stage, and that is not a row of the same document: 18.
  - 17 are right: generation or resources after load words (Black Hills's "2.7 GW of resources", Xcel's "1,900 MW of proposed renewable generation to support the data center", PNM's solar PPAs, NextEra's "115+ GW of new generation"), ConEd's "20 MW of fast-charging capacity", DTE's "~1 GW of existing capacity", NiSource's option to halve its contract, NorthWestern's "131MW" gas project, Pinnacle West's "9.2GW 2026 System Peak" and ERCOT's 152 GW.
  - 1 was not right: FirstEnergy's deck of 27 October 2026, "WV Pipeline demand increased ~6x to ~6 GW ■ Expect order for WV Maidsville CCGT facility in 4Q26", dropped for "CCGT" in the next bullet. **Mend 131:** the six words read after a figure end at the next bullet. Trial: 1 row added (the 6 GW, asked), none gone or changed; one other drop's reason changed (CMS's 1 GW of 1 February 2024, still dropped). Test: `TestMendHundredThirtyOne` (fails before, passes after; guard: Xcel's 1,900 MW stays dropped "not load: renewable").
  - **Written** under `lock.py run` at 19:36 UTC: table131, 991 rows, 972 figures (asked 359, in study 46, under agreement 370, in service 27, not stated 170; 19 none named); all 751 of the generic reader's rows found again; validator PASS; the main checkout's status unchanged. 338 tests pass; tree tests 40 passed, 6 skipped.

## 19:33 UTC

- **C940-284, figures dropped as a peak (`runs/c940/peak_drop_scan.py`, `runs/c940/probe_ns/peak_drop_scan.out`; table130): no mend.**
  - Why: eye read 92's D52, Alliant's "Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand by 2030", was dropped for the word "peak" after the figure.
  - 51 distinct drops for a peak. 49 are peaks: system and record peaks (Black Hills's 439 MW and 379 MW, Oncor's 31 GW and 33.3 GW, Houston Electric's 21 GW), ERCOT's forecasts (152 GW, 150,000 MW, 159,000 MW), the Permian Basin's 26.4 GW, CenterPoint's peak-load slides and NorthWestern's "1400 MW Montana Peak Load + Planning Reserve".
  - 2 are load whose next words name a peak: Alliant's 3 GW (above) and Oncor's "Oncor received 457 LC&I requests totaling to 137 GW 4 Oncor's current peak demand is 31 GW" (3 March 2025). Each is a row from another sentence of the same exhibit ("3 gigawatts of contracted demand from data centers"; "137 GWs of potential load"), so the table loses nothing; a mend was not made for two drops with no effect.

## 19:32 UTC

- **C940-283, eye read 92 on table130 (seed 94092, `runs/c940/eye92/`): no mend.**
  - Kept rows: 48 of 60 right; 7 Known limits, each listed: Oncor's request chart of 3 March 2025, labels and values apart, whose 4 GW is "Oil + Gas" (K37); CMS's 4-5 GW range at its top (K39); CenterPoint's "Incremental Demand(4) ~5 GWs" with the stage of the figure before it (K41); WEC's copies of Vantage with no state (K49, K58); Oncor's "15 GW 25 GW interconnection and premise count" (K56); CMS's "~450 MW a Online" (K57). 5 not sure, Q4 (K5, K9, K10, K36, K45).
  - Right, read in full: DTE's "Executed agreement with Google to serve 1 GW data center ... contracts submitted to MPSC for approval", under agreement (K1); FirstEnergy's 13 GW, "for ~13GWs of data center demand in the pipeline" (K31); the merger slide's 132 GW, another body's since mend 116 (K54); NIPSCO's capacity commitment "increasing annually to 2,400 MW by the end of 2032" (K44).
  - Dropped sentences: 60 of 60 right. Alliant's "Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand by 2030" is dropped as a peak, but its 3 GW is a row from the same release (D52); Exelon's charts are chain 900's reader's (D6, D40); four Fortis sentences wait on Q7 (D7, D38, D46, D56).

## 19:31 UTC

- **C940-282, figures given more than once in a document whose copies read differently (`runs/c940/repeat_copies_scan.py`; `runs/c940/probe_ns/repeat_copies_scan.out`, `repeat_copies_conflict.out`; table130): no mend.**
  - Why: mend 130's row was the wrong one of two copies of the same figure. Each kept sentence was read alone, without the rule that keeps one copy of a figure a document repeats; then, for each figure the table keeps, its copies were compared.
  - 64 figures have copies that differ in class or kind. In 59 the difference is only how the kind is worded (data centers named in the words before or after, or "large load"), with the same class, and the kept copy is the one that gives the stage.
  - The other 5: Ameren's 2.8 GW in its 10-Qs of 30 June and 30 September 2026 (one copy reads "not data centers" from the text before it; the kept copy reads large load); MDU's three 50 MW of its 10-Q of 31 March 2026 (all three are rows: online at Ellendale, the additional 50 MW there, and the ESA near Leola, SD); Oncor's 19 GW in Sempra's deck of 5 November 2026 (the deck's Batch Zero conditional load and its non-data-center requests; the requests are a row from the release of the same day); Oncor's 4 GW in that deck: "Utility + Government 4 GW" is a row and "Other ... 4 GW", a different label of the same chart, is dropped as its repeat. Known limits.

## 19:30 UTC

- **C940-281, eye read 91, the first on table130 (seed 94091, `runs/c940/eye91/`): no mend.**
  - Kept rows: 45 of 60 right; 9 Known limits, each listed: WEC's copies with no state (Vantage's campus K8 and K32, Cloverleaf K10, the I-94 corridor K47 and K49); FirstEnergy's ~4 GW, whose "negotiations" went to the 19 GW (K17, C940-280); the merger deck's 130+ GW (K34); CMS's chart, "~100 MWb signed in 2025" after "Corning Inc." (K42); Alliant's 900 MW ESA "for the QTS Madison site", a city only in a sentence naming IPL and WPL (K58). 6 not sure, Q4 (K16, K23, K35, K39, K55, K60).
  - Right, read in full: Kentucky Power's "amended agreement with TeraWulf Inc., for 1 GW of contracted demand" (K9); AEP Texas's "40 gigawatts of prospective load seeking consideration for participation in the Batch Zero process", asked (K15); Oncor's "~9 GW with technical studies validated by ERCOT", in study (K38); Black Hills's "prospective data center customer seeking to construct a 1.8 GW data center", asked, WY (K46).
  - Dropped sentences: 60 of 60 right. PG&E's slide of 25 July 2024, "Incremental Load 1,000 MW", is a worked example of what new load saves customers (D2); Exelon's "Excludes 1 GW of other large load projects" and "Committed data center project" 18 GW are rows of chain 900's Exelon reader (D4, D56).

## 19:28 UTC

- **C940-280, eye read 90 on table129 (seed 94090, `runs/c940/eye90/`); mend 130; table130 written at 19:27 UTC** (`runs/c940/probe_ns/diff129_130.out`):
  - Kept rows: 41 of 60 right; 13 Known limits, each listed (WEC's Port Washington and Cloverleaf copies, CMS's charts, CenterPoint's Houston deck and its "previously submitted studied load", the merger deck's 130+ GW, Oncor's medium load forecast, a NorthWestern slide, DTE's "3-4 GW"), one of them new, below; 5 not sure, Q4 (K2, K45, K50, K56, K58); 1 not right, mended.
  - Not right (K26): CenterPoint's deck of 27 October 2026 has "Eligible as Studied Load(3) ~2 GWs ... +2 GWs Distribution & lower voltage transmission growth" on its slide and, in its footnote, "2030E load growth totals 14 GWs comprised of 12 GWs of Batch Zero demand plus 2 GWs of distribution-level and lower (<75MW) transmission demand growth". The row was the footnote's 2 GW, asked from "eligible" of the 12 GW before it, and the slide's studied-load copy was dropped as its repeat.
  - Mend 130 (`runs/c925/large_load_rows.py`): demand at distribution level ("of distribution-level", "Distribution & lower") is not large load. table130 against table129: that row gives way to the slide's 2 GW, "Eligible as Studied Load", asked, with no state (the slide names none); nothing else changes. Not taken: both distribution copies, and Exelon's 150 MW of 1 May 2025 now with this reason in place of "storage" (still not taken). A test fails before the mend; its guard, the slide's 2 GW, passes before and after. 336 passed; tree tests 40 passed, 6 skipped.
  - New Known limit (K4): FirstEnergy's "Pipeline demand at 19 GW; in active contract negotiations with ~4 GW" (27 October 2026). The 19 GW reads asked with "negotiations", the ~4 GW's words: between two figures the words up to the last separator go to the earlier one, and the last separator here is "with". The class is right.
  - Dropped sentences: 60 of 60 right. NorthWestern's "proposed 500 megawatt project" quote is a row from the same release (D50); Oncor's note that "at least 38 GW" is "as of 2/20/2026" has its 38 GW as a row from the same filing (D13).
  - table130: 990 rows; 971 figures (asked 358, in study 46, under agreement 370, in service 27, not stated 170) and 19 "none named". All 750 found again; validator PASS; sha256 5931fb24... in `runs/c940/table130.sha256`; the main checkout unchanged. Parts D, E and F change only in their header lines.

## 19:24 UTC

- **C940-279, stages taken from the figure before across a bullet (`runs/c940/inherit_bullet_scan.py`, `runs/c940/probe_ns/inherit_bullet_scan.out`, table129): no mend.**
  - Of 70 rows whose stage comes from the figure before them, 9 (6 distinct) have a bullet mark between, one that begins another statement.
  - DTE's "3-4 GW" of 7 November 2025 and its five of 2026 (C940-277): the class asked is right in each. In the 2026 decks the words "discussions" are the bullet before's. Traced: "opportunities with hyperscalers" is set aside by the rule for "opportunities with a total of" (session 26023, T6 and T32), and the cut at "and" removes the rest of its bullet. A cut at the bullet mark was tried; it does not change these rows while that rule stands, so it was not kept. Known limits, with the cause.
  - Oncor's slides: "At least 38 GW of large load currently expected to be included in" the 2026 RTP (26 February 2026), asked, as the release of the same filing gives "38 gigawatts of large load interconnection requests" (its kind is already listed); "Includes 24 GW demand in the Permian Basin" under ERCOT's forecast (6 August 2024), marked another body's (right in C940-56; its kind is listed under Known limits); Oncor's Batch Zero "27 GW" base load, asked from "Eligible Load" (6 August 2026), as Oncor's text gives it.
  - The Known limit for slides whose text runs together no longer lists Sempra's 26 GW by 2040 (mend 129).

## 19:22 UTC

- **C940-278, eye read 89, the first on table129 (seed 94089, `runs/c940/eye89/`): no mend.**
  - Kept rows: 47 of 60 right; 9 Known limits: NorthWestern slides naming no state (K3, K40); CMS's chart, Corning's ~660 MW (K8); WEC's Port Washington copies (K16, K52) and I-94 corridor forecast (K50); Oncor's chart of non-data-center requests, asked with the next label's "Potential" (K36); CenterPoint's Houston deck (K55); the merger deck's "Large Load Pipeline" chart, Dominion VA's 51 GW by position with no state (K58). 4 not sure, Q4 (K1, K22, K29, K39).
  - Right, read in full: DTE's "3-4 GW of new load" of 5 December 2025 now with its own "opportunities" (K28, mend 129); FirstEnergy's EEI chart, "Over 7GWs of projected data center demand through 2033, with over 2GWs under agreement", the 2 GW under agreement (K23); Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion", asked, no state as it names Kansas and Missouri (K42).
  - Dropped sentences: 59 of 60 right; 1 Known limit, ConEd's list of commercial customers (Etihad Park's 6 to 50 MW, D57). PPL's "If all 13 GW come online" has its 13 GW from the release's sentence before (D8); PG&E's takeaways slide "10 GW data center pipeline" is a row from chain 900's table (D55).

## 19:20 UTC

- **C940-277, eye read 88 on table128 (seed 94088, `runs/c940/eye88/`); mend 129; table129 written at 19:19 UTC** (`runs/c940/cross_bullet_stage.py`, `runs/c940/probe_ns/cross_bullet_stage.out`, `diff128_129.out`):
  - Kept rows: 50 of 60 right; 7 Known limits: CenterPoint's Houston deck (K1), a NorthWestern slide naming no state (K8), WEC's copies of Vantage's Port Washington site (K27, K49), the merger deck's FPL 8 GW (K40), and DTE's "3-4 GW" twice (K10, K31, below); 3 not sure, Q4 (K12, K16) and Q5 (K17).
  - Dropped sentences: 60 of 60 right. Exelon's, PG&E's and FirstEnergy's slides of 30 July 2026, 13 February 2025 and 22 October 2025 give their figures through chain 900's readers (D3, D19, D60); TXNM's "three ESAs of 100 MW, 100 MW, and 50 MW" are energy storage agreements (D15).
  - K31, DTE's deck of 7 November 2025: "Multiple other co-locator opportunities for an additional 3-4 GW of new load" reads asked, with the stage words "queue" from "In MISO queue for additional CCGT", three bullets on. The class is right; the words are not.
  - Probe: rows whose stage words come after the figure across a bullet mark, 73 (27 distinct). NorthWestern's cards give each customer's "Agreement Status:" in a later bullet, and DTE's 1.4 GW of 30 October 2025 its "19-year power supply agreement" in the next one; both are the figure's own. One row takes another statement's class: Oncor's slide in Sempra's deck of 2 April 2024, "Electrification effort projected ... to increase demand ~4x to more ... than 26 GW by 2040", asked from "Home to robust data center pipeline", three bullets on.
  - Mend 129 (`runs/c925/large_load_rows.py`): words two bullets or more after a figure are not its own, unless the bullets between begin with a field's label. Two wider forms were tried and not kept: any bullet between (DTE's 1.4 GW then read asked, FirstEnergy's "1.5 GW to be contracted" under agreement, and Oncor's 27 GW of base load studied), and a bullet as the start of the later figure's words (Oncor's chart again).
  - table129 against table128: 8 rows change. Sempra's 26 GW reads not stated; its slide's "Facilities in queue range in ... size from 300 MW to 2.6 GW" takes its own "queue". DTE's "3-4 GW" of 7 November 2025 (K31) now reads "opportunities", its own word, through the figure before it; the five of 2026 take "discussions" from the bullet before in the same way, still not their own "opportunities"; the class stays asked (Known limits).
  - Tests: one fails before the mend; guards on NorthWestern's card and DTE's 1.4 GW pass before and after. 334 passed; tree tests 40 passed, 6 skipped.
  - table129: 990 rows; 971 figures (asked 358, in study 46, under agreement 370, in service 27, not stated 170) and 19 "none named". All 750 found again; validator PASS; sha256 0183211f... in `runs/c940/table129.sha256`; the main checkout unchanged. Part D: Sempra's first figure stays the 26 GW of 2 April 2024, now not stated. Part E unchanged.

## 19:09 UTC

- **C940-276, load words beside figures the extract never kept; mends 126 to 128; table128 written at 19:08 UTC** (`runs/c940/load_words_outside_scan.py`, `key_candidates.py`; `runs/c940/probe_ns/load_words_outside.out`, `load_words_candidates.out`, `key_candidates.out`, `interest_stage126.out`, `lowercase_lines.out`):
  - Why: C940-274 read figures whose key word comes after them. This reads figures followed within five words by "load" or "demand" that the extract never kept: 105 distinct sentences, 22 of them naming a peak, a record or system demand.
  - Most are not a large load: peaks, transmission demand contracted with BPA (Puget), base-load plants (PSEG; WEC's share of Weston 4), wholesale load rolling off (Xcel), Cooperative Energy's annual demand that Mississippi Power serves, thresholds and resource plans.
  - Mend 126 (`runs/c925/textutil.py`, the extract's key words): "data center" also as one word, and, only after a figure's unit, "of new or expanding load", "of potential load", "of new power demand" or "of new electric demand", and "of energy demand". The extract rebuilt for 7 parents from the saved text gains 10 sentences and loses none: CMS's "105 MW of new or expanding load - estimated to create ~4,000 jobs" (3 February 2022) and ">1,300 MW of new or expanding load since 2015" (25 July 2024); Oncor's "137 gigawatts of potential load active in its interconnection queue" in Sempra's release of 25 February 2025; AEP's "over 20 gigawatts of new power demand" (6 May and 9 June 2025) and "nearly 180 gigawatts of energy demand looking to connect to AEP's transmission system" (9 June 2025); Sempra's 16 GW (below); WEC's "1,800 MW of Additional Demand through 2029" beside "our datacenter in Mt." (decks of 4 April, 16 May and 25 June 2025).
  - Mend 127 (`runs/c925/large_load_rows.py`): AEP's 20 GW of 6 May 2025 took the stage "asked" from "the minority interest transmission transaction" in the sentence before. A financial interest is no longer a stage word; the row reads not stated. Of the rows staged by "interest", no other is a financial interest (4 rows).
  - Mend 128 (the same file): Sempra's release of 6 August 2026, "ERCOT endorsed a series of high-voltage transmission projects expected to require more than $7 billion of incremental investment, supporting approximately 16 GW of new electric demand". The 16 GW is now not taken, "what transmission can carry, not load", as the reader already did after "to enable" and "expected to support".
  - Each mend has a test that fails before it and a guard that passes before and after (6 tests). Chain 925's and 940's tests: 332 passed; tree tests 40 passed, 6 skipped.
  - table128: 990 rows, 9 more than table125. 971 figures (asked 359, in study 46, under agreement 370, in service 27, not stated 169) and 19 "none named". All 750 of the generic reader's rows found again; validator PASS; sha256 16b9349a... in `runs/c940/table128.sha256`. The main checkout's status was unchanged by the write.
  - Part D: CMS's first document naming a large load moves from its 10-K of 10 February 2022 to the release of 3 February 2022, and its first figure from 230 MW (2 February 2023) to that release's 105 MW. Sempra's asked figure for 2025Q1 (137 GW) now comes from Sempra's own release of 25 February 2025, not Oncor's of the same day. Part E unchanged.
  - Repeats: 18 rows of the generic reader repeat a figure in one document, from 15: each of WEC's three decks gives 1,800 MW twice, once "through 2029" and once in its sales growth forecast.
  - A sentence that runs on to a line beginning in lower case is cut there, so the line before is not its context: 3 sentences. Oncor's 137 GW in Sempra's release (kept, but read as Sempra's with no state; Oncor's own release of the same day is a row, TX) and 2 not kept: Cleco's 10-Q of 7 August 2026, the 430 MW (the next quarter's 10-Q is a row), and National Grid's 20-F of 29 May 2025, "Demand for data centre connections now totals 13.5 MW, the equivalent of connecting four Hinkley Point Cs to our network", in Britain. Known limits.

## 18:59 UTC

- **C940-275, eye read 87, the first on table125 (seed 94087, `runs/c940/eye87/`): no mend.**
  - Kept rows: 58 of 60 right; 2 Known limits: the merger deck's FPL 8 GW with no state (K23, C940-159) and a NorthWestern slide naming no state (K29).
  - Right, read in full: FirstEnergy's 10-K risk factor, "could be up to 5,575 MWs through 2029", not stated (K16). Avista's customer, "an initial load demand of 125 megawatts (MW) starting in 2029, with a pathway to expand to 500 MW by 2032", asked (K25). AEP's "incremental load is expected to grow to 63 GW by 2030", not stated (K51). AEP Texas's "36 GW all backed by signed letters of agreement", under agreement (K54).
  - Dropped sentences: 60 of 60 right. WEC's 2.6 GW of 1 April 2026 (slide 16) is the repeat of the same deck's "Demand Update" copy (slide 14), as mend 125 left it (D53). WEC's "500 MW or more of forecasted new load" is its tariff's threshold (D9).

## 18:57 UTC

- **C940-274, figures the extract never kept, read in the saved text; mend 125; table125 written at 18:56 UTC** (`runs/c940/key_after_scan.py`, `page_break_scan.py`, `runs/c940/probe_ns/key_after_scan.out`, `page_break_scan.out`, `econ_dev_load.out`, `empty_context124.out`):
  - Why: eye read 86's K56 (C940-273) has no state because the extract kept nothing before its sentence. The extract keeps the two sentences before a figure only inside one paragraph, and a paragraph ends at a line's end: 524 of its 1,383 sentences have nothing before them.
  - The saved text shows K56's companies: the paragraph before it ends "LG&E and KU expect to have the first unit, Brown 12, available in 2030 and the second unit, Mill Creek 6, available in 2031". Its Known limit now says so.
  - Figure sentences with a key word only in the sentence after: 145 (70 distinct). All are generation, storage, a backlog, a peak or a threshold, or are rows from another copy, apart from 1: NorthWestern's 10-Q of 31 July 2025, "a nonbinding letter of intent with Quantica Infrastructure ... Phase 1 need of 5 megawatts in 2026 with growth up to 500 megawatts", followed by "This is our third signed letter of intent for data center load growth". The release of the same day gives the 5 and 500 MW as rows; the 10-Q copy is missing.
  - Figure sentences cut by a page break from a key word on the page before: 5. Four are generation or a threshold. One is load: NiSource's 10-K of 11 February 2026, "... a capacity commitment beginning in 2027 and increasing annually to" / "42" / "Table of Contents" / ... / "2,400 MW by the end of 2032". The 10-Q of 29 October 2025 gives it as a row (under agreement), so NiSource's first figure is unchanged.
  - Figure sentences outside the extract beside "economic development load", "new customer demand" or "generation need": 15 distinct. Two are load:
    - PPL's release of 28 February 2025, "LG&E and KU currently are in discussions with a variety of businesses that, all total, in the coming years have the potential generation need of up to 8,000 megawatts". Its load word, "new economic development load", is only in the sentence after. Not mended; a new Known limit.
    - WEC's decks of 6 February, 2 March and 1 April 2026, "Adding 500 MW of new customer demand, bringing forecasted demand in I-94 corridor to 2.6 GW through 2030". **Mend 125.**
  - **Mend 125** (`runs/c925/textutil.py`): "MW of new customer demand" (or GW, megawatts, gigawatts) is a key word, only after a figure's unit. A first version without the unit also named NiSource's slide heading "Regulatory Programs and New Customer Demand" (7 November 2022) and a Sempra pay metric. That would have moved NiSource's first naming in Part D from 7 August 2024 to 7 November 2022, so it was narrowed.
  - The extract rebuilt from the saved text for WEC, Southern, NiSource and Sempra, with no request: 3 sentences added, none removed (`runs/c940/fromraw125.out`).
  - Rebuilding first with the default work list alone lost 211 sentences of Part B's and Part D's filings. That rebuild was put back from git at once. A rebuild from all three work lists (`runs/c940/worklist_all.csv`) gives the same sentences, and a table built from them is the same, rows and order. sec_fetch.py's usage now says so.
  - Table125: 981 rows, 3 more than table124. WEC's 500 MW in the three decks: not stated, WI from the slide's own label "Wisconsin Segment", data centers not named (Microsoft is named). The decks' 2.6 GW is now the copy on the same slide, with WI; the other slide's copy (no state, "Microsoft Data Center" after it) is its repeat by mend 102. So those 3 rows gain WI and read "data centers not named".
  - Part D: WEC's row count 99 to 102, by quarter unchanged. Part F: WEC's rows 99 to 102 (not stated 77 to 80). Part E unchanged. Coverage: WEC's line only.
  - 2 tests (WEC's sentence kept; the heading and pay metric not named, the guard; 1 fails before); 326 pass. Tree tests 40 passed, 6 skipped. 741 found again, 0 failed; validator PASS. Written under `lock.py run` at about 18:56 UTC (`runs/c940/write125.out`: sha256 a276b601...). The main checkout unchanged.
  - The method note's sentence rule says where a paragraph ends, and "On the table of mends 85 to 125, 962 figures" (`runs/c940/repeats_count125.out`: the same 15 and 27).

## 18:40 UTC

- **C940-273, eye read 86 (table124, seed 94086, `runs/c940/eye86/`): no mend; one new Known limit.**
  - Kept rows: 53 of 60 right; 6 Known limits; 1 not sure (AES's 310 MW, K30: Q6). The Known limits: WEC's Port Washington copies with no state (K7, K20, K52); a NorthWestern slide naming no state (K8); CMS's chart's unlabelled "~660 MW" (K54, listed in C940-225).
  - New Known limit (K56): PPL's release of 28 February 2025, "given the anticipated economic load growth increases by 2,000 megawatts between now and 2032, the companies plan to install 400 megawatts of battery energy storage at the Cane Run Generating Station". "The companies" are named only before the sentence, and the extract kept nothing before it, so the row is the parent's with no state. It is the one row whose sentence says "the companies" with no state, and no other copy of the figure is in the extract. Added to Known limits. No mend: the reader cannot read what the extract did not keep.
  - Right, read in full: FPL's "roughly 21 gigawatts (GW) of large-load interest" (K9). ALLETE's ST Paper, "at least 10 MW of customer load", under agreement from the sentence before (K24). AES's "advanced negotiations for up to another 3 GW" (K55). FirstEnergy's "Over 7GWs of projected data center demand through 2033, with over 2GWs under agreement" (K50).
  - Dropped sentences: 60 of 60 right. Exelon's storage pipeline (D3), Con Edison's fast-charging capacity (D29), LG&E's and KU's generation projects (D52); 3 are Fortis's (Q7).
  - The method note's draw paragraph no longer says the note lists the kinds the reader cannot place; it names them.

## 18:38 UTC

- **C940-272, every row whose reading moved from table117 to table124, against the eye reads since (`runs/c940/changed_rows_read.py`, `runs/c940/probe_ns/changed_rows117_124.out`): each accounted for; no mend.**
  - Table117 was the table of eye read 64. Compared on the fields a mend can move (stage, state, grid, kind, company, qualifier, service date, measure words): 4 rows are new and 23 changed; none went.
  - The 4 new rows are PG&E's (the 40 MW in service, 4.6 GW in study, 10 GW asked and 1.8 GW not stated); PPL's 2.3 GW is the changed row the draws took. Eye reads drew each after its change, 1 to 4 times.
  - The other 22 are rows of chain 900's Exelon deck reader, which the draws do not take. Their company changed by mend 122 (C940-243: "Exelon" written "Exelon Corp", "Mid-Atlantic" "Exelon Corp (Mid-Atlantic)"); one of them, the 17 GW of 12 February 2025, is also asked since C940-222. Nothing else in them moved.

## 18:37 UTC

- **C940-271, eye read 85 (table124, seed 94085, `runs/c940/eye85/`): no mend.**
  - Kept rows: 51 of 60 right; 9 Known limits, each listed. WEC's copies with no state (K10, K18, K26, K34, K53, K55), NorthWestern's slides naming no state (K36, K46), NextEra's 16.5 GW (K43, Q5).
  - Right, read in full: AEP's "total contracted load growth through 2030 to 69 GW", added "primarily in Texas", takes no state (K2). AEP Texas's "45 gigawatts of prospective load seeking consideration for participation in the Batch Zero process", asked (K30). Ameren Missouri's IRP scenarios, "6 to 9 GW by 2045", the upper end of a range as mend 115 reads it (K54).
  - Dropped sentences: 60 of 60 right. PG&E's slide "Derisked 3.6 GW" (D6); its release of the same day gives the 3.6 GW "now in final engineering", a row (K14). AES's 6.8 GW of contracts "including renewables PPAs" is a mixed total, as C940-242 (D44).

## 18:36 UTC

- **C940-270, the stage probes run again on table124 (`runs/c940/probe_ns/*124.out`): no mend.**
  - "Not stated" rows with a stage word in their own sentence: the same 10 rows as on table113, already read.
  - Rows whose stage comes from the sentence before (91 lines) or from the figure before (103 lines): the same as on table117, already read.
  - Generic rows dropped for chain 900's copy: 45, as on table119. 14 give another stage than chain 900's, against 16 then. The 2 gone are Exelon's 17 GW of 12 February 2025, asked in the table since C940-222. The 14 are the other 14 of C940-222's 16, with its reasons.

## 18:34 UTC

- **C940-269, eye read 84 (table124, seed 94084, `runs/c940/eye84/`): no mend.**
  - Kept rows: 57 of 60 right; 3 Known limits: CenterPoint's cumulative energization chart (K2) and WEC's Port Washington copies with no state (K28, K44).
  - Right, read in full: Ameren's "estimated total load growth" (K3, K10, K16), not stated, as C940-173 found. FirstEnergy's WV/MD panel of 8 November 2024, "Projected data center growth through 2033 of +3,000MW", names two states and so takes none (K13). Black Hills's "600 MW in our five-year plan by 2030", whose sentence names Wyoming (K22). WEC's "1,400 MW of Additional Load through 2028", Wisconsin named (K31). FirstEnergy's "additional interest of 6+ GWs not yet in pipeline", asked (K48).
  - Dropped sentences: 60 of 60 right. PSEG's 3,600 MW is capacity cleared in an auction (D33). The 2 Fortis figures are Q7 (D39, D41).

## 18:32 UTC

- **C940-268, eye read 83 (table124, seed 94083, `runs/c940/eye83/`): no mend.**
  - Kept rows: 52 of 60 right; 8 Known limits, each listed. WEC's Port Washington copies with no state (K1, K20, K21, K30, K35); CenterPoint's cumulative energization chart (K23); Oncor's "in 2023" of 2 April 2024 (K50, C940-54) and its chart of 3 March 2025 (K54).
  - Right, read in full: Idaho Power's 2,000 MW of interest is from cryptocurrency mining, so not data centers (K2). DTE's "Additional Pipeline ~5 GW" (K11). Black Hills's "Approximately 500 megawatts of that demand", of a data-center pipeline "exceeding one gigawatt" in the sentence before (K45).
  - Dropped sentences: 60 of 60 right. AES's "2.2 GW of long-term contracts for renewables or new data center load growth" is a mixed total, left out as decided (C940-242). The merger deck's "115+ GW of new generation" is generation.

## 18:31 UTC

- **C940-267, the method note counts eye reads 64 to 82 (`runs/c940/probe_ns/eye_verdicts64_82.out`).** 19 draws, from 17:20 UTC (table117) to table124. Rows: of 1,140, 1,005 right, 128 Known limits, 6 not sure (Q6), 1 not right and mended (mend 123). Of the 128, 122 are charts or slides whose figures run together (FirstEnergy's 14,365 MW after a legend of two stage labels among them, C940-72), or slides and places naming no state. The other 6 took a state, company or kind from a neighbouring name on one slide: FirstEnergy's 30,000 MW of studies (2), NextEra's 130+ GW named to FPL (2), FPL's 8 GW and Black Hills's 3 GW+. The note says so. Sentences: of 1,140, 1,135 right, 4 Known limits (PG&E's deck of 24 April 2025), 1 not right and mended (mend 119). The note's new paragraph names no internal file. The method note's other counts were checked against table124: the 959 figures and the repeats are current.

## 18:30 UTC

- **C940-266, eye read 82 (table124, seed 94082, `runs/c940/eye82/`): no mend.**
  - Kept rows: 51 of 60 right; 8 Known limits, each listed; 1 not sure (AES's 310 MW, K41: Q6). The Known limits: CenterPoint's cumulative energization chart (K6, K14) and its slide segments with no state (K42, K58); WEC's copies with no state (K53, K56); a NorthWestern slide naming no state (K19); CMS's chart of 28 April 2026, whose "~100 MW b signed in 2025" follows "Corning Inc. ~660 MW b" and is no one's by its words (K38).
  - Right, read in full: CMS's "over 360 megawatts of new load" of 6 February 2025 is Consumers Energy's in the release, which names it, and CMS's in the slides (K4). AEP's "initial 800 MWs" of the Piketon campus is asked, the default (K30). AES's "1.2 GW of new data center load at US utilities" is the parent's (K39).
  - Dropped sentences: 60 of 60 right. The merger deck's footnote ("Includes 8 GW at FPL less 1.9 GW ... less ~6 GW coincident demand") gives no row of its own, as decided.

## 18:29 UTC

- **C940-265, rows alike within one document on table124: none left unjoined; no change.** No two rows of one document share MW, stage, company, state, service year, period and kind. One pair shares all but the kind: Oncor's table of 5 November 2025, "Oil + Gas" and "Other", each 4 GW. These are two rows of the table, the exception the method note states.

## 18:29 UTC

- **C940-264, eye read 81 (table124, seed 94081, `runs/c940/eye81/`): no mend.**
  - Kept rows: 55 of 60 right; 5 Known limits, each listed. WEC's copies with no state (K9, K11, K24, K27); CenterPoint's Batch Zero slide with no state (K46).
  - Right, read in full: CenterPoint's slide of 23 April 2026, "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings for Texas residential & commercial customers", is a not-stated row in Texas. Its footnote's "connecting 10 gigawatts" is left out as a sensitivity (eye read 79 D22), so the figure stands once in the document (K32). Oncor's own 8-K and Sempra's of 5 November 2025 each give "over 16 gigawatts of load from various other industrial sectors", two filings (K41, K50). FirstEnergy's West Virginia and Maryland panel names two states, so it has none (K40).
  - Dropped sentences: 59 of 60 right; 1 Known limit, PG&E's deck of 24 April 2025 (D53, C940-222). PSE&G's slide copy of "9,400 megawatts" of inquiries has its row from the release of the same filing (D42).

## 18:28 UTC

- **C940-263, eye reads 64 to 80 together (17 reads, `runs/c940/probe_ns/eye_known_share80.out`, `eye_verdicts64_80.out`).** C940-238 counted reads 64 to 72.
  - Kept rows (1,020): 899 right (88%), 115 Known limits (11%), 5 not sure (each AES's 310 MW, Q6), 1 not right (mended, mend 123).
  - The Known limits by kind: WEC's copies with no state 42; CenterPoint's charts and slides 20; CMS's charts 13; Oncor's slides and Batch Zero classes 12; NorthWestern's slides naming no state 13; WEC's footnote naming companies 4; the merger deck's template text 3; and 8 others, each listed in its read.
  - Dropped sentences (1,020): 1,016 right, 3 Known limits (PG&E's deck of 24 April 2025, outside chain 900's table, C940-222), 1 not right (mended, mend 119).
  - No new kind since eye read 74 (mend 123). Each Known limit is a rule the method note states: a slide or chart a sentence reader cannot place, and a place named only by its city.

## 18:27 UTC

- **C940-262, eye read 80 (table124, seed 94080, `runs/c940/eye80/`): no mend.**
  - Kept rows: 51 of 60 right; 7 Known limits, each listed; 2 not sure (AES's 310 MW, K12 and K47: Q6). The Known limits: WEC's copies with no state (K1, K16, K33), among them its own copy of Wisconsin Electric's 10-Q sentence of 4 August 2026 (K44: Wisconsin Electric's copy takes WI as the filer); FPL's 8 GW with no state (K19); NorthWestern's slide of 5 June 2025 naming no state (K21, K56).
  - Right, read in full: FirstEnergy's "~95GWs in large load studies", "primarily in PA and OH", has no state because it names two (K8). Dominion VA's 51 GW is named to Virginia Electric, as decided (K28).
  - Dropped sentences: 60 of 60 right. FirstEnergy's "+500 MW since 1Q26" and "+1,350 MW since 1Q26" are changes. PGE's ~109 MW is demand reduced in a heat event. AES's 17.8 GW is its assets in operation.

## 18:26 UTC

- **C940-261, the questions' counts on the written table124: each as "Waits for you" states it; no change.** Q4: 48 NorthWestern rows under agreement by a development agreement (36 "Development Agreement" on the slides, 12 "development agreements" in the 10-Qs). Q5: NextEra's 16.5 GW, 1 row, under agreement. Q6: AES's 310 MW, 4 rows, all under agreement. Q7: 23 figures left out as Fortis's reports of other companies'.

## 18:26 UTC

- **C940-260, eye read 79 (table124, seed 94079, `runs/c940/eye79/`): no mend.**
  - Kept rows: 53 of 60 right; 6 Known limits, each listed; 1 not sure. CenterPoint's slide of 23 April 2026, "Firmly Committed Large Industrial Load ~12.2GWs", with no state (K1), and its cumulative energization chart (~13 GW by 2031, K10). WEC's Port Washington copies with no state (K17, K30, K44, K59). Not sure: AES's "310 MW of retail supply to support data centers throughout Ohio" (K29), Q6.
  - Right, read in full: CenterPoint's "Eligible as Base Load ~10GWs" (K47); AES Indiana's generation "sufficient to provide 390 MW of new load by the end of 2029", not stated (K11).
  - Dropped sentences: 60 of 60 right. NextEra's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" splits the slide's pipeline by company, as eye read 32 found. AES's 2.5 GW of agreements are PPAs. Fortis's reports of TEP's 300 MW are Q7.

## 18:25 UTC

- **C940-259, found again by reader on table124: as C940-197; no change.** The generic reader's 738 rows are all found again, and its 19 "none named" rows have no figure. Of chain 900's readers' 221, 220 are found again: Exelon 29, FirstEnergy 134, NorthWestern 16, PG&E 41. The other is PG&E's 1,400 MW in final engineering of 13 February 2025: a figure the slide prints apart from its label, placed by its arithmetic, and its row says so.

## 18:24 UTC

- **C940-258, eye read 78 (table124 as written, seed 94078, `runs/c940/eye78/`): no mend.**
  - Kept rows: 56 of 60 right; 4 Known limits, each listed. A NorthWestern slide naming no state (K29); NextEra's 130+ GW named to FPL (K35); CenterPoint's cumulative energization chart (K58); CMS's pipeline chart (K59).
  - Right, read in full: FirstEnergy's "2024 Data Center Peak load 160MW+" of 8 November 2024 is in two state panels, Pennsylvania's and Ohio's, each a row in its state (K18). AES Ohio's 900 MW takes under agreement from the bullet above it, "Signed or awarded 2.2 GW of new contracts" (mend 117; K39). AEP's Piketon campus, "proposed", is asked, the default of Samuel's ruling (K10).
  - Dropped sentences: 60 of 60 right. FirstEnergy's "+5.0 GW vs." year-end 2025 is a change. PJM's backstop procurement of 14.8 GW is resources. AES's 310 MW is a repeat (Q6).

## 18:24 UTC

- **C940-257, service years again on the written table124 (`runs/c940/service_year_check.py`); no change.** 333 rows with date words: 330 take the year their words give. The same 3 as C940-196 do not: FirstEnergy's "beyond 2029F" (2 rows, an open end) and Oncor's "in 2023" of 2 April 2024 (a Known limit). 646 rows give no date.

## 18:23 UTC

- **C940-256, mend 124: the table's header says when the documents were fetched; table124 written.** Rule 5 asks each file's header for the source and when it was retrieved. The header's "Retrieved:" line gave the time the table was built (18:16 UTC on table123), not the fetch.
  - Now it gives the range of the fetch times: 5,989 SEC documents, fetched 2026-12-15T20:46:29Z to 2026-12-17T10:13:31Z (each document's fetched_utc in `runs/c925/extract/manifest.csv`). It also gives chain 900's readers' times as their own headers give them: Exelon's decks 15 December 06:15 UTC, FirstEnergy's 06:19, NorthWestern's releases 06:51, PG&E's table 14 December 13:04:53Z. The build time is a line of its own, "Built:".
  - 2 tests fail before the mend and pass after; 324 pass; tree tests 40 passed, 6 skipped. The rows are the same as table123's; only the header and coverage's build time change.
  - Written internal under `lock.py run` at 18:22:22 to 18:22:45 UTC: 978 rows, 738 found again, PASS, sha256 in `runs/c940/table124.sha256`. The sheets are rebuilt and match the preview; the opening lines are at 18:22.
  - The method note says it. Landing row C940-62 replaces C940-61.

## 18:18 UTC

- **C940-255, eye read 77 (table123 as written, seed 94077, `runs/c940/eye77/`): no mend.**
  - Kept rows: 56 of 60 right; 4 Known limits, each listed. CMS's pipeline chart (K7); CenterPoint's cumulative energization chart (K38); WEC's I-94 copies with no state (K6, K39).
  - Right, read in full: FirstEnergy's "Over 7GWs of projected data center demand through 2033" is a total whose parts are rows (K48). NextEra's copy of Dominion's 10.4 GW stays NextEra's, its whose naming Virginia Electric (mend 49, C940-65; K33). Exelon's "IL: Tract plans for 1GW Data Center" names no company, so it is Exelon's, in Illinois (K30).
  - Dropped sentences: 60 of 60 right. CenterPoint's "over 17 gigawatts of Batch Zero submissions" (28 July 2026), PPL's 13 GW and PG&E's 3.6 GW each have a row from another sentence of the same filing. Entergy's 4.5 GW is power island equipment; SPS's 5,300 to 10,200 MW is resource need.

## 18:17 UTC

- **C940-254, table123 written (mends 85 to 123).** Written internal under `lock.py run` at 18:15:53 to 18:16:16 UTC; the lock was free because the data machine's run of 17:00 UTC waited an hour for GitHub's daily run and did not start.
  - 978 rows: 959 figures (asked 357, in study 46, under agreement 370, in service 27, not stated 159) and 19 "none named". 738 of the generic reader's rows found again, 0 failed. Validator PASS. sha256 c3a3dbe9... in `runs/c940/table123.sha256`; the rows match the reviewed build.
  - 56 companies named (57 before mend 122). The opening lines are brought to these counts. Line 3 (Duke, Exelon, Southern) checked against the table: unchanged.
  - The Part D, E and F sheets and the coverage file are built again in `docs/state/c940/`, the same as the preview. Part F: 110 figures, 232 checks. `review_counts.csv` is kept on table123.
  - The method note counts 959 figures (`runs/c940/repeats_count123.out`: the same 15 and 27). Landing row C940-61 replaces C940-60.

## 18:15 UTC

- **C940-253, eye read 76 (table123, seed 94076, `runs/c940/eye76/`): no mend.**
  - Kept rows: 53 of 60 right; 7 Known limits, each listed. WEC's Port Washington copies with no state (K14, K53); the merger deck's template text (K23, K38); CMS's pipeline chart (K43); a NorthWestern slide naming no state (K45); Oncor's 5.2 GW of medium load forecast (K46), left as it was in C940-24.
  - Right, read in full: NorthWestern's 1,250 MW with no state (K2, as C940-234 found); MDU's second 50 MW of 7 May 2026, under agreement, the first being its own row in service (K44); CenterPoint's 57 GW of interconnection requests on a slide naming no state (K17); DTE's 1 GW Google agreement, "contracts submitted to MPSC" (K37).
  - Dropped sentences: 60 of 60 right. FirstEnergy's West Virginia "data center demand (contracted + pipeline)" of 4.3 GW is a total of two stages; Orange and Rockland's 1,600 MW is a projected peak; Fortis's reports of other companies' figures are Q7.

## 18:13 UTC

- **C940-252, a figure in two documents of one filing (`runs/c940/exhibit_pairs.py`, `runs/c940/probe_ns/exhibit_pairs123.out`, table123): 28 figures in 16 filings, 56 rows; as decided; the method note now says it.** A release and its slides filed as two exhibits of one 8-K each give a row (Black Hills's 3 GW and 600 MW, DTE's 1.4 GW, FirstEnergy's strategic deck and fact book, Oncor's in Sempra's release and slides): the repeat rule joins copies within a document only, for every parent (as eye read 61 found, C940-198). Sempra 11, FirstEnergy 6, Black Hills 4, DTE 3, NorthWestern 2, Dominion 1, Portland 1. The method's "Not a sum" paragraph named only a 10-Q and its release; it now names the two exhibits and the count.

## 18:12 UTC

- **C940-251, figures left out only as "not load" by a word in another bullet whose own bullet speaks of load (`runs/c940/notload_other_bullet.py`, table123), after eye read 75's D28: 1 figure in 5 decks; no load lost; no change.** It is SCE's "~535 MW of utility-owned storage" (2022 decks), storage in its own words; the probe met it in a footnote bullet beside "incremental load". CenterPoint's ~14 GWs of D28 is not among them: it is also a repeat, and its row stands.

## 18:11 UTC

- **C940-250, eye read 75 (table123, seed 94075, `runs/c940/eye75/`): no mend.**
  - Kept rows: 50 of 60 right; 10 Known limits, each listed. CMS's charts (K2, K40); WEC's I-94 copy with no state (K3); CenterPoint's ~4.2 GW slide segment (K5); the merger deck's template text (K6); NorthWestern's slides naming no state (K9, K29, K42); FirstEnergy's 30,000 MW of studies read as data centers (K43); Black Hills's "3 GW+" taking WY from a project's name (K53). Alliant's 900 MW "for the QTS Madison site" falls to Alliant, as C940-211 decided.
  - Dropped sentences: 60 of 60 right. CenterPoint's "~14 GWs of expected Batch Zero eligible submissions" (28 July 2026) is a repeat whose row stands; it also carries "not load: natural gas" from the bullet before ("Ohio natural gas LDC sale"), which loses nothing here. West Virginia's "50 GW by 2050 initiative" in FirstEnergy's decks is the state's goal.

## 18:10 UTC

- **C940-249, stage bases on table123: the rare ones read whole; no change.** The sentence 484, the reader's measure (chain 900's) 162, the figure before 65 (C940-209), the sentence before 42 (C940-208), PG&E's deck stage labels 42, none (not stated and none named) 169. The 14 others, all right:
  - the table's heading (7): Oncor's labelled request tables of 5 November 2025 and 26 February 2026, "Active Requests Load", each row its own label and figure (Oil + Gas 4 GW, Utility + Government 3 GW, Manufacturing 5 GW, Other 4 GW; Data Center / IT 255 GW);
  - the chart's label in its place (2): Oncor's 21 GW "Studied Load" and 10 GW "Energized" of 5 November 2026 (mend 104);
  - chain 900's stage column (4): NorthWestern's letters of intent of February and July 2025, whose words lie outside the part of the sentence that reader kept;
  - another sentence of the same document (1): Exelon's 17 GW pipeline of 12 February 2025 (mend 120).

## 18:10 UTC

- **C940-248, the rows whose state a mend's rule gives, other than the text before (table123; `runs/c940/state_from_context.py TABLE BASIS`, `runs/c940/probe_ns/state_basis_*123.out`): 102 rows; all right or already ruled; no change.**
  - A list's heading (46 rows, mend 94): NorthWestern's slides of November 2025 to November 2026, each item under "Montana Large-Load Opportunities" (MT); their stages were read item by item (C940-137).
  - A state commission the sentence names (32, mend 85): MDU's NDPSC and SDPUC agreements (ND, SD), NIPSCO's IURC contracts (IN), FirstEnergy's PAPUC slide (PA), PGE's OPUC docket (OR), WEC's PSCW slides (WI), PG&E's 1.8 GW "Large load beyond initial" (CA, mend 119).
  - The parent's companies in the grid named (9): CenterPoint's Batch Zero figures (TX). A list item's label (6, mend 57): Exelon's news lists, "IL: Tract plans for 1GW Data Center" and "IL: ComEd Announces New TSAs of 6.5+ GW". The filer's (5): Oncor's and Wisconsin Electric's own filings. Customers counted (2, mend 87): FirstEnergy's "1.2M NJ customers" slide. A place with its state (1): DTE's Oracle data center "in Saline Township, MI". The company the figure is at (1): FPL's 8 GW (FL).

## 18:09 UTC

- **C940-247, every row whose state comes from the text before it (mend 92), read again on table123 (`runs/c940/state_from_context.py`, `runs/c940/probe_ns/state_from_context123.out`): 48 rows, 24 distinct; all right; no change.**
  - Avista's Washington MOU (WA), Black Hills's 600 MW after "our large-load demand pipeline of more than 3 GW in Wyoming" (WY), MDU's Applied Digital figures after "near Ellendale, North Dakota", "near Center, North Dakota" or the NDPSC (ND), NorthWestern's letters of intent and development agreements after "data centers being developed in Montana" (MT), and Wisconsin Electric's 10-Q and 10-K figures after "southern" or "southeastern Wisconsin" (WI). Each text before names one state, the figure's.

## 18:08 UTC

- **C940-246, every generic row whose company is named only in the text before the figure, after mend 123 (`runs/c940/named_from_context.py`, `runs/c940/probe_ns/named_from_context123.out`): 43 figures; all right; no change.**
  - Each company is the one the sentence before names: Minnesota Power's ST Paper (ALLETE), IPL's agreements (Alliant), Ameren Missouri's construction agreements and IRP, Avista's Washington MOU, Wyoming Electric's crypto customer (Black Hills), Cleco Power's agreement, Consumers' data center, Otter Tail Power's new loads, PGE's requests, PSE&G's inquiries, Oncor's queue and Batch Zero figures in Sempra's filings, AEP's 800 MW at Piketon (Ohio Power).
  - Exelon's deck of 6 May 2026 gives three such copies (its footnote's ~18 GW and 1 GW, named to BGE or ComEd from an unrelated line). None is in the table: those figures are chain 900's reader's, whose rows name Exelon Corp.

## 18:07 UTC

- **C940-245, eye read 74 (table122, seed 94074, `runs/c940/eye74/`): mend 123 (table123, not written yet).**
  - Kept rows: 47 of 60 right; 11 Known limits, each listed; 1 not sure (AES's 310 MW of retail supply, Q6); 1 not right, mended. The Known limits: WEC's copies with no state (K2, K9, K22, K35, K59); Oncor's 24 GW of base load read asked (K12); CenterPoint's Batch Zero chart (K33); Oncor's chart of 3 March 2025 (K34, K49); NorthWestern's slide of 5 June 2025 naming no state (K30, K41).
  - Not right (K57): PPL's release of 6 November 2026, "Approximately 2.3 GW of this load is now under signed reimbursement agreements", named to Kentucky Utilities. The sentence before says "the economic development pipeline in Louisville Gas and Electric and Kentucky Utilities' service territories"; the reader took the nearer company alone. Two companies named together in the figure's own sentence already give the parent (mend 40), and their one shared state and grid (mend 99); in the sentence before they did not.
  - **Mend 123:** where the company is named only in the text before the figure, the companies named together there with "and" at its nearest naming are read the same way. 1 row changes: that 2.3 GW, now PPL Corp, still KY and LGEE ("the companies named together"). Alliant's 370 MW ("in IPL's service territory", the sentence before) stays Interstate Power and Light. Across the table it is the only row that changes (`runs/c940/diff122_123.out`).
  - Test class `TestMendHundredTwentyThree` (2 tests: one fails before, both pass after); 322 tests pass; tests 78 and 103: 40 passed, 6 skipped; found again 738, 0 failed (`runs/c940/table123.verify.out`). Part F's sheet takes that 2.3 GW as PPL's latest figure under agreement (it was KU's, beside KU's EIA-861 sales), 110 utility-stage figures; Parts D and E unchanged (`runs/c940/preview123/`). Table123 is the one to write.
  - Dropped sentences: 60 of 60 right. PG&E's "5.5 GW" and "3.5 GW" (13 February 2025) are its pipeline totals, which the method leaves out.

## 18:04 UTC

- **C940-244, whose figure and whether it was found again, by reader (table122): no change.**
  - Found again: all 738 of the generic reader's rows and 220 of the 221 of chain 900's readers; the 19 "none named" rows have no figure. The other is PG&E's 1,400 MW in final engineering of 13 February 2025, which its slide prints apart from its label (C940-197).
  - Whose: 744 the company's, 205 the company's own deck (chain 900's readers), 10 another body's or company's. The 10 are the NextEra and Dominion merger deck's (9: the combined company's 130 and 132 GW, its chart's 21 GW, FPL's 8 GW, Dominion Virginia's 10.4 and 11.1 GW in NextEra's copy) and ERCOT's Permian forecast in Oncor's deck of 6 August 2024, each read before and listed (the merger deck's template text and ERCOT's Permian forecast are Known limits; NextEra's 16.5 GW is Q5).

## 18:03 UTC

- **C940-243, each row's company against its parent, and each grid by company and state (table121, `runs/c940/probe_ns/grid_by_company121.out`): mend 122 (table122, not written yet).**
  - Grids: no change. The rows with a state and no grid are as ruled before: MDU's ND and SD rows (Montana-Dakota has three balancing authorities, mend 96), Dominion's 130 GW of the merged company and NextEra's 15 GW of large load hubs (C940-144).
  - Companies: 22 parents have rows whose company is not the parent's own name; each such company is a subsidiary named or the filer (FirstEnergy's state columns and ALLETE's "ALLETE, Inc." as written), but for Exelon's decks: chain 900's columns gave "Exelon" (18 rows) and "Mid-Atlantic" (4), a name no other row uses and a segment that is not a company.
  - **Mend 122:** an Exelon deck's column "Exelon" is written "Exelon Corp", the parent, and "Mid-Atlantic" "Exelon Corp (Mid-Atlantic)", as FirstEnergy's state columns are ("FirstEnergy Corp (OH)"); ComEd's stays Commonwealth Edison Co. 22 rows change, the company and its basis only. The method note says so.
  - Part F's sheet now takes Exelon's parent figures together: 111 utility-stage figures where there were 114, each of the 22 noted "a parent's figure" where it read "a wires company". The opening's Exelon line is as before. Part D's sheets change the company's name only; Part E's not at all (`runs/c940/preview122/`).
  - Test class `TestMendHundredTwentyTwo` (2 tests: fails before, passes after); 320 tests pass; tests 78 and 103: 40 passed, 6 skipped; found again 738, 0 failed (`runs/c940/table122.verify.out`). Table122 is the one to write.

## 18:00 UTC

- **C940-242, eye read 73 (table121, seed 94073, `runs/c940/eye73/`): no mend.**
  - Kept rows: 51 of 60 right; 9 Known limits, each listed. CenterPoint's charts (K7, K50) and Oncor's chart of 3 March 2025 (K29). WEC's copies with no state (K17, K51) and its footnote naming Oracle (K19). FPL's 8 GW with no state (K45, C940-159). FirstEnergy's 14,365 MW (K55, C940-72) and NorthWestern's 10-Q of 5 November 2026 (K56, C940-234).
  - Dropped sentences: 60 of 60 right. AES's "2.2 GW of new contracts, including long-term renewables PPAs and data center load growth" (31 October 2024, two copies) and "6.8 GW of new contracts, including renewables PPAs, data center load growth ... and retail supply" (10-K of 11 March 2025) stay out: each total mixes power AES sells with load, and gives no load figure apart. Its 1.2 GW of data center load (1 August 2024) is a row.

## 17:59 UTC

- **C940-241, rows filed under a CIK other than their parent's (table121): 86, all a subsidiary that files apart and names itself; no change.** Oncor Electric Delivery's filings under Sempra (71 rows), Wisconsin Electric Power's under WEC Energy Group (12) and IPALCO's under AES (3, AES Indiana named). Each CIK is in the filings worklist under that parent, and each row's company is the filer or a company its sentence names.

## 17:58 UTC

- **C940-240, every row against its filing's record: mend 121 (table121, `runs/c940/table121/`, not written yet).**
  - All 959 rows with a figure: the filing date and form are the extract record's of the accession in the row's SEC address.
  - 221 rows had no `x_accession`: chain 900's Exelon (29), FirstEnergy (134) and PG&E (42) readers' rows and NorthWestern's release sentences (16), which `build_table.py` built with the column blank.
  - **Mend 121:** a row with no accession takes it from the folder of its SEC address (`accession_of`). 221 rows changed, the accession only; none blank now; each equals its document's extract record. `x_period` stays as those readers give it (the deck's quarter or month, or blank for NorthWestern's), which the method note now says.
  - Test class `TestMendHundredTwentyOne` (2 tests: fails before, passes after); chain 925's and 940's tests 318 passed; tests 78 and 103: 40 passed, 6 skipped; found again 738, 0 failed (`runs/c940/table121.verify.out`); the Part D, E and F sheets the same as table120's (`runs/c940/preview121/`). Table121 is the one to write.

## 17:54 UTC

- **C940-239, every row's MW against its figure as the filing wrote it (`runs/c940/mw_as_written.py`, table120): 959 of 959 match; no change.**
  - Units as written: MW 386, GW 315, gigawatts 108, GWs 62, megawatts 57, MWs 19, gigawatt 9, megawatt 3. Seven figures are number words, each read as its number: Southern's four, five, eight and nine, AEP's six, CenterPoint's two and Black Hills's one (gigawatts).

## 17:54 UTC

- **C940-238, how often the Known limits come up in random draws (`runs/c940/eye_known_share.py`): eye reads 64 to 72, 540 kept rows, 57 (about 11%) a Known limit, 1 not sure (Q5), the rest right.**
  - By kind: WEC's copies with no state 22 (Port Washington, the I-94 corridor, Cloverleaf); CenterPoint's charts and slides 12; CMS's charts 8; Oncor's slides and Batch Zero classes 7; WEC's footnote naming companies 3; others 5 (NorthWestern's slides with no state 3, FirstEnergy's studies read as data centers 1, NextEra's 130+ GW named to FPL 1).
  - The verdict files of eye reads before 64 do not name the kind, so they are not counted.

## 17:53 UTC

- **C940-237, eye read 72 (table120, seed 94072, `runs/c940/eye72/`): no mend.**
  - Kept rows: 51 of 60 right; 9 Known limits, each listed. WEC's copies with no state (K1, K5, K56, K59) and its footnote naming Microsoft (K40). CMS's pipeline chart (K16). CenterPoint's 8 GW "expected to be energized" (K20) and its 10 GW of base load read asked (K34). Oncor's chart of 3 March 2025 (K52).
  - Dropped sentences: 60 of 60 right. FirstEnergy's 11.7, 3.8 and 38 GW (22 October 2025) and Exelon's 18+ and 19+ GW (4 November 2025) are rows from chain 900's readers. CenterPoint's "~74GW" stays out, its label not in the text (C940-135).

## 17:52 UTC

- **C940-236, rows that continue the figure before, against their whole read at table86 (C940-137): 79 now, 85 then; 1 new, 7 changed, each from a mend; no change.**
  - New: CMS's "450 MW Online" of 27 October 2026, read since mend 109's footnote letters (a Known limit: the chart does not say whose project it is).
  - No longer continuing: Oncor's labelled table rows of 5 November 2025 (mends 97 and 98: each takes its own label); Oncor's 21 GW in study and 8 GW energized of 5 November 2026 (mend 104: the 8 GW is the earlier quarter, the 21 GW keeps its studied words); Black Hills's 600 MW (mend 107, a repeat); FirstEnergy's second 1.5 GW of 28 July 2026, whose WV state mend 101 took away, so it joined the copy with its own words ("expect 1.5 GW to be contracted").

## 17:51 UTC

- **C940-235, eye read 71 (table120, seed 94071, `runs/c940/eye71/`): no mend.**
  - Kept rows: 53 of 60 right; 7 Known limits, each listed: CenterPoint's chart (K2); Oncor's slide of 2 April 2024 (K12); WEC's copies with no state (K23, K32) and its Oracle footnote (K42); CMS's pipeline chart (K46); a NorthWestern slide naming no state (K59).
  - Dropped sentences: 59 of 60 right; D50 is PG&E's deck of 24 April 2025 (C940-222). AEP's "balance of the approximately 10.4 GW" (28 October 2026) is a row from another sentence of the 10-Q; Fortis's "500 MW to 700 MW at a second site" is Q7.

## 17:50 UTC

- **C940-234, eye read 70 (table120, seed 94070, `runs/c940/eye70/`): no mend; one Known limit counted exactly.**
  - Kept rows: 55 of 60 right; 4 Known limits; 1 not sure. The Known limits: WEC's Cloverleaf copies with no state (K12, K45); NextEra's 130+ GW named to FPL (K14); CenterPoint's ~4.2 GW slide segment (K22). Not sure: NextEra's 16.5 GW of federal hub projects (K8), which is Q5.
  - K21, NorthWestern's 1,250 MW of 5 November 2026, has no state: its 10-Q's sentence on "our remaining development agreements" names none, where earlier 10-Qs said Montana. Of NorthWestern's 26 rows with no state, 2 are this 10-Q's and 24 are slides. The Known limit said 16 slide rows; it now says 14, and names the 10-Q.
  - Dropped sentences: 60 of 60 right. Exelon's 16 and 17+ GW are rows from chain 900's reader, and PG&E's "10 GW data center pipeline" (31 July 2025) is a row from another sentence of its deck.

## 17:49 UTC

- **C940-233, every row read "not data centers" or "data centers and other load" (table120; `runs/c940/probe_ns/kind_other120.out`): 43 rows, 31 distinct; all right or already listed; no change.**
  - Not data centers (34 rows): crypto mining (Black Hills's 45 and 75 MW in Cheyenne, Otter Tail's 100 MW, Idaho Power's 2,000 MW of interest, Oncor's 4 GW of crypto-mining facilities); Oncor's other industrial sectors (16 to 22 GW each quarter) and its table's labelled rows (Oil + Gas, Manufacturing, Utility + Government, Other); CMS's ~200 MW of manufacturing new load (2022); ConEd's Port Authority Bus Terminal, 5 to 47 MW; Exelon's "other large load projects excluded from it" (chain 900's reader).
  - Data centers and other load (9 rows): Southern's contracts "with new data centers and other large load customers" (nine and 11 GWs); CMS's 1,350 MW of cumulative contracted load and its pipeline chart (a Known limit); CenterPoint's "12 gigawatts of firmly committed industrial load", of which its data center forecast is a part.

## 17:48 UTC

- **C940-232, eye read 69 (table120, seed 94069, `runs/c940/eye69/`): no mend.**
  - Kept rows: 51 of 60 right; 9 Known limits, each listed. Oncor's Batch Zero base load read asked (K1). CMS's pipeline chart (K3) and its "450 MW Online" (K48). CenterPoint's cumulative energization chart (K14, K41) and its 8 GW "expected to be energized" (K47). WEC's Port Washington copies with no state (K19, K20, K28).
  - Read right, among others: PPL's 35.3 GW "in advanced stages of planning" (asked) and 6.5 GW "under construction" (under agreement); Pinnacle West's "~4.9GW Not Yet Served" of 5.8 GW of committed load (under agreement); DTE's "6 GW pipeline".
  - Dropped sentences: 60 of 60 right. PGE's "customer actions reduced electricity demand by ~109 MW" in a heat event is not large load; Oncor's transmission projects "expected to support approximately 14 gigawatts of new large load" fall under the rule on what transmission can carry.

## 17:47 UTC

- **C940-231, the figures left out that changed since the last write (table84, written at 14:32 UTC, to table120; `runs/c940/probe_ns/nottaken_84_120.out`): 42 new, 2 gone, each from a recorded mend; no change.**
  - New: repeats joined by mends 103, 107 and 117 (Black Hills's 600 MW, 1.8 GW and 3 GW; DTE's 1.0 GW Google agreement; AES's sub-bullets; CenterPoint's 8, 12 and 12.2 GW; WEC's 3.2 GW; others). Every repeat on table120 has a kept row of the same value in its document (154 of 154, `runs/c940/probe_ns/repeat_kept120.out`).
  - New: PG&E's "requesting 20 megawatts of power or more" in seven decks, a threshold (mend 118). Oncor's 17, 44 and 8 GW of the chart's earlier quarter (5 November 2026, mend 104).
  - Gone: Oncor's 4 GW (5 November 2025) and 5 GW (26 February 2026), now rows of the "Active Requests Load" table's labels (mends 97 and 98).

## 17:46 UTC

- **C940-230, eye read 68 (table120, seed 94068, `runs/c940/eye68/`) and the same figure read to two statuses in one document: no mend.**
  - Kept rows: 56 of 60 right; 4 Known limits, each listed. CenterPoint's ~4.2 GW slide segment (K25, C940-219) and its cumulative energization chart (K52). WEC's Cloverleaf copy with no state (K45). FirstEnergy's 30,000 MW of studies read as data centers (K57).
  - Dropped sentences: 60 of 60 right. Exelon's 16, 18 and 19 GW and NextEra's 130+ GW are rows from other copies. The merger deck's footnote ("Includes 8 GW at FPL less 1.9 GW ... ESA of 10.4 GW ... less ~6 GW coincident demand") gives no row of its own.
  - One document, one MW, two statuses (`runs/c940/probe_ns/samedoc_status120.out`): 3, each two figures, the three C940-155 left as they are. Exelon's two 9 GW of 30 October 2026 and its two 6 GW of 1 August 2024 (chain 900's reader). MDU's 50 MW "currently online" and "an additional 50 MW expected to be fully online" under the agreement of the sentence before (7 May 2026).

## 17:44 UTC

- **C940-229, eye read 67 (table120, seed 94067, `runs/c940/eye67/`): no mend; one Known limit extended.**
  - Kept rows: 52 of 60 right; 8 Known limits. Oncor's slides of 2 April and 6 August 2024 (K8, K25); Oncor's Batch Zero base load read asked (K50); WEC's Port Washington copies (K12, K19) and its Oracle footnote (K28); CMS's ~660 MW (K47); CenterPoint's "Greater Houston area" with no state (K38).
  - CenterPoint's rows that name only Houston are now named in the Known limit on places named only by a city (5 rows). The state stays empty by the rule, never guessed.
  - Dropped sentences: 60 of 60 right. PNM's "Two 150 MW ESAs" are energy storage agreements. Exelon's 6+, 11+, 18 and 19+ GW and NorthWestern's 500 MW are rows from other copies.
  - PG&E's "Incremental Load 1,000 MW" (D52) is a bill-savings model in a deck outside chain 900's table. A probe of every PG&E deck outside that table (`runs/c940/pge_outside900.py`) finds three. Two hold only that model (25 July and 7 November 2024). The third is the deck of 24 April 2025, already listed (C940-222). No load figure is lost.

## 17:41 UTC

- **C940-228, the large rows changed since table52 (asked or under agreement, 5 GW or more; at table51 and table52 the asked rows over 10 GW and the under-agreement rows over 5 GW were read whole, C940-71 and C940-72; `runs/c940/probe_ns/big_since52.out`): 17 of 216, each read at its mend or eye read; no change.**
  - The merger deck's 10.4 and 11.1 GW under electric service agreements (Dominion's and NextEra's copies); Exelon's TSAs of 6.5 GW (three filings) and its 17 GW pipeline (mend 120); FirstEnergy's long-term pipeline beyond 2029F (6,115 and 11,130 MW) and its ~8 GWs contracted of 28 October 2026; FPL's "advanced discussions on 12 GW" (mended at eye read 22's D34, C940-96); PG&E's 10 GW of applications (mend 119); Oncor's "Active Requests Load" table (mend 98).
  - The service year: one row lies before its filing year, Oncor's 2.6 GW "in 2023" (2 April 2024), already listed (C940-196).

## 17:41 UTC

- **C940-227, the state of each company's rows (table120; `runs/c940/probe_ns/party_states120.out`): no change.**
  - Where the company's name carries a state (Consumers Energy, the five FirstEnergy state rows, Union Electric), every row has that state.
  - 14 companies have rows in more than one state or with none. Each is right or already listed: WEC's 32 with no state (Port Washington 21, the I-94 corridor 9, and the two "This site has the potential to add an incremental 2.2 GWs", where the sentence names no place); NorthWestern's 26 (C940-224's Known limit); the merger deck of 18 May 2026 (Dominion's 8 GW at FPL in FL, NextEra's 15 GW of large load hubs named Virginia, FPL's own 8 GW with three states named, all Known limits); Exelon's three 1 GW Illinois tracts (the list item's label); MDU's North Dakota and South Dakota customers; and figures whose text names no state (AES's US utilities, Avista's MOU, PPL's two forecasts, Bright Horizon's and CenterPoint's parent-level figures).

## 17:40 UTC

- **C940-226, every row changed since the "in study" and "in service" rows were last read whole (table104 to table120; `runs/c940/probe_ns/since104.out`): 18, each from a recorded mend; no change.**
  - In study: one new, PG&E's 4.6 GW in final engineering of 23 April 2026 (mend 119, C940-223). In service: one new, PG&E's 40 MW energized of 12 February 2026 (mend 119); Oncor's 8 GW "Energized" of 5 November 2026 left since mend 104 (the chart's earlier quarter).
  - The rest: AES's sub-bullets under "Signed or awarded ... contracts" (900, 310, 310 and 2,100 MW, mend 117); CMS's 100 and 195 MW signed (mend 109); DTE's ~2,100 MW of 13 February 2025 (mend 110); PG&E's 10 GW asked and 1.8 GW not stated (mend 119); Exelon's 17 GW pipeline (mend 120); the repeats joined by mend 107 (Black Hills's 600 MW, NorthWestern's 500 MW, WEC's two 3.2 GW); CenterPoint's 8 GW "expected to be energized" (mend 106, Known limits).

## 17:39 UTC

- **C940-225, the 159 "not stated" rows read again by group (`runs/c940/notstated_group.py`, table120; 79 groups; 181 rows at table72, C940-106): no change.**
  - Forecasts and plans with no stage, as before: Ameren's estimated load growth and IRP scenarios, WEC's sales growth forecasts (1,800 MW to 4.9 GW) and its decks' "Demand Forecasted through" lines, Pinnacle West's 640 MW of capacity needs by 2035 (13 decks), CenterPoint's "10 gigawatts of new load by the end of 2029", AEP's "more than 20 gigawatts of new load by the end of the decade" and "expected to grow to 63 GW by 2030", NextEra's "15 GW of large load hubs by 2035", PPL's 4 GW of 50%-probability projects, Black Hills's 500 MW in its five-year plan, FirstEnergy's "could be up to 5,575 MWs" and "16,985 MWs" (risk factors).
  - Not stated by the default or a ruling: Exelon's high probability load (2, 9 and 11 GW) and "other large load projects excluded from it"; Oncor's 122 GW and 5.2 GW of forecast data.
  - Already listed as Known limits: CenterPoint's cumulative energization charts; CMS's slide columns (~200 and ~660 MW); the merger deck's FPL 8 GW; AES's 1.2 GW sub-bullet whose lead-in the extract did not keep; WEC's footnote "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW".
  - New since table72 and right: PG&E's "Large load beyond initial 1.8 GWs" (mend 119); FirstEnergy's "West Virginia demand up 137% to 4.3 GW", a total of contracted and pipeline demand.

## 17:38 UTC

- **C940-224, eye read 66 (table120, seed 94066, `runs/c940/eye66/`): no mend.**
  - Kept rows: 53 of 60 right; 7 Known limits, all listed: Oncor's Batch Zero 27 GW of base load read asked (K11); CenterPoint's cumulative energization chart (K32); CMS's "100 MW signed YTD" (K44); WEC's copies with no state, two of Vantage's campus (K39, K59) and two of the "I-94 Milwaukee to Chicago corridor" forecast (K25, K28). The corridor's 9 rows are now named in that Known limit.
  - Dropped sentences: 59 of 60 right; D37 is PG&E's deck of 24 April 2025, listed at C940-222.
  - Read right, among others: AES Ohio's 900 MW sub-bullet under its lead-in (mend 117), AEP Ohio's "initial 800 MWs" of the Piketon campus (asked, as the ruling), NiSource's option "to halve committed capacity ... to 1,200 MW" (left out), CenterPoint's "interconnection queue is up ~7GWs" (a change, left out).

## 17:37 UTC

- **C940-223, every generic row from a deck chain 900's readers read (`runs/c940/beside900_read.py`, table120): 27, all right; no change.**
  - Exelon (8): the 17+ GW "Q4 large load pipeline" (31 July 2025, asked); the committed 18 GW (under agreement); ComEd's "New TSAs of 6.5+ GW" in the news timeline (three decks; as the opening describes); Tract's "1GW Data Center" plans (three decks, not stated).
  - FirstEnergy (15): contracted demand (4.1, 4.3, 6.4, 7.9 and ~8 GW, under agreement), the pipeline (11+ GW beyond 2029, ~13 GW, 14.9 GW, 19 GW, asked), "in active contract negotiations with ~4 GW" (asked), the "~95GWs" of large load study requests (in study), 2.1 GW "contracted ... since April" and 1.5 GW "expect ... to be contracted in the next two weeks", West Virginia's "3 GW of potential load", and the chart's 14,365 MW (not stated, as C940-72).
  - PG&E (4): mend 119's 40 MW, 4.6 GW, 10 GW and 1.8 GW.

## 17:36 UTC

- **C940-222, eye read 65 (table119, seed 94065, `runs/c940/eye65/`) and mend 120** (table120: 978 rows, 738 found again, 0 failed; 316 tests pass; waits for the lock):
  - Kept rows: 53 of 60 right; 7 Known limits already listed: NorthWestern's slides with no state (K9, K27), WEC's Port Washington copies with no state (K10, K29, K30), CenterPoint's cumulative energization chart (K4), CMS's two "100 MW signed YTD" (K58).
  - Dropped sentences: 59 of 60 right; 1 Known limit, now listed: PG&E's deck of 24 April 2025 (D20), which chain 900's table does not read. Its March 2025 figures are rows from the July 2025 deck's earlier column, dated a quarter late.
  - D59 (Exelon's deck of 12 February 2025, "Grew large load pipeline by over 2.5x from 6+ GW to 17+ GW") led to a check of every generic row the builder drops for chain 900's copy (`runs/c940/bespoke_stage_conflict.py`): 45, of which 16 give another stage. 15 of the 16 are chain 900's reading being right: Exelon's high probability load (the default), "other large load projects excluded from it", the committed 18 GW, the 2024 "6+ GW of expected data center growth" (the generic "study" is NERC's), and slide text that runs together. The 16th is the 17+ GW: chain 900's reader reads it from "17+ GW of anticipated large load customer growth" (not stated), but the same deck calls it the "large load pipeline", and the deck of 31 July 2025 reads the same 17+ GW asked.
  - **Mend 120:** a row of chain 900's deck readers read not stated takes the stage of the generic reader's copy of the same document and MW, when that stage word is in the copy's own measure words, the copy does not continue the figure before it, the copies agree on one stage, and the deck reader gives that document and MW no stage of its own. 1 row: Exelon's 17 GW of 12 February 2025, now asked. Two drafts were narrowed first: one took "TSAs" for Exelon's high-probability 2 GW from a continuing copy; the other merged the deck of 1 August 2024's "6+ GW of expected data center growth" into its separate in-study 6 GW.
  - Tests: two in `TestMendHundredTwenty`. In the sheets: Part D's 2025Q1 line for Exelon is now asked 17 GW (not stated before); Parts E and F do not change.

## 17:30 UTC

- **C940-221, the builder's other drop for chain 900's readers, checked as C940-220 found PG&E's (`runs/c940/nwe_generic_dropped.py`, table119): none lost; no change.** The builder drops the generic reader's rows from documents chain 900's readers read: all of NorthWestern's (its sentences are read again from chain 900's file), and Exelon's and FirstEnergy's where chain 900 took the same MW. All 60 such rows have a table row of the same document and MW.

## 17:29 UTC

- **C940-220, eye read 64 (table117, seed 94064, `runs/c940/eye64/`) and mends 118 and 119** (table119: 978 rows, 738 found again, 0 failed; 314 tests pass; waits for the lock):
  - Kept rows: 58 of 60 right; 2 Known limits already listed: WEC's Port Washington site with no state (K35) and CMS's "~660 MW" slide column (K58).
  - Dropped sentences: 59 of 60 right. Exelon's ~19 and ~18 GW are rows through chain 900's reader; the merger deck's 130+ GW and PG&E's 4.6 GWs are rows from another sentence or document.
  - Not right (D37): PG&E's deck of 23 April 2026, "Evaluating 10+ GWs of pre-application interest". The builder left every figure of PG&E's slides to chain 900's table, which gives only the pipeline table's stages (`runs/c940/pge_generic_dropped.py`). Of the generic reader's 19 rows from PG&E's slides, three figures are in no row: that one, "Energized first 40 MW data center under historic San Jose Implementation Agreement" (12 February 2026) and "Large load beyond initial 1.8 GWs" (22 October 2026, a slide of work to be delayed or deferred).
  - **Mend 119:** a figure of a PG&E deck that chain 900's table reads is the generic reader's row when the table gives no value equal to it in that deck (totals included) and it does not continue the figure before it. 4 new rows: 40 MW in service, 10 GW asked, 1.8 GW not stated, and the deck's copy of the release's 4.6 GW in study. The rest stay out: pipeline totals and columns the table gives (5,500 and 10,000), "continues" columns (3,500), decks the table does not read (the 1,000 MW "Incremental Load" of 2024's modeling slide; the deck of 24 April 2025).
  - **Mend 118:** the same read showed the generic reader taking "data center load requesting 20 megawatts of power or more" (the slides' scope note) as asked; dropped by the builder, it never reached the table. "Or more" after "of power", "of load", "of demand" or "of capacity" now marks a threshold. No row changes; 7 figures are now left out as thresholds.
  - Tests: two each in `TestMendHundredEighteen` and `TestMendHundredNineteen`; each fails on the files from before the mend. Chain 925's table test (`tests/test_session24115_c925_table.py`) pinned the old rule: its fixture's "10 GW in applications", a value the fixture's table does not give, is now kept, and the test says so.
  - In the sheets: Part D's 2026Q2 largest asked figure for PG&E is now the 10 GW of pre-application interest (3,600 MW before); 2026Q1 gains the 40 MW in service, 2026Q4 the 1.8 GW not stated. Part F's PG&E Corp lines move to the deck of 23 April 2026 (asked 10 GW; in study 4.6 GW, 3.6 GW before) and gain the 1.8 GW. Part E does not change.

## 17:20 UTC

- **C940-219, every figure left out for "no load word beside the figure" (`runs/c940/noloadword_read.py`, table117): 165 figures, 104 distinct; none a lost row; one kept row of the same chart added to Known limits.** C940-199 had read only the 19 with a data-center word near.
  - Generation, resources and capacity: AES's assets in operation and renewables PPAs ("the 1 GW of Bellefield 2", "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers": power AES sells, not a utility's load), PSEG's Salem uprate, NorthWestern's Colstrip shares, TXNM's facilities and storage agreements, Xcel's "projected resource needs ranging from approximately 5,300 MW to 10,200 MW", WEC's and Portland's resources, SCE's storage, CMS's green pricing program.
  - Thresholds written without "or more" beside them (AEP's "/100 MWs for individual site", NorthWestern's "50 megawatts or greater" commitments) and Con Edison's site growth ("growing from 73 to 166 MW").
  - Load figures whose row comes from another sentence or another exhibit of the same filing: AEP's 10.4 GW Piketon campus (asked), DTE's 1.4 GW agreement and ~3 GW in negotiation, CenterPoint's "over 17 gigawatts of Batch Zero submissions" and ~14 GW, Oncor's 44 GW and 38 GW, PSE&G's "over 9,400 megawatts" of large load inquiries, PPL's 13 GW in advanced stages, PG&E's 3.6 GW.
  - CenterPoint's "Internal projection through 2030 ~7GW" and "~13GW ( 6GW)" (April and July 2025): a chart of all Houston Electric load growth (its title, "Diverse Houston Electric Load Growth Drivers"), as C940-208 also found.
  - CenterPoint's segments of 23 April 2026 (~2.5, ~3.5, ~5 and ~4.5 GW, by status) are left out, but the fifth, "~4.2GWs Energized in 2029+", is a row because the next chart's title "Firmly Committed Large Industrial Load" follows it. The chart's own totals (12.2 GW and 7.5 GW) are rows. No mend: either all five segments or none would be right, and which is a reading of the chart, not of the words; added to the "Slides whose text runs together" Known limit.

## 17:18 UTC

- **C940-218, every figure left out as a repeat in its document has a kept row (`runs/c940/repeat_kept.py`, table117): 154 of 154; no change.** For each, a row of the same slug and document with the same value in MW is in the table ("1.0 GW" beside a row of "1 GW", "one gigawatt", "3.2 GW" beside "3,200 MW"). A repeat whose kept copy a later rule had dropped would show here; none does. Whether the kept copy is the better-worded one is another matter: AES's 900 MW of 31 October 2024 is now kept as its sub-bullet (C940-207), with the same value and stage.

## 17:18 UTC

- **C940-217, every figure left out as a threshold (`runs/c940/threshold_read.py`, table117): 219 figures, 79 distinct; all rightly left out; no change.** C940-125 had read only the 10 in sentences that also gave rows.
  - Tariff and rule thresholds of 1 MW (OG&E's one megawatt exception) to 500 MW (WEC's very large customer tariff): AEP's tariff table (25 to 200 MW by state), Alliant, Ameren, Berkshire Hathaway Energy, Black Hills (13 MW), CMS, Dominion, Duke, Evergy, Exelon, FirstEnergy, Idaho Power (20 MW special contracts; crypto mining under 20 MW), NextEra, NorthWestern (5 and 49 MW), OG&E, Pinnacle West (over 25 MW), Portland, Southern, TXNM and Xcel.
  - Study and queue thresholds: FirstEnergy's "Large load studies > 500MW", Oncor's "requests over 100MW" and "each seeking 100 megawatts or more", ERCOT's "loads of 75 MW or greater", CenterPoint's "(<75MW)".
  - Three Exelon deck lines write a threshold in GW ("large load (25+ GW) tariff", "large load customers (30+ GW)", twice); they are thresholds still.

## 17:17 UTC

- **C940-216, figures left out as "not load" (about 700) whose own next words say load or demand (`runs/c940/notload_ownnoun.py`, table117): 12; no load lost; no change.**
  - 8 are not a utility's load: demand response (Avista's 40 MW, DTE's 350 MW), CMS's 2.5 GW of demand-side resources, and peaks (ERCOT's 152 GW and 159,000 MW, Oncor's 31 GW).
  - 4 sit beside a generation word in the same sentence as a load figure of the same value, and the load figure is a row: CenterPoint's "~14 GWs of new large load requests" (a footnote of 28 July 2026, left out for "Natural Gas" in the footnote before; the 14 GW is a row three times), FirstEnergy's "Advancing discussions with 3 GW of potential load" (a row; the 3 GW left out is "RFP for 3 GW of turbines"), and Southern's "nine GWs of electric load" (a row, under agreement; the nine GWs left out is "nine GWs of which are new generation").

## 17:16 UTC

- **C940-215, the 23 figures left out as another Fortis company's (`runs/c940/probe_ns/nottaken_fortis117.out`): Q7's full extent, now in Q7 and its Known limit.** All are in six of Fortis's 6-Ks (7 May 2025 to 3 November 2026), read for Central Hudson:
  - TEP (9): the ~300 MW agreement (five copies in three filings; TEP's own filings give it, a row), "a total of 600 MW" for a full build at the initial site, and "500 MW to 700 MW at a second site".
  - ITC (14): Big Cedar's "up to 1,600 MW of new data center load" in two phases of 800 MW (four filings), "another 1,600 MW" for the Big Cedar Load Expansion (6 May 2026), and the substation "to support 300 megawatts" for the first data center there (March 2026). ITC carries the load; IPL serves it: Alliant's 10-K of 21 February 2025 says IPL "has entered into electric service agreements with two new customers, who currently expect to build data centers at the Big Cedar Industrial Center in Cedar Rapids, Iowa", with "aggregate, maximum demands of approximately 1.9 gigawatts" (a row).
  - So under Q7's default (no), the table misses TEP's 600 MW and its second site; ITC's figures are IPL's customers' load, which Alliant's own rows give in its own words.

## 17:15 UTC

- **C940-214, figures left out as resources, supply, capacity, forecasts of others and not MW (`runs/c940/probe_ns/nottaken_supply117.out`, table117): 105, all rightly left out; no change.**
  - Resources and capacity: TXNM's approved resource plans (910 to 1,810 MW, twelve filings) and the solar capacity that supplies the Meta data center and two cooperatives; Xcel's "Clean Energy Accelerator Charge for 1,900 MW of clean energy resources" beside its data-center agreement; Black Hills's 2.1 and 2.7 GW of resources serving its project; PJM's procurements of 14.8 GW and 6,800 MW; Avista's RFP for 425 MW; Pinnacle West's ~15 GW, Southern's ~13 GW and Portland's 2,700 to 3,700 MW of resources; DTE's "up to ~1 GW of existing capacity" and "retiring 3 GW of capacity"; Entergy's "power island equipment" of 4.5 GW; CMS's 2.5 GW of demand-side resources.
  - Another body's forecasts: ERCOT's 152, 85, 41 and 24 GW (Sempra, 7 May 2024); SCE's 10-year load forecast; Con Edison's "exceed current capabilities by over 50 MW".
  - Not MW: Exelon's "~40%" and "~45% with TSAs" and its collateral, FirstEnergy's "over 40 new large load studies" and its "~$250M of transmission network upgrades for each 1 GW" (three decks).

## 17:14 UTC

- **C940-213, every figure left out as a peak (`runs/c940/probe_ns/nottaken_peaks117.out`, table117): 59, none a lost row; no change.**
  - System, record and forecast peaks: Oncor's 31, 33 and 33.3 GW; CenterPoint's ~21, ~31 and ~42 GW and "peak system demand of 21 gigawatts"; ERCOT's 111, 150, 152 and 159 GW and its record 85,508 MW; the Permian's 26.4 GW; AEP's "peak load to more than 60 gigawatts"; Black Hills's all-time peaks of 379 and 439 MW; Pinnacle West's "9.2GW 2026 System Peak"; Con Edison's projected 12,610 MW; NorthWestern's "1400 MW Montana Peak Load + Planning Reserve".
  - Two are load, and rows of the same filing from other sentences: Oncor's 137 GW of LC&I requests (3 March 2025; the slide's text gives it, its chart copy is the one left out) and Alliant's "Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand by 2030" (7 November 2025; the 3 GW is a row from the IPL and WPL sentences). The reason recorded for those two copies is the nearby "peak", not the repeat.
  - CenterPoint's "Growth ~74GW Logistics and Transport ..." (29 September 2025) stays left out: the slide's text does not say what the 74 GW is (eye read 62 D25).

## 17:14 UTC

- **C940-212, figures left out for reasons never read in full (`runs/c940/nottaken_read.py`, table117): 51, all rightly left out; one rule written into the method; no change to the table.**
  - Changes (9): AEP's "up 4 GW since July 2025", CenterPoint's queue "up ~7GWs" and "~6GWs", FirstEnergy's "+500 MW" and "+1,350 MW since 1Q26", PG&E's "Increased by 100 MWs during Q3", PPL's "an increase of 1 GW", AES's national "increase of approximately 60 GW", and Portland's "customer actions reduced electricity demand by ~109 MW" (a demand response).
  - Subtracted, hypothetical, national, average, initiative (15): the merger deck's "less 1.9 GW" and "less ~6 GW coincident demand", its "Assumes 5,000 MW project" and "200 MW renewable project" (both copies); AES's "up to 90 GW by 2030" for the whole country; Portland's "~130 MW average capacity"; PJM's Reliability Resource Initiative's 26.6 GW and West Virginia's "50 GW by 2050 initiative"; FirstEnergy's "increased 137%, or 2.5 GW".
  - Totals (27): "for a total of" a figure the sentence adds to (AES's 2.1 GW after "an additional 900 MW", WEC's "for a total of up to 3.5 GWs" after "an incremental 2.2 GWs", eight copies); FirstEnergy's 24.8 GW and 27 GW (its own totals of contracted and pipeline demand); Oncor's 226 GW and 273 GW queue totals (rows from other sentences); PG&E's deck totals of its stages (13).
  - The method listed the total of two stages but not the "for a total of" rule (session 26005); it does now.

## 17:12 UTC

- **C940-211, rows given to the parent while one of its operating companies is named within 150 characters (`runs/c940/parent_but_named.py`, table117): 14 of 539, all right; no change.** The reverse of C940-204.
  - 10 name two of the parent's companies together, so the parent takes the figure by design: Alliant's 2.1, 3 and 3.4 GW (IPL and WPL), PPL's 11.6, 12.8, 13.7 and 14.7 GW (LG&E and KU).
  - Alliant's 900 MW "for the QTS Madison site" sits in a sentence naming IPL and WPL; the words do not give the site to either.
  - Exelon's "IL: Tract plans for 1GW Data Center" (three decks) is an item of a news list whose neighbours name ComEd, BGE and Pepco; its own item names no company, so it stays Exelon's, in Illinois.

## 17:11 UTC

- **C940-210, eye read 63 (seed 94063, a draw of table117): kept 56 of 60 right, 4 Known limits; dropped 60 of 60 right; no mend** (`runs/c940/eye63/`):
  - Known limits, all listed: WEC's Port Washington and I-94 corridor rows with no state, named by cities (K9, K50; the item of C940-206); CMS's ~9 GW pipeline chart (K36); Oncor's 24 GW of Permian demand read as data centers (K43, another body's).
  - Read in full and right: FirstEnergy's Ohio "+4,000MW, with +1,100MW under agreement" (a total whose part is a row; no pipeline word, so not stated); Portland's "Up to 420 MW of 2026 executed contract ... expected energization in 2028"; PPL's 1.3 GW "under signed agreements" in LG&E's and KU's territories, named to the parent.
  - Dropped: FirstEnergy's chart of 22 October 2025, WEC's 3.2 GW and TEP's 300 MW have rows of the same filings from other sentences. Idaho Power's "Lamb Weston's large load service requirements to exceed 20 MW" (D45) is left out as a threshold: 20 MW is the line for Idaho Power's special contracts, and the sentence gives no load amount. Eye reads 10, 11 and 45 had it not sure, and C940-207 missed it; it is settled here (Idaho Power's 10-Q of 30 July 2026 defines a large contract customer as "Industrial customers demanding over 20 MW of load").

## 17:10 UTC

- **C940-209, every row whose stage comes from the figure before it (`runs/c940/stage_figbefore_read.py`, table117): 65 rows, 51 distinct; all right or already listed; no change.** C940-130 read only the 6 of 71 that cross an item's boundary.
  - Right: growth figures after the figure they grow from (Avista's 125 to 500 MW; NorthWestern's 75 to 400, 175 to 1,100, 75 to 1,250 and 150 to 1,500 MW; MDU's 100 MW of the 350 MW agreement; Black Hills's 600 MW in its 3 GW pipeline; DTE's ~3 and 5 to 6 GW of opportunities); Oncor's queue split by sector ("over 16 gigawatts of load from various other industrial sectors", eight filings; the 4 GW of crypto mining); CenterPoint's 12.2 and 7.5 GW firmly committed (7.5 GW is "~5GW Firmly Committed ~2.5GW Under Construction" together on 19 February 2026).
  - Already listed: Oncor's and CenterPoint's Batch Zero classes and charts (27, 19, 14, 12, 5, 4 and 2 GW), CMS's ~9 GW pipeline chart, Oncor's chart of 3 March 2025, Oncor's 2.6 GW and 24 GW slides of 2024, CenterPoint's earlier quarter, the merger slide's 21 and 51 GW.

## 17:09 UTC

- **C940-208, every row whose stage comes from the sentence before, read again (`runs/c940/stage_before_read.py`, table117): 42 rows, 30 distinct; all right or already decided; no change.** An earlier read of this kind found 19 of 52 not right; since then mends have moved most of those.
  - Under agreement (27): ALLETE's ST Paper (10 MW, five filings), Alliant's 1.9 GW, Black Hills's 45 MW and its option to 75 MW, Cleco's 430 MW, MDU's Applied Digital loads (180 MW in the filings that name only the agreement, 430 MW, and the second 50 MW of 7 May 2026, "an additional 50 MW expected to be fully online"; the first 50 MW, "currently online", is its own row in service), NiSource's 300 MW (the Alphabet Contract), Otter Tail's 100 MW of February 2022, Southern's 4 and 5 GW "agreed with customers", AEP's 20 GW, and AES's four sub-bullets of mend 117.
  - In service (7): MDU's 180 MW after "began to provide power".
  - Asked (8): Oncor's 210 and 16 GW of queue requests, Oncor's 24 GW of Batch Zero load, NorthWestern's 75 and 400 MW under letters of intent, Black Hills's 500 MW of its pipeline; Black Hills's 600 MW "by 2030" (Known limits); AEP's initial 800 MW of the Piketon campus, by your proposed ruling.

## 17:08 UTC

- **C940-207, every case an eye read left "not sure", read on table116 (`runs/c940/probe_ns/notsure_cases116.out`); mend 117** (table117):
  - 13 cases. Settled on table116, by later mends or by the words:
    - DTE's Google 1 GW of 28 September 2026 reads under agreement ("executed 1 GW agreement").
    - AEP's 20 GW of "commercial and industrial load additions" reads large load, not "not data centers".
    - Oncor's 44 GW of Batch Zero reads "requests", not "Studied".
    - Quantica's 500 MW reads MT and NWMT where the slide says Montana; no SPP.
    - Black Hills's 1.8 GW "Progressing toward completion of multiple definitive agreements" reads asked: the agreements are not yet made.
    - Otter Tail's 100 MW: under agreement in February 2022 ("received regulatory approval ... for the addition of a new load"); "added new load" in May says neither served nor contracted, so not stated.
    - CenterPoint's "Internal projection through 2030 ~13GW ( 6GW)" is left out, with its reason recorded (no load word).
    - CenterPoint's "firmly committed industrial load" and "new industrial load": the kind says what the words say, large load with data centers named nearby.
  - Already listed: CMS's ~660 MW and ~200 MW chart columns, Oncor's "25 GW interconnection and premise count", CenterPoint's "Eligible as Studied Load" (Batch Zero classes). AES's 310 MW is Q6.
  - Not right: AES's 1.2 GW sub-bullet of 1 August 2024. Reading AES's sub-bullets (`runs/c940/subbullet_ns.py`: 19 sub-bullets read not stated; Ameren's 15 are forecasts, right; AES's 4 are the 1.2 GW and three more) found the other three. The 10-K of 11 March 2025 gives "• We were awarded or signed 6.8 GW of new contracts, including ... data center load growth at our US utilities ...: ◦ 2.1 GW of data center growth at AES Ohio; and ◦ 310 MW of retail supply ...". Its sub-bullets, kept as sentences of their own with no text before them, read not stated.
  - **Mend 117:** a "◦" sub-bullet with no text before it takes as that text the last "•" lead-in of the same document, when only sub-bullets lie between. "Signed (or awarded) N GW of [new] contracts" is now a stage word of agreement. 3 rows change: the 10-K's 2.1 GW and 310 MW, and the 8-K of 28 February 2025's 310 MW ("Signed or awarded 6.8 GW of new contracts"), now under agreement. The 8-K of 31 October 2024's 900 MW keeps its stage and value; its kept copy is now the sub-bullet, so its event id changes. The 10-Q's 1.2 GW stays not stated: its lead-in is not in the extract (Known limits, new). Q6's description is brought up to date; its question, whose load the 310 MW is, stands.
  - Sheets (preview on table117): Part D's 2025 Q1 loses AES's not-stated 2,100 MW line. In Part F, AES Corp's under-agreement line moves from the 1,200 MW (8-K, August 2024) to the 310 MW (10-K, March 2025), and its not-stated line from the 310 MW to the 10-Q's 1,200 MW. Dayton Power & Light's two stages become one (under agreement, 2,100 MW, 10-K). Part D's first figures and Part E: no change.
  - 2 tests: the 10-K's lead-in and sub-bullet built from a temporary folder; the 10-Q's sub-bullet alone as the guard. 1 fails before. 310 pass; tree tests 40 passed, 6 skipped; 974 rows, 734 found again, 0 failed.

## 17:01 UTC

- **C940-206, every case an eye read called "Known limits", against the Known limits section and table116 (`runs/c940/kl_crossref.py`, `runs/c940/probe_ns/kl_cases116.out`): 13 cases named no item; 9 mended since, 4 now listed; no change to the table.** Mend 116 began from a case called Known limits that no item listed, so each such case was looked for.
  - Mended since, no item needed: Oncor's 38 GW (no longer read not data centers), Tract's 1 GW (no longer named to BGE), DTE's "3-4 GW" (mend 115's range rule), FirstEnergy's 14,365 MW (not stated, the method's rule), NorthWestern's Colstrip shares and SCE's forecast (left out), Oncor's 122 GW (not stated), Exelon's storage opportunity (no row). Oncor's 26 GW of 2 April 2024 is listed already ("Sempra's 26 GW by 2040").
  - Listed now: WEC's Port Washington rows with no state (21) and NorthWestern's (26, of which 10 by design: "several named: MT;SD"), one item; NextEra's 130+ GW named to FPL; Oncor's 24 GW of Permian demand read as data centers, added to the item on slides that run together. The NextEra and Oncor rows are marked another body's and reach no count of a filer's own figures. The WEC and NorthWestern rows are their own figures and are counted, with the state empty.

## 16:56 UTC

- **C940-205, eye read 62 (seed 94062, a draw of table115): kept 56 of 60 right, dropped 59 of 60 right; mend 116** (`runs/c940/eye62/`, table116):
  - Kept, 3 Known limits already listed: FirstEnergy's 17,500 MW kind from the next bullet (K47), CenterPoint's cumulative energization chart (K51), CMS's "~660 MW" chart column (K57). 1 not right, mended: K55, below.
  - Dropped, 1 Known limits: Fortis's report of ITC's 1,600 MW at Big Cedar (D3, Q7). Read in full and right: FirstEnergy's 24.8 GW total of two stages (its 6.4 and 1.5 GW are rows); Ameren Missouri's 2.2 GW, Exelon's 18 GW, CenterPoint's 14 GW, AES's 1.2 GW and NiSource's 2.4 GW are rows of the same filings from other sentences; IPALCO's "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW" is a pay metric of its 10-K/A, not load.
  - K55: Dominion's 8-K of 18 May 2026 (the NextEra and Dominion merger deck) gives 132 GW, asked, as Dominion's own ("Keep bold and remove bullet to make a 132 GW paragraph", the slide's template text). Dominion's copy prints the chart's values (132, 21, 51 and 60 GW) before a legend of both parents' companies, "NextEra Energy Resources Dominion VA FPL", with no "NextEra Energy + Dominion" words; NextEra's copy gives the order (60 NextEra Energy Resources, 51 Dominion VA, 21 FPL, 132 in all). So the 132 GW is the combined companies' total and the 21 GW is FPL's, both read as Dominion's own. Dominion VA's 51 GW is named to Virginia Electric & Power, right.
  - It reached the sheets: Dominion's largest asked figure in Part D's quarter of 2026 Q2 and in Part F's check sheet was the 132 GW. Earlier reads called it a Known limits kind (C940-105 K54), but no item of Known limits listed it; item 16 pointed to one that was not there.
  - **Mend 116:** in a sentence holding that legend of two parents' companies, a figure named only to the parent (no company of its own) is the combined companies' chart value: "another body's, by the sentence: a chart of the combined companies". 2 rows change, their whose only.
  - Sheets (preview on table116, `runs/c940/preview116/`): Part D's 2026 Q2 asked line for Dominion moves from the 132 GW to Virginia Electric & Power's 51 GW; Part D's first figures change only Dominion's count of own rows (7 to 5); Part F's check sheet loses the 132 GW's two lines; Part E no change.
  - 2 tests (the 132 and 21 GW; Dominion VA's 51 GW as the guard; 1 fails before); 308 pass. Tree tests 40 passed, 6 skipped. 974 rows, 734 found again, 0 failed.

## 16:53 UTC

- **C940-204, the company a figure is named to, against its parent's other companies (`runs/c940/named_nearest.py`, table115): none named past a nearer sibling; no change.** Of 188 rows whose company is named in the sentence, 147 have it found there by its EIA-861 name or an alias. In none of the 147 is another company of the same parent named nearer the figure (by more than 10 characters). The other 41 are named by a short form the probe does not match: Union Electric as "Ameren Missouri" (10), Oncor (10), ALLETE (5), Interstate Power and Light as "IPL" (4), Cheyenne Light as "Wyoming Electric" (2), and eight others of one or two rows. PPL's "2.3 GW of this load" named to KU from the sentences before (Known limits) lies outside this probe.
- Tests on the merged branch: 306 pass; tree-walking tests 40 passed, 6 skipped (`runs/c940/tests_merged1652.out`).

## 16:52 UTC

- **C940-203, Known limits read against table115 (27 items); main merged into the branch; no change to the table.**
  - Every item that names rows a later mend changed already says so: Black Hills's 600 MW CO copy (mend 103), ConEd's 47 MW kind (mend 112), Oncor's "Other 26 5 GW" (mend 97), FirstEnergy's 6.4 GW state (mend 101), CenterPoint's 8 GW (mend 106), Black Hills's 75 MW option (mend 114). The rest hold on table115, checked by row: CenterPoint's 7.5 GW beside 12.2 GW (23 April 2026), its July chart (3 and 13 GW kept, 9 and 11 GW left out) and its October chart (3, 8 and 11 GW not stated), FirstEnergy's WV ~6 GW left out ("not load: CCGT"). Mend 115 touches no item.
  - origin/main (568fa96bb, chain 900's landing of 10:23 UTC) merged into `wip/c940-large-load` at 46037e076. One conflict, in `docs/state/landing_request_window1.md`: main's rows C920-30 (as marked) and C920-31 taken, this branch's sections after them kept; no line of main's file lost. No file under `site/` differs from main.

## 16:50 UTC

- **C940-202, the reverse of C940-201: rows asked, in study or not stated with an agreement word within 60 characters (`runs/c940/agreement_words.py`, table115): 36, none not right; no change.**
  - 30 right. The agreement word is another figure's or is denied: Oncor's "requests without signed agreements"; AEP's "additional 190 GW of load requests" beside its "Letters of Agreement"; FirstEnergy's ~4 GW "in active contract negotiations" and "expect 1.5 GW to be contracted in the next two weeks"; DTE's ~3 GW "in late-stage negotiations" beside its executed 1.4 GW. Agreements that are not service agreements: DTE's "non-binding agreements" (~1,400 and ~2,100 MW); NorthWestern's "Agreement Status: Letter of Intent" (7 rows); Evergy's "letter of intent signed with Digital Realty"; Black Hills's "progressing toward completion of multiple definitive agreements". Or totals of two stages: FirstEnergy's "Projected data center growth through 2033 of +4,000MW, with +1,100MW under agreement" (not stated) and "Over 7GWs ... including projects under agreement" (asked, C940-189).
  - 6 Known limits already listed: CenterPoint's 8 GW (2), CMS's chart columns ("(In Plan) 900 MW", "~660 MW", "~200 MW >80 agreements"), FirstEnergy's 14,365 MW (C940-72).

## 16:50 UTC

- **C940-201, rows under agreement or in service with a hedge or negation within 80 characters (`runs/c940/hedge_agreement.py`, table115): 20, all right; no change.**
  - The hedge is another figure's: AES's "Signed agreements to support 1.2 GW ... in advanced negotiations for up to" another figure; FirstEnergy's ~8 GW contracted beside "active negotiations concerning approximately 4 GWs"; DTE's executed ~1.4 GW beside "Potential upside to plan with over 6 GW".
  - An approval still to come on a signed agreement: Ameren Missouri's construction agreements "have been signed, subject to MoPSC approval" (2.3 and 3 GW); Southern's "Additional contracts ... have been agreed with customers and are subject to review" (5 and 4 GW).
  - The company's own stage labels: Pinnacle West's "~0.9 GW Currently Served ~4.9GW Not Yet Served" (in service; under agreement as committed load).
  - Q4's default: NorthWestern's "Agreement Status: Letter of Intent + Development Agreement" (under agreement).
  - Other: AEP Texas's "executed Letters of Agreement for approximately 49 gigawatts ..., including prospective load"; DTE's "negotiated its first hyperscale data center contracts"; TEP's agreement "requiring potential power demand of approximately 300 MW".

## 16:49 UTC

- **C940-200, Edison's "none named" read (table115); no change.** 18 of the 19 "none named" parents were read in C940-43 and C940-70. Edison became the 19th with mend 65. Its 93 figures left out are storage (72), "no load word" (15) and its Distribution System Plan's system forecast (6). The only Edison figures within 80 characters of a data-center, large-load, new-load or load-growth word are that forecast's "+4.2 GW +5.6 GW EV Load Non-EV Load" (25 July 2024), the growth of all load, not large load. Its "none named" stands.

## 16:49 UTC

- **C940-199, figures left out for "no load word" with a data-center or large-load word within 60 characters (`runs/c940/noloadword_dc.py`, table115): 19, none missed; no change.** Of 165 such figures, 19 have one of those words close by. Each of AEP's Piketon 10.4 GW, CenterPoint's 17 GW, DTE's 1.4 and ~3 GW, Oncor's 38 and 44 GW, and the joint deck's FPL 8 GW is a row of the same filing from another sentence or copy (checked in table115). The rest are generation (AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center" companies, PPAs; DTE's resource table) or chart values read before (CenterPoint's 5 GWs, the joint deck's 21 GW). All were among those read in C940-123 and C940-135.

## 16:48 UTC

- **C940-198, eye read 61 on table115 (seed 94061, `runs/c940/eye61/`); no mend.**
  - Kept rows: 54 of 60 right, 6 Known limits already listed: NorthWestern's slide of 5 June 2025 with no state (K4, K33); CenterPoint's "two gigawatts of its previously submitted studied load demand" read asked by its nearest words (K11, ERCOT's Batch Zero classes); CMS's ~9 GW split values and "(In Plan)" 900 MW (K12, K30); WEC's 2.2 GW parent copy with no state (K44, C940-192). None not right.
    - Read in full and right: ALLETE's ST Paper "at least 10 MW of customer load" (under agreement, not data centers named); MDU's "request with the SDPUC seeking approval on an electric service agreement to provide up to 50 MW" (under agreement, as NiSource's contract "subject to IURC approval"); FirstEnergy's 6.4 GW of 28 July 2026 with no state since mend 101; Oncor's 10 GW "Energized" (in service, mend 104); Black Hills's 600 MW within "Our data center pipeline of more than 3 GW" (asked).
  - Dropped sentences: 60 of 60 right. Black Hills's 3 GW, 600 MW and 1.8 GW, DTE's "~3 GW could drive over 8% operating EPS CAGR" and CenterPoint's 17 and 14 gigawatts are rows from another sentence or copy; FirstEnergy's "+500 MW since 1Q26" and "increased 137%, or 2.5 GW" are increments; PPL's "approximately 2 GW of generation capacity" for QTS is generation; Fortis's second site and ITC's Big Cedar are Known limits (C940-143, C940-194).
  - Black Hills's release and slides of 4 February 2026 each give a row of 3 GW and 600 MW: the repeat rule joins copies within a document, not across two exhibits of one filing (as for every parent).

## 16:47 UTC

- **C940-197, the one figure not "found again" (table115), and the opening's company count; no change.**
  - Of 955 figures, 954 are found again in their text. The other is PG&E's 1,400 MW in final engineering (in study), slides of 13 February 2025 ("As of 2/4/2025"), from chain 900's PG&E reader. The slide's text prints "MWs Total 5,500 Intake & Preliminary Engineering 4,050 Final Engineering Construction 50", and "1,400" twice elsewhere on the page, apart from its label ("Electric Bill Reduction 1,400 2025 2030 2035"; "5.5 GW 3.5 GW 1,400"). The reader placed it because the total less the other two stages equals it. Read in the saved slides (`runs/c900/raw_pge/0001004980-25-000008_slides.htm`): a figure the document prints, placed by its arithmetic. Right; its row says so.
  - Companies named in rows with a figure: 57 on the written table84, 58 on table115. The new one is Cheyenne Light Fuel & Power, Black Hills's company the 1.8 GW and 75 MW are named to since mend 103. The three largest utilities' lines are unchanged on table115.

## 16:45 UTC

- **C940-196, service year against its words (table115): 332 rows with date words, all as they should be; no change.** 329 take the year their words give. 2 have none: FirstEnergy's chart of 30 July 2025, "beyond 2029F" (6,115 and 11,130 MW), an open end, not a year. 1 lies before its filing and is not in service: Oncor's slide of 2 April 2024, "in 2023" for its 2.6 GW (Known limits, C940-54). The other 642 rows give no date.

## 16:45 UTC

- **C940-195, grid against state (`runs/c940/grid_state.py`, table115): 658 of 659 rows with both agree with EIA-861; no change.** For each row with a state and a grid, a company of its parent is in that state with that balancing authority. The one that is not: Dominion's copy of the joint deck's "8 GW at Florida Power & Light Co" (FL, FPL), a figure at another parent's company, named to the company it is at (mend 64).

## 16:44 UTC

- **C940-194, eye read 60 on table115 (seed 94060, `runs/c940/eye60.sample.out`); the units read; one Known limit added; no mend.**
  - Kept rows: 54 of 60 right, 6 Known limits already listed: Port Washington named by its city, so no state (K35, K41, K46); NorthWestern's slide of 3 September 2025, whose last heading before the customers is South Dakota (K13, K42); CMS's ~9 GW pipeline split values (K40). None not right.
    - Read in full and right: Oncor's Hutto Megasite "including proposed 300 MW data center" (asked); FirstEnergy's "Since April, contracted 2.1 GW of new demand"; NiSource's 2,400 MW Data Center Contract "subject to IURC approval" (under agreement, a contract signed); Oncor's 5.2 GW of medium load forecast data and 122 GW of large load forecast data (not stated); Portland's 1.3 GW pipeline "to be energized in 2028 and beyond".
  - Dropped sentences: 60 of 60 right. Southern's "approximately nine GWs" (19 February 2026) and "16 GWs" (5 November 2026) are rows from another copy; FirstEnergy's WV "4.3 GW" is two stages; the rest are thresholds, generation, peaks, renewables and storage.
    - Two sentences of Fortis's 6-K of 1 August 2025 hold TEP's "full build at the initial site for a total of 600 MW" under negotiation. Asked as Q7 in the opening; default no. Fortis's filings are read for Central Hudson only (the method note), and TEP's own filings give its ~300 MW agreement but not the 600 MW. Not mended, since reading a parent's report of a company that files its own would change the method; added to Known limits, with ITC's Big Cedar 1,600 MW.
  - Verdict files written for eye reads 59 and 60 (`runs/c940/eye59/`, `eye60/`; the draws kept as `*_sample.csv`), so `review_counts.py` counts them. AF-C940-5's share brought to eye read 60 (54 of 60; 57 of 60 in eye read 59, whose one miss was mended).
  - Units (table115): MW 385, GW 315, gigawatts 108, GWs 59, megawatts 57, MWs 19, gigawatt 9, megawatt 3. No figure is followed by "h" (an energy figure), "/" or "ac"/"dc", and none lies outside 5 MW to 400 GW.

## 16:42 UTC

- **C940-193, the qualifiers read (`runs/c940/qualifier_window.py`, table114); mend 115** (table115):
  - The generic reader's rows with no qualifier while the 30 characters before the figure hold a qualifier word or a range: 17.
    - 13 right: a change ("from 13 GW to 36 GW", MDU's "from 225 MW to 350 MW", Con Edison's "growing from 5 to 47 MW"); a year before "to" (AEP's "through 2030 to 69 GW"); FirstEnergy's "+8,800MW" and the like of November 2024, where "+" is the slide's sign of added load, not "more than" (8 rows); MDU's second 50 MW, "an additional 50 MW" (the "Approximately" is the first 50 MW's, which has it).
    - 1 Known limit: Oncor's slide "from 300 MW to 2.6 GW" (2 April 2024).
    - 3 not right, mended: Ameren's 8-K of 28 September 2026, "high load growth scenarios ranging from approximately 2.9 to 3.9 gigawatts ("GW") by 2030, 5 to 6 GW by 2035, and 6 to 9 GW by 2045". The rows took 3.9, 6 and 9 GW without saying they are the upper ends of ranges, where "5-6 GW" says it.
  - **Mend 115:** a bare number then "to" right before the figure is the range's low end ("range from 2.9 (the upper figure taken)"), unless "from" comes before it without "ranging" (a change). 3 rows change, their qualifier only.
  - Also settled: FirstEnergy's 7,000 MW of 8 November 2024, "not sure" in C940-54 for its date "through 2033". The slide reads "Over 7GWs of projected data center demand through 2033": the date is the figure's own. Right.
  - 2 tests (Ameren's ranges; Con Edison's change as the guard; 1 fails before); 306 pass. Tree tests 40 passed, 6 skipped. 974 rows, 734 found again, 0 failed.

## 16:39 UTC

- **C940-192, the same sentence in more than one filing, read the same way? (`runs/c940/same_sentence.py`, table114): 2 groups differ, both already decided; no change.**
  - Grouped by sentence, figure as written and company; a group differs when status, kind, state, grid, whose figure or service date words differ across its filings. Chain 900's readers' rows carry no sentence and are left out (a first run grouped them all together).
  - Otter Tail's 100 MW (15 February and 3 May 2022): the text read before differs, crypto mining then a builder of data centers (C940-158 and C940-175).
  - WEC's "potential to add an incremental 2.2 GWs" in the 10-Qs of 4 August and 30 October 2026: the parent's copy has no state, where the 10-K and the first 10-Q named Wisconsin in the text read before; Wisconsin Electric's copy takes WI as the filer. Port Washington named by its city (Known limits, mend 95).

## 16:38 UTC

- **C940-191, eye read 59 on table113 (seed 94059, `runs/c940/eye59.sample.out`); mend 114** (table114):
  - Kept rows: 57 of 60 right, 2 Known limits already listed (K19: CMS's ~9 GW pipeline split values; K29: CenterPoint's 8 GW, not stated), 1 not right, mended (K49).
    - Read in full and right: Ameren's "estimated total load growth" (2.5, 2.9 and 1.5 GW, not stated, as C940-173); FirstEnergy's "~13GWs of data center demand in the pipeline" (asked; its stage words are the slide's "investment opportunity", the status the same); FirstEnergy's "Additional 1.35 GWs of Contracted demand by 2035"; Quantica's "25 MW ramping to 1,100 MW" (Development Agreement); Cheyenne Light's 1.8 GW "seeking to construct" (asked, as C940-165); WEC's slides with no state (no state on the slide).
  - Dropped sentences: 60 of 60 right. The load figures among them are rows from another sentence of the same document (Avista's 500 MW of 12 June 2026, CenterPoint's 17 and 14 gigawatts of 28 July 2026, NorthWestern's Quantica 500 MW of 31 July 2025, Exelon's 18 GW), thresholds (AEP's tariff table, Idaho Power's Lamb Weston "to exceed 20 MW"), NiSource's option to halve a contract to 1,200 MW, or generation.
  - Not right, mended: K49, Black Hills's 8-K of 3 August 2022, "Black Hills will deliver to the crypto mining customer in Cheyenne, Wyoming, up to 45 megawatts of electric service with an option to expand service to up to 75 megawatts". The 45 MW read not data centers (crypto); the 75 MW, kept as continuing it, read as large load with data centers not named, since "crypto" lies more than 100 characters before it. It was Black Hills's first figure in Part D (C940-45 left it there as a Known limit).
  - **Mend 114:** a figure kept only because it continues the figure before it, whose own words name no load kind, takes the kind of the figure it continues: "not data centers (the figure it continues)". 1 row changes, its kind only; 974 rows, 734 found again, 0 failed.
  - Part D's first figures (preview on table114, `runs/c940/preview114/`): Black Hills's first figure moves from the crypto customer's 75 MW (3 August 2022, under agreement) to its pipeline of 1,000 MW (5 February 2025, asked). Part D by quarter loses the 2022 Q3 line for Black Hills (292 to 291). Part F's check sheet loses its two lines of the crypto customer's 75 MW (Cheyenne Light, WY), since it takes only rows not read as other load. Part E's commission facts: no change.
  - 2 tests (the 75 MW, and the 45 MW guard; 1 fails before); 304 pass. Tree tests 40 passed, 6 skipped.

## 16:33 UTC

- **C940-190, AF-C940-5 brought to table113 (`docs/state/after_freeze.md`, no site file):** the share of kept rows read right that the block's source line would give was eye read 22's 56 of 60 (table66). It is now eye reads 56 and 57 on the table of mends 85 to 113: 53 of 60 each, the rest Known limits, one not sure, none not right.
- AF-C940-2 brought to table113 too: the balancing authorities outside the view's grid keys are now ten, NWMT and WACM added since mend 96 (C940-144) gives a row the balancing authority of the parent's companies in its state. Rows with no grid fall from 228 (table84) to 119.

## 16:32 UTC

- **C940-189, rows equal to the sum of two other rows of the same document (`runs/c940/sum_rows.py`, table113): 87, none a total kept by mistake; no change.**
  - A company's own figure for the whole, beside its parts, each a row by the rules (a pipeline and its signed part are two rows):
    - Exelon's pipeline and its high probability load;
    - Southern's 16 and 20 GW of contracts (the new 4 and 5 GW among them);
    - DTE's 2.4 GW of executed agreements (Oracle 1.4 GW and Google 1 GW);
    - Oncor's 44 GW of Batch Zero requests (27 GW base, 17 GW studied);
    - NorthWestern's "50 MW ramping to 200 MW";
    - WEC's forecast "expecting to add 3.9 GW", whose deck also gives 1.3 GW (Vantage) and 2.6 GW (the I-94 corridor), all not stated; the deck does not say they are its parts (the deck of 6 November 2026 names its 4.9 GW's parts in a footnote).
  - Two totals of two stages are kept because the company names the whole in its own words:
    - Pinnacle West's "committed load has increased to 5.8 GW" (~0.9 GW currently served, in service; ~4.9 GW not yet served, under agreement), read under agreement as committed;
    - FirstEnergy's "Over 7GWs of projected data center demand through 2033", the slide's "projected data center growth in the pipeline, including projects under agreement", read asked (a rule of session 26009: a total whose parts are given beside it stays a row). Its date was already "not sure" (C940-54).
  - The rest are round numbers that happen to add up (DTE's 1 GW Google plus another figure; FirstEnergy's cumulative chart points).

## 16:30 UTC

- **C940-188, service dates and states against the figure (table113): no change.**
  - Service-date words: in all 192 rows that have them, the words stand within 100 characters of the figure (`runs/c940/date_window.py`).
  - States "named in the sentence": 49 of 153 are named more than 150 characters from the figure (`runs/c940/state_window.py`). 47 are right:
    - the state is in the company's name at the head of the sentence (Ameren Missouri, AES Indiana, AEP Texas, PPL's "In Pennsylvania");
    - or in the slide's title or closing line ("Sempra Texas", WEC's Wisconsin slides, NorthWestern's "existing Montana tariffs", CMS's "across Michigan", and Black Hills's 600 MW "in our five-year plan ... through our innovative tariff in Wyoming").
  - 2 are Known limits, Black Hills's 3 GW pipeline. On 5 November 2025, "3 GW+ of data center load requests" reads WY from a project's name ("Ready Wyoming transmission expansion project"). On 4 February 2026, "Our pipeline exceeds 3 GW" reads WY from the tariff named later in the sentence ("through our innovative tariff in Wyoming"). Neither sentence says the whole pipeline is in Wyoming. These are the cases Known limits already names (a state named anywhere on the slide or inside a name counts).

## 16:29 UTC

- **C940-187, the stage against the figure's own window (`runs/c940/status_window.py`, table113): 42 rows, all right or Known limits; no change.** The probe lists rows whose 60 characters either side hold one other stage's words and none of their own.
  - NorthWestern's slides (31 rows): the window stops before the item's own status. The slides say "Letter of Intent + Development Agreement" (November 2025 and February 2026) and, from May 2026, "Study Load: ... Agreement Status: Development Agreement". Under agreement is the slide's status (Q4's default).
  - Read in full and right (7 rows): Ameren Missouri's 2.8 GW "under electric service agreements"; Black Hills's 1.8 GW "progressing toward completion of multiple definitive agreements" (asked); DTE's 1.4 GW Oracle "approved and construction started"; Duke's 7.6 GW "secured under Electric Service Agreements"; FirstEnergy's 1.5 GW "expect ... to be contracted in the next two weeks" (asked); MDU's "additional 50 MW expected to be fully online" (under agreement, beside the 50 MW "currently online", in service).
  - The probe's own fault (2 rows): DTE's "4 GW" was found inside "2.4 GW".
  - Known limits (2 rows): Oncor's 27 GW of base load (Batch Zero classes).

## 16:28 UTC

- **C940-186, the kind against the figure's own window (`runs/c940/kind_window.py`, table113): 2 rows, both right; no change.** The probe lists rows read data centers whose 80 characters either side name only other load, and rows read not data centers whose window names only data centers. Two did:
  - Oncor's "Data Cen ter / IT 356 210 GW" (5 November 2025): the label is split in the text, so the data-center word is not found in the window. It reads data centers by its label (mend 69).
  - Oncor's "Utility + Government 4 GW" (5 November 2026): not data centers by its label. The window's data-center words belong to the next cell, "non-data center LC&I requests".

## 16:27 UTC

- **C940-185, figures not taken, table113: 1,672 (table84: 1,639), and a fresh draw of 60 (eye read 58, seed 94058, earlier draws left out, `runs/c940/eye58/`): no change.**
  - The rise is repeats, 123 to 154 (mends 103 and 107 join more copies), and "an earlier value" 61 to 64: Oncor's 17, 8 and 44 GW of the chart's earlier quarter (mend 104, C940-156). The other reasons count as before, but "not load" 828 to 827: Oncor's "Other 26 5 GW", a row since mend 97 (C940-180).
  - 60 of 60 rightly left out:
    - thresholds (Southern's "greater than 100 MWs" contracts, Idaho's 20 MW special contracts, Xcel's 50 and 100 MW tariffs, Utah's 100 MW law, a Delaware bill's "30+ GW");
    - generation, storage and renewable programs;
    - peaks (ConEd's 12,610 MW, AEP's "more than 60 gigawatts", Oncor's 31 and 31.4 GW);
    - transmission capacity (AEP's 765 kV lines' 3.2 GW);
    - FirstEnergy's deck totals of two stages;
    - PG&E's "1 GW = 1% Or More Electric Bill Reduction", a sensitivity;
    - CenterPoint's "~61GW" with no label, as in C940-135.
  - One reason is loose: Xcel's "5,300 MW to 10,200 MW of nameplate capacity" of resource needs (N37) is left out as "an earlier value". It is the low end of a range of generation, and rightly left out.

## 16:26 UTC

- **C940-184, repeats counted again on table113 (`runs/c940/repeats_count113.out`); method note updated.** Of 955 figures, the generic reader's extra rows that repeat a figure of the same document under another date or state fall from 29 (table84) to 15: another service date 12, another state 1, both 1, another period or grid 1. Mends 103 (C940-155) and 107 (C940-162) now join a copy with no stage, or with no state where the dates agree, to its stated copy. Chain 900's readers' 27 are as before. The method note's "same counts ... on the next one built" said otherwise; it now gives both counts.

## 16:25 UTC

- **C940-183, a sixth question for you (Q6, in the opening's "Waits for you"):** AES's 310 MW of retail supply to data centers in Ohio (4 rows). Eight eye reads marked it not sure; no decided ruling covers it (`docs/reviews/` searched for "retail supply"). Default: it stays as read. The method note's rule closest to it, "agreements to sell power to data-center companies, beside a power purchase backlog, are not load", is about power purchase agreements; this one is retail supply, kept apart from the backlog.

## 16:25 UTC

- **C940-182, eye read 57 (table113, seed 94057, `runs/c940/eye57/`): no change.**
  - Kept rows: 53 of 60 right. 6 are Known limits:
    - NorthWestern slides with no state read (K16, K17);
    - Oncor's request chart of 3 March 2025, whose labels come before its values, so its 8 GW ("Other Large Load" by position) reads the kind of the sentence's data centers (K30);
    - CenterPoint's two quarters (K35);
    - WEC's "Oracle 1,300 MW" (K41);
    - the merger deck's template text (K50).
    1 is not sure: AES's 310 MW (K25), as before.
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - repeats in the same document (AES Ohio's 900 MW; AEP's "balance of the approximately 10.4 GW"; Black Hills's 1.8 GW, 3 GW and 600 MW; CenterPoint's 12.2 GW; Ameren Missouri's 2.2 GW; DTE's ~3 GW);
    - changes (FirstEnergy's WV "increased 137%, or 2.5 GW");
    - generation and capacity (PPL's Invitium 2 GW for QTS and 5 GW of turbines; PJM's 6,800 MW procurement; PNM's PPAs);
    - thresholds and counts (Xcel's and CMS's 100 MW tariffs, Oncor's 172 requests "each seeking 100 megawatts or more", APS's "over 25 MW");
    - ITC's 800 MW phases (another Fortis company's);
    - system peaks (ERCOT's 159,000 MW, Black Hills's 439 MW).

## 16:24 UTC

- **C940-181, Part F's check sheet, table84 to table113, read line by line (`runs/c940/preview113/part_f_check_sheet.csv`; nothing written).** The sheet sets one figure per utility and stage, the latest filing's largest, beside other sources. Every change follows from a mend:
  - CMS, under agreement: 1,000 MW (28 July 2026) becomes 195 MW. The latest filing is now the deck of 27 October 2026, whose "~195 MWb signed YTD" is read since mend 109.
  - AEP, not stated: 69 GW (30 July 2026) becomes 63 GW (5 May 2026). The 69 GW is one figure given twice, and since mend 103 (C940-155) it is a row only with its stage, under agreement.
  - Black Hills: the 1.8 GW and the 75 MW are now named to Cheyenne Light, Fuel & Power (WY, WACM); the 600 MW reading CO is gone (mend 103).
  - IDACORP's 2,000 MW and ConEd's 47 MW leave the sheet (not data centers, mend 112).
  - States and grids filled where the table now gives them: AES OH and PJM; Avista WA; CenterPoint TX; KU KY; MDU ND. Evergy's grid is written SWPP, the balancing authority's code, where the old sheet had SPP.

## 16:23 UTC

- **C940-180, the 26 Known limits read again on table113; 6 updated, none taken out.** Each one that names a row was checked against table113's rows (`runs/c940/table113/`).
  - 4 no longer hold for the row they name, because a later mend changed that row. Each now says so:
    - Black Hills's 600 MW reading Colorado (two limits): that copy, with no stage, has been a repeat and no row since mend 103 (C940-155).
    - FirstEnergy's 6.4 GW reading WV from the next bullet: mended by mend 101 (C940-153) for decks set out with ■ bullets; the limit stays for slides without them.
    - Oncor's "Other 26 5 GW" cell left out: a row since mend 97 (C940-150).
  - 2 were made more exact:
    - CenterPoint's 8 GW: all three rows are now not stated (mend 106).
    - ConEd's 47 MW: now reads not data centers (mend 112).
  - The other 20 hold as written. Among them: WEC's and Evergy's data-center company names; FirstEnergy's ~95 GW and 17,500 MW kinds; WV's ~6 GW left out; Exelon's cluster study named to ComEd; CenterPoint's two quarters on one slide; Oncor's Batch Zero classes (the 17 GW of 6 August 2026 in study in all three copies); PPL's 2.3 GW named to KU; Black Hills's 75 MW option; AES Indiana's 390 MW; NextEra's 16.5 GW; the cumulative energization chart.

## 16:21 UTC

- **C940-179, what the next write changes (table84, written at 14:32 UTC, to table113, mends 85 to 113): sheets built aside in `runs/c940/preview113/`; nothing written.**
  - Rows: 1,004 to 974 (under agreement 369 to 367, asked 364 to 355, not stated 179 to 162, in study 46 to 45, in service 27 to 26, none named 19 as before); 32 parents with rows, as before.
  - Part D's first figures (`part_d_first.csv`): 3 of 53 parents change. Part D leaves out rows read "not data centers" (its filter since session 26018), so after mend 112:
    - IDACORP has no first figure: its one figure, 2,000 MW of interest from cryptocurrency mining (2022), is not data centers.
    - ConEd has no first figure: its one figure, the Port Authority Bus Terminal's 47 MW, is not data centers.
    - Otter Tail's first moves from the crypto miner's 100 MW (15 February 2022, under agreement) to the data-center builder's 100 MW (3 May 2022, not stated).
    The other lines that differ change only in counts.
  - Part D by quarter: 305 to 292 lines. Part F's check sheet: 252 to 245 lines (89 lines differ). Part E's commission facts: no change.

## 16:20 UTC

- **C940-178, the same figure in several filings read to different statuses (`runs/c940/status_drift.py`, table113): 7 groups, all as the documents say; no change.**
  - The change is the documents': NorthWestern's letters of intent that became development agreements (Sabey's 50 MW, Atlas Power's 75 MW, the 150 and 250 MW customer) and MDU's 180 MW Applied Digital agreement, in service from the 10-Q of 8 May 2025 ("began to provide power").
  - DTE's 4 GW of opportunities: asked in all nine filings; only the label of the kind differs (the words before it, or the sentence).
  - Otter Tail's 100 MW: two filings, two descriptions of the customer (crypto mining, February 2022; a builder of data centers that "support Bitcoin mining", May 2022), as C940-175.
- Probes run again on table113: not-stated rows with stage words 10 of 162, as before; unseen figures and unseen sentences 0; unkeyed sentences 51, the same as read (C940-167).
- Part E: all 51 commissions are in `docs/state/c940/part_e_sites.csv` (the last eight at 13:31 UTC); no state is left.

## 16:17 UTC

- **C940-177, eye read 56 (table113, seed 94056, `runs/c940/eye56/`): no change.**
  - Kept rows: 53 of 60 right; 7 Known limits:
    - Oncor's Batch Zero 27 GW (K9);
    - Oncor's 2.6 GW "in 2023" (K15);
    - CenterPoint's cumulative energization chart (K26);
    - the merger deck's template text (K36);
    - three NorthWestern slides whose state is not read (K31, K50, K57).
    None not right, none not sure.
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - repeats in the same document (CenterPoint's "these approximately 14 gigawatts", PPL's "if all 13 GW come online", Black Hills's 600 MW and 1.8 GW, Southern's 16 GW, Dominion's 10.4 GW ESA);
    - generation and PPAs (AES's 2.2 GW of agreements with hyperscalers and 5.9 GW of PPAs, Xcel's 1,900 MW of clean energy resources, PNM's resources);
    - thresholds (AEP's "25 MW or more", Evergy's 75 MW, NorthWestern's 5 to 49 MW, WEC's 500 MW VLC tariff);
    - system forecasts (ERCOT's Permian 26.4 GW, Pinnacle West's GWh);
    - Fortis's 500 to 700 MW second site (another Fortis company's, as in C940-143);
    - PG&E's "Incremental Load 1,000 MW", an example in a slide on what new load does for bills.
  - The sampler's own lists are kept beside the verdicts (`kept_60_sample.csv`, `dropped_60_sample.csv`).

## 16:15 UTC

- **C940-176, Exelon, PG&E and FirstEnergy read (table113: 37, 48 and 177 rows); no change.** With these, every company's rows have been read whole (C940-165 to C940-176).
  - Exelon (27 groups, most through chain 900's reader, read by measure words): the pipeline and its parts (17 to 25 GW; phase 1 and cluster studies, in study), TSAs of 6.5+ GW and the committed 18 and 19 GW (under agreement); "high probability load" (2, 9 and 11 GW) stays not stated, the default the prompt names.
  - PG&E (28 groups): its slides' pipeline by stage and quarter (construction and interconnection construction agreements, under agreement; final engineering, in study; application and preliminary engineering, asked), the releases' 10, 12 GW, 2, 3.6 and 4.6 GW, and the 174 MW in service since 2024. Two decks give different figures for the same quarter, as the documents do: the deck of 23 April 2026 gives March 2026's application stage as 650 MW and final engineering as 3,550 MW; the deck of 23 July 2026 gives 1,700 MW and 3,110 MW for the same quarter. Both are kept, each with its filing.
  - FirstEnergy (57 rows apart from the 120 points of the cumulative chart, a Known limit): right or already listed (the 14,365 MW of C940-72, the 5.6 GW's state of mend 105, West Virginia's 4.3 GW of two stages, not stated). The deck of 1 June 2026: "Additional 1.35 GWs of Contracted demand by 2035 up 32% since 1Q26 (4.3 GW)"; 4.3 and 1.35 GW agree with the "Up to 5.6 GW" beside it.

## 16:14 UTC

- **C940-175, every row of the remaining 34 companies read (Dominion, Southern, NextEra, PGE, Avista, Evergy, TEP, ALLETE, IDACORP, PSEG, NiSource, Otter Tail and 22 with one row); mends 112 and 113** (`runs/c940/probe_ns/*_rows111.out`, `singles112.out`):
  - Right, or already listed: Dominion's and NextEra's copies of the merger deck (Dominion VA's 10.4 GW under ESAs, 11.1 GW under construction letters, 29.5 GW under engineering letters; the template text's 21, 51, 130 and 132 GW, Known limits; NextEra's 16.5 GW of federal hubs, Q5); Southern's contracts (8, 9, 11, 13, 16 and 20 GW, under agreement); PGE's executed contracts (430, 473 and 420 MW) and requests (1.3 and 1.7 GW); Avista's 125 MW growing to 500 MW; Evergy's ESAs (1.9 to 2.6 GW); TEP's 300 MW; NiSource's Alphabet, Microsoft and data center contracts (300, 788 and 2,400 MW); PSEG's inquiries (6.4, 9.4 and 11.8 GW); Cleco's 430 MW; Duke's 7.6 GW.
  - Not right, mended (6 rows): IDACORP's "approximately 2,000 MW of potential customer interest from this industry" (four filings of 2022 and early 2023), the industry being "commercial and industrial cryptocurrency mining operations" in the sentence before; Otter Tail's 100 MW of 15 February 2022, a customer in "crypto mining"; ConEd's Port Authority Bus Terminal, 5 to 47 MW, under "Electrification". They read "data centers not named"; mend 89 reads data centers from the text before a sentence, but other load named there was not read.
  - **Mend 112:** when the sentence names no kind and the text read before it names other load but not data centers, the row is not data centers, by that text. Tests: two in `TestMendHundredTwelve` (a guard: data centers named before still come first).
  - Not right, mended (19 rows): the "none named" rows (a parent with no figure) carried a load kind, "data centers (the words after it), the reader's measure", read from their own note ("no MW or GW figure of data-center or large load in 209 documents"). **Mend 113** (`build_table.py`, now the function `fill_kind`): a row with no figure has no kind. Tests: two in `TestMendHundredThirteen`.
  - Not sure: Otter Tail's 100 MW of 3 May 2022 is not stated; the sentence before says "Otter Tail Power added new load with a customer that is a builder and operator of next-generation data centers", which may mean the load is served, or contracted.
  - 302 tests pass. Table113: 974 rows, 734 found again, 0 failed. Waits for the lock. With this, every company's rows have been read whole (C940-165 to C940-175), but FirstEnergy's 177, PG&E's 48 and Exelon's 37, most of them from chain 900's readers. ("PGE" above is Portland General Electric.)

## 16:10 UTC

- **C940-174, every Black Hills, Pinnacle West, PPL, AES and Alliant row read (table111: 85 rows in 57 groups); no change** (`runs/c940/probe_ns/*_rows111.out`, `continue_kind111.out`):
  - All right but the 310 MW already "not sure" (AES's retail supply "to support data centers throughout Ohio": whose load, the filing does not say).
  - Black Hills: the crypto customer in Cheyenne (45 MW, with an option to 75 MW, 2022), the 500 and 600 MW plan figures (not stated where "expect to serve" or "plan includes", asked where called pipeline), the pipeline of 1 GW and then 3 GW, and the 1.8 GW Cheyenne project (asked). The 75 MW reads plain large load where the 45 MW before it reads crypto: the kind is read from each figure's own words. Of all figures that continue the one before in the same sentence, it is the only one whose kind differs from the other figures' in a way that matters (`continue_kind111.out`, 5 rows; the other 4 differ only between "data centers" and "the sentence names data centers").
  - Pinnacle West: the 640 MW of data-center capacity needs by 2035 (2022, not stated) and the 5.8 GW of committed load (November 2026: ~0.9 GW currently served, in service; ~4.9 GW not yet served, under agreement).
  - PPL: Pennsylvania's pipeline (60 GW of potential projects, 13, 31.8 and 35.3 GW in advanced stages of planning, asked; 11 and 11.4 GW under signed agreements and 6.5 and 8.5 GW under construction, under agreement) and Kentucky's (13.7 and 14.7 GW pipeline, 11.6 and 12.8 GW of data-center opportunities, asked; 1.3 and 2.3 GW under signed agreements).
  - AES and Alliant: signed and contracted data-center load (AES Ohio's 900 MW and 2.1 GW; Alliant's 1.9, 2.1, 3 and 3.4 GW, QTS's 900 MW and Iowa's 370 MW), and AES Indiana's 390 MW "sufficient to provide ... by the end of 2029" (not stated).

## 16:09 UTC

- **C940-173, every Ameren, AEP and CenterPoint row read (table110: 91 rows); mend 111; three Known limits brought up to date** (`runs/c940/probe_ns/ameren_rows110.out`, `aep_rows110.out`, `centerpoint_rows110.out`):
  - AEP: all 27 groups right (Piketon's 10.4 GW and 800 MW asked, by Samuel's ruling; contracted load 24, 28, 56, 69 and 84 GW; AEP Texas's Letters of Agreement 36, 45 and 49 GW; 190 GW of requests; "expected to grow to 63 GW" and "expect to serve more than 20 gigawatts" not stated).
  - CenterPoint: 34 groups. All right or Known limits already listed (the two-quarter 7.5 GW; the charts of cumulative energization by year). The 8 GW of 23 April 2026 is now not stated in both its copies (mend 106).
  - Ameren: 16 of 17 groups right. Not right, mended: "Construction agreements have been signed with developers representing an additional 1.2 gigawatts of demand that has not been secured through electric service agreements" (6 November 2026) was under agreement, rightly, but its stage words were the agreements the sentence says it lacks.
  - **Mend 111:** stage words after "not been secured (signed, executed, contracted, covered) through (under, by, with, in)" are denied. 1 row's stage words now "Construction agreements"; nothing else moves. Tests: two in `TestMendHundredEleven`; 298 pass. Table111: 974 rows, 734 found again, 0 failed. Waits for the lock.
  - Known limits: the line on CenterPoint's 8 GW now says mend 106 mended the slide's copy; the line on ERCOT's Batch Zero classes now says mend 104 mended Oncor's slide of 5 November 2026; the charts of cumulative energization by year, cited as a Known limit by eye reads 46 and 49 but not listed, now have their own line (CenterPoint's 28 July 2026 chart keeps 3 and 13 GW and leaves out 9 and 11 GW).

## 16:07 UTC

- **C940-172, every MDU row read (table110: 50 rows in 15 groups); no change** (`runs/c940/probe_ns/mdu_rows110.out`):
  - All 15 groups right. Applied Digital's first campus, 180 MW, reads under agreement through February 2025 and in service from May 2025 ("began to provide power"); the second, 225 MW asked of the NDPSC in October 2023 and raised to 350 MW, under agreement, then 50, 60 and 280 MW "currently online" (in service), with the 100 MW parts "expected to be online" keeping the agreement's stage; the 430 MW HPC campus (August 2026) under agreement; the 50 MW data center near Leola, SD, under agreement in twelve filings.
  - The 10-Qs of 7 November 2024 and 20 February 2025 give both the 225 MW request and its raise to 350 MW; both are rows, each a sentence of its own (the rule on a figure a sentence changes holds within one sentence).

## 16:06 UTC

- **C940-171, every Sempra (Oncor) row read (table110: 80 rows in 63 groups); no change** (`runs/c940/probe_ns/sempra_rows110.out`):
  - 59 groups right. Oncor's queue reads quarter by quarter, the data-center and other-industry parts beside it (156, 186, 210, 255, 271, 282 and 293 GW from data centers; 16 to 22 GW from other industry; 4 GW of crypto-mining), its "Active Requests Load" tables row by row, and Batch Zero's stages: 44 and 45 GW submitted, 27 and 24 GW base load and 19 and 14 GW eligible or conditional (asked), 17 and 21 GW studied (in study), 8 and 10 GW energized (in service), ~9 and ~10 GW with technical studies (in study). ERCOT's forecast inputs (122 GW of large load forecast data, 5.2 GW medium) are not stated.
  - 4 groups are Known limits already listed: the slide of 2 April 2024 (one facility's 2.6 GW with "pipeline" and "in 2023" from other columns; the Permian's 26 GW forecast for 2040) and of 6 August 2024 (24 GW of Permian demand read as data centers; "15 GW 25 GW interconnection and premise count").

## 16:06 UTC

- **C940-170, every WEC row read (table110: 99 rows in 26 groups); data-center companies named beside "large load" rows; no change** (`runs/c940/probe_ns/wec_rows110.out`, `runs/c940/probe_ns/dc_names110.out`):
  - WEC: all 26 groups right. 77 rows are not stated, as WEC gives forecasts ("Sales Growth Forecast ... expecting to add 4.9 GW", "1.3 GW of Demand Forecasted through 2031"); 22 are asked, the "potential" of Vantage's Port Washington site (3.5 GW) and of its further 2.2 GW. The decks whose words name southern Wisconsin or "SE WI" carry WI; those naming only "the I-94 Milwaukee to Chicago corridor" or "Milwaukee Cloverleaf site" carry no state.
  - Rows whose kind is "large load" with a data-center company named within 60 characters of the figure: 19. 14 already read "the sentence (or the text read before it) names data centers". 5 read "data centers not named": WEC's footnote of 6 November 2026 and its copy ("*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW and 400 MW of additional growth", four figures) and Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026). The reader reads a kind from words, not from a company's name; added to Known limits.

## 16:05 UTC

- **C940-169, every NorthWestern row read (table110: 94 rows in 46 groups); no change** (`runs/c940/probe_ns/northwestern_rows110.out`):
  - All 46 groups right. The slides' three Montana customers read in order: Sabey Data Centers 50 MW growing to 250 MW, then 200 MW (letter of intent, then development agreement, terminated by 5 November 2026); Atlas Power 75 MW to 150 MW; Quantica 175 MW to 500 MW by 2030 (letter of intent), then 25 MW to 1,100 MW (development agreement). The 10-Qs' and releases' combined figures follow: 75 to 400 MW (letters of intent), 175 to 1,100 MW, 150 to 1,500 MW (development agreements), 75 to 1,250 MW (the remaining agreements).
  - Each combined figure is two rows on its day, the release (chain 900's sentences, read by the generic reader) and the 10-Q, as the method note keeps one sentence in two documents. The release's copies name no state, as their sentences name none (but 31 July 2025's, "in Montana"); the 10-Qs' take Montana from the sentence before, except 5 November 2026, whose two sentences before name none. NorthWestern's slides of 5 June and 3 September 2025 give their items no state: they sit under a heading that names none (already read in eye reads 48 and 49, C940-145 and C940-147).

## 16:04 UTC

- **C940-168, every DTE row read (table110: 81 rows in 43 groups of figure, stage, state, date and kind); no change** (`runs/c940/company_read.py`, `runs/c940/probe_ns/dte_rows110.out`):
  - All 43 groups right. The story reads in order: Switch's non-binding term sheet for 1.4 GW (December 2024, asked); three non-binding agreements of ~2,100 MW (February to May 2025, asked; the February one is mend 110's); "advanced discussions ... over 3 GW" and "~3 GW in late-stage negotiations" (asked); the 1.4 GW Oracle agreement executed (October 2025) and approved (under agreement from then on); Google's 1 GW agreement (March 2026, contracts submitted, then approved); "2.4 GW of executed agreements", the two together, kept beside its parts as the method note allows; the further 2 GW, 3-4 GW and 5-6 GW pipeline (asked, the high end of each range).
  - The same 1 GW or 1.4 GW given twice in one deck, once with a ramp year ("expect load to ramp up in 2028") and once without, is two rows, as the repeat rule of session 26005 keeps a figure restated with another service date.

## 16:03 UTC

- **C940-167, sentences the extract left out for want of a key word; no change** (`runs/c940/unkeyed_sentences.py`, `runs/c940/probe_ns/unkeyed_sentences.out`):
  - The saved text of every document read again for sentences with a MW or GW figure, "load" or "demand", and an agreement, contract, pipeline or request word, but no generation word, that neither name large load by the extract's key words nor follow a sentence that does: 51 sentences, 15 companies.
  - 1 is a large load the table lacks: ALLETE's 10-K for 2021, "Minnesota Power could supply between 45 MW and 50 MW of load under a 10-year power supply contract with PolyMet that would begin upon start-up of operations." Added to Known limits; the extract's key words are not widened for one sentence, as that would change what every document gives.
  - 2 are Fortis's report of TEP's 300 MW data-center agreement, which the reader leaves to TEP's own filings (another Fortis company's). The other 48 are thresholds (ALLETE's "10 MW or more of customer load", Ameren Missouri's and Idaho Power's tariff terms), DTE's MIGreenPower subscriptions, curtailment contracts, wholesale supply, purchases and transmission contracts.

## 16:02 UTC

- **C940-166, figures the reader could not see; mend 110** (`runs/c940/unseen_figures.py`, `runs/c940/unseen_sentences.py`):
  - Every MW or GW token in the extract's sentences that the figure pattern does not see, after mend 109: one, DTE's deck of 13 February 2025, "Signed a third non-binding agreement with additional party, increasing current potential data center load to ~2,100 MW2, will drive ~40% sales growth". The footnote digit on the unit hid the figure.
  - **Mend 110:** a unit followed by one footnote digit and a space or comma is a figure ("MW2025" is not). 1 row new: DTE's 2,100 MW of 13 February 2025, asked, MI. Now no MW or GW token in the extract is unseen but MWh, MWac, MWdc, MW-day and MWe.
  - The extract's own sentence filter used the old pattern, so a sentence whose only figure carried such a mark could have been left out of the extract. The saved text of every document read again: 2 such sentences, both PGE's 10-K ("New Large Load Direct Access program, which is capped at 119 MWa in total"), where MWa is average megawatts, not a footnote. Mend 109's letters are now b or c only; nothing in the table moves.
  - Tests: three in `TestMendHundredTen` (guards: "MW2025", "119 MWa"); 296 pass. Table110: 974 rows, 734 found again, 0 failed. Waits for the lock.

## 15:58 UTC

- **C940-165, every CMS row read (table108, 34 rows); mend 109** (`runs/c940/probe_ns/cms_rows108.out`):
  - 24 right: the releases' and 10-Qs' "reached an agreement with a new data center ... up to 1 GW" (five filings), "~230 MW contracted" for Switch (four decks), the 1,350 MW "cumulative contracted load since 2015", the yearly "incremental load" figures (not stated), "~9 GW pipeline opportunity", and the "Online" 450 MW (three decks).
  - 9 Known limits, all of the new-load chart already listed: the ~9 GW pipeline's split values ("4 - 5 GW 1½ - 2 GW 1 - 2 GW", six rows in three decks) read by the nearest words, the two equal 2 GW values joined; Switch's "(In Plan) 900 MW"; "100 MW signed YTD" twice in one deck joined; the unlabelled "~660 MW" (28 April 2026) read as data centers from the slide's names before it.
  - 1 not right, mended: CMS's slide of 27 October 2026, "Corning Inc. ~100 MWb signed in 2025 450 MW Onlineb ~195 MWb signed YTD". The footnote letter is set on the unit, so "~100 MWb" and "~195 MWb" were not figures at all: neither rows nor dropped. In the whole extract these are the only two figures with such a letter.
  - **Mend 109:** a unit followed by one footnote letter (a, b or c) and a space is a figure; "MWh" and "MWac" are not. 2 rows new (100 MW and 195 MW, under agreement, MI); the 450 MW beside them now takes its kind as in the April deck ("the sentence names data centers"). Tests: two in `TestMendHundredNine`; 293 pass. Table109: 973 rows, 733 found again, 0 failed. Waits for the lock.

## 15:55 UTC

- **C940-164, eye read 55 (table108, seed 94055); no change** (`runs/c940/eye55/`):
  - Kept rows: 56 of 60 right; none not right; 3 Known limits (CMS's new-load chart twice; CenterPoint's earlier-quarter 7.5 GW); 1 not sure (Oncor's "25 GW interconnection and premise count", as in eye read 23).
  - Dropped sentences: 60 of 60 right (PPL's "Invitium Energy has agreed to terms with QTS for approximately 2 GW of generation capacity", generation; repeats whose rows stand: Evergy's 1.4 GW with Digital Realty, AES's 1.2 GW, Avista's paused 500 MW, Black Hills's 1.8 GW, DTE's 1.4 GW, CenterPoint's 12.2 GW; Fortis's TEP 300 MW).

## 15:55 UTC

- **C940-163, two probes on table107; mend 108** (`runs/c940/probe_ns/`):
  - "Not stated" rows whose own words, 160 characters either side of the figure, hold a stage word: 10 of 162 (`runs/c940/notstated_stagewords.py`). All 10 right: AEP's 63 GW "expected to grow" after 7 GW signed; CenterPoint's two "expecting" and "expected to be energized" 8 GW (mends 52 and 106) and its 2030E forecast; CMS's ~200 MW beside ">80 agreements" and ~660 MW unlabelled in a chart; FirstEnergy's projected 4,000 and 3,000 MW beside "+1,100MW under agreement"; its 14,365 MW total of a "Pipeline Contracted" legend; its WV 4.3 GW "contracted and pipeline".
  - Rows whose kind is data centers from words after the figure, where those words lie past another figure or more than 60 characters on: 9 of 323. 6 right. 2 not right, mended: PGE's "1.7 GW of additional incremental large load requests through 2028 and 2032 Oregon's data center legislation" (12 May 2026) and NextEra's "15 GW of large load hubs by 2035 1. 2025 - 2032E CAGR SaaS revenue enabled by AI partnership" (18 May 2026). 2 Known limits, added: FirstEnergy's "~95GWs in large load studies Cumulative Data Center Demand" (30 July 2025) and CenterPoint's "7.5GWs 50% load growth Now expected TWO years faster ... Data center load" (19 February 2026). CMS's "1½ - 2 GW" under "Manufacturing" is the CMS chart's Known limit.
  - **Mend 108:** a figure whose own words call it large load ("of additional incremental large load", "of large load hubs") takes no kind from data-center words more than 40 characters past them. 2 rows now "large load; the sentence names data centers"; a guard keeps "large load requests from data centers" data centers. Tests: three in `TestMendHundredEight`; 291 pass. Table108: 971 rows, 731 found again, 0 failed. Waits for the lock.

## 15:52 UTC

- **C940-162, eye read 54 (table106, seed 94054); mend 107** (`runs/c940/eye54/`):
  - Kept rows: 56 of 60 right; 1 not right, mended; 3 Known limits (CMS's new-load chart, three times: Switch's 900 MW "(In Plan)" takes the chart's "Pipeline"; "~110 MW" and "~100 MW signed").
  - Not right (K17): Black Hills's release of 4 February 2026 gives "pipeline of more than 3 GW, including 600 MW in five-year plan" (no state, no date) and "with 600 MW in our five-year plan by 2030 ... in Wyoming" (WY, "by 2030"): one figure, two rows. Mend 102 joins a copy with no state to the copy with one state only when their date words are equal.
  - **Mend 107** (`build_table.py`): the date words agree when they are equal or one copy's are empty, as in mend 103. 4 rows go, each a repeat: Black Hills's 600 MW, NorthWestern's 500 MW of 12 February 2026 (Quantica), and WEC's 3.2 GW in its decks of 6 November and 4 December 2026, whose kept copy ("Includes Microsoft/SE WI", WI) carries no date words, so the other copy's "Through 2031" is not in the table for them. Tests: two in `TestMendHundredSeven` (a guard: "by 2032" and "by 2030" stay two figures); 288 pass. Table107: 971 rows (asked 354, in study 45, under agreement 365, in service 26, not stated 162, none named 19); 731 found again, 0 failed. Waits for the lock.
  - Dropped sentences: 60 of 60 right (repeats: AEP's 63 GW, Ameren Missouri's 2.2 GW, Sempra's ~19 GW, Black Hills's 1.8 GW; FirstEnergy's WV 4.3 GW "contracted + pipeline", two stages; Fortis's ITC substation and upgrades; Black Hills's 2.7 GW resource mix).

## 15:49 UTC

- **C940-161, eye read 53 (table105, seed 94053); mend 106; two corrections** (`runs/c940/eye53/`):
  - Kept rows: 56 of 60 right; 1 not right, mended; 3 Known limits (CMS's new-load chart, twice; Oncor's April 2024 regional slide with the Permian's 26 GW forecast for 2040).
  - Not right (K55): CenterPoint's slides of 23 April 2026, "Firmly Committed Large Industrial Load ~12.2GWs ~7.5GWs 8GWs of data center load expected to be energized by 2029". Mend 52 stopped the release's "expecting 8 gigawatts" from taking "committed" from the figure before it; on the slide the expectation is written after the figure, and the 8 GW was still under agreement.
  - **Mend 106:** a figure followed, within its own words, by "expected to be energized" takes no stage from the figure before it. 1 row now not stated; the 12.2 GW keeps "under agreement". Tests: two in `TestMendHundredSix`; 286 pass. Table106: 975 rows, 735 found again, 0 failed. Waits for the lock.
  - Dropped sentences: 60 of 60 right (repeats whose rows stand: Black Hills's 1.8 GW in Cheyenne, Ameren Missouri's 2.2 GW, Southern's 16 GWs; Oncor's transmission projects "expected to support approximately 14 gigawatts", what transmission can carry; NiSource's 4,920MW of capacity; Fortis's TEP).
  - Correction to C940-159: the trial not kept there is mend 54's rule tried again (C940-75, which read every state named only inside a company's name), with the same result; Known limits had recorded it. Not reading that limit first cost one build.
  - Correction to C940-153: the Known limit it added (a state from a company's name) was already in the list, in the limit on a slide's state named anywhere on the slide. The two are now one; that limit also says that FirstEnergy's "11+ GWs beyond 2029" is mended (mend 105, inside FirstEnergy's ■ and ➢ decks only).

## 15:46 UTC

- **C940-160, states named in another bullet than the figure's: no change** (table105; `runs/c940/state_other_bullet.py`, `runs/c940/state_other_bullet105.out`):
  - Of the 154 rows whose state is "named in the sentence", 26 have the state's name outside the figure's own bullet (•, ▪, ◦, ➢ or ■).
  - 25 right: the state is the slide's heading (FirstEnergy's "2.1M Ohio customers" slide; NorthWestern's "✓ Montana" list; Oncor's Texas slides), the parent's only state (DTE's Switch complex, Michigan), or the site's (Vantage's Port Washington campus, Wisconsin).
  - 1 not right, a recorded Known limit: Dominion's 130+ GW of the merger deck (VA from a company's name).
  - A rule bounding the state by bullet everywhere would lose the headings; mends 101 and 105 keep it to FirstEnergy's ■ and ➢ decks.

## 15:45 UTC

- **C940-159, eye read 52 (table104, seed 94052); mend 105; a trial mend not kept** (`runs/c940/eye52/`):
  - Kept rows: 49 of 60 right; 2 not right; 8 Known limits (Port Washington named by its city, five times; a NorthWestern slide with no Montana heading, twice; ERCOT's Permian forecast); 1 not sure (AES's 310 MW, as before).
  - Not right (K32): FirstEnergy's deck of 30 July 2025, "■ Significant, long-term investment opportunities ➢ Significant investments across Pennsylvania distribution and transmission ... ➢ Data Center demand in the pipeline continues to increase; 11+ GWs beyond 2029". The 11 GW is FirstEnergy's in all; PA came from another sub-bullet.
  - **Mend 105:** inside a ■ section (mend 101), a state counts only in the ■ heading or in the figure's own ➢ sub-bullet. 2 rows lose a state: that 11 GW (PA), and the 5.6 GW of contracted demand of 1 June 2026 (OH, from "➢ Ohio: On May 22, filed Three-Year Rate Plan"). Tests: two in `TestMendHundredFive`; 284 pass.
  - Not right (K51), not mended: NextEra's merger deck of 18 May 2026, "includes 8 GW of large load at FPL through 2032; ... Dominion Energy South Carolina ... Dominion Energy Virginia and North Carolina". The figure is FPL's (Florida); the Dominion companies' names read as three states named, and the row has none.
    - A trial (`runs/c940/mend_reader105_not_kept.py`) read a state right after "Energy " as part of a company's name. It gave the 8 GW North Carolina ("... Virginia and North Carolina") and a merged-deck 15 GW Florida from the parent. Not kept; the reader is as at mend 104 apart from mend 105. Added to the Known limit of a state taken from a company's name.
  - Dropped sentences: 60 of 60 right (Black Hills's 1.8 GW now a repeat of its WY copy; Southern's nine GWs and Evergy's 1.4 GW repeats whose rows stand; AES's signed-PPA metric in an executive pay table; OPCo's fuel-cell supply contracts).
  - Table105: 975 rows; 735 found again, 0 failed. Waits for the lock.

## 15:42 UTC

- **C940-158, the stage words of the generic reader's "under agreement" and "asked" rows, grouped: no change** (table104; `runs/c940/ua_stage_words104.out`, `runs/c940/asked_stage_words104.out`):
  - Under agreement (256 rows, 64 distinct words): agreements, contracts, ESAs, commitments, "under construction", "committed", "not yet served" (Pinnacle West's committed load). The five unusual ones read whole, all right: DTE's executed agreements with Google ("contracts submitted", "submitted energy contracts" to the MPSC) and for the 1.4 GW; Otter Tail's 100 MW after "regulatory approval ... for the addition of a new load"; PPL's "2.3 GW of this load is now under signed reimbursement agreements".
  - Asked (264 rows, 26 distinct words): pipeline, requests, potential, letters of intent, opportunities, eligible (Batch Zero), discussions, seeking, negotiations, queue, proposed, non-binding term sheets and agreements, an MOU, inquiries. None names an agreement signed.

## 15:42 UTC

- **C940-157, the 45 "in study" rows read again: no change** (table104; `runs/c940/read_in_study104.out`):
  - All right. The generic reader's rows: Dominion's "over 8,500MW ... of requests for detailed engineering" and "29.5 GW under Substation Engineering Letter of Authorization"; FirstEnergy's large load studies by state (17,500, 2,700, 30,000 and 8,800 MW) and "received over ~95GWs in large load studies"; PG&E's 2 GW "into final engineering" and 3.6 and 4.6 GW "now in final engineering"; Oncor's 9 GW validated and 10 GW awaiting validation, 17 GW and 21 GW of studied load, and the Q3 21 GW of the two-quarter chart (mend 104).
  - Exelon's, FirstEnergy's and PG&E's own readers (29 rows) were read before (C940-59) and have not changed since.

## 15:41 UTC

- **C940-156, the 27 "in service" rows read again; mend 104** (table103 to table104; `runs/c940/read_in_service103.out`):
  - Right (22): MDU's Applied Digital rows (180 MW "at full capacity" after "began to provide power"; 50, 60 and 280 MW "currently online"); FirstEnergy's 2024 data center peak loads by state (160, 160, 30 and 70 MW; the last on a West Virginia and Maryland slide, no state); PG&E's "Energized 174 megawatts"; Pinnacle West's "~0.9 GW Currently Served"; Oncor's 8 GW and 10 GW of energized load, each once in Sempra's release, Oncor's release and the slides.
  - Known limits (3): CMS's "~450 MW Online" in its new-load chart, whose project the chart does not say.
  - Not right (2): Oncor's deck of 5 November 2026 sets two quarters side by side: "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized Studied Load Energized Base Load Base Load 44 GW 45 GW". The Q2 column (17 GW studied, 8 GW energized, 44 GW in all) was read as figures of November; they are the August filings' rows.
  - **Mend 104:** under two quarter headings, in the runs of values the chart's own labels join, the first half of each run is the earlier quarter's: "an earlier value the filing compares with (the chart's earlier quarter)". The second half is the quarter's own and stays. 3 rows leave (17 GW, 8 GW, 44 GW). One deck in the extract has the layout.
    - The first draft looked 400 characters on and took the next chart's "Eligible Load Conditional Load 19 GW 14 GW" for a column; it also lost the Q3 21 GW, which had been taken only as continuing the figure before it. The second read only the first run and kept the 44 GW. The third is the one kept.
    - Mend 74's test pinned the Q2 values as rows; it now checks the Q3 values' labels.
  - Tests: three in `TestMendHundredFour`, failing on the code before; 282 pass; tree-walking 40 passed, 6 skipped. Table104: 975 rows (asked 356, in study 45, under agreement 366, in service 26, not stated 163, none named 19); all 735 of the generic reader's rows found again, 0 failed. Waits for the lock.

## 15:37 UTC

- **C940-155, one figure with and without its stage; mend 103** (table102 to table103; `runs/c940/same_fig_two_stages.out`):
  - Same document, same MW, different stages: 15 groups in table102.
  - 12 are one figure given twice, once with its stage words and once without. Examples: AEP's "total contracted load growth through 2030 to 69 GW" and "Expands new load additions to 69 gigawatts"; DTE's Google 1 GW ("Executed agreement with Google", "Google 1.0 GW (approved and in plan)") on five decks; AES Ohio's 900 MW and 2.1 GW; Black Hills's one gigawatt pipeline; CenterPoint's 12 GWs of Batch Zero demand.
  - **Mend 103:** for the generic reader only, the copy with no stage is a repeat when another copy of the same document gives the stage, and their states, date words and table labels agree (equal, or the copy's empty). 13 rows leave, now in not_taken.csv as "a repeat of the same figure in the same document (another copy gives its stage)".
    - Black Hills's 600 MW of 4 February 2026 stands as the pipeline row (asked, no state). Its two "not stated" copies, WY (right: the Wyoming tariff) and CO (the Known limit of a state named before another figure), are repeats now, so WY is no longer in the table for it.
  - Left as they are (3): Exelon's two 9 GW of 30 October 2026 ("future pipeline", "high probability load") and its 6 GW of 1 August 2024 are different figures of its own reader; MDU's 50 MW online in North Dakota and 50 MW near Leola are two sites.
  - Tests: three in `TestMendHundredThree`, failing on the code before; 279 pass. Table103: 978 rows (asked 356, in study 46, under agreement 366, in service 27, not stated 164, none named 19); all 738 of the generic reader's rows found again, 0 failed. Waits for the lock.

## 15:35 UTC

- **C940-154, eye read 51 (table102, seed 94051)** (`runs/c940/eye51/`):
  - Kept rows: 55 of 60 right; 4 Known limits (a site named by its city alone, twice; a NorthWestern slide with no Montana heading; an Oncor chart); 1 not sure (AES's 310 MW, as before). None not right.
  - Read and right: CenterPoint's "Eligible as Studied Load(3) ~4 GWs" now TX (mend 100); FirstEnergy's "4 large load studies >500MW in 2024 estimated at +2,700MW" (in study, NJ); NorthWestern's 1,250 MW with no state (none named; three states); Exelon's ~11 GW of "high probability load" not stated, by the standing default.
  - Dropped sentences: 60 of 60 right. Ameren Missouri's 2.2 GW of February 2026 (twice) is a repeat whose row stands; AEP's 10.4 GW, CenterPoint's ~14 GWs, Exelon's 18 GW and ComEd's ~9 GW are rows from other sentences; the rest are thresholds, generation, PPAs, peaks and Fortis's other companies.
  - No mend.

## 15:34 UTC

- **C940-153, rows with no state; mends 100, 101 and 102** (table99 to table102; `runs/c940/nostate_read.out`, `runs/c940/repeat_nostate100.out`):
  - Rows with a figure and no state: 285 of 985 in table99. Most are parents' totals over several states (AEP, FirstEnergy, Exelon, WEC's corridor, Ameren's IRP forecasts, Black Hills's pipeline), rightly with none.
  - **Mend 100:** CenterPoint's 8-K of 28 July 2026, "submitted over 17 gigawatts of large load projects through ERCOT's Batch Zero process". ERCOT is named, and of CenterPoint's companies in EIA-861 only Houston Electric is in ERCOT (Texas). When the sentence names the grid and the parent's companies in that grid share exactly one state, the row takes it. 7 CenterPoint rows gain TX.
  - The read of figures a document states twice, once with a state and once without (14 groups in table100):
    - **Mend 101:** FirstEnergy's deck of 28 July 2026 gave its contracted 6.4 GW and its expected 1.5 GW WV. West Virginia is in the next top-level bullet ("■ Substantial Generation opportunities to support increasing data center demand in West Virginia"). In a sentence set out with ■ bullets, a state counts only inside the figure's own ■ section. Both rows join their copies in the same deck, which name no state.
    - **Mend 102:** the repeat rule's key holds the state, so CenterPoint's "2030E load growth totals 14 GWs" (TX, its footnote names ERCOT) and "remains at 14 GWs" (none) were two rows; so were Ameren Missouri's 2.8 GW and 10 more. The copy with no state is now a repeat when the same figure of the same document has exactly one state; with two states it stays. 12 rows leave.
    - Of the 12 states kept: Ameren MO, CenterPoint TX, Black Hills's 600 MW and 1.8 GW WY are right. Black Hills's 3 GW pipeline takes WY from the 600 MW's "tariff in Wyoming" (Known limits: a state named beside another figure). Dominion's 130+ GW takes VA from the company name "Dominion Energy Virginia" in the merger deck's template text, though the slide gives the pipeline "(FL, VA, NC, SC - and across America)" (Known limits, one row).
  - Tests: two in each of `TestMendHundred`, `TestMendHundredOne` and `TestMendHundredTwo`; each class fails on the code before its mend. 276 pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table102: 991 rows; all 751 of the generic reader's rows found again, 0 failed. Built and verified; it waits for the lock.

## 15:28 UTC

- **C940-152, eye read 50 (table98, seed 94050), mend 99** (`runs/c940/eye50/`):
  - Kept rows: 51 of 60 right; 1 not right; 7 Known limits (charts, slides with no state named); 1 not sure (AES's 310 MW, as before). Piketon's 10.4 GW is asked, by your proposed ruling.
  - Not right (K28): PPL's 8-K of 7 August 2026, "the Louisville Gas and Electric Company (LG&E) and Kentucky Utilities Company (KU) service territories grew to 13.7 GW ..., of which 11.6 GW are tied to data center opportunities, with 1.3 GW under signed agreements". The two companies named together give the figure to the parent, whose four states gave no state and no grid.
  - **Mend 99:** companies named together give the one state they share in EIA-861, and their one balancing authority, when the sentence names no state. 3 rows gain KY and LGEE (PPL's 13.7, 11.6 and 1.3 GW). 7 Alliant rows keep MISO with the more specific basis; Alliant's IPL and WPL share no state, and none is given.
  - Dropped sentences: 60 of 60 right (thresholds, generation, peaks, Fortis's TEP 300 MW as another company's, Exelon's "high probability load" by the standing default).
  - Tests: two in `TestMendNinetyNine`, failing on the code before; 270 pass. Table99 built and verified (1,004 rows; 764 found again, 0 failed); it waits for the lock.

## 15:26 UTC

- **C940-151, every repeat beside the row it repeats** (table98's code; `runs/c940/repeat_pairs.py`, `runs/c940/repeat_pairs.out`):
  - Pairs: 124; 106 with other measure words on the two sides. All were read.
  - One figure restated (most): DTE's Oracle 1.4 GW and Google 1 GW on every slide; AEP's 56 GW; Evergy's 1.4 GW letter of intent with Digital Realty; Pinnacle West's 5.8 GW of committed load; Portland's 430 MW in the release and the slides; Oncor's Batch Zero 44 GW and 45 GW.
  - Two items with the same value joined (Known limits, charts and slides that set labels and values apart):
    - Oncor's chart of 3 March 2025: crypto's 3 GW joined to utility's "73 Requests totaling 3 GW";
    - Oncor's slide of 5 November 2026: "Utility + Government 4 GW" and the "Other" 4 GW; its 19 GW of non-data-center requests joined to the 19 GW of Batch Zero eligible load (the release beside it gives the 19 GW its own row);
    - CMS's slide of 30 October 2025: "100 MW signed YTD 100 MW signed YTD", two projects;
    - CenterPoint's slide of 27 October 2026: "+2 GWs Distribution & lower voltage transmission growth" joined to the "~2 GWs" eligible as studied load.
  - Nothing mended: in these charts the words cannot say which label each value is, except in Oncor's "Active Requests Load" table (mend 98).

## 15:24 UTC

- **C940-150, peaks, sensitivities and other bodies' forecasts read; mends 97 and 98** (table96 to table98):
  - Figures left out as a peak, a sensitivity or another body's forecast (`runs/c940/peaks_read.out`): 56 distinct.
    - Right (54): system peaks and records (Oncor, CenterPoint, Black Hills's 439 MW, Con Edison); ERCOT's forecasts; "every 1 GW of new data center load could help customers save 1%" (PG&E).
    - Figures that are load but are rows from their other sentences: CMS's "more than 1 GW of incremental load growth" from a new data center agreement; DTE's executed 1.4 GW; Alliant's 3 GW of contracted data center demand; Oncor's 137 GW of LC&I requests.
    - Not right (1): Oncor's "Other 26 5 GW" in its "Active Requests Load" table (26 February 2026). A bullet runs into the table: "Non-data-center load in queue Other 26 5 GW represents ~60% increase in Oncor's current peak demand of 31 GW". The 5 GW was left out as a peak, from the bullet's words after it.
  - **Mend 97:** in a sentence holding that table's heading, a figure right after a row's label and its count of requests ("Other 26", "Manufacturing 32") is that row's load, whatever follows. 1 new row (Oncor's 5 GW, asked, TX, not data centers); 3 rows of 5 November 2025 change their measure words only.
  - **Mend 98:** the same table of 5 November 2025 gives "Oil + Gas 101 4 GW" and "Other 27 4 GW". The repeat rule left the second out as a repeat of the first.
    - In that table, "Other" right before a count and a figure is the row's label.
    - Two figures the repeat rule would join stay two when both take their kind from table labels with different first words.
    - The first draft kept every label apart and gave 3 more rows. 2 of them restate one figure under two labels: "Utility: 73 Requests totaling 3 GW" and a chart's "Utility / Government 3 GW" (3 March 2025), and "Utility: 90 requests totaling 3 GW" and the table's "Utility + Government" row (26 February 2026). The narrowed rule keeps each as one row.
    - 1 new row (Oncor's "Other" 4 GW of 5 November 2025); 1 row's kind now names its label.
    - The repeat rule is now a function of `runs/c925/build_table.py` (`drop_repeats`), with the same output before the change (checked by building both).
  - Still joined, Known limits (charts): on Oncor's slide of 5 November 2026, "Utility + Government 4 GW" and the "Other" 4 GW, a chart with no table heading.
  - Tests: two in `TestMendNinetySeven` and three in `TestMendNinetyEight` (one of them on `drop_repeats`); each class fails on the code before its mend. 268 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table98 is built and verified (1,004 rows; all 764 found again, 0 failed). It waits for the lock.

## 15:18 UTC

- **C940-149, repeats and large thresholds checked** (table96 as built):
  - Figures left out as "a repeat of the same figure in the same document" (`runs/c940/repeats_check.out`): 125. Each has a row of the same MW in the same filing.
  - Figures of 300 MW or more left out as thresholds (`runs/c940/threshold_large.out`): 35, all right:
    - FirstEnergy's load studies "greater than 500 MWs";
    - WEC's tariff for "customers with 500 MW or more of forecasted new load";
    - Exelon's Delaware "large load customers (30+ GW)" and "large load (25+ GW) tariff", thresholds as the slides write them.
  - Nothing to mend.

## 15:18 UTC

- **C940-148, company against state and grid, and the smallest rows read** (table96 as built):
  - Rows named to an operating company whose state or grid is outside that company's own in EIA-861 (`runs/c940/company_state.out`): none.
  - Rows of 60 MW or less (`runs/c940/small_rows.out`): 26 distinct, all right:
    - ALLETE's ST Paper "at least 10 MW of customer load" (a Large Power customer contract);
    - Oncor's 14 MW of government requests;
    - NorthWestern's list items of 25 and 50 MW ("Letter of Intent + Development Agreement" is under agreement);
    - Quantica's "Phase 1 need of 5 megawatts in 2026" (NorthWestern, 31 July 2025, through chain 900's reader);
    - FirstEnergy's 30 MW New Jersey data-center peak load (in service);
    - Con Edison's Port Authority Bus Terminal "growing from 5 to 47 MW";
    - MDU's 50 and 60 MW "currently online".
  - Nothing to mend.

## 15:16 UTC

- **C940-147, eye read 49** (table96 as built, seed 94049, the whole table; `runs/c940/eye49/`):
  - Kept rows: 52 of 60 right; none not right.
    - Known limits (8):
      - Port Washington (K2, K3, K25) and the Milwaukee to Chicago corridor (K29, K30, K53) with no state;
      - NorthWestern's item of 3 September 2025 under a heading that names no state (K4);
      - CenterPoint's chart of cumulative energization by year (K31).
    - Read in full and right: FirstEnergy's "Advancing discussions with 3 GW of potential load" in West Virginia (27 October 2026; the RFP "for 3 GW of turbines" beside it is left out); DTE's "Additional ~3 GW" of data center opportunities; FirstEnergy's "~13GWs of data center demand in the pipeline".
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - Black Hills's 1.8 GW data center in its 10-Q of 6 August 2026 (a repeat in the same document; the row is from its other sentence);
    - Exelon's slide of 30 October 2026 (its 9, 11, 14 and 23 GW are rows through chain 900's reader; the high probability load stays not stated);
    - TEP's 300 MW energy supply agreement in Fortis's 6-K (another Fortis company's);
    - AEP's fuel cells, Avista's RFP for 425 MW of capacity, and FirstEnergy's 1,200 MW gas plant.
  - Nothing to mend.

## 15:15 UTC

- **C940-146, rows of other load and service years read** (table96 as built):
  - Rows read not data centers, or data centers and other load (`runs/c940/notdc_read.out`): 35.
    - 34 are right:
      - Oncor's industrial, crypto-mining, manufacturing, oil and gas, utility and government requests;
      - Black Hills's 45 MW crypto-mining customer in Cheyenne (2022);
      - CMS's pipelines and contracted load across data centers and manufacturing;
      - CenterPoint's 12 GW of committed industrial load;
      - Southern's contracts "with new data centers and other large load customers".
    - One takes the next item's label, already Known limits (a slide's other column gives the kind): CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements" reads not data centers from "Gotion Global EV Battery Manufacturer". Its stage stays not sure (C940-55).
  - Service years before the filing year (`runs/c940/year_before_filing.out`): 1 row, Oncor's 2.6 GW of 2 April 2024 ("in 2023"), already Known limits (C940-72).
  - Nothing to mend.

## 15:14 UTC

- **C940-145, eye read 48** (table96 as built, seed 94048, the whole table; `runs/c940/eye48/`):
  - Kept rows: 49 of 60 right; none not right.
    - Known limits (10):
      - ranges kept at their top (CMS's 4-5 GW, DTE's 3-4 GW);
      - Port Washington, and WEC's Milwaukee to Chicago corridor, with no state (K9, K57, K59);
      - "Dominion VA" as a company name, with no state (K16);
      - a slide's stage from another item: Oncor's 26 GW by 2040 (K21) and CenterPoint's "Incremental Demand ~5 GWs" (K28);
      - NorthWestern's items of 3 September 2025 under a heading that names no state (K30, K45).
    - Not sure (1): AES's 310 MW retail supply agreement "to support data centers throughout Ohio" (K40), as in eye reads 10 and 23. Whose load it is, the filing does not say.
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - TXNM's "Two 150 MW ESAs" (energy storage agreements);
    - CenterPoint's "~14 GWs of new large load requests" footnote (a row from the same deck);
    - Exelon's "18 GW Commitments" chart (the 18 GW is a row from the same deck);
    - ITC's 300 MW substation for Big Cedar (another Fortis company's).
  - Nothing to mend.

## 15:13 UTC

- **C940-144, the state and grid read against EIA-861, and mend 96** (table95 and table96 as built):
  - States outside the parent's own EIA-861 states (`runs/c940/state_outside_parent.out`): 92 rows. All are right:
    - Sempra's Oncor rows in TX (81) and CenterPoint Houston Electric's in TX (10): wires companies with no retail sales, so EIA-861 lists no state for them under the parent;
    - Dominion's "8 GW of large load at FPL" in FL;
    - NextEra's "15 ... GW of large load hubs" named Virginia in the merged deck.
  - State against grid (`runs/c940/grid_vs_state.out`): no pair that cannot be. 84 rows had a state but no grid, where the parent has more than one balancing authority and the sentence names none.
  - **Mend 96:** such a row now takes the balancing authority of the parent's operating companies in its state, when EIA-861 gives them exactly one. The basis reads "the parent's companies in the state, their one balancing authority in EIA-861". Not for another body's figure, and not when the companies in the state have several (Montana-Dakota Utilities: MISO, SWPP and WACM, so MDU's ND and SD rows keep none).
    - Rows changed: 84, all gaining a grid:
      - NorthWestern, Montana, NWMT (68);
      - Black Hills, Wyoming, WACM (8) and Colorado, PSCO (1);
      - AES, Ohio, PJM (4);
      - PPL, Kentucky, LGEE (2);
      - CenterPoint, Texas, ERCOT (1).
    - The first draft gave PJM to the merged NextEra and Dominion pipeline's 130 GW, another body's figure; the guard took it back.
  - Rows whose one named state stands before another figure, which stands before the row's own (`runs/c940/state_before_other_fig.out`): 28. 27 are right: Oncor's, CMS's, FirstEnergy's and WEC's slides name the state once for every item.
    - Not right, Known limits (1): Black Hills's "Battery storage for Colorado emission reduction requirements (50 MW in 2027) Minimal investment to serve 600 MW of data center demand" (4 February 2026) gives the 600 MW CO, and now PSCO; the load is Wyoming's. A rule wide enough to catch it would change the 27 right rows.
  - Tests: three in `TestMendNinetySix`; one fails on the reader before the mend. 263 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table96 is built and verified (1,002 rows; all 762 found again, 0 failed). It waits for the lock.

## 15:09 UTC

- **C940-143, eye read 47 and mend 95** (table94 as built, seed 94047, the whole table; `runs/c940/eye47/`):
  - Kept rows: 49 of 60 right.
    - Not right, mended (2): Avista's 125 MW in its 8-K of 2 June 2026 and its 10-Q of 4 November 2026 (K43, K24) had no state. The sentence before names "the Company's Washington service territory", but the reader's list of state names had no Washington (nor Alaska, which no extract names).
    - Known limits (9):
      - Port Washington with no state (K4);
      - Oncor's Batch Zero grid (K5) and request chart (K59), labels and values apart;
      - the merged NextEra and Dominion pipeline named to Dominion (K9, K22);
      - DTE's 3-4 GW kept at its top (K20, K39);
      - WEC's 3.2 GW "along I-94 Milwaukee to Chicago corridor" with no state (K36);
      - NorthWestern's item of 5 June 2025 under "Large Load Customers", a heading that names no state (K50).
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - Wyoming Electric's peak of 439 MW (a system peak);
    - ERCOT's DFW upgrades "to enable approximately 4 gigawatts of new load";
    - Entergy's 4.5 GW of power island equipment;
    - Fortis's 500 to 700 MW second site (another Fortis company's);
    - FirstEnergy's chart of cumulative data center demand, whose values carry no unit (its 11.7 GW and 3.8 GW are rows from the same release).
  - **Mend 95:** "Washington" counts as the state in the sentence's own states and in the text read before it (mend 92), through one guarded pattern.
    - It is not added to the list every state pattern reads, because the extracts use "Washington" mostly for other things: Port Washington (39 uses, Vantage's site in Wisconsin), Washington Parish (6, Louisiana) and Washington, D.C.
    - Rows changed: 6, Avista's 125 MW and 500 MW in its filings of 2 June, 3 August and 4 November 2026, which gain WA.
    - Avista's release of 12 June 2026 (the request paused) names no state and keeps none.
  - Tests: three in `TestMendNinetyFive`: Avista; WEC's Port Washington slide keeps no state; the pattern refuses Washington Parish, Washington, D.C., Port Washington and George Washington. Two fail on the reader before the mend. 260 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table95 is built and verified (1,002 rows; all 762 found again, 0 failed). It waits for the lock.

## 15:05 UTC

- **C940-142, mend 94: NorthWestern's list heading names Montana** (table94 as built):
  - Since November 2025, NorthWestern's slides put the data-center items under "Large-Load Customers Montana Large-Load Opportunities ✓ Announced: ...". The slide's text also names South Dakota (its own section), so the items had no state, while the same items on the slides of February and March 2025 had MT.
  - A row with no state now takes the state of a heading naming one state's large-load list before the figure ("Montana Large-Load Opportunities", "<State> Large Load Customers"). The basis reads "the list's heading names the state".
  - Rows changed: 46, all NorthWestern items of eight filings (November 2025 to November 2026), which gain MT. The slides of June and September 2025 head their items "Large Load Customers" with no state, and keep none. Q4's count of development-agreement rows is unchanged (48).
  - Tests: two in `TestMendNinetyFour`; one fails on the reader before the mend. 257 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table94 is built and verified (1,002 rows; all 762 found again, 0 failed). It waits for the lock.

## 15:04 UTC

- **C940-141, eye read 46 and mends 92 and 93** (table91 as built, seed 94046, the whole table; `runs/c940/eye46/`):
  - Kept rows: 49 of 60 right.
    - Not right, all mended (3):
      - K2 and K6: MDU's "At full capacity, the data center requires 180 megawatts" had no state, though the sentence before names "near Ellendale, North Dakota" and the NDPSC.
      - K49: Alliant's "Signed an approximately 370 MW electric service agreement in Iowa, total contracted data center demand is now approximately 3.4 GW" (1 May 2026) gave the total IA; it spans Iowa and Wisconsin.
    - Known limits (8):
      - Port Washington with no state (K5, K8, K16);
      - CenterPoint's chart of cumulative energization by year (K7);
      - DTE's ranges kept at their top (K12, K15, K60);
      - NorthWestern's items under "Montana Large-Load Opportunities" on slides that also name South Dakota (K41).
  - Dropped sentences: 60 of 60 rightly left out, among them:
    - FirstEnergy's "WV data center demand (contracted + pipeline) increased to 4.3 GW" (a total of two stages; the 4.3 GW is a row from its other sentence);
    - Exelon's "~45% of ~19 GW committed large load pipeline" (a row through chain 900's reader).
  - **Mend 92:** when nothing in the sentence or its company gives a state, the text read before the sentence gives one if it names exactly one state, by name, commission or a place with its state. The basis reads "the text read before it names the state". Not when the sentence names one of the parent's companies, or several companies together.
    - Without the guard: Alliant's "IPL's and WPL's currently executed electric service agreements" (2.1 GW, Iowa and Wisconsin) took WI from a sentence naming only Wisconsin, and Southern's "traditional electric operating companies" (nine GW, three states) took GA.
    - With the guard, 43 rows gain a state:
      - MDU's Applied Digital rows, ND (19);
      - NorthWestern's letters of intent and development agreements "for data centers being developed in Montana", MT (10);
      - WEC's Vantage and Port Washington rows after "southern Wisconsin", WI (12);
      - PPL's "2.3 GW of this load" after "In Kentucky", KY. The Known limit on this row (the list "Known limits": KU named for LG&E's and KU's load) is mended in its state only; the company stays KU.
      - Black Hills's 600 MW, WY.
    - One row fewer (1,002): Black Hills's 1.8 GW "in Cheyenne" (5 August 2026) now has WY, the same as its other row in the document.
  - **Mend 93:** a figure its own words call a total no longer takes a state named only in a comma part that holds another figure. 1 row: Alliant's 3.4 GW.
  - Tests: three in `TestMendNinetyTwo`, two in `TestMendNinetyThree`; each class fails on the reader before its mend. 255 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table93 is built and verified (1,002 rows; all 762 found again, 0 failed). It waits for the lock.

## 14:58 UTC

- **C940-140, the service dates: rows with no date whose figure a year follows; mends 90 and 91** (tables 89 to 91 as built; `runs/c940/nodate_year.out`):
  - 107 rows. All read. 47 not NorthWestern's; 44 of them rightly have no service date:
    - event and as-of dates ("signed in 2025", "as of June 30, 2025");
    - changes ("increased over 40% in 2025 alone");
    - the next item's or the next figure's date ("July 31, 2025 IL: Prologis", "2026 System Peak");
    - spans that are not a service year ("EPS CAGR from 2027 - 2030", DTE's "ramping up to 1.4 GW from 2026 - 2032");
    - Oncor's "by 2031" (its peak, not the requests).
  - Not dated by the reader, dated now (mend 91, 3 rows):
    - FirstEnergy's "2035F Contracted demand of 4.3 GW" and "2035F Pipeline demand of 14.9 GW" (28 April 2026): a forecast year right before "<words> demand of" dates the figure, as "growth through 2033 of" does (mend 70).
    - PPL's "load growth increases by 2,000 megawatts between now and 2032" (10-K of 28 February 2025).
  - NorthWestern's 60 (mend 90):
    - Each Montana item on its slides has its own "Start Date" field ("Load: 50 MW expected to grow to 250 MW ▪ Start Date: Mid-2027"; since May 2026 "Targeted Start Date: Early 2029"). The date search stopped at the field's bullet, so no first load had a date.
    - The field now dates the item's first load, the figure right after "Load:" or "Study Load:". The load it grows to does not take it: a start date is not that figure's.
    - 32 rows gain a service date, each its own item's (Atlas Power January 2026, then Mid-2027, then Late 2027; Sabey Mid-2027, then Late-2027, then Mid-2028; Quantica 2028, then Early 2029). The other 28 are loads grown to, rightly with no start date.
  - Tests: two in each of `TestMendNinety` and `TestMendNinetyOne`; each class fails on the reader before its mend. 250 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table91 is built and verified (1,003 rows; all 763 found again, 0 failed). It waits for the lock.

## 14:54 UTC

- **C940-139, two classes read, both right; then a consistency read and mends 88 and 89** (tables 87 to 89 as built):
  - Rows with no state whose sentence holds a postal code (`runs/c940/nostate_postal.out`): 25, all right.
    - The sentence names two or more states (FirstEnergy's WV and MD slide, its five-state FactBook lines).
    - Or the code belongs to another figure ("WV Pipeline demand increased ~6x to ~6 GW" beside the company-wide 19 GW).
    - Or the code is part of a company name ("Dominion VA", which serves Virginia and North Carolina).
  - Consistency read (`runs/c940/consistency.out`, `consistency88.out`): the same figure with the same words in several filings, read differently. 59 groups, then 24 for company and kind. Most differences are real:
    - NorthWestern's items move from Letter of Intent to Development Agreement;
    - DTE's Google 1 GW moves from "upside to plan" to "approved and in plan";
    - MDU's 180 MW moves from under agreement to in service in May 2025.
    - The same sentence filed by WEC and by Wisconsin Electric is named to each filer.
  - **Mend 88:** Black Hills calls its Cheyenne utility (Cheyenne Light Fuel & Power in EIA-861) "Wyoming Electric", and Black Hills Power "South Dakota Electric". Both are now aliases.
    - Black Hills's 1.8 GW data center ("a prospective new customer seeking to construct a 1.8 GW data center under Wyoming Electric's LPCS Tariff", May and August 2026) now has its company and WY.
    - So do the 45 and 75 MW crypto mining service of 2022, through "Wyoming Electric announced its first customer agreement" in the sentence before.
    - Guard: with the alias, Black Hills's company-wide "data center pipeline to 3 GW+" (4 February 2026) took Wyoming Electric from "Served four new peaks at Wyoming Electric" 220 characters later, on a slide naming six states. In a sentence naming several states, a company named only more than 150 characters after the figure no longer owns it. The guard changes no other row.
    - Rows: 1,003, one fewer. The 6 August 2026 10-Q's two 1.8 GW rows are now one: the same figure, stage and state in one document.
  - **Mend 89:** the kind "large load; the sentence names data centers" was also given when only the text before the sentence names them (Ameren's "Construction agreements have been signed with developers representing 3.4 gigawatts of demand", 8 May 2026). Those 83 rows now read "large load; the text read before it names data centers". No other field changes.
  - Tests: two in each of `TestMendEightyEight` and `TestMendEightyNine`; each class fails on the reader before its mend. 246 tests pass; the tree-walking tests give 40 passed, 6 skipped.
  - Table89 is built and verified: all 763 found again, 0 failed. It waits for the lock, held since 14:34 UTC by the daily run.

## 14:48 UTC

- **C940-138, eye read 45 and mend 87** (table86 as built, seed 94045, the whole table; `runs/c940/eye45/`):
  - Kept rows: 54 of 60 right.
    - Not right, mended (1): K58, FirstEnergy's New Jersey slide of 8 November 2024. It names its state only as "NJ 1.2M NJ customers", so its 2,700 MW of large load studies and 30 MW of data center peak load had no state; the Ohio slide ("2.1M Ohio customers") had OH.
    - Known limits (4): KU named for LG&E's and KU's "2.3 GW of this load" (K13); Port Washington with no state (K17, K59); DTE's "3-4 GW" kept at its top (K35).
    - Not sure (1): AES's 310 MW of retail supply to data centers in Ohio (K15, as eye read 10).
    - Right, with a loose stage word (K49): CenterPoint's "12 GWs of Batch Zero demand" is asked; the word "eligible" comes from the footnote, not the figure.
  - Dropped sentences: 59 of 60 rightly left out.
    - Not sure (1): D19, Idaho Power's Lamb Weston service "to exceed 20 MW", read as a threshold (as eye read 10).
    - TEP's 300 MW agreement with a data center (D5, D41) is in Fortis's filing, which counts as another company's: TEP is not on the list.
  - **Mend 87:** a count of one state's customers with its postal code ("1.2M NJ customers") gives that state when the sentence names no state, commission or place. A slide counting two states' customers ("553K WV & 289K MD customers") still gives none.
    - Rows changed: 2, FirstEnergy's 2,700 MW and 30 MW of 8 November 2024, which gain NJ. No row is new or gone.
    - Tests: two in `TestMendEightySeven`; one fails on the reader before the mend. 242 tests pass; the tree-walking tests give 40 passed, 6 skipped.
    - Table87 is built and verified: all 764 found again, 0 failed. Not written yet: the daily run holds the data lock.

## 14:43 UTC

- **C940-137, rows whose measure words continue the figure before** (table86 as built; `runs/c940/continues_read.out`):
  - 85 rows, 55 distinct; all 55 right. They are:
    - ranges and ramps ("75 MW expected to grow to 150 MW", "125 MW ... with a pathway to expand to 500 MW", "2.9 to 3.9 gigawatts ... 5 to 6 GW by 2035");
    - parts of a pipeline ("pipeline of more than 3 GW, including 600 MW in five-year plan", "11.4 GW under signed electric service agreements and 8.5 GW under construction");
    - chart and table columns read in order (Oncor's Studied Load and Energized by quarter, CenterPoint's cumulative energization, Pinnacle's Currently Served and Not Yet Served).
  - NorthWestern's slides, checked item by item in the 12 filings since February 2025 that list the items (5 more give prose only): each item's rows (its first load and the load it grows to) take that item's own "Agreement Status". Letter of Intent gives asked; with a Development Agreement, under agreement (Q4).
  - Oncor's chart of 3 March 2025 ("Crypto Other Large Load Oil + Gas Utility / Government 3 GW 8 GW 4 GW 3 GW") keeps a generic kind (Known limits: a chart's labels and values apart).
  - No mend. Table86 still waits for the lock.

## 14:42 UTC

- **C940-136, the "not load" figures behind looser trigger words** (table86 as built; `runs/c940/notload_words.out`):
  - Trigger words that could catch a load figure by accident: initiative, equipment, plant, turbine, peak, ownership, charging, RFP, resource(s), supply energy, battery, demand response, capacity of or from, existing capacity, fuel cell, temporary emergency, transmission capacity. Their figures: 85 distinct. The 38 whose window also names load, a data center or a customer were read; all 38 are right in outcome:
    - generation, storage and resources: PNM's PPAs and batteries for the Meta data center, Black Hills's "2.7 GW of resources" for its project, Avista's and Xcel's RFPs, Entergy's power island equipment, AEP's Bloom fuel cells, CenterPoint's TEEEF units;
    - system peaks: Oncor's 31 GW, Pinnacle's 9.2GW;
    - repeats of rows from other sentences: DTE's ~3 GW of 28 September 2026, FirstEnergy's 3 GW of potential load.
  - Two loose reasons, outcome unchanged:
    - Alliant's "Increased contracted data center demand to 3 GW, representing a 50% increase in peak load demand by 2030" (7 November 2025) is left out as "peak". The same 3 GW is a row, under agreement, from the release's other sentence. A filing with this bullet alone would lose it; none does.
    - Oncor's "Other 26 5 GW" stays Known limits (C940-123).
  - No mend. Table86 still waits for the lock.

## 14:41 UTC

- **C940-135, the large "no load word" figures of sentences that gave no row** (table86 as built; `runs/c940/noloadword_large.out`):
  - Every figure of 100 MW or more left out as "no load word beside the figure" whose sentence gave no row: 145, 74 distinct. All read; all 74 rightly left out.
  - Generation, storage and resources: AES's installed capacity, NorthWestern's Colstrip shares, PNM's ESAs and PPAs, PSEG's Salem uprate, SPS's resource need.
  - Tariff thresholds in AEP's table.
  - Changes ("YE25: +5.0 GW vs.", SCE's "+4.2 GW").
  - Joint-deck fleet sizes (48.5 GW at Dominion Energy, 21 GW at FPL).
  - AES's "(ESA/CSA) MW | 15% | 1810.0MW | 1945.0MW | 107%" (10-K/A of 30 April 2026): a line of AES's incentive scorecard, beside its solar-robot contracts. It is the generation business's contracts, not load.
  - CenterPoint's "~61GW", "~68GW" and "~74GW" (2025 decks): their label is not in the extracted text, and they do not match the queue figures CenterPoint gives in words (57 and nearly 60 GW later in 2025). With no words to say what they are, they stay out.
  - Repeats of rows from other sentences of the same document: AEP's 10.4 GW, CenterPoint's 17 and 14 GW, DTE's 1.4 and ~3 GW, PPL's 13 GW, PSEG's 9,400 megawatts, Oncor's "at least 38 GW", PG&E's "Derisked 3.6 GW" (also rows of 12 February 2026).
  - No mend. Table86 still waits for the lock.

## 14:40 UTC

- **C940-134, in-service rows and the small left-out reasons read** (table86 as built; `runs/c940/small_reasons.out`):
  - In-service rows (27): none has a service date after its filing. Each rests on present words: "Online", "Energized", "currently online", "began to provide power", "existing interconnected large load", or FirstEnergy's 2024 "Data Center Peak load".
  - Every left-out figure whose reason is not one of the large classes already read (96 figures, 65 distinct): all 65 rightly left out. They are:
    - changes ("up 4 GW since July 2025");
    - the joint deck's subtractions and hypotheticals;
    - sensitivities ("+1 GW of new load reduces the average customer 5-yr rate CAGR by ~2%"; "1 GW = 1%-2% Electric Bill Reduction");
    - the filings' own totals, and PG&E's stage totals;
    - ERCOT's forecasts;
    - storage, and what generation can serve or transmission can carry;
    - Portland's "~130 MW average capacity".
  - The first listing showed only the first sentence holding each figure, and that made three look wrong: CMS's "reached an agreement ... more than 1 GW" (28 April and 28 July 2026) and DTE's 1.4 GW (7 November 2025). Each of those sentences gives a row. The figure left out is the same figure in a sensitivity elsewhere in the document. One label is loose and was not changed, since the row stands: DTE's "Recently executed agreement for ~1.4 GW of new data center load drives growth" reads as a sensitivity, and its 1.4 GW is a row from the next bullet.
  - No mend. Table86 still waits for the lock.

## 14:39 UTC

- **C940-133, grids by state and parent; mend 86 (built, not yet written)** (`runs/c940/mend_reader86.py`, `runs/c940/diff_85_86.out`):
  - The grid column holds EIA-861's balancing-authority codes (CISO, SWPP, MISO, PJM, SOCO; ERCOT from the reader's Texas list). An ISO named in a sentence, though, kept the ISO's own name. So Evergy's 250 MW and 1,400 MW and NorthWestern's 500 MW (2026) read "SPP", while Evergy's other rows read "SWPP": one grid under two labels.
  - Mend 86: an ISO named in a sentence takes EIA-861's code (SPP is SWPP, CAISO is CISO, NYISO is NYIS, ISO-NE is ISNE; PJM, MISO and ERCOT are unchanged). Mend 46's test now compares like with like. 3 rows change grid label, SPP to SWPP; nothing else changes.
  - The other gaps in the state and grid listing are right, as before:
    - AES's 310 MW (OH, no grid: the sentence names no company or ISO);
    - Dominion's and NextEra's joint-deck figures;
    - CenterPoint's 10 GW;
    - PPL's 14.7 GW and 12.8 GW (KY, LG&E and KU together).
  - Tests: 1 that fails before (and 1 guard: PJM keeps its name); 240 pass. Tree-walking tests: 40 pass, 6 skipped. `verify_rows.py` on table86: 764 found again, 0 failed.
  - Not written yet: the daily run still holds the data lock. Table86 (mends 85 and 86) will be written when it is free.

## 14:36 UTC

- **C940-132, rows given to the parent whose sentence names one of its operating companies** (table85 as built; the check was inline, its list is below):
  - 20 distinct. All 20 rightly go to the parent:
    - 13 name two of the parent's companies together, which then own the figure together: Alliant's Interstate Power and Light and Wisconsin Power and Light; PPL's LG&E and KU; FirstEnergy's "WV/MD Potomac Edison Mon Power" panel; Exelon's "ComEd ... Pepco".
    - 3 are Dominion's figures in the joint deck (C940-120).
    - 4 name the company 150 to 400 characters away, in another bullet or panel: ConEd's "Port Authority Bus Terminal, growing from 5 to 47 MW" (CECONY in the next bullet), DTE's ~3 GW and Google 1.0 GW (DTE Electric in a chart legend), and Exelon's "18 GW Commitments" (ComEd in a study label).
  - No mend. The lock is still held by the daily run, so table85 is still not written.

## 14:36 UTC

- **C940-131, rows staged by the sentence before, service years, rows with no state; mend 85 (built, not yet written)** (`runs/c940/before_sentence_own.py`, `.out`; `runs/c940/nostate_onestate.py`, `.out`; `runs/c940/mend_reader85.py`; `runs/c940/diff_84_85.read.out`):
  - Rows whose stage came from the sentence before while their own sentence has a stage word: 8 distinct of 39. All 8 statuses agree with their own words (agreements, contracts, "expected to be served"). No change.
  - Service years before the filing year: 1 row, Oncor's 2.6 GW of 2 April 2024 ("in 2023"). It is already Known limits (C940-72, K6).
  - Rows with no state whose sentence names one state: 31 distinct of 385. 27 rightly have no state:
    - the state is only in a company's name (Wisconsin Power and Light, Kentucky Utilities, Idaho Power, Wyoming Electric);
    - it is only "primarily in Texas";
    - it names another figure ("West Virginia demand up 137% to 4.3 GW", beside FirstEnergy's 6.4 GW);
    - the place is a city (Vantage's Port Washington; Wisconsin is not written). This one is Known limits: a site named by its city alone gets no state.
  - 4 MDU rows were not right, mended:
    - "filed with the North Dakota Public Service Commission ... 225 MW" and "... 350 MW" (8 August and 7 November 2024);
    - "the South Dakota Public Utilities Commission ... near Leola, SD" (50 MW, the same two releases).
    - The 10-Qs' "NDPSC" and "Leola, South Dakota" already gave ND and SD; the full names gave none.
  - Mend 85:
    - A state commission named in full counts as a commission named.
    - When no state and no commission is named, a place written with its postal code after "in", "near" or "at" gives the state.
    - 4 rows gain a state (ND twice, SD twice). DTE's 1.4 GW of 17 February 2026 keeps MI, now by "in Saline Township, MI".
  - Tests: 2 that fail before (and 1 guard: "North Dakota Public Finance Authority" gives no state); 238 pass. Tree-walking tests: 40 pass, 6 skipped. `verify_rows.py` on table85: 764 found again, 0 failed.
  - **Not written yet:** since 14:34 UTC the data lock is held by the GitHub daily run (`daily run 50070090725`, until 19:54 at the latest). Table85 will be written when the lock is free. The written file is still table84's.

## 14:33 UTC

- **C940-130, stages carried from the figure before across a bullet or full stop; mend 84; the table written again** (table84; `runs/c940/inherit_across.py`, `.out`; `runs/c940/mend_reader84.py`; `runs/c940/diff_83_84.read.out`):
  - Of 71 rows whose stage came from "the figure before it", 6 distinct have an item boundary between the two figures. All read:
    - 4 right, or read before: Oncor's 38 GW and 27 GW; DTE's ~3 GW; Dominion's 21 GW in the joint deck's template text (C940-120).
    - 1 Known limits kind (Oncor's 24 GW, C940-120).
    - 1 with its status right but the wrong stage words, mended: DTE's "1.4 GW Oracle data center approved and moving forward; executed 1 GW agreement with Google" (30 April 2026 and three later decks). The 1 GW took Oracle's words, because no stage pattern read "executed" before a figure and "agreement" after it.
  - Mend 84: a figure between "executed" or "signed" and "agreement", "contract" or "ESA" is under agreement by its own words, kept as written ("executed 1 GW agreement"). 5 rows change stage words only, statuses unchanged: DTE's Google 1 GW in four decks, and its 1.4 GW of 30 October 2025 ("Executed 1.4 GW data center agreement").
  - A first draft kept the words as "executed ... agreement". `verify_rows.py` did not find them in the sentence and refused 5 rows, so the write stopped before writing and nothing was written. The sheets built on that draft were put back.
  - Tests: 1 that fails before (and 1 guard: "executed 1 GW of new load" takes no such words); 235 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table84: 1,004 rows, 764 found again, validator PASS. Written under the data lock at 14:32:55 UTC, sha256 in `runs/c940/table84.sha256`. Main checkout clean; lock free. Counts are unchanged.

## 14:30 UTC

- **C940-129, eye read 44 (table83, seed 94044)** (`runs/c940/eye44.sample.out`, `runs/c940/eye44/`):
  - Kept rows: 59 of 60 right.
    - The 60th, K3, is a Known limits kind already listed in C940-120: Oncor's 24 GW of 6 August 2024 takes "data centers" from the words before it.
    - K17 is the 38 GW that mend 83 mended; it now reads "large load; the sentence names data centers".
  - Dropped sentences: 60 of 60 right.
    - Every load figure in them is a row from another sentence of the same document, some through chain 900's Exelon reader: Exelon's 17+ GW (12 February and 31 July 2025) and "excludes 1 GW of other large load projects" (6 May 2026), DTE's 1.4 GW and 3 GW, NorthWestern's 500 megawatt, PPL's 13 GW.
    - The rest are left out by a recorded rule: ERCOT's forecasts, peaks, tariff thresholds, generation and storage, sensitivities, and TEP's ~300 MW in Fortis's filing.
  - No mend; the table stays table83.

## 14:29 UTC

- **C940-128, two targeted reads; mend 83; the table written again** (table83; `runs/c940/notstated_stagewords.py`, `.out`; `runs/c940/reread82.csv`, `.out`; `runs/c940/mend_reader83.py`; `runs/c940/diff_82_83.read.out`):
  - "Not stated" rows with a stage word within 160 characters (14 distinct of 179). All read; none changed:
    - Most are rightly not stated: forecasts ("expected to grow to 63 GW by 2030", "expecting to energize 8 gigawatts ... by 2029"), plans ("Current plan includes ... 600 MW by 2030"), "upside to plan" (DTE's Google 1.0 GW), and projections beside an under-agreement figure (FirstEnergy's +4,000MW and +3,000MW).
    - FirstEnergy's 14,365 MW was read in C940-72 (the bars' labels cannot say whose).
    - One not sure, left as it is: CMS's chart label "New & Expanding Load YTD 2022 ~200 MW >80 agreements" (27 October 2022), new load across more than 80 agreements.
  - Rows whose present reading no eye read marked right: 46. Of these, 40 were read in C940-120. 6 readings are new since then, all of Oncor's request tables after mend 76:
    - 5 right.
    - 1 not right: Oncor's "At least 38 GW of large load currently expected to be included in Oil + Gas 114 4 GW" (26 February 2026). It took its kind ("not data centers") from "Oil + Gas", the next table row's label.
  - Eye read 42's verdicts are now in `runs/c940/eye42/kept_60.csv`.
  - Mend 83: after a figure, a table label followed by its own count (and figure), such as "Oil + Gas 114 4 GW", is another row and is set aside before the words after the figure are read for a kind. 2 rows change kind only, both now "large load; the sentence names data centers":
    - the 38 GW;
    - Oncor's whole LC&I queue of 273 GW (it was "data centers", from the next row "Data Center / IT 384").
  - Tests: 1 that fails before (and 1 guard: "Oil + Gas;" without a count still decides); 233 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table83: 1,004 rows, 764 found again, validator PASS. Written under the data lock at 14:28:45 UTC, sha256 in `runs/c940/table83.sha256`. Main checkout clean; lock free. The sheets were built again; only headers change (counts unchanged).

## 14:25 UTC

- **C940-127, eye read 43: 60 left-out figures of table82 (seed 94043, not drawn in eye reads 40 and 41)** (`runs/c940/eye43.out`, `runs/c940/eye43/`):
  - 60 of 60 right in outcome. They are generation, storage, PPAs and backlogs; thresholds; peaks; repeats; auction capacity; Fortis's Big Cedar 1,600 MW (another Fortis company's); and Dominion's ESA of 10.4 GW in the joint deck, a row from another sentence.
  - One reason is loose: DTE's "3-4 GW of additional pipeline opportunities" (5 and 6 November 2026). Its 3 GW is left out as "not load: resources", a word further on, when it is the low end of a range whose high end (4 GW, asked) is a row. The outcome is the same as for every range ("5-6 GW", only 6 GW kept), so nothing was changed.
  - No mend; the table stays table82.

## 14:24 UTC

- **C940-126, eye read 42 (table81, seed 94042); mend 82; the table written again** (`runs/c940/eye42.sample.out`, `runs/c940/eye42.k.out`, `runs/c940/mend_reader82.py`, `runs/c940/diff_81_82.read.out`):
  - Kept rows: 58 of 60 right.
    - K54 (NextEra's 16.5 GW) is Q5, as before.
    - K29 not right, mended: Exelon's slides of 1 August 2024, "Three 115/13kV substations accommodating 100 MWs of new and existing customer load" (Baltimore Peninsula). This is what substations can carry, new and existing load together, so it is no row (the same reason as "transmission upgrades to enable approximately 4 gigawatts").
  - Dropped sentences: 60 of 60 right. Nine (D7, D8, D18, D23, D24, D31, D38, D58, D60) hold load figures, and each is a row from another sentence of the same document: Alliant's 3 GW (7 November 2025), TEP's 300 MW, CenterPoint's 14 and 17 gigawatts (two sentences), PPL's 13 GW, NorthWestern's 500 megawatt, Exelon's ComEd ~9 GW (two decks) and DTE's ~3 GW. Others are left out by a recorded rule:
    - Fortis's 800 MW, 1,600 MW and 600 MW: another Fortis company's, Central Hudson not named.
    - Oncor's 4 gigawatts: what transmission can carry.
  - Mend 82: "substations ... accommodating" right before a figure is what transmission can carry. 1 row goes (Exelon 100 MW, not stated). The tests of mends 39 and 53 used that sentence; they now read it with "serving" in place of "accommodating", and pass on the readers before and after.
  - Tests: 1 that fails before (and 1 guard: "An agreement accommodating" stays); 231 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table82: 1,004 rows, 764 found again, validator PASS. Written under the data lock at 14:24:09 UTC, sha256 in `runs/c940/table82.sha256`. Main checkout clean; lock free. The sheets were built again; only their headers change.

## 14:21 UTC

- **C940-125, the thresholds of sentences that gave rows; mend 81; the table written again** (table81; `runs/c940/siblings_threshold.out`, `runs/c940/mend_reader81.py`, `runs/c940/diff_80_81.read.out`):
  - Repeats cannot hide another stage: a repeat is the same document, MW, status, state, service date and period.
  - Thresholds (220 figures): 10 distinct in sentences that gave rows. All read, with every threshold given in GW:
    - 9 rightly thresholds: FirstEnergy's load studies "greater than 500 MWs", Southern's "greater than 100 MWs" a contract, Oncor's "requests over 100MW", CenterPoint's "(<75MW)". Exelon's "large load customers (30+ GW)" and "(25+ GW)" are Delaware bills' thresholds.
    - 1 not right, mended: Black Hills's deck of 5 November 2025, "Negotiating with high-quality partners to serve additional load requests of 2.5 GW+". It was read as a threshold, and once that was mended, as "not load: Generation", the next bullet's word.
  - Mend 81: "additional load requests of" right before a figure names it load and is not a threshold. 1 new row: 2.5 GW, asked.
  - Tests: 1 that fails before (and 1 guard: Delaware's 30+ GW stays a threshold); 229 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table81: 1,005 rows, 765 found again, validator PASS. Written under the data lock at 14:20:57 UTC, sha256 in `runs/c940/table81.sha256`. Main checkout clean; lock free. The sheets were built again; only Part D's count column for Black Hills moves.

## 14:19 UTC

- **C940-124, the figures left out for other reasons in sentences that gave rows; mend 80; the table written again** (table80; `runs/c940/noload_siblings.py` with a reason pattern, `runs/c940/siblings_not_load.out`, `runs/c940/siblings_an_earli.out`, `runs/c940/mend_reader80.py`, `runs/c940/diff_79_80.read.out`):
  - "Not load: ..." (831 figures): 50 distinct in sentences that gave rows. All read:
    - 49 rightly left out, or already a row from another sentence of the same document. They are generation, storage, renewables, demand response, existing capacity, system peaks, CCGT orders, and the joint NextEra and Dominion deck. The rows from other sentences include Oncor's 137 GW, Southern's nine GW, DTE's ~3 GW and CenterPoint's ~14 GWs.
    - 1 not right, mended: CMS's "Switch ~230 MW contracted" (decks of 6 February, 24 April and 31 July 2025), left out as "not load: Battery", a word two bullets before it ("Ford Blue Oval Battery Park").
  - "An earlier value", "a total", "a peak", "a change" (221 figures): 51 distinct in sentences that gave rows. All rightly left out:
    - earlier values compared with (AEP, FirstEnergy, MDU, PSEG);
    - system peaks (CenterPoint, Oncor);
    - changes ("up 4 GW", "an increase of 1 GW");
    - the filing's own totals of two stages or of what it lists (FirstEnergy's 24.8 GW and 27 GW, Oncor's 226 GW and 273 GW, WEC's 3.5 GW; the last three are rows from another sentence).
    - One left as it is: AES's "for a total of 2.1 GW in year-to-date 2024" of signed data center agreements (31 October 2024), whose listed part (900 MW) is a row.
  - Mend 80: a figure followed directly by "contracted" (or "under contract", "signed") is load when none of the four words before it names a resource. A resource word further back no longer decides.
  - 3 rows are new (Switch 230 MW, under agreement, MI). 1 changes only its measure words (CMS's 100 MW of 30 October 2025, no longer "continues the figure before it").
  - Tests: 1 that fails before (and 1 guard: "Heartland wind farm ~230 MW contracted" stays out); 227 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table80: 1,004 rows, 764 found again, validator PASS. Written under the data lock at 14:18:42 UTC, sha256 in `runs/c940/table80.sha256`. Main checkout clean; lock free.
  - The sheets were built again on table80: Part D has 304 quarter-stage figures (CMS's 230 MW in 2025 Q1 and Q2); Parts E and F unchanged. The three largest hold.

## 14:16 UTC

- **C940-123, the figures left out for "no load word" in sentences that gave rows; mends 78 and 79; the table written twice** (tables 78 and 79; `runs/c940/noload_siblings.py`, `runs/c940/noload_siblings.out`, `runs/c940/mend_reader78.py`, `runs/c940/mend_reader79.py`, `runs/c940/diff_77_78.read.out`, `runs/c940/diff_78_79.read.out`):
  - 167 figures are left out for "no load word beside the figure". 31 distinct ones sit in a sentence that gave the table a row, where a neighbour's load word may also be theirs. All 31 read:
    - 28 rightly left out, or already a row from another sentence or exhibit: CenterPoint's chart values, CMS's green pricing program, the joint NextEra and Dominion deck, DTE's renewables, FirstEnergy's "+1,365 MW", the Piketon 10.4 GW (a row from the same 10-Q), PPL's 13 GW and Oncor's 44 GW.
    - 2 not right and mended (below).
    - 1 not right, a Known limits kind: ConEd's JFK Airport "73 to 166 MW" (line added).
  - Mend 78: a figure followed in the same clause by one "of additional load" is load.
    - FirstEnergy's 10-Q of 28 October 2026: "has contracted approximately 8 GWs of capacity and was in active negotiations concerning approximately 4 GWs of additional load".
    - 1 new row: 8 GW under agreement. The same figure was already a row from the 27 October deck; Part F now cites the 10-Q.
  - Mend 79: a figure right after "TSAs of" is load. TSAs are transmission security agreements, which the reader already counts as under agreement.
    - Exelon's decks of 12 February, 6 May and 30 July 2026: "January 6, 2026 IL: ComEd Announces New TSAs of 6.5+ GW".
    - It had been left out for no load word (30 July, one of the 31) or as "not load: Solar", a word of the next headline (the other two decks).
    - 3 new rows: 6.5 GW, under agreement, Commonwealth Edison, IL.
  - The opening moves: Exelon's latest under-agreement filing is now 30 July 2026 (6,500, ComEd's TSAs), so line 3 gives it, and names the larger 18,000 of 6 May beside it.
  - Tests: 1 that fails before each mend (with 1 guard each); 225 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Writes, each with the main checkout clean and the lock free afterwards:
    - Table78: 998 rows, PASS, written at 14:14 UTC.
    - Table79: 1,001 rows, 761 found again, PASS, written at 14:15:48 UTC.
    - sha256 in `runs/c940/table78.sha256` and `table79.sha256`.
  - Sheets on table79: Part F has 120 utility-stage figures and 251 checks (ComEd's 6.5 GW added); Part D has 302 quarter-stage figures; Part E is unchanged.

## 14:12 UTC

- **C940-122, eye read 41: 60 more of the figures not taken (table77; seed 94041, leaving out eye reads 21 and 40): no mend** (`runs/c940/eye41/not_taken_60.csv`, `runs/c940/eye41.out`):
  - 60 of 60 rightly left out.
  - In 5 the reason given is not the true one: a threshold, geothermal procurement, a plant acquisition and a resource need's range, each called "no load word"; FPL's 8 GW in Dominion's copy of the joint deck (NextEra's row stands). Each is still not a row of its own.

## 14:11 UTC

- **C940-121, eye read 40: 60 more of the figures the reader saw and did not take; mend 77; the table written again** (table77; seed 94040, leaving out eye read 21's 60; `runs/c940/eye40/not_taken_60.csv`, `runs/c940/eye40.out`, `runs/c940/mend_reader77.py`, `runs/c940/diff_76_77.read.out`):
  - 59 of 60 rightly left out: generation, storage and solar, thresholds, totals of the deck's state table, repeats whose row stands, earlier values, a peak. In 3 the reason given is not the true one (a resource need's range called an earlier value; energy storage agreements and Dominion's 10.4 GW of ESAs called "no load word"); each is still rightly not a row of its own.
  - Not right, mended: Oncor's 8-K of 6 August 2026, "Includes: ~8 GW already energized and continuing to ramp, ~9 GW with technical studies validated by ERCOT, and ~10 GW with technical studies awaiting ERCOT validation that will become studied load". Only the last item names load, so the 9 GW was left out.
  - Mend 77: in a list after "Includes:", every item is load when its last item is. 2 rows are new, and none changed or left:
    - 9 GW in study;
    - 8 GW in service. This document had no 8 GW row; the other two 8 GW rows of that day are from other exhibits.
  - Tests: 1 that fails before the mend (and 1 guard: with no "Includes:", the first item stays out); 221 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table77: 997 rows, 757 found again, validator PASS. Written under the data lock at 14:11 UTC, sha256 in `runs/c940/table77.sha256`. Main checkout clean; lock free. The sheets were built again on table77; Parts E and F unchanged.

## 14:08 UTC

- **C940-120, the rows whose present reading was never read right; mend 76; the table written again** (table76; `runs/c940/reread_changed.py`, `runs/c940/reread74.out`, `runs/c940/mend_reader76.py`, `runs/c940/diff_74_76.read.out`):
  - Every row of the generic reader has been drawn in an eye read at least once. 45 rows of table74 had a reading that no eye read had marked right (mends had changed them since, or the read said not right). All 45 read again:
    - 25 right as they stand.
    - 13 not right, each a Known limits kind:
      - Oncor's 2024 slides: 2.6 GW; 24 GW of Permian demand read as data centers; 15 GW.
      - The merged NextEra and Dominion pipeline: 21 GW, 132 GW, 130 GW twice (one named Virginia, one FPL), and 15 GW named Virginia.
      - FirstEnergy's 17,500 MW and 30,000 MW of studies, read as data centers.
      - Oncor's 38 GW, read as not data centers.
      - Black Hills's 75 MW option.
      - PPL's 2.3 GW, named to KU.
    - 4 not sure, already listed: CenterPoint's 12 GW, 10 GW and 8 GW, and CMS's ~660 MW slide column.
    - 1 waits for Samuel: NextEra's 16.5 GW of federal hub projects (Q5).
    - 2 not right, on Oncor's "Active Requests Load" table of 26 February 2026, and mended. The same mend found a third on its table of 5 November 2025.
  - Mend 76 reads such a table's row ("Oil + Gas 114 4 GW": a label, a count of requests, a figure):
    - the kind is the row's label, now that the count between them no longer hides it;
    - the status is asked, from the table's heading, when no stage word is the figure's own.
  - 7 rows changed and 1 left, all as meant:
    - 26 February 2026: Oil + Gas 4 GW goes from not stated to asked. Manufacturing 6 GW takes its own label.
    - 5 November 2025: Utility + Government 3 GW took "Manufacturing" from the next row; it now takes its own label.
    - Four other rows change only their stage words, to the heading.
    - Utility + Government 3 GW (26 February 2026) is now a repeat of the footnote's "Utility: 90 requests totaling 3 GW" (asked), which stands.
  - Not mended (a Known limits kind): Oncor's "Other 26 5 GW" is left out as a peak, because "represents ~60% increase in Oncor's current peak demand" runs into it on the slide.
  - Tests: 2 that fail before the mend; 219 pass. Tree-walking tests: 40 pass, 6 skipped.
  - Table76: 995 rows, 755 found again, validator PASS. Written under the data lock at 14:06:50 to 14:06:57 UTC, sha256 in `runs/c940/table76.sha256`. Main checkout clean; lock free.
  - The sheets were built again on table76. Part E's 93 figures and Part F's 249 checks are unchanged, apart from the nearest SEC figure beside one Oncor commission figure: now the 122 GW of 7 May 2026, since the 4 GW is asked. The opening's counts are moved.

## 14:03 UTC

- **C940-119, eye read 39 (a draw of all of table74, seed 94039): no mend** (`runs/c940/eye39/`):
  - Kept rows: 59 of 60 right. K51 is a Known limits kind: Oncor's "At least 38 GW of large load" expected in the 2026 RTP reads not data centers from an interleaved cell.
  - Dropped sentences: 60 of 60 right.

## 14:02 UTC

- **C940-118, eye read 38 (a draw of all of table74, seed 94038): no mend** (`runs/c940/eye38/`):
  - Kept rows: 59 of 60 right. K42, NextEra's 15 GW of large load hubs read as Virginia, is a Known limits kind (a state named elsewhere on the slide).
  - Dropped sentences: 60 of 60 right.

## 14:02 UTC

- **C940-117, eye read 37 (a draw of all of table74, seed 94037) and mend 75 not kept** (`runs/c940/eye37/`, `runs/c940/mend_reader75.py`, `runs/c940/diff_74_75.read.out`):
  - Kept rows: 57 of 60 right.
    - K17 not right: FirstEnergy's 17,500 MW of large load studies reads data centers from the next bullet.
    - K43 not right: Oncor's 2024 slide, a Known limits kind.
    - K50 not sure: CenterPoint's 8 GW, a Known limits kind.
  - Dropped sentences: 60 of 60 right.
  - Mend 75 (words after a figure stop at the next bullet when they tell its kind) was not kept:
    - First draft: 19 rows changed. FirstEnergy's two rows were mended, but 12 rows that are data centers lost that kind, because the data-center words were in the next bullet: Vantage's Port Washington site "potential up to 3.5 GW" (nine filings) and DTE's Google 1 GW (three).
    - Second draft (cut only where the figure's own bullet names large load): no row changed, as the words before a figure stop at the figure before it (">500MW").
  - The reader is as after mend 74; table74 stands. Known limits gains the line.

## 14:00 UTC

- **C940-116, eye read 36 (a draw of all of table74, seed 94036): no mend** (`runs/c940/eye36/`):
  - Kept rows: 58 of 60 right.
    - K8 not right, a Known limits kind: Oncor's slide of 2 April 2024 runs together, and "Facilities in queue range in ... size from 300 MW to 2.6 GW" takes "pipeline" and "in 2023" from other columns. The 2.6 GW is one facility's size.
    - K22 not sure: CenterPoint's 10 GW, as in eye read 33.
  - Dropped sentences: 60 of 60 right.

## 14:00 UTC

- **C940-115, eye read 35 (a draw of all of table74, seed 94035): no mend** (`runs/c940/eye35/`):
  - Kept rows: 58 of 60 right; both others are Known limits kinds.
    - K47 not right: Oncor's 26 GW by 2040.
    - K24 not sure: CenterPoint's 8 GW beside firmly committed load.
  - Mend 74's rows came up twice (K16, K54) and read right.
  - Dropped sentences: 60 of 60 right.
  - Over the last five draws (31 to 35): 292 of 300 rows and 299 of 300 sentences right. Every row or sentence not right is a Known limits kind.

## 13:59 UTC

- **C940-114, eye read 34 (a draw of all of table74, seed 94034): no mend** (`runs/c940/eye34/`):
  - Kept rows: 60 of 60 right, the first full draw. Mend 74's 21 GW came up (K57) and reads right.
  - Dropped sentences: 60 of 60 right.
  - Black Hills's agreements with Google (signed 30 September 2026) give resources, never the data center's load. The 8-K of 4 November and the 10-Q of 5 November name:
    - 2.7 GW of resources "including reserve margins";
    - 564 MW of new generation;
    - "up to 590 MW of grid-connected energy service through company-owned generation";
    - 2.1 GW of third-party resources.
  - So no row comes from those November filings (D27). Black Hills's rows stand: the 1.8 GW data center its April filings name, and the pipeline rows.

## 13:58 UTC

- **C940-113, mend 74: Oncor's Batch Zero chart read by position** (table74 written at 13:58 UTC; 996 rows; 217 tests pass):
  - The chart, in an exhibit of 5 November 2026: "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized Studied Load Energized". It was not right in eye reads 28 (K24), 31 (K35) and 33 (K31).
  - The same filing's text settles it: "approximately 24 GW of large load has been classified as base load including 10 GW of already energized load, and 21 GW as studied load". August's text gives 27 GW of base load and 17 GW of studied load.
  - The mend: four values followed by four stage labels take the labels in order. A label used this way is passed to no other figure.
  - Five rows changed:
    - 17 and 21 GW: from asked to in study.
    - 8 and 10 GW: to in service (from asked and from in study).
    - The chart's 44 GW: from in study to not stated. It is the total beside "Base Load", and it no longer takes a label that belongs to the values before it.
  - Counts: asked 362 (365), in service 26 (24), not stated 182 (181).
  - Part F: Oncor's largest in-study figure is now the 21 GW of studied load (5 November 2026), no longer the chart's 44 GW.

## 13:54 UTC

- **C940-112, eye read 33 (a draw of all of table73, seed 94033): no mend** (`runs/c940/eye33/`):
  - Kept rows: 58 of 60 right.
    - K31 not right: Oncor's Batch Zero chart, a Known limits kind.
    - K22 not sure: CenterPoint's slide "10 gigawatts of new industrial load will provide ~$4 billion in anticipated savings" (23 April 2026) is kept as not stated, but the same filing's footnote on "connecting 10 gigawatts" is left out as a sensitivity (eye read 30 D18). Either reading fits the words. The row stays.
  - Dropped sentences: 60 of 60 right.

## 13:54 UTC

- **C940-111, eye read 32 (a draw of all of table73, seed 94032): no mend** (`runs/c940/eye32/`):
  - Kept rows: 58 of 60 right. Both not right are Known limits kinds:
    - K18: the merged slide's 21 GW named to Dominion. NextEra's footnote shows it is FPL's share.
    - K55: Black Hills's 75 MW option to expand.
  - Dropped sentences: 59 of 60 right; 1 not sure. D31, NextEra's footnote that splits the combined pipeline by company, has no load word and is not taken. Added to Known limits.

## 13:53 UTC

- **C940-110, every row of the three largest utilities in table73 read (opening line 3): no change** (`runs/c940/three_largest_73.out`):
  - Duke: 1 row. Exelon: 35. Southern: 10.
  - The opening's figures hold: Duke 7,600 under agreement; Exelon asked 23,000, in study 16,000, under agreement 18,000, not stated 11,000; Southern 20,000 under agreement.
  - Southern's 10-Q of 30 July 2026 gives four figures in four sentences, each a row, never added:
    - 11 GW contracted since 2023 and reviewed by the PSC.
    - Five GW more, agreed and under review.
    - 16 GW of "new contracts (Large Load Contracts)".
    - 13 GW of those contracts with collateral terms.

## 13:52 UTC

- **C940-109, eye read 31 (a draw of all of table73, seed 94031): no mend** (`runs/c940/eye31/`):
  - Kept rows: 58 of 60 right. Both not right are Known limits kinds:
    - K35: Oncor's Batch Zero chart (5 November 2026) reads its 21 GW of studied load as asked.
    - K53: Oncor's 26 GW by 2040 (2 April 2024) takes another bullet's stage, as in eye read 6.
  - K32 is right, though its stage words are odd: Ameren's 1.2 GW is under construction agreements, and the words name the electric service agreements the sentence says it lacks.
  - Mend 73's two rows came up (K19, K24) and read right.
  - Dropped sentences: 60 of 60 right.

## 13:52 UTC

- **C940-108, eye read 30 (a draw of all of table72, seed 94030) and mend 73** (table73 written at 13:51 UTC; 996 rows; 215 tests pass; `runs/c940/eye30/`):
  - Kept rows: 59 of 60 right. K16 was not right, now mended: Oncor's "Government: 4 requests totaling to 14MW" (3 March 2025) read as large load beside data centers.
  - Dropped sentences: 60 of 60 right.
  - Mend 73: a label of other load, a colon, a count of requests and "totaling" right before a figure (Government, Utility, Crypto, Oil + Gas, Other Large Loads) makes the figure that load. Four rows changed: Oncor's 14 MW of government requests and its 3 GW of utility requests, in two filings each. The 3 GW already read as not data centers, from "Other Large Loads" after it; it now reads from its own label.

## 13:49 UTC

- **C940-107, eye read 29 (a draw of all of table72, seed 94029): no mend** (`runs/c940/eye29/`):
  - Kept rows: 59 of 60 right. K58 is not right, a kind already in Known limits: Black Hills's 600 MW of data center demand (Wyoming's) reads Colorado from a storage bullet on the same slide.
  - Dropped sentences: 60 of 60 right.
  - Over the last five draws (25 to 29): 290 of 300 rows and 300 of 300 sentences right.

## 13:49 UTC

- **C940-106, the 181 "not stated" rows of table72 read by group: no change** (`runs/c940/notstated_72.out`, 95 groups of the same company, MW and words):
  - Most are forecasts or projections with no stage: Ameren's load growth by 2032 and 2040, WEC's demand forecast through 2029 to 2031, Pinnacle West's 640 MW of data center capacity needs by 2035, Exelon's high probability load (a default that stands), FirstEnergy's "could be up to 16,985 MWs".
  - Five groups were read whole, and each stays not stated:
    - CMS's 230 and 360 MW of incremental load "landed" through economic development, with jobs and investment: neither agreement nor service is named.
    - Otter Tail's 100 MW of 3 May 2022: "added new load with a customer", with demand "expected to be 100 MW". The 15 February 2022 text names the approval and is a row under agreement.
    - CenterPoint's "2030E load growth remains at 14 GWs" and WEC's Cloverleaf 1 GW: forecasts.

## 13:48 UTC

- **C940-105, eye read 28 (a draw of all of table72, seed 94028): no mend** (`runs/c940/eye28/`):
  - Kept rows: 58 of 60 right. Both not right are Known limits kinds:
    - K24: Oncor's Batch Zero chart (5 November 2026) reads its Q2 energized 8 GW as asked, because the chart's labels follow its values. Added to Known limits.
    - K54: the merged NextEra and Dominion pipeline of 132 GW is named to Dominion.
  - Dropped sentences: 60 of 60 right.
  - Over the last four draws (25 to 28): 231 of 240 rows and 240 of 240 sentences right.

## 13:46 UTC

- **C940-104, eye read 27 (a draw of all of table71, seed 94027) and mend 72** (table72 written at 13:46 UTC; 996 rows; 213 tests pass; `runs/c940/eye27/`):
  - Kept rows: 57 of 60 right.
    - K31 and K26 not right, mended: CenterPoint's "12.2 gigawatts of firmly committed industrial load ..., expecting 8 gigawatts of data center load" (23 April 2026) and a segment of its chart read not data centers.
    - K1 not right, a Known limits kind: Oncor's "At least 38 GW of large load" in the 2026 RTP reads not data centers from an interleaved "Oil + Gas" cell.
  - Dropped sentences: 60 of 60 right.
  - Mend 72: a bare "industrial load" is no longer a sign of load other than data centers. CenterPoint's "industrial load" and AEP's "commercial and industrial load additions" hold data centers. With data centers in the same words it reads as both, unless data centers are nearer the figure in the words before it. "Other industrial" and "industrial sectors" still mean other load.
  - Seven rows changed, each from "not data centers" to large load: six of CenterPoint's and AEP's, and Oncor's 2.6 GW of 2 April 2024. Two drafts were narrowed first: one read CenterPoint's 12 GW as data centers alone, the other its 8 GW of data centers as both.
  - Part F: CenterPoint's largest under-agreement figure is now its 12.2 GW of firmly committed load (12 GW before, as "not data centers" kept the 12.2 GW out), and CenterPoint Houston Electric's 12.2 GW is a new line of the check sheet.

## 13:43 UTC

- **C940-103, eye read 26 (a draw of all of table69, seed 94026) and mends 70 and 71** (table71 written at 13:43 UTC; 996 rows; 211 tests pass; `runs/c940/eye26/`):
  - Kept rows: 57 of 60 right.
    - K13 not right, mended: FirstEnergy's "Projected data center growth through 2033 of +4,000MW" (8 November 2024) had no date.
    - K39 not right, mended: FirstEnergy's "WV Data Center demand increased 137%, or 2.5 GW, since 1Q26" (28 July 2026) is an increase, not load.
    - K5 not right, a Known limits kind: NextEra's 130+ GW data center opportunity is named to FPL, the company its footnote names first. A row of the same figure is named to NextEra.
  - Dropped sentences: 60 of 60 right.
  - Mend 70: "by" or "through" and a year, then "of", right before a figure is its date when none follows. Two rows: FirstEnergy's Ohio and WV/MD slides, "through 2033".
  - Mend 71: a figure right after "increased (grew, rose) N%, or" is a change and is left out. One row: the 2.5 GW above. Nothing else moved.

## 13:40 UTC

- **C940-102, eye read 25 (a draw of all of table67, seed 94025) and mend 69** (table69 written at 13:40 UTC; 997 rows; 209 tests pass; `runs/c940/eye25/`):
  - Kept rows: 59 of 60 right. Not right: K18, Oncor's "Data Cen ter / IT 356 210 GW" (Sempra, 5 November 2025) read not data centers from the next row's label. This was the Known limits case of eye read 14 K49; mended.
  - Dropped sentences: 60 of 60 right.
  - Mend 69: a data center label that ends right before a figure, with at most the row's count of requests between, is the figure's own. Two rows changed: the 210 GW now reads data centers, and the 255 GW of 26 February 2026 keeps data centers, now by its own label. Nothing else moved. The Known limits line on Oncor's tables is taken out.

## 13:38 UTC

- **C940-100, mend 68 not kept** (`runs/c940/mend_reader68.py`, `runs/c940/diff_67_68.read.out`):
  - The idea: a state named only after a figure and past the next slide bullet is not the figure's state (FirstEnergy's 6.4 GW reading WV, eye read 24 K46).
  - It moved 14 rows. Twelve lost a right state: WEC's Vantage campus figures (WI, named after a bullet) and NorthWestern's Montana large-load slides (MT). FirstEnergy's two WV rows of 28 July 2026 fell into other rows of the same figure.
  - The reader is back to table67's (a rebuild gives the same rows). K46 stays in Known limits.
- **C940-101, Part E rows 50 and 51:** Nebraska and Vermont, from EIA-861 2025 and the parents list, with no request. The sheet now names all 50 states and DC.

## 13:36 UTC

- **C940-99, eye read 24 (a draw of all of table66, seed 94024, rows read before included) and mend 67** (table67 written at 13:35 UTC; 997 rows; 207 tests pass; `runs/c940/eye24/`):
  - Kept rows: 57 of 60 right.
    - K16 not right, mended: Oncor's "Utility + Government 4 GW" on the non-data-center slide (Sempra, 5 November 2026) read as data centers, from the next cell.
    - K6 not right, already a Known limit: NextEra's 15 GW of large load hubs reads VA.
    - K46 not right, added to Known limits: FirstEnergy's 6.4 GW contracted reads WV from the next bullet.
  - Dropped sentences: 60 of 60 right. NextEra's footnote "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" was also judged rightly left out in eye read 2.
  - Mend 67: a label of other load ending right before a figure (within 30 characters) is the figure's own and outweighs the words after it. "Utility + Government" counts as such a label there only. A first draft also read it among the words after a figure, which moved Oil + Gas's 4 GW (decks of 5 November 2025 and 26 February 2026) to the next cell's label, and was narrowed.
  - Three rows changed, all in Sempra's deck of 5 November 2026; only one changes its kind. Nothing else moved.
- **C940-99a, eye read 22's two "not sure" rows** (Oncor's "15 GW 25 GW interconnection and premise count", CMS's "(In Plan) 900 MW"): no other filing gives either chart in words. Added to Known limits.

## 13:32 UTC

- **C940-98, eye read 23: the draws are spent** (seed 94023 on table66, leaving out every row and sentence of reads 1 to 22; `runs/c940/eye23/`):
  - Only 4 kept rows and 6 sentences had not been drawn before. All 10 right.
  - Kept: FPL's 12 GW in advanced discussions (mend 66), and Dominion's 11.1 GW under construction letters of authorization with NextEra's two copies (mend 64). Dominion's rows leave the state blank: Virginia Electric serves two states in EIA-861, and the slide names Virginia only as "Dominion VA".
  - Sentences: SCE's 10-year forecast slide in six filings, now left out (mend 65).
  - Every row of the generic reader and every sentence that gives no row has now been read by eye at least once. A further check needs a draw with rows read before (as in eye reads 20 and 22).

## 13:31 UTC

- **C940-97, Part E: the last eight states** (23 requests, 152 of a ceiling raised to 165, a decision of this window; rows 42 to 49 of `docs/state/c940/part_e_sites.csv`):
  - No row of table66 names any of the eight, so there is no SEC figure to set beside a commission's. Robots and terms were read; dockets were not searched.
  - Robots allow: Maine (www.maine.gov; the case system has no robots file), Rhode Island, Hawaii (crawl delay 10, kept), Delaware's commission site, DC's site.
  - Not read: New Hampshire and Alaska (robots answered 403), Tennessee (connection reset), Hawaii's document system (robots request timed out), Delaware's DelaFile (User-agent * Disallow /, crawl delay 190), DC's eDocket (drawn by script).
  - Terms: Maine's content disclaimer and DMCA notice, Hawaii's disclaimer notice; neither gives a reuse rule.
  - Part E's sheet now names all 51 (50 states and DC). Nebraska and Vermont were added with no request: EIA-861 2025 shows no investor-owned utility in Nebraska, and Vermont's one, Green Mountain Power, has no SEC-filing parent the ERW knows of (rows 50 and 51).

## 13:26 UTC

- **C940-96, eye read 22 (a fresh draw of table64, seed 94022) and mends 65 and 66** (table66 written at 13:26 UTC; 997 rows; 205 tests pass; `runs/c940/eye22/`):
  - Kept rows: 56 of 60 right. Not right: K26, CenterPoint's earlier-quarter 7.5 GW in a two-quarter chart (Known limits); K51, SCE's "+5.6 GW", mended. Not sure: K25 (Oncor's "15 GW 25 GW interconnection and premise count") and K44 (whose CMS's "(In Plan) 900 MW" is).
  - Dropped sentences: 59 of 60 right. Not right: D34, FPL's "Of that, FPL is in advanced discussions on 12 GW" (24 July 2026), mended.
  - Mend 65: a figure followed by the chart legend "EV Load" is a system load forecast, not load. SCE's six "+5.6 GW" rows (its 2024 Distribution System Plan's 10-year growth of all load) leave the table, and Edison now names no large load with a figure (19 "none named", was 18). This reverses mend 36, which made them not stated (C940-47); its test now checks that they are left out. The +4.2 GW of the same slide was already left out (eye read 21).
  - Mend 66: a figure right after "advanced (or active, ongoing) discussions (or negotiations) on (or for)", in a sentence or after one that names large load, is load. One row: FPL, 12 GW, asked.
  - Every other row of table64 unchanged (`runs/c940/diff_64_65.read.out`, `diff_65_66.read.out`).
  - Known limits read again on table66: FPL's 12 GW, mended, leaves the list; the CenterPoint chart, listed twice, is one item; the others hold (Black Hills's 600 MW reading Colorado, the 75 MW option, PPL's 2.3 GW named to KU, NextEra's 16.5 GW, AES Indiana's 390 MW, CenterPoint's 8 GW).

## 13:22 UTC

- **C940-95, Part E: Idaho, Utah and Arkansas** (15 requests, 129 of the ceiling of 130; rows 39 to 41 of `docs/state/c940/part_e_sites.csv`):
  - Utah, read: Docket 26-035-05, Rocky Mountain Power's application of 10 February 2026. A large-load service contract executed on 20 January 2026 with a customer the filing does not name: "more than 100 MW of firm service". The contract is filed highly confidential. Berkshire Hathaway Energy's SEC filings give no figure (its one row is "none named"): a commission figure where the SEC filings have none. Text kept in `runs/c940/parte/ut_2603505_app.txt` (not in git).
  - Idaho, read: Case IPC-E-24-44 (Idaho Power's special contract with Micron for a memory fabrication complex, release of 31 July 2025) states only the threshold, "in excess of 20,000 kilowatts". No MW of the load.
  - Arkansas, not read: the docket host's certificate failed; psc.arkansas.gov did not resolve.
  - Not yet read, for want of requests under the ceiling: Maine, New Hampshire, Rhode Island, Hawaii, Delaware, the District of Columbia, Tennessee, Alaska. Each is the home of one of the parents' smaller companies.

## 13:19 UTC

- **C940-94, Part E's next states: seven where the parents' companies serve but no filing gives a figure** (ordered by the largest operating company's 2025 sales; 28 requests, 114 of a ceiling raised from 90 to 130 for these states; `docs/state/c940/part_e_sites.csv` rows 32 to 38, `part_e_requests.csv`):
  - Not read: Nevada (puc.nv.gov disallows every agent), Connecticut (PURA's docket host disallows every agent), Massachusetts (the file room is a script application), New Mexico (no terms page linked; the docket host did not resolve).
  - Washington, read: the notice of 28 July 2026 for Docket UE-260162 (large load interconnections and tariffs) says the state's investor-owned utilities "do not currently serve many large load customers". No MW.
  - Mississippi, read: the release of 7 February 2025, the commission's approval of a special contract between Mississippi Power Company and Compass Datacenters Jan I, LLC (eight buildings in Lauderdale County, $10 billion over eight years). No MW.
  - Oklahoma, read: the news list is drawn by script; nothing to read without an application.
  - No robots file named an AI agent. No figure for the table or the commission sheet.

## 13:15 UTC

- **C940-93, the figures left out as an earlier value or a change, read whole** (table64; `runs/c940/read_reason.py`; `runs/c940/read_earlier.out`, `read_change.out`; no change to the table):
  - "An earlier value the filing compares with": 60 distinct, all rightly left out. 29 are figures an earlier filing gave ("up from 21 gigawatts", FirstEnergy's "since Feb. 2025 (6.1 GW)", MDU's "from 225 MW to 350 MW"). 31 are not load, under the wrong reason: Xcel's SPS resource need "from approximately 5,300 MW to 10,200 MW" (28 copies), WEC's renewables pilot, and a facility size range in Oncor's queue.
  - "A change from an earlier figure": 9, all changes ("up 4 GW since July 2025", "an increase of 1 GW from the prior quarter"); one is a threshold ("greater than 500 MWs").

## 13:15 UTC

- **C940-92, the figures left out as "not load" with a load word within 100 characters** (table64; `runs/c940/read_notload_near.py`, `.out`; 134 of the 826; no change to the table):
  - 131 rightly left out: generation, storage, PPAs and backlogs that serve data centers (AES, NextEra Energy Resources, PNM's solar for Meta), resources and transmission a plan needs, an option to halve a contract.
  - Alliant's "Increased contracted data center demand to 3 GW" (7 November 2025) is left out as a peak, but the same 3 GW is a row from the filing's next sentence.
  - FirstEnergy's ~6 GW WV pipeline is eye read 21's N2 (C940-90).
  - A miss: Oncor's "Other 26 5 GW" queue cell in Sempra's deck of 26 February 2026. Known limits.

## 13:13 UTC

- **C940-91, mend 64: Dominion's agreements and letters of authorization** (table64 written at 13:13 UTC; 1,001 rows, 4 more; 203 tests pass, 4 of them mend 64's):
  - Found by reading the 164 distinct figures left out as "no load word beside the figure" (`runs/c940/read_noloadword.py`, `.out`).
  - Dominion's slide of 18 May 2026: "Dominion VA includes 10.4 GW under Electric Service Agreements, 11.1 GW under Construction Letter of Authorization and 29.5 GW under Substation Engineering Letter of Authorization". The 29.5 GW was a row (in study); 10.4 and 11.1 GW were not. Both are now under agreement.
  - NextEra filed the same slide. Its two copies are named to Virginia Electric and Power, by the words before the figure ("Dominion VA"), with no state, not to FPL's Florida. "Dominion VA" is now a name of Virginia Electric, so Dominion's 51 GW and 29.5 GW of that day are named to it too, grid PJM.
  - Not taken (read, and left out): TXNM's "three ESAs of 100 MW, 100 MW, and 50 MW" (energy storage agreements; a test keeps them out); ComEd's "New TSAs of 6.5+ GW" in Exelon's news lists (the word for what a TSA is was not in the slide); AES's "New Large Load Growth (ESA/CSA) MW ... 1810.0MW | 1945.0MW" (an executive-pay target and result in IPALCO's 10-K, not a filing of load).
  - Two drafts not kept: one read "ESAs of" and "TSAs of" before a figure (it took TXNM's storage); one limited every continuation to 250 characters (it lost WEC's "Site potential up to 3.5 GW"). Instead, a figure taken by this mend carries no next figure (the slide's "60 GW 51 GW 21 GW" some 500 characters on).
  - Rows of table60 lost: none (`runs/c940/diff_60_64.read.out`). Part F's check sheet: 248 checks (was 242).

## 13:07 UTC

- **C940-90, eye read 21: 60 of the 1,645 figures the reader saw and did not take** (seed 94021; `runs/c940/eye_not_taken.py`, `runs/c940/eye21/not_taken_60.csv`; no change to the table):
  - 58 of 60 rightly left out: thresholds, generation and storage, totals, repeats, earlier values, peaks. In 4 the reason given is not the true one (a resource need called an earlier value, a threshold called "no load word", a solar PPA called battery); each is still not load.
  - Not right: FirstEnergy's "WV Pipeline demand increased ~6x to ~6 GW" (27 October 2026) was dropped as "not load: CCGT", a word of the next bullet. Known limits.
  - Not sure: CenterPoint's "Internal projection through 2030 ~13GW ( 6GW)" (24 July 2025). What the 6 GW is, the slide's text does not say.
  - Three mends tried, none kept (`runs/c940/mend_reader61.py` to `63.py`, each marked NOT KEPT; diffs read row by row in `runs/c940/diff_61_62.read.out` and `diff_61_63.read.out`):
    - 61: the words after a figure stop at a bullet. It took the ~6 GW, but with the next bullet's stage ("Signed reservation agreement" for turbines: under agreement).
    - 62: stage words inside the figure's own bullet. It also turned DTE's executed 1.4 GW to asked and FirstEnergy's "expect 1.5 GW to be contracted" to under agreement.
    - 63: the before-part of 62 alone. It moved Sempra's 27 GW from "Eligible" to "studies", a word of another line of a checklist slide.
  - The reader is as after mend 60: a rebuild gives table60's rows exactly; 199 tests pass. FirstEnergy's WV pipeline is in the table as the deck's state-table cells (5,870 MW for 2036F).
- **C940-89, the grid field read for rows whose grid comes from a company's EIA-861 record** (table60; no change):
  - Each parent's one balancing authority, by state: Exelon's IL rows are ComEd's (PJM); Evergy is SPP; WEC, DTE, CMS, Alliant and Ameren are MISO; Southern is SOCO; Pinnacle West AZPS, TEP TEPC, Avista AVA.
  - AEP, whose companies span PJM, SPP and ERCOT, gives no grid from the parent. Kentucky Power's one row is PJM. PPL's Kentucky rows have no grid.
  - None found wrong.

## 13:02 UTC

- **C940-88, eye read 20: the table as written now** (seed 94020; 60 of the generic reader's 758 rows on table60, rows drawn before included; `runs/c940/eye20/kept_60.csv`; no change):
  - 58 of 60 right. This is the share for the method note and AF-C940-5: the reading of the table as written, after mends 15 to 60.
  - Not right: K18, Oncor's 14 GW of Conditional Load (5 November 2026) takes "Eligible" from the figure before it. Its status, asked, is right. Known limits (Batch Zero classes, slides that run together).
  - Not sure: K32, AES's 310 MW retail supply agreement to support data centers in Ohio (whose load is not said; as eye read 10).
  - Earlier fresh draws, each on the table of its time: reads 1 to 5 gave 39, 36, 36, 27 and 46 of 60; reads 6 to 15 gave 50, 49, 50, 46, 55, 54, 54, 56, 54 and 53 (`runs/c940/review_counts.out`).

## 13:00 UTC

- **C940-87, the after-freeze rows read against table60** (`docs/state/after_freeze.md`, AF-C940-1 to 5):
  - AF-C940-2's balancing authorities outside the view's grid keys are now AZPS, SOCO, PGE, AVA, TEPC, IPCO, FPL and LGEE (63 rows). 229 rows have no grid.
  - The list written on table48 also named NWMT, SCEG and PNM. NWMT's 2 rows were Colstrip's (gone with mend 58); SCEG's 1, FPL's 8 GW in Dominion's copy, left with mend 49 (a figure at another parent's company). PNM had no row with a figure in table48 already: that name was out of date when written (checked table by table, `runs/c940/table48` to `table60`).
  - The other four rows hold as written.

## 12:59 UTC

- **C940-86, Part E, North and South Dakota** (the last two states whose robots allow; 9 requests, 86 of 90 now; `docs/state/c940/part_e_sites.csv`):
  - South Dakota: the commission's site links its terms to the state's disclaimer page (sd.gov/disclaim.aspx; sd.gov's robots file is empty). That page is a script shell, so its terms cannot be read. As Florida and Michigan: not read.
  - North Dakota: terms are a disclaimer of accuracy with no reuse rule; the case host has no robots file (404).
    - Read: Montana-Dakota's 2027 electric rate case, PU-26-241, its direct testimony (351 pages).
    - It names only Rate 45's threshold (10 MW of high-density computing, load factor 85%). It says large loads such as data centers are left out of the long-term load forecast.
    - No figure. MDU's 350 MW and 430 MW under agreement stay the SEC table's.
  - Every state on Part E's list is now read or listed as not read, and why. The opening's point 4 now counts seventeen commissions not read.

## 12:57 UTC

- **C940-85, the review's standing lines read again against table60** (no change to the table):
  - Part E beside the SEC table now: of the 93 commission figures, 4 are the same figure, 18 another figure for the same company and stage, and 71 have no SEC figure of that stage (`runs/c940/parte/commission_facts.out`). C940-17 gave 4, 24 and 65 on table15. The mends since moved some SEC figures to another stage. C940-3, C940-14 and C940-17 now say "then" and point here.
  - Still true on table60: Exelon's "high probability load" not stated (6 rows, C940-1); Oncor's 293 GW asked and its 10,000 MW in service (C940-4); Part F's EIA-861 line (35 set beside: 15 and 20; 81 not).
  - The method note gains the reading of chain 900's 221 rows; repeats unchanged (29 and 27; `runs/c940/repeats_count60.out`).

## 12:55 UTC

- **C940-84, the opening read again against table60; reads 17 to 19 counted** (no change to the table):
  - The five opening lines agree with `runs/c940/review_counts.out` on table60: 997 rows; asked 365, in study 45, under agreement 358, in service 24, not stated 187; 57 companies; Duke, Exelon and Southern's figures by stage.
  - `runs/c940/review_counts.py` now counts the verdicts of reads 17 to 19 (`runs/c940/eye17/`, `eye18/`, `eye19/kept_c900.csv`): 60 of 60, 174 of 176, 35 of 38.
  - Read 18's two not right are FirstEnergy's "beyond 2029F" rows, on the table of their time (mend 59). Read 18's 176 rows are those of the cell check, 159 by machine and 17 by eye.

## 12:55 UTC

- **C940-83, eye read 19: the last 38 of chain 900's readers' rows (Exelon's 25, NorthWestern's 13); mend 60; the table written again** (table60; `runs/c940/eye_c900_prose.py`, `runs/c940/eye19.out`):
  - 35 of 38 right, 2 not right (mended), 1 not sure. Every one of chain 900's readers' 221 rows has now been read, by eye or against its cell.
  - Not right: Exelon's 4 GW (1 May 2025) and 5 GW (31 July 2025) of "other phase 1 additions" were not stated. The same decks define phase 1 ("projects where initial design is complete and deposits are collected"), and these figures are a part of the 16 GW "undergoing analysis and design" (in study).
  - Mend 60 (`runs/c925/build_table.py`): an Exelon measure naming phase 1 is in study. 2 rows changed, nothing else. 1 test that fails before; 199 pass.
  - Not sure: Exelon's 12 GW of 1 May 2025, "Phase 1 load being studied as a part of a batch process ("cluster study")", is named to ComEd (IL). That deck does not say whose cluster study it is; the deck of 31 July 2025 says "at ComEd". Known limits.
  - Right, as the method reads them: Exelon's "committed" pipeline (~19 GW, ~18 GW) under agreement, of which the decks say ~45% is secured with TSAs; "high probability load" not stated (the default); NorthWestern's figures under letters of intent asked, under development agreements under agreement.
  - NorthWestern's 400 MW and 75 MW of 13 February 2025 have no state, though the sentence before says "data centers being developed in Montana"; the same words in the release of 31 July 2025 give MT. Blank, not wrong.
  - Table60: 997 rows (in study 45, not stated 187), 758 found again, PASS. Written under the data lock at 12:54:29 to 12:54:34 UTC.
  - Part D's by-quarter sheet loses the two rows that were the largest not-stated figure of their quarters. Part F unchanged (242 checks).

## 12:52 UTC

- **C940-82, eye read 18: every one of chain 900's FirstEnergy and PG&E rows checked against its cell by machine; mend 59; the table written again** (table59):
  - `runs/c940/check_c900_cells.py` parses each deck's table ("Data Center Demand - By State (MW) 2026F 2031F 2035F ..." and PG&E's "MWs <month> <month> ... <stage> a b"). For each row it takes the cell for its state, stage and column year (or month), and compares.
  - 176 rows: 159 agree with their cell, none differs. The 17 not placed are figures in the decks' prose (load studies, long-term pipeline and contracted demand, PG&E's slide of 4 February 2025). Read by eye, each one is its text's figure and stage.
  - One fault in those 17: FirstEnergy's 11,130 MW, and February's 6,115 MW, are "long-term pipeline demand (beyond 2029F)". Both were dated 2029, because `runs/c925/build_table.py` took any "20XXF" in the measure as the service year.
  - Mend 59: "beyond 2029F" stays as the date words and names no year. 2 rows' year now blank, nothing else changed. 1 test that fails before; 198 pass.
  - Table59: 997 rows, 758 found again, PASS. Written under the data lock at 12:51:48 to 12:51:53 UTC. The sheets change only in their headers.
  - Of chain 900's readers' 221 rows, 176 are now checked against their cells. Of the other 45 (Exelon's 29, NorthWestern's 16), 7 were read in read 17 and 38 remain to read. Exelon's and NorthWestern's are prose only, so a cell check does not apply; 7 of their 45 were in read 17 (corrected at 12:52 UTC from 10).

## 12:49 UTC

- **C940-81, eye read 17: 60 of chain 900's readers' 221 rows** (FirstEnergy's, Exelon's and PG&E's decks, NorthWestern's request sentences; seed 94017; `runs/c940/eye_c900.py`, `runs/c940/eye17/kept_c900.csv`; no change):
  - 60 of 60 right against the deck's own text. 47 FirstEnergy, 6 PG&E, 4 Exelon, 3 NorthWestern (corrected at 12:52 UTC from 44, 6, 6 and 4, counts written without the file; counted in `runs/c940/eye17/kept_c900.csv`).
  - FirstEnergy's state tables: each row's state, stage (Contracted or Pipeline) and column year match. The Q3 2026 deck's last column is 2036F, not 2035F, and is kept as 2036 (12 rows).
  - Exelon, 30 October 2026: Mid-Atlantic's ~9 GW is in the row "Within current or future cluster studies", which with ComEd's ~14 GW makes the "Future Pipeline ~23 GW". Asked.
  - NorthWestern's 1,250 MW and 1,500 MW are named to development agreements, with electric service agreements still to be signed. They are under agreement as the method reads it.
  - The generic draws (1 to 16) never took these rows; this is their first read by eye in chain 940.

## 12:47 UTC

- **C940-80, eye read 16: the last 9 rows never drawn** (seed 94016; `runs/c940/eye16/kept_60.csv`; no change):
  - 9 of 9 right: PPL's 4 GW of "projects with a probability of success of 50% or greater" (not stated), Avista's 500 MW, FirstEnergy's 4.1 GW contracted, DTE's Google 1.0 GW "(approved and in plan)", DTE's 4 GW of opportunities, WEC's 3.5 GW site potential and 1,800 MW forecast, Pinnacle West's 640 MW, Ameren's 3.4 GW under construction agreements.
  - With it, every one of the generic reader's 758 rows on table58 has been read by eye in one of draws 1 to 16, each on the table of its time. Every dropped sentence was read by draw 13.
  - `runs/c940/sample_eye.py` now draws fewer than 60 when fewer are left.

## 12:47 UTC

- **C940-79, the Known limits read whole against table57; mend 58; the table written again** (table58):
  - The list's own items hold on table57: Black Hills's 600 MW in CO; FirstEnergy's 11 GW in PA; the 2022 option to 75 MW under agreement; PPL's 2.3 GW named to KU; the Batch Zero classes; FPL's 12 GW not taken.
  - Four items the review calls Known limits were missing from the list: interleaved slide columns (C940-74 K6), Oncor's slide tables (K49), CenterPoint's quarters side by side (C940-72), and Colstrip. The first three are added.
  - Colstrip (C940-66, C940-77 K44), mended. NorthWestern's slides of February, March, June and September 2025 read "... 222 MW 222 MW 370 MW Avista & Puget Sound Energy 1400 MW Montana Peak Load". These are the shares of Colstrip Units 3 and 4 that NorthWestern takes from Avista (15%) and Puget (25%): generation, taken as load asked from the chart's "Montana Average Load" label (8 rows).
  - Mend 58: a figure with "ownership" in the 120 characters before it is a plant's share, not load. So is a run of bare MW figures named to two companies joined by "&" after it, within 800 characters of an ownership change in percent ("Increased ownership (from 15% to 55%)").
    - 8 rows gone, nothing else changed.
    - The first draft (the 120 characters alone) took only September's 2.
  - 2 tests that fail before; 197 pass.
  - Table58: 997 rows (979 figures; asked 365), 758 found again, PASS. Written under the data lock at 12:46:38 to 12:46:43 UTC.
  - NorthWestern Energy LLC (MT) no longer names a figure: 57 companies.
  - Part F: 116 figures, 242 checks. Part D's first figures unchanged. Repeats unchanged (29 and 27; `runs/c940/repeats_count58.out`).

## 12:44 UTC

- **C940-78, the repeats counted again by a saved script** (`runs/c940/repeats_count.py`, `runs/c940/repeats_count.out`; no change to the table):
  - On table48 it gives C940-62's figures exactly: 28 rows (service date 13, state 9, both 6) and chain 900's 27.
  - On table57: 29 (service date 13, state 10, both 6) and 27. The method note draft read "of the 988 figures, 28"; it now gives 987 and 29, and names the script.

## 12:43 UTC

- **C940-77, eye read 15; mend 57; the table written again** (table57; seed 94015, kept rows only; verdicts in `runs/c940/eye15/kept_60.csv`):
  - Kept rows: 53 of 60 right, 4 not right, 3 not sure.
  - Not right:
    - K7, Exelon's news list of 30 October 2026, "January 16, 2026 IL: Tract plans for 1GW Data Center November 12, 2025 MD: BGE Battery Storage Proposal": the 1 GW took BGE and MD from the next item. Mended.
    - K14, K44 and K52 are Known limits: Black Hills's 600 MW asked from the sentence before; NorthWestern's Colstrip MW; FirstEnergy's 5.6 GW taking OH from the "Ohio:" bullet before.
  - Not sure:
    - K8: DTE's "Google 1.0 GW (upside to plan)" reads not stated on 28 September 2026, while the same cell in other quarters takes "executed" from the figure before.
    - K10: AES's sub-bullet "1.2 GW of new data center load at US utilities" (not stated), whose parent bullet's words are not in the sentence.
    - K19: CMS's slide columns; which customer is ~660 MW is not in the words.
  - Mend 57: in a sentence with two or more items led by a state's two-letter label ("IL: ", "MD: "), the company counts only inside the figure's own item, and the label is its state.
    - The last label gives its state only when its item is short (120 characters to the end). A first draft gave IL to Exelon's whole 17+ GW pipeline after "IL: Digital Realty New Substation" and split it from its repeat; the guard test holds that.
    - 3 rows changed: Exelon's Tract 1 GW in February, July and October 2026, now the parent's, in IL.
  - 1 test that fails before, and the guard; 195 pass.
  - Table57: 1,005 rows, 766 found again, PASS. Written under the data lock at 12:43:16 to 12:43:21 UTC.
  - BGE no longer names a figure: 58 companies.
  - Part F: 117 figures, 244 checks. BGE's not-stated 1,000 MW is gone, and Exelon's 100 MW of 1 August 2024 left the sheet for Exelon's 1,000 MW in IL.

## 12:40 UTC

- **C940-76, the rows marked another body's read again; mends 55 and 56; the table written again** (table56; `runs/c940/whose_read53.out`):
  - 213 rows are not marked the company's own. 205 are chain 900's readers' own decks (Exelon, FirstEnergy, PG&E): the company's own, by that reader. The 8 others read again:
    - Right: Dominion's three 130 GW rows (the combined company's), Dominion's 8 GW "at Florida Power & Light" (mend 49), Oncor's 24 GW of ERCOT's forecast.
  - Not right, mended:
    - NextEra's merger slide of 18 May 2026: "... Dominion VA FPL Large Load Pipeline 1 GW" took a 1 GW pipeline. The raw text shows a chart title with its footnote mark and unit (the next chart reads "Top 10 Electric Generation Owners in the U.S. 1 GW 225 - 260+ ...").
    - Mend 55: a bare "1 GW" or "1 MW" after a title word, with nothing after it, is set aside as "a chart title's footnote mark and unit, not a figure". Of the table's 22 distinct bare "1" figures, only this one has that shape. 1 row gone.
    - NextEra's two 130 GW rows of the combined company took FL and FPL from NextEra's and FPL's EIA-861 records. Mend 56: a figure that is another body's takes no state or grid from a company's EIA-861 record; a state or ISO the sentence names still stands. 2 rows changed.
  - 2 tests that fail before; 193 pass.
  - Table56: 1,005 rows (987 figures; asked 373), 766 found again, PASS. Written under the data lock at 12:39:56 to 12:40:01 UTC.
  - Table55 (mend 55 alone) was built and diffed but not written.

## 12:36 UTC

- **C940-75, states named only inside a company's name** (`runs/c940/state_by_name_read.out`; no change to the table): 170 rows take their state from the sentence; in 46 (distinct) the state's every mention follows a capitalised word.
  - Right, 44: the company is that state's utility (AEP Texas, AES Ohio, AES Indiana, Ameren Missouri, Oncor under "Sempra Texas", WEC's Wisconsin segment, NorthWestern's Montana, Black Hills's Ready Wyoming).
  - Not right, 2: the merger slides of 18 May 2026 ("130+ GW large load", "15 GW of large load hubs by 2035"), VA from "Dominion Energy Virginia" in another clause.
  - Mend 54 (a state's name after "Energy " is a company's) moved the fault: the 15 GW took the parent's FL and FPL, the 8 GW took NC alone, and one row merged. Not kept; the reader is as after mend 53, and table53 stands. Known limits says so.

## 12:35 UTC

- **C940-74, eye read 14; mend 53; the table written again** (table53; seed 94014, kept rows only: every dropped sentence was read in draws 1 to 13; verdicts in `runs/c940/eye14/kept_60.csv`):
  - Kept rows: 54 of 60 right, 4 not right, 2 not sure.
  - Not right:
    - K6, Oncor's slide of 2 April 2024: "Facilities in queue range in ... size from 300 MW to 2.6 GW". Its date "in 2023" and its kind ("not data centers") are words of another column of the slide (Tyler's growth). A slide's interleaved columns: Known limits.
    - K25, NextEra's 16.5 GW of federal hub projects "two in Texas and one in Pennsylvania": state FL and grid FPL were the parent's. Mended.
    - K46, Black Hills, 5 August 2026: "Progressing toward completion of multiple definitive agreements for a 1.8 GW data center project in Wyoming" was not stated. Mended: asked, as "seeking" reads the same 1.8 GW in the same filing.
    - K49, Oncor's 210 GW "Data Center / IT" read not data centers: Oncor's slide cells, Known limits.
  - Not sure: K28, CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements" (not stated; the agreements may be the load's); K44, AEP's 20 GW of "commercial and industrial load additions" read not data centers.
  - K54, Otter Tail's 100 MW of 3 May 2022 (not stated), is right. The draw's print showed the February filing's sentence before; the May filing's ("added new load with a customer") names no stage.
  - Mend 53:
    - A company's or the parent's one state is used only when the sentence names no state or names that one. Its balancing authority is used only when that state was not set aside so.
    - "Progress toward ... definitive agreements" is asked.
    - 5 rows changed: NextEra's 16.5 GW (no state, no grid), NextEra's 8 GW of 18 May 2026 (no state; it names North Carolina, South Carolina and Virginia) and 15 GW (no grid; its VA comes from the name "Dominion Energy Virginia" in another clause, unchanged), Black Hills's 1.8 GW twice (asked).
    - Exelon's 100 MW of 1 August 2024 names Illinois and Maryland, both in PJM, and keeps PJM (a guard test).
  - 2 tests that fail before, and the guard; 191 pass.
  - Table53: 1,006 rows (asked 374, not stated 189), 767 found again, PASS. Written under the data lock at 12:34:43 to 12:34:48 UTC.
  - Part F's tracker line moves: 70 agree, 5 none in the state, 43 not set beside.
  - `runs/c940/eye_full.py` prints a draw's whole sentence around the figure.

## 12:31 UTC

- **C940-73, NextEra's 16.5 GW of federal hub projects** (C940-72's read; no change): the release's paragraph read whole; whether the figure is load or generation is not in the words. Asked as Q5, with a default.

## 12:30 UTC

- **C940-72, the "under agreement" rows over 5 GW read; mend 52; the table written again** (table52):
  - Read: 58 rows, 47 distinct (`runs/c940/big_agreed_read.out`). Right: AEP's commitments and Letters of Agreement, Southern's Large Load Contracts, PPL's signed electric service agreements and under construction, Exelon's commitments, FirstEnergy's contracted demand, Pinnacle West's 5.8 GW committed, Duke's 7.6 GW.
  - Not right, mended (2 rows):
    - CenterPoint, 23 April 2026: "Announces 12.2 gigawatts of firmly committed industrial load at Houston Electric, expecting 8 gigawatts of data center load to be energized by 2029". The 8 GW took "committed" from the figure before it; an expected figure no longer does (the release's "now expecting to energize 8 gigawatts" was already not stated).
    - FirstEnergy, deck of 30 July 2025: "Pipeline Contracted 5,650 14,365 MW Contracted represents a contract to construct facilities". The 14,365 MW took "Contracted" from the definition after it. The deck's bars say it is the pipeline (3,235 + 11,130; chain 900's chart reader has 11,130 as pipeline beyond 2029F and 2,695 as contracted in 2029F). A figure right after a legend of two stage labels is now not stated: the words cannot say which label is whose.
  - Not mended: CenterPoint's slide of 23 April 2026 gives 7.5 GW firmly committed for 4Q 2025 beside 12.2 GW for 1Q 2026; the 7.5 GW row carries the filing's date, one more chart repeat under another quarter (Known limits).
  - Part D's quarter sheet: FirstEnergy's largest under-agreement figure of 2025 Q3 is now 2,695 MW (it was 14,365).
  - 2 tests that fail before; 188 pass. Table52: 1,006 rows (under agreement 358, not stated 190), 767 found again, PASS. Written under the data lock at 12:30:08 to 12:30:13 UTC.

## 12:27 UTC

- **C940-71, the "asked" rows over 10 GW read; mend 51; the table written again** (table51):
  - Read: 108 rows, 106 distinct (`runs/c940/big_asked_read.out`): queue totals (Oncor, CenterPoint, AEP's 190 GW of "load requests at various stages of development"), data-center parts, pipelines (Exelon, FirstEnergy, PPL, PG&E), Batch Zero classes, and the merger slides' combined pipeline. Known already: AEP's 10.4 GW proposed campus (Samuel's Piketon ruling), Oncor's slide cells reading not data centers, the merged NextEra and Dominion pipeline, ERCOT's 24 GW (another body's).
  - Not right, mended: Oncor's release of 7 May 2026, "Oncor submitted 122 gigawatts of large load forecast data and 5.2 gigawatts of medium load forecast data through 2036 for inclusion in [ERCOT's] 2026 Regional Transmission Plan": the 122 GW read asked from "submitted"; forecast data submitted to a planner is now not stated, as the 5.2 GW already was. 1 row changed.
  - 1 test that fails before; 186 pass. Table51: 1,006 rows (asked 373, not stated 188), 767 found again, PASS. Written under the data lock at 12:27:11 to 12:27:16 UTC (sha256 in `runs/c940/table51.sha256`). Part F: Oncor's not-stated figure is now that 122,000 MW (it was the 5,200 MW); 118 figures, 246 checks.

## 12:26 UTC

- **C940-70, the "none named" parents spot-read** (18 parents; `runs/c940/nonenamed_read.out`; no change):
  - Their not-taken figures (441) are generation, storage, thresholds and earlier values: solar 93 and 11, battery 48, renewable 19, wind 13, combined cycle 10; thresholds 51 (OG&E's "one megawatt" and "50 MWs" tariff limits); no load word 42; an earlier value compared with 28; Central Hudson's 23 are other Fortis companies'.
  - Xcel (161 documents; 64 sentences with a figure): the largest, "a total resource need ranging from approximately 5,300 MW to 10,200 MW by 2030" (SPS's IRP), is a resource need, not load.
  - Entergy (65 documents): its kept text, searched whole, has three figures near "data center", none of load (225 MW of solar, 60 MW of distributed generation, "an additional 4.5 gigawatts" of power island equipment). Its releases name data centers 3 to 5 times each without a figure.

## 12:25 UTC

- **C940-69, the opening lines and the coverage sheet checked against the table** (no change): the five opening lines agree with `runs/c940/review_counts.out` (Duke 7,600; Exelon's four stages; Southern 20,000; 33 parents with rows, 18 none named, 1 not read). The coverage sheet's figure rows agree with the table parent by parent, and by stage sum to asked 374, in study 43, under agreement 360, in service 24, not stated 187 (988 figures; with the 18 none-named rows, 1,006).

## 12:23 UTC

- Section times from 12:03 to 12:23 UTC are the times of their commits. They were first written ahead of the clock (12:04 to 12:42) and are corrected here; the write times inside each item were read from the clock and stand.
- **C940-68, Part D's first figures read again: what moved from table35 to table50** (`docs/state/c940/part_d_first.csv`; no change to the table). Nine parents changed; each change is a mend's:
  - First figure: AES's moved from 2,000 MW not stated (10-K, 28 February 2022) to 3,000 MW asked (1 August 2024): mend 37 took out the 2 GW, a label of generation output. Edison's 5,600 MW (25 July 2024) went from asked to not stated (mend 36: a load growth forecast). NextEra's moved from FPL's 21,000 MW asked (24 July 2026) to NextEra's 15,000 MW not stated (18 May 2026), once the merger slides' own figures counted as NextEra's (mend 45). Otter Tail's 100 MW went to under agreement (mend 48).
  - Row counts: Exelon 35 to 33 (mend 36) to 34 (mend 45); Southern 11 to 10 (mend 40); Dominion 4 to 6 (mend 45) to 5 (mend 49); NextEra 2 to 4 and Oncor (Sempra) 55 to 57 (mend 45); Portland 9 to 8 (mend 50); AES 18 to 17 (mend 37).
  - The year of each parent's first figure, now (table50, by the second count): 2022 for 5 parents, 2023 for 2, 2024 for 9, 2025 for 10, 2026 for 7. C940-8 gave 6, 2, 8, 13 and 4 on table13; AES's 2 GW of 2022 is no longer among them.

## 12:22 UTC

- **C940-67, ERCOT Batch Zero rows read for consistency** (31 rows of Oncor, CenterPoint and AEP whose text names Batch Zero, base load or studied load; `runs/c940/batch_zero_read.out`; no change):
  - Each row follows its nearest words, and the classes differ across like figures: "studied load" in a sentence reads in study (Oncor 17 GW, 21 GW); "Eligible as Studied Load" reads asked (CenterPoint ~4 GW, ~2 GW); "base load" reads asked (Oncor 27 GW, 24 GW); AEP's "prospective load seeking consideration for participation in the Batch Zero process" reads asked.
  - Added to Known limits. Not mended: which stage a Batch Zero class is depends on ERCOT's process, not on the filing's words.

- **C940-66, eye read 13; mend 50; the table written again** (table50):
  - Eye read 13 (`runs/c940/eye13/kept_60.csv`): 60 kept rows of table49 not drawn before (seed 9413); no dropped sentence is left unread. 56 right, 2 not right, 2 not sure. Five of the right are NorthWestern's development agreements, right under Q4's default.
  - Not right: NorthWestern's Colstrip 370 MW (Known limits); Portland's slide "430 MW" read as requests from the figure before, when the sentence before says "Executed contracts with five data center customers for nearly 430 MW". Not sure: CenterPoint's 12 GW of "firmly committed industrial load" (kind); CenterPoint's "Eligible as Studied Load ~2 GWs" reads asked, where Oncor's studied load reads in study.
  - Three right rows carry stage words that are another figure's (DTE's 1 GW Google agreement, Ameren's 1.2 GW construction agreements, DTE's 4 GW of opportunities); their stage is right.
  - Mended (mend 50): a figure whose stage comes only from the figure before it, and that the sentence before states with stage words just before it, takes that stage. Portland's 430 MW is then the executed contracts' figure again, and the rule of session 26005 keeps one row of a figure a document repeats: 1 row fewer, no other change.
  - 1 test that fails before; 185 pass. Table50: 1,006 rows (988 figures, asked 374), 767 found again, PASS. Written under the data lock at 12:21:36 to 12:21:41 UTC (sha256 in `runs/c940/table50.sha256`). Part F unchanged: 118 figures, 246 checks.
  - The method note draft's line on repeats corrected: a figure repeated with the same MW, stage, state and service date is one row (session 26005's rule); the 28 restated rows of C940-62 differ in service date (13), state (9) or both (6).

## 12:19 UTC

- **C940-65, mend 49: a figure at another parent's company; the table written again** (table49):
  - Dominion's merger slides (18 May 2026): "includes 8 GW of large load at FPL through 2032". The reader named it to Dominion Energy South Carolina; after mend 45 it read as Dominion's own.
  - Mended: when the words just after a figure say it is "at" an operating company of another parent, and of none of the filer's, the row is marked another company's, naming it; its utility is the filer's parent, and its state and grid are that company's (FL, FPL). 1 row changed. The same words in NextEra's own copy keep FPL as NextEra's company (a guard test). Known limits loses this line.
  - 2 tests (1 fails before); 184 pass. Table49: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:18:40 to 12:18:45 UTC (sha256 in `runs/c940/table49.sha256`). Companies named: 59 (Dominion Energy South Carolina has no row now). Part F: 118 figures, 246 checks (the row leaves the sheet: another company's figure is not set beside the filer's).

- **C940-64, Part E's 22 paired rows read** (commission figure beside an SEC figure; no change): every pair is a fact pair as the sheet's note says ("the two count what their words say"). Two things a reader should know: Oncor's commission figures "under construction or energized" (5,846 and 2,551 MW, September 2025) are set beside the SEC's in-service 8 GW, a narrower class; and Oncor's 265 MW is set beside the SEC's 4 GW "Oil + Gas" cell of February 2026, the nearest not-stated figure by date.

## 12:16 UTC

- **C940-63, every row's filing checked against the work lists** (`runs/c940/filing_check.out`; no change to the table): all 1,007 rows' addresses are filings of the three work lists (Part A's 967, Part D's 2022 and 2023 filings 30, Part B's holes 10). Date, form and CIK agree with the list in every row.

## 12:15 UTC

- **C940-62, units and repeats checked whole on table48** (no change to the table):
  - Units: all 989 figures give their MW from the value and unit as written (MW 393, GW 332, gigawatts 113, GWs 60, megawatts 57, MWs 20, gigawatt 10, megawatt 4); 0 differ (`runs/c940/units_check.out`). Largest: Oncor's 298 GW queue (6 August 2026); smallest: NorthWestern's 5 MW (31 July 2025).
  - Repeats (`runs/c940/dup_check.out`): no event id twice; no figure taken twice from one sentence. Within one document, 27 figures are restated in a second sentence with the same company and stage (28 rows), as the method note's "not a sum" allows; chain 900's readers give 27 more rows that repeat a figure under another year, measure or quarter of the same slide (PG&E's slides show two quarters side by side).
  - The method note draft now states the 28 and the 27.

## 12:14 UTC

- **C940-61, the stage words of "asked" and "under agreement" read by distinct words** (`runs/c940/stage_words.out`: 43 distinct for asked, 75 for under agreement; no change to the table):
  - The words are stage words in every case read. One question raised: "development agreement" (48 rows, all NorthWestern's Montana slides and 10-Qs) reads as under agreement; whether it should is now Q4 above, with its default.
  - "contracts submitted" and "submitted energy contracts" (signed contracts filed for approval) read as under agreement; "eligible" (Batch Zero) as asked.

- **C940-60, the "not stated" rows read whole; mend 48; the table written again** (table48):
  - Read: 188 rows, 116 distinct (`runs/c940/notstated_read.out`). Nearly all are forecasts or plans with no stage (AEP's 69 GW of load additions, Ameren's and WEC's demand forecasts, Black Hills's 600 MW plan, FirstEnergy's risk-factor "up to 16,985 MWs"), rightly not stated. Already in Known limits: AES Indiana's 390 MW, CenterPoint's 8 GW, FPL's 8 GW named to Dominion Energy South Carolina, Tract's 1 GW named to BGE.
  - Not right, mended: Otter Tail's 100 MW (earnings release, 15 February 2022): the sentence before says it "received regulatory approval ... for the addition of a new load with a customer"; now under agreement, from the sentence before. 1 row changed.
  - Not sure: Black Hills's 1.8 GW ("Progressing toward completion of multiple definitive agreements", 5 August 2026); CMS's ~200 MW of 2022 new load beside ">80 agreements" on a slide.
  - 1 test that fails before; 182 pass. Table48 (table47 was the state rule not kept): 1,007 rows, 768 found again, PASS. Written under the data lock at 12:13:32 to 12:13:37 UTC (sha256 in `runs/c940/table48.sha256`). Part F: 119 figures, 248 checks (Otter Tail's 100 MW under agreement is a new figure).

## 12:12 UTC

- **C940-59, the "in study" and "in service" rows read whole** (no change to the table):
  - In study: 43 rows, 35 distinct (`runs/c940/instudy_read.out`). 33 right. Not right: Oncor's 10 GW on the slide of 5 November 2026 ("17 GW 8 GW 21 GW 10 GW Studied Load Energized Studied Load Energized") is energized, not studied. Not sure: Oncor's 44 GW of Batch Zero eligible load on the same slide, given "Studied" from the figure before. Both are slide grids (Known limits).
  - In service: 24 rows, 20 distinct (`runs/c940/inservice_read.out`). All 20 right on stage. On CMS's slides (30 October 2025, 28 April and 27 October 2026), which project the "450 MW Online" belongs to is not clear from the text; the row is at the parent.

## 12:11 UTC

- **C940-58, the grid field read for rows whose grid is named in the sentence** (93 rows; no change to the table):
  - The ISOs named: ERCOT 56 (Oncor, CenterPoint's Batch Zero, AEP Texas), MISO 26 (MDU, DTE, CMS), PJM 8, SPP 3. Read the ones that could be wrong (AEP, CenterPoint outside Texas, Evergy, MDU, NorthWestern): all right but one not sure, NorthWestern's "500+ megawatt data center" letter of intent with Quantica reading SPP (its state is not stated in the slide).
  - Tried mend 46's rule for the state (a state named only in another clause gives way to the named company's one state): it changed no row, so it was not kept (`runs/c940/mend_reader47.py`, marked not kept).

## 12:10 UTC

- **C940-57, mend 46: a grid named in another clause; the table written again** (table46):
  - Found reading Part F's new figures after mend 45: FPL's "8 GW of large load at FPL through 2032" (NextEra's slides of 18 May 2026) read grid PJM from the next clause, "Dominion Energy VA/NC: PJM Load forecast".
  - Mended: an ISO named only outside the figure's own clause gives way to the named company's one balancing authority in EIA-861. 2 rows changed: FPL's now reads FPL; the same figure on Dominion's slide, named to Dominion Energy South Carolina (Known limits), now reads that company's own.
  - Part F's 4 new figures after mend 45, read: Dominion's 29,500 in study (Dominion VA's "Substation Engineering Letter of Authorization", at the parent) right; Exelon's 18,000 under agreement of 12 February 2026 right; NextEra's 15,000 not stated ("15 GW of large load hubs by 2035") right in figure, its state VA not right (a slide's state, Known limits); Dominion Energy South Carolina's 8,000 not right (Known limits).
  - 1 test that fails before; 181 pass. Table46: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:09:33 to 12:09:38 UTC (sha256 in `runs/c940/table46.sha256`). Part F: 118 figures, 246 checks.

- **C940-56, the "whose" field read whole; mend 45; the table written again** (table45):
  - Read: the 14 rows marked another body's (`runs/c940/whose_other_read.out`). 6 right (the combined NextEra and Dominion pipeline, ERCOT's "Includes 24 GW demand in the Permian Basin"), 8 not right.
  - The field read another body's words anywhere in the sentence; on a slide the sentence is the slide. Oncor's own "15 GW 25 GW interconnection" (6 August 2024) read as ERCOT's from "ERCOT forecasts 152 GW" a bullet later; FPL's internal 8 GW read as PJM's from the next clause; Exelon's "18 GW Commitments" read as PJM's; Dominion VA's own 29.5 GW read as the combined company's.
  - Mended: another body's words count only within the figure's own clause (from the last ";", sentence end or bullet before it to the first after it, at most 200 characters each side); a clause that begins "Includes" is read with the one above it. 8 rows changed, all 8 now right. The test of 9 December that pinned Dominion VA's 29.5 GW as another body's (a known limit then) now says the company's.
  - 3 tests (2 fail before); 180 pass. Table45: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:08:19 to 12:08:24 UTC (sha256 in `runs/c940/table45.sha256`). Part F grew to 118 figures, 246 checks: rows another body's no longer are now set beside.

## 12:05 UTC

- **C940-55, the load kind read whole for rows naming other load; mend 44; the table written again** (table44):
  - Read: the 46 rows whose kind is "not data centers" or "data centers and other load" (43 distinct; `runs/c940/kind_read.out`). 28 right, 8 not right (5 mended, 3 not), 7 not sure.
  - Mended (6 rows): Pinnacle West's "Data centers are projected to create up to 640 MW" (three filings) and CenterPoint's "increased its data center load forecast, now expecting to energize 8 gigawatts" now read data centers: on the words before a figure, data centers named nearer than other load win. CMS's "Reached agreement with large data center Up to 1 GW" (a slide, 31 July 2025), read as data centers and other load, changed the same way. Exelon's "committed data center pipeline ... (excludes other large load)" now reads data centers: other load an "excludes" leaves out does not count.
  - Not mended (slides): Oncor's "Data Center / IT 356 210 GW" cell reads not data centers, from the next cell; Oncor's "At least 38 GW of large load" expected in the 2026 RTP reads not data centers, from the next cell; CMS's "~200 MW" of new load in 2022 reads manufacturing, from the next item. Not sure: whether CenterPoint's 12.2 GW of "firmly committed industrial load" (five rows) and 10 GW of "new industrial load" include its data centers; Oncor's queue range "300 MW to 2.6 GW".
  - 2 tests that fail before; 177 pass. Only those six rows changed, and only their kind.
  - Table44: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:05:16 to 12:05:21 UTC (sha256 in `runs/c940/table44.sha256`).

## 12:03 UTC

- **C940-54, the service dates read whole; mend 43; the table written again** (table43):
  - Read: every row with a service date (304 rows, 212 distinct by figure and words; `runs/c940/date_read.out`). Chain 900's FirstEnergy chart rows carry their chart's forecast year by design. 207 right, 4 not right, 1 not sure.
  - Mended (3): AEP's "six GW ... bringing total contracted load growth through 2030 to 69 GW" (the date is the 69 GW's); Oncor's "226 GW and projects its peak demand to more than double by 2031" (the date is the peak's); Portland's "430 MW Legislation passed in 2025" (the date of a law). Each now has no date. PPL's "4 GW of additional peak demand through 2032" keeps its date (a guard test).
  - Not mended: Oncor's April 2024 slide gives "300 MW to 2.6 GW" the year of "residential additions in 2023" (a slide, Known limits). Not sure: FirstEnergy's 7,000 MW from its November 2024 chart, "through 2033".
  - 3 tests (2 fail before, the guard passes before and after); 175 pass. Only those three rows changed, and only their dates.
  - Table43: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:03:03 to 12:03:08 UTC (sha256 in `runs/c940/table43.sha256`).

## 12:01 UTC

- **C940-53, eye read 12 (seed 94012, table41), mend 42, the table written again** (table42):
  - Kept rows: 54 of 60 right (eye read 11: 54). Not right: NorthWestern's Colstrip slide (two rows) and LG&E's and KU's 2.3 GW named to KU (Known limits); FirstEnergy's "contracted demand at 6.4 GW; West Virginia demand up 137% to 4.3 GW" gave the company's 6.4 GW West Virginia (mended). Not sure: CenterPoint's 8 GW, two rows (Known limits).
  - Dropped sentences: only 10 were left that no earlier draw had read (of 957 extract sentences, 545 give no row; 535 were read in draws 1 to 11). All 10 rightly left out. Every sentence of the extract that gives no row has now been read by eye.
  - Mend 42: a state named in "<state> demand up N% to <figure>" counts only for that figure (1 test that fails before; 172 pass). It reaches that row only.
  - Table42: 1,007 rows, 768 found again, PASS. Written under the data lock at 12:00:18 to 12:00:23 UTC (sha256 in `runs/c940/table42.sha256`). Verdicts: `runs/c940/eye12/`.

## 11:58 UTC

- **C940-52, the state field checked; mend 41; the table written again** (table41):
  - No row's state differs from its named company's one state (EIA-861). Of the rows whose state the sentence named (174), the unusual pairs were read (11): 4 right, 7 not right.
  - Mended (mend 41, 1 test, 171 pass): states named after "primarily in" (or "mostly", "largely") are where most of a figure is, not its state. AEP's 69 GW and 6 GW (30 July 2026) no longer read Texas; three AEP rows that read "several named" now read not stated.
  - Not mended: a slide's state named elsewhere on the slide (Black Hills's 600 MW reads Colorado; FirstEnergy's 11 GW, Pennsylvania; NextEra's 15 GW, Virginia; the merged 130 GW, Virginia); Alliant's "total contracted data center demand is now approximately 3.4 GW", beside a 370 MW agreement "in Iowa", reads Iowa. A first draft for slides changed 101 rows and was dropped (Known limits).
  - Table41: 1,007 rows, 768 found again, PASS. Written under the data lock at 11:57:54 to 11:57:59 UTC (sha256 in `runs/c940/table41.sha256`). No stage changed.

## 11:56 UTC

- **C940-51, the utility of every row a company names, read whole; mend 40; the table written again** (table40):
  - Read: the 106 rows of the 16 parents with more than one operating company whose utility the reader took from a company named (PG&E's chain 900 rows apart), each with its words (`runs/c940/whose_read.out`). 85 right, 20 not right (13 mended, 7 not), 1 not sure.
  - Not right, mended (13 rows): Alliant's "IPL's and WPL's ... 2.1 gigawatts" and "(IPL) and Wisconsin Power and Light Company (WPL) now have 3 gigawatts" (later "have 3.4 gigawatts") were named to WPL; PPL's "(KU) service territories grew to 13.7 GW" (and its 11.6, 1.3, 14.7 and 12.8 GW) were named to KU; Southern's "traditional electric operating companies ... nine GWs" was named to Georgia Power, from the sentences before. Two companies named together and joined by "and" now give the figure to the parent, and so does Southern's phrase. Exelon's "18 GW Commitments" (12 February 2026), a Known limit named to ComEd, also falls to Exelon now.
  - Made less precise: Alliant's "900 megawatts for the QTS Madison site" (7 November 2025), in the same sentence as "IPL and WPL", was WPL's and now falls to Alliant.
  - Not right, not mended (7): FPL's 8 GW named to Dominion Energy South Carolina; Tract's 1 GW named to BGE (12 February and 30 October 2026, both not stated); NorthWestern's Colstrip slide (two rows); the merged 130 GW pipeline named to FPL in NextEra's copy; PPL's "2.3 GW of this load" under reimbursement agreements, LG&E's and KU's together, named to KU from the sentence before (Known limits, all). Not sure: NextEra's "FPL Large Load Pipeline 1 GW" on the merger slide.
  - 3 tests that fail before; mend 18's test, which held the LG&E and KU figure to KU, now holds it to PPL. 170 pass. Southern's Georgia Power row and its own row were the same figure: one row now (1,007).
  - Table40: 1,007 rows, 768 found again, PASS. Written under the data lock at 11:54:54 to 11:54:59 UTC (sha256 in `runs/c940/table40.sha256`). Part F: 114 figures, 238 checks (Georgia Power's and Kentucky Utilities' rows moved to their parents). Part E's facts: Georgia's figures set beside SEC figures change with them (another figure 18, no SEC figure of the stage 71, the same figure 4).

## 11:52 UTC

- **C940-50, mend 39 (whose utility, on a slide of panels) and the table written again** (table39):
  - Exelon's slides of 1 August 2024: "Maryland's Baltimore Peninsula Revitalization Three 115/13kV substations accommodating 100 MWs of new and existing customer load" was named to ComEd, the company named nearest (after the figure, in another panel). When the last state a slide names in the possessive within 150 characters before a figure ("Maryland's") is not the named company's one state, the figure falls to the parent: now Exelon Corp, state not given (Illinois and Maryland both named).
  - 1 test that fails before; 167 pass. Only that row changed (its utility, state and their bases); no stage changed.
  - Table39: 1,008 rows, 769 found again, PASS. Written under the data lock at 11:51:49 to 11:51:54 UTC (sha256 in `runs/c940/table39.sha256`). Part F: 115 figures, 240 checks (Exelon Corp's not-stated 100 MW is a pair of its own).
  - Part E: every state with a figure in the table has its commission read or listed under "Not read, and why" (31 of 31).

## 11:49 UTC

- **C940-49, eye read 11 (a fresh draw, seed 94011, of table37; none of the earlier ten draws' rows or sentences), mend 38, and the table written again** (table38):
  - Kept rows: 54 of 60 right (eye read 10: 55). All 5 wrong are Known limits: the merged NextEra and Dominion pipeline named to Dominion, Oncor's Samson Solar Energy Center (1,310 MW, mended now), BGE's substations named to ComEd, Oncor's quarter grid, NorthWestern's Colstrip slide. Not sure: AES's 310 MW of retail supply to data centers in Ohio (whose load is not said).
  - Dropped sentences: 59 of 60 rightly left out (eye read 10: 58). Not sure: Idaho Power's Lamb Weston service "to exceed 20 MW", read as a threshold.
  - Mend 38: a figure followed within a few words by a Solar or Wind Energy Center is a generation project, not load (1 test that fails before; 166 pass). It reaches only that row.
  - Table38: 1,008 rows, 769 found again, PASS. Written under the data lock at 11:48:38 to 11:48:43 UTC (sha256 in `runs/c940/table38.sha256`).
  - Verdicts: `runs/c940/eye11/kept_60.csv` and `dropped_60.csv`.

## 11:46 UTC

- **C940-48, mend 37 (two more Known limits) and the table written again** (table37):
  - AES's 10-K of 28 February 2022, "approximately 2 GW of other innovative structures with various customers": power AES sold, not load (dropped; it was not stated).
  - Portland's slides of 26 April 2024: the "1 GW" label beside "more than 1 gigawatt of wind energy on February 26, 2024" is the wind output, not load (dropped; it was in study).
  - 2 tests that fail before; 165 pass. Diff to table36: those 2 rows gone. Table37: 1,009 rows, 770 found again, PASS. Written under the data lock at 11:45:25 to 11:45:30 UTC (sha256 in `runs/c940/table37.sha256`).
  - AES's line is taken off Known limits; Portland's wind label, named as not mended in earlier sections, is mended now.

## 11:44 UTC

- **C940-47, mend 36 (two Known limits that reached headline figures) and the table written again** (table36):
  - SCE's "+5.6 GW" (six decks, 25 July 2024 to 1 August 2025) is its 2024 Distribution System Plan's 10-year forecast of all load growth, EV and other: not stated (it was asked, from a word later in the slide).
  - Exelon's slides of 30 October 2026: "Storage ... ~$1B 500 MW Not included in plan" and "1.5-3.5 GW Visible opportunity beyond the plan", beside the ACE-owned 500 MW storage project: storage capacity, not load (both dropped).
  - 2 tests that fail before; 163 pass. Diff to table35: 2 rows gone, 6 changed stage. Table36: 1,011 rows, 772 found again, PASS. Written under the data lock at 11:43:11 to 11:43:16 UTC (sha256 in `runs/c940/table36.sha256`). Part F: 238 checks.
  - Corrected on this page: Exelon's under-agreement figure in line 3 was ComEd's 1,000 MW of 30 July 2026, which mend 33 showed is Tract's 1 GW (not stated). Exelon's latest under-agreement figure is its 18,000 MW "committed data center pipeline" (6 May 2026).
  - Both were named as not mended in earlier sections (C940-39 and others below); they are mended now.

## 11:43 UTC

- **C940-46, Part F's 115 figures read** (each utility and stage's figure that the check sheet sets facts beside; `runs/c940/partf/figures_read.csv`): 103 right, 8 not right, 4 not sure. No change to the table.
  - All 8 not right are in Known limits: Exelon's storage opportunity (Atlantic City Electric's 500 MW and Exelon's 3.5 GW), Tract's 1 GW named to BGE (now not stated), Black Hills's 75 MW option, the merged pipeline named to Dominion, NorthWestern's Colstrip slide, Oncor's quarter grid and SCE's 10-year forecast.
  - Not sure: AES's two supply agreements "to support" data center load at US utilities (AES sells the power; whose load the figure is), CenterPoint's 8 GW and NextEra's 16.5 GW (both in Known limits).
  - Read and right though they looked odd: Ameren's and Union Electric's 6 and 9 GW are IRP load-growth forecasts (not stated); CenterPoint Houston's 14 GW was submitted to ERCOT's Batch Zero for potential large-load customers (asked); WEC's 3.5 GW is the Port Washington site's potential (asked).
  - A reader of Part F should take these 12 figures with their notes; the facts beside them are unchanged.

## 11:40 UTC

- **C940-45, Part D's first figures read again, mend 35 and the table written again** (table35):
  - `docs/state/c940/part_d_first.csv` against its state when the 2022 and 2023 rows were read (table13): 16 parents' first figure or its stage changed. 13 changes follow mends already made, and are right: Duke's 7.6 GW is under agreement; AEP's 15 GW is under agreement; Dominion's 8.5 GW is in study; CenterPoint's first figure is its 57 GW of interconnection requests; Portland's is 1.7 GW of requests (its 1 MW threshold is gone); NextEra's 2025 "1 gigawatt serving hyperscalers" is a renewables backlog, so its first figure is FPL's 21 GW of 2026.
  - Mended (2 tests; 161 pass):
    - DTE's "Executed non-binding term sheet and moving toward definitive agreements ... Anticipated load ramping up to 1.4 GW" (16 December 2024 and 7 January 2025) is asked. The figure sits in a sub-bullet of the bullet that names the term sheet; the rule reads that bullet.
    - Con Edison's "Port Authority Bus Terminal, growing from 5 to 47 MW" (5 November 2026) is not stated. It took "requests" from the sentence before (not mended in C940-39).
  - Black Hills's first figure stays its 2022 option to expand to 75 MW (Known limits).
  - Diff to table34: those 3 rows changed stage. Table35: 1,013 rows, 774 found again, PASS. Written under the data lock at 11:39:59 to 11:40:04 UTC (sha256 in `runs/c940/table35.sha256`). Sheets built again.

## 11:37 UTC

- **C940-44, Part E, three more states** (every state the table names already had an entry; these are the largest parents' states with no state in the table). Robots files first; 12 requests (66 to 77 of the 90 allowed; `docs/state/c940/part_e_requests.csv` now lists all 77):
  - North Carolina (Duke Energy Carolinas and Progress): the docket portal starw1.ncuc.gov names ClaudeBot, anthropic-ai and Claude-Web and disallows them. Not requested.
  - Kansas (Evergy): kcc.ks.gov has no robots file; the docket system estar.kcc.ks.gov did not answer. Not pressed (no retry).
  - Alabama (Alabama Power): the site allows all agents; its only policy page sets no reuse rule. The docket portal is an ASP.NET application, not pressed. The commission's minutes of 3 November 2026 record Docket 33709, Alabama Power's Rate FCR-LLDC ("Flexible Contract Rate - Large Load Data Centers"), recommended for approval effective 23 November 2026. No MW figure.
  - `docs/state/c940/part_e_sites.csv`: 31 states. Part E's figures are unchanged (93, in 8 states).

## 11:35 UTC

- **C940-43, the 18 "none named" parents checked against their documents** (no change to the table):
  - `runs/c940/none_named_scan.py` searched all 1,175 documents held for the 18 parents for a MW or GW figure within 200 characters of data-center or large-load words (`runs/c940/none_named_read.csv`). 13 parents have none.
  - The other five have figures, none of them the parent's own load:
    - Entergy (65 documents): generation for data center customers ("power island equipment by an additional 4.5 gigawatts"), renewables, distributed generation.
    - Xcel (209 documents): 1,900 MW of renewable generation for a data center's ESA, an RFP for 500 MW, and tariff thresholds of 50, 75 and 100 MW.
    - TXNM (87 documents): PNM's solar and storage purchases to serve the Meta data center (2022), and the PUCT's 75 MW threshold.
    - Central Hudson (67 documents, Fortis's): ITC's Big Cedar transmission upgrades "to serve up to 1,600 MW of new data center load" in Iowa, and TEP's 300 MW (TEP's own rows). A figure counts for Central Hudson only where it is named.
    - National Grid (5 documents): the UK ("demand for data centre connections now totals 13.5 MW", as written).
  - All 18 "none named" rows stand.

## 11:32 UTC

- **C940-42, AES's power purchase agreements (mend 34), the "not stated" rows again, and the table written again** (table34):
  - Mended (1 test; 159 pass): AES's "we signed 2.2 GW of new agreements with data center hyperscalers, and our backlog of signed Power Purchase Agreements is now 12.6 GW" (1 August 2024) is a power sale, not load (dropped, as the 12.6 GW already was).
  - The 184 "not stated" rows of table33 (`runs/c940/stage_read_not_stated33.csv`): 176 were read before (verdicts carried by row id, 167 right); the 8 new ones, all from mends 32 and 33, are right.
  - Table34: 1,013 rows, 774 found again, PASS. Diff to table33: that one row gone. Written under the data lock at 11:32:03 to 11:32:08 UTC (sha256 in `runs/c940/table34.sha256`). Sheets built again.
  - Every status has now been read whole at least once since mend 25: asked (396 at table30, 174 and 135 by stage word), in study (44), under agreement (365), in service (19), not stated (184).
  - Next: the 18 "none named" rows, and Part E's next states.

## 11:30 UTC

- **C940-41, every "under agreement" row read, mend 33 and the table written again** (table33):
  - All 365 "under agreement" rows of table32 (`runs/c940/stage_read_under_agreement.csv`): 356 right, 6 not right, 3 not sure. Every Alliant, Ameren, AEP, Evergy, MDU, NiSource, NorthWestern, PG&E, PPL, Pinnacle West, Southern and Tucson row is right, and all of FirstEnergy's contracted rows but one.
  - Mended (3 tests; 158 pass):
    - Exelon's slides of 12 February and 30 July 2026 list dated headlines; stage words no longer cross a headline's date, so "IL: Tract plans for 1GW Data Center" no longer takes another headline's TSAs (not stated).
    - FirstEnergy's "West Virginia demand up 137% to 4.3 GW" (28 July 2026) is the state's contracted and pipeline demand together: not stated.
    - Portland's "~130 MW average capacity" of a data center in its area is a size, not load (dropped).
  - Not mended: AES's "signed 2.2 GW of new agreements with data center hyperscalers" (1 August 2024), power purchase agreements (next mend); Black Hills's 75 MW option (Known limits). Not sure: CenterPoint's 8 GW (Known limits) and NextEra's 16.5 GW of federal hub projects (added to Known limits).
  - Diff to table32: 1 row gone, 3 with another stage. Table33: 1,014 rows, 775 found again, PASS. Written under the data lock at 11:30:08 to 11:30:13 UTC (sha256 in `runs/c940/table33.sha256`). Sheets built again: Part F 240 checks.
  - Left to read whole: the "not stated" rows again (184) and the 18 "none named".

## 11:27 UTC

- **C940-40, the "asked" pipeline rows read, mend 32 and the table written again** (table32):
  - Every "asked" row whose stage words are a pipeline, an application or intake (135 of table31; `runs/c940/stage_read_asked_pipeline_application_intake.csv`): 125 right, 8 not right, 2 not sure. Every Exelon, FirstEnergy, PG&E, PPL and Portland pipeline row is right.
  - Mended (4 tests; 155 pass):
    - CMS's "Corning Inc. ~450 MW a Online" (30 October 2025) is in service, as the later decks' "Online" already were.
    - DTE's "Google 1.0 GW (upside to plan) Additional Pipeline ~5 GW" (five decks of 2026): the 1 GW no longer takes the next label's "Pipeline"; it is not stated, and Google's 1 GW stays under agreement from the same slide's executed agreement.
    - DTE's "Executed agreement with Google to serve 1 GW data center ...; contracts submitted to MPSC" is under agreement (mend 31's rule now reads the words after the figure). These rows had been hidden by the build's merge of a document's rows of one MW and stage.
  - Not mended: two figures of Oncor's April 2024 regional slide, whose text runs together (the 1,310 MW Samson Solar Energy Center, which is generation, and the Permian's 26 GW forecast for 2040). Not sure: CMS's Ford BlueOval 900 MW marked "(In Plan)", and FPL's "Large Load Pipeline 1 GW" at a slide's end.
  - Diff to table31: 8 rows of table31 not in table32 (DTE's 1 GW rows changed stage, CMS's 450 MW). Table32: 1,015 rows, 776 found again, PASS. Written under the data lock at 11:27:27 to 11:27:32 UTC (sha256 in `runs/c940/table32.sha256`). Sheets built again.
  - Left to read whole: the "under agreement" rows with an agreement word (about 320).

## 11:23 UTC

- **C940-39, the strong "asked" rows read, mend 31 and the table written again** (table31):
  - Every "asked" row whose stage words are requests, inquiries, a queue, submissions, eligibility, negotiations, discussions, an MOU or letters of intent (174 of table30; `runs/c940/stage_read_asked_request_inquir_queue_submitted_seeking_eligible_negotiat_discussion_mou_non_binding_letter_advanced_stages.csv`): 155 right. Every Avista, AEP, PSEG, PPL and NorthWestern letter-of-intent row is right, and every Oncor queue row except one chart value and the forecast data.
  - Mended (four narrow rules, 4 tests; 151 pass):
    - DTE's "CCGT (CCS capable) developments that could support up to ~2.8 GW of new load" is what generation could serve (two rows dropped).
    - DTE's "submitted energy contracts to the Michigan Public Service Commission (MPSC) to support Google's planned 1 gigawatt (GW) data center" is under agreement.
    - Dominion's "8,500MW ... of requests for detailed engineering ... are underway" (2024) is in study.
    - FirstEnergy's state slides of 8 November 2024: "2024 Data Center Peak load" is in service (four rows); "large load studies ... estimated at" is in study, read across the ">500MW" threshold, which also brings in New Jersey's +2,700 MW (mend 18's miss). This was a Known limit.
  - Not mended (11): SCE's 10-year forecast (six filings), NorthWestern's Colstrip slide (two), an Oncor chart value, Oncor's 122 GW of forecast data (all Known limits), Con Edison's 47 MW bus terminal and Portland's 430 MW of executed contracts set beside requests on a slide.
  - Diff to table30: 2 rows gone, 1 new, 7 with another stage. Table31: 1,015 rows, 776 found again, PASS. Written under the data lock at 11:23:43 to 11:23:48 UTC (sha256 in `runs/c940/table31.sha256`). Sheets built again: Part F 244 checks.
  - Left to read whole: the "asked" pipeline rows (about 135) and the "under agreement" rows with an agreement word (about 320).

## 11:20 UTC

- **C940-38, every "not stated" row read, mend 30 and the table written again** (table30):
  - The 182 "not stated" rows of table29 (`runs/c940/stage_read_not_stated.csv`): 169 right. Every forecast row of Ameren, AEP, Black Hills, CMS, Pinnacle West, PPL and WEC is right.
  - Mended (two narrow rules, 2 tests; 147 pass):
    - AES's "data centers in the U.S. ... expected to grow to up to 90 GW by 2030" is a figure for the whole country, not AES's load (dropped).
    - CenterPoint's slide of 29 September 2025, current and forecast peak load (~21 GW, ~31 GW, ~74 GW), gives no large load (three rows dropped).
  - Not mended, all in Known limits (9): AES's 2 GW and AES Indiana's 390 MW (four rows), FPL's 8 GW named to Dominion SC, Exelon's substations, Tract's 1 GW in Illinois named to BGE from a slide of several companies' events, and Oncor's queue slide (two rows).
  - Diff to table29: 4 rows gone, nothing else. Table30: 1,016 rows, 777 found again, PASS. Written under the data lock at 11:20:23 to 11:20:28 UTC (sha256 in `runs/c940/table30.sha256`).
  - With this, every row of the table except "asked" (396) and "under agreement" (364) has been read whole once. The weak "asked" rows (90) and the "under agreement" rows with no agreement word (45) are read too.

## 11:18 UTC

- **C940-37, the weak "asked" rows read, mend 29 and the table written again** (table29):
  - Every "asked" row whose stage words are potential, opportunities, interest, proposed or prospective (90 of table28; `runs/c940/stage_read_asked_potential_opportunit_interest_propos_prospective.csv`): 73 right. Every DTE, WEC, Idaho Power, PPL, AEP and Oncor queue row is right.
  - Mended (two narrow rules, 2 tests; 145 pass):
    - Exelon's "18 GW Commitments with Customer Protections" (12 February 2026) is under agreement, as chain 900's reader gives the same slide in May.
    - "Current plan includes: Data center load of 600 MW" (Black Hills, two slide decks) is not stated, not an opportunity.
    - Eye read 9 had graded the 600 MW as right; it was not.
  - Not mended, all in Known limits (14): Exelon's storage opportunity (500 MW and 3.5 GW), FirstEnergy's WV increase, NorthWestern's Colstrip slide (six rows), two chart values on Oncor's August 2024 slide and three on Oncor's quarter grid.
  - Diff to table28: 1 row gone (a second 500 MW of the same Black Hills deck, already not stated), 2 with another stage. Table29: 1,020 rows, 781 found again, PASS. Written under the data lock at 11:18:14 to 11:18:19 UTC (sha256 in `runs/c940/table29.sha256`).

## 11:17 UTC

- **C940-36, two more stages read whole, on table28 (no change to the table):**
  - Every "in service" row (19, `runs/c940/stage_read_in_service.csv`): all 19 right.
  - Every "under agreement" row whose stage words name no agreement, contract, signing or execution (45: committed, construction, approved, not yet served; `runs/c940/odd_agree_read.csv`): 43 right.
  - The other two are CenterPoint's 8 GW of data center load to be energized by 2029, which its slide sets beside firmly committed load. The release calls the same 8 GW a load forecast and reads not stated (mend 27). Both rows follow their own words; added to Known limits.

## 11:15 UTC

- **C940-35, every "in study" row read, mend 28 and the table written again** (table28):
  - The 44 "in study" rows of table27, each with its words (`runs/c940/stage_read_in_study.csv`): 38 right. Every Exelon, FirstEnergy, PG&E and Dominion row is right; the six not right are CenterPoint's and Oncor's Batch Zero slides and Portland's wind label.
  - One narrow rule: "studied" in "eligible as base load or studied load" names a class, not a study. CenterPoint's 14 GW (28 July 2026) and 12 GW of Batch Zero demand (27 October 2026) now read as asked, "eligible", like the slide's other Batch Zero figures; a 2 GW of distribution-level demand read as in study is gone (the slide's 2 GW eligible as studied load stays). 2 tests (one a guard that Oncor's 17 GW of studied load stays in study); 143 pass.
  - Not mended, already in Known limits: Oncor's quarter grids (Q3's 10 GW energized and Q2's 44 GW total read as studied) and Portland's wind label.
  - Diff to table27: 1 row gone, 2 with another stage. Table28: 1,021 rows, 782 found again, PASS. Written under the data lock at 11:15:08 to 11:15:13 UTC (sha256 in `runs/c940/table28.sha256`). Sheets built again: Part F 240 checks.

## 11:12 UTC

- **C940-34, mend 27 and the table written again** (table27):
  - Three narrow rules, 3 tests that fail before them; 141 pass:
    - "New & Expanding Load YTD 2022 ~200 MW" is load; the next customer's word "Battery" does not make it a resource (CMS);
    - "4 GW of additional peak demand" is added load, not a peak (PPL, 6 November 2026);
    - a load forecast does not take the stage of the figure before it (CenterPoint's 8 GW to energize by 2029; Oncor's 5.2 GW of medium-load forecast data).
  - Diff to table26: 2 rows new, 2 with another stage, nothing else. Table27: 1,022 rows, 783 found again, PASS. Written under the data lock at 11:12:25 to 11:12:30 UTC (sha256 in `runs/c940/table27.sha256`). Sheets built again: Part F 245 checks.
- **C940-33, the fifth draw** (`runs/c940/eye10/`, seed 94010, on table26, none of the earlier draws):
  - Kept rows: 55 of 60 right. One mended (CenterPoint's forecast). Four of kinds already in Known limits: Oncor's 122 GW forecast submitted, an Oncor queue slide's stages, SCE's 10-year forecast, FirstEnergy's WV increase of contracted plus pipeline.
  - Left-out sentences: 58 of 60 right; both misses mended (CMS's ~200 MW, PPL's 4 GW).

## 11:08 UTC

- **C940-32, mend 26 and the table written again** (table26):
  - Eight narrow rules, 5 tests that fail before them; 138 pass:
    - "opportunities" followed by "with" or "based on" is a heading's word, not the figure's stage (Duke's 7.6 GW and Ameren's 2.8 GW, both under ESAs, read as asked before);
    - "Online" just after a figure, even with a footnote letter on it, is in service (CMS's 450 MW);
    - "Study Load:" labels a size, and a slide entry's own "Agreement Status:" gives its stage (NorthWestern's entries, 23 rows to under agreement);
    - "2030E load growth totals" is a forecast (CenterPoint's 14 GW);
    - Con Edison's projected hourly peak, Evergy's "load in excess of 75 MWs" and PSEG's capacity auction figure are not load.
  - Mend 21's NorthWestern test now meets the entry's own status first; the growth-pair rule reaches no row of table26.
  - Diff to table25: 5 rows gone, 28 with another stage, nothing else. Table26: 1,020 rows, 781 found again, PASS. Written under the data lock at 11:08:26 to 11:08:31 UTC (sha256 in `runs/c940/table26.sha256`). Sheets built again: Part F 242 checks.
- **C940-31, the figure each parent shows per stage:** the latest filing's largest single figure, 78 parent-stage pairs, read by eye (`runs/c940/top_read.csv`): 61 right.
  - Mended (9, C940-32), among them Duke's and Ameren's headline figures.
  - Not mended (8): an option to expand (Black Hills), the merged NextEra and Dominion pipeline named to Dominion, FPL's 8 GW named to Dominion SC, Portland's wind label, Con Edison's customer growth read as a request, SCE's 10-year forecast, and two Oncor slide stages.

## 11:04 UTC

- **C940-30, rows marked another body's, mend 25, and the table written again** (table25):
  - All 22 rows whose `x_whose` says another body's read by eye (`runs/c940/whose_read.csv`): 8 right (the merged NextEra and Dominion pipeline, Dominion VA's agreements, FPL's 8 GW and NextEra's hubs, each flagged), 13 not right, 1 unclear.
  - Most not right are ERCOT's system figures on Sempra's slides: record peaks (85 GW, 85,508 MW), ERCOT's 152 GW forecast, the Permian peak "to quadruple to 26.4 GW".
  - Mended (7 rows), four narrow rules and one slide title ("Update to ERCOT Load Forecast", the one such sentence): 3 tests that fail before them; 133 pass.
  - Not mended: three chart values on Oncor's August 2024 slide; FPL's 8 GW named to Dominion SC, Exelon's 18 GW named to ComEd and Portland's wind label (Known limits).
  - Diff to table24: those 7 rows gone, nothing else. Table25: 1,025 rows, 786 found again, PASS. Written under the data lock at 11:04:52 to 11:04:57 UTC (sha256 in `runs/c940/table25.sha256`).

## 11:02 UTC

- **C940-29, slide rows in study or in service, mend 24, and the table written again** (table24):
  - All 8 such rows read by eye (`runs/c940/slide_stage.out`): 6 right.
  - Mended: CenterPoint's footnote "delivery charge reductions associated with connecting 10 gigawatts" is a sensitivity, not load (2 rows). One test; one earlier test (session 26002) on the same footnote now checks only that its far stage words give no stage. 130 pass.
  - Not mended: Oncor's 10 GW energized, read as in study from a grid of two quarters.
  - Diff to table23: those 2 rows gone. Table24: 1,032 rows, 793 found again, PASS. Written under the data lock at 11:02:44 to 11:02:49 UTC (sha256 in `runs/c940/table24.sha256`).

## 11:00 UTC

- **C940-28, mend 23 and the table written again** (table23):
  - Four narrow rules, 4 tests that fail before them; 129 pass:
    - a figure after "generation additions" in its clause is generation (DTE's 12 GW total, three filings, and the 2.5 GW beside it);
    - "reached agreement" is under agreement (CMS's "Up to 1 GW");
    - a stage word in the figure's own bullet wins over a nearer one across the bullet before (the mirror of mend 17), and "approved and construction started" is under agreement (DTE's 1.4 GW Oracle);
    - "the approved 1.4 GW Oracle agreement" is under agreement, without handing that stage to the "~3 GW" after it.
  - Two first drafts were caught by the diff and narrowed: a look-ahead that never matched, and the same rule handing "approved" to DTE's next figure.
  - Diff to table22: 11 rows gone (6 generation; 5 DTE rows that read Oracle's 1.4 GW as asked, each beside the same figure under agreement in the same document), 3 asked to under agreement. Every DTE filing of 2026 now holds Oracle's 1.4 GW once, under agreement.
  - Table23: 1,034 rows, 795 found again, PASS. Written under the data lock at 11:00:24 to 11:00:29 UTC (sha256 in `runs/c940/table23.sha256`).
- **C940-27, eye read 9, of table22** (seed 9409; nothing drawn before): kept rows 46 of 60 right, dropped sentences 60 of 60 right.
  - The 14 kept rows not right: 6 mended (C940-28); 8 are slides (Oncor's Batch Zero quarters, NorthWestern's Colstrip, Portland's wind label, an Oncor chart value) or a forecast read as a stage (Oncor's 122 GW forecast submitted; CenterPoint's 2030 load growth), and Exelon's storage opportunity.
  - Dropped: five held a load figure; each is a row of the same document.
  - The method draft says how often the reading is right, with this draw.

## 10:56 UTC

- **C940-26, generation taken as load, mend 22, and the table written again** (table22):
  - Every AES and NextEra row of the generic reader read by eye (33, `runs/c940/gen_rows.out`): 7 are generation or a hypothetical.
  - Mended, five narrow rules, 4 tests that fail before them:
    - "backlog, including over 1 GW serving hyperscalers" (NextEra Energy Resources);
    - a figure continuing one "of renewables" (AES's PPAs, twice);
    - "new capacity to our operating portfolio" and "completed the construction of" (AES);
    - "Assumes 5,000 MW project" (the NextEra and Dominion merger slides, both copies).
  - A first draft took "of solar", "of wind" and "of storage" too. It changed the reasons two mend-14 tests pin, and dropped Portland's slide label "1 GW" (a wind output, already a row). The rule was narrowed to "renewables"; that row stays (Known limits). 125 tests pass.
  - Diff to table21: those 7 rows gone, nothing else. Table22: 1,045 rows, 806 found again, PASS. Written under the data lock at 10:56:23 to 10:56:28 UTC (sha256 in `runs/c940/table22.sha256`). Part F: 250 checks, tracker 76.

## 10:53 UTC

- **C940-25, a scan of the "not stated" rows, mend 21, and the table written again** (table21):
  - `runs/c940/notstated_scan.py`: of the generic reader's 197 "not stated" rows, 23 have a stage word within 100 characters. Read by eye: 11 right, 12 not right.
  - Mended (7 rows), three narrow rules, 3 tests that fail before them:
    - "customer agreements" are under agreement (AEP's 24 GW of 30 July 2025, twice: before, its largest figure of that date had no stage);
    - a contract the filing names, (the "Microsoft Contract"), is under agreement (NiSource's 788 MW);
    - "50 MW expected to grow to 250 MW" takes the stage of its pair (NorthWestern's letter of intent, four slides; basis "the figure after it").
  - One earlier test (session 26010) pinned NiSource's 788 MW as not stated, a limit it recorded; it now expects under agreement. 121 tests pass.
  - Not mended (5): generation taken as load (AES's projects built and renewable PPAs with data centers, NextEra Energy Resources' renewables serving hyperscalers, AES's 2022 "2 GW", already a known limit) and what Exelon's substations accommodate.
  - Diff to table20: 9 rows changed stage, none gone. The two others are Black Hills's 2022 crypto-mining contract: 45 MW under a customer agreement (right), and its option to expand to 75 MW, now under agreement too (Known limits).
  - Table21: 1,052 rows, 813 found again, PASS. Written under the data lock at 10:53:41 to 10:53:46 UTC (sha256 in `runs/c940/table21.sha256`). Part F: 252 checks.

## 10:50 UTC

- **C940-24, a read of every row whose stage came from the figure before it, mend 20, and the table written again** (table20):
  - All 107 such rows of table19 read by eye (`runs/c940/inherit_fig.csv`): 95 right, 12 not right.
  - Mended (2 of the 12, and one more of the same kind): "requests over 100MW" and "(<75MW)" are thresholds. 2 tests that fail before it; 118 pass.
  - Not mended (10), mostly slides whose numbers run together:
    - Oncor's Batch Zero slide (studied and energized load read as asked);
    - NorthWestern's Colstrip slide (generation shares and Montana's average load);
    - ERCOT's Permian forecast;
    - Oncor's medium load forecast;
    - FirstEnergy's West Virginia demand (contracted and pipeline together) read as under agreement.
  - Diff to table19: 3 rows gone (the thresholds), nothing else. Table20: 1,052 rows, 813 found again, PASS. Written under the data lock at 10:50:42 to 10:50:47 UTC (sha256 in `runs/c940/table20.sha256`). Sheets built again.

## 10:48 UTC

- **C940-23, a read of every row whose stage came from the sentence before, mend 19, and the table written again** (table19):
  - All 52 such rows of table18 read by eye (`runs/c940/inherit_read.csv`): 33 right, 19 not right.
  - Mended (13 of the 19), four narrow rules, 4 tests that fail before them:
    - "an electric service agreement request" that was approved is no request (MDU's Applied Digital rows: asked to under agreement);
    - a "peak demand record" is a peak (Sempra's 85 GW and 85,508 MW);
    - "transmission upgrades ... to enable" and "transmission projects ... expected to support" a figure: what transmission can carry (Oncor's 4 and 14 GW);
    - "temporary emergency" units are generation (CenterPoint's 27 and 32 MW, four rows).
  - One earlier test (session 26002, MDU's 225 MW) pinned the word "approved"; its stage holds and now accepts either word. 116 tests pass.
  - Not mended (6): FirstEnergy's load studies and data-center peak read as asked (3 rows of slides); NorthWestern's Montana average load and generation shares (2); a footnote's hypothetical 10 GW (CenterPoint).
  - Diff to table18: 8 rows gone, 8 MDU rows asked to under agreement, nothing else. Table19: 1,055 rows, 816 found again, PASS. Written under the data lock at 10:48:25 to 10:48:30 UTC (sha256 in `runs/c940/table19.sha256`). Sheets built again: Part F has 254 checks.

## 10:44 UTC

- **C940-22, a scan of the left-out figures, mend 18, and the table written again** (table18):
  - `runs/c940/noloadword_scan.py` lists every figure left out for having no load word, where data-center or large-load words stand within 100 characters and the same document keeps no row of that figure. It found 9; read by eye, 6 were load.
  - Mended: PPL's Kentucky "economic development pipeline ... grew to 13.7 GW" and "14.7 GW" are load pipelines (asked). One test; 112 pass. Diff to table17: those 2 rows added, nothing else.
  - Not mended:
    - FirstEnergy's "large load studies >500MW ... estimated at +2,700MW": the reader's words before 2,700 MW begin after 500 MW (mended at 11:23, C940-39);
    - three figures of NextEra's and Dominion's "Large Load Pipeline" slide (60, 51 and 21 GW), whose labels run together.
  - Table18: 1,063 rows, 824 found again, PASS. Written under the data lock at 10:44:49 to 10:44:54 UTC (sha256 in `runs/c940/table18.sha256`). The sheets were built again on table18.

## 10:42 UTC

- **C940-21, Part E, the last two states with figures:** after these, every state in the table has an entry in the sites sheet.
  - Virginia is paused (`paused_sources.csv`) and not requested.
  - South Carolina's document system disallows all agents. Its one figure in the table (8 GW) is FPL's, which the reader named to Dominion Energy South Carolina (eye7 K8; not mended).

## 10:41 UTC

- **C940-20, mend 17 and the table written again** (table17):
  - Two narrow mends, each with a test that fails before it (2 tests; 111 pass):
    - a figure's own bullet names its stage before the next bullet's words (FirstEnergy's "Contracted data center demand nearly doubled at ~8 GW" is under agreement; the next bullet's 19 GW pipeline stays asked);
    - an option to halve a contract's capacity is not load (NiSource's 1,200 MW).
  - Diff to table16: those two rows only. 1,061 rows, 822 found again, PASS. Written under the data lock at 10:40:59 to 10:41:04 UTC (sha256 in `runs/c940/table17.sha256`). The sheets were built again on table17: Part F has 256 checks.
- **C940-19, eye read 8, of table16** (seed 9408; nothing drawn before): kept rows 50 of 60 right, dropped sentences 59 of 60 right.
  - Of the 10 kept rows not right: six have a wrong stage, mostly from a word of another part of a slide or sentence; three are not load (Colstrip ownership, storage additions, upgrades enabling 4 GW); one is an option's figure.
  - The dropped one: FPL's 12 GW in advanced discussions. The same document gives only its 21 GW of interest.
  - Mended: two (C940-20). The rest are slides whose text runs together, or a stage word that a narrow rule cannot tell apart.

## 10:38 UTC

- **C940-18, mend 16 and the table written again** (table16):
  - AEP's "commitments from customers for more than 15 gigawatts of incremental load" took "came online" from the sentence before (eye7 K30). "Commitments from customers" is now its own stage: under agreement.
  - One test, which fails before the mend; 109 pass.
  - Diff to table15: that one row changed, nothing else. 823 found again, PASS. Written under the data lock at 10:38:16 to 10:38:21 UTC (sha256 in `runs/c940/table16.sha256`).
  - The sheets were built again on table16. Part F lost the false "in service 15,000 MW" for AEP: 258 checks.

## 10:37 UTC

- **C940-17, Part E, six more states** (Colorado, Louisiana, North Dakota, Montana, South Dakota, Minnesota; robots files first):
  - Colorado: the commission's site disallows all agents; its e-filing host allows. From the one testimony the ERW holds: 944 MW of large load modeled in the Large Load Tariff study, held already. Its 2,000, 1,056 and 352 MW are hypothetical study loads, left out.
  - Louisiana: of the two Entergy Louisiana filings held, one has no readable text and the other redacts its load figure. No figure.
  - Minnesota disallows its documents. Montana's certificate fails. North Dakota and South Dakota allow, but no document is held, and they were not pressed.
  - 93 commission figures: TX 33, GA 16, MO 16, IN 15, PA 6, NY 5, CA 1, CO 1. Beside the SEC table of then (table15), 4 were the same figure, 24 another figure, and 65 had no SEC figure of that stage; on table60, 4, 18 and 71 (C940-85).
  - Decision: Part E's request guard in `runs/c940/parte/probe.py` was raised from 60 to 90, for robots files. 63 requests in all.

## 10:33 UTC

- **C940-16, mend 15 and the table written again** (table15):
  - Three narrow mends, each with a test that fails before it (3 tests; 108 of chain 925's and 940's pass):
    - "progress toward definitive agreements" is no agreement yet (Black Hills; also DTE's "moving toward definitive agreements" after a non-binding term sheet);
    - "capacity requests over one MW" is a threshold (Portland);
    - "new agreements, including" a figure is a power sale, not load (AES).
  - Diff to table14: 4 rows gone and 4 with another stage. Nothing that was right changed. Rows: 1,062. 823 found again, 0 failed. Validator PASS.
  - Written under the data lock at 10:32:33 to 10:32:38 UTC. The sha256 is in `runs/c940/table15.sha256`. The coverage sheet and the Part D, E and F sheets were built again on table15.

## 10:30 UTC

- **C940-15, eye read 7, of the table as written** (table14; seed 9407; no row or sentence drawn before):
  - Kept rows: 49 of 60 right. The 11 not right:
    - five have a wrong stage: three taken from the sentence before, one oil-and-gas queue row left not stated, and one "progress toward definitive agreements" read as an agreement;
    - four are not the company's load: AES's generation agreements, FPL's 8 GW named to Dominion South Carolina, a national projection named AES's, and Portland's one-MW threshold;
    - two come from slides whose text runs together: ERCOT's Permian forecast read as requests, and Exelon's 18 GW named to ComEd.
  - Dropped sentences: 60 of 60 right. Five held a load figure that the same document already gives as a row.
  - Three of the 11 are mended narrowly (C940-16). The other eight are left as they are: the stage from the sentence before is right in most rows, and the slides cannot be read better without their layout. The method note says how often the reading is right.

## 10:28 UTC

- **C940-14, Part E, four more states** (Iowa, Wyoming, Indiana, Oregon):
  - Iowa is not read: its filing system disallows every agent.
  - Wyoming's documents open through a public-user session page, and are not pressed.
  - Oregon (terms public, robots allow) gave no figure: its docket page takes an internal id, and one request found nothing.
  - Indiana, from documents the ERW already holds: one figure read by eye (I&M's Transmission Letters of Agreement, about 3,700 MW, in the IURC order of 19 February 2025), beside the 14 Indiana rows held. NIPSCO's 2,400 MW under agreement is the same figure as the SEC table's.
  - 92 commission figures then: TX 33, GA 16, MO 16, IN 15, PA 6, NY 5, CA 1. Beside the SEC table of then, 4 were the same figure, 24 another figure, and 64 had no SEC figure of that stage. The count on table60 is in C940-85.

## 10:25 UTC

- **C940-13, Part E, the next states** (by MW after Georgia: Missouri, West Virginia, Arizona, Wisconsin, Maryland). Robots files and terms were read first.
  - Not read: West Virginia, Wisconsin's filings host and Maryland's case-file host name ClaudeBot and anthropic-ai.
  - Missouri: its robots file allows, and its terms are a privacy policy with no reuse rule. From the Ameren Missouri and Evergy testimonies the ERW already holds, 8 figures were read by eye, beside the 8 it held.
  - Three Missouri figures are the same as the SEC table's: Ameren Missouri's 2,300, 2,800 and 3,400 MW under agreement.
  - Arizona: the two documents held give no load figure. Its docket search is a script application.
  - Then 77 commission figures (TX 33, GA 16, MO 16, PA 6, NY 5, CA 1); see C940-14 for the count now.

## 10:20 UTC

- **C940-12, landing row:** one row for chain 900 in the landing file, on this branch: C925-2 is done, and the docs (this page, `docs/state/c940/`, the method draft, the after-freeze rows) may land after the freeze. No code lands.
- **C940-11, the table written:** `warehouse/output/analysis_internal/large_load_utility_filings.csv` on the data machine, by `runs/c940/write_internal.sh` under `lock.py run` (10:16:50 to 10:16:55 UTC). The steps were build, found again, validate, then one copy. The sha256 is in `runs/c940/table14.sha256`. Written again at 10:32 UTC as table15 (C940-16). Nothing else under `warehouse/` was written. The main checkout's git status is unchanged.
- **C940-10, mend 14:** from reading every 2022 and 2023 row by eye. Five things were taken for load and are not:
  - generation bought for a data center (PNM's solar for Meta);
  - storage, and demand-side resources (CMS);
  - a facility's commercial operation;
  - size rules: Idaho Power's 20 MW special-contract rule, and APS's "projects (over 25 MW)".
  
  48 rows went, all of them wrong. PNM (TXNM) now names none: its figures are all generation. 3 tests.
- **C940-9, table13:** 1,066 rows; 33 parents with rows, 18 none named, 1 not read; validator PASS.
- **C940-8, Part D, back in time:** 1,066 filings of 2022 and 2023 (51 parents) fetched: 1,877 requests in 869 s, none refused.
  - The first figure the reader takes as load is from 2022 for 6 parents, 2023 for 2, 2024 for 8, 2025 for 13 and 2026 for 4 (`docs/state/c940/part_d_first.csv`).
  - The 2022 ones are small or of another kind: APS's forecast of 640 MW of data-center capacity needs by 2035, Otter Tail's 100 MW new customer, ALLETE's 10 MW customer, Idaho Power's 2,000 MW of crypto-mining interest and AES's 2 GW (generation; see Known limits). Black Hills's 75 MW crypto-mining option is from August 2022.
  - The "first named" column uses the filter's wide words (large customers, new load), so it says little: 44 parents show it in 2022.
  - Quarter by quarter (`part_d_by_quarter.csv`), by the quarter filed, each stage's largest single figure, never added. For example, Southern's Large Load Contracts: 8,000 MW (2025 Q4), 9,000, 11,000, 16,000, 20,000 (2026 Q4). The largest figure of a stage can change measure from quarter to quarter (Sempra's asked figure is sometimes Oncor's whole queue, sometimes its data-center part), so each line is read with its measure words.
- **C940-7, eye read 6** (fresh draw, seed 9406): kept rows 50 of 60 right (56 are load), dropped sentences 56 of 59 right (one, fetched after the build, not judged).
  - Mend 13 came from it: "load commitments" is under agreement; "contracted peak demand" is load; "a pipeline exceeding 1 GW" is a pipeline; equipment, an acquisition of capacity and a PPA backlog are not load; a date past a slide's bullet is the next bullet's. 8 tests.
- **C940-6, Part G:** five rows in `docs/state/after_freeze.md` (AF-C940-1 to 5), no site file.
  - The grid view would show each utility's latest filing's largest single figure per stage, with its link, under the grid its EIA-861 balancing authority maps to.
  - Rows outside ERCOT, CAISO, PJM, MISO, NYISO, ISO-NE and SPP are not shown, and the view says how many.
  - Check keys, and the method link.
- **C940-5, ids:** where a PG&E deck repeats a figure in its two quarter columns, the two rows had one id. The validator blocked 8 rows; the id now holds the column.
- **C940-4, Part F, the check sheet** (`docs/state/c940/part_f_check_sheet.csv`, 242 checks on table60 for 116 figures, facts and links only):
  - Oncor's 293 GW of data-center requests (5 November 2026) agrees with the ERW's Oncor queue table: the same release.
  - Oncor's 10,000 MW in service disagrees with ERCOT's 9,456 MW approved to energize for all of ERCOT (16 October 2026). They count different things: Oncor counts load connected on its wires, ERCOT counts load approved through its large-load process.
  - EIA-861: of the 35 figures set beside a single company's 2025 retail sales, 15 exceed those sales run every hour of the year and 20 do not; 81 are not set beside (table60).
  - The datacenter tracker holds facilities in the state for 71 figures, and none for 3; 42 figures have no state to set it beside (table60).

## 10:02 UTC

- **C940-3, Part E, the commissions:**
  - Read first: robots and terms of 11 commissions (`docs/state/c940/part_e_sites.csv`). Five are not read (point 4).
  - In their places, by MW: New York, California, New Jersey and Georgia.
  - 61 commission figures then: TX 33, GA 16, PA 6, NY 5, CA 1 (`part_e_commission_facts.csv`). Beside the SEC table, 15 were another figure for the same company and stage, and 46 had no SEC figure of that stage. The count on table60 is in C940-85.
- **C940-2, Part B, the holes:**
  - The SEC's bulk file lists 563 filings from 2024 that chain 925's list did not hold: 555 Item 8.01 8-Ks and 8 amendments, mostly debt.
  - Central Hudson files nothing from 2024, so Fortis's 40-Fs and 6-Ks were read for it; a figure counts only where Central Hudson is named, and none is. Central Hudson is "none named".
  - 589 filings fetched (1,335 requests, none refused); they gave few rows.
  - No quarter listed for a parent is left unread.
  - Each parent with no rows has a note on the coverage sheet (`docs/state/c940/coverage_large_load_utility_filings.csv`).

## 09:39 UTC

- **C940-1, Part A, the reader:** 12 rounds of mends before table11, each with a test (105 tests passed then; 235 now, with mends 15 to 84; mends 47, 54, 61 to 63, 68 and 75 were not kept).
  - Eye reads of 60 kept rows and 60 dropped sentences, each a fresh draw. Kept rows right: 39, 36, 36, 27, 46, then 50 (read 6). Dropped sentences right: 54, 59, 56, 60, 59, then 56 of 59. Reads 7, 8 and 9 are in C940-15, C940-19 and C940-27.
  - Your Piketon ruling: AEP's 10,400 MW and 800 MW are asked (the campus is proposed); the 3.2 GW is transmission capacity, not load.
  - The two defaults stand: no SEC contact string on a code machine; Exelon's "high probability load" is not stated (6 rows).

## Known limits


- PG&E's deck of 24 April 2025 (its pipeline as of March 2025: "Total 8,700", "Final Engineering: Load Ramp As of March 2025 1.4 GW") is not in chain 900's table of PG&E's slides, and the extract kept only its sentences naming data centers. The same March 2025 figures are rows from the deck of 31 July 2025, whose earlier column prints them (its stages, 7,250, 1,400 and 50 MW; the total, 8,700, is not a row; C940-319), so they are dated 31 July 2025, a quarter late, and PG&E has no row of 2025Q2 in Part D (C940-222).
- A parent's report of a sister company that files its own reports is not taken (Fortis's 40-F and 6-Ks are read for Central Hudson only), so a figure only the parent gives is missing: Fortis's 6-K of 1 August 2025, "Further negotiations are ongoing for additional capacity to support a full build at the initial site for a total of 600 MW" (TEP's data-center customer; TEP's own filings give the ~300 MW agreement only), and ITC's "up to 1,600 MW of new data center load at the Big Cedar Industrial Center" (ITC is not among the parents read) (C940-194). The 23 figures left out on this ground are listed in C940-215.
- A data-center company's name is not a data-center word: WEC's "*Includes Microsoft/SE WI 3,200 MW, Oracle 1,300 MW" (6 November and 4 December 2026) and Evergy's "letter of intent signed with Digital Realty for a 1.4 gigawatt expansion" (5 November 2026) read as large load with data centers not named (5 rows, C940-170).
- A large customer's load named only by the customer, with none of the extract's key words in its sentence or the two before, is not in the extract: ALLETE's 10-K for 2021, "between 45 MW and 50 MW of load under a 10-year power supply contract with PolyMet" (C940-167, which found no other in the saved text by its load and agreement words).
- Data-center words of the next item on a slide can give a figure its kind when they lie within 40 characters of the figure's own "large load" words: FirstEnergy's "~95GWs in large load studies Cumulative Data Center Demand" (30 July 2025) reads data centers; CenterPoint's "7.5GWs 50% load growth Now expected TWO years faster than initial forecast Data center load" (19 February 2026), with no "large load" words, does too (C940-163).
- Two items of one chart or slide with the same value can be one row: the repeat rule joins a figure a document gives twice, and a chart that sets its labels apart from its values cannot say the two are different (Oncor's crypto and utility 3 GW of 3 March 2025; CMS's two "100 MW signed YTD"; C940-151). Oncor's "Active Requests Load" table, whose rows carry their labels, is read row by row.

- A slide that runs its items together can give a figure the state of the item before it: Black Hills's 600 MW of data center demand (4 February 2026) takes CO from "Battery storage for Colorado emission reduction requirements (50 MW in 2027)" (C940-144). Since mend 103 (C940-155, table103) that copy, with no stage, is a repeat of the asked copy and no longer a row; the reading that gave it CO stands.

- Slides whose text runs together can give a figure another bullet's stage (eye read 6: Oncor's 15 GW chart; Sempra's 26 GW by 2040 no longer, since mend 129 takes no words two bullets on, C940-277), or another column's date and kind (eye read 14 K6: Oncor's "Facilities in queue range in ... size from 300 MW to 2.6 GW" dated "in 2023" from Tyler's growth; CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion Global EV Battery Manufacturer" (27 October 2022), whose 200 MW reads not data centers from Gotion's label after it, C940-326; Sempra's deck of 6 August 2024: "Includes 24 GW demand in the Permian Basin", under ERCOT's forecast of peak load, reads data centers from "Hyperscalers" before it, a row marked another body's). The row keeps its address. CenterPoint's chart of 23 April 2026 (its second exhibit) runs "~2.5GWs Under construction ~3.5GWs Under construction ~5GWs Energized by 2029 ~4.5GWs Energized by 2029 ~4.2GWs Energized in 2029+ 4Q 2025 1Q 2026 Firmly Committed Large Industrial Load": the last segment, 4.2 GW, is a row (under agreement) because the next chart's title follows it, and its four sibling segments are left out with no load word beside them (C940-219). PSE&G's slides of 5 August 2025 put another column's words between "large load inquires for new service connections rose to more than" and "9,400 megawatts", so the slides' copy is dropped; the release of that day gives it as a row (C940-291).
- A chart's values with no label in the text are read by the words nearest them, which may not be theirs: Oncor's "15 GW 25 GW interconnection and premise count" (Sempra's deck of 6 August 2024) reads 15 GW asked, and CMS's "Switch Data Center Ford Blue Oval (In Plan) 900 MW" (30 October 2025) reads 900 MW asked without saying whose it is. The rest of CMS's two charts is settled so (C940-360): its economic development pipeline ("Advanced Final Stages 4 - 5 GW 1½ - 2 GW Qualified Data Centers", 28 April 2026), whose 5 GW and 2 GW are rows in the decks of 30 October 2025, 28 April and 28 July 2026 (6 rows), and its new-load chart ("Corning Inc. ~660 MW b ~100 MW b signed in 2025 450 MW Online b", 28 April 2026), whose 450 MW, 660 MW and 100 MW are rows in the decks of 30 October 2025, 28 April and 27 October 2026 (6 rows besides the 900 MW). No other deck repeats either chart in words (eye read 22 K25 and K44, not sure).
- ConEd's list of commercial customers' growth (5 November 2026: Etihad Park and Metropolitan Park 6 to 50 MW, JFK Airport 73 to 166 MW, Port Authority Bus Terminal 5 to 47 MW): only the 47 MW is a row, kept by the word "growth" in the next bullet; the 50 MW and 166 MW are left out for no load word. Since mend 112 (C940-175) the 47 MW reads not data centers, by "Electrification" in the text before it.
- A figure's kind can come from the next bullet: FirstEnergy's "22 large load studies >500MW in 2024 estimated at +17,500MW • Projected data center growth through 2033" (8 November 2024) reads data centers, and so does its Ohio line of 30,000 MW (eye read 37 K17; mend 75 not kept).
- A footnote that splits a slide's pipeline by company, with no load word beside the figures, is not taken: NextEra's copy of 18 May 2026 gives "48.5 GW at Dominion Energy, 21 GW at Florida Power & Light and >60 GW at NextEra Energy Resources" for the combined 132 GW (eye read 32 D31). In Dominion's copy the slide's 132 GW (the total) and 21 GW (FPL's) were rows named to Dominion as its own; since mend 116 (C940-205) both read another body's, and Dominion VA's 51 GW stays its own.
- NextEra's copy of the merger deck names its "130+ GW data center opportunity" to Florida Power & Light, from the footnote's first company. The row is marked another body's (the combined companies'), so it is outside every count of NextEra's own figures; a row of the same figure is named to NextEra.
- A chart whose labels follow its values is read by position only where the run of values and the run of labels are the same length and the labels are Oncor's two classes (mend 74). Any other such chart gives each value the stage of the words nearest it. Where no load word is nearest, its values give no row: NextEra's copy of the merger slide (18 May 2026), "60 GW 51 GW 21 GW 132 GW NextEra Energy Resources Dominion VA FPL Large Load Pipeline", gives none, while Dominion's copy of the same slide, its values set among the template's text, gives the 51 GW, 21 GW and 132 GW (eye read 120, C940-337).
- In Sempra's deck of 26 February 2026, Oncor's queue table's "Other 26 5 GW" cell is left out as a peak, from a note after it ("represents ~60% increase in Oncor's current peak demand of 31 GW"); the table's other cells are rows (C940-92). Mended by mend 97 (C940-150): since table97 the 5 GW is a row (asked, TX, not data centers), and every cell of the table is a row.
- A slide figure can take its state from the next bullet: FirstEnergy's "Contracted data center demand of 6.4 GW" (28 July 2026), the whole footprint's, reads WV from "Substantial Generation opportunities ... in West Virginia" (eye read 24 K46). Mended for decks set out with ■ bullets by mend 101 (C940-153): the 6.4 GW has had no state since table101. The limit stays for slides without them.
- A slide figure whose next bullet names generation can be dropped as not load: FirstEnergy's "WV Pipeline demand increased ~6x to ~6 GW" before "Expect order for WV Maidsville CCGT facility" (27 October 2026; eye read 21 N2). Three mends moved other rows and were not kept. Mended by mend 131 (C940-285): since table131 the 6 GW is a row, asked, and since mend 132 (C940-298) its state is WV.
- Chain 900's Exelon reader names its "phase 1 load ... in a cluster study" to ComEd in every deck. The deck of 1 May 2025 (12 GW) does not say whose study it is; that of 31 July 2025 (11 GW) says "at ComEd" (eye read 19 P6).
- A slide that sets two quarters side by side gives the earlier quarter's figure the filing's date: CenterPoint's 7.5 GW firmly committed (4Q 2025) beside 12.2 GW (1Q 2026), 23 April 2026; the text order cannot say which value is which quarter (eye read 22 K26).
- A figure with no stage of its own can take one from the sentence before, and its row says so. Black Hills's "600 MW by 2030" in its plan reads as asked, from "pipeline" the sentence before.
- Each company names its own measure; a class is a reading of words, not a common definition.
- A data-center company named without the words "data center" leaves the kind at "data centers not named": Evergy's 1.4 GW with Digital Realty (5 November 2026), WEC's Microsoft 500 MW (2026 decks) and the 2.6 GW it brings the I-94 corridor's forecast to in the same sentence (3 decks, C940-323), and its "Microsoft/SE WI 3,200 MW, Oracle 1,300 MW" (6 November and 4 December 2026), 11 rows (C940-288, C940-323).
- ERCOT's Batch Zero classes are read by the words nearest each figure, so like figures can land in different stages: Oncor's "17 GW of studied load" (6 August 2026, text) reads in study, CenterPoint's "Eligible as Studied Load(3) ~4 GWs" (28 July 2026, slide) reads asked, and Oncor's and CenterPoint's "base load" figures read asked (CenterPoint's "Eligible as Base Load(2) ~10GWs" of 28 July 2026 since C940-423). Oncor's slide of 5 November 2026 read its 17 GW and 21 GW of studied load asked, from the slide's "opportunities", until mend 104 (C940-156): the 21 GW now reads in study by its chart label and the earlier quarter's 17 GW is left out.
- A figure whose company comes from the sentences before can take one of two companies named there together: PPL's "2.3 GW of this load" under signed reimbursement agreements (6 November 2026), LG&E's and KU's, was named to KU. Mended by mend 123 (C940-245): since table123 the 2.3 GW is PPL Corp's, KY and LGEE from the companies named together (C940-318).
- A slide's state named anywhere on the slide can be a figure's state: Black Hills's "600 MW of data center demand" (Wyoming's) read Colorado, from a storage bullet (that copy is no longer a row since mend 103, C940-155); NextEra's "15 GW of large load hubs" takes a state from elsewhere on its slide (FirstEnergy's "11+ GWs beyond 2029" did too, until mend 105 bounded a state to the figure's own ■ section and ➢ sub-bullet in FirstEnergy's decks, C940-159). Counting a state only inside the figure's own bullet changed 101 rows and took Montana from NorthWestern's own customers, so it was not kept. A state inside a company's name counts too (the merger slides' VA, from "Dominion Energy Virginia"); leaving such names out (mend 54) moved the 8 GW to North Carolina alone and the 15 GW to the parent's Florida, so it was not kept either; tried again in C940-159 with the same result. FPL's 8 GW of the merger deck has no state for this reason (C940-159), and Dominion's 130+ GW reads VA (C940-153). Black Hills's 3 GW pipeline takes WY from a project's name ("Ready Wyoming transmission expansion project", 5 November 2025) and, on 4 February 2026, from the tariff its 600 MW is served under (the release's "through our innovative tariff in Wyoming", the slides' footnote "Large Power Contract Service (LPCS) tariff in Wyoming"); neither says the pipeline is in Wyoming (C940-188, C940-454). Its release of 5 August 2026 does ("our large-load demand pipeline of more than 3 GW in Wyoming"), and that row is right.
- A place named only by its city, or a slide naming no state or two, gives a figure no state: WEC Energy Group's own copies of Vantage's Port Washington campus (19 rows on table135; Wisconsin Electric's copies take WI as the filer) and of its decks' "I-94 Milwaukee to Chicago corridor" forecast (6 rows on table135, C940-224; 9 until mend 125, since which the decks of February to April 2026 give the 2.6 GW from their "Demand Update" slide, WI, and the copy with no state is its repeat, C940-274; C940-319) and of Cloverleaf Infrastructure's 1,000 MW campus (the "Milwaukee Cloverleaf site" or Port Washington; 4 rows, decks of February to May 2025, C940-299); CenterPoint's figures of Houston, whose words or the text read before them name only Houston, or whose chart of Houston's load names no place: its decks and releases of 29 September 2025 to 23 April 2026 (12 rows, C940-229, C940-315); NorthWestern's slides of announced customers, 14 rows with no state named and 10 whose slide names Montana and South Dakota before the list ("several named: MT;SD"), and its 10-Q of 5 November 2026, whose sentence on its remaining development agreements names no state (2 rows; C940-234). The state is left empty, never guessed.
- A sentence whose company is named only before it, where the extract kept nothing before it, takes the parent and no state: PPL's release of 28 February 2025, "given the anticipated economic load growth increases by 2,000 megawatts between now and 2032, the companies plan to install 400 megawatts of battery energy storage at the Cane Run Generating Station" (1 row, not stated, PPL Corp; eye read 86 K56). The saved text names "LG&E and KU" in the paragraph before (C940-274). No other row's sentence says "the companies" with no state.
- The extract keeps a sentence only if it or one of the two before it in the same paragraph holds a key word; a paragraph ends at a line's end (C940-274). So it leaves out:
  - a figure whose load word comes only after it: PPL's "potential generation need of up to 8,000 megawatts" of businesses in discussions with LG&E and KU (28 February 2025), and NorthWestern's 10-Q copy of Quantica's "Phase 1 need of 5 megawatts in 2026 with growth up to 500 megawatts" (31 July 2025; the release of the same day is a row);
  - a figure a page break cuts from its sentence's start: NiSource's 10-K of 11 February 2026, "2,400 MW by the end of 2032" (the 10-Q of 29 October 2025 is a row).
  - a figure whose sentence runs on to a line beginning in lower case, whose first part is on the line before: Cleco's 10-Q of 7 August 2026, the 430 MW (the next quarter's 10-Q is a row), and National Grid's 20-F of 29 May 2025, "Demand for data centre connections now totals 13.5 MW" (Britain); and Sempra's copy of Oncor's 137 GW (25 February 2025) reads as Sempra's with no state, Oncor's copy of the same day being a row (C940-276).
- Two labels of one chart with the same figure give one row: Oncor's deck of 5 November 2026 has "Utility + Government 4 GW" and "Other ... 4 GW" among non-data-center requests, and only the first is a row (C940-282).
- Between two figures, the words up to the last comma, "and", "including" or "with" go to the earlier one: FirstEnergy's "Pipeline demand at 19 GW; in active contract negotiations with ~4 GW" (27 October 2026) gives the 19 GW the ~4 GW's "negotiations"; both read asked (C940-280).
- A range's upper figure in a bullet can take a neighbouring bullet's stage words: DTE's decks of 2026 give "Multiple other opportunities with hyperscalers and other customers for an additional 3-4 GW of new load"; the 4 GW reads asked, as its own "opportunities" would give, but its words are "discussions" from the bullet before (5 rows, the decks of 2026; C940-277). Its own word is set aside by the rule for "growth opportunities with a total of 7.6 GW ... secured under Electric Service Agreements" (opportunities followed by "with"), and the "and" after "hyperscalers" cuts the rest of its bullet from it (C940-279).
- A sub-bullet whose lead-in the extract did not keep has no stage: AES's 10-Q of 1 August 2024 gives "the Company signed 2.2 GW of agreements, including: ◦ 1.2 GW of new data center load at U.S. utilities", and the lead-in, with none of the extract's key words, is not in it, so the row reads not stated. The 8-K of the same day gives "Signed agreements to support 1.2 GW" (under agreement), a row. In Part F the 10-Q's row is AES Corp's latest not-stated figure. Since mend 117 a sub-bullet whose lead-in was kept takes that lead-in as the text before it.
- An option to expand takes the stage of the agreement that holds it: Black Hills's 2022 option to expand to 75 MW reads as under agreement. Since mend 114 it also takes the kind of the 45 MW it continues (crypto mining, not data centers), so it is no longer Black Hills's first data-center figure in Part D (C940-191).
- AES Indiana's "generation resources ... sufficient to provide 390 MW of new load" is kept as load not stated (three filings): what the generation would serve.
- NextEra's "signed definitive agreements for three federal hub projects ... totaling approximately 16.5 GW" (21 October 2026) is kept under agreement; the sentence does not say whether the 16.5 GW is load or generation.
- CenterPoint's 8 GW of data center load to be energized by 2029 (23 April 2026) read under agreement where a slide sets it beside firmly committed load, and not stated where the release calls it a load forecast or says "expecting" (mend 52). Since mend 106 (C940-161) the slide's copy, "expected to be energized", is not stated too: on table113 all three rows of the 8 GW (23 April and 27 October 2026) are not stated. The limit stays for a figure whose expectation is written in other words.
- A chart of cumulative energization by year gives its values no year and reads each by the words nearest it: CenterPoint's chart of 28 July 2026 ("Batch Zero eligible submissions ... ~3 GWs ~9 GWs ~11GWs ~13GWs") keeps 13 GW as asked and leaves out 3 GW, 9 GW and 11 GW (no load word beside them; on table137 the slide's 3 GW row is its "Incremental Demand(4) ~3 GWs", C940-337); its chart of 27 October 2026 ("Expected Batch Zero large load demand(1) ~3 GWs ~8 GWs ~11GWs ~12GWs") keeps 3, 8 and 11 GW as not stated (eye reads 46 K7 and 49 K31, C940-173).
- A figure right after a legend of two stage labels is not stated, as the words cannot say which label is whose, though a chart's bars may: FirstEnergy's "Pipeline Contracted 5,650 14,365 MW" (30 July 2025), the pipeline by the deck's bars (C940-72).
