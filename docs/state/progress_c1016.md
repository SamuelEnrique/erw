**Ready for the desk:** `/design/kit` and `/design/front`, at commit `923fab9bb2` on `wip/c1016-kit` (later commits on the branch are documents only). Land it after window 1's `wip/c1015-nightly`: the suite's only 8 failures are main's own, and that branch mends them.

# Chain 1016: the shared kit the weekend's pages will use

lab-desktop, window 2. It lands nothing. Sessions 49500 on (the range was free on 1 January 2027: no report, prompt, queue file or commit names one). Branch `wip/c1016-kit`, worktree `C:/Users/Shared/Documents/erw-c1016`, cut from origin/main at `6efb17e842`. Model spend USD 0. Ends 21:45 UTC on 1 January 2027.

**If this window stops here (written 15:25 UTC):** nothing is left to do on the branch. It was not landed.

| Step | What | State |
|---|---|---|
| 1 | The citation card: `site/lib/citation.ts`, `site/components/kit/Cited.tsx` | done; opens by mouse, finger and keyboard at 1440 and 390 |
| 2 | The word-budget test: `site/scripts/word-budget.mjs`, `check-words.mjs` | done; 81 pages read in about a minute; the table is `docs/state/word_budget_2027-01-01.md` |
| 3 | The motion pieces: `site/components/kit/Motion.tsx`, `kit.css` | done; each plays once when reached, and stands still under reduced motion |
| 4 | `/design/kit` | done; 149 words of 400, in review, noindex, in no menu |
| 5 | `/design/front` without its "Sources and methods" block; its words in `docs/methods/front_page.md` | done; 8 marks in, the block out |
| 6 | Type check, whole suite, one build, held_public | done, as below |

## Decided without asking

- "A confession" and "Faults in our sources" stay at the foot of `/design/front`: the prompt names only the "Sources and methods" block.
- `docs/brand.md` said "No motion". It now allows the kit's five pieces and nothing else, and says that sources stand behind a mark.
- `/design/front` is not marked new in the word budget: it is over it, and cutting it is a page's work, not the kit's. `/design/kit` is marked new.
- Most tables of `/design/front` have no file on this site, so their cards say "not on this site yet" in place of a CSV link. Only tables of the live set have one.
- The word-budget check is not wired into `scripts/land_check.py`: window 1 lands with that file today. For the desk to decide.

## The gate short of landing, on `923fab9bb2`

- Type check: clean. Build: passed, through `scripts/buildlock.py`.
- Whole suite on a clean copy: 15,758 tests, 8 failures. The same 8 fail on origin/main `6efb17e842` since 1 January 2027 (tests that hold a year). In a scratch merge of this branch with window 1's `fc2600cd6c` all 8 pass and nothing conflicts.
- With `site/node_modules` present 9 more tests fail, here and on origin/main alike (143, 148, 161, 7601, 8410 twice, 8430 twice, 14101). The gate's suite skips them, because it runs before `npm ci`.
- held_public, the whole checkout: nothing new.
- `site/scripts/check-kit.mjs` (new): 22 checks on the two pages at 1440 and 390, by mouse, finger and keyboard, with and without reduced motion: all held.
- `check-words.mjs --new`: `/design/kit` within its budget. `check-csp.mjs` and `check-routes.mjs`, on the build before the last looks were mended: 0 violations, 0 failed.
- Not run: `check-values.mjs` and `check-cross-checks.mjs` (the desk's gate runs them), a real phone, a screen reader (names, roles and focus were read from the page, not heard).

## For Samuel

- `/design/front` still holds 1,855 words against 350. Taking the sources block out does not bring it near its budget.
- 79 of the 81 pages read are over their budget (the two within are `/design/kit`, since cut, and one other): `docs/state/word_budget_2027-01-01.md`.
- The scroll trigger that plays a piece when it is reached is new in browsers (seen working in Edge 159). A browser without it plays the piece as the page loads, and ends on the same picture.
- On `/design/front` the labels "Everything else" and "Storage, emptying" overlap over the day's chart at 1440. That was so before this chain and was left.

## Left on the machine

Worktree `erw-c1016-base` (a scratch copy of main, then of the trial merge) and a clean copy under Temp (`erw-suite-k3_1qw09`) from a suite the harness stopped for memory. Nothing was deleted.
