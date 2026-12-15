"""Chain 910 (session 23053): a hand check of the real-time price in the hours CAISO curtailed solar in 2025, at NP15.

A copy of the session's runs/c910/rt53_handcheck.py (runs/ is not in git). Its output of 15 December 2026 is handcheck.out, beside it.

Only the csv module reads the tables: no pandas, and none of the Research answer's functions. It redoes, from the three tables
themselves, what the card says it did:

  the hours        2025 on Pacific standard time (UTC-8 all year): the UTC hours from 2025-01-01T08:00Z to 2026-01-01T07:00Z, 8,760
  curtailment      caiso_curtailment_intervals, entity caiso:ISO, a variable that begins curtailed_solar_, freq PT5M (MW, counted as
                   MW x 5/60 MWh) or PT1H (MWh); a clock hour is a solar curtailment hour when the MWh of its rows above zero sum above zero
  real-time price  iso_hub_prices_history, market caiso_rtm, variable lmp_rtm_15m_mean, node TH_NP15_GEN-APND: one value a quarter hour
                   (:00, :15, :30, :45); an hour's price is the plain mean of its four values, and an hour without all four is not counted
  rate             carbon_intensity_hourly, entity eia930:CISO, variable intensity_demand, a value held: the card compares only the hours
                   that hold a price and a rate, so the same rule is applied here, and the figures without that rule are printed apart

    python <repo>/docs/state/c910/modules/curtailment_realtime_price/handcheck.py <tables folder>
"""
import csv
import datetime as dt
import os
import sys

FOLDER = sys.argv[1]
LO, HI = "2025-01-01T08:00:00Z", "2026-01-01T08:00:00Z"      # 2025 on Pacific standard time, as UTC
NODE = "TH_NP15_GEN-APND"
QUARTERS = ("00", "15", "30", "45")


def rows(table):
    """The table's rows as lists, with the place of each column; the lines that begin with # at the top are its header and are passed over."""
    path = os.path.join(FOLDER, table + ".csv")
    with open(path, encoding="utf-8", newline="") as f:
        while True:
            pos = f.tell()
            line = f.readline()
            if not line.startswith("#"):
                break
        f.seek(pos)
        reader = csv.reader(f)
        head = next(reader)
        at = {c: i for i, c in enumerate(head)}
        for r in reader:
            yield r, at


start = dt.datetime(2025, 1, 1, 8)
period = [(start + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H") for i in range(8760)]
assert period[-1] == "2026-01-01T07"

# 1. the solar curtailment hours
mwh = {}
for r, at in rows("caiso_curtailment_intervals"):
    if r[at["entity"]] != "caiso:ISO" or not r[at["variable"]].startswith("curtailed_solar_"):
        continue
    ts, freq, unit = r[at["ts_utc"]], r[at["freq"]], r[at["unit"]]
    if freq not in ("PT5M", "PT1H") or not (LO <= ts < HI):
        continue
    if (freq, unit) not in (("PT5M", "MW"), ("PT1H", "MWh")):
        sys.exit(f"a row not known: {r}")
    v = float(r[at["value"]]) * (5 / 60 if freq == "PT5M" else 1)
    if v > 0:
        mwh[ts[:13]] = mwh.get(ts[:13], 0.0) + v
curtailed = {h for h, v in mwh.items() if round(v, 6) > 0}

# 2. the real-time price at NP15: four quarter hours to an hour
quarters = {}
for r, at in rows("iso_hub_prices_history"):
    if r[at["market"]] != "caiso_rtm" or r[at["variable"]] != "lmp_rtm_15m_mean" or r[at["node"]] != NODE:
        continue
    ts = r[at["ts_utc"]]
    if not (LO <= ts < HI) or r[at["value"]] == "":
        continue
    if ts[14:16] not in QUARTERS or ts[16:] != ":00Z":
        continue
    quarters.setdefault(ts[:13], {}).setdefault(ts[14:16], float(r[at["value"]]))      # a quarter hour listed twice: the first
price = {h: sum(q.values()) / 4 for h, q in quarters.items() if len(q) == 4}
short = [h for h, q in quarters.items() if len(q) < 4]

# 3. the hours that hold a CO2 rate
rate = set()
for r, at in rows("carbon_intensity_hourly"):
    if r[at["entity"]] == "eia930:CISO" and r[at["variable"]] == "intensity_demand" and r[at["value"]] != "" and LO <= r[at["ts_utc"]] < HI:
        rate.add(r[at["ts_utc"]][:13])


def mean(hours):
    return sum(price[h] for h in hours) / len(hours) if hours else float("nan")


with_price = [h for h in period if h in price]
compared = [h for h in with_price if h in rate]
c_in, c_out = [h for h in compared if h in curtailed], [h for h in compared if h not in curtailed]
print("hours of 2025 (Pacific standard time):", len(period))
print("hours with a real-time price at NP15 (all four 15-minute values):", len(with_price))
print("hours with some of the four values and not all:", len(short))
print("hours with a CO2 rate:", sum(1 for h in period if h in rate))
print("hours compared (a price and a rate):", len(compared))
print("solar curtailment hours of 2025, all:", sum(1 for h in period if h in curtailed), "| MWh in them:", round(sum(mwh[h] for h in period if h in curtailed), 3))
print("solar curtailment hours compared:", len(c_in))
print("solar curtailment hours not compared (no price or no rate):", sum(1 for h in period if h in curtailed and h not in set(compared)))
print("other hours compared:", len(c_out))
print("mean real-time price, curtailment hours compared, USD per MWh: %.4f" % mean(c_in))
print("mean real-time price, other hours compared, USD per MWh: %.4f" % mean(c_out))
print("mean real-time price, every hour compared, USD per MWh: %.4f" % mean(compared))
# apart: without the rule that an hour must also hold a CO2 rate (not the card's figures)
a_in, a_out = [h for h in with_price if h in curtailed], [h for h in with_price if h not in curtailed]
print("apart, every hour with a price whatever the rate: curtailment hours", len(a_in), "mean %.4f" % mean(a_in), "| other hours", len(a_out),
      "mean %.4f" % mean(a_out))
