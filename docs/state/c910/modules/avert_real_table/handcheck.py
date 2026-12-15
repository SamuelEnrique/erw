"""Chain 910 (session 23062): the marginal-rate figures of the flat-load and grid-rate answers, counted with the csv module alone.

AVERT (epa_avert_marginal_co2_hourly, co2_rate_marginal): each hour's local standard clock is UTC-6 (Texas) or UTC-8 (California); the
rate of a (month, hour of day) is the mean of 2023's hours with that local month and hour. An hour of the period asked gets the rate of
its own local month and hour. The average rate: carbon_intensity_hourly, intensity_demand, eia930:ERCO and eia930:CISO, hour by hour.
A flat 100 MW load: tons = 100 x the sum of the hours' kg per MWh / 1000. Usage: avert_62_handcheck.py <tables folder>"""
import csv
import datetime as dt
import os
import sys

folder = sys.argv[1]
REGION = {"ERCOT": ("avert:texas", "eia930:ERCO", 6), "CAISO": ("avert:california", "eia930:CISO", 8)}


def rows(name, entities):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] in entities:
                yield r


def utc(ts):
    return dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")


cells = {}
for r in rows("epa_avert_marginal_co2_hourly.csv", {v[0] for v in REGION.values()}):
    grid = next(g for g, v in REGION.items() if v[0] == r["entity"])
    local = utc(r["ts_utc"]) - dt.timedelta(hours=REGION[grid][2])
    cells.setdefault((grid, local.month, local.hour), []).append(float(r["value"]))
profile = {k: sum(v) / len(v) for k, v in cells.items()}
avg = {}
for r in rows("carbon_intensity_hourly.csv", {v[1] for v in REGION.values()}):
    if r["variable"] == "intensity_demand" and r["ts_utc"][:4] in ("2023", "2024"):
        grid = next(g for g, v in REGION.items() if v[1] == r["entity"])
        avg.setdefault(grid, {})[r["ts_utc"]] = float(r["value"])


def marginal(grid, ts):
    local = utc(ts) - dt.timedelta(hours=REGION[grid][2])
    return profile[(grid, local.month, local.hour)]


def period(year):
    t = dt.datetime(year, 1, 1)
    while t.year == year:
        yield t.strftime("%Y-%m-%dT%H:%M:%SZ")
        t += dt.timedelta(hours=1)


for grid in ("ERCOT", "CAISO"):
    for year in (2023, 2024):
        every = list(period(year))
        m = [marginal(grid, ts) for ts in every]
        print(f"{grid} {year} every hour ({len(every)}): marginal mean {sum(m) / len(m):.4f} kg; flat 100 MW {sum(m) * 100 / 1000:,.1f} t")
    both = [ts for ts in period(2023) if ts in avg.get(grid, {})]
    a = [avg[grid][ts] for ts in both]
    m = [marginal(grid, ts) for ts in both]
    print(f"{grid} 2023 hours with the average rate ({len(both)}): average mean {sum(a) / len(a):.4f} kg, {sum(a) * 100 / 1000:,.1f} t; "
          f"marginal mean {sum(m) / len(m):.4f} kg, {sum(m) * 100 / 1000:,.1f} t")
joint = [ts for ts in period(2023) if all(ts in avg.get(g, {}) for g in REGION)]
for grid in ("ERCOT", "CAISO"):
    a = [avg[grid][ts] for ts in joint]
    m = [marginal(grid, ts) for ts in joint]
    print(f"{grid} 2023 hours both grids' average rate held ({len(joint)}): average {sum(a) * 100 / 1000:,.1f} t; marginal {sum(m) * 100 / 1000:,.1f} t")
