"""D7, item 3, first part: net imports as a percent of demand on the year's stress days, recomputed from the tables.

My own code, written from the definition in warehouse/analysis/findings/hunt_measures.py (stress_day_imports,
_daily_demand, series) and the method note. Nothing of the engine is imported. Standard library only (csv, math).

The definition as the code has it:
  demand        eia930_daily_demand, variable demand_mwh, one row a balancing authority and EIA Eastern day (ts_utc is
                the day at 00:00:00Z). A row without a number is dropped; a value of zero or less is dropped; a day
                held twice keeps its first row in file order. Year = the year of the day's label.
  fault rule    a day whose demand is under a third of, or over three times, the median of its authority and year
                (the median over the days kept so far) is dropped.
  interchange   eia930_daily_total_interchange, variable total_interchange_mwh, same day label, positive for a net
                export. A row without a number is dropped; a day held twice keeps its first row.
  a day counts  when it has both a demand row (after the rules above) and an interchange row.
  stress days   k = max(1, ceil(0.05 * n)) days of the year with the highest demand, n the days that count.
  the measure   minus the sum of the stress days' interchange over the sum of their demand, times 100.
  n             the days that count in the year.
  full year     not the year under way (2026) and n at least 0.9 of the series' largest n (hunt.full_years).

Regions computed: caiso (CISO), ercot (ERCO), pjm (PJM). The other four authorities the family runs on are grids held
or needing a license (ISO-NE, MISO, NYISO, SPP): not read here, no figure of them is computed or printed.
"""
import csv
import datetime as dt
import io
import math
import os

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/"
BAS = {"eia930:CISO": "caiso", "eia930:ERCO": "ercot", "eia930:PJM": "pjm"}
DRAFT = {"caiso": "scan-hunt-b0e45172c6b7", "ercot": "scan-hunt-cff83bb684c8"}
THIS_YEAR = 2026
print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def num(s):
    try:
        f = float(s)
    except ValueError:
        return None
    return None if math.isnan(f) else f


def read(name, variable):
    """{entity: {day: value}} of the wanted authorities, first row of a day kept; counts of what was dropped."""
    p = OUT + name + ".csv"
    st = os.stat(p)
    print(f"\n{name}.csv: {st.st_size:,} bytes, modified {dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    got = {e: {} for e in BAS}
    when = {e: {} for e in BAS}
    c = {"rows": 0, "wanted": 0, "no number": 0, "zero or less": 0, "second row of a day": 0, "other variable": 0}
    with io.open(p, encoding="utf-8", newline="") as f:
        pos = f.tell()
        hdr = 0
        while True:
            pos = f.tell()
            line = f.readline()
            if not line.startswith("#"):
                break
            hdr += 1
        f.seek(pos)
        r = csv.reader(f)
        cols = next(r)
        ie, iv, it, ix, ir = (cols.index(k) for k in ("entity", "variable", "ts_utc", "value", "retrieved_at"))
        for row in r:
            c["rows"] += 1
            e = row[ie]
            if e not in got:
                continue
            if row[iv] != variable:
                c["other variable"] += 1
                continue
            c["wanted"] += 1
            v = num(row[ix])
            if v is None:
                c["no number"] += 1
                continue
            if name == "eia930_daily_demand" and v <= 0:
                c["zero or less"] += 1
                continue
            day = row[it]
            assert day.endswith("T00:00:00Z"), day
            if day in got[e]:
                c["second row of a day"] += 1
                continue
            got[e][day] = v
            when[e][day] = row[ir]
    print(f"  header lines {hdr}; {c}")
    for e in got:
        late = sum(1 for d, w in when[e].items() if w > "2026-12-05T20:03:26Z" or w.replace("-", "").replace(":", "") > "20261205T200326Z")
        ws = sorted(when[e].values())
        print(f"  {e}: {len(got[e])} days, {min(got[e])[:10]} to {max(got[e])[:10]}; retrieved_at from {ws[0]} to {ws[-1]}")
    return got, when


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


dem, dem_when = read("eia930_daily_demand", "demand_mwh")
ti, ti_when = read("eia930_daily_total_interchange", "total_interchange_mwh")

results = {}
for e, region in BAS.items():
    print("\n" + "=" * 100)
    print(region, e)
    by_year = {}
    for day, v in dem[e].items():                        # insertion order is file order
        by_year.setdefault(int(day[:4]), []).append((day, v))
    series = {}
    detail = {}
    for y in sorted(by_year):
        days = by_year[y]
        med = median([v for _, v in days])
        kept = [(d, v) for d, v in days if med / 3 <= v <= med * 3]
        fault = [(d[:10], v) for d, v in days if not (med / 3 <= v <= med * 3)]
        joined = [(d, v, ti[e][d]) for d, v in kept if d in ti[e]]
        unjoined = [(d, v) for d, v in kept if d not in ti[e]]
        n = len(joined)
        if n == 0:
            continue
        k = max(1, int(math.ceil(0.05 * n)))
        # the k highest demands, the first in file order on a tie (pandas nlargest keeps the first)
        order = sorted(range(n), key=lambda i: (-joined[i][1], i))[:k]
        top = [joined[i] for i in order]
        value = -sum(t for _, _, t in top) / sum(v for _, v, _ in top) * 100
        series[y] = (value, n)
        # a check on what the join does: the stress days if every demand day counted, interchange held or not
        k_all = max(1, int(math.ceil(0.05 * len(kept))))
        top_all = sorted(kept, key=lambda dv: -dv[1])[:k_all]
        missing_top = [d[:10] for d, _ in top_all if d not in ti[e]]
        all_year = -sum(t for _, _, t in joined) / sum(v for _, v, _ in joined) * 100
        detail[y] = dict(days_demand=len(days), fault=fault, kept=len(kept), unjoined=len(unjoined), n=n, k=k, top=top, missing_top=missing_top, all_year=all_year,
                         cut=min(v for _, v, _ in top), late_demand=sum(1 for d, _, _ in top if dem_when[e][d] > "20261205T200326Z" and dem_when[e][d][:8] >= "20261205"),
                         )
    most = max(n for _, n in series.values())
    full = [y for y, (_, n) in series.items() if y < THIS_YEAR and n >= 0.9 * most]
    results[region] = (series, full)
    print(f"  the fullest year holds {most} days; a full year holds at least {0.9 * most:.1f}; full years: {full}")
    print("  year | demand days | dropped by the fault rule | days without an interchange row | n (days that count) | k stress days | lowest demand of a stress day, MWh | "
          "measure, percent of demand | the same over every day of the year | stress days by demand alone that have no interchange row")
    for y in sorted(series):
        D = detail[y]
        print(f"  {y} | {D['days_demand']} | {len(D['fault'])} {D['fault'] if D['fault'] else ''} | {D['unjoined']} | {D['n']} | {D['k']} | {D['cut']:,.0f} | "
              f"{series[y][0]!r} | {D['all_year']:.4f} | {len(D['missing_top'])} {D['missing_top'] if D['missing_top'] else ''}")
    if region in DRAFT:
        p = HUNT + DRAFT[region] + ".csv"
        print(f"\n  against the draft's file {DRAFT[region]}.csv (written 5 December 2026 20:03 UTC):")
        print("  year | draft value | mine | difference | draft n | mine n | draft full_year | mine full | same to 1e-9 | same to the printed 1 decimal")
        same9 = same1 = rows = 0
        with io.open(p, encoding="utf-8") as f:
            lines = [ln for ln in f if not ln.startswith("#")]
        for row in csv.DictReader(lines):
            y = int(row["year"])
            dv, dn, dfull = float(row["value"]), float(row["n_observations"]), row["full_year"]
            mv, mn = series[y]
            a = abs(dv - mv) < 1e-9
            b = f"{dv:,.1f}" == f"{mv:,.1f}"
            rows += 1
            same9 += a and dn == mn
            same1 += b
            print(f"  {y} | {dv!r} | {mv!r} | {mv - dv:+.3g} | {dn:.0f} | {mn} | {dfull} | {1 if y in full else 0} | {'yes' if a and dn == mn else 'NO'} | {'yes' if b else 'NO'}")
        print(f"  rows {rows}: same value to 1e-9 and same n: {same9}; same to one printed decimal: {same1}")
    print("\n  the stress days of each full year (day, demand MWh, total interchange MWh, positive is a net export):")
    for y in full:
        D = detail[y]
        months = {}
        for d, v, t in D["top"]:
            months[d[5:7]] = months.get(d[5:7], 0) + 1
        print(f"  {y}: {D['k']} days, by month {dict(sorted(months.items()))}; importing days (interchange under zero): {sum(1 for _, _, t in D['top'] if t < 0)}; "
              f"sum demand {sum(v for _, v, _ in D['top']):,.0f}, sum interchange {sum(t for _, _, t in D['top']):,.0f}")

# kept for the claim script: my yearly series as a small CSV (a few hundred bytes)
with io.open("C:/Users/Shared/Documents/erw-w2/runs/c805/partd/d7_3a_series.csv", "w", encoding="utf-8", newline="\n") as f:
    f.write("pattern,region,year,value,n\n")
    for region, (series, full) in results.items():
        for y, (v, n) in sorted(series.items()):
            f.write(f"stress_day_imports,{region},{y},{v!r},{float(n)!r}\n")
print("\nwrote d7_3a_series.csv")
