"""Reprint the figures of question q629 of chain 920 from q629.csv alone.

Which grid signed the most agreements to connect new power plants this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q629.py [q629.csv]
"""
import csv, os, sys

SPEC = [["argmax", "top_grid", "g25"], ["max", "top_mw_2025", "g25"], ["val", "us_mw_2025", "us25"], ["share", "top_share_us_pct", "top_mw_2025", "us_mw_2025"], ["val", "top_projects_2025", "ep"], ["val", "top_mw_2024", "e24"], ["val", "caiso_mw_2025", "c25"], ["val", "miso_mw_2025", "m25"], ["sum", "ercot_dated", "d_ercot"], ["val", "ercot_all", "a_ercot"], ["share", "ercot_dated_share_pct", "ercot_dated", "ercot_all"], ["sum", "pjm_dated", "d_pjm"], ["val", "pjm_all", "a_pjm"], ["share", "pjm_dated_share_pct", "pjm_dated", "pjm_all"], ["sum", "nyiso_dated", "d_nyiso"], ["val", "nyiso_all", "a_nyiso"], ["share", "nyiso_dated_share_pct", "nyiso_dated", "nyiso_all"]]
EXPECTED = {"top_grid": "ercot", "top_mw_2025": 54644.89, "us_mw_2025": 112118.13, "top_share_us_pct": 48.73867411095779, "top_projects_2025": 214.0, "top_mw_2024": 29014.6, "caiso_mw_2025": 30959.97, "miso_mw_2025": 24271.06, "ercot_dated": 129248.48999999999, "ercot_all": 132566.07, "ercot_dated_share_pct": 97.49741393103075, "pjm_dated": 2293.3, "pjm_all": 44065.82, "pjm_dated_share_pct": 5.204260354170194, "nyiso_dated": 6931.4, "nyiso_all": 6931.4, "nyiso_dated_share_pct": 100.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q629.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
