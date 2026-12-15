"""Chain 910 (session 23011): a hand check of ercot_as_price_year by another route. The csv module and the standard
library's time zones only: no pandas and no code shared with the module.

The module reads the daily roll-up (ercot_as_prices_daily). This check does not open that table: it reads ERCOT's hourly
clearing prices (ercot_as_prices, variable mcpc_dam, one row an hour), places each hour on ERCOT's Central clock, takes
each local day's mean of its hours rounded to four places half up (as the roll-up's note says it does), and then the
plain mean of the year's daily means. It also prints the mean of every hour, which the card says differs only through
the two clock-change days.

    python runs/c910/handcheck_ercot_as_price_year.py
"""
import csv
import datetime as dt
import json
import os
import sys
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TABLE = r"C:\Users\lossa\Documents\erw\runs\c910\in\ercot_as_prices.csv"
CARD = os.path.join(WT, "docs", "state", "c910", "modules", "ercot_as_price_year", "ercot_as_price_year.json")
CENTRAL = ZoneInfo("America/Chicago")
YEARS = (2024, 2025)

days = {}      # local day -> the hours' prices, as Decimals
with open(TABLE, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(line for line in f if not line.startswith("#")):
        if row["entity"] != "ercot:REGUP" or row["variable"] != "mcpc_dam":
            continue
        t = dt.datetime.strptime(row["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(CENTRAL)
        if t.year in YEARS:
            days.setdefault(t.date().isoformat(), []).append(Decimal(row["value"]))
mine = {}
for key, y in (("a", YEARS[0]), ("b", YEARS[1])):
    mine_days = sorted(d for d in days if d.startswith(str(y)))
    need = (dt.date(y + 1, 1, 1) - dt.date(y, 1, 1)).days
    assert len(mine_days) == need, f"{y}: {len(mine_days)} of {need} days in the hourly table"
    daily = [(sum(days[d]) / len(days[d])).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP) for d in mine_days]
    hours = sum(len(days[d]) for d in mine_days)
    mine["year_" + key] = y
    mine["days_" + key] = len(mine_days)
    mine["hours_" + key] = hours
    mine["mean_" + key] = float(sum(daily) / len(daily))
    mine["mean_of_every_hour_" + key] = float(sum(sum(days[d]) for d in mine_days) / hours)
    mine["days_not_of_24_hours_" + key] = sorted((d, len(days[d])) for d in mine_days if len(days[d]) != 24)
mine["change_usd"] = mine["mean_b"] - mine["mean_a"]
mine["change_pct"] = (mine["mean_b"] - mine["mean_a"]) / mine["mean_a"] * 100
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
n, bad, checked = card["numbers"], 0, 0
print("question:", card["question"])
print("the card:", card["subtitle"])
for k, v in mine.items():
    if k not in n:
        print(f"{k:26s} hand {v}   (not a number of the card: shown for the reader)")
        continue
    c = n[k]
    if isinstance(v, int):
        ok = c == v
        print(f"{k:26s} hand {v:>12d}   card {c:>12d}   {'match' if ok else 'DIFFERENT'}")
    else:
        places = 1 if k.endswith("_pct") else 2      # the card prints USD per MW per hour to the cent and the percent to one place
        ok = round(c, places) == round(v, places) and abs(c - v) < 1e-4
        print(f"{k:26s} hand {v:12.6f}   card {c:12.6f}   {'match' if ok else 'DIFFERENT'}")
    checked += 1
    bad += 0 if ok else 1
print(f"{checked} figures checked, {bad} different")
sys.exit(1 if bad else 0)
