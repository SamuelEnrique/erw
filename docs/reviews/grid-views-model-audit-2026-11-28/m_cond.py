"""Session 11410 (chain 770, part D): the second read of /conditions, measured on the page files alone.

Standard library only. Reads site/data/conditions/<op>.json of the worktree and, through `git show`, the builds of
20 and 26 November, and prints each measure:
    python m_cond.py <worktree>
"""
import datetime as dt
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo

ROOT = sys.argv[1]
D = "site/data/conditions"
CUT = sys.argv[2] if len(sys.argv) > 2 else "2026-11-01"
OPS = ["caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone"]
TZ = {"caiso": "America/Los_Angeles", "ercot": "America/Chicago", "spp": "America/Chicago", "miso": "America/Chicago",
      "pjm": "America/New_York", "nyiso": "America/New_York", "isone": "America/New_York"}


def load(op, rev=None):
    if rev is None:
        with open(os.path.join(ROOT, D, op + ".json"), encoding="utf-8") as fh:
            return json.load(fh)
    out = subprocess.run(["git", "-C", ROOT, "show", f"{rev}:{D}/{op}.json"], capture_output=True, check=True)
    return json.loads(out.stdout.decode("utf-8"))


def clock_hours(day, tz):
    z = ZoneInfo(tz)
    d = dt.date.fromisoformat(day)
    a = dt.datetime.combine(d, dt.time(0), z).astimezone(dt.timezone.utc)
    b = dt.datetime.combine(d + dt.timedelta(days=1), dt.time(0), z).astimezone(dt.timezone.utc)
    return int((b - a).total_seconds() // 3600)


# 1. Revisions: daily rows of the 20 November build against this build, days before 2026-11-01
print("1. Daily figures of the build of 20 November against this build (days before 2026-11-01)")
for rev in ("3b1ad41e8",):
    for op in OPS:
        old, new = load(op, rev), load(op)
        oc, nc = old["daily_columns"], new["daily_columns"]
        nd = {r[0]: r for r in new["daily"]}
        per = Counter()
        ex = defaultdict(list)
        n = 0
        for r in old["daily"]:
            if r[0] >= CUT or r[0] not in nd:
                continue
            n += 1
            q = nd[r[0]]
            for i, c in enumerate(oc[1:], start=1):
                j = nc.index(c)
                if r[i] != q[j]:
                    per[c] += 1
                    if len(ex[c]) < 3:
                        ex[c].append((r[0], r[i], q[j]))
        print(f"  {op}: {n} days compared; changed by column {dict(per)}")
        for c, e in ex.items():
            print(f"     {c}: {e}")
        # the days whose change is largest in demand_peak
        di = oc.index("demand_peak")
        big = sorted(((abs((nd[r[0]][di] or 0) - (r[di] or 0)), r[0], r[di], nd[r[0]][di]) for r in old["daily"]
                      if r[0] < "2026-11-01" and r[0] in nd and r[di] is not None and nd[r[0]][di] is not None), reverse=True)[:3]
        print(f"     largest peak changes: {big}")
        # when the changed days fall
        days = sorted({r[0] for r in old["daily"] if r[0] < "2026-11-01" and r[0] in nd and r[1:] != [nd[r[0]][nc.index(c)] for c in oc[1:]]})
        if days:
            print(f"     changed days from {days[0]} to {days[-1]}: {len(days)}")

# 2. Missing hours inside the kept windows: days whose demand, forecast, outage or constraint hours fall short
print("\n2. Hours held a local day in the kept hourly windows, against the clock's hours")
for op in OPS:
    f = load(op)
    hc = f["hourly_columns"]
    z = ZoneInfo(TZ[op])
    short = Counter()
    ex = defaultdict(list)
    for wid, rows in f["hourly"].items():
        byday = defaultdict(lambda: Counter())
        for r in rows:
            t = dt.datetime.fromisoformat(r[0].replace("Z", "+00:00")).astimezone(z)
            day = t.date().isoformat()
            for c in ("demand", "forecast", "out_total", "cons_n"):
                if r[hc.index(c)] is not None:
                    byday[day][c] += 1
        for day, cnt in byday.items():
            want = clock_hours(day, TZ[op])
            for c in ("demand", "forecast", "out_total", "cons_n"):
                if 0 < cnt[c] < want:
                    short[c] += 1
                    if len(ex[c]) < 4:
                        ex[c].append((wid, day, cnt[c], want))
    print(f"  {op}: days with some but not all hours: {dict(short)}")
    for c, e in ex.items():
        print(f"     {c}: {e}")

# 3. The newest window: the last day with demand, the days after it
print("\n3. The newest window: where demand and the forecast stop")
for op in OPS:
    f = load(op)
    w = f["windows"][0]
    dc = f["daily_columns"]
    last_dem = max((r[0] for r in f["daily"] if r[dc.index("demand_peak")] is not None), default=None)
    last_fc = max((r[0] for r in f["daily"] if r[dc.index("forecast_peak")] is not None), default=None)
    rows_after = [r[0] for r in f["daily"] if r[0] > (last_dem or "")]
    print(f"  {op}: window {w['start']} to {w['end']}; last day with demand {last_dem}; last with a forecast {last_fc}; "
          f"daily rows after the last demand day {rows_after}; file's last_day {f['last_day']}")

# 4. Held grids: any figure in a strip that is not shown
print("\n4. Held grids: figures in strips whose status is not 'shown'")
for op in OPS:
    f = load(op)
    dc = f["daily_columns"]
    hc = f["hourly_columns"]
    st = f["strips"]
    cols = {"out": ["out_mean", "out_max"], "constraints": ["cons_hours", "cons_max"], "scarcity": ["adder_hours", "adder_max"],
            "alerts": ["alerts"]}
    hcols = {"out": ["out_total", "out_planned", "out_forced"], "constraints": ["cons_n", "cons_max"], "scarcity": ["adder"]}
    found = {}
    for s, cs in cols.items():
        if st[s]["status"] == "shown":
            continue
        n = sum(1 for r in f["daily"] for c in cs if r[dc.index(c)] is not None)
        hn = sum(1 for rows in f["hourly"].values() for r in rows for c in hcols.get(s, []) if r[hc.index(c)] is not None)
        found[s] = (st[s]["status"], n, hn)
    print(f"  {op}: {found}; alerts rows {len(f['alerts'])}")

# 5. Alerts kinds and the newest alert, each grid that shows them
print("\n5. Alerts: the newest row and the count by kind")
for op in ("caiso", "ercot"):
    f = load(op)
    print(f"  {op}: rows {len(f['alerts'])}, newest {max(a[0] for a in f['alerts'])}, kinds {Counter(a[1] for a in f['alerts']).most_common(6)}")

# 6. The adder: the newest day with an adder figure
f = load("ercot")
dc = f["daily_columns"]
print("\n6. ERCOT adder: newest day with a figure",
      max(r[0] for r in f["daily"] if r[dc.index("adder_hours")] is not None))
