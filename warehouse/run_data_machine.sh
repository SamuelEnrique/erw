#!/usr/bin/env bash
# Energy Research Warehouse (ERW), session 149: the data machine's daily run.
#
# What the GitHub runner cannot do, once a day, on the machine that holds the price histories and the saved workbooks
# (docs/machines.md: a machine whose role is "data" and whose warehouse/output holds the ERCOT price history):
#
#   1. sync: main fast-forwarded, and every table that is behind the Redivis draft brought up to it (scripts/sync.py:
#      a table that is ahead here, or has diverged, is reported and left), so the day's prices from the runner are in;
#   1c. (session 206, the owner's ruling of 12 October 2026) the publishers that refuse GitHub's runner, asked from here
#      once a day: CARB's auction summary (carb_auction_allowance_prices), CARB's LCFS credit prices
#      (carb_lcfs_credit_prices) and Oregon's docket lists (policy_monitor_refresh.py --only orpuc, into the two
#      large-load rule tables). On the runner each is a known gap recorded as skipped (warehouse/metadata/known_gaps.csv).
#      A table that moved gets its stores, as the node prices do;
#   1b. ERCOT's node prices (ercot_rtm_node_prices; session 204, the owner's ruling of 12 October 2026): the real-time
#      Settlement Point Prices at the storage resources' points, the hubs and the Load Zones, NP6-905-CD, through
#      warehouse/scheduled.py. ERCOT's list keeps seven days and no more, so a day not pulled within the week is not
#      held at all. The list is asked each day, and a file only when this machine has not saved it (96 a day). The
#      ceiling is 500,000 rows a UTC day, counted as each file is saved; the request that could pass it is not made.
#      The table is internal: no page reads it and it is in no live set. A soft step, before ERCOT's load zones and
#      never fatal to them. When the table moved: its stores (warehouse/table_stores.py: the validator and the
#      coverage row, each a gate for this table's stores only, then the archive and the Redivis draft);
#   2. ERCOT's load zone prices (ercot_zone_prices_history): the daily refresh the owner approved on 7 October 2026.
#      ERCOT's two lists are asked each day; a workbook only when the list names a document this machine does not
#      hold (ERCOT posts the current year again on Sundays). A row counts once against the ceiling of 3,000,000; the
#      count is in the step's log on every run, and the request that would pass the ceiling is refused before it is
#      made (warehouse/connectors/ercot_zone_prices.py --refresh). When rows were added: the validator (a gate), the
#      table's coverage row, the archive and the Redivis draft;
#   3. the page files that are rebuilt whole from the price histories, each under warehouse/health.py (a failure is
#      tried once more, recorded in erw_health and in the status file, and never stops the run):
#        datacenter_page      site/data/datacenter/              /cost-of-power          (session 138)
#        capture_price        site/data/seller/capture.json      /cost-of-power/seller   (session 145)
#        curtailment_shares   site/data/curtailment/shares.json  /curtailment            (session 144)
#        free_energy          site/data/curtailment/free_energy.json
#        curtailment_worth    site/data/curtailment/worth.json
#        board_page           site/data/board.json, site/public/board/   /board          (session 284)
#        project_map          site/data/map.json, site/data/map_v2.json   /map, /resources (session 349)
#      and, where node is installed, each file's own test (a file whose test fails is put back as it was); the board's
#      are its Python tests (tests.test_session132, tests.test_session240), as a group: a board they refuse is put back
#      whole. Session 284: the runner holds ERCOT's rolling window only, so page_keep.py keeps its older, longer ERCOT
#      rows, and no run refreshed them: they stood at 7 and 8 October on 14 October. Here the history is held, so they move
#      every day, a day after the runner's;
#      then (session 190) the replication CSV of /cost-of-power's default case, written again from the datacenter
#      files as they now stand (warehouse/derived/datacenter_hourly_export.py: it reads those files and no table, and
#      leaves the CSV as it was when no hour of the default case moved or when its own check fails);
#   3b. (session 204, the owner's rulings of 12 October 2026) the battery page's downloads, the generator page's
#      builders and its hourly CSV, each through warehouse/scheduled.py as a soft step:
#        battery_dispatch_export  site/public/battery/erw_2026_battery_dispatch.csv   /cost-of-power/battery (session 178)
#        battery_scenario_steps   site/data/battery_scenario_steps.json                                      (session 179)
#        merchant_revenue         site/data/merchant_snapshot.json, merchant_revenue_monthly  /cost-of-power/seller (session 51)
#        merchant_hubs            site/data/seller/hubs/                                                     (session 183)
#        seller_hybrid            site/data/seller/hybrid.json, site/public/seller/prices/                   (session 162)
#        generator_hourly_export  site/public/seller/erw_2026_generator_hourly.csv                           (session 183)
#      A battery file whose hours, months and model are as held is left as it is. merchant_revenue_monthly gets its
#      stores when it moved. Then each group's own tests, as the files above have theirs: a group one of whose steps
#      or tests failed is put back whole as the last commit has it (the snapshot, the hub files and the CSV are one
#      group: the CSV is checked against the snapshot, and the hub files against it), recorded, and the run goes on.
#      SWITCHED OFF, with GENERATOR=1 to run them: merchant_revenue, merchant_hubs and generator_hourly_export, until
#      the six tests that hold the CSV to its export of 7 October 2026 are changed (the note above the steps says which);
#   3c. (session 49201, chain 1011) the three design pages' data files (/design/front, /design/grid, /design/board), by
#      warehouse/derived/design_pages.py, after every group above, so that it reads the page files this run built and
#      kept, and the tables here; two steps, each set replaced whole or left as it was:
#        design_board   site/data/design1001/board_all.json, board_open.json                       the board of this run
#        design_week    site/data/design985/home.json, site/data/design1001/{week,front,yardstick,count,board,grid,both}.json
#                       the last whole week, Sunday to Saturday, that every input holds; never an older week than shown
#      No network, no model, no table written. Then each set's own tests, as a group;
#   4. the commit: the page files and the metadata the refresh changed, committed to main and pushed, as a data task
#      is (docs/machines.md: "Data tasks do not use branches: they commit to main under the data lock").
#
# NOT here: site/data/curtailment/ercot.json. The runner builds it every day from the table it restores and refreshes
# (warehouse/run_daily.sh, session 144), and that table is newer there than on a data machine until the sync.
#
# IT REFUSES TO RUN ON THE GITHUB RUNNER. The runner holds no price history: a builder that rewrites its file from the
# tables on the machine would thin the file there. How it knows where it is, in this order: GITHUB_ACTIONS is "true"
# (GitHub sets it in every workflow job); the machine's role is not "data" (warehouse/lock.py role, .erw/machine.json);
# or one of the three price histories is not in warehouse/output. Any of the three: one line, nothing built, exit 0.
#
#   python warehouse/lock.py run --task "data machine daily" --wait 240 -- bash warehouse/run_data_machine.sh
#   bash warehouse/run_data_machine.sh --check      # say where this is and what would run; build, ask and write nothing
#
# The data lock is needed for the load zone table, the stores and the commit, so the whole run goes under
# warehouse/lock.py run, after the runner's daily run has released it (that run starts at 14:00 UTC and holds the lock
# until about 16:00). It is started by a person or by the machine's own scheduler (docs/machines.md, "The data
# machine's daily run"); nothing in the repository starts it, and no workflow calls it.
#
# COMMIT=0 builds and commits nothing. PUSH=0 commits and does not push. The commit is made only on the branch main,
# and only of the paths named below.
set -uo pipefail
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
if [ -z "${PYTHON:-}" ]; then
  if [ -x "$ROOT/.venv/Scripts/python.exe" ]; then PYTHON="$ROOT/.venv/Scripts/python.exe"
  elif [ -x "$ROOT/.venv/bin/python" ]; then PYTHON="$ROOT/.venv/bin/python"
  else PYTHON=python; fi
fi
export PYTHON
# Session 30004 (chain 970): the maths library on one thread. The forecasts are hundreds of thousands of small least
# squares fits, and on this machine's 20 threads each took 1.08 ms where one thread takes 0.29 ms, with the same
# coefficients to the last bit (two places of real demand, 10,321 hours each: the same bytes). The forecast steps were
# about 12 of the run's 15 hours on Sunday 20 December 2026. A caller's own setting stands.
export OPENBLAS_NUM_THREADS="${OPENBLAS_NUM_THREADS:-1}" OMP_NUM_THREADS="${OMP_NUM_THREADS:-1}"
# The day of the week the run started on (data request 106): a Sunday step that starts after midnight UTC, behind a
# step that ended late, still belongs to the Sunday run
RUN_WEEKDAY="$(date -u +%u)"
CHECK=0
[ "${1:-}" = "--check" ] && CHECK=1
HISTORIES="ercot_all_hub_prices_history ercot_zone_prices_history iso_zone_prices_history"
ZONES=ercot_zone_prices_history
PAGE_PATHS=(site/data/datacenter site/data/seller/capture.json site/data/curtailment/shares.json
            site/data/curtailment/free_energy.json site/data/curtailment/worth.json
            site/public/datacenter/erw_2026_datacenter_hourly.csv site/public/datacenter/erw_2026_datacenter_carbon.csv
            site/public/battery/erw_2026_battery_dispatch.csv site/data/battery_scenario_steps.json
            site/data/merchant_snapshot.json site/data/seller/hubs site/public/seller/erw_2026_generator_hourly.csv
            site/data/seller/hybrid.json site/public/seller/prices
            site/data/board.json site/public/board
            site/data/curtailment_profile.json site/data/mix   # session 7014: the profiles' page files (dm_monthly_profiles)
            site/data/map.json site/data/map_v2.json)   # session 349: the map's copy (dm_project_map)
PAGE_PATHS+=(site/data/storage_owners.json   # session 7050: the owners tab's copy, written by dm_storage_owners --snapshot
            site/data/demand_weather.json)   # session 7051: demand with the weather taken out (dm_demand_weather --snapshot)
PAGE_PATHS+=(site/data/regions site/data/industry.json)   # session 8008 (chain 501 step B8): the whole country's page files and industry.json
PAGE_PATHS+=(site/data/states)   # session 8014 (chain 581, part B): every state on one page (docs/state/page_files_states.md)
PAGE_PATHS+=(site/data/curtailment/where_when.json)   # session 8014 (chain 581, part C): where and when power is spare
PAGE_PATHS+=(site/data/conditions)   # session 9000 (chain 601, parts C and G): congestion and grid conditions (docs/state/page_files_conditions.md)
PAGE_PATHS+=(site/data/storage/places.json)   # session 8014 (chain 581, part F1): batteries by authority and state
PAGE_PATHS+=(site/data/supply.json site/data/data_faults.json)   # session 30034 (chain 970): dm_supply_page, dm_data_faults
PAGE_PATHS+=(site/data/siting/regions)   # session 30094 (chain 970): dm_siting_regions; built each night since 28 November 2026 and left out of this list, so never committed
PAGE_PATHS+=(site/data/siting/headroom.json)   # session 30103 (chain 970): dm_siting_headroom
PAGE_PATHS+=(site/data/siting/carbon.json)   # chain 1013 (session 49302): dm_siting_carbon
PAGE_PATHS+=(site/data/queue_places.json)   # session 8014 (chain 581, part F2): the queues outside the seven grids
PAGE_PATHS+=(site/data/equities)   # session 10000 (chain 701, part D4): the equities page files (dm_equity_pages)
PAGE_PATHS+=(site/data/predict)    # session 10000 (chain 701, data request 1 of chain 730): the ERW forecast (dm_predict)
PAGE_PATHS+=(site/data/battery_carbon.json site/public/battery/erw_2026_battery_carbon.csv)   # chain 820, session 15005: dm_battery_carbon
PAGE_PATHS+=(site/data/battery_carbon_marginal.json site/public/battery/erw_2026_battery_carbon_marginal.csv)   # chain 840, session 15802: dm_battery_carbon_marginal
# session 49201 (chain 1011): the three design pages' data files (dm_design_board, dm_design_week), each file by name
PAGE_PATHS+=(site/data/design1001/board_all.json site/data/design1001/board_open.json)
PAGE_PATHS+=(site/data/design985/home.json site/data/design1001/week.json site/data/design1001/front.json site/data/design1001/yardstick.json
            site/data/design1001/count.json site/data/design1001/board.json site/data/design1001/grid.json site/data/design1001/both.json)
PAGE_PATHS+=(replication/datacenter/page_figures.json replication/datacenter/page_figures.csv   # session 3779: dm_datacenter_figures
            docs/methods/automated_analysis_findings.md   # session 3779: dm_cross_check_rows
            replication/analysis/page_figures.json replication/analysis/page_figures.csv)   # session 3803: dm_analysis_figures
# session 204: the generator export's dated record of the capture file's build (docs/methods/figures/<day>/, session
# 199), committed with the CSV whose header names it, and only when the generator's group was not put back
RECORD_PATH=docs/methods/figures
META_PATHS=(warehouse/metadata/coverage.csv docs/coverage.md warehouse/metadata/sources.csv
            package/llms.txt    # session 3298: the catalogue build_coverage.py rewrites (scripts/build_llms.py)
            warehouse/metadata/archive_manifest.csv warehouse/metadata/redivis_uploads.csv
            docs/grids/grid_tables.json    # session 314: the grids' tables by rule (dm_grid_tables)
            warehouse/metadata/findings_recompute.csv    # session 361: the daily recompute's record (dm_findings_recompute)
            warehouse/metadata/refresh_status.csv)   # session 30103: when each table of the refresh list was last asked for (dm_refresh_due)

# ---- where is this: the three refusals ------------------------------------------------------------------------------
if [ "${GITHUB_ACTIONS:-}" = "true" ]; then
  echo "run_data_machine REFUSED: this is the GitHub runner (GITHUB_ACTIONS is true). It holds no price history and would thin the page files; nothing is built here."
  exit 0
fi
# lock.py role prints the machine's setting as JSON: {"name": "...", "role": "data"}
role="$("$PYTHON" warehouse/lock.py role 2>/dev/null | tr -d '\r' | sed -n -E 's/.*"role": *"([a-z]+)".*/\1/p')"
if [ "$role" != "data" ]; then
  echo "run_data_machine REFUSED: this machine's role is '${role:-not set}', not data (python warehouse/lock.py role); nothing is built here."
  exit 0
fi
missing=""
for t in $HISTORIES; do
  [ -f "warehouse/output/$t.csv" ] || missing="$missing $t"
done
if [ -n "$missing" ]; then
  echo "run_data_machine REFUSED: this machine does not hold the price histories:$missing (warehouse/output); nothing is built here."
  exit 0
fi
if [ "$CHECK" = "1" ]; then
  echo "run_data_machine: a data machine with the three price histories. It would run, in this order:"
  echo "  sync (scripts/sync.py); ERCOT's load zones (ercot_zone_prices.py --refresh) and, when rows were added, the validator, coverage, the archive and the Redivis draft;"
  echo "  datacenter_page, capture_price, curtailment_shares, free_energy, curtailment_worth, each under warehouse/health.py;"
  echo "  (session 284) the price board's files (page_keep.py board), then its Python tests as a group;"
  echo "  (session 204) first of all after the sync, ERCOT's node prices (scheduled.py ercot_rtm_node_prices, 500,000 rows a day at most) and its stores when it moved;"
  echo "  (session 376) then the node basis's real-time days (node_basis.py --daily: a rebuild when the saved files hold a whole day node_basis_daily lacks), its three tables' stores (node_basis_daily without the Redivis draft);"
  echo "  (session 206) then the runner's known gaps: carbon_auctions.py --table carb, carb_lcfs.py, policy_monitor_refresh.py --only orpuc, each table's stores when it moved;"
  echo "  (session 244) then ERCOT's reserve price adders: ercot_rt_adders.py (the list, and a year's workbook when ERCOT posted it again), its stores when the table moved;"
  echo "  (session 247) then the tables no other schedule refreshes (bash warehouse/run_data_machine_tables.sh --list): six steps a day, three once a month, their stores, and the live-set load of the tables only this machine builds;"
  echo "  (session 204) after the page files: battery_dispatch_export, battery_scenario_steps and seller_hybrid, each through scheduled.py, then each group's tests;"
  echo "  (session 204) switched off, GENERATOR=${GENERATOR:-0} (1 runs them): merchant_revenue (and its table's stores), merchant_hubs, generator_hourly_export;"
  echo "  (session 49201) after every group's tests: the design pages' data files (design_pages.py, the board's set and the week's set, each whole or left as it was), then their own tests;"
  echo "  then a commit to main of: ${PAGE_PATHS[*]} ${META_PATHS[*]}"
  echo "  branch here: $(git rev-parse --abbrev-ref HEAD); COMMIT=${COMMIT:-1} PUSH=${PUSH:-1}"
  exit 0
fi

mkdir -p runs
status="runs/data_machine_status.txt"
: > "$status"
day="$(date -u +%F)"
echo "== the data machine's daily run, $day (UTC), $(date -u +%H:%M) on $(hostname)"
. warehouse/soft_step.sh   # soft_step <name> <command...>: under warehouse/health.py, tried once more, recorded, never stops the run

# ---- 1. the day's tables ----------------------------------------------------------------------------------------------
echo "== sync: main, and the tables behind the Redivis draft"
soft_step dm_sync "$PYTHON" scripts/sync.py
# Session 204 (sessions 198 and 200 found it): the sync brings the day's storage awards and daily offers, and leaves the
# two monthly tables as they were (a table rewritten whole has no more rows and no newer month for the sync to see), so
# the daily and the monthly offers stood a day apart. Both monthly tables are added up again here from the tables just
# synced, the awards first (the offers builder checks each month against them and refuses where they disagree). No
# request; the stores hold the runner's. Two steps, each started as every other step here is: a `bash -c` under
# warehouse/health.py would be looked for by Windows itself, which can find another bash than the one running this.
soft_step dm_storage_awards_rollup "$PYTHON" warehouse/derived/ercot_storage_dam_awards.py
soft_step dm_storage_offers_rollup "$PYTHON" warehouse/derived/ercot_storage_dam_offers.py

# ---- 1b. ERCOT's node prices (session 204) ----------------------------------------------------------------------------
# A table's stores when a step moved it (warehouse/table_stores.py: the validator and the coverage row, each a gate for
# that table's stores only, then the archive and the Redivis draft). Nothing here stops the run.
sha_of() { sha256sum "warehouse/output/$1.csv" 2>/dev/null | cut -d' ' -f1; }
table_stores() {  # table_stores <step> <table> <its sha256 before the step that writes it>
  local name="$1" table="$2" was="$3"
  if [ "$(sha_of "$table")" = "$was" ]; then
    echo "$table: as it was; its stores are left as they are"
    echo "$name skipped: no change in $table" >> "$status"
  else
    echo "== $table moved: the validator and its coverage row (gates for its stores), the archive and the Redivis draft"
    soft_step "$name" "$PYTHON" warehouse/table_stores.py "$table"
    grep -E " exit=[0-9]+ " "runs/daily_${name}.out"
  fi
}
NODES=ercot_rtm_node_prices
echo "== ERCOT's node prices: the list's seven days, each file not yet saved (the count against the ceiling is in runs/daily_dm_ercot_node_prices.out)"
was="$(sha_of "$NODES")"
soft_step dm_ercot_node_prices "$PYTHON" warehouse/scheduled.py "$NODES"
grep -E "rows counted against the ceiling|STOPPED before" runs/daily_dm_ercot_node_prices.out
table_stores dm_node_stores "$NODES" "$was"

# ---- 1b2. the node basis's real-time days, before ERCOT's list loses them (session 376) ---------------------------------
# The step above saves every 15-minute file ERCOT's seven-day list holds, with every settlement point in it; the node
# basis (warehouse/derived/node_basis.py, session 358) read them once. Each day now: when the saved files hold a whole
# Central day of real time that node_basis_daily does not, the three tables are rebuilt from the saved files (no
# request: the files are the step above's), the internal hourly table keeping the newest days under the owner's
# 500,000 rows; otherwise the step is a skip. node_basis_daily's stores leave out the Redivis draft (Redivis's free
# storage is full, session 363; the owner's to settle): the validator, its coverage row and the archive. The live set
# is not loaded here (the two public tables are in review; a load is a session's or a person's).
NODE_DAILY=node_basis_daily
NODE_SUMMARY=node_basis_summary
NODE_HOURLY=ercot_node_prices_hourly
echo "== the node basis's real-time days: the whole days saved that $NODE_DAILY does not hold (runs/daily_dm_node_rt.out)"
was_daily="$(sha_of "$NODE_DAILY")"
was_summary="$(sha_of "$NODE_SUMMARY")"
was_hourly="$(sha_of "$NODE_HOURLY")"
soft_step dm_node_rt "$PYTHON" warehouse/derived/node_basis.py --daily
grep -E "^real time held|^days gained" runs/daily_dm_node_rt.out
if [ "$(sha_of "$NODE_DAILY")" = "$was_daily" ]; then
  echo "$NODE_DAILY: as it was; its stores are left as they are"
  echo "dm_node_rt_stores_daily skipped: no change in $NODE_DAILY" >> "$status"
else
  echo "== $NODE_DAILY moved: the validator and its coverage row (gates), the archive; not the Redivis draft (its storage is full)"
  soft_step dm_node_rt_stores_daily "$PYTHON" warehouse/table_stores.py "$NODE_DAILY" --no-redivis
  grep -E " exit=[0-9]+ " runs/daily_dm_node_rt_stores_daily.out
fi
table_stores dm_node_rt_stores_summary "$NODE_SUMMARY" "$was_summary"
table_stores dm_node_rt_stores_hourly "$NODE_HOURLY" "$was_hourly"

# ---- 1c. the publishers that refuse GitHub's runner (session 206, the owner's ruling of 12 October 2026) --------------
# CARB's auction summary and its LCFS credit prices (ww2.arb.ca.gov answers the runner HTTP 202 with no body since
# 27 September 2026) and Oregon's docket host (apps.puc.state.or.us, which did not answer the runner on 11 and 12
# October): known gaps on the runner (warehouse/metadata/known_gaps.csv), where each is recorded as skipped. This
# machine asks each once a day, and a table that moved gets its stores (table_stores, above). Each a soft step. Oregon
# goes through the policy monitor's refresh (--only orpuc: its other regulators are the runner's), whose rows go into
# the two large-load rule tables; the refresh needs the data lock, which this whole run holds.
echo "== the known gaps of the runner: CARB's auction prices, CARB's LCFS credit prices, Oregon's dockets"
CARB=carb_auction_allowance_prices
LCFS=carb_lcfs_credit_prices
RULES=large_load_rules
RULES_HELD=large_load_rules_internal
was="$(sha_of "$CARB")"
soft_step dm_carb_auction "$PYTHON" warehouse/connectors/carbon_auctions.py --table carb
table_stores dm_carb_auction_stores "$CARB" "$was"
was="$(sha_of "$LCFS")"
soft_step dm_carb_lcfs "$PYTHON" warehouse/connectors/carb_lcfs.py
table_stores dm_carb_lcfs_stores "$LCFS" "$was"
was_rules="$(sha_of "$RULES")"
was_held="$(sha_of "$RULES_HELD")"
soft_step dm_orpuc_dockets "$PYTHON" warehouse/connectors/policy_monitor_refresh.py --only orpuc
grep -E "SKIPPED for|FAILED for|new rows" runs/daily_dm_orpuc_dockets.out
table_stores dm_orpuc_rules_stores "$RULES" "$was_rules"
table_stores dm_orpuc_held_stores "$RULES_HELD" "$was_held"

# ---- 1d. ERCOT's real-time reserve price adders (session 244) -----------------------------------------------------------
# ERCOT posts the current year's workbook again every week (NP6-792-ER). The connector asks for the list once a day and
# for a workbook only when the list names one whose rows the table does not hold: most days one request and no change.
# The yearly workbooks are on this machine (warehouse/raw/ercot_rt_adders), which is why the step is here and not on
# the runner. A table that moved gets its stores. The live set is loaded by a person or a session (python
# warehouse/supabase/load.py --only '^ercot_rtm_price_adders$'), as for every table only this machine builds.
ADDERS=ercot_rtm_price_adders
echo "== ERCOT's reserve price adders: the list, and a year's workbook when ERCOT posted it again"
was="$(sha_of "$ADDERS")"
soft_step dm_ercot_rt_adders "$PYTHON" warehouse/connectors/ercot_rt_adders.py
table_stores dm_rt_adders_stores "$ADDERS" "$was"

# ---- 1e. the public tables no other schedule refreshed (session 247) ---------------------------------------------------
# Session 218 listed, for each stale public table, the line its schedule needs; the owner's chain prompt of 12 October
# 2026 asked for them. They are one file, sourced here so that its steps use this run's soft_step, table_stores, status
# file and data lock: six steps a day (EIA's daily total interchange, CAISO's and ERCOT's wind and solar forecasts, the
# NRC's reactor status, CAISO's notices, CAISO's evenings), three once a month (CAISO's curtailment reports not yet
# saved, who owns the batteries, the shoulder hours), each table's stores when it moved, and the live-set load of the
# tables only this machine builds. bash warehouse/run_data_machine_tables.sh --list names every step and its command.
. warehouse/run_data_machine_tables.sh

# ---- 1f. the whole country (session 8008, chain 501 step B8) ----------------------------------------------------------
# EIA's six-month files of this half-year and the one before it, asked again (four requests to www.eia.gov), then the
# region and balancing authority tables rebuilt whole from the saved files (eia930_region_hourly.py and
# eia930_ba_interchange_hourly.py, chain 401), net generation by source merged for the two files
# (eia930_region_fuel_hourly.py), and each table that moved through its stores without the Redivis draft (these tables
# are held out of release v1 and are not on Redivis). Then the page files of the whole country (region_files.py: the
# index, demand, mix, trade and event files, each demand file keeping the weather object it had; interchange_pairs.py:
# the four pair tables and trade_matrix.json; industry_page.py: industry.json) and their tests as a group. Each a soft
# step: a failure is recorded and the run goes on, and a group whose tests fail is put back whole.
y="$(date -u +%Y)"; m="$(date -u +%m)"
if [ "$((10#$m))" -le 6 ]; then half_now="${y}_Jan_Jun"; half_before="$((y - 1))_Jul_Dec"; else half_now="${y}_Jul_Dec"; half_before="${y}_Jan_Jun"; fi
echo "== the whole country: EIA-930's six-month files $half_before and $half_now asked again, the region tables rebuilt"
soft_step dm_regions_download "$PYTHON" warehouse/connectors/eia930_region_hourly.py --download-only --files "EIA930_BALANCE_${half_before}.csv" "EIA930_BALANCE_${half_now}.csv"
soft_step dm_interchange_download "$PYTHON" warehouse/connectors/eia930_ba_interchange_hourly.py --download-only --files "EIA930_INTERCHANGE_${half_before}.csv" "EIA930_INTERCHANGE_${half_now}.csv"
REGION_TABLES="eia930_region_hourly eia930_ba_demand_hourly eia930_ba_supply_hourly"
PAIR_SOURCE_TABLES="eia930_region_pair_hourly eia930_ba_interchange_hourly_$((y - 1)) eia930_ba_interchange_hourly_${y}"
PAIR_TABLES="interchange_pair_daily interchange_pair_monthly ba_trade_partners interchange_event_pairs"
declare -A was_t
for t in $REGION_TABLES $PAIR_SOURCE_TABLES eia930_region_fuel_hourly eia930_ba_wind_solar_hourly $PAIR_TABLES; do was_t[$t]="$(sha_of "$t")"; done
if grep -q "^dm_regions_download ok" "$status"; then
  soft_step dm_regions_tables "$PYTHON" warehouse/connectors/eia930_region_hourly.py --from-raw
  soft_step dm_regions_fuel "$PYTHON" warehouse/connectors/eia930_region_fuel_hourly.py --files "EIA930_BALANCE_${half_before}.csv" "EIA930_BALANCE_${half_now}.csv"
  # session 10000 (chain 701, predict data request 10): wind and solar by balancing authority, rebuilt whole from the saved
  # files (a few minutes; no request)
  soft_step dm_ba_wind_solar "$PYTHON" warehouse/connectors/eia930_ba_wind_solar_hourly.py
fi
if grep -q "^dm_interchange_download ok" "$status"; then
  soft_step dm_interchange_tables "$PYTHON" warehouse/connectors/eia930_ba_interchange_hourly.py --from-raw
fi
for t in $REGION_TABLES $PAIR_SOURCE_TABLES eia930_region_fuel_hourly eia930_ba_wind_solar_hourly; do
  if [ "$(sha_of "$t")" != "${was_t[$t]}" ]; then soft_step "dm_stores_$t" "$PYTHON" warehouse/table_stores.py "$t" --no-redivis; fi
done
soft_step dm_region_files "$PYTHON" warehouse/derived/region_files.py
soft_step dm_interchange_pairs "$PYTHON" warehouse/derived/interchange_pairs.py
for t in $PAIR_TABLES; do
  if [ "$(sha_of "$t")" != "${was_t[$t]}" ]; then soft_step "dm_stores_$t" "$PYTHON" warehouse/table_stores.py "$t" --no-redivis; fi
done
soft_step dm_industry_page "$PYTHON" warehouse/derived/industry_page.py
# Session 8012 (chain 505, part C): every balancing authority's own facts (site/data/regions/authority/), from the
# region files just written, EIA-860M, the saved six-month files and the trade and large-load tables
soft_step dm_authority_facts "$PYTHON" warehouse/derived/authority_facts.py
# Session 8012 (chain 505, part D1): the day-ahead demand forecast beside the demand that came (two tables and
# site/data/regions/forecast/), from the six-month files saved above and eia930_ba_demand_hourly
soft_step dm_forecast_error "$PYTHON" warehouse/derived/forecast_error.py
# Session 10000 (chain 701, predict data request 14): EIA-930 demand by sub-region, the last 90 whole days
# (eia930_subba_demand_hourly; EIA's API, 82 sub-regions), refreshed daily as the authority tables are; its stores when it
# moved. On 26 and 27 November 2026 EIA's API answered 504: the step fails then and the table keeps its rows
was_subba="$(sha_of eia930_subba_demand_hourly)"
soft_step dm_subba "$PYTHON" warehouse/connectors/eia930_subba.py
if [ "$(sha_of eia930_subba_demand_hourly)" != "$was_subba" ]; then soft_step dm_stores_subba "$PYTHON" warehouse/table_stores.py eia930_subba_demand_hourly --no-redivis; fi
# Session 10000 (chain 701, data request 1 of docs/state/data_requests_predict.md, chain 730): the ERW's own demand
# forecast, made once a day from the tables as they stand after the EIA-930 refresh; it appends tomorrow's forecast to
# site/data/predict/ledger_demand.csv (never rewriting a row) and rewrites the page files there. No network, no model
soft_step dm_predict "$PYTHON" warehouse/predict/run.py
# Session 10000 (chain 701, predict data request 13): run.py forecasts 64 places since landing row 9 of window2 (about 70
# minutes alone; kept whole, so index.json and scores.json list all 64: the desk's choice), and right after it the hub
# prices' forecast (site/data/predict/price_hubs.json, and a row of ledger_price_hubs.csv a day; about 9 minutes). No network
soft_step dm_predict_price_hubs "$PYTHON" warehouse/predict/price_hubs.py
# Session 10000 (chain 701, data requests 2 and 5 of docs/state/data_requests_predict.md): the two ledgers as the tables
# predict_demand_forecasts and predict_price_forecasts (warehouse/predict/predict_tables.py: every forecast as made, keyed
# by the hour it was made), then each table's stores (the validator, its coverage row, the archive; no Redivis draft
# while its storage is full). No network, no model
soft_step dm_predict_tables "$PYTHON" warehouse/predict/predict_tables.py
soft_step dm_predict_tables_stores_demand "$PYTHON" warehouse/table_stores.py predict_demand_forecasts --no-redivis
soft_step dm_predict_tables_stores_price "$PYTHON" warehouse/table_stores.py predict_price_forecasts --no-redivis
# Session 11200 (chain 760, part D; predict data requests 3, 5 and 17): the walk-forward backtests the run above wrote to
# runs/predict_out as the tables predict_demand_backtest and predict_price_backtest, kept to their last 730 days
# (warehouse/predict/predict_backtest_tables.py), each with its stores (no Redivis from the daily step)
soft_step dm_predict_backtest_tables "$PYTHON" warehouse/predict/predict_backtest_tables.py
soft_step dm_predict_backtest_stores_demand "$PYTHON" warehouse/table_stores.py predict_demand_backtest --no-redivis
soft_step dm_predict_backtest_stores_price "$PYTHON" warehouse/table_stores.py predict_price_backtest --no-redivis
# Session 10000 (chain 701, data request 8 (a) of docs/state/data_requests_predict.md, chain 730): wind and solar by region
# against ERCOT's and CAISO's own forecasts (site/data/predict/wind_solar.json, and a row of ledger_wind_solar.csv a day),
# right after the day's forecast; about a minute. No network, no model
soft_step dm_predict_wind_solar "$PYTHON" warehouse/predict/wind_solar.py
# Session 10000 (chain 701, data request 6 of docs/state/data_requests_predict.md, chain 730): the demand forecast two to
# seven days ahead (site/data/predict/ahead.json), each horizon refit and scored against the same hour a week ago; about
# 25 minutes and 1 GB of memory, right after the day's forecast. No network, no model
soft_step dm_predict_ahead "$PYTHON" warehouse/predict/ahead.py
# Session 10000 (chain 701, the second data request 15 of docs/state/data_requests_predict.md, chain 730): the demand
# forecast's longer backtest from 1 July 2016 (site/data/predict/long_backtest.json, 64 places, by year; about 70
# minutes alone), once a week, on Sundays (UTC): a year's score moves only as new days come in. No ledger, no network
# Chain 900 (session 21037, Samuel's word of 17 December 2026): also on any day the copy on disk was built more than 7
# days ago (warehouse/predict/weekly_due.py). A Sunday build the push guard refused (wip/red-dm-*) left main's older
# copy, and the place files' one-week rule in tests/test_predict.py then failed on every later run until a Sunday passed.
if "$PYTHON" warehouse/predict/weekly_due.py site/data/predict/long_backtest.json "$RUN_WEEKDAY"; then soft_step dm_predict_long_backtest "$PYTHON" warehouse/predict/long_backtest.py; fi
# the second data request 16 of the same file: the day-ahead price forecast's longer backtest from 2016 for the ten price
# places (site/data/predict/long_price.json, by year; about 15 minutes), beside it on Sundays, and on the days its copy
# is more than 7 days old (as above). No ledger, no network
if "$PYTHON" warehouse/predict/weekly_due.py site/data/predict/long_price.json "$RUN_WEEKDAY"; then soft_step dm_predict_long_price "$PYTHON" warehouse/predict/long_price.py; fi
# the data request 18 of the same file: the 35 authorities added two to seven days ahead (site/data/predict/ahead_more.json,
# ahead.py --more; about 70 minutes alone), beside them on Sundays; the daily ahead.json is unchanged. No ledger, no network
if [ "$RUN_WEEKDAY" = "7" ]; then soft_step dm_predict_ahead_more "$PYTHON" warehouse/predict/ahead.py --more; fi
# Session 8013 (chain 505, part D2): the operators' wind and solar forecasts beside the output (site/data/regions/
# renewables_forecast.json), from caiso_wind_solar_forecast and ercot_wind_solar_forecast; no table of its own
soft_step dm_renewable_forecast_error "$PYTHON" warehouse/derived/renewable_forecast_error.py
# Session 8013 (chain 505, part E2): what power costs across the map (site/data/regions/prices_map.json), from the public
# price tables price_compare.py reads; no table of its own
soft_step dm_prices_map "$PYTHON" warehouse/derived/prices_map.py
# Session 8014 (chain 581, part B): every state on one page (site/data/states/), from the EIA and Census tables the
# daily run keeps; no table of its own
soft_step dm_states_page "$PYTHON" warehouse/derived/states_page.py
# Session 8014 (chain 581, part C): where and when power is spare (site/data/curtailment/where_when.json), from the
# curtailment profile, SPP's daily curtailment and the public price tables free_energy.py reads; no table of its own
soft_step dm_where_when "$PYTHON" warehouse/derived/where_when.py
# Session 9000 (chain 601, parts C to G): grid conditions. SPP's and CAISO's binding constraints and price parts, their
# outages and CAISO's WEIM tie transfers, the last ten days asked again (a day already saved is read from the raw files);
# the alerts folded from the three held tables; then the roll-ups and the page files of /congestion and /conditions
since10=$(date -u -d "10 days ago" +%F)
soft_step dm_grid_congestion "$PYTHON" warehouse/connectors/grid_congestion.py --start "$since10"
soft_step dm_grid_outages "$PYTHON" warehouse/connectors/grid_outages.py --start "$since10"
soft_step dm_caiso_tie_flows "$PYTHON" warehouse/connectors/caiso_tie_flows.py
soft_step dm_grid_alerts "$PYTHON" warehouse/derived/grid_alerts.py
soft_step dm_congestion_page "$PYTHON" warehouse/derived/congestion_page.py
soft_step dm_conditions_page "$PYTHON" warehouse/derived/conditions_page.py
for t in constraints_binding_hourly price_congestion_hourly constraints_binding_monthly price_congestion_monthly generation_outages_hourly grid_all_alerts caiso_tie_flows_5min; do soft_step "dm_stores_$t" "$PYTHON" warehouse/table_stores.py "$t" --no-redivis; done
# Session 8014 (chain 581, part F1): batteries by balancing authority and by state (site/data/storage/places.json), from EIA-860M
soft_step dm_storage_places "$PYTHON" warehouse/derived/storage_places.py
# Session 8014 (chain 581, part F2): the queues outside the seven grids by owner and state (site/data/queue_places.json), after the states' files
soft_step dm_queue_places "$PYTHON" warehouse/derived/queue_places.py
# Session 30034 (chain 970, rows C990-24 and C990-36): Supply and trade's page file whole (site/data/supply.json), the fuel
# burned for power with it, which the runner's Saturday build leaves out: on Sundays, and on any day its copy is more
# than a week old. And the known faults' table with the site's copy (site/data/data_faults.json), only on a day the
# register (warehouse/faults/faults.yaml) says something else than the copy does: until now a person ran it, and the page
# said eight fixes were waiting for approval three weeks after the last was approved
if "$PYTHON" warehouse/predict/weekly_due.py site/data/supply.json "$RUN_WEEKDAY"; then soft_step dm_supply_page "$PYTHON" warehouse/derived/page_keep.py supply; fi
soft_step dm_data_faults "$PYTHON" warehouse/derived/data_faults.py --snapshot --if-changed
soft_step dm_stores_known_data_faults "$PYTHON" warehouse/table_stores.py known_data_faults --no-redivis
for t in eia930_forecast_error_hourly eia930_forecast_error_daily; do soft_step "dm_stores_$t" "$PYTHON" warehouse/table_stores.py "$t" --no-redivis; done

# ---- 2. ERCOT's load zones --------------------------------------------------------------------------------------------
echo "== ERCOT's load zone prices: the daily refresh (the count against the ceiling is in runs/daily_dm_ercot_zone_prices.out)"
before="$(sha256sum "warehouse/output/$ZONES.csv" | cut -d' ' -f1)"
soft_step dm_ercot_zone_prices "$PYTHON" warehouse/connectors/ercot_zone_prices.py --refresh
grep -E "counted against the ceiling|STOPPED before|not asked again|: saved " runs/daily_dm_ercot_zone_prices.out
after="$(sha256sum "warehouse/output/$ZONES.csv" | cut -d' ' -f1)"
if grep -q "(this run [0-9]*: 0 new, 0 replaced" runs/daily_dm_ercot_zone_prices.out || [ "$before" = "$after" ]; then
  echo "$ZONES: no new row today; the stores are left as they are"
  echo "dm_zone_stores skipped: no new row in $ZONES" >> "$status"
else
  echo "== $ZONES gained rows: the validator (a gate), then its coverage row, the archive and the Redivis draft"
  "$PYTHON" warehouse/validate/erw_validate.py "warehouse/output/$ZONES.csv" > runs/data_machine_validate.out 2>&1
  rc=$?
  echo "validator exit=$rc (runs/data_machine_validate.out)"
  if [ "$rc" -ne 0 ]; then
    echo "dm_zone_stores failed: the validator exited $rc on $ZONES; coverage, the archive and the Redivis draft were not run" >> "$status"
    "$PYTHON" warehouse/health.py record --step "dm_zone_validate" --status failed --reason "erw_validate.py exit $rc on $ZONES"
  else
    "$PYTHON" warehouse/metadata/build_coverage.py --only "^${ZONES}\$" > runs/data_machine_coverage.out 2>&1
    rc=$?
    echo "coverage exit=$rc (runs/data_machine_coverage.out)"
    if [ "$rc" -ne 0 ]; then
      echo "dm_zone_stores failed: build_coverage.py exited $rc; the archive and the Redivis draft were not run" >> "$status"
      "$PYTHON" warehouse/health.py record --step "dm_zone_coverage" --status failed --reason "build_coverage.py exit $rc"
    else
      soft_step dm_zone_archive "$PYTHON" warehouse/archive/archive.py write --tables "^${ZONES}\$"
      soft_step dm_zone_redivis "$PYTHON" warehouse/redivis/upload.py --tables "$ZONES"
    fi
  fi
fi

# Session 10000 (chain 701, predict data request 19): SPP's mid-term load forecast beside its actual load, the 09:00 central
# file of each of the last 10 days (a file saved in warehouse/raw/spp_mtlf/ is reused; 11 requests at most), and the
# table's stores when it moved
was_spp="$(sha_of spp_mtlf_hourly)"
soft_step dm_spp_mtlf "$PYTHON" warehouse/connectors/spp_mtlf.py
table_stores dm_spp_mtlf_stores spp_mtlf_hourly "$was_spp"

# ---- 3. the page files ------------------------------------------------------------------------------------------------
echo "== the page files (each rebuilt from the tables here; a failed builder leaves its file as it was)"
soft_step dm_datacenter_page "$PYTHON" warehouse/derived/datacenter_page.py
# Session 10000 (chain 701, data request 6 of docs/state/data_requests_forecast.md): the announced datacenters, from chain
# 740's evidence rows (warehouse/forecast/datacenter_announced_rows.json); no request; its stores when it moved
was_dca="$(sha_of datacenter_announced)"
soft_step dm_datacenter_announced "$PYTHON" warehouse/derived/datacenter_announced_table.py
table_stores dm_datacenter_announced_stores datacenter_announced "$was_dca"
soft_step dm_capture_price "$PYTHON" warehouse/derived/capture_price.py --cache-dir runs/capture_cache
soft_step dm_curtailment_shares "$PYTHON" warehouse/derived/curtailment_shares.py
soft_step dm_free_energy "$PYTHON" warehouse/derived/free_energy.py
soft_step dm_curtailment_worth "$PYTHON" warehouse/derived/curtailment_worth.py
# Session 284: the price board, on the machine that holds ERCOT's history. The runner builds it every day too, and
# page_keep.py takes a row of either build only where it is no older and no shorter than the held one: so the runner's
# rows of the fuels and the other grids stand, and ERCOT's are refreshed here (the runner's are a rolling window).
soft_step dm_board_page "$PYTHON" warehouse/derived/page_keep.py board
# Session 10000 (chain 701, part D, the owner's ruling of 26 November 2026 gave the SEC a contact address): the listed
# energy companies and their filed statements from SEC EDGAR (warehouse/connectors/sec_edgar.py; the contact string from
# .env, four requests a second at most): the tickers file and a submissions file for each company new to it, then the XBRL
# facts of each company that filed a 10-Q or 10-K since the last run (EDGAR's daily form indexes); each table's stores
# (the validator, its coverage row, the archive; no Redivis draft from the daily step)
soft_step dm_sec_universe "$PYTHON" warehouse/connectors/sec_edgar.py universe
soft_step dm_sec_universe_stores "$PYTHON" warehouse/table_stores.py equity_universe --no-redivis
soft_step dm_sec_fundamentals "$PYTHON" warehouse/connectors/sec_edgar.py fundamentals
soft_step dm_sec_fundamentals_stores "$PYTHON" warehouse/table_stores.py equity_fundamentals_quarterly --no-redivis
# Session 10000 (chain 701, part D4): the equities page files (docs/state/page_files_equities.md), from the warehouse's own
# tables: the segments, the companies and their statements from the SEC tables above; share prices and index levels stay
# held until a source a license allows is read (docs/reviews/equities-sources-2026-11-26.md)
soft_step dm_equity_pages "$PYTHON" warehouse/derived/equity_page_files.py
# Session 11200 (chain 760, part B): where the next gigawatts can go, every count side by side for the 13 regions, the
# seven operators and the authorities of 5,000 MW (docs/state/page_files_siting_regions.md), from the tables above
# EIA's hourly CO2 workbooks of the larger authorities outside the markets and of the 13 regions, once a week: a table of
# this machine alone (eia930_more_emissions, data request 111, session 11808). They are not in eia930_all_emissions, which
# GitHub's run keeps from day to day and restores each morning: with them it would be five times its size, and the archive
# refused the copy (413, 30 November 2026). A period's intensity needs 80 percent of its hours (siting_regions.py).
if [ "$RUN_WEEKDAY" = "7" ]; then
  soft_step dm_emissions_more "$PYTHON" warehouse/connectors/eia930_emissions.py --more --days 14
  soft_step dm_stores_eia930_more_emissions "$PYTHON" warehouse/table_stores.py eia930_more_emissions --no-redivis
fi
soft_step dm_siting_regions "$PYTHON" warehouse/derived/siting_regions.py
# Session 30103: each grid's peak and capacity in the All grids tab's file, from grid_peak_vs_capacity as the refresh
# step (dm_refresh_due) leaves it. That key alone: the file's other keys are still built by hand
soft_step dm_siting_headroom "$PYTHON" warehouse/derived/siting_page.py --peak-capacity
# Chain 1013 (session 49302): the grid's hourly carbon intensity in the same tab's carbon.json, that key alone. No
# schedule built it (hours to 12 November 2026, as a session left them), and on 30 December California's price window
# reached a December the file did not hold: under 90 percent of the electrolyzer's hours, the annual rate on the tab, and
# tests/test_session707.py refused the night's commit. The table first: GitHub's daily run builds carbon_intensity_hourly,
# and dm_sync left this machine's copy as it was from 2 December (rebuilt from the archive with more rows than the
# Redivis draft, so each day after it was "diverged", which the sync reports and does not replace without --refresh)
soft_step dm_carbon_table "$PYTHON" scripts/sync.py --no-git --refresh --tables '^carbon_intensity_hourly$'
soft_step dm_siting_carbon "$PYTHON" warehouse/derived/siting_page.py --carbon-hourly
# Session 349: the project map's copy (site/data/map.json, and map_v2.json for /resources), rebuilt each day from the
# energy_projects this machine holds after the sync, so the queue positions placed by a city or a town (session 349)
# and the day's queues reach /map without waiting for the monthly run. The same builder the monthly run calls.
soft_step dm_project_map "$PYTHON" warehouse/scheduled.py project_map
# Session 181, the scanner: after the sync this machine holds the day's tables and the full histories, so the daily
# scan runs here (about four minutes; it reads tables and writes none). The run is kept under runs/scanner/<date>/ and
# its drafts are added to the internal review list (public.scanner_drafts); a draft raised before is never raised
# twice. No model call. A soft step: a failure is recorded in erw_health and never stops this run.
soft_step dm_scanner "$PYTHON" warehouse/analysis/findings/findings_scanner.py --daily
# Session 336 (session 316's request): EIA's own figure beside each open record draft of an EIA table, which the approval
# route needs. EIA is asked once per draft and month (a draft that carries its month's figure is not asked again), so
# most days this asks nothing. A soft step: a figure not read leaves the draft without one, recorded in erw_health.
soft_step dm_publisher_figure "$PYTHON" warehouse/analysis/findings/publisher_figure.py
# Session 361 (the chain of 20 October 2026): the Research cards computed again from the day's tables, after the scan,
# with their Newey-West errors and the round's line; one record line a card in warehouse/metadata/findings_recompute.csv.
# A finding whose table is not here keeps its card; a step that fails puts the cards back as committed (below).
soft_step dm_findings_recompute "$PYTHON" warehouse/analysis/findings/card_statistics.py --recompute
# Session 489 (the landing, 21 October 2026): the cards' own tests, after the recompute. Its first committed run (c8aa37ff) moved
# numbers that tests a landing must pass hold to the cards as built (sessions 173, 174, 182, 274 and 381), and every
# task/ branch then failed its checks. A failing test puts the cards back as committed (below), as a page file's own
# test does, until a person rules which gives way: the tests or the recompute.
PYTHONPATH=tests soft_step dm_test_findings "$PYTHON" -m unittest test_session173 test_session174 test_session182 test_session274 test_session381

# a file whose builder failed, or whose own test fails, is put back as the last commit has it: never a half-built file
put_back() {  # put_back <step> <path...>
  local name="$1"; shift
  if grep -q "^${name} failed" "$status"; then
    echo "$name failed: $* put back as committed"
    git checkout -- "$@" 2>/dev/null || true
  fi
}
put_back dm_datacenter_page site/data/datacenter
put_back dm_findings_recompute site/data/findings site/public/findings
put_back dm_test_findings site/data/findings site/public/findings
# Session 3779 (chain 212): the cross-check rows of the Research note that name a card's figure (test 538), written
# again from the cards as they now stand; on 9 and 10 November queue_divorce's recompute (22,348 requests since session
# 3009's read_table fix) no longer matched the row and the whole refresh was put back. Our figure and the gap only.
soft_step dm_cross_check_rows "$PYTHON" warehouse/analysis/findings/cross_check_rows.py
put_back dm_capture_price site/data/seller/capture.json
put_back dm_curtailment_shares site/data/curtailment/shares.json
put_back dm_free_energy site/data/curtailment/free_energy.json
put_back dm_curtailment_worth site/data/curtailment/worth.json
if command -v node >/dev/null 2>&1 && [ -d site/node_modules ]; then
  page_test() {  # page_test <name> <script> <path...>
    local name="$1" script="$2"; shift 2
    [ -f "site/scripts/$script" ] || return 0
    (cd site && node "scripts/$script") > "runs/data_machine_${name}.out" 2>&1
    local rc=$?
    echo "$script exit=$rc (runs/data_machine_${name}.out)"
    if [ "$rc" -ne 0 ]; then
      echo "$name failed: site/scripts/$script exited $rc; $* put back as committed" >> "$status"
      "$PYTHON" warehouse/health.py record --step "$name" --status failed --reason "site/scripts/$script exit $rc"
      git checkout -- "$@" 2>/dev/null || true
    else
      echo "$name ok" >> "$status"
    fi
  }
  page_test dm_test_capture test-capture.mjs site/data/seller/capture.json
  page_test dm_test_freeenergy test-freeenergy.mjs site/data/curtailment/shares.json site/data/curtailment/free_energy.json site/data/curtailment/worth.json
  page_test dm_test_datacenter test-datacenter-rule.mjs site/data/datacenter
else
  echo "node or site/node_modules is not here: the files' own tests were not run" | tee -a "$status"
fi
# Session 190: the hours of /cost-of-power's default case as the page's files now hold them, for the page's download
# and its do-file (tests/test_session190_replication.py holds the CSV to those files). After the files are final:
# a datacenter file put back above is the one exported. It reads no table and writes nothing but the CSV.
soft_step dm_datacenter_export "$PYTHON" warehouse/derived/datacenter_hourly_export.py
# Session 582: the carbon file beside it (the answer "How clean"), read from the live set with the public key. Until
# now only a session wrote it, so its months and its hourly window fell behind the page's (on 22 October 2026 the
# tonnes a year read 265,548 against the page's 265,549, and the window 10,160 hours against 10,141). It writes
# nothing when a read fails.
soft_step dm_datacenter_carbon "$PYTHON" site/scripts/write-datacenter-carbon.py
# Session 3779 (chain 212): the files the replication tests hold to the page, written from the page's own code on the
# files above, so a refresh no longer fails them by moving a figure read by hand (the runs of 9 and 10 November put
# every refresh back on tests 1491 and 720). The All grids tab's two research cards (site/scripts/siting-card.mjs,
# test 720: the cards are the tab's figures for the same files) and the datacenter replication's page figures
# (replication/datacenter/figures_of_the_page.py, test 1491: the published mirror is still a second code held to them).
soft_step dm_siting_card node site/scripts/siting-card.mjs
soft_step dm_datacenter_figures "$PYTHON" replication/datacenter/figures_of_the_page.py
# Session 3803 (chain 215): Research's replication page figures (replication/analysis/page_figures.json, test 3701)
# written again from the cards as they now stand, after the siting cards above. On 12 November the refreshed siting cards
# moved their callouts and test 3701, whose script compares the downloads' replication with the committed figures,
# refused the run's commit at the push guard.
soft_step dm_analysis_figures "$PYTHON" replication/analysis/figures_of_the_page.py

# ---- 3b. the battery page's downloads, the generator page's builders and its hourly CSV (session 204) -----------------
# Each through warehouse/scheduled.py (it skips with the reason where an input is not here), each a soft step. After
# the page files above: the generator's builders read the capture file as it now stands (put back above if its builder
# or its test failed). The seller's model writes a table as well as the snapshot, so it gets its stores when it moved.
echo "== the battery page's downloads (a file whose hours and months are as held is left as it is)"
# Session 10000 (chain 701, part C2): first the stack itself, here where ERCOT's price history is held. The runner builds
# it without that history, so a day its rolling table lacks is left out there: 15 October 2026 (iso_rtm_hub_prices holds
# none of its hours; ercot_all_hub_prices_history holds all 96), and both downloads failed from 24 November against a
# table whose October held 29 days to their 30. Built and stored here, the archive's copy is the one the runner restores,
# and its keep_fuller keeps a month whose earlier rows held more days, so the page, the table and the files agree.
was_bs="$(sha_of battery_stack_monthly)"
was_bss="$(sha_of battery_stack_stress_daily)"
soft_step dm_battery_stack "$PYTHON" warehouse/derived/battery_stack.py
table_stores dm_battery_stack_stores battery_stack_monthly "$was_bs"
table_stores dm_battery_stack_stores_stress battery_stack_stress_daily "$was_bss"
soft_step dm_battery_dispatch_export "$PYTHON" warehouse/scheduled.py battery_dispatch_export
soft_step dm_battery_scenario_steps "$PYTHON" warehouse/scheduled.py battery_scenario_steps
# Chain 820, session 15005 (the laptop's row FW8): the battery tab's CO2 row (internal view) follows the stack's months;
# without this step the first new month turned every cell to "not held". The builder refuses unless its default cell
# reproduces battery_stack_monthly, and --keep-same leaves the files alone when no figure moved (about 5 minutes)
soft_step dm_battery_carbon "$PYTHON" warehouse/derived/battery_carbon.py --keep-same --hours-csv site/public/battery/erw_2026_battery_carbon.csv
# Chain 840, session 15802: the same row at EPA AVERT's marginal rate, beside it, over the same months and days (it reads
# epa_avert_marginal_co2_hourly, which epa_avert.py writes once; skipped while that table is not on the machine)
soft_step dm_battery_carbon_marginal "$PYTHON" warehouse/derived/battery_carbon_marginal.py --keep-same --hours-csv site/public/battery/erw_2026_battery_carbon_marginal.csv
echo "== the generator page's builders and its hourly CSV"
# SWITCHED OFF UNTIL SIX TESTS ARE CHANGED: GENERATOR=1 runs the three steps of the snapshot's group. The snapshot, the
# table merchant_revenue_monthly, the hub files and the CSV move together or not at all (the CSV is checked against the
# snapshot, the hub files and the table against it). On 12 October 2026 six tests that a landing must pass still held
# the CSV to its export of 7 October: four of tests/test_session183_replication.py (72,384 rows, the last hour
# 2026-10-03T04:00:00Z, the last local day 2026-10-02, 72 blank hours) and two of tests/test_session199.py (the capture
# build its header names, and the list of dated records, which a daily export lengthens by one a day). A re-export
# fails them, so the group below would put the files back every day, after the table had already moved and could not
# be put back (the archive keeps no return to an earlier value). Session 204 ran the three once, saw this, and left
# them here for a session that may change those tests (archive/sessions/SESSION_204_REPORT.md). The hybrid's hours are
# not of that group and run every day.
MERCHANT=merchant_revenue_monthly
GENERATOR_OK=0
if [ "${GENERATOR:-0}" = "1" ]; then
  was="$(sha_of "$MERCHANT")"
  soft_step dm_merchant_revenue "$PYTHON" warehouse/scheduled.py merchant_revenue
  table_stores dm_merchant_stores "$MERCHANT" "$was"
  if grep -q "^dm_merchant_revenue ok" "$status"; then
    soft_step dm_merchant_hubs "$PYTHON" warehouse/scheduled.py merchant_hubs
    soft_step dm_generator_hourly_export "$PYTHON" warehouse/scheduled.py generator_hourly_export
  else
    # the hub files are checked against the snapshot and the CSV is written from it: without today's snapshot neither is built
    echo "dm_merchant_hubs skipped: dm_merchant_revenue did not finish" >> "$status"
    echo "dm_generator_hourly_export skipped: dm_merchant_revenue did not finish" >> "$status"
  fi
else
  echo "the snapshot, the hub files and the hourly CSV: switched off (GENERATOR=1 runs them; six tests still hold the CSV to its export of 7 October 2026)"
  for s in dm_merchant_revenue dm_merchant_hubs dm_generator_hourly_export; do
    echo "$s skipped: switched off until the tests that hold the CSV to its export of 7 October 2026 are changed (GENERATOR=1)" >> "$status"
  done
fi
soft_step dm_seller_hybrid "$PYTHON" warehouse/scheduled.py seller_hybrid

# Session 30001 (chain 970): the page files both daily runs build (the board, the data center years) are resolved by the
# same script, and commits left here by earlier nights are replayed one after another, each with conflicts of its own, so
# the resolver is asked again at each stop (it was asked once, and three nights' commits stayed here from 18 December).
mains_kept=""
resolve_stops() {
  local n
  for n in $(seq 1 20); do
    [ -n "$(git diff --name-only --diff-filter=U)" ] && [ -f scripts/resolve_metadata.py ] || return 1
    mkdir -p runs
    if ! "$PYTHON" scripts/resolve_metadata.py > runs/data_machine_resolve_metadata.out 2>&1; then
      echo "a conflict outside the generated files: $(tail -1 runs/data_machine_resolve_metadata.out | cut -c1-400)"
      return 1
    fi
    # session 30091: the page sets a landing of the night rebuilt are main's; the record of the push names them
    mains_kept="$mains_kept$(sed -n "s/^kept from main, the next run builds it again: / /p" runs/data_machine_resolve_metadata.out | tr -d '\r\n')"
    if GIT_EDITOR=true git rebase --continue > /dev/null 2>&1; then
      echo "the generated files' conflicts resolved (scripts/resolve_metadata.py), $n stops: rebase exit=0"
      return 0
    fi
  done
  return 1
}
# Each group's own tests, on the files as they now stand and the tables on this machine. A group one of whose steps
# did not finish, or one of whose tests fails, is put back whole as the last commit has it: main never gets a file
# its own tests refuse, or half of a group. (The table merchant_revenue_monthly is not in git and stays as written.)
group() {  # group <name> <steps, spaced> <test modules, spaced> -- <path...>
  local name="$1" steps="$2" tests="$3"; shift 4
  local s rc=0 why=""
  for s in $steps; do
    grep -q "^$s ok" "$status" || { why="$s did not finish"; break; }
  done
  if [ -z "$why" ]; then
    "$PYTHON" -m unittest $tests > "runs/data_machine_${name}.out" 2>&1
    rc=$?
    echo "$name: unittest $tests exit=$rc (runs/data_machine_${name}.out)"
    [ "$rc" -ne 0 ] && why="its tests exited $rc ($tests)"
  fi
  if [ -n "$why" ]; then
    echo "$name failed: $why; $* put back as committed" >> "$status"
    "$PYTHON" warehouse/health.py record --step "$name" --status failed --reason "$why; the group was put back as committed"
    git checkout -- "$@" 2>/dev/null || true
    return 1
  fi
  echo "$name ok" >> "$status"
}
group dm_test_battery_dispatch "dm_battery_dispatch_export" "tests.test_session178" -- site/public/battery/erw_2026_battery_dispatch.csv
group dm_test_battery_steps "dm_battery_scenario_steps" "tests.test_session179" -- site/data/battery_scenario_steps.json
group dm_test_battery_carbon "dm_battery_carbon" "tests.test_session15001" -- site/data/battery_carbon.json site/public/battery/erw_2026_battery_carbon.csv
group dm_test_battery_carbon_marginal "dm_battery_carbon_marginal" "tests.test_session15802" -- site/data/battery_carbon_marginal.json site/public/battery/erw_2026_battery_carbon_marginal.csv   # chain 840: its own group, so a fault here never puts the average file back
if [ "${GENERATOR:-0}" = "1" ]; then
  GENERATOR_OK=1
  group dm_test_generator "dm_merchant_revenue dm_merchant_hubs dm_generator_hourly_export" \
    "tests.test_session51 tests.test_session183 tests.test_session183_replication tests.test_session186 tests.test_session199" -- \
    site/data/merchant_snapshot.json site/data/seller/hubs site/public/seller/erw_2026_generator_hourly.csv || GENERATOR_OK=0
fi
group dm_test_hybrid "dm_seller_hybrid" "tests.test_session162" -- site/data/seller/hybrid.json site/public/seller/prices
# session 284: the board's Python tests (the node test's newest-week check of the top twelve fails whenever EIA posts its
# spot prices late, as on 14 October 2026, which would put back an ERCOT refresh that has nothing to do with it)
group dm_test_board "dm_board_page" "tests.test_session132 tests.test_session240" -- site/data/board.json site/public/board
# session 3206: the files the replication and cross-check tests hold to their recorded figures. The run of 6 November
# (e475f7069) committed a refresh of the datacenter and findings files that broke four of them on main (190, 1491,
# 538, 720; chain 184 put the files back): those tests read the committed files, so a refresh that moves a recorded
# figure is put back here, whole, until the tests or their recorded figures follow the refresh.
# Session 3967 (chain 278): the run of 14 November moved the datacenter's figures (its carbon file past the prices'
# last hour), and tests 5074 (Datacenter) and 5502 (the signature pack, which quotes those figures) refused the whole
# commit in the push guard, the other groups' 250 files with it. They join the group, with 5074's Analysis class.
group dm_test_replication "dm_datacenter_page dm_datacenter_export dm_datacenter_carbon dm_siting_card dm_datacenter_figures dm_findings_recompute dm_cross_check_rows dm_analysis_figures" \
  "tests.test_session190_replication tests.test_session1491 tests.test_session538 tests.test_session720 tests.test_session3701 tests.test_session5074.Datacenter tests.test_session5074.Analysis tests.test_session5502" -- \
  site/data/datacenter site/public/datacenter site/data/findings site/public/findings \
  replication/datacenter/page_figures.json replication/datacenter/page_figures.csv docs/methods/automated_analysis_findings.md \
  replication/analysis/page_figures.json replication/analysis/page_figures.csv
# Session 7014 (chain 301): the mix and curtailment profiles' page files, built by the weekly table steps above
# (dm_mix_profile, dm_curtailment_profile in warehouse/run_data_machine_tables.sh, which also store their tables): on a
# week they ran, the monthly job's tests of those files, and a refused build is put back whole.
if grep -qE "^(dm_mix_profile|dm_curtailment_profile) ok" "$status"; then
  group dm_monthly_profiles "dm_mix_profile dm_curtailment_profile"     "tests.test_session94 tests.test_session98 tests.test_session133 tests.test_session144_page" --     site/data/curtailment_profile.json site/data/mix
fi
# Session 8008 (chain 501 step B8): the whole country's page files and industry.json, with the tests that hold them to
# their contract (docs/state/page_files_regions.md); a refused build is put back whole.
group dm_test_regions "dm_region_files dm_interchange_pairs dm_industry_page dm_authority_facts dm_forecast_error dm_renewable_forecast_error dm_prices_map" "tests.test_session8001_regions_pages tests.test_session8002_interchange_pairs tests.test_session8012_authority_facts tests.test_session8012_forecast_error tests.test_session8013_renewable_forecast tests.test_session8013_prices_map" --   site/data/regions site/data/industry.json

# Session 8014 (chain 581, part B): the states' page files, with the test that holds them to their contract; a refused
# build is put back whole.
group dm_test_states "dm_states_page" "tests.test_session8014_states tests.test_session9000_states_laws" -- site/data/states
# Session 9000 (chain 601): the congestion and conditions files, held to their contract (docs/state/page_files_conditions.md)
group dm_test_conditions "dm_congestion_page dm_conditions_page" "tests.test_session9000_congestion tests.test_session9000_conditions" -- site/data/conditions
# Session 11200 (chain 760): the siting regions files, held to their contract; a refused build is put back whole
group dm_test_siting_regions "dm_siting_regions" "tests.test_session11200_siting_regions" -- site/data/siting/regions
group dm_test_siting_headroom "dm_siting_headroom" "tests.test_session30103_headroom" -- site/data/siting/headroom.json
group dm_test_siting_carbon "dm_siting_carbon" "tests.test_session707 tests.test_session49302_carbon_hourly" -- site/data/siting/carbon.json
group dm_test_where_when "dm_where_when" "tests.test_session8014_where_when" -- site/data/curtailment/where_when.json
group dm_test_storage_places "dm_storage_places dm_queue_places" "tests.test_session8014_storage_places" -- site/data/storage/places.json site/data/queue_places.json

# Session 49201 (chain 1011): the data files of the three design pages (/design/front, /design/grid, /design/board; in
# review), so that they do not stand at the week they were built by hand. Here, after every group above: the builder reads
# the page files as this run leaves them (the regions' and the forecast's files, the board, the data center years, each
# tool's own file; a group that was put back is read as committed) and the tables on this machine. Two sets, each its own
# step, each built in runs/design_pages_stage and put in place whole or not at all:
#   the board   board_all.json and board_open.json, from site/data/board.json and site/public/board/s as they now stand;
#   the week    home.json (design985) and week, front, yardstick, count, board, grid and both (design1001): the last whole
#               week, Sunday to Saturday, that every input holds to its last Eastern hour. In the three days after a
#               Saturday the week before may still be the newest held, which is said and is no failure; after that the
#               step fails with the input that ends first, and the old week's files stay (the pages name their week by
#               its dates). It never puts an older week in place of the one shown.
# A missing input, a held series or a held grid's name in a price file fails the step with the exact reason (its last
# line), recorded as any failed step; the run goes on. --held-check: the new files are read by warehouse/held_public.py
# at once and taken out again on a find, so that a find here never stops the night's commit. No network, no model, no
# write to warehouse/output (so no lock). Then each set's own tests; a set they refuse is put back as committed.
soft_step dm_design_board "$PYTHON" warehouse/derived/design_pages.py --only board --held-check
soft_step dm_design_week "$PYTHON" warehouse/derived/design_pages.py --only week --held-check
group dm_test_design_board "dm_design_board" "tests.test_session49201_design_pages.TheFilesInPlace.test_the_board_set" -- site/data/design1001/board_all.json site/data/design1001/board_open.json
group dm_test_design_week "dm_design_week" "tests.test_session49201_design_pages.TheFilesInPlace.test_the_week_set" -- site/data/design985/home.json site/data/design1001/week.json site/data/design1001/front.json site/data/design1001/yardstick.json site/data/design1001/count.json site/data/design1001/board.json site/data/design1001/grid.json site/data/design1001/both.json

# Session 10000 (chain 701, data request 8 (b), chain 730): the real-time hub price beside the day-ahead price
# (site/data/predict/rt_price.json, and ledger_rt_price.csv), the run's last step so it runs as late as the run goes
# (about 20:30 to 21:30 UTC). The request asks for 22:00 or later, when tomorrow's day-ahead prices are held; on a day they
# are not held yet the script writes its file without tomorrow's forecast and says so, as the request allows. No network
soft_step dm_predict_rt_price "$PYTHON" warehouse/predict/rt_price.py

# ---- 4. the commit ----------------------------------------------------------------------------------------------------
echo "== status"
cat "$status"
if [ "${COMMIT:-1}" = "0" ]; then
  echo "COMMIT=0: nothing committed"
  exit 0
fi
# Session 11810 (chain 790, Samuel's order of 29 November 2026): held data stays out of public files. This machine holds
# the tables, so the held rows' own figures are looked for; anything new stops the commit, and the files stay uncommitted.
if ! "$PYTHON" warehouse/held_public.py > runs/daily_held_public.out 2>&1; then
  tail -20 runs/daily_held_public.out
  "$PYTHON" warehouse/health.py record --step "dm_held_public" --status failed --reason "$(tail -1 runs/daily_held_public.out | cut -c1-300)"
  echo "held data in a public file: nothing is committed (runs/daily_held_public.out names each file)"
  exit 0
fi
tail -1 runs/daily_held_public.out
branch="$(git rev-parse --abbrev-ref HEAD)"
if [ "$branch" != "main" ]; then
  echo "this checkout is on $branch, not main: the files are built and left uncommitted" | tee -a "$status"
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status skipped --reason "the checkout is on $branch, not main"
  exit 0
fi
for p in "${PAGE_PATHS[@]}" "${META_PATHS[@]}"; do
  [ -e "$p" ] && git add -- "$p"
done
# session 361: the recomputed Research cards, the files git already holds only (a card run with other inputs by hand
# stays out of the commit)
git add -u -- site/data/findings site/public/findings
# session 204: the generator export's record of the day, with the CSV that names it
[ "${GENERATOR_OK:-0}" = "1" ] && [ -e "$RECORD_PATH" ] && git add -- "$RECORD_PATH"
if git diff --cached --quiet; then
  echo "nothing changed today: no commit"
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status skipped --reason "no page file changed"
  exit 0
fi
ok="$(awk '$2=="ok"{print $1}' "$status" | tr '\n' ' ' | sed 's/ $//')"
bad="$(grep -E ' failed' "$status" | cut -d: -f1 | tr '\n' ' ' | sed 's/ $//')"
git commit --quiet -m "Page files $day (the data machine's daily run): ok: ${ok:-none}${bad:+; failed: $bad}"
rc=$?
echo "commit exit=$rc"
if [ "$rc" -ne 0 ]; then
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status failed --reason "git commit exit $rc"
  exit 0
fi
if [ "${PUSH:-1}" = "0" ]; then
  echo "PUSH=0: committed, not pushed"
  exit 0
fi
# Session 305: a tracked file this run does not commit (a table kept in git, news_stories.csv among them, rewritten on this
# machine by an earlier session) stopped `git pull --rebase` with exit 128 ("You have unstaged changes") on 15 and 17
# October, so the day's page files stayed here. Such files are set aside in a named stash first, never discarded, and
# left there (main's copy is the record of a table kept in git); `git stash list` shows them.
left="$(git diff --name-only)"
if [ -n "$left" ]; then
  git stash push --quiet -m "dm_commit $day: tracked files the data machine's run did not commit (session 305)" -- $left
  echo "set aside in a stash before the pull: $(echo "$left" | paste -sd ' ' -)"
fi
git pull --rebase --quiet origin main
rc=$?
echo "pull exit=$rc"
# Session 3803 (chain 215): package/llms.txt is generated from coverage.csv and sources.csv (scripts/build_llms.py), and
# both this run and any landing of the day rewrite its header lines, so a landing between this run's sync and its push
# stopped the rebase on that file alone (12 November 2026: chain 215's landing at 18:03 UTC, this run's commit left here).
# When it is the one file the rebase cannot merge, it is written again from the merged metadata and the rebase goes on;
# any other conflict stops the push as before.
# Session 11200 (chain 760, part E): from 21 to 28 November the rebase stopped nearly every night on the other generated
# metadata too (coverage.csv, sources.csv, the archive manifest, the Redivis record, docs/coverage.md), and a session
# replayed the day by hand. When every unmerged file is one of those (or llms.txt), scripts/resolve_metadata.py takes each
# table's row from the side with the later run, as those replays did, and the rebase goes on; any other conflict stops
# the push as before.
if [ "$rc" -ne 0 ] && [ "$(git diff --name-only --diff-filter=U)" = "package/llms.txt" ]; then
  "$PYTHON" scripts/build_llms.py > /dev/null 2>&1 && git add package/llms.txt && GIT_EDITOR=true git rebase --continue > /dev/null 2>&1
  rc=$?
  echo "the catalogue's conflict written again from the merged metadata (scripts/build_llms.py): rebase exit=$rc"
fi
if [ "$rc" -ne 0 ]; then
  resolve_stops && rc=0
fi
if [ "$rc" -ne 0 ]; then
  git rebase --abort 2>/dev/null || true
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status failed --reason "git pull --rebase exit $rc: committed here, not pushed"
  echo "main moved in a way the commit could not follow: committed here, not pushed"
  exit 0
fi
# Session 3751 (chain 211; chain 208's note, docs/state/main_red_2026-11-06.md, "Not changed by this chain"): the whole
# suite on a clean copy of the commit before the push. From 7 to 12 November 2026 this machine's page files (board.json,
# the seller's capture file) made the suite red while the bots that run it were refused at their own guard
# (docs/state/main_red_2026-11-11.md). A red commit goes to wip/red-dm-<day> with one failed dm_commit row naming the
# tests, and this checkout returns to origin/main so the next day's commit does not carry it.
# Session 7020 (chain 301): main can move during the guard's suite (about ten minutes), and a single push is then refused,
# as the GitHub daily run's was on 16 November when a landing merged during its suite. A refused push rebases onto the
# new main and the guard runs again on the rebased commit, up to three times; a conflict stops it as above.
for try in 1 2 3; do
  if ! "$PYTHON" scripts/push_guard.py --who "data machine daily" --step "dm_commit" --red-branch "wip/red-dm-$day"; then
    echo "the suite failed on the commit: pushed to wip/red-dm-$day, not to main"
    git reset --quiet --keep origin/main || echo "could not return to origin/main: the commit stays here"
    exit 0
  fi
  git push --quiet origin main
  rc=$?
  echo "push exit=$rc (try $try)"
  [ "$rc" -eq 0 ] && break
  if ! git pull --rebase --quiet origin main && ! resolve_stops; then
    git rebase --abort 2>/dev/null || true
    echo "main moved during the guard in a way the commit could not follow: committed here, not pushed"
    break
  fi
done
if [ "$rc" -ne 0 ]; then
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status failed --reason "git push exit $rc"
else
  "$PYTHON" warehouse/health.py record --step "dm_commit" --status ok --reason "page files $day pushed to main${mains_kept:+; kept from main:$mains_kept}"
fi
exit 0
