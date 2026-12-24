# The Thesis Builder pages, for Samuel (chain 1002, 24 December 2026)

Energy Research Warehouse (ERW). Everything is on the branch `wip/c1002-thesis-look`. **Nothing is landed, and no page a visitor can open has changed.** Your pick decides
what lands. Kept current while the chain runs; the last lines say when it was last true.

## What there is

| Page | Address on a local build, with the internal cookie | Still |
|---|---|---|
| The landing page | `/thesis` | `design-2026-12-24/stills/landing/` |
| US LNG export terminals, nine pages | `/thesis/us-lng-export-terminals` | `design-2026-12-24/stills/pass5/` |
| Next-generation geothermal, fifteen pages, in draft | `/thesis/next-generation-geothermal` | `design-2026-12-24/stills/geothermal/` |
| Fifteen tool pages in the same look | `/design/look/ev` and fourteen more | `design-2026-12-24/look_pages.md` |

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
3. **Which thesis leads.** LNG is finished; geothermal is the better fit for a venture investor (33 companies, their rounds, a first check) and is still a draft.
4. **The geothermal facts.** The pages stand on version 2 of the text. Version 3 mixes in figures only the press reported, which waits for your ruling.
5. **A short seller's claim about Fervo** (a pilot well losing heat) is on the wells page as a claim, with the seller's short position said beside it. Keep, or leave out.
6. **"We take no side and recommend nothing"** stands under the words "investment thesis". A venture reader asked for a view, twice. The text of the thesis takes none.
7. **Source numbers run past the count** (to 339 for 144 sources), because a dropped source keeps its number. Renumbering when a thesis is finished would end it.
8. **The niches on offer** come from the tool's own list (`site/lib/thesis/niche.ts`): software-heavy, and with no battery niche under Storage.

## What is weak, said plainly

- No map: no table or source gives a plant's coordinates, only its state, so none was drawn.
- No picture of anything but drawings. A newspaper would have a photograph; we hold no rights to one.
- The belief tables read as tables. The words are the thesis's own, so a better page needs a better text.
- LNG's T4 mark opens EIA's page of volumes and not of prices; its T8 link asks for a key.
