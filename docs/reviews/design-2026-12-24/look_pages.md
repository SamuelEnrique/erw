# The newspaper's masthead, type and chart frame on fifteen tool pages (chain 1002, part D, 24 December 2026)

Energy Research Warehouse (ERW). Fifteen tool pages in the look of the Thesis Builder pages, as preview routes under `/design/look/`. **Nothing here
is landed and no real page is changed.** Each route calls the real page, so its figures, choices and faults are the real page's; only the
frame around it differs. The routes are in review like every other page: a visitor sees the in-review page.

What was wanted first was the masthead, the colophon and the chart frame of the branch `wip/c1001-front`. That branch was not on GitHub at any look
(every few minutes from 09:00 UTC), so they are built here from the words of the chain's prompt, in `site/components/news/News.tsx` (masthead, kicker, frame
of a drawing, colophon), `Look.tsx` and `look.css` (what a tool page needs besides). If c1001 has its own, only those three files change.

## What the look changes on every page

- The bar of six menus is a masthead: the name of the paper, one line under it, and one row of the fifteen tools with a rule above and below. On a
  phone the row slides under the finger, and the page starts about as high as before.
- Titles are in the serif at the size of a headline; the first paragraph is set as a deck. The page is 1,240 pixels wide and centered, where most tools stop at about 990.
- No tinted boxes. The inputs stand on white under a rule; fields are a line to write on.
- One meaning for a button: what is chosen, and the one thing to press, is white on ink. Red is left for the data.
- Links are ink with a rule under them, not red.
- A drawing has a rule above it, its title, what is measured, and its source under it.
- The page ends in a colophon: what the numbers are read from, and what the page is set in.

## Page by page

Each still shows the real page, the look, the real page on a phone, the look on a phone. "Ready" is the launch audit's word of 22 December.

| Page | Preview | The audit says | What the look does to it, and what it does not mend | Still |
|---|---|---|---|---|
| Should your family get an EV? | `/design/look/ev` | Ready now | The verdict and the chart of costs stand first at the width of the page. The page's words still say "a small square" and "on the left", which binds the drawing | `stills/look/ev.jpg` |
| Research | `/design/look/research` | With mends | The day's finding reads as a story with a headline. Its chart draws itself on arrival, so a still can catch it half drawn | `stills/look/research.jpg` |
| Ask | `/design/look/ask` | With mends | One field on a rule. It still cannot answer before the model key opens again | `stills/look/ask.jpg` |
| The grid | `/design/look/grid` | With mends | The figures are set in a ruled row | `stills/look/grid.jpg` |
| What a datacenter pays | `/design/look/datacenters` | With mends | The inputs lose their box. The sideways scroll of the real page on a phone is gone here (below) | `stills/look/datacenters.jpg` |
| What a battery earns | `/design/look/batteries` | With mends | The three headline figures become the largest thing after the title | `stills/look/batteries.jpg` |
| What a generator earns | `/design/look/generators` | With mends | As the battery's. On a phone the choices still come before the answer | `stills/look/generators.jpg` |
| Price board | `/design/look/prices` | With mends | The list of tables and licenses that opens the real page is at the foot, so prices are the first thing seen. Prices of a held grid are covered in the still, not on the page | `stills/look/prices.jpg` |
| Storage | `/design/look/storage` | With mends | Frame and type only | `stills/look/storage.jpg` |
| Curtailment | `/design/look/curtailment` | With mends | Frame and type. The dates under the daily chart still print over each other, and a phone meets the choices first | `stills/look/curtailment.jpg` |
| The queue | `/design/look/queue` | With mends | Frame and type. A phone meets the choices first | `stills/look/queue.jpg` |
| Policy | `/design/look/policy` | With mends | It opens, like the real page, on the one view that may not be shown: the look cannot help an empty page | `stills/look/policy.jpg` |
| Project map | `/design/look/map` | With mends | Frame and type around the same map | `stills/look/map.jpg` |
| Companies | `/design/look/companies` | With mends | The table is ruled, with no box | `stills/look/companies.jpg` |
| The home battery game | `/design/look/home-battery` | With mends | Frame and type; the game is untouched | `stills/look/home-battery.jpg` |

## Checked

All fifteen answer 200 at 1440 and at 390, with one main heading each and nothing that scrolls the page sideways, by `runs/c1002/filmpages.sh` at 12:26 to 12:30 UTC.

## Found on the real pages while doing this

1. **`/cost-of-power` scrolls sideways on a phone.** Cause: the table a screen reader uses for the year bars is 488 pixels wide and placed from the page and not from its figure. One rule, `position: relative` on the figure, ends it.
2. On a phone the generators, curtailment and queue pages put a screen or more of choices before the first answer.
3. `/policy` opens on a view whose license is held. Opening on "What changed this week" would fill it.
4. The price board's first paragraph on a phone is 26 lines of table names.

## For Samuel

1. Is this the frame for the tools, or only for the Thesis Builder and the front page?
2. The row of fifteen tools replaces six menus that lead to more pages than these. If the look lands, the others need a home: a page of contents, or a last item, "All pages".
3. Which page goes first. My order: the EV page (ready now), the price board, the battery.
