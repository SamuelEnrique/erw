"""Reprint the figures of question q549 of chain 920 from q549.csv alone.

How much of Austria's electricity comes from its dams in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q549.py [q549.csv]
"""
import csv, os, sys

SPEC = [["sum", "_h_winter", "h_winter"], ["sum", "_t_winter", "t_winter"], ["sum", "_h_summer", "h_summer"], ["sum", "_t_summer", "t_summer"], ["sum", "_h_all", "h_all"], ["sum", "_t_all", "t_all"], ["share", "hydro_share_pct_winter", "_h_winter", "_t_winter"], ["share", "hydro_share_pct_summer", "_h_summer", "_t_summer"], ["share", "hydro_share_pct_year", "_h_all", "_t_all"], ["ratio", "hydro_gwh_summer_over_winter", "_h_summer", "_h_winter"]]
EXPECTED = {"_h_winter": 7631224.0, "_t_winter": 17503120.0, "_h_summer": 11627776.0, "_t_summer": 19258413.0, "_h_all": 36752775.0, "_t_all": 71445049.0, "hydro_share_pct_winter": 43.59922116742615, "hydro_share_pct_summer": 60.377643786120906, "hydro_share_pct_year": 51.442018046624895, "hydro_gwh_summer_over_winter": 1.523710482093043}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q549.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
