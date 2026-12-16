"""Reprint the figures of question q571 of chain 920 from q571.csv alone.

What is waiting to connect to the grid of the central plains (the Southwest Power Pool): batteries, solar, wind or gas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q571.py [q571.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_mw", "all"], ["count", "positions", "all"], ["sum", "battery_mw", "battery"], ["share", "battery_share_pct", "battery_mw", "all_mw"], ["count", "battery_positions", "battery"], ["sum", "hybrid_mw", "hybrid"], ["share", "hybrid_share_pct", "hybrid_mw", "all_mw"], ["count", "hybrid_positions", "hybrid"], ["sum", "solar_mw", "solar"], ["share", "solar_share_pct", "solar_mw", "all_mw"], ["count", "solar_positions", "solar"], ["sum", "wind_mw", "wind"], ["share", "wind_share_pct", "wind_mw", "all_mw"], ["count", "wind_positions", "wind"], ["sum", "thermal_mw", "thermal"], ["share", "thermal_share_pct", "thermal_mw", "all_mw"], ["count", "thermal_positions", "thermal"]]
EXPECTED = {"all_mw": 133972.909, "positions": 624.0, "battery_mw": 30412.87, "battery_share_pct": 22.700761091930904, "battery_positions": 189.0, "hybrid_mw": 19261.8, "hybrid_share_pct": 14.377384311331179, "hybrid_positions": 88.0, "solar_mw": 26516.305, "solar_share_pct": 19.79228875294482, "solar_positions": 141.0, "wind_mw": 22841.46, "wind_share_pct": 17.049312559153282, "wind_positions": 109.0, "thermal_mw": 34940.474, "thermal_share_pct": 26.080253284639802, "thermal_positions": 97.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q571.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
