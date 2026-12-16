"""Reprint the figures of question q596 of chain 920 from q596.csv alone.

How far off is the Southwest Power Pool's forecast of the next day's demand in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q596.py [q596.csv]
"""
import csv, os, sys

SPEC = [["count", "hours_winter_2025_26", "fc_winter_2025_26"], ["mean", "fc_mean_mw_winter_2025_26", "fc_winter_2025_26"], ["mean", "ac_mean_mw_winter_2025_26", "ac_winter_2025_26"], ["count", "hours_summer_2025", "fc_summer_2025"], ["mean", "fc_mean_mw_summer_2025", "fc_summer_2025"], ["mean", "ac_mean_mw_summer_2025", "ac_summer_2025"], ["count", "hours_summer_2026", "fc_summer_2026"], ["mean", "fc_mean_mw_summer_2026", "fc_summer_2026"], ["mean", "ac_mean_mw_summer_2026", "ac_summer_2026"]]
EXPECTED = {"hours_winter_2025_26": 2160.0, "fc_mean_mw_winter_2025_26": 34406.0375, "ac_mean_mw_winter_2025_26": 34383.61759259259, "hours_summer_2025": 2208.0, "fc_mean_mw_summer_2025": 38495.41168478261, "ac_mean_mw_summer_2025": 38795.44565217391, "hours_summer_2026": 2208.0, "fc_mean_mw_summer_2026": 41734.80117753623, "ac_mean_mw_summer_2026": 41460.08831521739}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q596.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
