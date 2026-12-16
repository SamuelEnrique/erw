"""Reprint the figures of question q730 of chain 920 from q730.csv alone.

How far do Texas's settlement points stray from the hub's price in December, against July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q730.py [q730.csv]
"""
import csv, os, sys

SPEC = [["val", "basis_p10_2025-12", "basis_p10_2025-12"], ["val", "basis_p10_2026-07", "basis_p10_2026-07"], ["val", "basis_p50_2025-12", "basis_p50_2025-12"], ["val", "basis_p50_2026-07", "basis_p50_2026-07"], ["val", "basis_p90_2025-12", "basis_p90_2025-12"], ["val", "basis_p90_2026-07", "basis_p90_2026-07"], ["val", "points_2025-12", "points_2025-12"], ["val", "points_2026-07", "points_2026-07"], ["val", "days_2025-12", "days_2025-12"], ["val", "days_2026-07", "days_2026-07"], ["val", "spread_4h_p50_2025-12", "spread_4h_p50_2025-12"], ["val", "spread_4h_p50_2026-07", "spread_4h_p50_2026-07"], ["val", "hub_spread_4h_2025-12", "hub_spread_4h_2025-12"], ["val", "hub_spread_4h_2026-07", "hub_spread_4h_2026-07"], ["diff", "p90_minus_p10_2025-12", "basis_p90_2025-12", "basis_p10_2025-12"], ["diff", "p90_minus_p10_2026-07", "basis_p90_2026-07", "basis_p10_2026-07"], ["ratio", "spread_dec_over_jul", "p90_minus_p10_2025-12", "p90_minus_p10_2026-07"]]
EXPECTED = {"basis_p10_2025-12": -5.0056, "basis_p10_2026-07": -4.9791, "basis_p50_2025-12": -1.0206, "basis_p50_2026-07": 0.1755, "basis_p90_2025-12": 12.6001, "basis_p90_2026-07": 2.2825, "points_2025-12": 806.0, "points_2026-07": 852.0, "days_2025-12": 31.0, "days_2026-07": 31.0, "spread_4h_p50_2025-12": 41.5098, "spread_4h_p50_2026-07": 37.4245, "hub_spread_4h_2025-12": 38.9648, "hub_spread_4h_2026-07": 35.4354, "p90_minus_p10_2025-12": 17.6057, "p90_minus_p10_2026-07": 7.2616, "spread_dec_over_jul": 2.4244932246336894}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q730.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
