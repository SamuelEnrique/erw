# Look B on Grid by grid, and /start's Thesis line (laptop audit LA5 to LA9)

Chain 800, desktop window 1, sessions 13070 to 13079, 5 December 2026. The portable laptop's audit of main of 5 December
2026 (`docs/state/landing_request_window1.md`, rows LA5 to LA9) found five faults on `/start` and on
`/cost-of-power?view=grids` ("Grid by grid"). Branch `wip/c800-la2`, from `origin/wip/w2-c800-L21` (look B for
Datacenters and `/start`). Every page stays in review; `site/lib/release.ts` is untouched. No figure changed.

## What changed

- **LA5** (`/start` against `/thesis`): the two pages now say the reviewer's Thesis cap in one set of words,
  `site/lib/thesis/runwords.ts` (`thesisRuns`, `runBoxLine`), read by `site/lib/start.ts` and by the Run box
  (`site/components/thesis/RunForm.tsx`), from the one constant `THESIS_RUNS_PER_TOKEN` of `site/lib/reviewer.ts`. What
  the server counts (`site/app/api/thesis/run/route.ts`): every run a link starts in a UTC day, a failed one included
  (`site/lib/reviewercap.ts`, `site_rate_admit` over 86,400 seconds, cut at midnight UTC); and, only once migration 041
  is applied, the runs over the review that did not fail, up to `runCap()`. While 041 is not applied (question 4 of
  `docs/reviews/scv-2026-12-04.md`, default no) both pages read "up to 2 runs a day". Once it is applied, the Run box
  switches by itself (from the database's answer) and `/start` must be switched by one line:
  `THESIS_REVIEW_CAP` in `site/lib/start.ts`, set to the server's cap. `/start` is cached for an hour and read by
  anyone, so it does not ask the database itself (a no-store read would make it a page drawn on every request).
- **LA6** (one table drawn twice): the compute calculator draws one table. At the defaults it is the server's table
  (with its check keys, `cop|flat_cost|...`); once an input differs, the calculator's own, in the same columns, the same
  order (the ISOs in the server's order, no longer sorted by price) and the same rounding (dollars short, as "x.xx
  million", from `usdShort`, now in `site/lib/cost.ts`; USD/MWh by `shown()`). The MWh are said once: in the
  section's sentence at the defaults, and under the calculator's table ("For these inputs: ...") once an input differs.
- **LA7** (over 68 characters a line): the ERCOT sentence, the hour-of-day sentences and the calculator's sentence carry
  `max-w-[68ch]`.
- **LA8** (grey method sentences): the four method sentences after "Source: ERW table ..." are hover tips after the
  source line, word for word (`Cite` takes a `tip`; no page without it changes). The calculator's grey line is gone:
  its MWh are above (LA6), and "Wholesale energy only, at the ISO's main hub" is said in ink in the section's sentence.
  The calculator's assumptions are two short sentences in ink; how each way draws its energy, word for word as it was
  printed, is in a hover tip on "Flat load" and on "Cheapest 80 percent of hours".
- **Found on the first build's pictures** (12:30 UTC), not an audit row: the calculator's two MWh read "license
  needed MWh" to a reviewer, in the old sentence and in the new. Their key, `cop|energy|...`, names no entity, so
  `heldBy` (`site/components/Num.tsx`) asked about `cost_of_power_monthly` whole, which is held by grid. The figure is
  MW x load factor x 24 x days x share, arithmetic that reads no table (`scripts/check-values.mjs` recomputes it so):
  now never held, as a bill's total is (session 7533). The value is unchanged; it is now shown.
- **LA9** (`/start`'s grey limits line): left for Samuel (ink, or each cap at its own door; and Ask's 20 against the 15
  a day the server counts by address, the first-visit read's K17). Its Thesis words are LA5's.
