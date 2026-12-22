#!/usr/bin/env bash
# Energy Research Warehouse (ERW) daily refresh: ISO prices, EIA-930, EIA fuels.
#
# The exact sequence .github/workflows/daily-prices.yml runs, kept in one
# script so that a local run and the scheduled run cannot drift apart
# (ARCHITECTURE.md, rule 2). The workflow adds only the commit and push.
#
#   bash warehouse/run_daily.sh                 # all ISOs, last 3 operating days
#   DAYS=30 bash warehouse/run_daily.sh
#   PYTHON=.venv/Scripts/python bash warehouse/run_daily.sh
#
# Steps:
#   1. every connector (ISO prices, EIA-930 demand and generation, EIA fuel
#      prices), then news ingest and scoring, for the last $DAYS complete
#      operating days (news: the last 2 days of stories). Each
#      market is written only if complete, and merges into its existing file:
#      new intervals are appended, intervals already present for the same
#      (entity, variable, ts_utc) are replaced, nothing is duplicated.
#      A failed market is recorded and the run continues with the others.
#   2. erw_validate on every file in warehouse/output. Any blocked file ends
#      the run with exit 1, before coverage is rebuilt or anything committed.
#   3. warehouse/metadata/build_coverage.py regenerates docs/coverage.md and
#      warehouse/metadata/coverage.csv; then warehouse/news/brief.py writes the
#      Energy Digest to docs/digest/<date>.md and docs/digest/latest.md.
#   Also, from the session 5 rulings: each connector's per-table status is
#   appended to the tracked warehouse/metadata/run_status.csv (before the
#   validator, so a failing day is still on record); markets that failed the
#   last 3 runs are listed in runs/failure_streaks.txt for the workflow to open
#   an issue; raw files older than 14 days are pruned (manifests kept).
#   Session 10: (0) with RESTORE_FROM_REDIVIS=1 (the workflow sets it), the
#   rolling-window tables missing locally are first restored from the Redivis
#   draft, so a fresh CI checkout merges into the full tables; a failed restore
#   stops the run. (4) After the validator and coverage, the Supabase live set is
#   loaded (warehouse/supabase/load.py). (5) Last, the tables this run changed
#   are uploaded to the Redivis draft (warehouse/redivis/upload.py --changed);
#   nothing is ever released.
#   Session 28: after coverage, the archive step (warehouse/archive/archive.py write) appends every
#   table's new or changed rows to warehouse/archive/<table>/<YYYY-MM>.csv and the private Supabase
#   storage bucket erw-archive, before anything rewrites a shared store. If it fails, the Redivis
#   upload is skipped, so the draft is never rewritten while the rows are not recoverable elsewhere.
#   Session 28: uploads are routed by license (public tables to energy_research_warehouse, internal
#   ones to the private energy_research_warehouse_internal), and upload.py --check-license, after the
#   upload, fails the run if any internal table is in the public dataset.
#   Session 28: MODEL_STEPS=0 skips the seven steps that call the Claude API (scoring, extraction, reads, the
#   fun fact and the digest) and SEND_EMAIL=0 skips the email, each recorded as skipped: for a local run of the
#   sequence that must spend nothing and send nothing. CI never sets them.
#   Session 29: 54 tables became 6 consolidated tables (docs/migrations/2026-09-29-consolidation.md). After the restore,
#   warehouse/consolidate.py split writes their members for the connectors; after the last connector, build writes the
#   consolidated tables back and moves the members to warehouse/output/members/. Either failing stops the run.
#   Session 14: DRY_STORES=1 runs the same sequence but writes to no shared store:
#   the Supabase load runs with --dry-run and the Redivis upload lists what it
#   would upload. For testing the workflow logic in a fresh clone; CI never sets it.
#
# Writes runs/daily_status.txt (gitignored): one line per ISO, used by the
# workflow for its commit message.

set -uo pipefail

PYTHON="${PYTHON:-python}"
DAYS="${DAYS:-3}"
# Session 9002 (data request 569): the EIA-930 tables merged into their histories (demand and generation, storage,
# interchange) pull the last 7 complete UTC days, or $DAYS when that is more. With 3, the runs of 17, 18 and 19 November
# 2026 stopped before their archive step and 16 November fell between the windows of 16 and 20 November, so the
# warehouse and the live set held no hour of it. Seven days heal up to four missed runs; EIA serves the same hours again.
EIA930_DAYS="${EIA930_DAYS:-$(( DAYS > 7 ? DAYS : 7 ))}"
# Session 89 (Samuel's ruling of 4 October 2026): MISO is out of the daily run. Its terms forbid automated access, and
# every MISO pull is paused pending a review (warehouse/metadata/paused_sources.csv, docs/methods/miso_pause.md). The
# connectors refuse a paused publisher themselves, so ISOS=miso would request nothing either. MISO's tables stay as
# they are. To bring it back: delete the row of paused_sources.csv and put miso back in this list.
ISOS="${ISOS:-ercot caiso nyiso spp isone}"
# Session 321 (the owner's ruling of 19 October 2026): every publisher pull below runs under warehouse/pull_budget.py,
# 15 minutes of wall clock each (PULL_BUDGET_MIN). The daily job was cancelled at GitHub's 180-minute limit on 14, 15
# and 19 October, waiting 39 minutes a market on CAISO's and SPP's hosts, and 66 minutes on EIA's API on 19 October.
# A pull still unanswered at its budget is stopped; its tables are gap rows with the reason "publisher did not answer
# within the budget", the step is skipped (exit 75, not a failure for the health gate), and the next run asks again.
BUDGET=("$PYTHON" warehouse/pull_budget.py --minutes "${PULL_BUDGET_MIN:-15}" --step)
BUDGET_MARK="publisher did not answer within the budget"
# Session 7202 (chain 302): a model step the API refused because the key reached its own usage limit exits 75 with
# "<step> SKIPPED: the key's limit: ... access returns <the API's date>" (warehouse/llm.py, finish). It is recorded as
# skipped with that reason, in the status file and as one row of erw_health; not a failure, so no alert and no retry.
KEY_MARK="the key's limit"
health_row() {
  # session 321 (the morning note's item 5, the owner's default of 19 October 2026): health_row <step> <status> <reason>.
  # A step of this run that failed is a failed row of erw_health, so the day is red in health.py's day record even when
  # the job is green; a step skipped at its budget is a skipped row with that reason. A step that runs under
  # warehouse/health.py run records itself; a dry run (DRY_STORES=1) records nothing.
  [ "${DRY_STORES:-0}" = "1" ] && return 0
  "$PYTHON" warehouse/health.py record --step "$1" --status "$2" --reason "$3" > /dev/null 2>&1 || true
}

cd "$(dirname "$0")/.."
mkdir -p runs
status=runs/daily_status.txt
: > "$status"
rm -f runs/status/*.json runs/failure_streaks.txt  # this run's status only

echo "== ERW daily refresh $(date -u +%FT%TZ): ISOs: $ISOS; days: $DAYS"
# Session 26: the site's chat spec must be regenerated after every change to package/llms.txt (ARCHITECTURE.md);
# a stale spec fails the run before anything is pulled
"$PYTHON" warehouse/chat/check_spec.py || { echo "stopping: regenerate site/lib/chat/spec.json first"; exit 1; }
# Session 305: the restore no longer reads Redivis first. Redivis refused every export from 15 October 2026 (100 GB in
# 30 days; this restore took about 2.5 GB a run), and the run stopped here three days running. Each rolling-window
# table missing here now comes from GitHub's cache (RESTORE_CACHE, the copy the last run stashed, taken only when it is
# the archive's latest), then the archive (the bucket erw-archive, rebuilt and checked against the latest run's row
# count), and Redivis only last, under the daily export ceiling (warehouse/restore_tables.py). RESTORE_FROM_REDIVIS
# keeps its name (the workflows set it); what it switches on is this restore.
if [ "${RESTORE_FROM_REDIVIS:-0}" = "1" ]; then
  echo "== restore rolling-window tables: the cache, the archive, Redivis last (session 305)"
  "$PYTHON" warehouse/restore_tables.py --rolling ${RESTORE_CACHE:+--cache "$RESTORE_CACHE"} || {
    echo "restore failed: stopping, so a partial window is never uploaded over a full one"
    exit 1
  }
fi
# Session 29: the consolidated tables (warehouse/metadata/table_migrations.csv) hold what used to be 54 tables. The
# connectors still read and write those members, so they are written back out of the consolidated tables first,
# and consolidated again after the last connector (below). A failed split stops the run: a connector must never
# merge its window into a member that lost its history.
echo "== split the consolidated tables into their members (session 29)"
"$PYTHON" warehouse/consolidate.py split || { echo "stopping: consolidate.py split failed"; exit 1; }
for iso in $ISOS; do
  out="runs/daily_${iso}.out"
  "${BUDGET[@]}" "$iso" -- "$PYTHON" warehouse/connectors/iso_prices.py "$iso" --days "$DAYS" > "$out" 2>&1
  rc=$?
  grep -E "\.csv: rows=|FAILED|SKIPPED|run log:" "$out" | grep -vE " - (INFO|DEBUG|WARNING) - "
  failed=$(grep -oE "^${iso} (DAM|RTM|RTM_HOURLY) FAILED" "$out" | awk '{print $2}' | sort -u | tr '\n' ' ' | sed 's/ $//')
  if [ "$rc" -eq 0 ]; then
    echo "$iso ok" >> "$status"
  elif [ "$rc" -eq 75 ]; then
    # session 321: the budget ran out (or every table is a known gap): skipped, its tables gap rows
    why=$(grep -m1 "SKIPPED: ${BUDGET_MARK}" "$out" || grep -m1 "SKIPPED" "$out")
    why=$(echo "$why" | sed -E "s/^[a-z0-9_]+ ([A-Za-z0-9_]+ )?SKIPPED: //" | cut -c1-300)
    echo "$iso skipped: $why" >> "$status"
    case "$why" in "$BUDGET_MARK"*) health_row "$iso" skipped "$why" ;; esac
  elif [ -n "$failed" ]; then
    echo "$iso failed: $failed" >> "$status"
    health_row "$iso" failed "$iso $failed failed: $(grep -m1 -E "^${iso} (DAM|RTM|RTM_HOURLY) FAILED" "$out" | cut -c1-300)"
  else
    echo "$iso failed: connector exit $rc" >> "$status"
    health_row "$iso" failed "connector exit $rc: $(tail -1 "$out" | cut -c1-300)"
    tail -20 "$out"
  fi
done
model_step() {
  # session 28: model_step <name> <command...>: a step that calls the Claude API. With MODEL_STEPS=0 (a local test
  # run that must spend nothing) it is skipped and recorded as skipped; CI never sets it
  # Session 176: before each one, warehouse/health.py budget asks whether the day's spend of all scheduled model steps
  # has reached DAILY_MODEL_USD (1.50 since session 206, set in the workflows; 1.00 before). At the cap the step is not run: a skipped row of erw_health, a warning
  # and the same-day email say so (exit 75). A step named with NO_MODEL_FLAG (the digest) runs with that flag instead
  # and publishes without its model-written parts. A budget that cannot be read never switches a step off.
  if [ "${MODEL_STEPS:-1}" = "0" ]; then
    echo "$1 skipped: MODEL_STEPS=0 (no model calls in this run)" >> "$status"
    echo "$1: skipped, MODEL_STEPS=0"
    return 0
  fi
  "$PYTHON" warehouse/health.py budget --step "$1" ${NO_MODEL_FLAG:+--instead "written without the model-written parts ($NO_MODEL_FLAG)"} > "runs/daily_${1}_budget.out" 2>&1
  local budget_rc=$?
  cat "runs/daily_${1}_budget.out"
  if [ "$budget_rc" -ne 75 ]; then
    run_other "$@"
  elif [ -n "${NO_MODEL_FLAG:-}" ]; then
    echo "$1: no model call today (the daily cap, or MODEL_STEPS off); written without the model-written parts ($NO_MODEL_FLAG)"
    run_other "$@" "$NO_MODEL_FLAG"
  else
    echo "$1 skipped: $(grep -m1 -o -E 'daily model cap reached.*|the model steps are switched off.*' "runs/daily_${1}_budget.out" | cut -c1-300)" >> "$status"
  fi
}
run_other() {
  # run_other <name> <command...>: a non-ISO connector, recorded like an ISO
  local name="$1"; shift
  local out="runs/daily_${name}.out"
  "$@" > "$out" 2>&1
  local rc=$?
  grep -E "\.csv: rows=|FAILED|SKIPPED|run log:" "$out" | grep -vE " - (INFO|DEBUG|WARNING) - "
  if [ "$rc" -eq 0 ] && grep -q "^${name} SKIPPED" "$out"; then
    # session 10 ruling 3: a derived script without its inputs in CI skips with a warning
    echo "$name skipped: $(grep -m1 "^${name} SKIPPED" "$out" | sed "s/^${name} SKIPPED: //")" >> "$status"
  elif [ "$rc" -eq 75 ]; then
    # session 206 (the owner's ruling of 12 October 2026): a connector whose every table is a known gap on this runner
    # (warehouse/metadata/known_gaps.csv; iso_prices.gap_skip) exits 75, the skip exit warehouse/health.py uses, with a
    # SKIPPED line naming the gap: recorded as skipped, not failed. Session 321: the same for a pull stopped at its
    # budget (warehouse/pull_budget.py), whose reason is preferred to any other SKIPPED line of the step
    local why
    why=$( (grep -m1 "SKIPPED: ${BUDGET_MARK}" "$out" || grep -m1 "SKIPPED: ${KEY_MARK}" "$out" || grep -m1 "SKIPPED" "$out") | sed -E "s/^[a-z0-9_]+ ([a-z0-9_]+ )?SKIPPED: //" | cut -c1-300)
    echo "$name skipped: $why" >> "$status"
    case "$why" in "$BUDGET_MARK"*|"$KEY_MARK"*) case "$*" in *"warehouse/health.py run"*) ;; *) health_row "$name" skipped "$why" ;; esac ;; esac
  elif [ "$rc" -eq 0 ]; then
    echo "$name ok" >> "$status"
  else
    failed=$(grep -oE "^${name} [a-z0-9_]+ FAILED" "$out" | awk '{print $2}' | sort -u | tr '\n' ' ' | sed 's/ $//')
    echo "$name failed: ${failed:-connector exit $rc}" >> "$status"
    # session 321: a failed step is a failed row of erw_health (a step under warehouse/health.py run recorded itself)
    case "$*" in
      *"warehouse/health.py run"*) ;;
      *) health_row "$name" failed "${failed:+$failed: }$( (grep -m1 -E "FAILED|Error" "$out" || tail -1 "$out") | cut -c1-300)" ;;
    esac
    [ -z "$failed" ] && tail -20 "$out"
  fi
  return 0
}
pull() {
  # session 321: pull <name> <command...>: a publisher pull, run like run_other under its budget (warehouse/pull_budget.py)
  local name="$1"; shift
  run_other "$name" "${BUDGET[@]}" "$name" -- "$@"
}

# Derived (session 9): ERCOT peak premium metrics from the ERCOT real-time history and live
# tables, right after the ERCOT connector (docs/methods/ercot_peak_premium.md). It needs the
# yearly history tables, which are not in git (warehouse/output/README.md). In CI they are
# absent, so it skips with a warning (session 10 ruling 3); locally, missing inputs fail loudly.
run_other ercot_peak_premium "$PYTHON" warehouse/derived/ercot_peak_premium.py

# EIA-930 hourly demand and generation (EIA_API_KEY from the environment or .env)
pull eia930 "$PYTHON" warehouse/connectors/eia930.py --days "$EIA930_DAYS"
# Session 31: EIA-930 battery storage (fuel type BAT), merged into its history like EIA-930 demand; its daily cycle
# runs after CAISO's own battery series below (session 34) (docs/methods/storage.md)
pull eia930_storage "$PYTHON" warehouse/connectors/eia930_storage.py --days "$EIA930_DAYS"
# Session 32: EIA-930 CO2 estimates from EIA's per-BA workbooks (the newest workbook per BA; the last $DAYS days merged
# on (entity, variable, ts_utc); the raw copy kept), then carbon intensity (docs/methods/emissions.md)
# Session 321: the last 10 days, not $DAYS: EIA's workbooks carry the CO2 hours some days behind, and a 3-day window
# passed over days that arrived after it had moved on (no extra request: each run reads the whole workbook)
pull eia930_emissions "$PYTHON" warehouse/connectors/eia930_emissions.py --days "${EMISSIONS_DAYS:-10}"
# Session 82 (Samuel's ruling on session 73, built in session 78): California from the join. CAISO's own supply by fuel,
# the last $DAYS Pacific days merged into its history (about 312 rows a day); then the carbon tables, in which
# carbon_intensity.py no longer writes California's intensity of generation from the join, and caiso_join.py --apply
# writes it on CAISO's own generation. A day on which the last step fails leaves those rows absent, never EIA's
# (docs/methods/eia930_caiso_break.md).
pull caiso_fuel_supply "$PYTHON" warehouse/connectors/caiso_fuel_supply.py --days "$DAYS"
run_other carbon_intensity "$PYTHON" warehouse/derived/carbon_intensity.py
run_other caiso_join "$PYTHON" warehouse/derived/caiso_join.py --apply
# Session 49 (session 42's A2): EIA-930 interchange, every BA pair EIA reports, merged into its history like the other
# EIA-930 tables (the last $EIA930_DAYS days pulled again, session 9002), then the grid network's tables and the /network snapshot
# site/data/grid_network.json (docs/methods/grid_network.md)
pull eia930_interchange "$PYTHON" warehouse/connectors/eia930_interchange.py --days "$EIA930_DAYS"
run_other grid_network "$PYTHON" warehouse/derived/grid_network.py

# Session 24: NWS weather at one airport per ISO load center: hourly observations (the API serves about 7 days;
# the table grows by merging) and the 7-day hourly forecast, for /grid's temperature overlay and degree days
pull weather_nws "$PYTHON" warehouse/connectors/weather_nws.py

# EIA daily fuel spot prices, full history each run (small)
pull eia_fuels "$PYTHON" warehouse/connectors/eia_fuels.py
# Session 19: the trader view (tool 24), from the ISO price tables above and Henry Hub
# (docs/methods/trader_view.md); SPP has no real-time table, PJM no price table
run_other trader_view "$PYTHON" warehouse/derived/trader_view.py

# EIA refined products, retail fuels, weekly trade and stocks, LNG exports by terminal
# (session 7), full history each run
pull eia_series "$PYTHON" warehouse/connectors/eia_series.py
# Session 18: the energy mix explorer (tool 21): EIA-923 generation by state (eia_series, above)
# grouped by fuel (docs/methods/generation_mix.md)
# Session 327: on the runner its input exists only when eia_series wrote it this run; when eia_series was stopped at its
# budget (the manual run of 20 October 2026), the build is a skip with that reason, not a failure
if [ -f warehouse/output/eia_state_generation_monthly.csv ]; then
  run_other generation_mix "$PYTHON" warehouse/derived/generation_mix.py
else
  echo "generation_mix skipped: its input eia_state_generation_monthly is not on this machine (eia_series: $(grep -m1 "^eia_series " "$status" | cut -c1-200))" >> "$status"
  echo "generation_mix: skipped, eia_state_generation_monthly absent"
fi

# Session 7 price board: PJM RPM capacity prices (internal), CARB and RGGI carbon
# auctions (internal). Session 207 (the owner's ruling of 12 October 2026): the FRED series are no longer pulled or
# stored (fred_series.py; warehouse/metadata/retired_tables.csv): the spot prices are EIA's own (eia_fuels.py, above),
# the Treasury yields the Board's own (frb_treasury.py, in warehouse/refresh_board.sh)
pull capacity_prices "$PYTHON" warehouse/connectors/capacity_prices.py
pull carbon_auctions "$PYTHON" warehouse/connectors/carbon_auctions.py
# IMF PortWatch daily chokepoint transits (session 8; internal until terms are confirmed)
pull portwatch "$PYTHON" warehouse/connectors/portwatch.py
# Session 18: the curtailment tracker (tool 22): CAISO and SPP curtailment, ERCOT output below HSL,
# the latest days (the history is restored from Redivis first), then the monthly sums
# (docs/methods/curtailment.md)
pull curtailment "$PYTHON" warehouse/connectors/curtailment.py
run_other iso_curtailment_monthly "$PYTHON" warehouse/derived/iso_curtailment_monthly.py
# Session 144: ERCOT's wind and solar by the hour, with the high sustained limit system-wide. ERCOT's list keeps about
# seven days of these reports, so a lapse of more than a week loses hours for good: the table (restored from the draft
# first, warehouse/redivis/config.yaml) takes each day's new hours. Then the file of the Texas section of /curtailment
# (in review), from that table; the daily run's commit step adds it
pull ercot_wind_solar_history "$PYTHON" warehouse/connectors/ercot_wind_solar_history.py --pull --write
run_other ercot_estimate_page "$PYTHON" warehouse/derived/ercot_estimate_page.py
# Session 23: CAISO battery storage output (Today's Outlook, 5-minute), the last 30 days, for the Automated
# Analysis template storage_evening_peak (EIA-930 carries no battery series for CAISO)
pull caiso_outlook "$PYTHON" warehouse/connectors/caiso_outlook.py
# Session 31: the daily cycle of battery storage from eia930_all_storage; session 34: with CAISO's rows from
# caiso_battery_storage (above), so it runs after both (docs/methods/storage.md)
run_other storage_daily_cycle "$PYTHON" warehouse/derived/storage_daily_cycle.py

# Session 8 entities. EIA-860M generator inventory: runs every day, writes only when EIA's
# newest published monthly vintage differs from the one in the tables (a monthly cadence).
pull eia860 "$PYTHON" warehouse/connectors/eia860.py
# ISO interconnection queues: weekly, on Mondays (UTC), or any day with QUEUES=1
if [ "$(date -u +%u)" = "1" ] || [ "${QUEUES:-0}" = "1" ]; then
  pull iso_queues "$PYTHON" warehouse/connectors/iso_queues.py
  # Session 140: NYISO's load interconnection requests (the sheet "Load Projects" of the same workbook), the one
  # grid that publishes load in line by place; /cost-of-power (in review) reads site/data/nyiso_load_queue.json
  pull nyiso_load_queue "$PYTHON" warehouse/connectors/nyiso_load_queue.py --pull --write
  # Session 17: ERCOT large-load requests. ERCOT publishes no request-level list (the status report
  # aggregates, Protocol 3.2.7); this watches its Large Load Integration page and fails loudly until one appears
  pull ercot_large_load "$PYTHON" warehouse/connectors/ercot_large_load.py
  # Session 22: the datacenter operators' own site lists (nine connectors), weekly with the queues
  pull datacenter_operators "$PYTHON" warehouse/datacenters/operators/run.py
else
  echo "iso_queues: weekly (Mondays UTC); skipped today, QUEUES=1 to force"
fi
# Session 16: the project map table (tool 3), derived from the EIA-860M inventories and the six
# queues, geocoded with the Census county gazetteer (docs/methods/energy_projects.md). In CI the
# queues exist only on the days they are pulled; other days it skips with a warning.
# Session 30026 (chain 970): the queues are pulled on Mondays and EIA-860M is written when EIA publishes, so a runner
# almost never holds both on one day: on 14 December the table was built without SPP and ISO-NE (their pulls failed) and
# then skipped for eight days, and /grid/spp said SPP's queue was not in the warehouse. What a run lacks is restored
# from the archive as it was last pulled (a table already here is never replaced). MISO's and NYISO's are left out.
# What is restored to be read is set aside after the last builder that reads it (below): the archive's copy says when a
# row was first retrieved, so the loader would refuse it each day as older than the live copy.
# In the same call, so that the archive's run log is read once: eia860m_retired_generators_all, which no step of this run
# builds and the storage build-out below needs (session 12006), and the held deals' tables, read further down (session 11405).
inputs_lacked=""
if [ "${RESTORE_FROM_REDIVIS:-0}" = "1" ]; then
  project_inputs="eia860m_operating_generators eia860m_planned_generators eia860m_retired_generators ercot_interconnection_queue caiso_interconnection_queue spp_interconnection_queue isone_interconnection_queue"
  for t in $project_inputs; do [ -f "warehouse/output/$t.csv" ] || inputs_lacked="$inputs_lacked $t"; done
  echo "== restore the project map's inputs (session 30026), the list of retired generators (session 12006) and the held deals' tables (session 11405): the archive"
  "$PYTHON" warehouse/restore_tables.py $project_inputs \
    eia860m_retired_generators_all energy_deals energy_deals_evidence --no-redivis || echo "a table of the project map's inputs, the list of retired generators and the held deals' tables was not restored"
fi
run_other energy_projects "$PYTHON" warehouse/derived/energy_projects.py
# Session 31: the battery units of the EIA-860M tables (storage_capacity); skips when the runner has no EIA-860M tables
run_other storage_capacity "$PYTHON" warehouse/derived/storage_capacity.py
# Session 72 (session 69): the storage build-out by grid and month, from the same EIA-860M tables; skips without them
# Session 12006 (chain 795): and from eia860m_retired_generators_all, restored above with the project map's inputs: without
# it the step skips and the table stays as it is (a build without the list would take the batteries retired before 2025 out).
run_other storage_buildout "$PYTHON" warehouse/derived/storage_buildout.py
for t in $inputs_lacked; do  # session 30026: read above, not this run's own pulls; out of the validation, coverage and loads
  if [ -f "warehouse/output/$t.csv" ]; then
    mkdir -p "${RUNNER_TEMP:-runs}/restored_inputs" && mv "warehouse/output/$t.csv" "${RUNNER_TEMP:-runs}/restored_inputs/" && echo "$t: restored to be read, set aside"
  fi
done

# News (session 6): ingest the feeds, then score new stories with the Claude API
# (ANTHROPIC_API_KEY). The digest is written after validation and coverage, below.
pull news_ingest "$PYTHON" warehouse/news/ingest.py
model_step news_score "$PYTHON" warehouse/news/score.py
# Session 30 (B4): the Haiku shadow scorer scores the same stories into news_scores_shadow (internal), only while
# SHADOW_MODEL is set (the workflow sets it; unsetting it is the kill switch) and before the expiry date in
# warehouse/config/shadow.yaml; otherwise it prints SKIPPED and spends nothing
model_step news_score_shadow "$PYTHON" warehouse/news/shadow.py score
run_other news_index "$PYTHON" warehouse/news/index.py   # public companion table (session 7)
# Session 24: policy actions (tool 12): the Federal Register, NRC, DOE, PUCT and CPUC, linked to the scored news,
# then scored with the news rubric and read for impact (warehouse/policy/)
pull policy_sources "$PYTHON" warehouse/connectors/policy_sources.py
model_step policy_score "$PYTHON" warehouse/policy/score.py
model_step policy_reads "$PYTHON" warehouse/policy/reads.py
# Session 11405 (decision 1 of the weekend page of 28 November 2026, on Samuel's ruling only): energy_deals and its
# evidence are held and no longer in git, so a runner (RESTORE_FROM_REDIVIS=1) restores them from the archive, above (session 12006).
# If they cannot be restored, the three deal steps are skipped: an extraction into an empty table would write a
# table of the new deals alone over the full one.
if [ -e warehouse/output/energy_deals.csv ] && [ -e warehouse/output/energy_deals_evidence.csv ]; then
# Session 15: deals from the newly scored stories (warehouse/deals/extract.py, tool 6)
model_step deals "$PYTHON" warehouse/deals/extract.py
# Session 27: every party of energy_deals is a row of energy_companies (tool 10), merged with the Thesis Builder's rows
run_other companies_from_deals "$PYTHON" warehouse/companies/seed_from_deals.py
# Session 2234: the deals' counterparties, one row a canonical name (warehouse/deals/counterparties.py, no model)
run_other deal_counterparties "$PYTHON" warehouse/deals/counterparties.py
else
  echo "== deals, companies_from_deals, deal_counterparties skipped: energy_deals is not on this machine (session 11405)"
fi
# Session 16: datacenter facilities from the newly scored datacenter_power stories (tool 4)
model_step datacenters "$PYTHON" warehouse/datacenters/extract.py
# Session 22: the tracker's one table: the news facilities, the operator sites and the queue rows that
# name a datacenter or large load, deduplicated by operator plus location (docs/methods/datacenter_facilities.md)
run_other datacenter_facilities "$PYTHON" warehouse/derived/datacenter_facilities.py
# Session 2236: the news facilities rolled up by grid, state and operator (docs/methods/datacenter_tracker_rollups.md)
run_other datacenter_tracker_rollups "$PYTHON" warehouse/derived/datacenter_tracker_rollups.py

# Session 29: the members back into their consolidated tables; the members move to warehouse/output/members/, where
# nothing below looks. A failed build stops the run before the validator: the old names must never be uploaded again.
echo "== build the consolidated tables from their members (session 29)"
if "$PYTHON" warehouse/consolidate.py build > runs/daily_consolidate.out 2>&1; then
  grep -E "^built|left as it is|consolidate build" runs/daily_consolidate.out
  echo "consolidate ok" >> "$status"
else
  cat runs/daily_consolidate.out
  echo "consolidate failed: $(grep -m1 FAILED runs/daily_consolidate.out)" >> "$status"
  "$PYTHON" warehouse/metadata/run_status.py record
  echo "stopping: consolidate.py build failed (runs/daily_consolidate.out)"
  exit 1
fi
# Session 49: the main hubs' price history (iso_hub_prices_history, from 2025-09-01, restored from the draft) takes the
# consolidated live tables' rows of its hubs, so it keeps growing past their rolling window. Never in Supabase.
run_other hub_history "$PYTHON" warehouse/connectors/hub_history.py append
# Session 114: ERCOT's hub prices by day (ercot_hub_prices_daily, for Ask ERCOT's past prices), from the consolidated
# price tables above. On the runner the ERCOT history is absent: the days the rolling tables reach are rebuilt and the
# earlier ones kept from its own table, restored from the draft (docs/methods/ercot_hub_prices_daily.md)
run_other ercot_hub_prices_daily "$PYTHON" warehouse/derived/ercot_hub_prices_daily.py
# Session 30 (Part A): price board v2, four derived tables from the consolidated price tables, the EIA fuels and the
# carbon auctions (docs/methods/price_board.md). On the runner, the rows built from the ERCOT history (never restored)
# and from CARB (a known gap there) are carried from the last run's tables, restored from the draft, and said so
run_other price_board "$PYTHON" warehouse/derived/price_board.py
# 6 October 2026 (the owner's instruction, the chain prompt of that day): the price board's page files (/board, in
# review), once a day, under warehouse/health.py. Six small pulls and the builder; the builder's rows are taken only
# where they are no older and no shorter than the held ones (warehouse/derived/page_keep.py), so the runner, which
# holds no long history, never writes a thinner board. The commit step adds site/data/board.json and site/public/board/
# Session 166 (9 October 2026): the board step moved below, after the ancillary service connectors, so that on the runner
# ercot_as_prices exists when the board is built (it is not restored from the draft; the step failed here on 7 and 8
# October with FileNotFoundError, and the board stayed on 6 October).
# The same day: Supply and trade's page file (/supply, in review), once a week, on Saturdays (UTC), when the week's
# petroleum, gas storage and positioning reports are all out; SUPPLY=1 forces it on any day
if [ "$(date -u +%u)" = "6" ] || [ "${SUPPLY:-0}" = "1" ]; then
  run_other supply "$PYTHON" warehouse/health.py run --step "supply" -- bash warehouse/refresh_supply.sh
else
  echo "supply: weekly (Saturdays UTC); skipped today, SUPPLY=1 to force"
fi
# Session 67: the battery revenue stack (/cost-of-power/battery). The day-ahead ancillary service prices of ERCOT (its
# yearly files and the days after them) and of CAISO (the last days; the table is restored from the draft and merged
# into), then the stack itself, each under warehouse/health.py (a failed step is retried once and recorded in
# erw_health). On the runner the ERCOT price history is absent: the stack rebuilds the months the rolling tables reach
# and keeps the earlier ones from its own table, restored from the draft (docs/methods/battery_stack.md).
run_other ercot_as_prices "$PYTHON" warehouse/health.py run --strict --step "ercot_as_prices" -- "${BUDGET[@]}" ercot_as_prices -- "$PYTHON" warehouse/connectors/ercot_as_prices.py
# Session 148: ERCOT's reserve prices by day and by month (ercot_as_prices_daily, ercot_as_prices_monthly, for Ask
# ERCOT, so that no question reads a year of hourly rows), from the hourly table the step above has just written whole.
# No request. A day or a month with fewer hours than it has is written with its count, never filled; the two tables are
# restored from the draft so that an unchanged row keeps its retrieved_at (docs/methods/ercot_as_prices_rollup.md)
run_other ercot_as_prices_rollup "$PYTHON" warehouse/health.py run --strict --step "ercot_as_prices_rollup" -- "$PYTHON" warehouse/derived/ercot_as_prices_rollup.py
run_other caiso_as_prices "$PYTHON" warehouse/health.py run --strict --step "caiso_as_prices" -- "${BUDGET[@]}" caiso_as_prices -- "$PYTHON" warehouse/connectors/caiso_as_prices.py --start "$("$PYTHON" -c "import datetime as d; print((d.datetime.now(d.timezone.utc) - d.timedelta(days=${DAYS} + 3)).date())")"
# the capacity prices (internal) change with each auction: the first day of each month only, or any day with CAPACITY=1
if [ "$(date -u +%d)" = "01" ] || [ "${CAPACITY:-0}" = "1" ]; then
  run_other iso_capacity_prices "$PYTHON" warehouse/health.py run --strict --step "iso_capacity_prices" -- "${BUDGET[@]}" iso_capacity_prices -- "$PYTHON" warehouse/connectors/iso_capacity_prices.py
else
  echo "iso_capacity_prices: monthly (the first day of the month, UTC); skipped today, CAPACITY=1 to force"
fi
run_other battery_stack "$PYTHON" warehouse/health.py run --strict --step "battery_stack" -- "$PYTHON" warehouse/derived/battery_stack.py
# The price board (see the note above, where it stood until session 166). The builder now skips an ancillary service
# table that is not on the machine (NYISO's and SPP's are held out of the runner), and page_keep.py keeps the held rows
# for them, so the runner never writes a thinner board.
run_other board "$PYTHON" warehouse/health.py run --step "board" -- bash warehouse/refresh_board.sh
# Session 2913 (chain 151): the board's own tests, here as on the data machine (dm_test_board), with the tests of its
# spreads and its figures (sessions 1118 and 1139). On 6 November 2026 the catch-up run's board failed tests 1118 and 1139
# and was committed; the next run's merge tests would have stopped it. A board they refuse is put back as committed
# (its files only), recorded, and the run goes on.
BOARD_PATHS="site/data/board.json site/public/board"
if "$PYTHON" -m unittest tests.test_session132 tests.test_session240 tests.test_session1118 tests.test_session1139 > runs/daily_board_tests.out 2>&1; then
  echo "board_tests ok" >> "$status"
else
  git checkout -- $BOARD_PATHS
  git clean -fdq -- site/public/board
  echo "board_tests failed: the board put back as committed ($(grep -m1 -E '^FAILED|^(FAIL|ERROR):' runs/daily_board_tests.out | cut -c1-160))" >> "$status"
  "$PYTHON" warehouse/health.py record --step "board_tests" --status failed --reason "the board's tests refused the run's board; put back as committed (runs/daily_board_tests.out)" > /dev/null 2>&1 || true
fi

# Session 114: the builders that were run by hand, on a schedule (session 112's state document, item 5). Each is a soft
# step (warehouse/soft_step.sh): under warehouse/health.py without --strict, so a failure is tried once more, recorded in
# erw_health and in the status file, and never fails the run. Each is started by warehouse/scheduled.py, which skips
# with the reason, and builds nothing, where an input is not on the machine.
# The network's replay (/network/v3), every day: EIA-930's daily interchange and daily demand take the newest days
# (--days 5, merged into the tables held; on the runner each table is first rebuilt from the ERW's archive, and a table
# that is not there is never started), then the replay's newest year and its index are rebuilt, so the replay holds
# every day to EIA's newest. It runs here, after the consolidated price tables and the hub history it reads.
. warehouse/soft_step.sh
soft_step eia930_daily_interchange "${BUDGET[@]}" eia930_daily_interchange -- "$PYTHON" warehouse/scheduled.py eia930_daily_interchange
soft_step eia930_daily_demand "${BUDGET[@]}" eia930_daily_demand -- "$PYTHON" warehouse/scheduled.py eia930_daily_demand
soft_step network_replay "$PYTHON" warehouse/scheduled.py network_replay
# Session 116, the standing pull (approved in that session's prompt): one zip a day of ERCOT's 60-Day DAM Disclosure, the
# first listed operating day after the last one held, so the storage resources' day-ahead awards and offers stay 60 days
# behind and no further (docs/methods/ercot_storage_dam_offers.md). A soft step under warehouse/health.py: on the runner
# its four tables are first rebuilt from the ERW's archive; without them nothing is requested. Never more than one zip
soft_step ercot_storage_dam "${BUDGET[@]}" ercot_storage_dam -- "$PYTHON" warehouse/scheduled.py ercot_storage_dam
# Session 157, the policy monitor's refresh (the owner's words of 8 October 2026: "the ten commissions' open docket lists
# ... to the daily run under health.py, each quoting its terms"): by plain request, each regulator's own open list for
# what is new in the dockets held of large_load_rules and large_load_rules_internal and for new dockets on the four
# topics (docs/methods/policy_monitor.md). warehouse/config/policy_monitor_feeds.json names each list and its terms; a
# regulator that refuses a plain request (Ohio's docketing system, Illinois's docket pages, ferc.gov's own pages) is
# never requested. Ceilings in the step: 120 requests a day in all, one a second to a host. A soft step under
# warehouse/health.py: a regulator's failure is recorded with its reason and never stops the run or the other
# regulators; on the runner the two tables are first rebuilt from the ERW's archive, and without them nothing is
# requested. Both tables are in the live set's hold lists (warehouse/supabase/live_set.yaml): nothing here is loaded,
# and no live page (/cost-of-power/battery, /network, /storage) reads either table.
soft_step policy_monitor_refresh "${BUDGET[@]}" policy_monitor_refresh -- "$PYTHON" warehouse/connectors/policy_monitor_refresh.py
# Session 157: the policy monitor's site files that follow the tables (site/data/policy/state_rules.json, refresh.json
# with the refresh step's last run, action_tags.json), rebuilt after the refresh so that the "What changed this week"
# view of /policy (in review) shows a row the day the step finds it. No request, no model, no table written. Never a
# thinner file: a table that is not on the machine and cannot be rebuilt from the archive means nothing is written (a
# skip); a file with fewer rows or reads than the one held is not written; a file that would only change its build
# time is left as it is. No live page (/cost-of-power/battery, /network, /storage) reads any file under
# site/data/policy. The commit step of the workflow adds site/data/policy.
soft_step policy_monitor_site "$PYTHON" warehouse/derived/policy_monitor_site.py --daily
# Session 3060 (chain 166): the monitor view's one file, site/data/policy/monitor.json (one row a proceeding, with the
# fields of warehouse/policy/fields.py and the impact reads kept in warehouse/policy/impact_reads.csv), from
# policy_actions and policy_reads as this run left them. No request, no model, no table written; never a file with
# fewer records than the one held; a file that would only change its build day is left as it is.
soft_step policy_monitor_records "$PYTHON" warehouse/policy/monitor_site.py --daily
# Session 181, the scanner (docs/methods/automated_analysis_scanner.md): a daily look over every public table with a
# time axis for a record, a first negative price, a spike, a weekly change outside its five-year range and a break
# between two series. Its rules compare with years of history, which only the data machine holds, so this run does not
# scan: it queues the day's scan (a row of analysis_requests, finding scanner_daily) for the data machine's worker,
# which scans there and adds the drafts to the internal review list. No model call (so not a model_step), no table
# written, nothing a page reads. A soft step: where the queue cannot be reached from the machine (no service key) it
# exits ERW_SKIP_EXIT with the reason, and a failure never stops the run.
soft_step scanner_request "$PYTHON" warehouse/analysis/findings/findings_scanner.py --request
# The other six (the hourly mix, the hub price comparison, demand growth, the curtailment profile, the project map and
# ERCOT's large-load figures): the monthly job, warehouse/run_monthly.sh, with the first daily run on or after the third
# day of each month (UTC: EIA-930's lag of a day or two is past, so the month before is whole; scheduled.py --monthly-due
# reads whether this month's has run), or any day with MONTHLY=1
if [ "${MONTHLY:-0}" = "1" ] || "$PYTHON" warehouse/scheduled.py --monthly-due; then
  STATUS_FILE="$status" PYTHON="$PYTHON" bash warehouse/run_monthly.sh
else
  echo "monthly builds: not today, MONTHLY=1 to force"
fi

echo "== connector status"
cat "$status"
"$PYTHON" warehouse/metadata/run_status.py record || exit 1

echo "== validator"
# session 36A: the reports are kept as JSON (runs/validate_reports.json) for coverage to reuse, and summarized here:
# every file's verdict, and each error and warning in full
: > runs/validate_reports.json.started  # the validator's start: coverage reuses a report only for files older than this
"$PYTHON" warehouse/validate/erw_validate.py --json warehouse/output/*.csv > runs/validate_reports.json
vrc=$?
"$PYTHON" -c "
import json
for r in json.load(open('runs/validate_reports.json', encoding='utf-8')):
    print(r['file'], r['verdict'].upper(), r.get('detail', ''))
    for e in r.get('errors', []): print('  ERROR [' + e['check'] + '] ' + e['detail'])
    for w in r.get('warnings', []): print('  warn  [' + w['check'] + '] ' + w['detail'])
" || echo "validator reports unreadable (runs/validate_reports.json)"
if [ "$vrc" -ne 0 ]; then
  echo "erw_validate exit $vrc: at least one table is blocked; stopping before coverage and commit"
  exit 1
fi

echo "== coverage"
"$PYTHON" warehouse/metadata/build_coverage.py --reports runs/validate_reports.json || exit 1

echo "== archive (session 28): new or changed rows to warehouse/archive and the bucket erw-archive"
if [ "${DRY_STORES:-0}" = "1" ]; then
  run_other archive "$PYTHON" warehouse/archive/archive.py write --no-bucket
else
  run_other archive "$PYTHON" warehouse/archive/archive.py write
fi

# Session 11810 (chain 790, Samuel's order of 29 November 2026): held data stays out of public files. A figure of a table
# that is held, internal or paused, found in a file a visitor can reach or download or in the live set's rules and not in
# warehouse/metadata/held_public_known.csv, stops the run before the load and before the commit.
echo "== held data stays out of public files (session 11810)"
if ! "$PYTHON" warehouse/held_public.py > runs/daily_held_public.out 2>&1; then
  tail -20 runs/daily_held_public.out
  health_row held_public failed "$(tail -1 runs/daily_held_public.out | cut -c1-300)"
  echo "held_public failed: $(tail -1 runs/daily_held_public.out | cut -c1-300)" >> "$status"
  echo "held data in a public file: the run stops before the live set, the commit and the Redivis draft"
  exit 1
fi
tail -1 runs/daily_held_public.out
echo "held_public ok" >> "$status"

echo "== Supabase live set (session 10; warehouse/supabase/live_set.yaml)"
# Session 166 (9 October 2026): the load runs under warehouse/health.py, so a failed load is a row of erw_health, a line
# of the day's health summary and one line by email the same day (the workflow's "Tell a person what failed" step reads
# erw_health). Until then a failed load was only a word in the commit message: the loader failed on 5, 6, 7 and 8 October
# (ercot_as_prices, the API's statement timeout) and nobody was told. --strict keeps the exit code, so the status file
# still records "supabase_load failed". A failed load is tried once more a minute later (the load is idempotent).
if [ "${DRY_STORES:-0}" = "1" ]; then
  run_other supabase_load "$PYTHON" warehouse/health.py run --strict --step "supabase_load" -- "$PYTHON" warehouse/supabase/load.py --dry-run
else
  run_other supabase_load "$PYTHON" warehouse/health.py run --strict --step "supabase_load" -- "$PYTHON" warehouse/supabase/load.py
fi

echo "== Energy Digest (docs/digest/), Monday to Friday"
# Session 23: the digest is written Monday to Friday only (UTC). On Saturday and Sunday brief.py and
# email_digest.py --auto print "SKIPPED: no weekend issue" and write nothing; the weekend's stories open
# Sunday's Energy Roundup (.github/workflows/roundup.yml, Sundays 23:00 UTC), which also sends it.
# Session 23: the fun fact engine adds one verified fact to warehouse/news/facts/bank.csv and writes the day's
# item (warehouse/news/facts/items/<date>.json); brief.py re-verifies it and prints it as the digest's last section
# Session 11802 (chain 790, Samuel's ruling of 28 and 29 November 2026): while NEWSLETTERS is off in
# warehouse/config/switches.env the Digest is neither written nor sent, its fun fact is not made and its shadow is not
# written. The daily chart, which code chooses and draws with no model (warehouse/analysis/findings/daily_chart.py, what
# brief.py runs for its section), is made by itself so that it stays on the site. One line of that file turns it back on.
newsletters=on
"$PYTHON" warehouse/switches.py NEWSLETTERS > runs/daily_newsletters_switch.out 2>&1 || newsletters=off
cat runs/daily_newsletters_switch.out
if [ "$newsletters" = "on" ]; then
model_step news_funfact "$PYTHON" warehouse/news/funfact.py
NO_MODEL_FLAG=--no-model model_step news_brief "$PYTHON" warehouse/news/brief.py
else
  for s in news_funfact news_brief news_email news_digest_shadow; do
    echo "$s skipped: $(tail -1 runs/daily_newsletters_switch.out | cut -c1-300)" >> "$status"
  done
  if [ "$(date -u +%u)" -le 5 ]; then
    run_other daily_chart "$PYTHON" warehouse/analysis/findings/daily_chart.py --section --date "$(date -u +%F)"
  else
    echo "daily_chart skipped: no daily chart on a weekend day" >> "$status"
  fi
fi
# Session 19: the digest by email (tool 25). Rendered to docs/digest/email/ always; sent through
# Resend only when RESEND_API_KEY and DIGEST_RECIPIENTS are set
if [ "$newsletters" != "on" ]; then
  echo "news_email: skipped, NEWSLETTERS is off"
elif [ "${SEND_EMAIL:-1}" = "0" ]; then
  # session 28: a local test run sends no email to anyone; CI never sets it
  echo "news_email skipped: SEND_EMAIL=0 (nothing sent)" >> "$status"
  echo "news_email: skipped, SEND_EMAIL=0"
else
  run_other news_email "$PYTHON" warehouse/news/email_digest.py --auto
fi
# Session 30 (B4): the shadow Digest from the shadow scores, to the shadow recipient only, subject "SHADOW HAIKU"
# (weekdays, until the expiry in warehouse/config/shadow.yaml, while SHADOW_MODEL is set); SEND_EMAIL=0 writes it only
[ "$newsletters" = "on" ] && model_step news_digest_shadow "$PYTHON" warehouse/news/shadow.py digest $([ "${SEND_EMAIL:-1}" = "0" ] && echo --no-send)
"$PYTHON" warehouse/metadata/run_status.py record || exit 1

echo "== STATUS.md (session 14): tables, last runs, open gaps"
run_other build_status "$PYTHON" warehouse/metadata/build_status.py

echo "== failure streaks (3 runs in a row)"
"$PYTHON" warehouse/metadata/run_status.py streaks --n 3 || exit 1

echo "== prune raw files older than 14 days (manifests kept)"
"$PYTHON" warehouse/prune_raw.py --days 14 || exit 1

echo "== Redivis: upload the tables this run changed, to the draft only (session 10)"
if [ "${DRY_STORES:-0}" = "1" ]; then
  run_other redivis_upload "$PYTHON" warehouse/redivis/upload.py --changed --dry-run
elif ! grep -q "^archive ok" "$status"; then
  # session 28: the upload deletes and recreates draft tables; not while this run's rows are unarchived
  echo "redivis_upload failed: skipped because the archive step failed" >> "$status"
  echo "redivis_upload: skipped, the archive step failed (runs/daily_archive.out)"
else
  run_other redivis_upload "$PYTHON" warehouse/redivis/upload.py --changed
fi
if [ "${DRY_STORES:-0}" != "1" ]; then
  # session 28 (review item 3): no table licensed internal may be in the public dataset; if one is, the run fails
  echo "== Redivis: license check (internal tables only in energy_research_warehouse_internal)"
  "$PYTHON" warehouse/redivis/upload.py --check-license || {
    echo "redivis_license failed: an internal table is in the public dataset" >> "$status"
    echo "stopping: an internal table is in the public Redivis dataset (upload.py --check-license --fix moves it)"
    exit 1
  }
fi

echo "== done"
