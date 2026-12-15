#!/bin/bash
# chain 930: the writer's packet of each niche from the branch's final code, with the stand-in writer (no model call)
cd /c/Users/Shared/Documents/erw-w2 || exit 9
export THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
export EIA_API_KEY="$(grep -m1 '^EIA_API_KEY=' C:/Users/Shared/Documents/erw/.env | cut -d= -f2- | tr -d '\r"')"
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
E=runs/c905/events
run() {  # key niche geo [events]
  local key="$1" niche="$2" geo="$3" ev="$4"
  local args=(--niche "$niche" --geo "$geo" --in-dir C:/Users/Shared/Documents/erw/warehouse/output --out "docs/state/c930/packets/final/$key.md")
  [ -n "$ev" ] && args+=(--events-from "$ev")
  timeout 900 "$PY" runs/c930/packet.py "${args[@]}" > "runs/c930/final_$key.out" 2>&1
  echo "$key exit=$? $(date -u +%H:%M:%S)"
}
case "$1" in
  1) run lng "US LNG export terminals" "United States" "$E/events_us-lng-export-terminals-united-states.json"
     run queue "Projects that leave the interconnection queue" "United States"
     run ev "Public EV fast charging in the US" "United States" ;;
  2) run rng "Renewable natural gas for transport (D3 RINs)" "United States"
     run geo "Geothermal power in the US" "United States"
     run tc "Time to connect new power plants to the grid" "United States" "$E/events_time-to-connect-new-power-plants-to-the-grid-united-states.json" ;;
  3) run curt "Curtailed wind and solar power and where the surplus goes" "California, United States" "$E/events_curtailed-wind-and-solar-power-and-where-the-surplus-goes-california-u.json"
     run pellets "US wood pellet production for export" "United States"
     run uranium "Uranium and enrichment for US reactors" "United States" ;;
esac
