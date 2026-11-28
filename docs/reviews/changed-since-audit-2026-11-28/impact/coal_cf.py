"""Session 11412: the US coal fleet's capacity factor in 2025, against the 0.85 /impact takes for coal (JEDI's default).

Reads, read only: eia_state_generation_monthly (EIA-923 net generation, entity eia:generation:US:COW, coal of every
kind, MWh, 2025's twelve months), eia860m_operating_generators (vintage 2026-09) and eia860m_retired_generators (the
generators EIA lists as retired in the inventory year and the year before), each by path from the main copy's
warehouse/output. A coal generator is one whose technology is "Conventional Steam Coal" or whose energy source is one
of BIT, SUB, LIG, RC, WC, ANT. The 2025 fleet lies between the operating nameplate of September 2026 (high CF) and that
plus every coal generator retired from 1 January 2025 (low CF).
Usage: python coal_cf.py <warehouse/output folder>. Writes coal_cf.out beside itself."""
import csv
import os
import sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
COAL = {"BIT", "SUB", "LIG", "RC", "WC", "ANT"}


def rows(name):
    with open(os.path.join(OUT, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


gen = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_state_generation_monthly.csv")
       if r["entity"] == "eia:generation:US:COW" and r["variable"] == "net_generation" and r["ts_utc"].startswith("2025-")}
assert len(gen) == 12, sorted(gen)
g = sum(gen.values())


def is_coal(r):
    return r.get("technology") == "Conventional Steam Coal" or r.get("energy_source") in COAL


op = [r for r in rows("eia860m_operating_generators.csv") if is_coal(r)]
cap_op = sum(float(r["capacity_mw"] or 0) for r in op)
ret = rows("eia860m_retired_generators.csv")
date_col = next((c for c in ("retirement_date", "status_date") if c in ret[0]), None)
ret_c = [r for r in ret if is_coal(r) and (r.get(date_col) or "") >= "2025-01"]
cap_ret = sum(float(r["capacity_mw"] or 0) for r in ret_c)
hi = g / (cap_op * 8760)
lo = g / ((cap_op + cap_ret) * 8760)
lines = [
    "US coal net generation 2025 (EIA-923, COW): %s MWh" % "{:,.0f}".format(g),
    "coal nameplate operating September 2026: %s MW (%d generators)" % ("{:,.1f}".format(cap_op), len(op)),
    "coal nameplate retired from 2025-01 (%s): %s MW (%d generators)" % (date_col, "{:,.1f}".format(cap_ret), len(ret_c)),
    "fleet capacity factor 2025: %.3f to %.3f (against /impact's 0.85)" % (lo, hi),
    "Iowa's generation tax on a 650 MW plant (USD 0.60 a MWh): at 0.85 USD %s a year; at %.3f USD %s; at %.3f USD %s"
    % ("{:,.0f}".format(650 * 8760 * 0.85 * 0.6), hi, "{:,.0f}".format(650 * 8760 * hi * 0.6), lo, "{:,.0f}".format(650 * 8760 * lo * 0.6)),
]
with open(os.path.join(HERE, "coal_cf.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
