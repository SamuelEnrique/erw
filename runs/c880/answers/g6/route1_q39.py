"""Chain 880 g6, route 1 for Q39 (pandas), on EIA's own table eia_state_generation_monthly (Form EIA-923, all sectors).
Share = (WND + SUN over the twelve months) / (ALL over the twelve months), October 2025 to September 2026 against October 2024 to September 2025.
Why not state_generation_mix_monthly: its 2025 totals hold stale not_itemized rows beside the later fuel rows they stood for (diag39.out),
so its total exceeds EIA's all-fuels figure; its wind and solar rows match EIA's.
Rule for a missing wind or solar row: a state with no row of that fuel in any of the 24 months counts it as none (EIA lists no such plant output);
a state with that fuel in some months but not others is left blank (EIA withheld the month), never filled. ALL must be present in all 24.
Writes q39_windsun.csv (route 1 of record) and keeps the earlier mix-table result as q39_windsun_mixtable.csv if present.
"""
import os
import pandas as pd

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HERE = os.path.dirname(os.path.abspath(__file__))
STATES = ("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA "
          "RI SC SD TN TX UT VA VT WA WI WV WY").split()
NEW = ["2025-%02d" % m for m in (10, 11, 12)] + ["2026-%02d" % m for m in range(1, 10)]
OLD = ["2024-%02d" % m for m in (10, 11, 12)] + ["2025-%02d" % m for m in range(1, 10)]

name = "eia_state_generation_monthly.csv"
skip = 0
with open(OUT + name, encoding="utf-8") as fh:
    for line in fh:
        if not line.startswith("#"):
            break
        skip += 1
df = pd.read_csv(OUT + name, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value", "unit"], dtype={"entity": str, "ts_utc": str})
print("newest month in the table:", df["ts_utc"].max())
df["month"] = df["ts_utc"].str[:7]
p = df["entity"].str.split(":")
df["st"], df["fuel"] = p.str[2], p.str[3]
everwind = set(df[df.fuel == "WND"].st)
eversun = set(df[df.fuel == "SUN"].st)
df = df[df["month"].isin(NEW + OLD) & df["fuel"].isin(["ALL", "WND", "SUN"])]
assert set(df["unit"]) == {"MWh"}
assert not df.duplicated(["st", "fuel", "month"]).any()

if os.path.exists(os.path.join(HERE, "q39_windsun.csv")) and not os.path.exists(os.path.join(HERE, "q39_windsun_mixtable.csv")):
    os.rename(os.path.join(HERE, "q39_windsun.csv"), os.path.join(HERE, "q39_windsun_mixtable.csv"))

rows = []
for s in STATES + ["US"]:
    d = df[df.st == s]
    n = {f: len(d[d.fuel == f]) for f in ("ALL", "WND", "SUN")}
    why = []
    if n["ALL"] != 24:
        why.append("ALL %d of 24" % n["ALL"])
    for f in ("WND", "SUN"):
        if 0 < n[f] < 24:
            why.append("%s %d of 24 (withheld months)" % (f, n[f]))
    if why:
        rows.append((s, None, None, None, "; ".join(why)))
        print("blank", s, why, "| table ever has WND:", s in everwind, "SUN:", s in eversun)
        continue
    note = ";".join("no %s rows in the 24 months%s" % (f, "" if s not in (everwind if f == "WND" else eversun) else " (has some before)") for f in ("WND", "SUN") if n[f] == 0)
    sh = {}
    for lab, months in (("new", NEW), ("old", OLD)):
        x = d[d.month.isin(months)]
        sh[lab] = x[x.fuel.isin(["WND", "SUN"])].value.sum() / x[x.fuel == "ALL"].value.sum() * 100.0
    rows.append((s, sh["new"], sh["old"], sh["new"] - sh["old"], note))

with open(os.path.join(HERE, "q39_windsun.csv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("state,now_oct2025_sep2026_pct,year_before_oct2024_sep2025_pct,change_points,note\n")
    for r in rows:
        fh.write(",".join("" if v is None else (("%.4f" % v) if isinstance(v, float) else str(v)) for v in r) + "\n")

st = [r for r in rows if r[0] not in ("US", "DC") and r[3] is not None]
print("states with a figure", len(st), "rose", sum(r[3] > 0 for r in st), "fell", sum(r[3] < 0 for r in st))
print("biggest rise", max(st, key=lambda r: r[3])[:4])
print("biggest fall", min(st, key=lambda r: r[3])[:4])
print("fell:", sorted((r[0], round(r[3], 2)) for r in st if r[3] < 0))
print("top now:", sorted(((round(r[1], 1), r[0]) for r in st), reverse=True)[:5])
print("DC", [r for r in rows if r[0] == "DC"][0][:4], "US", [r for r in rows if r[0] == "US"][0][:4])
print("notes:", [(r[0], r[4]) for r in rows if r[4]])
