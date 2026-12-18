# The large-load dataset from utility filings: for your review (chain 925, 15 December 2026)

Portable laptop, one window, sessions 24100 on, branch `wip/c925-large-load`. Internal only; the freeze to the end of
20 December is honoured (no page, no landing, no table written from here). Model spend USD 0. Every figure below is
counted again by `runs/c925/review_counts.py` into `docs/state/c925/review_counts.csv`. Newest first.

## 11:33 UTC: one stage for your ruling

- **For your ruling:** AEP's 10-Q of 28 October 2026 says Ohio Power, its transmission company and a customer signed
  definitive agreements to build three transmission lines for a data-center campus in Piketon, Ohio, which it calls
  proposed; the next sentence gives the load served first. The reader puts both figures under agreement, from the
  sentence's agreement words. Read the other way, the campus is proposed and the agreements are for the lines, not
  for service. The row keeps the filing's words either way; the class is yours to set.
- The coverage sheet now names, for each parent, the quarters the work list holds and those not read.

## 11:31 UTC: FirstEnergy's company-wide column is not a state

- FirstEnergy's deck has a company-wide column headed "FE"; its rows had carried "FE" as their state. They now carry
  no state, and Part D ranks only the two-letter codes of US states.
- For your read, interim: were the list to end on the interim rows, Part D would read Texas, Pennsylvania, Illinois,
  Ohio and West Virginia, in that order (`runs/c925/part_d_interim.csv`). The ERW holds a docket source for the first
  four; the license record's verdict for Texas is "needs written permission", and it has none for the other three.
  The order comes from the fetch's table when there is one.

## 11:29 UTC: the fetch made safer for the data machine

- Five refusals in a row stop the fetch with what it has kept (if the SEC refused the data machine's agent too, it
  would stop at once, not fill the manifest with refusals); a PDF the parser cannot read is listed and the run goes on.
- Main merged into the branch (another window's rows in the landing file kept whole, this chain's section after them).
  26 tests pass.

## 11:25 UTC: an interim table for your read; investor-day slides added to the list

- **For your read, interim:** `runs/c925/table_interim/` (203 rows) adds 24 rows of 10 parents to chain 900's three.
  They come from the SEC passages the November research pass quoted, each matched then against its document; the
  address, form and filing date are each filing's own. Stages: 11 under agreement, 8 asked, 2 in service, 1 in
  study, 2 not stated. The coverage sheet calls those parents "rows from passages; documents not read". The fetch's
  table replaces this when it comes; nothing of it is asked to be written.
- **The work list holds 1,575 filings** (684 periodic, 513 earnings 8-Ks, 378 8-Ks under Item 7.01). Investor-day
  and EEI slides are filed under Item 7.01, not 2.02: DTE's and WEC's pipelines are printed there. C925-1 says so.
- When a sentence names no company and the document is one an operating company files apart from its parent (Oncor's
  own release), that company is the utility.

## 11:21 UTC: Part D made ready

- When Part B's list ends, `runs/c925/part_d_states.py` picks the five states from the table. A state is ranked by the
  largest single figure one filing states for it, never a sum (your ruling of 14 October); another body's figures and
  load the filing calls not data centers are left out. Each pick is printed with its row's address.
- For each state it names the docket source and license the ERW already holds (`warehouse/metadata/sources.csv`), the
  license record's verdict and any pause. Of the ten commissions with a docket source, Virginia's is paused and the
  verdict for Texas, Georgia and Indiana is "needs written permission".
- In slide text, whose bullets run together, a company counts only inside the figure's own bullet (one row moved from
  Toledo Edison to FirstEnergy).

## 11:19 UTC: PG&E's slides

- PG&E's slides print each stage's MW with no unit beside the figure, so the generic reader would find nothing there.
  The table now takes chain 900's PG&E table when it is present (the data machine): the deck's stage labels as
  stage words, its total left out, both columns of each deck kept.
- The table builder has its own tests (`tests/test_session24115_c925_table.py`).

## 11:16 UTC: the reader tried on more real text

- Still waiting for the fetch (C925-1). Meanwhile the reader was tried on every filing passage already in the
  repository: chain 900's printed reads (Oncor, AEP, Dominion, Southern, Entergy added) and the 10-Q passages the
  November research pass quoted (14 utilities). Development set: 155 sentences of 20 parents give 219 rows of 16
  parents, all found again by code.
- New on each row: `x_load_kind` (data centers, not data centers, or large load, by the figure's own words: Oncor
  states its queue as data centers and "other industrial sectors", two rows) and `x_whose` (another body's figure).
- Now left out, with the reason in `not_taken.csv`: thresholds (a demand "or higher"), changes ("up ... since"), a
  filing's own totals (a slide's "Total Demand"), and earlier values it compares with (in brackets after "since").
- Stage words between two figures go by the clause; denied ones ("requests without signed agreements") and future
  ones ("scheduled to come online") are not taken.
- The work list gained 12 operating companies that file apart from their parent: Oncor, Xcel's four,
  WEC's two, IPALCO, DPL, Dayton Power & Light.
- The tests pass.

## 11:05 UTC: where it stands

- **Blocked on one thing: the SEC's documents cannot be fetched from this laptop.** It has no SEC contact string (the
  SEC's form, a name and an address, kept only in the data machine's `.env`). Your address was not put in a request
  from here: that needs your word in this window.
  - With a generic client name, www.sec.gov answered 403 (its page for an undeclared tool); it was not asked again.
  - data.sec.gov's filing lists answered, so the list and the work list are built.
- **Asked of chain 900:** row C925-1 in `docs/state/landing_request_window1.md`, one command on the data machine
  (`runs/c925/sec_fetch.py`, the SEC connector's own client, no data lock). Until it runs, Part B has no new filing.
- **Built and tested meanwhile:** the fetch, the reader, the table builder, the coverage sheet and the method note
  draft. The tests pass (`tests/test_session24103_c925_fetch.py`, `tests/test_session24105_c925_rows.py`).

## Part A: the list (written before any filing was read)

- `docs/state/c925/utility_list.csv`: **52 parents** that file with the SEC, largest retail sales first (EIA-861,
  data year 2025, as held).
- They own 119 of EIA-861's 144 investor-owned operating companies. The other 25 have no SEC-filing parent known to
  the ERW (Duquesne Light, Green Mountain Power, Versant Power and smaller ones).
- Top ten: Duke, Exelon, Southern, AEP, FirstEnergy, NextEra, Entergy, Berkshire Hathaway Energy, Dominion, Xcel.
- 33 parents were read in part by chain 900 (marked in the list); most only their newest release.
- Each parent's SEC number checked by code against the SEC's own name: one written from memory (Central Hudson's)
  named another company and was removed.
- Work list: 1,575 filings from 1 January 2024 (509 10-Q, 169 10-K, 513 earnings 8-Ks, 378 8-Ks under Item 7.01,
  3 20-F, 3 40-F).
- 134 of them are from 12 operating companies that file apart from their parent (Oncor, Xcel's four, WEC's two,
  IPALCO, DPL, Dayton Power & Light), each checked by code against the SEC's name and state of incorporation. Added
  at 11:05 UTC: without them Oncor's queue, the largest chain 900 read, was outside the list.
- 11 parents have no earnings 8-K (Item 2.02) in the work list: Berkshire Hathaway Energy, Puget, Tampa Electric,
  Tucson Electric, Cleco, ALLETE, El Paso Electric, National Grid and Algonquin (foreign filers), Unitil, and Central
  Hudson (its SEC number is not known here).
- Two have nothing in the work list: El Paso Electric (no 10-Q or 10-K since 2024) and Central Hudson.

## Part C so far: the table from chain 900's three readers

- `runs/c925/table_c900only/`: **179 rows** from Exelon's slides, FirstEnergy's decks and NorthWestern's releases.
- By stage: 71 asked, 12 in study, 84 under agreement, 12 not stated.
- 179 of 179 found again by code in their own words.
- Left out: FirstEnergy's 72 "total" cells (its own sum of two stages) and 6 figures in percent or dollars.
- The rest of the table waits for C925-1.

## How the reader reads (the method note draft: `docs/state/c925/method_large_load_utility_filings_draft.md`)

- One row a MW or GW figure of load, with the filing's address. No quoted text; stage and date in a few of the
  filing's own words.
- Stage classes: asked, in study, under agreement, in service, or not stated.
- Not taken: generation, transmission, a peak, a threshold ("or greater"), a change ("an increase of").
- Never summed across utilities, stages or quarters.
- Developed on the real filing sentences already in the repository (see 11:16 UTC); its NorthWestern rows match
  chain 900's hand-read table.

## Decisions made without you

1. The SEC's documents are fetched on the data machine (C925-1), not from here with your address.
2. The parent of each operating company is written by hand (`runs/c925/parents.csv`); CIKs checked by code.
3. Foreign filers (National Grid, Emera, Algonquin) are read by their annual reports only; Tampa Electric, Tucson
   Electric and Central Hudson by their own filings.
4. Exelon's, FirstEnergy's and NorthWestern's slides and releases keep chain 900's readers.
5. FirstEnergy's total cells are left out: a row is one stage.

## Questions (each with a default that holds after 24 hours)

1. May a code machine carry your SEC contact string in its `.env`, so this laptop can read the SEC? **Default: no**;
   the data machine fetches.
2. Should "high probability load" (Exelon) stay "not stated" rather than a stage? **Default: yes.**
