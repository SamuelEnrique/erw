"""Reprint the figures of question q508 of chain 920 from q508.csv alone.

Does Britain now buy more electricity from its neighbours than it sells them?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q508.py [q508.csv]
"""
import csv, os, sys

SPEC = [["val", "imports_mwh_2025", "imports_2025"], ["val", "exports_mwh_2025", "exports_2025"], ["val", "net_imports_mwh_2025", "net_imports_2025"], ["val", "imports_mwh_2015", "imports_2015"], ["val", "exports_mwh_2015", "exports_2015"], ["val", "net_imports_mwh_2015", "net_imports_2015"], ["val", "net_imports_mwh_2025_belgium", "link_belgium"], ["val", "net_imports_mwh_2025_denmark", "link_denmark"], ["val", "net_imports_mwh_2025_france", "link_france"], ["val", "net_imports_mwh_2025_ireland_northern_ireland", "link_ireland_northern_ireland"], ["val", "net_imports_mwh_2025_ireland_wales", "link_ireland_wales"], ["val", "net_imports_mwh_2025_netherlands", "link_netherlands"], ["val", "net_imports_mwh_2025_norway", "link_norway"], ["ratio", "imports_over_exports_2025", "imports_mwh_2025", "exports_mwh_2025"]]
EXPECTED = {"imports_mwh_2025": 43929487.9, "exports_mwh_2025": 14199730.8, "net_imports_mwh_2025": 29729757.1, "imports_mwh_2015": 22960871.44, "exports_mwh_2015": 1855312.622, "net_imports_mwh_2015": 21105558.818, "net_imports_mwh_2025_belgium": 1990198.5, "net_imports_mwh_2025_denmark": 2542211.5, "net_imports_mwh_2025_france": 21936444.5, "net_imports_mwh_2025_ireland_northern_ireland": -1640883.4, "net_imports_mwh_2025_ireland_wales": -4499424.0, "net_imports_mwh_2025_netherlands": 440946.5, "net_imports_mwh_2025_norway": 8960263.5, "imports_over_exports_2025": 3.0936845577382353}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q508.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
