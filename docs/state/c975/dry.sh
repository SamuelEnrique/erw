#!/bin/bash
# Chain 975, Part C: one step of a dry run (Way 1, USD 0). Usage: bash docs/state/c975/dry.sh KEY TRY
# Exit 3: a call waits, its prompt and the file its answer goes in are printed. Exit 0: the report stands and is copied to
# docs/state/c975/reports/KEY_tTRY.md. The prompts, answers and state are in runs/c975/dry/KEY_tTRY (outside git).
cd C:/Users/Shared/Documents/erw-c975 || exit 9
export THESIS_LAST_READ=0 THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-c975/runs/c975/over OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8      # the last read is asked of a fresh agent, by last.sh
[ -f C:/Users/Shared/Documents/erw/.env ] && export EIA_API_KEY=$(grep '^EIA_API_KEY=' C:/Users/Shared/Documents/erw/.env | cut -d= -f2- | tr -d '\r"')
case "$1" in
  curt) N="Curtailed wind and solar power and where the surplus goes" ;;
  ev) N="Public EV fast charging in the US" ;;
  geo) N="Geothermal power in the US" ;;
  lng) N="US LNG export terminals" ;;
  pellets) N="US wood pellet production for export" ;;
  queue) N="Projects that leave the interconnection queue" ;;
  rng) N="Renewable natural gas for transport (D3 RINs)" ;;
  tc) N="Time to connect new power plants to the grid" ;;
  uranium) N="Uranium and enrichment for US reactors" ;;
  crude) N="US crude oil exports" ;;
  homesolar) N="Home solar after the federal tax credit" ;;
  biodiesel) N="Renewable diesel and biodiesel made in the US" ;;
  *) echo "unknown niche $1"; exit 2 ;;
esac
W=C:/Users/Shared/Documents/erw-c975/runs/c975/dry/$1_t$2
# The try reads the newest frozen copy of the code and the store (freeze.sh) that stood when it began
mkdir -p "$W"
[ -f "$W/root.txt" ] || ls -d ../erw-c975-code/r* | sort -V | tail -1 > "$W/root.txt"
R=C:/Users/Shared/Documents/erw-c975/$(cat "$W/root.txt")
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe "$R/warehouse/thesis/standin.py" --niche "$N" --geo "United States" --work "$W" --in-dir C:/Users/Shared/Documents/erw/warehouse/output
e=$?
[ $e -eq 0 ] && { mkdir -p docs/state/c975/reports; cp "$W/report.md" "docs/state/c975/reports/$1_t$2.md"; echo "report: docs/state/c975/reports/$1_t$2.md"; }
exit $e
