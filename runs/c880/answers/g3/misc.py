"""Q1 arithmetic, Q31 combined electric-heat states, CT monthly check, Q14 per-year gap."""
import pandas as pd

HERE = r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g3"
p = pd.read_csv(f"{HERE}\\eia_retail_electricity_prices_res.csv")
s = pd.read_csv(f"{HERE}\\eia_retail_sales_monthly_res.csv")
price = p[p.variable == "retail_price"].pivot(index="month", columns="state", values="value")
sales = s[s.variable == "retail_sales"].pivot(index="month", columns="state", values="value")

kwh = 7 * 24 * 31 / 1000  # DOE: a 100-count LED mini set up to 7 W; on round the clock for 31 days
print("Q1 kWh", kwh)
for st in ["US", "HI", "NV"]:
    c = price.loc["2026-09", st] / 1000  # USD per kWh
    print("Q1", st, c, "USD/kWh", "month cost", round(kwh * c, 3), "6h a night", round(7 * 6 * 31 / 1000 * c, 3))

A = [f"2025-{m:02d}" for m in (10, 11, 12)] + [f"2026-{m:02d}" for m in range(1, 10)]
B = [f"2024-{m:02d}" for m in (10, 11, 12)] + [f"2025-{m:02d}" for m in range(1, 10)]
ELEC = ["FL", "AL", "SC", "LA", "NC", "TN", "MS", "WA", "AZ", "TX"]  # RECS 2020 state highlights, electricity main heating fuel over 50%
t = pd.read_csv(f"{HERE}\\q15_state_change.csv").set_index("state")
print(t.loc[ELEC].round(3).sort_values("pct"))
print("faster than US:", [x for x in ELEC if t.loc[x, "pct"] > t.loc["US", "pct"]])


def comb(w, sts):
    return (price.loc[w, sts] * sales.loc[w, sts]).sum().sum() / sales.loc[w, sts].sum().sum()


a, b = comb(A, ELEC), comb(B, ELEC)
print("Q31 combined 10 states c/kWh", round(b / 10, 3), round(a / 10, 3), "pct", round((a / b - 1) * 100, 3))
# winter months only, Dec-Feb, as the electric-heat bill season
W1 = ["2025-12", "2026-01", "2026-02"]
W0 = ["2024-12", "2025-01", "2025-02"]
print("Q31 winter Dec-Feb combined", round(comb(W0, ELEC) / 10, 3), round(comb(W1, ELEC) / 10, 3),
      "US", round(comb(W0, ["US"]) / 10, 3), round(comb(W1, ["US"]) / 10, 3))
print("CT monthly\n", price.loc["2024-07":"2026-09", "CT"].to_string())
