# The hourly network job's failures, 20 November to 4 December 2026, each with its cause

Chain 800 (part F), written 4 December 2026. Read from the daily health summaries (`queue/summary/<day>-health.md`, written by `warehouse/health.py summary` from the Supabase table erw_health); the four days with no summary on main (20, 25 and 27 November, 3 December) were written for this file with `health.py summary --day <day> --out runs/c800/...` and read the same way. GitHub counts none of these runs as failed: the step records its outcome in erw_health and the job exits 0, so the health summaries are where a failure is seen (GitHub's API lists 369 runs of `hourly-network.yml` since 20 November, every one "success").

A "failure" failed twice in its run; a "retry" failed once and then passed.

| Day (UTC) | Failed | Retried | Cause, as the step's error reads |
|---|---|---|---|
| 20 to 24 November | 0 | 0 | |
| 25 November | 2 | 1 | EIA's API answered HTTP 504 (a gateway timeout) on `electricity/rto/interchange-data` at offset 10000, the second page of the week's interchange (18:16 UTC failed, 20:19 retried); and once its edge server's error page (19:12) |
| 26 November | 12 | 1 | EIA's edge server (`errors.edgesuite.net`, the content network in front of api.eia.gov) answered an error page in place of the data, 05:11 to 23:13 UTC; once HTTP 504 on `region-data` (22:13) |
| 27 November | 14 | 0 | The same edge error page, every run from 00:13 to 13:13 UTC |
| 28 November to 1 December | 0 | 0 | |
| 2 December | 4 | 0 | EIA's API answered HTTP 503 (service unavailable, an HTML error page) on `electricity/rto/region-data` at offset 0, from 20:09 UTC |
| 3 December | 14 | 0 | The same HTTP 503, every run from 00:07 to 13:07 UTC; from the next run the pull passed again |
| 4 December (to 09:00 UTC) | 0 | 0 | |

- **Every failure is the publisher's**: 46 failed runs and 2 retries in 15 days, all on api.eia.gov (HTTP 503, HTTP 504, or its content network's error page). No failure came from the ERW's code, a key or the runner.
- **Two outages of most of a day**: 26 to 27 November (about 32 hours, the edge error page) and 2 to 3 December (about 18 hours, HTTP 503). In both the job kept the last good snapshot in storage and pulled again each hour; the first run after EIA answered again wrote a whole week.
- **What the page shows meanwhile**: the Grid tool's Network view reads the hourly snapshot from storage, else the daily one committed with the site, and names the newest hour shown and when the copy was refreshed (`components/grid/NetworkView.tsx`; part C 3 of chain 800 checks it says "the newest hour shown" and never "now" for an old hour).
- **Nothing to fix on the ERW's side** for the failures themselves. The retry inside the step (one more try) does not outlast an outage of hours; more retries would only spend the runner's minutes. The default is "left as it is".
- The daily data run skipped four hourly runs on each of 26 November and 3 December while it held the data lock ("skipped, daily-prices.yml run ... is in_progress"): skips by design, not failures.
