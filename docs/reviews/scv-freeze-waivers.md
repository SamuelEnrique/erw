# Changes Samuel allows to a frozen reviewer page

The reviewer pages are frozen from 6 December 2026, 21:00 PST, to the end of 20 December 2026 (UTC): `tests/test_session14100_scv_freeze.py` refuses a landing that changes any file `scripts/scv_freeze.py files` lists, unless that file has a row here. A row needs three cells: the file's path in backticks, Samuel's own words allowing the change in double quotes, and the date he said them. A session never adds a row without his words.

| File | Samuel's words | Date |
|---|---|---|
| `site/lib/reviewer.ts` | "We were not selected to SCV. We do not need the freeze anymore. We can land everything we've built. The links that we sent to the review committee should become obsolete (stop working)." (chain 900, session 21037: `EXPIRES` moves to the end of 17 December, already past, so every reviewer link ends with the deploy) | 18 December 2026, 02:42 PST |
