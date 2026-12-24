# Chain 996 progress (lab-desktop, one window, sessions 40000 to 40999)

The goal: Samuel's word of 22 December 2026 on the LNG report: "Improve this. Take it as far as it can possibly go."
One investment thesis, on geothermal, as far as it can be taken in three passes at most; then a page for Samuel, and
stop. Branch `wip/c996-thesis-best` only, worktree `erw-c996`, from `origin/wip/c995-judgment` with
`origin/wip/c975-thesis-store` merged in. Nothing lands. No file under `site/` or `warehouse/` is changed. No npm
install, no build. Model spend: USD 0 (no model API; the gatherers, the writer and the readers are agents of this
session). To push: `bash docs/state/c996/push.sh` from the worktree's root (held_public over `docs/` first).

**If this window stops here:** (10:34 UTC, 24 December) Part A is written. Version 1 of the thesis is written and
committed: `docs/state/c996/thesis/geothermal_thesis_v1.md` (16 pages, 29 company cards, 134 sources), its 20 data
files in `thesis/charts/`, `thesis/sums.py` and `thesis/v1_note.md`. Pass 1 is read: three verdicts in
`docs/state/c996/readers/p1_seed.md`, `p1_growth.md` and `p1_map.md`, each 5.5 and "yes if"; the second reader's
marks of the writer's 14 added facts are in `thesis/v1_added_marks.md` (A4, A7, A11 and A14 to be mended in version
2). Running since 10:43 for version 2, none of them committing: g5 (missing rounds of the 29, writes
`store/g5_fill.json`), g6 (companies left out, `store/g6_fill.json`), g7 (facts of Fervo's four filings,
`store/g7_facts.md`) and g8 (well tests, what a well costs, the loan, founders' earlier work, exits,
`store/g8_facts.md`). A finished file may be committed as it stands. Next: `cells_check.py check` and `sheet` on g5
and g6, one second reader on their sheets (`second_reader_brief.md`), one on the two facts files
(`added_reader_brief.md`), `join`, then `store_build.py` over the five old checked files with `g5_checked.json` and
`g6_checked.json` added before `m1_checked.json`; then an editor under `docs/state/c996/editor_brief.md` makes
`geothermal_thesis_v2.md` from the three verdicts, the new checked cells and the facts marked right; a second
reader marks `thesis/v2_added.md`; three new readers read version 2 (`p2_*.md`); then once more for version 3 at
most; then `docs/state/c996/designer_brief.md` and the page for Samuel,
`docs/reviews/review-2026-12-23-thesis-best.md`.

## The parts

| Part | What | Where it ends | State |
|---|---|---|---|
| A | Five to eight published theses of venture firms read for their form; one page on what a thesis has that a market report lacks | `docs/state/c996/a_thesis_form.md` | written: eight theses of seven firms (Obvious Ventures, Union Square Ventures twice, Salesforce Ventures, DCVC, Extantia, B Capital, MVP Ventures); four firms not read (one robots file names Anthropic's agents, three sets of terms bar automated readers); notes and the hosts table in `a_notes.md` |
| B | The geothermal thesis: the niche on one page, trends with chart data, capital, the firms that fund it, twenty startups or more with profiles, incumbents and buyers, what an investor would have to believe, what is not known, references | `docs/state/c996/thesis/` | the gather is done: 29 companies; 281 cells written by four gatherers and a mender, every one marked by a second reader (259 right, 22 wrong); 177 profile cells and 62 rounds stand in `store/startups_checked.md` after the join, which also drops what rests on a host closed by its terms. Version 1 written 10:30: 16 pages, 10,703 words before the references, 29 cards (14 core, 15 at the edge), 134 sources, 20 data files, 25 sums |
| C | Three passes at most; after each, a seed climate investor, a growth infrastructure investor and a market-map analyst, each alone | `docs/state/c996/readers/` | pass 1 read: 5.5 (seed), 5.5 (growth), 5.5 (map), each "yes if"; the gather for version 2 started 10:43 |
| D | The designer's brief: the one visual of each part, with its data file | `docs/state/c996/designer_brief.md` | not started |
| Page | For Samuel | `docs/reviews/review-2026-12-23-thesis-best.md` | not started |

## Decisions made without a person

| UTC | Decision | Why |
|---|---|---|
| 08:52 | The merge's one conflict, `docs/state/landing_request_window1.md`: both sides kept, chain 980's section then chain 975's under its own heading | Each side added a section at the same place; this branch lands nothing |
| 08:55 | The niche is next-generation geothermal in the United States (enhanced, closed-loop and superhot rock, and the companies whose product such projects need), not all of geothermal power | The prompt's first fault of the LNG report is that it has no startup to back. Conventional hydrothermal plants are owned by listed and fund-owned companies; the venture money of the last five years went to the new well designs and their suppliers. The incumbents and the buyers stay in the thesis as its market |
| 08:55 | A startup's profile cells (place, founded, founders, problem, solution, people, raised, rounds) are kept in this chain's own files under `docs/state/c996/store/`, in a form of their own, checked by `docs/state/c996/cells_check.py` and by a second reader | The store's form (`warehouse/thesis/fill.py`) has no such cells, and this chain may change no file under `warehouse/`. The checker reads `fill.py` and `read_page.py` and holds the same rules: a primary page, the page's own words, every figure of the value in those words |
| 08:55 | Every agent that reads the web reads a host's terms before its second page and keeps a hosts table with a terms column | The prompt: no source whose terms bar automated readers. `read_page.py` obeys robots files and the list of licensed vendors; a company's own terms it cannot know |
| 08:56 | The readers of part C may check up to ten rows on the web | An investor's first act on a company list is to look one company up; chain 995's investors had no web and its solo readers had thirty searches. Ten is enough to catch a stale round and leaves the shared allowance for the gatherers |
| 09:22 | A fourth gatherer was added, to find companies through investors' own portfolio pages and agency award lists, and to fill gaps of four companies | The first three reached 24 companies, several thin, because all three newswires and six company sites are closed to the reader; the prompt asks for twenty startups or more where they exist |
| 09:29 | No page on a host whose terms bar automated readers, or whose robots file shuts the reader out, is cited in the thesis, the older store's sources included (`docs/state/c996/hosts_closed.md`); a cell that rests on one is dropped in the join | The prompt: no source whose terms bar automated readers. The old store's 20 sources on thinkgeoenergy.com and its sources on quaise.com, cthermal.com, mazamaenergy.com and elementalimpact.com were gathered without reading terms. What becomes of them in the store is Samuel's to rule; this chain cites none |
| 09:33 | A round may rest on two pages (the dated page, and a second primary page that names the investors), both shown to the second reader | Several rounds were told on a dated page with no investors and on an investor's undated page with them; the check's rule that the year stand on the page had kept them out |
| 09:39 | A cell marked wrong is written again once by a mender and marked by another second reader; refused a second time, it stays out | The course's rule (chain 975: twice at most); four of the 31 mended cells were refused again and are out |
| 09:54 | One writer writes the whole thesis, cards included | One voice and one set of sums; the cost is a long single run (about 90 minutes asked) |

## Steps

| UTC | Session | Step |
|---|---|---|
| 08:50 | 40000 | Start. Sessions 40000 to 40999 free (no commit, report or state file names one). `git fetch`; worktree `erw-c996` and branch `wip/c996-thesis-best` from `origin/wip/c995-judgment` (ea4da3a8d5); `origin/wip/c975-thesis-store` (2ed7bd480b) merged, one conflict settled as above (a59c791218) |
| 08:57 | 40001 | The briefs for part A and for the gatherers, the cell checker, the push script and this note |
| 09:04 | 40002 | Four agents started: part A and the gatherers g1, g2 and g3. The second reader's brief and the investors' reading brief written |
| 09:06 | 40003 | The writer's brief (`docs/state/c996/writer_brief.md`) and `store_build.py`, which joins the checked cells and gives each page a source id from S201 |
| 09:11 | 40004 | Part A done: `a_thesis_form.md` (eight theses, five rules for ours) and `a_notes.md`. Three things not meant, for the page's head: `read_page.py` does not apply a crawl delay that stands before the first user-agent line of a robots file (obvious.com asks 10 seconds; the first two requests there may have been closer); on primary.vc the first page read was the thesis itself and its terms, read second, bar automated readers (nothing of it was used); and whether describing the form of pages whose terms limit use to personal information is within those terms is Samuel's to rule |
| 09:38 | 40008 | The gather is in: four fills, 29 companies, 250 cells, every fill clean by the check (`store/g1_fill.json` to `g4_fill.json`, notes beside them). Second readers on g1, g2 and g3: 194 right, 15 wrong, none not found (`*_marks.json`, `*_checked.json`). A second reader on g4 and a mender of the 15 refused cells started. Found by reading terms: six company sites, a trade site the old store cites 20 times and all three newswires are closed to the reader (`docs/state/c996/hosts_closed.md`); the thesis cites none of them. Lapses the gatherers reported, for the page's head: before a caution sent at 09:12, several commands asked two or more pages of one host within seconds; two first pages (quaise.com, mazamaenergy.com) were read in the same command as the terms that bar them (nothing of either is used) |
| 09:54 | 40011 | Second readers on g4 (38 right, 3 wrong) and on the mender's 31 cells (27 right, 4 wrong, left out). `store_build.py` joined the five checked files into `store/startups_checked.md` and `.json`: 29 companies, 177 profile cells, 62 rounds, 103 pages with source ids S201 to S303. The writer started under `writer_brief.md`, with the list of closed hosts |
| 10:34 | 40013 | Version 1 of the thesis written by one writer in 37 minutes (294 thousand tokens): `thesis/geothermal_thesis_v1.md`, 16 pages, 10,703 words before the references, 29 cards, 134 sources, 20 data files, `sums.py` (exit 0, 25 sums). Checked here: no em dash, no closed host cited. The writer added 14 facts from pages it opened itself (Fervo's price a share by round from its prospectus, its shares outstanding, two closes of its stock): listed in `thesis/v1_added.md` for a second reader. The editor's brief and the brief of the second reader of added facts written. Three readers of pass 1 and the second reader r6 started at 10:34 |
| 10:43 | 40014 | Pass 1 read: the seed climate investor 5.5 ("yes if": USD 500 to 1,500 a report with the fixes), the growth infrastructure investor 5.5 ("yes if": USD 1,500 to 3,000 as it stands), the market-map analyst 5.5 ("yes if": USD 500 to 1,500 with its files). All three reworked the sums and every sum stood. What all three name: rounds and investors that stand on pages open to us were not gathered (Quidnet's Series B of 2020, Eavor's round of 2023, Fervo's Series A to C, GA Drilling's undated round, Darcy's), so the totals and the table of investors cannot be quoted; the press reports larger sums that the house rule keeps out; companies a reader expects are absent with no line why; and the argument stops short (no value of Fervo after each round, no yield net of cost and credit, no chain of beliefs for a first check into a supplier). The second reader of the writer's 14 added facts: 10 right, 3 wrong in wording (the split's day, the offering's day, a warrant since exercised), 1 on a data vendor's page. Four gatherers started at 10:43 for version 2: g5 (rounds of the 29), g6 (companies left out), g7 (Fervo's four filings, by the facts brief), g8 (well tests, what a well costs, the loan, founders' earlier work, exits) |
