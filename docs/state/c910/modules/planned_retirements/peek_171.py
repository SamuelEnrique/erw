"""Chain 910 (session 23171): EIA-860M operating generators, the planned retirement dates held, coal in 2026 by state."""
import sys

import pandas as pd

d = pd.read_csv(sys.argv[1], comment="#", dtype=str)
print("rows", len(d), "vintage", d["vintage"].unique()[:3], "planned date held", d["planned_retirement_date"].notna().sum())
print(d["planned_retirement_date"].dropna().head(5).tolist())
print(d["technology"].value_counts().head(25).to_string())
print(d["energy_source"].value_counts().head(15).to_string())
c = d[d["technology"].fillna("").str.contains("Coal", case=False) & d["planned_retirement_date"].fillna("").str[:4].eq("2026")]
c = c.assign(mw=pd.to_numeric(c["nameplate_mw"]))
print("coal planned 2026", len(c), round(c["mw"].sum(), 1))
print(c.groupby("state")["mw"].agg(["count", "sum"]).sort_values("sum", ascending=False).to_string())
print(c["technology"].value_counts().to_string())
print(c["eia_status"].value_counts().to_string())
print("vintage missing", d["vintage"].isna().sum(), d.loc[d["vintage"].isna(), ["entity_id", "technology", "retrieved_at"]].head(3).values.tolist())
print(c[["entity_id", "name", "state", "nameplate_mw", "net_summer_mw", "planned_retirement_date", "vintage"]].to_string())
print("all techs planned 2026", d["planned_retirement_date"].fillna("").str[:4].eq("2026").sum())
