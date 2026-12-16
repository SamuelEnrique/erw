"""Reprint the figures of question q573 of chain 920 from q573.csv alone.

How much of the electricity Moldova uses does it make itself?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q573.py [q573.csv]
"""
import csv, os, sys

SPEC = [["sum", "production_mwh_2025", "p2025"], ["sum", "gross_inland_mwh_2025", "g2025"], ["share", "production_share_pct_2025", "production_mwh_2025", "gross_inland_mwh_2025"], ["sum", "_i2025", "i2025"], ["share", "imports_share_pct_2025", "_i2025", "gross_inland_mwh_2025"], ["sum", "_o2025", "o2025"], ["share", "other_sources_share_pct_2025", "_o2025", "gross_inland_mwh_2025"], ["sum", "production_mwh_2015", "p2015"], ["sum", "gross_inland_mwh_2015", "g2015"], ["share", "production_share_pct_2015", "production_mwh_2015", "gross_inland_mwh_2015"], ["sum", "_i2015", "i2015"], ["share", "imports_share_pct_2015", "_i2015", "gross_inland_mwh_2015"], ["sum", "_o2015", "o2015"], ["share", "other_sources_share_pct_2015", "_o2015", "gross_inland_mwh_2015"]]
EXPECTED = {"production_mwh_2025": 1163420.7, "gross_inland_mwh_2025": 4111963.1, "production_share_pct_2025": 28.293558860000466, "_i2025": 3296776.3, "imports_share_pct_2025": 80.17524038579043, "_o2025": 0.0, "other_sources_share_pct_2025": 0.0, "production_mwh_2015": 934443.9, "gross_inland_mwh_2015": 4256124.9, "production_share_pct_2015": 21.955274385862126, "_i2015": 17686.9, "imports_share_pct_2015": 0.4155634624350427, "_o2015": 3304108.5, "other_sources_share_pct_2015": 77.63185004274662}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q573.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
