"""Reprint the figures of question q360 of chain 920 from q360.csv alone.

How much of the energy America's city buses use is electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q360.py [q360.csv]
"""
import csv, os, sys

SPEC = [["sum", "diesel", "diesel"], ["count", "n_diesel", "diesel"], ["sum", "biodiesel", "biodiesel"], ["count", "n_biodiesel", "biodiesel"], ["sum", "gasoline", "gasoline"], ["count", "n_gasoline", "gasoline"], ["sum", "cng_gal_equivalent", "cng_gal_equivalent"], ["count", "n_cng_gal_equivalent", "cng_gal_equivalent"], ["sum", "electric_battery", "electric_battery"], ["count", "n_electric_battery", "electric_battery"], ["sum", "hydrogen", "hydrogen"], ["count", "n_hydrogen", "hydrogen"]]
EXPECTED = {"diesel": 280684755.0, "n_diesel": 353.0, "biodiesel": 15237443.0, "n_biodiesel": 134.0, "gasoline": 7914372.0, "n_gasoline": 197.0, "cng_gal_equivalent": 190152251.0, "n_cng_gal_equivalent": 139.0, "electric_battery": 93834.289, "n_electric_battery": 190.0, "hydrogen": 569.874, "n_hydrogen": 17.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q360.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
