"""Reprint the figures of question q593 of chain 920 from q593.csv alone.

How much of the electricity Botswana uses does it make itself?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q593.py [q593.csv]
"""
import csv, os, sys

SPEC = [["sum", "generation_mwh_2025", "gen_2025"], ["sum", "imports_mwh_2025", "imp_2025"], ["sum", "supply_mwh_2025", "both_2025"], ["share", "own_share_pct_2025", "generation_mwh_2025", "supply_mwh_2025"], ["sum", "generation_mwh_2016", "gen_2016"], ["sum", "imports_mwh_2016", "imp_2016"], ["sum", "supply_mwh_2016", "both_2016"], ["share", "own_share_pct_2016", "generation_mwh_2016", "supply_mwh_2016"], ["sum", "generation_mwh_2026h", "gen_2026h"], ["sum", "imports_mwh_2026h", "imp_2026h"], ["sum", "supply_mwh_2026h", "both_2026h"], ["share", "own_share_pct_2026h", "generation_mwh_2026h", "supply_mwh_2026h"], ["sum", "generation_mwh_2025h", "gen_2025h"], ["sum", "imports_mwh_2025h", "imp_2025h"], ["sum", "supply_mwh_2025h", "both_2025h"], ["share", "own_share_pct_2025h", "generation_mwh_2025h", "supply_mwh_2025h"]]
EXPECTED = {"generation_mwh_2025": 2515250.0, "imports_mwh_2025": 1863853.0, "supply_mwh_2025": 4379103.0, "own_share_pct_2025": 57.437561984726095, "generation_mwh_2016": 2374202.0, "imports_mwh_2016": 1554486.0, "supply_mwh_2016": 3928688.0, "own_share_pct_2016": 60.432439531976065, "generation_mwh_2026h": 1896425.0, "imports_mwh_2026h": 403496.0, "supply_mwh_2026h": 2299921.0, "own_share_pct_2026h": 82.45609305710934, "generation_mwh_2025h": 1157225.0, "imports_mwh_2025h": 1029220.0, "supply_mwh_2025h": 2186445.0, "own_share_pct_2025h": 52.92724033762569}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q593.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
