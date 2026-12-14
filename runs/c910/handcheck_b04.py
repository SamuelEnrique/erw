"""Chain 910 (session 23016): the thirty's b04 by another route: the csv module over EIA's two retail tables, none of the
answer's code and no pandas. For each state: the last twelve months that hold the industrial price and sales, the sales
summed, and the price as the months' revenue (price times sales) over their sales.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_b04.py
"""
import csv

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"


def series(table, entity):
    out = {}
    with open(f"{IN}\\{table}.csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] == entity:
                out[r["ts_utc"][:7]] = float(r["value"])
    return out


for name, code in (("Texas", "TX"), ("Arizona", "AZ"), ("Ohio", "OH")):
    price = series("eia_retail_electricity_prices", f"eia:retail_price:{code}:IND")
    sales = series("eia_retail_sales_monthly", f"eia:retail_sales:{code}:IND")
    cust = series("eia_retail_sales_monthly", f"eia:customers:{code}:IND")
    months = sorted(set(price) & set(sales) & set(cust))[-12:]
    mwh = sum(sales[m] for m in months)
    usd = sum(price[m] * sales[m] for m in months)
    print(f"{name}: {months[0]} to {months[-1]} ({len(months)} months); sold {mwh:,.0f} MWh; price USD {usd / mwh:.4f} per MWh = {usd / mwh / 10:.4f} cents per kWh; "
          f"customers, monthly mean {sum(cust[m] for m in months) / len(months):,.1f}")
