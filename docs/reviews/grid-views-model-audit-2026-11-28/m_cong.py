"""Session 11410 (chain 770, part D): the second read of /congestion, measured on the page file alone.

Standard library only. Reads site/data/conditions/congestion.json of the worktree and, through `git show`, the
builds of 20 and 26 November, and prints each measure. Run from anywhere:
    python m_cong.py <worktree>
"""
import datetime as dt
import json
import os
import subprocess
import sys
from collections import defaultdict
from zoneinfo import ZoneInfo

ROOT = sys.argv[1]
P = "site/data/conditions/congestion.json"
TZ = {"spp": ZoneInfo("America/Chicago"), "caiso": ZoneInfo("America/Los_Angeles")}


def load(rev=None):
    if rev is None:
        with open(os.path.join(ROOT, P), encoding="utf-8") as fh:
            return json.load(fh)
    out = subprocess.run(["git", "-C", ROOT, "show", f"{rev}:{P}"], capture_output=True, check=True)
    return json.loads(out.stdout.decode("utf-8"))


def lday(ts, op):
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(TZ[op]).date()


def local_hours(d0, d1, op):
    """Hours of the operator's clock from the start of local day d0 to the end of local day d1."""
    a = dt.datetime.combine(d0, dt.time(0), TZ[op])
    b = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(0), TZ[op])
    return int((b.astimezone(dt.timezone.utc) - a.astimezone(dt.timezone.utc)).total_seconds() // 3600)


F = load()
print("built", F["built"])

# 1. Days held against calendar days, each operator and year
print("\n1. Days with any binding row against the calendar days of the span held")
for op, O in F["constraints"].items():
    first, last = lday(O["first"], op), lday(O["last"], op)
    for y in O["years"]:
        a = max(first, dt.date(int(y), 1, 1))
        z = min(last, dt.date(int(y), 12, 31))
        cal = (z - a).days + 1
        held = O["days_held"][y]
        if held != cal:
            print(f"  {op} {y}: {held} days held of {cal} calendar days ({a} to {z}); {cal - held} without a row")
    print(f"  {op}: years {O['years'][0]} to {O['years'][-1]}, first {first}, last {last}")

# 2. Places: hours held against the hours of the span, each year
print("\n2. Places: hours held against the operator's clock hours of the span held")
short = []
for op, places in F["places"].items():
    for p in places:
        first, last = lday(p["first"], op), lday(p["last"], op)
        for y, v in p["by_year"].items():
            a = max(first, dt.date(int(y), 1, 1))
            z = min(last, dt.date(int(y), 12, 31))
            exp = local_hours(a, z, op)
            if v["hours"] != exp:
                short.append((p["id"], y, v["hours"], exp))
        print(f"  {p['id']}: years {p['years'][0]} to {p['years'][-1]}, {first} to {last}")
for s in short:
    print(f"  short: {s[0]} {s[1]}: {s[2]} hours held of {s[3]} ({s[3] - s[2]} missing)")
print(f"  place-years short of their span: {len(short)}")

# 3. The energy part, the same at every place of one operator, every month
print("\n3. The energy part within each operator, month by month")
for op, places in F["places"].items():
    by_m = defaultdict(set)
    for p in places:
        for m in p["monthly"]:
            if m[3] is not None:
                by_m[m[0]].add(m[3])
    diff = [k for k, s in by_m.items() if len(s) > 1]
    print(f"  {op}: months {len(by_m)}, months whose energy part differs between places {len(diff)} {sorted(diff)[:8]}")

# 4. The default view: SPP, its newest year, by cost; the top ten and how many share each
O = F["constraints"]["spp"]
Y = O["years"][-1]
print(f"\n4. SPP {Y}: the top ten by summed size and by hours, and their labels")
for k in ("by_cost", "by_hours"):
    for i, e in enumerate(O["top"][Y][k][:10]):
        c = O["constraints"][e]
        yy = c["by_year"][Y]
        print(f"  {k} {i + 1}. {e} | hours {yy['hours']} cost {yy['cost']} mean {yy['abs_mean']} max {yy['abs_max']}")

# 5. Every year held, SPP by hours: keys sharing a name
print("\n5. Every year held, SPP and CAISO by hours: names on more than one row of the 25")
for op in ("spp", "caiso"):
    O2 = F["constraints"][op]
    names = defaultdict(list)
    for i, e in enumerate(O2["top"]["all"]["by_hours"]):
        names[O2["constraints"][e]["name"]].append((i + 1, e, O2["constraints"][e]["hours"]))
    for n, rows in names.items():
        if len(rows) > 1:
            print(f"  {op} {n}: {rows}")

# 6. Revisions: the 20 November build against this one, months wholly before 16 November 2026
print("\n6. The page file of 20 November against this build: months before November 2026")
for rev in ("3b1ad41e8", "26b00d06b"):
    G = load(rev)
    print(f"  build {G['built']} ({rev})")
    n = changed = 0
    ex = []
    for op, places in G["places"].items():
        now = {p["id"]: {m[0]: m for m in p["monthly"]} for p in F["places"][op]}
        for p in places:
            for m in p["monthly"]:
                if m[0] >= "2026-11":
                    continue
                q = now.get(p["id"], {}).get(m[0])
                if q is None:
                    continue
                n += 1
                if q[1:] != m[1:]:
                    changed += 1
                    ex.append((p["id"], m[0], "hours", m[1], q[1], "lmp", m[2], q[2], "cong", m[4], q[4]))
    print(f"    place-months compared {n}, changed {changed}")
    for e in ex[:12]:
        print("     ", e)
    cn = cc = 0
    cex = []
    for op, O3 in G["constraints"].items():
        for e, c in O3["constraints"].items():
            q = F["constraints"][op]["constraints"].get(e)
            if q is None:
                continue
            for y, v in c["by_year"].items():
                if y >= "2026":
                    continue
                cn += 1
                if q["by_year"].get(y) != v:
                    cc += 1
                    cex.append((e, y, v, q["by_year"].get(y)))
    print(f"    constraint-years before 2026 compared {cn}, changed {cc}")
    for e in cex[:6]:
        print("     ", e)
    for op in G["constraints"]:
        for y in G["constraints"][op]["years"]:
            if y >= "2026":
                continue
            a, b = G["constraints"][op]["hours_by_year"].get(y), F["constraints"][op]["hours_by_year"].get(y)
            if a != b:
                print(f"    {op} {y} constraint-hours {a} then {b}")
    old_places = {p["id"]: p["years"] for ps in G["places"].values() for p in ps}
    print("    places' years then:", {k: (v[0], v[-1]) for k, v in old_places.items()})

# 7. SP15, October 2026, now
for p in F["places"]["caiso"]:
    if p["id"] == "caiso:TH_SP15_GEN-APND":
        print("\n7. SP15 October 2026 now:", [m for m in p["monthly"] if m[0] == "2026-10"])

# 8. The hour of the day: hour 0 is the hour starting 00:00 (the connector takes SPP's interval end less one hour)
print("\n8. A constraint's hod_month cell h is the hour starting h:00 on the operator's clock; SPP's files stamp the end")
