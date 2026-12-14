# Review page: chain 910, the old laptop, 14 December 2026

For Samuel. Short bullets. Kept current; the newest state is at the top. Times UTC (PST is 8 hours behind).

**Nothing landed. Nothing was sent. No model API was called: USD 0. Everything is on branches** (`wip/c910-notes`, `wip/c910-research`, `wip/c910-extraction`). No page a visitor sees changed and no table was written.

## Not meant, said first

- **A reader of this chain fetched Halcyon's pages against its terms.** Its robots file allows the pages; its terms of use forbid access by any tool but a browser. Eleven requests to `halcyon.io` and one to `app.halcyon.io` were made before that line was read, and none after. Nothing from those copies is quoted or used. The copies sit in `runs/c910/pages/halcyon_*` on this machine, in a folder git ignores. Halcyon is described in part A from search summaries only, each marked, and needs your own reading in a browser.
- **Times in the progress note before 11:29 were written a few minutes off** (corrected there). The commits' own times are exact.

## Part A: the evidence file (pushed 11:42 UTC, 03:42 PST)

- **Read:** `docs/accelerator/evidence_2026-12-14.md` on `wip/c910-notes`. https://github.com/SamuelEnrique/erw/blob/wip/c910-notes/docs/accelerator/evidence_2026-12-14.md
- **Its shape:** three phases; under each, what is true today, what must not be said, what six other projects publish and where each is ahead. Section 4 lists every page read.
- **Every ERW count is printed by a script today** (`evidence_2026-12-14_counts.txt` beside it; phase 3 in `docs/state/c910/phase3_counts.txt`).
- **Five counts to know before you write from it:**
  - 718 tables, 201,347,059 rows. Flagged public: 601 tables. Public by the license verdict: 542; unsettled 59; internal 117.
  - Being current: 70 of 159 public tables of daily or finer data are within a week, 30 within two days. It was 44 and 12 until 10:58 UTC, when chain 900 replayed the data machine's run of 12 December. GitHub's daily run has not committed since 11 December; chain 900's mend merged at 11:18 UTC.
  - The read time is on every row of 557 of 601 public tables (56.9 percent of rows); the vintage on 214 (18.3 percent); a license column on 3.
  - The sixty: 57 asked; 30 answered (27 right, 3 a neighbouring question, 0 a wrong number); all 10 unanswerable refused; 17 answerable refused.
  - Decisions: four worked records, not three. Record 1's carbon sign turns between the average and the marginal rate.
- **Where the others are ahead, in one line each:** Grid Status, Ask the Grid and Modo Energy each have a public API and an MCP server today; PUDL has a DOI on every release and one license; Ask the Grid has a question-answering agent open on a free plan and names 25 grids; Modo Energy has a large-load tool with delivered cost.
- **Not found on any page read:** a published test of an AI's answers with answered, refused and wrong counted; dollars and tons for two options at both carbon rates; a file that reprints an answer's numbers with the rule that an unreproduced answer is not shown. Each line is bounded by the pages read.
- **"Ask the Grid" is a separate company's product** (Parisi Labs, Inc., `askthegrid.com`), not a feature of any of the other five.
- **The Stanford platform's page is unchanged in substance:** future tense, no address for the platform, no dataset, "Status: Active".

## Part B: the extraction read

- **Read:** `docs/reviews/extraction-read-2026-12-14.md`.
- **The two news trackers were last extracted on 13 November.** `policy_actions`: newest score 12 November, 232 rows unscored.
- **The November mends never reached the stored rows.** Deals: 86 fault marks on 6 November, 89 today (82 with the first readers' calls kept). Facilities: 30 clean of 60 then, 31 today.
- **Where the mended extractor wrote, the faults it aimed at fell to zero** (30 newer facility rows: not a facility, state missed, status missed, two places in one row).
- **Deals:** 43 of 106 clean; 13 of 106 are not deals. Today's own model-free rules, run over the stored rows in a trial, remove 32 of the 89 marks and change 4 right values.
- **Policy:** a model fills three columns only. 25 of 60 rows clean. A patch to one file removes instrument 9 of 13, status 9 of 12, dates 4 of 8. All 53 checkable evidence spans stand word for word.
- **Found beside it:** 24 policy rows never derived (all BLM or Interior); a stated country lost between `datacenter_projects` and the table the page reads (16 rows).
- **The three patches** are being put on `wip/c910-extraction` with tests. None is applied to a table.

## Part C: Research

- **Every stored answer read as an editor:** `docs/reviews/research-editor-read-2026-12-14.md`. Ten answers, two refusals.
  - All ten reprinted by their Python file; none run in Stata.
  - None has a comparison from the reader's world or a person in it; two have one or two numbers in the sentence.
  - Two cards say "read 2026-09-26" of a table whose rows run to December (mended on the branch, with a test).
  - Three rest on tables not read since October (crude by state, nuclear outages, construction spending); one on a report of June.
  - Card 3 still carries the New York question's words. Cards 0, 2 and 4 lead with the weaker of two true sentences.
- **Thirty decision questions, written before any table was opened:** `docs/state/c910/thirty_c910.json` (developer 8, lender 8, large-load buyer 8, venture investor 6).
- **The answer modules:** being built on `wip/c910-research`. State in `docs/state/progress_c910.md`.

## Part D: the license requests (drafts, nothing sent)

- **Where:** appended to `docs/reviews/pjm-permission-email.md`, `isone-permission-email.md`, `nyiso-permission-email.md` ("Draft of 14 December 2026"). The earlier drafts stand above them.
- **Contacts, each from the publisher's own page today:**
  - PJM: no contact for permission is named. General Counsel, by post (its legal page); for the membership question, the membership address on its contact page.
  - ISO-NE: `info@iso-ne.com`, which its legal page names for permission to use "a graph, chart, or other image".
  - NYISO: no contact for permission is named. Stakeholder Services (its support page).
- **Held:** PJM 2 tables, internal. ISO-NE 30 tables "license needed", 7 internal. NYISO 35 "license needed", 5 internal.
- **Three things the drafter found:**
  - **PJM is still requested once a day.** The daily run fetches PJM's RPM clearing price workbook (`capacity_prices`). The draft of 12 October says "request nothing until you answer". The new letter states the daily read instead.
  - **Two sets of letters exist:** `docs/reviews/*-permission-email.md` and `docs/reviews/licenses/*-permission-letter.md` (13 November; `docs/licenses.md` points there). A pointer line was added to the later PJM and NYISO letters.
  - **No file records any of the letters as sent,** or any answer.
- **Brackets to fill before sending:** [name], [role and affiliation], [address], [repository address].

## For your ruling: at most five, each with a default after 24 hours

1. **Halcyon's copies on this machine: remove them?** Default: they stay unread in the ignored folder, and no machine uses them.
2. **Grid Status's terms bar "competitive analysis of the Data". May the evidence file keep its side-by-side from Grid Status's public product pages?** Default: it stays, on a branch, and is not published.
3. **Should the daily run stop requesting PJM's workbook until PJM answers?** Default: no change (it is chain 900's workflow); the question is a row in its landing file.
4. **Should the stored deal rows be passed through today's kind and stage rules (16 of 89 marks on the sample, no other value changed)?** Default: no table is changed; the function lands with no caller.
5. **Should a Research card say when its table has not been read for more than one publishing period?** Default: the function stays on the branch and shows nothing.

## Rows for chain 900

- None requested yet. They will be listed here and in `docs/state/landing_request_window1.md` on `wip/c910-notes`, for landing after 22:30 UTC (14:30 PST).

## Not done yet

- A cold second read of the evidence file, and its counts once more if a daily run commits before 16:00 UTC.
- The answer modules, their run on the thirty, and their hand checks.
