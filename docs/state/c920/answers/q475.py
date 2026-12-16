"""Reprint the figures of question q475 of chain 920 from q475.csv alone.

Which part of the economy puts out the most greenhouse gas now, transport or power, against 2005?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q475.py [q475.csv]
"""
import csv, os, sys

SPEC = [["val", "agriculture_2005", "agriculture_2005"], ["val", "agriculture_2022", "agriculture_2022"], ["val", "commercial_2005", "commercial_2005"], ["val", "commercial_2022", "commercial_2022"], ["val", "electric_power_industry_2005", "electric_power_industry_2005"], ["val", "electric_power_industry_2022", "electric_power_industry_2022"], ["val", "industry_2005", "industry_2005"], ["val", "industry_2022", "industry_2022"], ["val", "residential_2005", "residential_2005"], ["val", "residential_2022", "residential_2022"], ["val", "transportation_2005", "transportation_2005"], ["val", "transportation_2022", "transportation_2022"], ["val", "u_s_territories_2005", "u_s_territories_2005"], ["val", "u_s_territories_2022", "u_s_territories_2022"], ["argmax", "largest_2022", "all_2022"], ["argmax", "largest_2005", "all_2005"], ["pct", "power_change", "electric_power_industry_2022", "electric_power_industry_2005"], ["pct", "transport_change", "transportation_2022", "transportation_2005"]]
EXPECTED = {"agriculture_2005": 634300000.0, "agriculture_2022": 634000000.0, "commercial_2005": 418900000.0, "commercial_2022": 463700000.0, "electric_power_industry_2005": 2457400000.0, "electric_power_industry_2022": 1577500000.0, "industry_2005": 1587300000.0, "industry_2022": 1452500000.0, "residential_2005": 371200000.0, "residential_2022": 391300000.0, "transportation_2005": 1965900000.0, "transportation_2022": 1801500000.0, "u_s_territories_2005": 59700000.0, "u_s_territories_2022": 22700000.0, "largest_2022": "transportation", "largest_2005": "electric_power_industry", "power_change": -35.806136567103444, "transport_change": -8.362582023500686}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q475.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
