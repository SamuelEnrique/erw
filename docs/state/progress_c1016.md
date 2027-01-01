# Chain 1016: the shared kit the weekend's pages will use

lab-desktop, window 2. It lands nothing. Sessions 49500 on (the range was free on 1 January 2027: no report, prompt, queue file or commit names one). Branch `wip/c1016-kit`, worktree `C:/Users/Shared/Documents/erw-c1016`, cut from origin/main at `6efb17e842`. Model spend USD 0. Ends 21:45 UTC on 1 January 2027.

**If this window stops here (written 12:53 UTC):** all the pieces are written and pushed, and none has been seen in a browser yet. The type check passes. What is left is step 6: one build (`bash runs/c1016/build.sh`, which waits for the build lock), the browser read (`node site/scripts/check-kit.mjs <address>`), the word table (`site/scripts/check-words.mjs`), the whole suite and held_public.

| Step | What | State |
|---|---|---|
| 1 | The citation card: `site/lib/citation.ts`, `site/components/kit/Cited.tsx` | written, unit tests pass, not read in a browser |
| 2 | The word-budget test: `site/scripts/word-budget.mjs`, `check-words.mjs` | written, its tests pass (the count is proven on a page of known words), not run over the site |
| 3 | The motion pieces: `site/components/kit/Motion.tsx`, `kit.css` | written, unit tests pass, not read in a browser |
| 4 | `/design/kit` | written, not read in a browser |
| 5 | `/design/front` without its "Sources and methods" block; its words in `docs/methods/front_page.md` | written, not read in a browser |
| 6 | Type check, whole suite, one build, held_public | type check passes; the rest not run |

## Decided without asking

- "A confession" and "Faults in our sources" stay at the foot of `/design/front`: the prompt names only the "Sources and methods" block.
- `docs/brand.md` said "No motion". It now allows the kit's five pieces and nothing else, and says that sources stand behind a mark.
- `/design/front` is not marked new in the word budget: it is over it, and cutting it is a page's work, not the kit's. `/design/kit` is marked new.
- Most tables of `/design/front` have no file on this site, so their cards say "not on this site yet" in place of a CSV link. Only tables of the live set have one.
- The word-budget check is not wired into `scripts/land_check.py`: window 1 lands with that file today. For the desk to decide.
