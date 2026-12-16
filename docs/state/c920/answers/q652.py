"""Reprint the figures of question q652 of chain 920 from q652.csv alone.

On winter Wednesdays, how much of Switzerland's electricity comes from its nuclear plants, against summer Wednesdays?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q652.py [q652.csv]
"""
import csv, os, sys

SPEC = [["val", "nu_winter_2025_26", "nu_winter_2025_26"], ["val", "ge_winter_2025_26", "ge_winter_2025_26"], ["share", "nuclear_share_pct_winter_2025_26", "nu_winter_2025_26", "ge_winter_2025_26"], ["val", "nu_summer_2025", "nu_summer_2025"], ["val", "ge_summer_2025", "ge_summer_2025"], ["share", "nuclear_share_pct_summer_2025", "nu_summer_2025", "ge_summer_2025"], ["val", "nu_winter_2024_25", "nu_winter_2024_25"], ["val", "ge_winter_2024_25", "ge_winter_2024_25"], ["share", "nuclear_share_pct_winter_2024_25", "nu_winter_2024_25", "ge_winter_2024_25"], ["val", "nu_summer_2024", "nu_summer_2024"], ["val", "ge_summer_2024", "ge_summer_2024"], ["share", "nuclear_share_pct_summer_2024", "nu_summer_2024", "ge_summer_2024"]]
EXPECTED = {"nu_winter_2025_26": 610202.0, "ge_winter_2025_26": 2252355.0, "nuclear_share_pct_winter_2025_26": 27.091732875146235, "nu_summer_2025": 523751.0, "ge_summer_2025": 2836655.0, "nuclear_share_pct_summer_2025": 18.463683458157583, "nu_winter_2024_25": 921360.0, "ge_winter_2024_25": 2577693.0, "nuclear_share_pct_winter_2024_25": 35.74358932580412, "nu_summer_2024": 767465.0, "ge_summer_2024": 3547750.0, "nuclear_share_pct_summer_2024": 21.632443097738}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q652.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
