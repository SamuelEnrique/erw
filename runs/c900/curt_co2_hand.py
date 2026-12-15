"""Chain 900, session 21036: a hand count of Research's answer "When CAISO curtailed wind or solar in 2024, how clean was
the grid in those hours compared with the rest of the year?" (window 910's curtailment_hours_price_co2, landing E), from
the two tables alone, with plain pandas and none of the engine's code.

  hours: caiso_curtailment_intervals, entity caiso:ISO, rows of curtailed_solar_* and curtailed_wind_* at PT5M (MW, times
         5/60 for MWh) or PT1H (MWh); only values above zero; summed by the UTC clock hour; 2024 in Pacific standard time
         (UTC-8 all year): 2024-01-01T08:00Z to 2025-01-01T08:00Z. An hour is a curtailment hour when its sum is above zero.
  rate:  carbon_intensity_hourly, entity eia930:CISO, variable intensity_demand (kg per MWh), the same UTC hours.
  each side: the plain mean of the hours' rates, over the hours that hold a rate.

    python -I runs/c900/curt_co2_hand.py C:/Users/Shared/Documents/erw/warehouse/output
"""
import os
import sys

import pandas as pd

LO, HI = "2024-01-01T08:00:00Z", "2025-01-01T08:00:00Z"


def skip(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def chunks(path, cols):
    return pd.read_csv(path, skiprows=skip(path), usecols=cols, dtype=str, keep_default_na=False, chunksize=500_000)  # header lines by count


def main(d):
    p = os.path.join(d, "caiso_curtailment_intervals.csv")
    parts = []
    for c in chunks(p, ["entity", "variable", "ts_utc", "value", "unit", "freq"]):
        c = c[(c.entity == "caiso:ISO") & (c.ts_utc >= LO) & (c.ts_utc < HI) & c.freq.isin(["PT5M", "PT1H"])
              & (c.variable.str.startswith("curtailed_solar_") | c.variable.str.startswith("curtailed_wind_"))]
        parts.append(c)
    iv = pd.concat(parts)
    print("interval rows read:", len(iv), "by freq and unit:", iv.groupby(["freq", "unit"]).size().to_dict())
    v = iv.value.astype(float) * iv.freq.map({"PT5M": 5 / 60, "PT1H": 1.0})
    iv = iv.assign(mwh=v)[v > 0]
    hours = iv.groupby(iv.ts_utc.str[:13]).mwh.sum()
    curt = set(hours[hours > 0].index)
    print("curtailment hours (UTC clock hours with curtailed MWh above zero):", len(curt), "MWh:", round(hours.sum(), 3))

    p = os.path.join(d, "carbon_intensity_hourly.csv")
    parts = []
    for c in chunks(p, ["entity", "variable", "ts_utc", "value"]):
        parts.append(c[(c.entity == "eia930:CISO") & (c.variable == "intensity_demand") & (c.ts_utc >= LO) & (c.ts_utc < HI) & (c.value != "")])
    r = pd.concat(parts)
    dup = r.ts_utc.duplicated().sum()
    r = r.drop_duplicates("ts_utc")
    rate = pd.Series(r.value.astype(float).values, index=r.ts_utc.str[:13])
    print("hours in the period: 8784; hours with a rate:", len(rate), "; a rate repeated for an hour:", int(dup))
    inside = rate[rate.index.isin(curt)]
    outside = rate[~rate.index.isin(curt)]
    print(f"curtailment hours with a rate: {len(inside)}; without: {len(curt) - len(inside)}; other hours with a rate: {len(outside)}")
    print(f"mean rate, curtailment hours: {inside.mean():.4f} kg per MWh; other hours: {outside.mean():.4f}; apart: {inside.mean() - outside.mean():.4f}")
    print(f"mean rate, all hours with a rate: {rate.mean():.4f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join("warehouse", "output"))
