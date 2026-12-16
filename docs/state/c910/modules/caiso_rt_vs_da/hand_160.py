"""Chain 910 (session 23160): from iso_hub_prices_history alone, the clock hours of a span (California standard time, UTC-8) in which a
CAISO hub's real-time price (the mean of its four 15-minute means) was above, below or equal to the same hour's day-ahead price.

    <python> runs/c910/hand_160.py <iso_hub_prices_history.csv> <caiso node> <first local day> <day after the last>
"""
import csv
import datetime as dt
import sys

path, node, first, end = sys.argv[1], sys.argv[2], dt.datetime.fromisoformat(sys.argv[3]), dt.datetime.fromisoformat(sys.argv[4])
lo, hi = first + dt.timedelta(hours=8), end + dt.timedelta(hours=8)      # the span in UTC
rt, da = {}, {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:" + node or r["variable"] not in ("lmp_rtm_15m_mean", "lmp_dam"):
            continue
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ")
        if not lo <= t < hi:
            continue
        h = r["ts_utc"][:13]
        if r["variable"] == "lmp_dam":
            da[h] = float(r["value"])
        else:
            rt.setdefault(h, {})[r["ts_utc"]] = float(r["value"])
pairs = {h: (sum(v.values()) / 4, da[h], list(v.values())) for h, v in rt.items() if len(v) == 4 and h in da}
above = sum(1 for a, b, _ in pairs.values() if a > b)
below = sum(1 for a, b, _ in pairs.values() if a < b)
print(node, sys.argv[3], "to", sys.argv[4], "paired", len(pairs), "above", above, "below", below, "equal", len(pairs) - above - below,
      "intervals above", sum(1 for _, b, v in pairs.values() for x in v if x > b),
      "mean rt less da", round(sum(a - b for a, b, _ in pairs.values()) / len(pairs), 6))
