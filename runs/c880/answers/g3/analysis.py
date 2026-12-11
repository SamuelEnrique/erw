"""Route 1 (pandas) for Q1, Q13, Q14, Q15, Q27, Q31, Q34 from the RES extracts.
Prices are USD/MWh in the table; cents/kWh = USD/MWh / 10. Dollars of the day, not adjusted for inflation."""
import pandas as pd

HERE = r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g3"
p = pd.read_csv(f"{HERE}\\eia_retail_electricity_prices_res.csv")
s = pd.read_csv(f"{HERE}\\eia_retail_sales_monthly_res.csv")
price = p[p.variable == "retail_price"].pivot(index="month", columns="state", values="value")
sales = s[s.variable == "retail_sales"].pivot(index="month", columns="state", values="value")
cust = s[s.variable == "customers"].pivot(index="month", columns="state", values="value")
STATES = sorted([c for c in price.columns if len(c) == 2 and c != "US"])
print("states+DC:", len(STATES), STATES)
print("non-state entities:", [c for c in price.columns if len(c) != 2])
print("newest month price", price.index.max(), "sales", sales.index.max(), "cust", cust.index.max())


def wavg(months, st):
    pr = price.loc[months, st]
    sa = sales.loc[months, st]
    if not (pr.notna().all() and sa.notna().all()):
        print("  MISSING month(s) for", st, [m for m in months if pd.isna(pr.get(m)) or pd.isna(sa.get(m))])
        return float("nan")
    return (pr * sa).sum() / sa.sum()


def span(y, m1=1, m2=9):
    return [f"{y}-{m:02d}" for m in range(m1, m2 + 1)]


# Q1: newest month US, dearest and cheapest state
nm = price.index.max()
row = price.loc[nm, STATES]
print("\nQ1 month", nm, "US RES", price.loc[nm, "US"], "USD/MWh")
print("dearest", row.idxmax(), row.max(), "cheapest", row.idxmin(), row.min())
print("top5", row.sort_values(ascending=False).head(5).to_dict())
print("bottom5", row.sort_values().head(5).to_dict())

# Q13: Jan-Sep sales-weighted US RES price every year
print("\nQ13 Jan-Sep US RES sales-weighted price, and simple mean of months")
yrs = list(range(2001, 2027))
q13 = {}
for y in yrs:
    q13[y] = wavg(span(y), "US")
    print(y, round(q13[y], 2), round(price.loc[span(y), "US"].mean(), 2))
streak = 0
for y in range(2026, 2001, -1):
    if q13[y] > q13[y - 1]:
        streak += 1
    else:
        break
print("consecutive rises ending 2026:", streak, "(years", 2026 - streak + 1, "to 2026 each above the year before)")
print("falls:", [y for y in range(2002, 2027) if q13[y] <= q13[y - 1]])
# full calendar years as a check of the span choice
print("full-year US RES weighted:", {y: round(wavg(span(y, 1, 12), 'US'), 2) for y in range(2019, 2026)})

# Q14: average monthly bill, newest 12 vs 12 before
A = [f"{y}-{m:02d}" for y, m in [(2025, m) for m in range(10, 13)] + [(2026, m) for m in range(1, 10)]]
B = [f"{y}-{m:02d}" for y, m in [(2024, m) for m in range(10, 13)] + [(2025, m) for m in range(1, 10)]]
print("\nQ14 windows", A[0], A[-1], "vs", B[0], B[-1])
for lab, w in [("new", A), ("before", B)]:
    rev = (price.loc[w, "US"] * sales.loc[w, "US"]).sum()
    bill_sum_monthly = ((price.loc[w, "US"] * sales.loc[w, "US"]) / cust.loc[w, "US"]).mean()
    kwh = (sales.loc[w, "US"] * 1000 / cust.loc[w, "US"]).mean()
    print(lab, "revenue USD", round(rev), "mean customers", round(cust.loc[w, "US"].mean()),
          "bill/mo (mean of monthly rev/cust)", round(bill_sum_monthly, 2),
          "bill/mo (rev/mean cust/12)", round(rev / cust.loc[w, "US"].mean() / 12, 2),
          "kWh/mo", round(kwh, 1), "price c/kWh", round(wavg(w, "US") / 10, 3))

# Q15 and Q34 and Q31: state 12-month weighted price change
rows = []
for st in STATES + ["US"]:
    a, b = wavg(A, st), wavg(B, st)
    rows.append((st, b / 10, a / 10, (a / b - 1) * 100))
t = pd.DataFrame(rows, columns=["state", "before_c", "new_c", "pct"]).set_index("state")
t.to_csv(f"{HERE}\\q15_state_change.csv")
ts = t.drop("US").sort_values("pct", ascending=False)
print("\nQ15 top 8\n", ts.head(8).round(3))
print("bottom 8\n", ts.tail(8).round(3))
print("fell:", list(ts[ts.pct < 0].index))
print("US", t.loc["US"].round(3).to_dict())
for st in ["VA", "OH", "US"]:
    print("Q34", st, t.loc[st].round(3).to_dict())
for st in ["WA", "TN", "SC", "NC", "FL", "AL", "MS", "LA", "AR", "OK", "TX", "GA", "KY", "ID", "OR"]:
    print("Q31", st, t.loc[st].round(3).to_dict())

# Q27: Jan-Sep 2021 vs Jan-Sep 2026, and full-year 2021, 2025
print("\nQ27 Jan-Sep 2021", round(q13[2021] / 10, 3), "Jan-Sep 2026", round(q13[2026] / 10, 3),
      "full 2021", round(wavg(span(2021, 1, 12), "US") / 10, 3), "full 2025", round(wavg(span(2025, 1, 12), "US") / 10, 3))
# Q28 household side 2025 vs 2026 Jan-Sep, US and TX and MA
for st in ["US", "TX", "MA", "CA"]:
    print("Q28 household", st, round(wavg(span(2025), st) / 10, 3), round(wavg(span(2026), st) / 10, 3))
