# Chain 1016: the shared kit the weekend's pages will use

lab-desktop, window 2. It lands nothing. Sessions 49500 on (the range was free on 1 January 2027: no report, prompt, queue file or commit names one). Branch `wip/c1016-kit`, worktree `C:/Users/Shared/Documents/erw-c1016`, cut from origin/main at `6efb17e842`. Model spend USD 0. Ends 21:45 UTC on 1 January 2027.

**If this window stops here (written 14:49 UTC):** everything is written and pushed. The whole suite ran on a clean copy of `9c92bbfd00`: 15,758 tests, 8 failures, all 8 on origin/main too and mended on window 1's `wip/c1015-nightly` (merged with it in a scratch copy, they pass). held_public: nothing new. Left: one build after the mark's look was mended (`bash runs/c1016/build2.sh`, waiting for window 1's lock), then `node site/scripts/check-kit.mjs <address>` and `check-words.mjs --new` on it.

| Step | What | State |
|---|---|---|
| 1 | The citation card: `site/lib/citation.ts`, `site/components/kit/Cited.tsx` | done; opens by mouse, finger and keyboard at 1440 and 390 |
| 2 | The word-budget test: `site/scripts/word-budget.mjs`, `check-words.mjs` | done; 81 pages read in about a minute; the table is `docs/state/word_budget_2027-01-01.md` |
| 3 | The motion pieces: `site/components/kit/Motion.tsx`, `kit.css` | done; each plays once when reached, and stands still under reduced motion |
| 4 | `/design/kit` | read on the first build |
| 5 | `/design/front` without its "Sources and methods" block; its words in `docs/methods/front_page.md` | read on the first build |
| 6 | Type check, whole suite, one build, held_public | type check passes, first build passes; suite: only main's own 8 failures; held_public: nothing new; second build waiting |

## Decided without asking

- "A confession" and "Faults in our sources" stay at the foot of `/design/front`: the prompt names only the "Sources and methods" block.
- `docs/brand.md` said "No motion". It now allows the kit's five pieces and nothing else, and says that sources stand behind a mark.
- `/design/front` is not marked new in the word budget: it is over it, and cutting it is a page's work, not the kit's. `/design/kit` is marked new.
- Most tables of `/design/front` have no file on this site, so their cards say "not on this site yet" in place of a CSV link. Only tables of the live set have one.
- The word-budget check is not wired into `scripts/land_check.py`: window 1 lands with that file today. For the desk to decide.
