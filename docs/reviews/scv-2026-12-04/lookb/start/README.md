# Look B on /start

Chain 800, desktop window 1, sessions 13030 to 13039, 5 December 2026. Samuel chose look B on 5 December 2026. This
folder holds `/start` before and after it, at 1280 and 390 px, as a reviewer sees it (a local build, the reviewer link
on for a local test token; production not opened). Branch `wip/c800-start`, from `origin/wip/w2-c800-L20`. The page
stays in review.

| Picture | Before (the base, built here) | After (the branch) |
|---|---|---|
| 1280 px, first screen | `start_1280_before.png` | `start_1280_after.png` |
| 1280 px, whole page | `start_1280_before_full.png` | `start_1280_after_full.png` |
| 390 px, first screen | `start_390_before.png` | `start_390_after.png` |
| 390 px, whole page | `start_390_before_full.png` | `start_390_after_full.png` |

- The older `/start` pictures (`window2-shots/`, `brand-read/`) show the retired mark and a page before sessions 12211
  and 12410, so the base was built and shot again here.

## What changed

- The four boxed counts with their "i" tips are one sentence in ink under Samuel's: "It holds N tables with public
  rows, N rows in all, read from the reports of N publishers. Last updated ...". The same values, read as before
  (lib/about.ts `counts` over the live catalogue and the source registry; `data-start-count` kept on each). None typed.
- The four tips' words, word for word, are in a Fold at the foot, "How these are counted", each under its label.
- The six cards of equal weight are two wide doors, The Grid and Datacenters, side by side, each ruled above its
  title; the other four (Ask, Research, Thesis Builder, About the ERW) follow as a list ruled between rows.
- Each door's three steps are in a Fold, "Try this: three steps" (closed). The "Try this" heading in small capitals is
  gone; its words are the Fold's label. No step was cut.
- The door titles are underlined, as a link is (first-visit S2). The tab reads "Energy Research Warehouse" (S3).
- The Datacenters door's line reads "What a datacenter pays for power, grid by grid." (S4). The last count's label
  reads "Last updated" (S12); the rows tip reads "Rows in those tables, as last counted." (S15, the challenge's words).
- The review link's limits line is unchanged, under the doors.
- No figure changes. Samuel's sentence is word for word. No battery, storage or game is named.

## The first-visit cuts (`first-visit/start.md`, after its challenge)

| Cut | What | Here |
|---|---|---|
| S1 | "Economics" menu of one, `Nav.tsx` | not applied: outside /start's files |
| S2 | door titles underlined | applied (the two wide titles by class; the four in the list by the brand's `li a` rule) |
| S3 | tab "Energy Research Warehouse" | applied |
| S4 | "What a datacenter pays for power, grid by grid." | applied (the Datacenters page's own lead still says "a large load") |
| S5 | cut "Read the answer and the figures in it." | not applied: no sentence is deleted in this round; the steps now sit in a closed Fold, off the face; test 12202 pins three steps |
| S6 | cut "Read its chart ..." (now "Read its chart and the figures under it.") | not applied, as S5 |
| S7 | cut "Read what the ERW is." | not applied, as S5 |
| S8 | Research's third step shorter | not applied: session 12211 rewrote the step after the read (hostile read S11) and test 12211 pins its words |
| S9 | cut "Try this" | partly: the small-capitals heading is gone; the words stay as the Fold's label (the patch's layout wins) |
| S10 | "Public tables only." | dropped by the challenge |
| S11 | footer sentence shorter, `layout.tsx` | not applied: outside /start's files, and the footer is on the live pages |
| S12 | "Last updated" | applied |
| S13, S14 | brackets in the tips | dropped by the challenge; kept in the Fold |
| S15 | "Rows in those tables, as last counted." | applied, the challenge's words |
| S16 | "Analysis" menu | for Samuel's ruling; outside /start's files |
| S17 | "About" menu | dropped by the challenge |
| S18, S19 | Samuel's sentence; the six doors | dropped by the challenge (his words and his ruling) |

## Visible words

Counted by `runs/c800/shots_lookb.mjs` (the words of `main` as drawn: closed Folds and closed tips left out).

- Before: 333 at 1280 px, 333 at 390 px.
- After: 191 at 1280 px, 191 at 390 px (the 18 steps and the four tips are behind closed Folds, not gone).
- Page height at 390 px: 1,949 before, 1,353 after. At 1280 px the whole page, footer included, is 912 px tall (900 before,
  the doors' steps then shown).

## Seen in the pictures, for Samuel

- Each wide door's rule above its title and the Fold's own two rules draw three rules per door; where the wide doors
  end and the list begins, two rules stand 32 px apart (at 390 px, the Grid's lower rule and the Datacenters' upper
  one as well). The patch's layout, kept; a tidier page would drop the doors' own top rule.
- The counts sentence says "11 publishers" and "92 tables with public rows", today's values from the live catalogue.
- The header (Economics, Analysis, About menus) and the footer are not this page's files: S1, S11 and S16 wait there.
