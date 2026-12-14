"""Chain 906, Part D. Runs every ready chart's chart_N.py against its table (the corrected copy when one exists) and compares the output
with chart_N.csv. Usage: python -I repro_charts.py READY_DIR WAREHOUSE_OUTPUT OVER_DIR"""
import os
import re
import subprocess
import sys

ready, out_dir, over = sys.argv[1:4]
bad = n = 0
for d in sorted(os.listdir(ready)):
    folder = os.path.join(ready, d)
    if not os.path.isdir(folder):
        continue
    for f in sorted(os.listdir(folder)):
        m = re.fullmatch(r"chart_(\d+)\.py", f)
        if not m:
            continue
        src = open(os.path.join(folder, f), encoding="utf-8").read()
        t = re.search(r'"(?:warehouse/output|runs/c875/tables)/([a-z0-9_]+)\.csv"', src)
        if not t:
            print(f"{d}/{f}: reads no ERW table (outside API), not run")
            continue
        table = t.group(1)
        path = os.path.join(over, table + ".csv")
        path = path if os.path.exists(path) else os.path.join(out_dir, table + ".csv")
        r = subprocess.run([sys.executable, "-I", os.path.join(folder, f), path], capture_output=True, text=True)
        want = open(os.path.join(folder, f"chart_{m.group(1)}.csv"), encoding="utf-8").read()
        n += 1
        same = r.returncode == 0 and r.stdout == want
        bad += not same
        print(f"{d}/{f}: {table}{' (corrected copy)' if path.startswith(over) else ''}: "
              f"{'the same' if same else 'DIFFERS, exit ' + str(r.returncode) + ' ' + r.stderr[-200:]}")
print(f"{n} run, {bad} differ")
sys.exit(1 if bad else 0)
