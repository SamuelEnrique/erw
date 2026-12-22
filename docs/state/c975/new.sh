#!/bin/bash
# Chain 975: one step of the stage for a new niche. Usage: bash docs/state/c975/new.sh crude|homesolar|biodiesel
cd C:/Users/Shared/Documents/erw-c975 || exit 9
export THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-c975/runs/c975/over OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
case "$1" in
  crude) N="US crude oil exports" ;;
  homesolar) N="Home solar after the federal tax credit" ;;
  biodiesel) N="Renewable diesel and biodiesel made in the US" ;;
  *) echo "crude, homesolar or biodiesel"; exit 2 ;;
esac
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/new_niche.py --niche "$N" --geo "United States" --key "$1" --work "docs/state/c975/new/$1" --in-dir C:/Users/Shared/Documents/erw/warehouse/output
