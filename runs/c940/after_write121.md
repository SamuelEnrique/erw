Chain 940 (session 26023): the steps after table121 (mends 85 to 121) is written; it replaces after_write120.md, so that any window can finish them.

1. Write, when `lock.py status` names no holder (never 17:00 to about 23:00 UTC, the daily run's), with about 10 GB free on C:
   `/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe /c/Users/Shared/Documents/erw/warehouse/lock.py run --task "c940 large-load table (internal), mends 85 to 121" --minutes 30 -- bash runs/c940/write_internal.sh runs/c940/table121 > runs/c940/write121.out 2>&1; echo "exit=$?"`
   Read `runs/c940/write121.out`: build, found again (738, 0 failed), validate exit 0, written, sha256.
2. The main checkout is clean (`git -C /c/Users/Shared/Documents/erw status --short` shows only what it showed before).
3. Copy `runs/c940/table121/coverage.csv` to `docs/state/c940/coverage_large_load_utility_filings.csv`.
4. The Part D, E and F sheets into `docs/state/c940/` from table121 (`runs/c940/partd/first_and_growth.py`, `runs/c940/partf/check_sheet.py`, `runs/c940/parte/commission_facts.py`); diff against `runs/c940/preview121`.
5. `runs/c940/review_counts.py --table runs/c940/table121`, and keep its CSV this time.
6. `runs/c940/opening120.py runs/c940/table121 HH:MM` (HH:MM the write's time): the review's opening lines 1 and 2. Check line 3 (Duke, Exelon, Southern) against the Part F sheet.
7. The method note: "On the table of mends 85 to 113, 955 figures" becomes "On the table of mends 85 to 121, 959 figures" (`runs/c940/repeats_count120.out`: the same 15 and 27).
8. A review item and a progress line; landing row C940-61 in `docs/state/landing_request_window1.md`, after C940-60, which it replaces (never edit C940-60): table121, the reviews since C940-130, 318 tests (`runs/c940/tests_final.out`).
