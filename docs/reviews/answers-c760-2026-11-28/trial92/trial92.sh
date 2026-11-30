#!/bin/bash
# Chain 760, five-tools data request 92: request 63's trial making again (as at 14:00 UTC on 27 November, four places,
# nothing written to the ledger or main), with its input tables cut to what they held at 14:00 (runs/c760/cut_tables_92.py
# into runs/c760/t92/warehouse/output, read through ERW_DATA_ROOT), its own cache, and a fresh copy of trial 63's scratch
# forecast folder (the ledger set aside).
cd /c/Users/Shared/Documents/erw || exit 9
T=runs/c760/t92
rm -rf $T/site $T/out $T/cache
cp -r runs/c760/trial63/site $T/site
export OPENBLAS_NUM_THREADS=1 ERW_SPEND_CAP_USD=0 ERW_DATA_ROOT=C:/Users/Shared/Documents/erw/runs/c760/t92 \
  ERW_PREDICT_CACHE=C:/Users/Shared/Documents/erw/runs/c760/t92/cache
echo "$(date -u +%H:%M:%S) start"
.venv/Scripts/python.exe warehouse/predict/run.py --now 2026-11-27T14:00:00Z --no-ledger \
  --places region-cent ba-swpp region-cal ba-ciso --site-dir $T/site --out-dir $T/out < /dev/null
echo "$(date -u +%H:%M:%S) exit=$?"
