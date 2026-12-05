# Held rows in the live set

Written by chain 795 on 30 November 2026, on the owner's yes to item 2 of `docs/reviews/for-samuel-2026-11-30.md`. Branch `wip/c795-heldout2`.

## The rule

- A table marked "license needed" in `warehouse/metadata/license_status.csv` keeps its rows in the live set (Supabase). A row the ERW has no license to show is stored with license `internal`. Row-level security (migration 002) serves only `public` rows, so the public key reads none of them. No migration is needed: `internal` is one of the two values the column takes (migration 001), as `ferc_eqr_contracts` uses it.
- The warehouse, the archive and Redivis's drafts are as they were. `coverage.csv` still says the table is public, and the catalogue and the headers still list it: a name and a row count are not a figure of the publisher's.
- Which rows (`warehouse/supabase/load.py`, `held_rule` and `held_mask`):
  - A table every deciding publisher of which is a grid operator (or the Public Utility Commission of Texas, or the Louisiana Department of Revenue): the rows of the grids that decide it, by the row's own id (`entity`, `entity_id`, `event_id`; the site's own rule, `gridOfEntity`) or its `market`, and those two publishers' rows by their ids and sources. PJM decides none of these tables: its rows in them are EIA's or its own public ones and stay.
  - Any other table (news, deals, datacenters): every row, as the site holds it.
  - Never held: a row of EIA's own (`eia930:...`), a plant of EIA's list inside a held grid, and the variables that rest on EIA's data alone (`clean_energy_summary` without its costs, `hub_price_comparison`'s `grid_carbon_*`).
- A hold that ends (a permission in `license_status.csv`) makes the rows public again at the next load: the table's hash changes with the mask.
- A table the loader refuses to write because the copy here is older and model-extracted (`datacenter_projects`, `energy_deals`, `news_index`) has its live rows' license set in place (`relicense`); no other column of them is written.

## Landing steps (the desk, after 1 December 2026 08:00 UTC)

1. Land the branch through a gate (the code and the page files).
2. Pull main on the data machine. Under the data lock: `python warehouse/supabase/load.py --dry-run` and keep its print: each held table's line ends "N held for a license, not served to the public key".
3. Under the same lock, the 34 tables in one load: `python warehouse/supabase/load.py --only` with each name of "The 34" below, anchored (`'^ai_power_regions$'` and so on). Read its exit code; 0 rows deleted is expected, and the written count of each table is its held rows on the first load (unless its CSV also moved).
4. A live-set table whose CSV is not on the machine is not loaded and keeps its license: name any from step 2's print that is missing, restore it (`scripts/sync.py`) and load it.
5. Verify with the public key, one read a table, no figure printed: for the tables held whole, `GET /rest/v1/<shape>?select=table_name&table_name=eq.<table>&limit=1` answers no row; for the tables held by row, the same with `entity=like.nyiso:*`, `isone:*`, `miso:*`, `iso:nyiso`, `iso:isone`, `iso:miso` (series) or `entity_id=like.<grid>_queue:*` (entities), `event_id=like.*puct*` and `like.erw_tax:la:*` (events). Expected: 34 tables, 0 held rows, but for the EIA variables named above. Then `python warehouse/supabase/verify_rls.py`, exit 0.
6. `python warehouse/held_public.py --list` on the data machine: no "license needed" table under "the live set".
7. Undo: revert the commit and load the same tables again (the rows go back to `public` by the hash).

## The 34

`ai_power_regions`, `clean_energy_summary`, `cost_of_power_carbon`, `cost_of_power_hourly_profile`, `cost_of_power_monthly`, `datacenter_facilities`, `datacenter_projects`, `energy_deals`, `energy_projects`, `event_window_daily`, `grid_stress_days`, `hub_price_comparison`, `impact_tax_rules`, `iso_dam_hub_prices`, `iso_queue_statistics`, `iso_rt_top_intervals`, `iso_rtm_hub_prices`, `iso_trader_daily`, `isone_dam_zone_prices`, `isone_interconnection_queue`, `isone_rtm_zone_prices`, `isone_rtm_zone_prices_hourly`, the ERW's monthly revenue table, `miso_interconnection_queue`, `news_index`, `nyiso_dam_zone_prices`, `nyiso_interconnection_queue`, `nyiso_rtm_zone_prices`, `policy_actions`, `policy_reads`, `price_board_latest`, `price_board_peak_offpeak`, `price_board_spreads`, `scarcity_hours_by_grid`.

## What a reader loses

Nothing that is drawn today (read in the code, 30 November 2026). Every page, the question tools and the signed-in view read through `site/lib/supabase.ts`, which asks nothing of a table held whole and leaves a held grid's rows out of the others, with no exception for the internal view; `/api/download` refuses a held table by name. What moves:

- `describe_table` of the question tools counts a mixed table's rows with the public key, so its `rows_in_live_set` becomes the public rows' count.
- The count of unplaced queue positions on `/map` is asked of the mixed `energy_projects`; the page draws "Some" in its place.
- `warehouse/chat/grid_tables.py` (the data machine, daily) asks one row a table with the public key and would find none of a held grid's: a held table the file already names for a grid keeps its place in that grid's list (`held_before`).
- Run by hand, with the public key, and empty for held rows after the load: `replication/deals/fetch_rows.py`, `replication/datacenter_tracker/fetch_rows.py`, `replication/map/fetch_rows.py`, `scripts/check_digest.py` (says "not here"), `scripts/ask_eval/*_questions.py` (a Louisiana severance rate of `impact_tax_rules`), `replication/problem_sets` (a held hub's `cost_of_power_monthly`). `replication/prices` already expects no held row.
- No scheduled job reads a held row back: health, alerts, duty, the loader, the archive and `live_check` use the service key; the database probe and the vacuum use the direct connection; `price_years` and the network read public rows.

## Not covered

`latest_prices` (the newest interval of each grid, written every 15 minutes by `warehouse/connectors/latest_prices.py`) is not one of the 34 and is not a table of `coverage.csv`: its rows of the held grids still carry license `public`. Its own line would be the same rule in that connector.
