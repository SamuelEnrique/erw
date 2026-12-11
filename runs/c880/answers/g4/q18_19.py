import pandas as pd
P = r"C:\Users\Shared\Documents\erw\warehouse\output\eia860m_operating_generators.csv"
def nhash(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n
df = pd.read_csv(P, skiprows=nhash(P), low_memory=False)
print("rows", len(df), "vintage", df.vintage.unique())
print(df.technology.value_counts().head(30))
print(df.energy_source.value_counts().head(30))
df = df[df.operating_year.isin([2025, 2026]) & (df.operating_month <= 10)]
bat = df[df.energy_source == "MWH"]
sol = df[df.energy_source == "SUN"]
for name, d in [("battery", bat), ("solar", sol)]:
    g = d.groupby("operating_year").agg(mw=("capacity_mw", "sum"), units=("capacity_mw", "size"))
    print(name, "Jan-Oct by year (nameplate MW)\n", g)
    print(name, "by month\n", d.pivot_table(index="operating_month", columns="operating_year", values="capacity_mw", aggfunc="sum"))
print("battery MWh", bat.groupby("operating_year").energy_capacity_mwh.sum())
print("states battery 2026", bat[bat.operating_year == 2026].groupby("state").capacity_mw.sum().sort_values().tail(5))
print("states solar 2026", sol[sol.operating_year == 2026].groupby("state").capacity_mw.sum().sort_values().tail(5))
print("max op date", df.operating_year.max(), df[df.operating_year == 2026].operating_month.max())
