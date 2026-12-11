"""Extract residential (RES) rows of EIA retail price and sales tables into small CSVs in this folder."""
import pandas as pd

OUT = r"C:\Users\Shared\Documents\erw\warehouse\output"
HERE = r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g3"


def hashlines(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n


for name in ["eia_retail_electricity_prices", "eia_retail_sales_monthly"]:
    p = f"{OUT}\\{name}.csv"
    df = pd.read_csv(p, skiprows=hashlines(p), usecols=["entity", "variable", "ts_utc", "value"])
    df = df[df["entity"].str.endswith(":RES")]
    df["state"] = df["entity"].str.split(":").str[2]
    df["month"] = df["ts_utc"].str[:7]
    df[["state", "variable", "month", "value"]].to_csv(f"{HERE}\\{name}_res.csv", index=False)
    print(name, len(df), df["month"].min(), df["month"].max(), df["state"].nunique())
