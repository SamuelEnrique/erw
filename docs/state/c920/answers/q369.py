"""Reprint the figures of question q369 of chain 920 from q369.csv alone.

How many gas wells are producing in the US, against 2010, and how much does each make?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q369.py [q369.csv]
"""
import csv, os, sys

SPEC = [["val", "wells_2000", "w2000"], ["val", "mmcf_2000", "p2000"], ["ratio", "mmcf_per_well_2000", "mmcf_2000", "wells_2000"], ["val", "wells_2010", "w2010"], ["val", "mmcf_2010", "p2010"], ["ratio", "mmcf_per_well_2010", "mmcf_2010", "wells_2010"], ["val", "wells_2014", "w2014"], ["val", "mmcf_2014", "p2014"], ["ratio", "mmcf_per_well_2014", "mmcf_2014", "wells_2014"], ["val", "wells_2020", "w2020"], ["val", "mmcf_2020", "p2020"], ["ratio", "mmcf_per_well_2020", "mmcf_2020", "wells_2020"], ["val", "wells_peak", "peak"], ["pct", "wells_vs_2010", "wells_2020", "wells_2010"], ["pct", "mmcf_vs_2010", "mmcf_2020", "mmcf_2010"], ["pct", "per_well_vs_2010", "mmcf_per_well_2020", "mmcf_per_well_2010"]]
EXPECTED = {"wells_2000": 341678.0, "mmcf_2000": 19181980.0, "mmcf_per_well_2000": 56.14051826573557, "wells_2010": 487627.0, "mmcf_2010": 21315507.0, "mmcf_per_well_2010": 43.71272919670158, "wells_2014": 586213.0, "mmcf_2014": 25889605.0, "mmcf_per_well_2014": 44.16416046727043, "wells_2020": 483326.0, "mmcf_2020": 33811129.0, "mmcf_per_well_2020": 69.95512138804865, "wells_peak": 586213.0, "wells_vs_2010": -0.8820266310110014, "mmcf_vs_2010": 58.62221339609703, "per_well_vs_2010": 60.03375372253637}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q369.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
