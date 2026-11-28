"""Each case of site/data/battery_scenario_steps.json: its last month, the days solved in it against the days in the
month, and whether the page's own window (the newest whole month, lib/batterystack.ts lastTwelve and last36) would
find every month it needs in the file. Standard library; writes nothing."""
import calendar
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site", "data", "battery_scenario_steps.json")
s = json.load(open(path, encoding="utf-8"))
print("built", s["built"])


def prev(m, k):
    y, mo = int(m[:4]), int(m[5:7]) - 1 - k
    return "%04d-%02d" % (y + mo // 12, mo % 12 + 1)


bad = 0
for case, c in sorted(s["cases"].items()):
    last = c["last"]
    dim = calendar.monthrange(int(last[:4]), int(last[5:7]))[1]
    dlast = c["days"][-1]
    # whole: every day solved or left out. Days left out are not in the file, so a month that ended before the file
    # was built is taken as whole (the daily run writes every past day, solved or left out), and a month still running
    # when it was built is not.
    whole = dlast >= dim or "%s-%02d" % (last, dim) < s["built"][:10]
    page_to = last if whole else prev(last, 1)
    need = [prev(page_to, k) for k in range(35, -1, -1)]
    missing = [m for m in need if m not in c["months"]]
    ok = not missing
    bad += not ok
    print("%-18s file %s..%s, last month %d of %d days solved; the page's window ends %s; months it needs not in the file: %s -> %s"
          % (case, c["first"], last, dlast, dim, page_to, missing, "steps offered" if ok else "steps NOT offered"))
print("cases whose steps the page would not offer:", bad)
