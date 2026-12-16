"""Reprint the figures of question q554 of chain 920 from q554.csv alone.

How much oil does Canada's pipeline to the Pacific carry now, against before it was expanded?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q554.py [q554.csv]
"""
import csv, os, sys

SPEC = [["sum", "_k2025", "k2025"], ["scale", "keystone_m3d_2025", "_k2025", 0.08333333333333333], ["scale", "keystone_bpd_2025", "keystone_m3d_2025", 6.2898], ["sum", "_k2015", "k2015"], ["scale", "keystone_m3d_2015", "_k2015", 0.08333333333333333], ["scale", "keystone_bpd_2015", "keystone_m3d_2015", 6.2898], ["pct", "keystone_change_pct", "keystone_m3d_2025", "keystone_m3d_2015"]]
EXPECTED = {"_k2025": 1116110.0, "keystone_m3d_2025": 93009.16666666666, "keystone_bpd_2025": 585009.0565, "_k2015": 1058290.0, "keystone_m3d_2015": 88190.83333333333, "keystone_bpd_2015": 554702.7035, "keystone_change_pct": 5.46353079023707}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q554.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
