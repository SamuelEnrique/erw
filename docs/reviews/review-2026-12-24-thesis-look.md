# The Thesis Builder pages, for Samuel (chain 1002, 24 December 2026)

Energy Research Warehouse (ERW). Everything is on the branch `wip/c1002-thesis-look`. **Nothing is landed, and no page a visitor can open has changed.** Your pick decides
what lands. Kept current while the chain runs; the last lines say when it was last true.

## What there is

| Page | Address on a local build, with the internal cookie | Still |
|---|---|---|
| The landing page | `/thesis` | `design-2026-12-24/stills/landing/pass7.jpg` |
| US LNG export terminals, nine pages | `/thesis/us-lng-export-terminals` | `design-2026-12-24/stills/pass7-desk.jpg`, `pass7-phone.jpg` |
| Next-generation geothermal, seventeen pages, in draft | `/thesis/next-generation-geothermal` | `design-2026-12-24/stills/geothermal/pass8-*.jpg` |
| Fifteen tool pages in the same look | `/design/look/ev` and fourteen more | `design-2026-12-24/stills/look-latest/`, one a page, real page beside the look; the account is `design-2026-12-24/look_pages.md` |

What the last readers gave each, out of ten, every one a fresh reader who saw only the stills:

| | Venture partner | Design director, desk and phone | "What looks machine-made" |
|---|---|---|---|
| LNG report | 7.5 | 8.0 and 7.5 | 7.5 |
| Landing page | 7.5 | 8.4 and 7.3 | 7.5 |
| Geothermal | 7 | 8 and 7.8 | 7.5 |
| Tool pages, first read | 6.5 | 7 and 5.5 | 6 |
| Tool pages, second read, mended again since | 7 | 7 and 6 | 6.5 |

How it got there, pass by pass, with what the readers said and what was mended: `design-2026-12-24/thesis_passes.md`.

## To see it

```
git fetch origin && git worktree add ../erw-look origin/wip/c1002-thesis-look
cd ../erw-look/site && npm ci && npm run build && npm start
```

Copy `site/.env.local` from your main copy first, or the live figures of the tool pages read "not read". Then open `/internal/unlock` once.

## What changed, in five lines

1. The tabs of prose and tables are composed pages. Each says its finding in the headline and proves it in the drawing under it.
2. One law of color. LNG: black runs, red is being built or is what the headline is about, an outline is only planned or not published. Geothermal: black runs, red is Fervo.
3. Every figure on the pages is held by a test to the thesis's own text, or is a sum of figures in it, marked with a dagger.
4. A raised number opens its source. No download, no print layout, no copy button: view only, as you ruled.
5. The landing page follows one figure, 18.78, back to the two rows of public data it was worked out from.

## What needs your word

1. **Which of this lands, and in what order.** My order: the LNG report's pages, the landing page, then the EV page as the first tool in the look. The geothermal thesis when chain 996 has finished it.
2. **Who signs it, and how a reader answers.** The landing page has no name, no contact line and no way to ask for a thesis. The venture reader missed all three on every pass. I invented none.
3. **Which thesis leads.** LNG is finished; geothermal is the better fit for a venture investor (36 companies, their rounds, a first check, a return a reader can work out) and is still a draft.
4. **The geothermal facts.** The pages stand on version 3 of chain 996's text, which shows what only the press reported beside the rest, marked (an R number, an outline in a drawing) and in
   no total. That departs from the course's rule and waits for your ruling. If it is no, three things go: the two outlined bars and the Tonga line on First check, Endurance Energy's row, and the press sum on Capital.
   Chain 996 also listed fourteen faults it did not mend in that text. The ones that stood on these pages are corrected here (`thesis_passes.md`, "The geothermal thesis, pass 6"); **the tab Full text still has all fourteen**, so it
   should not be shown outside until its editor has been through it. Two more stay in the pages' totals: a round of USD 40 million at Dandelion Energy is on an open page and not counted, and the list of sixteen on First check
   leaves out four companies that would fit its words.
5. **A short seller's claim about Fervo** (a pilot well losing heat) is on the wells page as a claim, with the seller's short position said beside it. Keep, or leave out.
6. **"We take no side and recommend nothing"** stands under the words "investment thesis". A venture reader asked for a view, twice. The text of the thesis takes none.
7. **Source numbers run past the count** (to 339 for 144 sources), because a dropped source keeps its number. Renumbering when a thesis is finished would end it.
8. **The niches on offer** come from the tool's own list (`site/lib/thesis/niche.ts`): software-heavy, and with no battery niche under Storage.

9. **What a check returns.** Three readers asked what must be true for a share or a check to pay. The pages stop at the plant: a reader can move six terms of one kilowatt's return (and the tax credit) and see it worked out again.
   Going further is a view, and the thesis takes none.

## What is weak, said plainly

- No map: no table or source gives a plant's coordinates, only its state, so none was drawn.
- No picture of anything but drawings. A newspaper would have a photograph; we hold no rights to one.
- The belief tables read as tables. The words are the thesis's own, so a better page needs a better text.
- On the geothermal pages Ormat's debt is not counted, because no checked row gives it. The page says so.
- LNG's T4 mark opens EIA's page of volumes and not of prices; its T8 link asks for a key.
