# The Thesis Builder pages, for Samuel (chain 1002, 24 and 25 December 2026)

Energy Research Warehouse (ERW). Everything is on the branch `wip/c1002-thesis-look`. **Nothing is landed, and no page a visitor can open has changed.** Your pick decides what lands. The last lines say when this page was last true.

**30 December (chain 1012, the lab desktop):** you said you cannot judge a design from stills and want to click through real pages. The branch now holds main as of 30 December, 13:40 UTC, the full build passes, and the pages are made ready for the landing desk to put on the live site as pages in review: nothing a visitor can open, in no menu, kept from search engines. When they are landed, open `/internal/unlock` on the live site once and then the addresses in the table below. Whether the desk may land them is the first line of `docs/state/progress_c1002.md` on this branch. The LNG pages were read once more, across pages, and mended.

**The new look replaces nothing, so two addresses moved.** `/thesis` and `/thesis/us-lng-export-terminals` are pages main already draws, and the desk lands only what replaces nothing. They draw as before. The new front page is `/thesis/paper`, and the LNG report in the new look is `/thesis/paper/us-lng-export-terminals`; you can open the old and the new side by side. Geothermal and AI power keep their addresses, which are new. When you pick the look, moving it onto the two old addresses is a small change, and it is yours to order.

**The five steps you set on 25 December:** AI power is drawn, all twenty pages; geothermal stands on version 7; the theses and the fifteen tools carry the front page's own head, foot and type as they stood at its pass 48; the reads of AI power are below; every page has a still.

## What there is

| Page | Address on a local build, with the internal cookie | Stills, desk beside phone |
|---|---|---|
| The landing page, now with three theses | `/thesis/paper` (it opens `/thesis?look=paper`; until 30 December it stood at `/thesis`) | `design-2026-12-25/stills/landing/` |
| US LNG export terminals, nine pages, finished | `/thesis/paper/us-lng-export-terminals` (until 30 December at `/thesis/us-lng-export-terminals`) | `design-2026-12-25/stills/lng/` |
| Next-generation geothermal, 22 pages, draft | `/thesis/next-generation-geothermal` | `design-2026-12-25/stills/geothermal/` |
| **On-site power for AI datacenters, 20 pages, draft, new** | `/thesis/on-site-power-for-ai-datacenters` | `design-2026-12-25/stills/aipower/` |
| Fifteen tool pages in the same look | `/design/look/ev` and fourteen more | `design-2026-12-25/stills/tools/`; the account is `design-2026-12-24/look_pages.md` |

A still is cut where a page runs very long. The one page of each thesis without a still is Full text, which is only text.

What the readers gave, out of ten. Every one is a fresh reader who saw only the stills, and the pages were mended after each read, so nobody has scored the last version of anything.

| | Read | Venture partner | Design director, desk and phone | "What looks machine-made" |
|---|---|---|---|---|
| **AI power** | pass 1, 25 December | 7 | 7.5 and 6.5 | 6 |
| **AI power** | pass 2 | 7 | 7.5 and 6.5 | 7 |
| **AI power** | pass 3 | 7.5 | 8 and 7 | 7.5 |
| **AI power** | pass 4, the last | 7.5 | 8 and 7 | 7.5 |
| Landing page | pass 7, 24 December | 7 | 8.5 and 8 | 8 |
| LNG report | pass 7, 24 December | 7.5 | 8.5 and 8 | 7.5 |
| **LNG report, every page against the others and the full text** | 30 December (chain 1012) | 6 | 7, desk only | 6 |
| Geothermal, on the older draft | pass 10, 24 December | 6.5 | 7.5 and 7 | 6.5 |
| Tool pages | fourth read, 24 December | 7 (third read) | 7.5 and 6.5 | 7 |

**LNG is still the page to show.** Geothermal has not been read since version 7 went in: the text itself scored 6, 6.5 and 6.5 from chain 996's three strangers.

**The 30 December read of LNG is lower, and it is the harder test.** Its readers held each sentence against the other eight pages and the thesis's own text, where the earlier ones saw stills of a page. They found every sum and drawn length right, and words kinder than the tables: two different trios of plants under one headline, the fee on unsold LNG given as its best case, "five newcomers" that included an owner of a running plant, "under USD 7" that holds only from March. Those and fifty more places are mended (`thesis_passes.md`, the last section) and unread since. The LNG stills in `design-2026-12-25/stills/lng/` are older than these words: read the pages themselves.

Pass by pass, with what the readers said and what was mended: `design-2026-12-24/thesis_passes.md`.

## To see it

```
git fetch origin && git worktree add ../erw-look origin/wip/c1002-thesis-look
cd ../erw-look/site && npm ci && npm run build && npm start
```

Copy `site/.env.local` from your main copy first, or the live figures of the tool pages read "not read". Then open `/internal/unlock` once.

## What changed, in five lines

1. The tabs of prose and tables are composed pages. Each says its finding in the headline and proves it in the drawing under it.
2. One law of color. Black runs, is signed or is closed; red is only what the headline is about; gray is context; an outline is not firm.
3. Every figure is held by a test to the thesis's own text, or is a sum of figures in it, marked with a dagger.
4. A raised number opens its source. No download, no print layout, no copy button: view only, as you ruled.
5. On AI power's Return page and on geothermal's a reader can move the terms and see the return worked out again. It opens on the thesis's own case, and a test holds the sum to all its cases.

## What needs your word

1. **Which of this lands, and in what order.** My order: LNG, the landing page, then the EV page as the first tool in the look. AI power next, when its text has had its editor.
2. **Who signs it, and how a reader answers.** The landing page has no name of its own, no contact line and no way to ask for a thesis. I invented none.
3. **No view.** No thesis tells anyone what to back. On all three it is the first thing an investor asks for, and the text's own strangers said the same to chains 996 and 998. Adding a view is yours to decide.
4. **The tab Full text on AI power has lines now known to be wrong:** no word of the inspections of Puerto Rico's used turbines, twelve dated promises for eleven, Stateline's customer, two rounds, and two sources whose sites are now closed to us (STL Partners, AirComply). The drawn pages have them right. I left the text as it was written. Do not show that tab outside until it is mended, or say to take it off.
5. **Chain 998's own questions** stand in its page (`review-2026-12-24-thesis-aipower.md` on `origin/wip/c998-thesis-aipower`): the line drawn at STL Partners, firms that limit reuse of their words, and which form goes on. It would go on with these pages.
6. **Geothermal's Nevada record.** The state's monthly record of Fervo's pilot well would settle whether it is cooling. Its site refuses software, so a person has to open it.
7. **What only the press reported** on geothermal is shown apart and in no total. That departs from the course's rule and waits for your ruling.
8. **A short seller's claim about Fervo** is on the wells page as a claim, with the seller's short position beside it. Keep, or leave out.
9. **Headlines that begin with a count.** The last reader who looked for a machine's hand found eleven of AI power's nineteen open that way ("Of 34 young firms, seven"), and would say the finding first. I left them: they are the thesis's findings and the change is a matter of voice.
10. **Source numbers run past the count,** because a dropped source keeps its number. AI power now says so on its Sources page. Renumbering when a thesis is finished would end it.
11. **The tools' own faults that the frame cannot reach** are in `look_pages.md`: Curtailment's months 90 pixels wide on a phone, the queue's phone charts without a unit, Research's first chart empty until it draws itself, workshop words on the page.
12. **LNG's headline "lenders pay two thirds"** (30 December, the venture partner's first find). The 68% is the thesis's sum over three decisions, and one of the three costs is a loan doubled; USD 800 million of one owner's equity is itself borrowed. Both are now said under the drawing. Keep the headline, or say "about two thirds of what is known".
13. **LNG's "eight of the ten issues replaced older debt"** has a table that does not say which eight. The thesis gives only the count.
14. **The law of colour is broken in nine places on LNG** by the design director's reading (black for openings still to come, an outline for the later years of signed contracts, red on all six beliefs). Listed in `readers/p8_director.md`, find 7; not changed, because a changed drawing would have gone to the desk unread.

## Choices made without you

- **AI power's words were edited, not only drawn.** About a hundred lines that sounded like a program ("told", "by its page", "not to be added") were rewritten, companies are "it" and not "he", and headlines that said more than their drawings were corrected: the first page's now keeps the Ohio plant and the landlord's apart, and Afterwards' takes only the machines of a known size (USD 0.75 to 0.98 million a megawatt; the 1.73 is a price for "over 66 MW", so at most). No figure of the thesis was changed; two counts were corrected to what the evidence says ("put back" and not "late" for five promises none of which had passed its first date; about 990 MW unsold at two sellers and not 500 at one). Boom, whose one order the press reports ended, was moved from Sold to Prototype. The scripts that did it are in `docs/state/c1002/tools/window1/`, so chain 998's editor can take the same words.
- Its Sources page lists 266: the pages' own 250, and the lines that only the full text cites, so that every mark opens one.
- Geothermal's figure files are named by their captions in Full text, because the pages draw them.
- Geothermal's headline says the federal loan's payment is covered 1.10 times in its weakest first year. On the operating cost of today's plants the same sum gives 0.72. That figure is only in the table that opens under the drawing; the headline is the thesis's own.
- The tool pages keep the front page's sections, with a line of that section's tools under them.

## What is weak, said plainly

- No map: no table or source gives a plant's coordinates, only its state, so none was drawn.
- No picture of anything but drawings. We hold no rights to a photograph.
- Most pages open in one form: headline, paragraph, rule, chart. A reader sees the mold by the sixth.
- AI power's readers asked for three things the thesis has no figure for: the return after new engine cores, the wait of a plant that must build its own pipeline, and a second plant's return beside Socrates South's. The pages say what is left out.
- Figures of AI power's text that a reader doubted are drawn as the thesis has them; they are listed under each pass in `thesis_passes.md`.
- LNG's T4 mark opens EIA's page of volumes and not of prices; its T8 link asks for a key.
- There is no "Hallmark" tool on this machine. That audit was done by hand.

## What was run

- The three test files of these pages, the scoped type check, and `paper_check.mjs` in a browser on all three theses at 1440 and 390: all pass.
- **The full site build has not passed on the last version.** It was run once at 00:15 UTC on 26 December: the code compiled, and the build's own type check then ran out of the 2.6 GB of memory it was given on this laptop. No fault in a page was reported. The full build last passed on 24 December, before AI power was drawn. Run `npm run build` on another machine before anything lands.
- The whole test suite was not run.

The three lines above are as they stood on 26 December. On 30 December, on the lab desktop, with main of 29 December merged in:

- **The full site build passes** (11:52 UTC, exit 0, 959 pages, its own type check included), through the build lock. The type check alone passes.
- `paper_check.mjs` passes in a browser on all three theses at 1440 and 390, and `choices_check.mjs` on the tool pages.
- **The whole test suite was run** (15,702 tests). It found two faults of this branch, both mended: the AI power route was in no list of the test that sorts pages by what they read, and the fifteen tool pages wrote their keep-away tag in the older way. Seventeen other tests fail in the folder the branch is built in and fail the same on main's own tree there; they are listed in the progress file.
- `warehouse/held_public.py` finds nothing new in what the branch would publish.
- The last gate on the last commit, and whether the desk may land, is the first line of `docs/state/progress_c1002.md`.

Last true: 30 December 2026, 12:58 UTC (30 December, before five in the morning, in California). Before that: 26 December 2026, 00:23 UTC.
