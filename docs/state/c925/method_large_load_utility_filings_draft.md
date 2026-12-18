# large_load_utility_filings: method (a draft for after the freeze)

Energy Research Warehouse (ERW). Drafted by chain 925 (sessions 24100 on, 15 December 2026) for
`docs/methods/large_load_utility_filings.md`, which is written after 20 December (row AF-C925 of
`docs/state/after_freeze.md`). Until then the table is internal: outside coverage, the live set and every release, read
by no page.

## What it is

No public table says how much data-center load is asking each utility for power, how much is signed, and when. Utility
holding companies state it, in their own words, in what they file with the SEC: their quarterly and annual reports
(Forms 10-Q and 10-K) and the earnings releases and slides they file as exhibits of a Form 8-K (Items 2.02 and
7.01).
`large_load_utility_filings` holds those statements, one row a figure, with the address of the filing it is printed in.

## Which utilities

Every investor-owned electric utility parent that files with the SEC, from EIA-861 (data year 2025, as the warehouse
holds it: `eia861_utility_sales`), largest retail sales first: 52 parents of 119 of EIA-861's 144 investor-owned
operating companies (`docs/state/c925/utility_list.csv`). The parent of each operating company is written by hand in
`runs/c925/parents.csv`; each parent's SEC number (CIK) is checked by code against the name the SEC's submissions list
gives (one written from memory named another company and was removed). The other 25 operating companies have no
SEC-filing parent known to the ERW (Duquesne Light, Green Mountain Power, Versant Power and 22 smaller ones, 27.2
million MWh together). Texas's wires utilities (Oncor, CenterPoint Houston, AEP Texas, TNMP) report no retail sales to
EIA-861, so their parents rank by their other companies; their statements are read all the same. Twelve operating
companies file their own 10-Q and 10-K apart from their parent's (Oncor under Sempra; Xcel's four; WEC's two; IPALCO,
DPL and Dayton Power & Light under AES): their filings are read under their parent, each CIK checked against the SEC's
name and state of incorporation, a filing shared with the parent read once (`runs/c925/registrants.csv`).

## What is read

For each parent, every filing from 1 January 2024: each 10-Q, 10-K (20-F or 40-F for a foreign filer) as its primary
document, and each Form 8-K with Item 2.02, every exhibit whose file name says exhibit 99, release, earnings,
presentation or slides, and each Form 8-K with Item 7.01 (Regulation FD: investor-day and conference slides), every
document but its cover. Through the SEC connector's own client (`warehouse/connectors/sec_edgar.py`: its contact
string, a quarter of a second between requests, a 429 or 503 waited out), once each (`runs/c925/sec_fetch.py`). Each
document's sha256 is kept, with the time it was fetched; its text stays on the data machine. The table's header gives
the range of those times (5,989 documents, fetched 15 to 17 December 2026) and, for chain 900's readers, the time each
of their tables' headers gives; the time the table was built is a line of its own.

Added by chain 940 (17 December 2026): the same kinds of filing from 1 January 2022 (the 2022 and 2023 filings show
when each parent first named the load); each Form 8-K under Item 8.01 since 2024, its own body and its exhibit 99 only
(most are debt offerings: their underwriting agreements, indentures and opinions are not read); the amended 10-K and
10-Q. Central Hudson Gas & Electric has filed nothing with the SEC since 2024, so its parent Fortis Inc.'s annual 40-F
and the quarterly 6-Ks that carry its management discussion and its investor presentation are read for it, and a
figure there is Central Hudson's only when the sentence or the sentences before it name Central Hudson. El Paso
Electric has filed nothing with the SEC since 2024 and is not read; its figures are in the Texas commission's dockets.

Of the 2,080 Forms 8-K whose documents were found from the filing's index, 113 (2022 to 2026, 106 under Item 7.01 and 7
under Item 2.02, of 28 parents) list no document but the 8-K itself, which the rule leaves out as the cover; their own
text is not read. One more, Tampa Electric's of 1 February 2024 (Items 1.01, 2.03, 8.01 and 9.01), was not read because its
index answered 502. Each is a line of `docs/state/c940/cover_only_8k.csv` (`runs/c940/cover_only.py`), for a machine
with the SEC connector's contact string to read.

## How a figure becomes a row

1. **Sentences.** A document's text is cut into sentences; table cells stay on their row's line. A sentence is kept if
   it has a figure in MW or GW and names data-center or large load (data center, hyperscale, large load, load request,
   electric or energy service agreement, load pipeline, LC&I, HPC, crypto-mining, contracted demand, load additions,
   new or incremental load, load growth, large customers, and since 17 December 2026, each straight after a figure's
   unit, "of new customer demand", "of new or expanding load", "of potential load", "of new power demand" or "of new
   electric demand", and "of energy demand"; "datacenter" as one word too), or if one of the two sentences before it
   in the same paragraph names it. A paragraph ends at a line's end, so a page break inside a sentence, a bullet whose
   lead-in is the line above, or a sentence that runs on to a line beginning in lower case, cuts it from what came
   before.
2. **Load, not something else.** A figure is a row only if the words beside it say it is load: a request, a pipeline,
   demand, a campus, customers. It is not a row when those words say generation, solar, wind, storage, a plant,
   transmission capacity or what transmission projects support ("supporting approximately 16 GW of new electric
   demand"), demand at distribution level ("2 GWs of distribution-level and lower (<75MW) transmission demand
   growth"), a peak or a threshold ("loads of 75 MW or greater", "demanding over 20 MW", "demand of 25
   MW or higher", "requesting 20 megawatts of power or more"), when it is a change from an earlier figure ("an increase of 1 GW", "up 4 GW since July 2025"), or
   when it is the filing's own total of two stages ("Total (pipeline + contracted) data center demand of 24.8 GW", a
   slide's "Total Demand 27 GW") or the total a sentence reaches by adding to a figure it also gives ("an additional
   900 MW ..., for a total of 2.1 GW"), or when it is an earlier value the filing compares with ("increased over 30% since
   February 2025 (2.9 GW)", "11,130 MW vs. 6,115 MW", "up from 6+ GW").
   A figure with no word of its own that follows a taken figure in the same sentence ("with a pathway to expand to
   500 MW by 2032") is taken with it. Every figure not taken is
   listed with the reason (`not_taken.csv`), a figure left out because it is another reader's included (since mend 139).
3. **The figure.** `mw` is the figure as written (in digits, or a number word up to twelve: "two gigawatts"), GW
   times 1,000; the figure and unit as written are kept, and words
   such as "approximately", "over", "up to" and "~" in `x_qualifier`, also when "another" or "an additional" stands
   between them and the figure ("up to another 3 GW"). A range ("5-6 GW", "ranging from approximately 2.9
   to 3.9 gigawatts", "5 to 6 GW by 2035") gives its upper figure, and `x_qualifier` says "range from" its low end;
   "growing from 5 to 47 MW" is a change, not a range. A "+" after the figure ("6.5+ GW") is kept as the qualifier
   "+"; one before it, as in FirstEnergy's deck of 8 November 2024 ("estimated at +17,500MW", "of +4,000MW, with
   +1,100MW under agreement"), is the slide's sign of added load, not a bound, and no qualifier is kept for it.
4. **The stage, in the filing's own words.** The stage words that belong to the figure are the closer of the first
   after it and the last before it, inside its own part of the sentence (up to the next figure). Words between two
   figures are the earlier one's up to the last comma, "and", "including" or "with" between them, and the later one's
   after it ("11.4 GW under signed electric service agreements and 8.5 GW under construction"; "10 GW of already
   energized load, and 21 GW has been classified as studied load"). A figure with none of its own takes the stage of
   the figure before it in the sentence ("175 megawatts beginning in late 2027 ... with growth of up to 1,100
   megawatts"); if none, the nearest in the sentence that is not nearer another figure taken; if none, the last in the
   sentences before it (said so); a sub-bullet kept with no text before it reads its document's last lead-in bullet as
   that text. Stage words the sentence denies are not the stage ("requests without signed
   agreements"), nor are words of service in the future ("scheduled to come online"). They are kept as written in
   `x_stage_words`, and classed by a fixed list: **asked** (request, submitted, seeking, pipeline, potential, interest but not a financial one such as "minority interest",
   application, queue, letter of intent, memorandum of understanding, eligible), **in study** (study, studied,
   engineering, being evaluated, cluster), **under agreement** (signed or executed agreements, electric or energy
   service agreements, data center agreements, letters of agreement, transmission security agreements, development,
   construction or reimbursement agreements, contracted, committed, under construction, not yet served), **in
   service** (energized, in service, currently served, currently online, came online, operational), else **not
   stated**. Where chain 900's NorthWestern reader kept only part of a sentence and its stage column names the stage,
   that column is used and the row says so.
5. **The date stated for service.** The first phrase after the figure, inside its part, that names a year ("beginning
   in late 2027", "by 2030", "through 2032", a deck's "2031F"), in its words; a phrase that dates an event ("In 2025,
   we ...", "approved by the PUCT in 2026") or a report ("as of") is not taken.
6. **Utility, state, grid.** The operating company named nearest the figure (in the sentence, else the sentences
   before; in a slide's text, whose bullets run together, only inside the figure's own bullet); else, in a document an
   operating company files apart from its parent (Oncor's own release), that company; else the parent. The state is one the sentence names; else the named company's one state in EIA-861; else
   the parent's, when it has one; else blank. The grid is an ISO or RTO the sentence names; else the named company's
   balancing authority in EIA-861; else the parent's, when it has one. Each says which basis it used. Chain 940's
   changes below add further bases (a state commission, a place with its postal code, the text read before the
   sentence, a list's heading, the state's companies' one balancing authority); the basis column names each, and an ISO
   named only in the text read before the sentence is said so (mend 137).
7. **Which load.** `x_load_kind` says what the figure's own words call it: data centers; not data centers (other
   industrial sectors, crypto-mining, "non-data center customers", looked for first); or large load, with whether the
   sentence names data centers elsewhere. Oncor's queue, for one, is stated as two figures, data centers and other
   industrial load; they are two rows and stay two.
8. **Whose figure.** A sentence that gives the figure as another body's (a grid operator's or an analyst's forecast,
   "according to", "nationally") is flagged in `x_whose`; the row stays, and is not the company's own statement.
9. **Found again.** Code finds the figure as written, the stage words and the date words again in the sentence's text
   (`x_found_again`).
10. **One sentence once a filing.** A combined filing that prints a sentence once for each company it covers gives one
   set of rows.

Three parents' slides and releases were read first by chain 900, with patterns written for each: Exelon's slides,
FirstEnergy's decks (its state table of contracted and pipeline demand by horizon year) and NorthWestern's releases.
Their rows come from those readers (`x_reader`); their 10-Qs and 10-Ks are read as every other parent's. Where such a reader reads a deck's figure with no stage and the generic reader's copy of the same figure in that deck gives one in the figure's own words, and the deck's reader gives that figure no stage elsewhere, the row takes that stage (Exelon's "Grew large load pipeline by over 2.5x from 6+ GW to 17+ GW", 12 February 2025). PG&E's slides
print each stage's megawatts without a unit beside the figure, which the generic reader does not read; chain 900's
table of them (`analysis_internal/pge_data_center_pipeline`, read on the data machine) gives those rows, by the
deck's stage labels: application and preliminary engineering is asked, final engineering in study, interconnection
construction agreement and construction under agreement; the deck's total is left out. Every row's `x_accession` is its filing's accession number; for the rows of these
readers it is taken from the folder of the document's SEC address, and their `x_period` is the quarter or month the deck
reports (Exelon's, FirstEnergy's and PG&E's) or blank (NorthWestern's), not the filing's period. A deck's column that
is not one company is written as the parent with the column beside it ("Exelon Corp (Mid-Atlantic)", "FirstEnergy Corp
(OH)"); ComEd's column is Commonwealth Edison Co. A deck prints the quarter
before and the quarter, and both columns are rows. A figure of such a deck that the table does not give, by no stage
nor total of that deck, and that does not continue the figure before it, is read by the generic reader ("Energized
first 40 MW data center", "Evaluating 10+ GWs of pre-application interest"). FirstEnergy's
"total" cells, its own sum of contracted and pipeline, are left out: a row is one stage. So are the earlier values
its decks compare with ("(11,130 MW vs. 6,115 MW)", "80+ GW at 3/31/25 vs. 70+ GW at 12/31/24"), as rule 2 says (mend 133).

Chain 940's changes to the reading (17 December 2026), each found by reading rows and dropped sentences by eye and
each with a test: thresholds (customers, loads, projects, requests or data centers "of", "over", ">" a size, "the
one megawatt exception"); a total of the parts beside it kept as asked, its parts as rows of their own; a figure a
sentence changes to taken, the figure it changes from not; peaks (a system, record, summer or winter peak) and a
resource's or a generation developer's capacity not load; forecasts and another company's figures marked another
body's; stage words of a slide's bullet belong to that bullet's figure, not to the figures of the next bullet, and
words two bullets or more after a figure are not its own, unless the bullets between are a card's fields ("Agreement
Status:"); the words read after a figure for generation, a resource or a peak end at the next bullet; a figure whose own bullet
begins with one state's postal code and names no other takes that state ("WV Pipeline demand increased ~6x to ~6 GW");
agreements a sentence makes a condition ("subject to ... the execution of definitive agreements") or puts in the
future ("expected to") are not the stage; a state's initiative ("50 GW by 2050") is not load.

## Columns

The events columns come first; the rest begin `x_`. Counts are of the table written at 21:44 UTC on 17 December 2026
(988 rows, 19 of them `none named`, whose figure columns are blank).

- `event_id`: `c925:` and 16 hex characters, one a row. The generic reader's comes from the document's address, the
  sentence and the figure's place in it; a chain 900 reader's from the address, the measure words, the value, the state
  and the date words; two rows that would share one differ by the period, which then joins the later one's id.
- `event_date`: the day the SEC received the document's filing. `event_type`: `filing` on every row. `source`:
  `sec:edgar`; `source_url`: the document's own address (334 documents).
- `parties`: the company the figure is named to (76 names); `x_utility_basis` says how: `the parent` (625), `named`
  (236), the parent with a deck's state or Mid-Atlantic column (104), `the filer (it files apart from its parent)` (20),
  or the parent where the figure is at another parent's company (3). `entity_ids` is blank on every row.
- `mw`, `status`: as under "How a figure becomes a row". `x_value_as_written` and `x_unit_as_written` (MW, GW,
  megawatts, gigawatts, MWs, GWs and their singulars) are the figure as printed; `x_qualifier` its bound or range
  (blank on 503 of the 969 rows with a figure).
- `x_parent`, `x_parent_cik`, `x_slug`: the parent on the list, its SEC number and a short name (51 parents; Central
  Hudson's `none named` row has none: the number first written for it was another company's and was removed).
- `x_state`, `x_grid`, each with its basis column: as under "Utility, state, grid". With a figure, 260 rows have no
  state and 124 no grid, each basis saying `not stated` or why.
- `x_measure_words` (at most 80 characters): the words after the figure when they begin with "of", else up to eight
  words before it in its own part of the sentence, else up to eight after. A bracketed start marks a figure that
  continues the one before, a total whose parts are rows of their own, or a chart's label taken by its place. A chain
  900 deck reader's rows carry that reader's measure ("cumulative data center demand, contracted"); a `none named` row
  says how many documents were read.
- `x_stage_words` and `x_stage_basis`: the words that gave the stage, and where they stand (the sentence 480, the
  reader's measure 159, the figure before it 71, the sentence before 42, a deck's stage label 42, a table's heading 7,
  and three rarer places, 7 rows). Every `not stated` row (170) has none.
- `x_service_date_words` and `x_service_year`: the words that date the load (333 rows) and the year they give (332;
  "beyond 2029F" gives none).
- `x_form`, `x_accession`, `x_period`: the form (8-K 789, 10-Q 157, 10-K 39, and one each of 6-K, 40-F and 20-F), the
  accession number, and the period: a 10-Q's or 10-K's period end, an 8-K's date of report, a deck reader's quarter
  ("Q2 2026"); blank on NorthWestern's 16 release rows.
- `x_text`: `prose` (534) or `table or slide` (435): a sentence holding a cell mark, or more than one number in six
  words, is a table or slide flattened into text; every chain 900 deck row is one.
- `x_load_kind`: data centers or large load, and the words that say which (29 values). `x_whose`: `the company's`
  (757), `the company's (its own deck)` (202), or another body's or company's, with the words that say so (10).
- `x_sentence_sha1`: the SHA-1 of the sentence read, so that rows of one sentence can be found together; blank on the
  202 rows of chain 900's deck readers and on `none named` rows.
- `x_reader`: which reader wrote the row, seven values: the generic reader (742); chain 900's FirstEnergy (131), PG&E
  (42) and Exelon (29) deck readers; the generic reader on chain 900's NorthWestern sentences (16), on a deck figure
  chain 900's reader read but did not take (24), and on a PG&E deck figure chain 900's table does not give (4).
- `x_found_again`: `yes` (968) when the figure, the stage words from the sentence and the date words are each found
  again in the sentence (stage words from the sentence before, in the text before), or for a chain 900 reader's
  row its value in the words that reader kept; otherwise `no:` and what was not
  (one PG&E row, whose value stands apart from its label in the slide's text).

## A parent that names none

A parent whose documents name no data-center or large load with a figure is one row, status `none named`, dated by its
newest filing read, with the count of documents read and of sentences that name it without a figure.

## The coverage sheet

Beside the table, `coverage.csv` gives one line for each parent of the list: the documents read and failed (a filing
whose index was not answered counts as one failed, mend 134), the
quarters its 10-Qs and 10-Ks cover in the work list, those read and those not read, its rows by stage, any reader of
its own, and its state: `rows`, `none named`, or `not read`, with a note: for a parent with no rows, how many
sentences name data centers or large load without a figure; for one that stopped filing (a Form 15) or files
nothing, since when. The notes are built again with the table's documents (mend 135: until then they kept the counts of
2024 to 2026 after the filings of 2022 and 2023 were read, and three parents with no rows had none). A gap in what was
read is a line of this sheet, not a silence.

## How often the reading is right

Read by eye on 17 December 2026, a fresh random draw of the table built after the last change but two (60 rows the
reader kept and 60 sentences from which it took none): 50 of the 60 rows had every field right and 56 were load; 56 of
59 judged sentences were rightly left out (one was fetched after that build and not judged). The two later changes
came from that read and from reading every row of the 2022 and 2023 filings. Slides, whose text runs together, are
where the reading goes wrong most often; every row keeps its address, its sentence and the words it was read from.

A second fresh draw, of the table as written (60 rows and 60 sentences, none drawn before): 49 of the 60 rows had every
field right, and all 60 sentences were rightly left out. Of the 11 rows not right, five have a wrong stage (most taken
from the sentence before), four are not the company's load (generation agreements, another utility's figure, an outside
projection, a threshold), and two come from slides whose text runs together.

A third fresh draw, after two narrow changes from the second: 50 of 60 rows right, and 59 of 60 sentences rightly left
out (the one missed figure, 12 GW in advanced discussions, sits beside a figure of interest the same document gives).
Most rows not right take their stage from words that belong to another part of a slide.

Then four targeted reads rather than draws: every row whose stage came from the sentence before (52; 19 not right),
every row whose stage came from the figure before it (107; 12 not right), the "not stated" rows with a stage word
nearby (23; 12 not right) and the rows of two companies that sell generation (33; 7 not load). After narrow changes
from each, a fourth fresh draw: 46 of 60 rows right, and 60 of 60 sentences rightly left out. The rows not right are
again mostly slides: a quarter's studied and energized load set side by side, a generation total beside a data-center
note, a storage opportunity. A reader of the table should take a slide's row with its words, not alone.

Then the figure each parent shows per stage (the latest filing's largest single figure, 78 pairs): 61 right, 9 mended,
among them Duke's 7.6 GW, which is secured under electric service agreements, read as asked before. A fifth fresh
draw after that: 55 of 60 rows right, and 58 of 60 sentences rightly left out (both misses mended).

Then every row read whole, status by status: in study (44 rows, 38 right), in service (19, all right), the "asked"
rows by their stage words (requests, letters of intent, queues and negotiations: 174, 155 right; pipelines,
applications and intake: 135, 125 right), all 365 "under agreement" rows (356 right) and the 184 "not stated" rows
(175 right). The narrow changes these reads brought: generation that "could support" load is not load; energy
contracts submitted to a commission for approval are under agreement; requests for engineering under way at the
customer's expense are in study; a year's data-center peak load is in service and a year's large load studies are in
study; a slide's dated headlines do not lend one another their stage; a state's demand, contracted and pipeline
together, is not stated; an average data-center size is not load; and agreements to sell power to data-center
companies, beside a power purchase backlog, are not load. Each of the 18 parents that name none was checked against
every document read for it: none gives a figure of its own load.

Then each parent's first figure read again, and the figure each utility and stage shows beside other sources (114),
which brought six narrow changes: a term sheet under negotiation, named in the bullet above a figure, is asked; a
customer's load growing to a figure is not stated; a utility's 10-year forecast of all load growth beside its
distribution plan is not stated; storage beside a plan's "not included" or "beyond the plan" is not load; power sold
under "innovative structures", a slide's label of wind output and a named solar energy center are not load. A sixth
fresh draw after those: 54 of 60 rows right (the five not right are each a slide or a merger page of a kind the
table's readers are told of, and one is not sure), and 59 of 60 sentences rightly left out.

Then the company and state of each row read whole for the parents with several operating companies (106 rows named
by a company; 85 right). Four narrow changes: two companies named together and joined by "and" own a figure together,
so it falls to the parent, as does a figure of Southern's "traditional electric operating companies"; a state a
slide's panel names just before a figure outweighs a company named in another panel; states named after "primarily
in" are where most of a figure is, not its state; and a state named in "<state> demand up N% to <figure>" is that
figure's only. A seventh fresh draw after those: 54 of 60 rows right (each of the four not right of a kind the table's
readers are told of, or mended), and the last 10 sentences that gave no row and no draw had read, all rightly left
out: every sentence of the extract that gives no row (545 of 957) has now been read by eye.

Then two more fields read whole. The service date of every row that has one (212 distinct; 207 right): a date
followed only by "to" and the next figure is that figure's, a date after "its peak demand" is the peak's, and a date
after "passed" is a law's; none of these is a figure's date now. The load kind of every row that names other load
(43 distinct; 28 right): on the words before a figure, data centers named nearer the figure than other load make it
the data centers' figure, and other load that an "excludes" leaves out is not the figure's kind. Slide cells that run
into the next cell's label remain the main source of a wrong kind. Whose figure it is (the company's or another
body's, such as a grid operator's forecast) and a grid operator named in the text are read from the figure's own
clause, not the whole sentence; a sub-item that begins "Includes" is read with the clause above it. A figure the text
places "at" another parent's operating company (a merger slide's "8 GW of large load at FPL" in Dominion's copy) is
marked as that company's, with its state and grid, and is left out of every count of the filer's own figures; so is a
figure whose nearest company name before it is another parent's ("Dominion VA includes 10.4 GW" in NextEra's copy). A
figure followed by "under Electric Service Agreements" or "under" a construction or engineering letter of authorization
is load though no load word is beside it (Dominion's slide of 18 May 2026); an "ESA" alone is not read so, because
TXNM's ESAs are energy storage agreements. A new
load the regulator approved for a named customer is under agreement. Forecast data a utility submits to a grid
planner (Oncor's 122 GW for ERCOT's 2026 Regional Transmission Plan) is a forecast, not a request: not stated.
An expected figure does not take the stage of the figure before it, and a figure right after a chart legend of two
stage labels ("Pipeline Contracted 5,650 14,365") is not stated, because the words cannot say which label is whose.
A company's or the parent's one state stands only when the sentence names no state or names that one; when the
sentence names other states, neither that state nor its balancing authority is given. Progress toward agreements is
asked.
A figure that is another body's (a combined company's, a grid operator's) takes no state or balancing authority from a
company's EIA-861 record. A bare "1 GW" at the end of a chart's text, after its title, is the title's footnote mark and
unit, not a figure.
In a list of news items each led by a state's two-letter label ("IL: ", "MD: "), a figure's company is named only
inside its own item, and the item's label is its state. A plant's ownership share (Colstrip's 222 MW and 370 MW,
bought from Avista and Puget) is generation, not load.

Then the 221 rows of chain 900's three readers (FirstEnergy's and PG&E's tables, Exelon's slides, NorthWestern's
releases), which the draws never took, were read whole. 60 were drawn and read by eye, all right. Each FirstEnergy and
PG&E row was checked by code against its cell in the deck's own table (state or company, stage, column year or month):
159 of 176 agree, none differs, and the 17 in the decks' prose were read by eye. The last 38, Exelon's and
NorthWestern's, were read by eye: 35 right. Two narrow changes: a forecast column the deck heads "beyond 2029F" names
no service year, and Exelon's phase 1 ("initial design is complete and deposits are collected", the decks' footnote)
is in study. With these, every row of the table has been read once, by eye or against its cell.

Last, a fresh random draw of 60 of the generic reader's 758 rows from the table as written (17 December 2026,
12:54 UTC), rows drawn before included: 58 had every field right. One gives an ERCOT Batch Zero figure the class of
the figure before it (its stage, asked, is right); one is not sure (a retail supply agreement whose load is not
said).

After that, the figures left out were read by reason: the 164 left out for want of a load word beside them, the 134
left out as not load with a load word within 100 characters, the 60 earlier values and the 9 changes. Three narrow
changes followed. A figure followed by "under Electric Service Agreements" or "under" a construction or engineering
letter of authorization is load (Dominion's slide of 18 May 2026). A figure followed by the legend "EV Load" is a
system load forecast, not load, so SCE's ten-year growth of all load leaves the table and Edison names no large load
with a figure. A figure right after "advanced discussions on" in a sentence about large load is load (FPL's 12 GW). A
second fresh draw of the table as written (13:13 UTC): 56 of 60 rows right and 59 of 60 sentences rightly left out;
the two misses among the rows and sentences that the changes could reach were mended. By then every row and every
sentence had been drawn once; a last draw of the whole table, rows read before included: 57 of 60 rows right and 60
of 60 sentences rightly left out. One more narrow change followed: a label of other load that ends right before a
figure on a slide ("Utility + Government 4 GW") is the figure's own, before the words after it; so is a data center
label with only the row's count of requests between it and the figure ("Data Center / IT 356 210 GW"). A further draw
of the whole table: 59 of 60 rows right (the one not right, that table cell, then mended) and 60 of 60 sentences.
The next: 57 of 60 and 60 of 60. Two narrow changes followed: "through 2033 of" right before a figure is its date,
and a figure right after "increased N%, or" is a change, not load. The next draw, 57 of 60 and 60 of 60, led to one
more: a bare "industrial load" (CenterPoint's, AEP's "commercial and industrial") holds data centers and is no
longer read as other load. A slide's "Government: 4 requests totaling" label makes the figure after it that load. Oncor's chart of four values followed by its four labels ("Studied Load", "Energized") is read by position, as the filing's own text gives the same figures. A row of Oncor's "Active Requests Load" table (a label, a count of requests, a figure) takes its row's label as its kind and, with no stage word of its own, the heading's status, asked. In a list after "Includes:" whose last item names load, every item is load. A figure followed in the same clause by one "of additional load" is load, and so is a figure right after "TSAs of" (transmission security agreements, under agreement). A figure followed directly by "contracted" is load unless one of the four words before it names a resource. "Additional load requests of 2.5 GW+" is a quantity, not a threshold. What substations accommodate is what transmission can carry, not load. After a figure, a table's next row (a label with its own count, "Oil + Gas 114") does not give the figure its kind. A figure between "executed" or "signed" and "agreement" is under agreement by its own words. A state commission named in full gives its state, and so does a place written with its postal code ("near Leola, SD"), and so does a count of one state's customers ("1.2M NJ customers"; a slide counting two states' customers gives none). Black Hills's own names for its utilities ("Wyoming Electric", "South Dakota Electric") name their companies; in a sentence naming several states, a company named only well after the figure does not own it. The kind of a figure whose own words name none says whether the sentence or only the text before it names data centers. A list item's "Start Date" field dates its first load, not the load it grows to; a forecast year written before the measure ("2035F Contracted demand of") and "between now and 2032" date their figures. When neither the sentence nor its company gives a state, the text read before the sentence gives one if it names exactly one, unless the sentence names one of the parent's companies or several together; a figure called a total takes no state named only beside another figure. A heading naming one state's large-load list ("Montana Large-Load Opportunities") gives the items under it that state when nothing else does. Washington is read as the state only where it is not Port Washington, Washington Parish or County, or Washington, D.C. A row with a state but no grid takes the balancing authority of the parent's operating companies in that state when EIA-861 gives them exactly one. In Oncor's "Active Requests Load" table, a figure right after a row's label and its count of requests is that row's load, whatever words follow it ("Other" is a row label there), and two figures with the same value under two row labels are two rows. Two of a parent's companies named together give the figure the one state they share in EIA-861, and their one balancing authority, when the sentence names no state (LG&E and KU, Kentucky). When the sentence names the grid and the parent's companies in that grid share one state, the row takes it (CenterPoint's ERCOT figures, Texas). In a deck set out with top-level bullets, a state counts only inside the figure's own bullet: its heading, or the figure's own sub-bullet. Where a chart sets two quarters side by side, the earlier quarter's values are left out as earlier values. A figure "expected to be energized" takes no stage from the figure before it. A figure whose own words call it large load takes no kind from data-center words more than 40 characters past them. A unit with a footnote letter or digit set on it ("~195 MWb signed YTD", "~2,100 MW2,") is a figure; "MWa", average megawatts, is not. Agreements a sentence says the load has "not been secured through" are not its stage. Other load named only in the text read before a sentence (cryptocurrency mining) makes the row not data centers, as data centers named there make it large load that names data centers; a "none named" row has no kind. A figure of a chart whose legend names two parents' companies together (the NextEra and Dominion merger slide, "NextEra Energy Resources Dominion VA FPL") that no company of its own is named to is the combined companies' figure, another body's. A figure kept only because it continues the figure before it ("up to 45 megawatts ... with an option to expand service to up to 75 megawatts"), with no kind in its own words, takes the kind of the figure it continues. The grid is EIA-861's balancing-authority code (SWPP, CISO), an ISO named in a sentence included; Texas utilities' grid is written ERCOT.

From 17 December 2026 at 17:20 UTC to the table written at 18:22 UTC, 19 more draws of 60 rows and 60 sentences
each were read, each drawn afresh from the table of its time. Of 1,140 rows, 1,005 were right. 122 were of kinds
the reader cannot place: a chart or slide whose figures run together, or a slide or place that names
no state. 6 took a state, company or kind from a neighbouring name on a slide (a project's name, a chart's legend, a
panel's other figures), each in one filing. 6 were not sure (the retail supply agreement whose load is not said, in its copies), and 1 was not
right, then mended (two companies named together in the sentence before give their parent). Of 1,140 sentences, 1,135
were rightly left out. 4 hold figures of one PG&E deck that the slide reader does not read, and 1 was a figure then
mended (PG&E's 10 GW of interest before application).

Every kept row those and the later draws took (17 December 2026, 43 draws to 20:06 UTC, the last of the 45 rows no draw had taken, and 463 more to 08:58 UTC), given one verdict on the table
written (mends 85 to 138), each read's verdict checked against that table's fields: all 751 of the generic reader's rows. A verdict counts only for a row whose fields have not changed
since it was given; since a blind second read of the rows one draw alone had taken (eye reads 100 and 102, which agreed on 117 of 121; the
4 others were each a kind the readers are told of), every row has at least two (the 751st, a row since mend 131, has eye read 110's and the one of
eye read 108, which took the rows no draw had). 573 are right, 131 are of the kinds
the table's readers are told of, and 47 are not sure: one company's development
agreements, read as under agreement; a retail supply agreement whose load is not said; and a federal hub agreement whose
figure the sentence does not call load or generation. None is not right; the 751st row was, and is mended. 101 rows had been judged differently from
one draw to another. Most of these were questions raised partway or a kind of fault judged one way and then the other.
Each is settled by the list of kinds and the open questions (`runs/c940/settle_verdicts.py`, `runs/c940/settle_hand.py`).
Twenty-one rows whose reads had agreed they were right were later found to be kinds the list holds (three figures
of Houston with no state, a sub-bullet whose lead-in was not kept, three of Oncor's base load figures and one of CenterPoint's, a copy of WEC's
Microsoft footnote, AES Indiana's 390 MW in three filings, Evergy's Digital Realty expansion, WEC's 2.6 GW of three decks, CMS's new load of 2022 read as another entry's kind, FirstEnergy's ~95 GW
of studies, Black Hills's option to 75 MW, and its 3 GW pipeline of 4 February 2026 in its release and slides, WY from the tariff its 600 MW is served under), and two settled as a listed kind read their own stage word; each is settled so (C940-315 to C940-318, C940-323, C940-326, C940-423, C940-454,
from probes that set the verdicts of copies of one figure side by side, and each row settled right beside the entries
of the list that name its figure).
The dropped sentences the draws took (607, in 31,996 reads) are settled the same way, one verdict each: 568 rightly
give no row, 12 are kinds the list holds, 17 give the figure a read found missed since its mend, and 10 give a row now
(`runs/c940/settle_dropped.py`, `docs/state/c940/settled_dropped.csv`, C940-321). A figure left out of a sentence that gives another row is a third population: all 166 on table137 (the same 166 on the table written, C940-395), read by eye in three draws, are 159 rightly left out and 7 of kinds the list holds (the merger slide's values in NextEra's copy, CenterPoint's chart of cumulative energization, ConEd's list of customers' growth) (`runs/c940/sample_partial.py`, C940-337 to C940-339).

## What it is not

- **Not a sum.** No figure is added to another: not across utilities, not across stages, not across quarters (Samuel's
  ruling of 14 October 2026). A parent's pipeline and its signed load are two rows; the same pipeline stated in four
  quarters is four rows, and the same sentence in a 10-Q and in the release beside it is two; so is a figure that a
release and its slides, two exhibits of one Form 8-K, both give (28 figures in 16 filings, 56 rows, on the tables of
mends 85 to 123, 85 to 132, 85 to 133 and 85 to 138: `runs/c940/exhibit_pairs.py`). Within one document, a
  figure repeated with the same MW, stage, state and service date is one row, unless both take their kind from
  table row labels that differ ("Oil + Gas 101 4 GW", "Other 27 4 GW"). A copy that names no state is a
  repeat of the same figure in the same document given one state, where their service dates are the same or one copy gives none. A copy with no stage words is a repeat of the same figure in the same
  document given its stage, where their states and dates agree. A repeat that differs in one of these is a
  row of its own: of the 985 figures, 29 repeat a figure of the same document with the same company and stage but
  another service date (13), another state (10) or both (6); 27 more, from the chart readers, repeat one under another
  year or quarter (counted by `runs/c940/repeats_count.py` on the table written at 12:46 UTC, then 979 figures; the
  same counts on the table written at 14:32 UTC, 985 figures). On the tables of mends 85 to 132, 85 to 133 and 85 to 138 (the table written), 972, 969 and 969 figures, the generic reader's are 18: another service date (15), another state (1), both (1) and one of another period or grid; the copy with no stage, or with no state where the dates agree, is now joined to its stated copy (mends 103 and 107). Chain 900's readers' 27 are as before. A figure with no stage of its own that the sentence before states with its stage
  takes that stage.
- **Not one measure.** Each company names its own measure (a pipeline, letters of agreement, committed load, high
  probability load, studies), and one company changes its measure between quarters (Exelon named it five ways in
  eleven quarters). The class is a reading of words, not a common definition.
- **Not requests followed.** No request is named or dated by most filings; a wait is not measured from this table
  (the waits table, `large_load_waits`, follows dated lists).
- **Not every word.** A figure in a chart, or in a sentence the patterns do not reach, is not read; a figure the
  patterns take wrongly is possible, and each row keeps the address to check it.

## Sources and license

SEC EDGAR (`sec:edgar`): public, the SEC's Website Dissemination sentence, as the license record reads the publisher.
