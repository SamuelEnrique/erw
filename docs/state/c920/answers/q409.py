"""Reprint the figures of question q409 of chain 920 from q409.csv alone.

How much biodiesel and renewable diesel went into America's fuel in 2025, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q409.py [q409.csv]
"""
import csv, os, sys

SPEC = [["sum", "gal_biodiesel_2015", "biodiesel2015"], ["sum", "gal_renewable_diesel_2015", "renewable_diesel2015"], ["sum", "gal_biodiesel_2020", "biodiesel2020"], ["sum", "gal_renewable_diesel_2020", "renewable_diesel2020"], ["sum", "gal_biodiesel_2025", "biodiesel2025"], ["sum", "gal_renewable_diesel_2025", "renewable_diesel2025"], ["ratio", "rd_times_2015_2025", "gal_renewable_diesel_2025", "gal_renewable_diesel_2015"], ["pct", "bd_change_2015_2025", "gal_biodiesel_2025", "gal_biodiesel_2015"]]
EXPECTED = {"gal_biodiesel_2015": 1589937580.0, "gal_renewable_diesel_2015": 513144574.0, "gal_biodiesel_2020": 2034367312.0, "gal_renewable_diesel_2020": 968988239.0, "gal_biodiesel_2025": 1140768546.0, "gal_renewable_diesel_2025": 2974885502.0, "rd_times_2015_2025": 5.797363263164895, "bd_change_2015_2025": -28.250733843274524}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q409.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
