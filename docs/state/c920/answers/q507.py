"""Reprint the figures of question q507 of chain 920 from q507.csv alone.

How much of Kenya's electricity comes from the heat under the ground?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q507.py [q507.csv]
"""
import csv, os, sys

SPEC = [["val", "geo_mw_2024", "geo_2024"], ["val", "total_mw_2024", "total_2024"], ["val", "hydro_mw_2024", "hydro_2024"], ["share", "geo_share_pct_2024", "geo_mw_2024", "total_mw_2024"], ["val", "geo_mw_2025", "geo_2025"], ["val", "total_mw_2025", "total_2025"], ["val", "hydro_mw_2025", "hydro_2025"], ["share", "geo_share_pct_2025", "geo_mw_2025", "total_mw_2025"], ["val", "geo_mw_2026", "geo_2026"], ["val", "total_mw_2026", "total_2026"], ["val", "hydro_mw_2026", "hydro_2026"], ["share", "geo_share_pct_2026", "geo_mw_2026", "total_mw_2026"]]
EXPECTED = {"geo_mw_2024": 943.7, "total_mw_2024": 3778.5, "hydro_mw_2024": 872.4, "geo_share_pct_2024": 24.975519385999736, "geo_mw_2025": 943.7, "total_mw_2025": 3840.8, "hydro_mw_2025": 872.5, "geo_share_pct_2025": 24.570401999583417, "geo_mw_2026": 1013.68, "total_mw_2026": 3987.2, "hydro_mw_2026": 872.57, "geo_share_pct_2026": 25.423354735152486}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q507.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
