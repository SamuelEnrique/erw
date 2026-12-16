"""Reprint the figures of question q459 of chain 920 from q459.csv alone.

Was last Christmas Day warmer or colder than the Christmases before, where the grid's weather is measured?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q459.py [q459.csv]
"""
import csv, os, sys

SPEC = [["val", "caiso_2025", "caiso_2025"], ["mean", "caiso_mean_2019_2024", "caiso_before"], ["val", "ercot_2025", "ercot_2025"], ["mean", "ercot_mean_2019_2024", "ercot_before"], ["val", "isone_2025", "isone_2025"], ["mean", "isone_mean_2019_2024", "isone_before"], ["val", "miso_2025", "miso_2025"], ["mean", "miso_mean_2019_2024", "miso_before"], ["val", "nyiso_2025", "nyiso_2025"], ["mean", "nyiso_mean_2019_2024", "nyiso_before"], ["val", "pjm_2025", "pjm_2025"], ["mean", "pjm_mean_2019_2024", "pjm_before"], ["val", "spp_2025", "spp_2025"], ["mean", "spp_mean_2019_2024", "spp_before"]]
EXPECTED = {"caiso_2025": 60.084, "caiso_mean_2019_2024": 55.755833333333335, "ercot_2025": 69.865, "ercot_mean_2019_2024": 53.43383333333333, "isone_2025": 30.548, "isone_mean_2019_2024": 35.10183333333333, "miso_2025": 40.93, "miso_mean_2019_2024": 32.702, "nyiso_2025": 36.698, "nyiso_mean_2019_2024": 37.19566666666667, "pjm_2025": 42.366, "pjm_mean_2019_2024": 37.324999999999996, "spp_2025": 57.71, "spp_mean_2019_2024": 37.739666666666665}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q459.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
