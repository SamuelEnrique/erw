"""Q35 route 2: median months from request to operation by operation year, recomputed from the project rows."""
import pandas as pd

P = r"C:\Users\Shared\Documents\erw\warehouse\output\interconnection_durations.csv"
skip = 0
with open(P, encoding="utf-8") as f:
    for line in f:
        if line.startswith("#"):
            skip += 1
        else:
            break
d = pd.read_csv(P, skiprows=skip, usecols=["entity_id", "months_to_operation", "operation_year", "fuel", "grid"])
print("projects:", len(d), "operation years", d.operation_year.min(), "to", d.operation_year.max())
g = d.groupby("operation_year")["months_to_operation"].agg(["count", "median"])
print(g.loc[[2005, 2006, 2015, 2024, 2025]].to_string())
for a, b in ((2001, 2005), (2021, 2025)):
    s = d[(d.operation_year >= a) & (d.operation_year <= b)]
    print(f"{a}-{b}: projects {len(s)}, median months {s.months_to_operation.median()}, years {s.months_to_operation.median()/12:.2f}")
for y in (2005, 2025):
    s = d[d.operation_year == y]
    print(y, "by fuel:", s.fuel.value_counts().head(6).to_dict())
