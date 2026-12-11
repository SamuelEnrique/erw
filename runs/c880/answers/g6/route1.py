"""Chain 880 g6, route 1 (pandas): the three state maps, Q37 price, Q38 bill, Q39 wind and sun share.
Newest twelve whole months held (October 2025 to September 2026) against the twelve before (October 2024 to September 2025).
Read only from C:/Users/Shared/Documents/erw/warehouse/output. Writes q37_price.csv, q38_bill.csv, q39_windsun.csv beside this file.
Nothing is filled: a state lacking any month of either window gets empty cells and is listed.
"""
import os
import sys
import pandas as pd

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HERE = os.path.dirname(os.path.abspath(__file__))
STATES = ("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA "
          "RI SC SD TN TX UT VA VT WA WI WV WY").split()
assert len(STATES) == 51
NEW = ["2025-%02d" % m for m in (10, 11, 12)] + ["2026-%02d" % m for m in range(1, 10)]
OLD = ["2024-%02d" % m for m in (10, 11, 12)] + ["2025-%02d" % m for m in range(1, 10)]


def load(name, cols=("entity", "variable", "ts_utc", "value", "unit")):
    path = OUT + name
    with open(path, encoding="utf-8") as fh:
        skip = 0
        for line in fh:
            if line.startswith("#"):
                skip += 1
            else:
                break
    df = pd.read_csv(path, skiprows=skip, usecols=list(cols), dtype={"entity": str, "variable": str, "ts_utc": str, "unit": str})
    df["month"] = df["ts_utc"].str[:7]
    df = df[df["month"].isin(NEW + OLD)]
    print(name, "max month in file window:", df["month"].max())
    return df


def write(fname, rows, header):
    with open(os.path.join(HERE, fname), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(header + "\n")
        for r in rows:
            fh.write(",".join("" if v is None else (("%.4f" % v) if isinstance(v, float) else str(v)) for v in r) + "\n")


def summary(label, rows):
    st = [r for r in rows if r[0] not in ("US", "DC") and r[3] is not None]
    up = [r for r in st if r[3] > 0]
    dn = [r for r in st if r[3] < 0]
    fl = [r for r in st if r[3] == 0]
    print(label, "states with a figure", len(st), "rose", len(up), "fell", len(dn), "flat", len(fl))
    print("  biggest rise", max(st, key=lambda r: r[3])[:4], "biggest fall", min(st, key=lambda r: r[3])[:4])
    dc = [r for r in rows if r[0] == "DC"][0]
    us = [r for r in rows if r[0] == "US"][0]
    print("  DC", dc[1:4], "US", us[1:4])
    print("  missing:", [r[0] for r in rows if r[3] is None])


# Q37: price, residential, cents per kWh, plain mean of the twelve monthly prices
p = load("eia_retail_electricity_prices.csv")
p = p[p["entity"].str.endswith(":RES")].copy()
assert set(p["unit"]) == {"USD/MWh"}
p["st"] = p["entity"].str.split(":").str[2]
assert not p.duplicated(["st", "month"]).any()
P = p.set_index(["st", "month"])["value"] / 10.0  # cents per kWh
rows37 = []
for s in STATES + ["US"]:
    try:
        a = sum(P[(s, m)] for m in OLD) / 12.0
        b = sum(P[(s, m)] for m in NEW) / 12.0
        rows37.append((s, b, a, (b / a - 1) * 100.0))
    except KeyError as e:
        rows37.append((s, None, None, None))
        print("Q37 missing", s, e)
write("q37_price.csv", rows37, "state,now_oct2025_sep2026_cents_kwh,year_before_oct2024_sep2025_cents_kwh,change_pct")
summary("Q37", rows37)

# Q38: bill = price x sales / customers each month, USD per customer per month, mean of twelve
s_ = load("eia_retail_sales_monthly.csv")
s_ = s_[s_["entity"].str.endswith(":RES")].copy()
s_["st"] = s_["entity"].str.split(":").str[2]
assert not s_.duplicated(["variable", "st", "month"]).any()
SALES = s_[s_["variable"] == "retail_sales"].set_index(["st", "month"])["value"]  # MWh
CUST = s_[s_["variable"] == "customers"].set_index(["st", "month"])["value"]  # count
assert set(s_[s_["variable"] == "retail_sales"]["unit"]) == {"MWh"}
rows38 = []
for s in STATES + ["US"]:
    try:
        def bill(m):
            c = CUST[(s, m)]
            assert c > 0, (s, m, c)
            return P[(s, m)] / 100.0 * SALES[(s, m)] * 1000.0 / c  # dollars per customer that month
        a = sum(bill(m) for m in OLD) / 12.0
        b = sum(bill(m) for m in NEW) / 12.0
        rows38.append((s, b, a, (b / a - 1) * 100.0, b - a))
    except KeyError as e:
        rows38.append((s, None, None, None, None))
        print("Q38 missing", s, e)
write("q38_bill.csv", rows38, "state,now_oct2025_sep2026_usd_month,year_before_oct2024_sep2025_usd_month,change_pct,change_usd_month")
summary("Q38", rows38)

# Q39: wind + solar share of net generation, twelve-month sums; total = all groups + not_itemized (= EIA all fuels)
g = load("state_generation_mix_monthly.csv")
g["st"] = g["entity"].str.split(":").str[1]
assert not g.duplicated(["st", "variable", "month"]).any()
tot = g.groupby(["st", "month"])["value"].sum()
ws = g[g["variable"].isin(["net_generation_wind_mwh", "net_generation_solar_mwh"])].groupby(["st", "month"])["value"].sum()
rows39 = []
absent = []
for s in STATES + ["US"]:
    sums = {}
    ok = True
    for lab, months in (("new", NEW), ("old", OLD)):
        t = w = 0.0
        for m in months:
            if (s, m) not in tot.index:
                ok = False
                print("Q39 no total", s, m)
                continue
            t += tot[(s, m)]
            if (s, m) in ws.index:
                w += ws[(s, m)]
            else:
                absent.append((s, m))
        sums[lab] = (w, t)
    if not ok:
        rows39.append((s, None, None, None))
        continue
    b = sums["new"][0] / sums["new"][1] * 100.0
    a = sums["old"][0] / sums["old"][1] * 100.0
    rows39.append((s, b, a, b - a))
print("Q39 state-months with neither a wind nor a solar row (counted as none):", sorted(set(x[0] for x in absent)), len(absent))
write("q39_windsun.csv", rows39, "state,now_oct2025_sep2026_pct,year_before_oct2024_sep2025_pct,change_points")
summary("Q39", rows39)
