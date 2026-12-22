#!/bin/bash
# Chain 975, Part D and E: one step of a niche's course. Usage: bash docs/state/c975/course.sh KEY [KEY ...]
# Each step takes what has been answered and names the tasks that wait. Keys one after another: they share the store's side lists.
# -p KEY KEY: at the same time, for keys whose step merges nothing (a report's check, the readers' scores, a new niche's lists).
cd C:/Users/Shared/Documents/erw-c975 || exit 9
. runs/c975/env.sh
export THESIS_LAST_READ=0
name() { case "$1" in
  curt) echo "Curtailed wind and solar power and where the surplus goes" ;; ev) echo "Public EV fast charging in the US" ;; geo) echo "Geothermal power in the US" ;;
  lng) echo "US LNG export terminals" ;; pellets) echo "US wood pellet production for export" ;; queue) echo "Projects that leave the interconnection queue" ;;
  rng) echo "Renewable natural gas for transport (D3 RINs)" ;; tc) echo "Time to connect new power plants to the grid" ;; uranium) echo "Uranium and enrichment for US reactors" ;;
  diesel) echo "US diesel exports" ;; coal) echo "US coal power plants and the orders that keep them open" ;;
  crude) echo "US crude oil exports" ;; homesolar) echo "Home solar after the federal tax credit" ;; biodiesel) echo "Renewable diesel and biodiesel made in the US" ;; esac; }
step() { k=$1
  n=$(name "$k"); [ -z "$n" ] && { echo "unknown niche $k"; return; }
  "$PY" warehouse/thesis/course.py --niche "$n" --key "$k" --work "docs/state/c975/agent/$k" --in-dir "$IN" > "runs/c975/course_$k.out" 2>&1; e=$?
  echo "== $k exit=$e"; tail -n 8 "runs/c975/course_$k.out" | cut -c1-420
}
if [ "$1" = -p ]; then shift; for k in "$@"; do step "$k" & done; wait; else for k in "$@"; do step "$k"; done; fi
