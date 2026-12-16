"""Reprint the figures of question q379 of chain 920 from q379.csv alone.

Did Britain burn any coal to make electricity in 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q379.py [q379.csv]
"""
import csv, os, sys

SPEC = [["val", "coal_2012", "coal2012"], ["sum", "all_2012", "tot2012"], ["share", "coal_share_2012", "coal_2012", "all_2012"], ["val", "coal_2024", "coal2024"], ["sum", "all_2024", "tot2024"], ["share", "coal_share_2024", "coal_2024", "all_2024"], ["val", "coal_2025", "coal2025"], ["sum", "all_2025", "tot2025"], ["share", "coal_share_2025", "coal_2025", "all_2025"], ["max", "coal_max", "coal_all"], ["argmax", "coal_max_year", "coal_all"], ["val", "gas_2025", "gas2025"], ["val", "gas_2012", "gas2012"]]
EXPECTED = {"coal_2012": 399257900.0, "all_2012": 1796464003.0, "coal_share_2012": 22.22465350450999, "coal_2024": 4889252.0, "all_2024": 1079162819.0, "coal_share_2024": 0.4530597157276598, "coal_2025": 0.0, "all_2025": 1090141539.0, "coal_share_2025": 0.0, "coal_max": 417982200.0, "coal_max_year": "2006", "gas_2025": 192195054.0, "gas_2012": 216550600.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q379.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
