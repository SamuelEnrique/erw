"""Chain 760, five-tools data request 89 (part 3): the US coal fleet's nameplate in each month of 2025 and its mean, from
EIA-860M's operating and retired inventories as on this machine (one vintage each). A generator counts in a month when it
began operating by that month (operating_year, operating_month) and, if retired, retired after it (retirement_date).
Coal: energy_source BIT, SUB, LIG, RC, ANT, WC or SGC (EIA's coal codes). Reads only; prints and writes one CSV.

    python runs/c760/coal_2025.py OUT_CSV
"""
import sys

import pandas as pd

OUT = r"C:\Users\Shared\Documents\erw\warehouse\output"
COAL = {"BIT", "SUB", "LIG", "RC", "ANT", "WC", "SGC"}


def read(name):
    p = f"{OUT}\\{name}.csv"
    with open(p, encoding="utf-8") as fh:
        skip = sum(1 for ln in iter(fh.readline, "") if ln.startswith("#")) if False else 0
        fh.seek(0)
        for ln in fh:
            if not ln.startswith("#"):
                break
            skip += 1
    return pd.read_csv(p, skiprows=skip, dtype=str, keep_default_na=False), skip


op, _ = read("eia860m_operating_generators")
rt, _ = read("eia860m_retired_generators")
rows = []
vint = sorted(set(op.vintage) | set(rt.vintage))
for name, x in (("operating", op), ("retired", rt)):
    x = x[x.energy_source.isin(COAL)].copy()
    x["start"] = x.operating_year.str.zfill(4) + "-" + x.operating_month.str.zfill(2)
    x["end"] = x["retirement_date"].str[:7] if "retirement_date" in x else "9999-12"
    x["mw"] = pd.to_numeric(x.nameplate_mw, errors="coerce")
    rows.append(x[["start", "end", "mw"]])
g = pd.concat(rows, ignore_index=True)
months = [f"2025-{m:02d}" for m in range(1, 13)]
fleet = [(m, g[(g.start <= m) & (g.end > m)].mw.sum()) for m in months]
mean = sum(v for _, v in fleet) / 12
out = pd.DataFrame(fleet, columns=["month", "coal_nameplate_mw"])
with open(sys.argv[1], "w", encoding="utf-8", newline="") as fh:
    fh.write(f"# Chain 760, five-tools request 89: US coal nameplate (MW) by month of 2025 from eia860m_operating_generators "
             f"and eia860m_retired_generators (EIA-860M, public; vintages {', '.join(vint)}); runs/c760/coal_2025.py. "
             f"Mean {mean:,.1f} MW.\n")
    out.to_csv(fh, index=False)
print(out.to_string(index=False))
print(f"mean 2025: {mean:,.1f} MW; vintages {vint}")
