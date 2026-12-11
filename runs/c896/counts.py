"""Chain 896 (session 18008): the counts the audit page states that audit.py to audit4.py do not print.

From runs/c896/audit_hours.csv (written by audit.py) and runs/c896/cache/tex_fuel.csv (EIA-930 Texas generation by
fuel, eia930_region_fuel_hourly, eia930:TEX, from the Redivis draft by rq.py). No model call.
Usage: ../erw/.venv/Scripts/python.exe runs/c896/counts.py > runs/c896/counts.out 2>&1
"""
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    h = pd.read_csv(HERE / "audit_hours.csv")
    k = h[h.keep.astype(bool)].copy()
    k["lst_hour"] = (pd.to_datetime(k.hour_utc, utc=True) - pd.Timedelta(hours=6)).dt.hour
    print(f"kept hours {len(k)}; hours priced at or below USD 0 among them {int((k.price_energy_usd_mwh <= 0).sum())}")
    c, d = k.charge_mw.sum(), k.discharge_mw.sum()
    night = k.loc[k.lst_hour <= 5, "charge_mw"].sum()
    day = k.loc[k.lst_hour.between(7, 15), "charge_mw"].sum()
    eve = k.loc[k.lst_hour.between(16, 22), "discharge_mw"].sum()
    print(f"charge 00:00 to 05:59 standard time {night:.1f} MWh/MW ({night / c:.1%} of {c:.1f}); 07:00 to 15:59 {day:.1f}")
    print(f"discharge 16:00 to 22:59 {eve:.1f} of {d:.1f} MWh/MW")

    f = pd.read_csv(HERE / "cache" / "tex_fuel.csv")
    f["ts"] = pd.to_datetime(f.ts_utc, utc=True)
    w = f.pivot_table(index="ts", columns="variable", values="value", aggfunc="first")
    y23 = w[(w.index >= "2023-01-01 06:00") & (w.index < "2024-01-01 06:00")]
    yp = w[(w.index >= "2025-11-01 05:00") & (w.index < "2026-11-01 05:00")]
    for lab, x in (("2023", y23), ("page's year (Nov 2025 to Oct 2026, local)", yp)):
        hr = (x.index - pd.Timedelta(hours=6)).hour
        n = x[hr <= 5]
        print(f"{lab}: hours {len(x)}; mean MW coal {x.net_generation_coal_mw.mean():,.0f}, gas {x.net_generation_natural_gas_mw.mean():,.0f}, "
              f"wind {x.net_generation_wind_mw.mean():,.0f}, solar {x.net_generation_solar_mw.mean():,.0f}; "
              f"00:00 to 05:59 standard time: coal {n.net_generation_coal_mw.mean():,.0f}, wind {n.net_generation_wind_mw.mean():,.0f}")
    hr = (yp.index - pd.Timedelta(hours=6)).hour
    for lab, sel in (("00:00 to 05:59", hr <= 5), ("07:00 to 15:59", (hr >= 7) & (hr <= 15)), ("16:00 to 22:59", (hr >= 16) & (hr <= 22))):
        x = yp[sel]
        print(f"page's year, {lab} standard time: mean MW wind {x.net_generation_wind_mw.mean():,.0f}, solar {x.net_generation_solar_mw.mean():,.0f}, "
              f"coal {x.net_generation_coal_mw.mean():,.0f}, gas {x.net_generation_natural_gas_mw.mean():,.0f}")
    s = yp.net_generation_storage_mw.dropna()
    print(f"page's year, Texas storage (EIA-930, negative = charging): lowest {s.min():,.0f} MW at {s.idxmin()}, highest {s.max():,.0f} MW at {s.idxmax()}")


if __name__ == "__main__":
    main()
