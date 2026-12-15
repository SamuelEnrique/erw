"""Reprint the figures of question q188 of chain 920 from q188.csv alone.

Which day of the week does the country use the least electricity, and how much less than a weekday?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q188.py [q188.csv]
"""
import csv, os, sys

SPEC = [["mean", "Mon", "Mon"], ["mean", "Tue", "Tue"], ["mean", "Wed", "Wed"], ["mean", "Thu", "Thu"], ["mean", "Fri", "Fri"], ["mean", "Sat", "Sat"], ["mean", "Sun", "Sun"], ["count", "Mon_n", "Mon"], ["count", "Tue_n", "Tue"], ["count", "Wed_n", "Wed"], ["count", "Thu_n", "Thu"], ["count", "Fri_n", "Fri"], ["count", "Sat_n", "Sat"], ["count", "Sun_n", "Sun"], ["mean", "wkday", "wkday"], ["pct", "sun_vs_wkday", "Sun", "wkday"], ["pct", "sat_vs_wkday", "Sat", "wkday"], ["pct", "sun_vs_sat", "Sun", "Sat"]]
EXPECTED = {"Mon": 11940489.5, "Tue": 12070841.134615384, "Wed": 12011155.20754717, "Thu": 11986413.557692308, "Fri": 11859494.096153846, "Sat": 11320723.461538462, "Sun": 11239668.653846154, "Mon_n": 52.0, "Tue_n": 52.0, "Wed_n": 53.0, "Thu_n": 52.0, "Fri_n": 52.0, "Sat_n": 52.0, "Sun_n": 52.0, "wkday": 11973822.287356323, "sun_vs_wkday": -6.13132227864609, "sat_vs_wkday": -5.454388833776969, "sun_vs_sat": -0.7159861113796073}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q188.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
