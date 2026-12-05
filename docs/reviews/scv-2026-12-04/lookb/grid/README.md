# Look B on the Grid tool (/grid)

Chain 800, desktop window 1, sessions 13090 to 13096, 5 December 2026. Branch `wip/c800-grid`, with origin/main merged
at its start. This folder holds the Grid tool before and after, at 1280 and 390 px, as a reviewer sees it: a local
build served with the reviewer link on for a local test token (port 3895). Production was not opened. Every page stays
in review; `site/lib/release.ts` is not changed.

Each picture is `<page>_<width>_<before|after>.png` (the first screen) and `..._full.png` (the whole page, cut at
8,000 px). The pages: the Lower 48 and ERCOT on each of the four view tabs (Network, Mix, Clean, Gravity), ERCOT's Mix
tab on "Stress" and "Supply", CAISO's Mix tab, the region Texas, and `/grid/caiso/alerts`. The pictures were reduced to a
256-colour palette (46 MB to 16 MB), before and after alike.

## Visible words, before and after

Words a reader sees on the page's main column as it opens (closed Folds and hover tips not counted).

| Page | 1280 before | 1280 after | 390 before | 390 after |
|---|---:|---:|---:|---:|
| `/grid` (Lower 48, Mix) | 1,423 | 941 | 1,418 | 936 |
| `/grid?view=clean` | 1,562 | 1,133 | 1,547 | 1,118 |
| `/grid?view=network` | 1,089 | 756 | 1,083 | 756 |
| `/grid?view=gravity` | 1,454 | 950 | 1,454 | 950 |
| `/grid?grid=ercot` (Mix) | 2,841 | 2,119 | 2,830 | 2,108 |
| `/grid?grid=ercot&view=clean` | 1,712 | 1,317 | 1,695 | 1,300 |
| `/grid?grid=ercot&view=network` | 1,380 | 1,109 | 1,374 | 1,109 |
| `/grid?grid=ercot&view=gravity` | 1,914 | 1,375 | 1,911 | 1,372 |
| `/grid?grid=ercot&mix=stress` | 3,080 | 2,299 | 3,074 | 2,293 |
| `/grid?grid=ercot&mix=supply` | 2,734 | 1,998 | 2,713 | 1,977 |
| `/grid?grid=caiso` (Mix) | 4,143 | 3,071 | 4,141 | 3,069 |
| `/grid?region=tex` | 790 | 612 | 775 | 597 |
| `/grid/caiso/alerts` | 20 | 2,398 | 20 | 2,398 |

- The alerts page's before count is of an empty page: the before build prerendered it without the site's environment,
  so its reads failed. The after build had it; its count is not a comparison.
- No page scrolls sideways at either width, before or after.

## What changed

Samuel's rulings of 4 December 2026 decide the battery rows: batteries are out of anything a reviewer reaches; a grid's
own totals that include batteries stay whole; the storage group is folded into "Other" for a reviewer (LA15); the
choice is made on the server, so what a reviewer is not drawn is not in the page's payload. The internal view is drawn as
it was.

- Mix tab, the latest hour and yesterday's block: the storage group's megawatts are added to "Other" in every bar, share,
  key and table for a reviewer (`site/lib/reviewerfuels.ts`), so each still sums to the grid's total; the rows EIA names
  battery or storage are summed into "other" (LA15, LA16). The storage words of the notes are the internal view's (LA17).
- Mix views: Day and the region Mix tabs fold the mix files' storage source into Other (LA18); Stress leaves out the
  storage rows and the battery fleet's four columns for a reviewer (LA13, LA18); Supply leaves out the storage and "Hydro
  and storage" capacity rows and layers (LA14); Clean's table of the grids draws the open grids only, titled "The grids
  open here" (LA12). The forecast tip no longer names a session (LA24).
- The interconnection queue's "storage" kind is the internal view's (found by the payload check's new rule; the table
  has no total).
- The Clean tab's source line for CAISO reads "EIA's hourly CO2 estimates over CAISO's own supply, imports excluded"
  for a reviewer (LA19).
- Look B: every grey paragraph of the four tabs is now a Fold under its table or chart, a hover tip beside its title, or a
  line in ink; nothing was cut (the words are word for word in the Fold or tip). The Clean tab (LA38), the Mix tab's
  notes (LA35, LA36, LA37, LA39, LA42), the reliability notes and CAISO's withheld-mix evidence, now one tip (LA41), the
  Network and Gravity notes (LA61, `site/components/grid/GridNote.tsx`).
- Lines held to the 68-character measure: LA43, LA44, LA45, LA46, LA47, LA62, LA63, LA64.
- "Right now: demand" over the daily table's older hour is titled "Today so far: demand" (LA32); a peak whose local day
  differs from its UTC day names the local day (LA33); the carbon read reaches back a week, so the Clean tab and the Mix
  tab name the same latest hour (LA30); a year not yet whole is titled to its last month, "2026 to October" (LA31).
- On the Lower 48 the Mix view's title names the grids it opens on, "ERCOT (the Lower 48 is not a grid of this view)",
  where a paragraph said it; the paragraph's words are the title's tip (LA40).
- Gravity tab: the seven grids' exchange is read once (the network's own read, kept an hour) and written with one sign,
  as a net import, in both tables (LA57). The count of what the shape leaves out is computed from the snapshot, "the
  other 55 authorities and 8 neighbours abroad", in the note and the key; the exchange's line says "operators of the
  network" (LA58).
- A region's list of authorities counts and links only those drawn in the network, and names the others (LA56).
- `/grid/caiso/alerts`: the answer's two lines held to the measure (LA64); the models' note in ink (LA60); the Decisions
  fold's written figures are tested against `flex_alert_model` and `flex_alert_effects` (LA59).

## Checks

- `site/scripts/check-reviewer-payload.mjs --port 3894`: passed, 594 pages, 4 ways each, 0 failures; 37 of 37 typed
  addresses as they should be. Its new rule (session 13096): a Grid tool page that shows a battery or storage word in its
  body to a reviewer fails; the first run found the queue's storage row on the three open grids' Mix tabs, mended here.
- `CHECK_VALUES_PAGES=/grid site/scripts/check-values.mjs http://localhost:3895`: 1,189 of 1,193 values match Supabase.
  The 4 that do not are the held grids' latest-day generation (`/grid/pjm`, `/grid/nyiso`, `/grid/isone`, `/grid/miso`,
  internal view only): the page's sum for 2026-12-04 is about a sixth of the table's (PJM 396,397 against 2,298,918
  MWh), as if its read held only the day's last hours. The read and the key are not changed by this branch (the
  internal view's Mix tab draws them as main does); not mine, left for the Grid's owner.
