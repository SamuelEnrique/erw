"""Chain 760, five-tools data request 99: is the output of AVRN, GRID and GWA (generation-only authorities) inside EIA's
Northwest total? October 2026, hour by hour: EIA's region series (eia930_region_fuel_hourly, NW, the fuels summed) against
the sum of the members' own net generation (eia930_ba_supply_hourly, net_generation_mw), with and without the three.
Chunked reads; reads only; prints and writes OUT.

    python runs/c760/nw_genonly_99.py OUT
"""
import sys

import pandas as pd

OUT = r"C:\Users\Shared\Documents\erw\warehouse\output"
LO, HI = "2026-10-01T00:00:00Z", "2026-11-01T00:00:00Z"
NW = ['AVA', 'AVRN', 'BHBA', 'BPAT', 'CHPD', 'DOPD', 'GCPD', 'GRID', 'GWA', 'IPCO', 'NEVP', 'NWMT', 'PACE', 'PACW', 'PGE',
      'PSCO', 'PSEI', 'SCL', 'SWPW', 'TPWR', 'WACM', 'WAUE', 'WAUW', 'WWA']
GEN_ONLY = ["AVRN", "GRID", "GWA"]


def rows(name, keep):
    p = f"{OUT}\\{name}.csv"
    with open(p, encoding="utf-8") as fh:
        skip = 0
        for ln in fh:
            if not ln.startswith("#"):
                break
            skip += 1
    parts = []
    for c in pd.read_csv(p, skiprows=skip, dtype=str, keep_default_na=False, chunksize=1_000_000,
                         usecols=["entity", "variable", "ts_utc", "value"]):
        parts.append(c[keep(c)])
    x = pd.concat(parts, ignore_index=True)
    x["v"] = pd.to_numeric(x["value"], errors="coerce")
    return x


reg = rows("eia930_region_fuel_hourly", lambda c: (c.entity == "eia930:NW") & (c.ts_utc >= LO) & (c.ts_utc < HI)
           & c.variable.str.startswith("net_generation_"))
print("region variables:", sorted(reg.variable.unique()))
fuel = reg[reg.variable != "net_generation_mw"] if (reg.variable != "net_generation_mw").any() else reg
region = fuel.groupby("ts_utc").v.sum(min_count=1)
ba = rows("eia930_ba_supply_hourly", lambda c: c.entity.isin(["eia930:" + b for b in NW]) & (c.variable == "net_generation_mw")
          & (c.ts_utc >= LO) & (c.ts_utc < HI))
ba["b"] = ba.entity.str.replace("eia930:", "", regex=False)
w = ba.pivot_table(index="ts_utc", columns="b", values="v", aggfunc="first")
held = {b: int(w[b].notna().sum()) if b in w else 0 for b in NW}
both = w.join(region.rename("region"), how="inner")
cols = [b for b in NW if b in w]
full = both[cols].dropna(axis=0, how="any")
full = full.join(both["region"]).dropna()
with_go = full[cols].sum(axis=1)
without = full[[b for b in cols if b not in GEN_ONLY]].sum(axis=1)
lines = [f"October 2026 (UTC hours), EIA-930 as on this machine: {len(full)} hours where the region and every member reporting "
         f"generation have a value; members' hours held: {held}",
         f"the three generation-only authorities' mean output: " + ", ".join(f"{b} {full[b].mean():.1f} MW" for b in GEN_ONLY if b in full),
         f"region total (fuels summed) mean {full['region'].mean():.1f} MW",
         f"members summed with the three: mean {with_go.mean():.1f} MW; region minus it: mean {(full['region'] - with_go).mean():.1f}, "
         f"mean absolute {(full['region'] - with_go).abs().mean():.1f} MW",
         f"members summed without the three: mean {without.mean():.1f} MW; region minus it: mean {(full['region'] - without).mean():.1f}, "
         f"mean absolute {(full['region'] - without).abs().mean():.1f} MW"]
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
