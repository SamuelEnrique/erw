"""Chain 910 (session 23075): the hours at each end read by the old and the new q_battery_spread_hubs._n_hours, for every stored
question the answer takes. Usage (from the worktree root): nhours_diff_75.py <old module file> <scan file>"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import q_battery_spread_hubs as new  # noqa: E402

spec = importlib.util.spec_from_file_location("old_spread", sys.argv[1])
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def read(mod, q):
    try:
        return mod._n_hours(q)
    except Exception as e:  # noqa: BLE001
        return ("refused", str(e)[:60])


n = moved = 0
for line in open(sys.argv[2], encoding="utf-8"):
    if ".json:" not in line:
        continue
    q = line.split(": ", 1)[1].strip()
    n += 1
    a, b = read(old, q), read(new, q)
    if a != b:
        moved += 1
        print("MOVED", a, "->", b, "|", q)
print("questions", n, "moved", moved)
