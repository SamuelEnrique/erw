"""Reprint the figures of question q550 of chain 920 from q550.csv alone.

How fast is Malaysia's electricity use growing, with the data centres built there?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q550.py [q550.csv]
"""
import csv, os, sys

SPEC = [["sum", "consumption_local_2025", "consumption_local_2025"], ["sum", "consumption_local_2022", "consumption_local_2022"], ["sum", "consumption_local_2019", "consumption_local_2019"], ["pct", "consumption_local_change_25_19_pct", "consumption_local_2025", "consumption_local_2019"], ["pct", "consumption_local_change_25_22_pct", "consumption_local_2025", "consumption_local_2022"], ["sum", "consumption_local_commercial_2025", "consumption_local_commercial_2025"], ["sum", "consumption_local_commercial_2022", "consumption_local_commercial_2022"], ["sum", "consumption_local_commercial_2019", "consumption_local_commercial_2019"], ["pct", "consumption_local_commercial_change_25_19_pct", "consumption_local_commercial_2025", "consumption_local_commercial_2019"], ["pct", "consumption_local_commercial_change_25_22_pct", "consumption_local_commercial_2025", "consumption_local_commercial_2022"], ["sum", "consumption_local_domestic_2025", "consumption_local_domestic_2025"], ["sum", "consumption_local_domestic_2022", "consumption_local_domestic_2022"], ["sum", "consumption_local_domestic_2019", "consumption_local_domestic_2019"], ["pct", "consumption_local_domestic_change_25_19_pct", "consumption_local_domestic_2025", "consumption_local_domestic_2019"], ["pct", "consumption_local_domestic_change_25_22_pct", "consumption_local_domestic_2025", "consumption_local_domestic_2022"]]
EXPECTED = {"consumption_local_2025": 179379487.24955404, "consumption_local_2022": 156039429.7221224, "consumption_local_2019": 149754414.37407115, "consumption_local_change_25_19_pct": 19.782437131691143, "consumption_local_change_25_22_pct": 14.95779468625078, "consumption_local_commercial_2025": 134970462.50068304, "consumption_local_commercial_2022": 117794463.63180387, "consumption_local_commercial_2019": 116368755.71587114, "consumption_local_commercial_change_25_19_pct": 15.985138511088227, "consumption_local_commercial_change_25_22_pct": 14.581329494879359, "consumption_local_domestic_2025": 44409024.748871, "consumption_local_domestic_2022": 38244966.090318546, "consumption_local_domestic_2019": 33385658.658200003, "consumption_local_domestic_change_25_19_pct": 33.01826752476995, "consumption_local_domestic_change_25_22_pct": 16.117307161406647}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q550.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
