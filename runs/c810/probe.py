# Chain 810 (session 12600): shapes of the cached tables the Research queue may read. Prints names and counts only.
import sys

import pandas as pd

sys.path.insert(0, __file__.replace("\\", "/").rsplit("/", 1)[0])
from wh import table  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


def show(name, filt=None, n=40, cols=("entity", "variable", "unit")):
    df, where = table(name)
    if filt:
        for col, sub in filt.items():
            df = df[df[col].str.contains(sub, regex=True)]
    print(f"\n=== {name} {filt or ''}: {len(df)} rows; ts {df['ts_utc'].min()} to {df['ts_utc'].max()}; retrieved {df['retrieved_at'].max()[:10] if 'retrieved_at' in df else ''}")
    print("    source:", sorted(df["source"].unique())[:4] if "source" in df else "", "| url:", df["source_url"].iloc[0] if "source_url" in df and len(df) else "")
    for col in cols:
        vals = sorted(df[col].unique())
        print(f"    {col} ({len(vals)}): {vals[:n]}")
    extra = [c for c in df.columns if c.startswith("x_")]
    for c in extra:
        vals = sorted(df[c].unique())
        print(f"    {c} ({len(vals)}): {vals[:12]}")
    return df


show("census_c30_construction_monthly", {"entity": "data_center|private:office|private:power"})
show("gas_balance_weekly", {"entity": "^gas_balance:US$"})
show("eia_uranium_marketing_annual", n=40)
show("eia_seds_state_energy", {"entity": ":VA"}, n=30)
show("eia_co2_state_annual", {"entity": ":US:"}, n=40)
show("eia_state_generation_monthly", {"entity": ":US:"}, n=40)
show("eia_fuel_spot_prices")
show("eia_product_spot_prices", n=20)
show("interconnection_queue_summary", n=30)
show("nrc_reactor_status", n=8)
show("eia930_daily_total_interchange", n=80)
show("eia_world_oil_monthly", {"entity": "USA|WORL"}, n=30)
show("eia923_plant_fuel_annual", {"entity": ":NG$|:ALL$"}, n=10)
show("ercot_zone_prices_history", n=20, cols=("entity", "variable", "unit", "node", "freq"))
show("eia_retail_sales_monthly", {"entity": ":US:|:VA:"}, n=20)
show("eia861m_utility_sales_monthly", {"entity": "19876"}, n=20)
