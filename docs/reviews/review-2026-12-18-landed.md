# Review, 18 December 2026: what landed after SCV, and what is held (chain 900, window 1, session 21037)

Samuel's word of 18 December 2026, 02:42 PST: "We were not selected to SCV. We do not need the freeze anymore. We can
land everything we've built. The links that we sent to the review committee should become obsolete (stop working)."

Chain 900 lands one change at a time, each through the gate (the suite, the build, check-values and the page checks)
and GitHub's checks, with a snapshot of the 29 pages a visitor reads before and after each deploy. This page is
brought up to date after each landing.

## 1. The reviewer links end (landing 1)

- **The change.** `EXPIRES` in `site/lib/reviewer.ts` moved from the end of 20 December to the end of 17 December
  (`2026-12-17T23:59:59Z`), a moment already past, so every `/r/` address answers the in-review page and a reviewer's
  cookie opens nothing from the deploy on. Samuel's words are the waiver row of `site/lib/reviewer.ts` in
  `docs/reviews/scv-freeze-waivers.md`. The reviewer node tests run their open-link cases on a clock one day before
  `EXPIRES`, and a new case reads the real clock: every token answers the in-review page now.
- **Landed.** Merge `7c2a00f40` at 12:52 UTC (gate on `4004cc9b0`: 14,471 tests passed, 673 skipped; build;
  check-values; routes, cross-checks, CSP; GitHub run 50295066002). Vercel deployed it at 12:55 UTC. The 29 pages:
  0 differences.
- **What reviewer-2's link answered on production** (the testing link of `scv-private\reviewer-links.txt`; no token
  printed or kept):
  - *Before the deploy (11:44 UTC):* HTTP 303 to `/start`, with the reviewer cookie set; `/start` answered the
    reviewer's start page ("Energy Research Warehouse").
  - *After the deploy (12:56 UTC):* HTTP 200 with the in-review page (title "In review | ERW", heading "In review");
    no cookie set; `/start` answers the in-review page.
  - *The cookie it had set that morning:* `/start` and `/grid` answer "In review", and `/api/reviewer` answers
    `{"reviewer":false}`.
