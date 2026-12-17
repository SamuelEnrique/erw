"""Reprint the figures of question q612 of chain 920 from q612.csv alone.

How much of the electricity Denmark uses does it bring in from abroad?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q612.py [q612.csv]
"""
import csv, os, sys

SPEC = [["val", "imports_mwh_2015", "imp_2015"], ["val", "supply_mwh_2015", "sup_2015"], ["val", "production_mwh_2015", "prod_2015"], ["share", "imports_share_supply_pct_2015", "imports_mwh_2015", "supply_mwh_2015"], ["val", "imports_mwh_2025", "imp_2025"], ["val", "supply_mwh_2025", "sup_2025"], ["val", "production_mwh_2025", "prod_2025"], ["share", "imports_share_supply_pct_2025", "imports_mwh_2025", "supply_mwh_2025"]]
EXPECTED = {"imports_mwh_2015": 15645000.0, "supply_mwh_2015": 44473000.0, "production_mwh_2015": 28828000.0, "imports_share_supply_pct_2015": 35.178647718840644, "imports_mwh_2025": 26249000.0, "supply_mwh_2025": 59287000.0, "production_mwh_2025": 33038000.0, "imports_share_supply_pct_2025": 44.27446151770202}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q612.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
