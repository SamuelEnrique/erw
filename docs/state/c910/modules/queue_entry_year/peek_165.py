"""Chain 910 (session 23165): Berkeley Lab's queue file, ERCOT rows by queue year and status, and the dates held."""
import sys

import pandas as pd

d = pd.read_csv(sys.argv[1], comment="#", dtype=str)
e = d[d["region"] == "ERCOT"]
print("ERCOT rows", len(e))
print(e["status"].value_counts(dropna=False).to_string())
print(e["q_status"].value_counts(dropna=False).to_string())
print("q_year missing", e["q_year"].isna().sum())
for y in ("2021.0", "2023.0"):
    g = e[e["q_year"] == y]
    print(y, len(g), g["status"].value_counts().to_dict())
w = e[e["status"] == "withdrawn"]
print("withdrawn with wd_date", w["wd_date"].notna().sum(), "of", len(w), "max wd_date", w["wd_date"].dropna().astype(str).max())
print("q_date vs q_year mismatch", (e["q_date"].str[:4] + ".0" != e["q_year"]).sum(), "of", e["q_date"].notna().sum())
print(e["type_clean"].value_counts().head(12).to_string())
print(d["vintage"].value_counts().to_string())
x = e[e["q_year"].isna() & e["q_date"].notna()]
print("q_date held but no q_year", len(x), x["q_date"].head(5).tolist(), x["q_status"].value_counts().to_dict())
y = e[e["q_year"].notna() & e["q_date"].notna() & (e["q_date"].str[:4] + ".0" != e["q_year"])]
print("q_year differs from q_date's year", len(y), y[["q_date", "q_year"]].head(5).values.tolist())
