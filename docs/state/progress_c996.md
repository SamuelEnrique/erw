# Chain 996 progress (lab-desktop, one window, sessions 40000 to 40999)

The goal: Samuel's word of 22 December 2026 on the LNG report: "Improve this. Take it as far as it can possibly go."
One investment thesis, on geothermal, as far as it can be taken in three passes at most; then a page for Samuel, and
stop. Branch `wip/c996-thesis-best` only, worktree `erw-c996`, from `origin/wip/c995-judgment` with
`origin/wip/c975-thesis-store` merged in. Nothing lands. No file under `site/` or `warehouse/` is changed. No npm
install, no build. Model spend: USD 0 (no model API; the gatherers, the writer and the readers are agents of this
session). To push: `bash docs/state/c996/push.sh` from the worktree's root (held_public over `docs/` first).

**If this window stops here:** (08:57 UTC, 24 December) Nothing of the thesis is written yet. The worktree, the
merge, the briefs (`docs/state/c996/gather_brief.md`, `form_brief.md`) and the cell checker
(`docs/state/c996/cells_check.py`) exist. Next: start the four agents of the table below (part A and three
gatherers), in the foreground, in one message. An agent that was running when the window stopped has committed
nothing: its file, if it finished, is under `docs/state/c996/` and may be committed as it stands.

## The parts

| Part | What | Where it ends | State |
|---|---|---|---|
| A | Five to eight published theses of venture firms read for their form; one page on what a thesis has that a market report lacks | `docs/state/c996/a_thesis_form.md` | not started |
| B | The geothermal thesis: the niche on one page, trends with chart data, capital, the firms that fund it, twenty startups or more with profiles, incumbents and buyers, what an investor would have to believe, what is not known, references | `docs/state/c996/thesis/` | not started |
| C | Three passes at most; after each, a seed climate investor, a growth infrastructure investor and a market-map analyst, each alone | `docs/state/c996/readers/` | not started |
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

## Steps

| UTC | Session | Step |
|---|---|---|
| 08:50 | 40000 | Start. Sessions 40000 to 40999 free (no commit, report or state file names one). `git fetch`; worktree `erw-c996` and branch `wip/c996-thesis-best` from `origin/wip/c995-judgment` (ea4da3a8d5); `origin/wip/c975-thesis-store` (2ed7bd480b) merged, one conflict settled as above (a59c791218) |
| 08:57 | 40001 | The briefs for part A and for the gatherers, the cell checker, the push script and this note |
