"""Reprint the figures of question q273 of chain 920 from q273.csv alone.

How much of a gallon of the country's gasoline is ethanol, made from corn?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q273.py [q273.csv]
"""
import csv, os, sys

SPEC = [["sum", "gas_2017", "g2017"], ["sum", "eth_2017", "e2017"], ["share", "eth_share_2017", "eth_2017", "gas_2017"], ["sum", "gas_2018", "g2018"], ["sum", "eth_2018", "e2018"], ["share", "eth_share_2018", "eth_2018", "gas_2018"], ["sum", "gas_2019", "g2019"], ["sum", "eth_2019", "e2019"], ["share", "eth_share_2019", "eth_2019", "gas_2019"], ["sum", "gas_2020", "g2020"], ["sum", "eth_2020", "e2020"], ["share", "eth_share_2020", "eth_2020", "gas_2020"], ["sum", "gas_2021", "g2021"], ["sum", "eth_2021", "e2021"], ["share", "eth_share_2021", "eth_2021", "gas_2021"], ["sum", "gas_2022", "g2022"], ["sum", "eth_2022", "e2022"], ["share", "eth_share_2022", "eth_2022", "gas_2022"], ["sum", "gas_2023", "g2023"], ["sum", "eth_2023", "e2023"], ["share", "eth_share_2023", "eth_2023", "gas_2023"], ["sum", "gas_2024", "g2024"], ["sum", "eth_2024", "e2024"], ["share", "eth_share_2024", "eth_2024", "gas_2024"], ["sum", "gas_2025", "g2025"], ["sum", "eth_2025", "e2025"], ["share", "eth_share_2025", "eth_2025", "gas_2025"], ["sum", "gas_2026", "g2026"], ["sum", "eth_2026", "e2026"], ["share", "eth_share_2026", "eth_2026", "gas_2026"]]
EXPECTED = {"gas_2017": 3404185.0, "eth_2017": 0.0, "eth_share_2017": 0.0, "gas_2018": 3405079.0, "eth_2018": 0.0, "eth_share_2018": 0.0, "gas_2019": 3397909.0, "eth_2019": 0.0, "eth_share_2019": 0.0, "gas_2020": 2946016.0, "eth_2020": 0.0, "eth_share_2020": 0.0, "gas_2021": 3217730.0, "eth_2021": 0.0, "eth_share_2021": 0.0, "gas_2022": 3215611.0, "eth_2022": 0.0, "eth_share_2022": 0.0, "gas_2023": 3264917.0, "eth_2023": 0.0, "eth_share_2023": 0.0, "gas_2024": 3281750.0, "eth_2024": 0.0, "eth_share_2024": 0.0, "gas_2025": 3261180.0, "eth_2025": 0.0, "eth_share_2025": 0.0, "gas_2026": 1858505.0, "eth_2026": 0.0, "eth_share_2026": 0.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q273.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
