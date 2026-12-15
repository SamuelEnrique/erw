"""Reprint the figures of question q172 of chain 920 from q172.csv alone.

What share of the country's power plant capacity is more than 50 years old?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q172.py [q172.csv]
"""
import csv, os, sys

SPEC = [["sum", "all", "all"], ["sum", "old", "old"], ["share", "old_share", "old", "all"], ["val", "old_Natural Gas Fired Combined Cycle", "old_Natural Gas Fired Combined Cycle"], ["val", "all_Natural Gas Fired Combined Cycle", "all_Natural Gas Fired Combined Cycle"], ["share", "sh_Natural Gas Fired Combined Cycle", "old_Natural Gas Fired Combined Cycle", "all_Natural Gas Fired Combined Cycle"], ["val", "old_Conventional Steam Coal", "old_Conventional Steam Coal"], ["val", "all_Conventional Steam Coal", "all_Conventional Steam Coal"], ["share", "sh_Conventional Steam Coal", "old_Conventional Steam Coal", "all_Conventional Steam Coal"], ["val", "old_Natural Gas Fired Combustion Turbine", "old_Natural Gas Fired Combustion Turbine"], ["val", "all_Natural Gas Fired Combustion Turbine", "all_Natural Gas Fired Combustion Turbine"], ["share", "sh_Natural Gas Fired Combustion Turbine", "old_Natural Gas Fired Combustion Turbine", "all_Natural Gas Fired Combustion Turbine"], ["val", "old_Nuclear", "old_Nuclear"], ["val", "all_Nuclear", "all_Nuclear"], ["share", "sh_Nuclear", "old_Nuclear", "all_Nuclear"], ["val", "old_Natural Gas Steam Turbine", "old_Natural Gas Steam Turbine"], ["val", "all_Natural Gas Steam Turbine", "all_Natural Gas Steam Turbine"], ["share", "sh_Natural Gas Steam Turbine", "old_Natural Gas Steam Turbine", "all_Natural Gas Steam Turbine"], ["val", "old_Conventional Hydroelectric", "old_Conventional Hydroelectric"], ["val", "all_Conventional Hydroelectric", "all_Conventional Hydroelectric"], ["share", "sh_Conventional Hydroelectric", "old_Conventional Hydroelectric", "all_Conventional Hydroelectric"], ["val", "old_Petroleum Liquids", "old_Petroleum Liquids"], ["val", "all_Petroleum Liquids", "all_Petroleum Liquids"], ["share", "sh_Petroleum Liquids", "old_Petroleum Liquids", "all_Petroleum Liquids"], ["val", "old_Hydroelectric Pumped Storage", "old_Hydroelectric Pumped Storage"], ["val", "all_Hydroelectric Pumped Storage", "all_Hydroelectric Pumped Storage"], ["share", "sh_Hydroelectric Pumped Storage", "old_Hydroelectric Pumped Storage", "all_Hydroelectric Pumped Storage"], ["val", "old_Wood/Wood Waste Biomass", "old_Wood/Wood Waste Biomass"], ["val", "all_Wood/Wood Waste Biomass", "all_Wood/Wood Waste Biomass"], ["share", "sh_Wood/Wood Waste Biomass", "old_Wood/Wood Waste Biomass", "all_Wood/Wood Waste Biomass"], ["val", "old_Natural Gas Internal Combustion Engine", "old_Natural Gas Internal Combustion Engine"], ["val", "all_Natural Gas Internal Combustion Engine", "all_Natural Gas Internal Combustion Engine"], ["share", "sh_Natural Gas Internal Combustion Engine", "old_Natural Gas Internal Combustion Engine", "all_Natural Gas Internal Combustion Engine"], ["val", "old_Geothermal", "old_Geothermal"], ["val", "all_Geothermal", "all_Geothermal"], ["share", "sh_Geothermal", "old_Geothermal", "all_Geothermal"], ["val", "old_Municipal Solid Waste", "old_Municipal Solid Waste"], ["val", "all_Municipal Solid Waste", "all_Municipal Solid Waste"], ["share", "sh_Municipal Solid Waste", "old_Municipal Solid Waste", "all_Municipal Solid Waste"], ["val", "old_Other Gases", "old_Other Gases"], ["val", "all_Other Gases", "all_Other Gases"], ["share", "sh_Other Gases", "old_Other Gases", "all_Other Gases"], ["val", "old_Petroleum Coke", "old_Petroleum Coke"], ["val", "all_Petroleum Coke", "all_Petroleum Coke"], ["share", "sh_Petroleum Coke", "old_Petroleum Coke", "all_Petroleum Coke"], ["val", "old_Landfill Gas", "old_Landfill Gas"], ["val", "all_Landfill Gas", "all_Landfill Gas"], ["share", "sh_Landfill Gas", "old_Landfill Gas", "all_Landfill Gas"], ["val", "old_All Other", "old_All Other"], ["val", "all_All Other", "all_All Other"], ["share", "sh_All Other", "old_All Other", "all_All Other"]]
EXPECTED = {"all": 1401482.3, "old": 276887.5, "old_share": 19.75676039576097, "old_Natural Gas Fired Combined Cycle": 8399.400000000001, "all_Natural Gas Fired Combined Cycle": 327242.4, "sh_Natural Gas Fired Combined Cycle": 2.566721182829609, "old_Conventional Steam Coal": 70609.7, "all_Conventional Steam Coal": 179326.9, "sh_Conventional Steam Coal": 39.374851179605514, "old_Natural Gas Fired Combustion Turbine": 9451.5, "all_Natural Gas Fired Combustion Turbine": 156674.40000000002, "sh_Natural Gas Fired Combustion Turbine": 6.032574562276925, "old_Nuclear": 30269.000000000004, "all_Nuclear": 101905.8, "sh_Nuclear": 29.70292171790026, "old_Natural Gas Steam Turbine": 65542.5, "all_Natural Gas Steam Turbine": 80555.6, "sh_Natural Gas Steam Turbine": 81.36305855831252, "old_Conventional Hydroelectric": 59659.2, "all_Conventional Hydroelectric": 75308.20000000001, "sh_Conventional Hydroelectric": 79.22005837345732, "old_Petroleum Liquids": 18087.699999999997, "all_Petroleum Liquids": 30715.1, "sh_Petroleum Liquids": 58.88862481320262, "old_Hydroelectric Pumped Storage": 10899.199999999999, "all_Hydroelectric Pumped Storage": 21931.2, "sh_Hydroelectric Pumped Storage": 49.69723498942146, "old_Wood/Wood Waste Biomass": 1791.7, "all_Wood/Wood Waste Biomass": 7447.4, "sh_Wood/Wood Waste Biomass": 24.058060531192098, "old_Natural Gas Internal Combustion Engine": 561.4, "all_Natural Gas Internal Combustion Engine": 7378.700000000001, "sh_Natural Gas Internal Combustion Engine": 7.6083863011099515, "old_Geothermal": 356.4, "all_Geothermal": 3864.8, "sh_Geothermal": 9.221693231215069, "old_Municipal Solid Waste": 78.4, "all_Municipal Solid Waste": 2248.0, "sh_Municipal Solid Waste": 3.4875444839857654, "old_Other Gases": 579.5, "all_Other Gases": 1686.6999999999998, "sh_Other Gases": 34.35702851722298, "old_Petroleum Coke": 420.2, "all_Petroleum Coke": 1468.1999999999998, "sh_Petroleum Coke": 28.620079008309496, "old_Landfill Gas": 10.5, "all_Landfill Gas": 1445.7000000000003, "sh_Landfill Gas": 0.7262917617763021, "old_All Other": 171.2, "all_All Other": 1429.7000000000003, "sh_All Other": 11.974540113310482}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q172.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
