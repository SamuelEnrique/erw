"""Reprint the figures of question q582 of chain 920 from q582.csv alone.

How much more gas did the European Union bring in during the coldest month of last winter than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q582.py [q582.csv]
"""
import csv, os, sys

SPEC = [["sum", "extra_eu_mwh_2025-12", "ex_2025-12"], ["sum", "extra_eu_mwh_2026-01", "ex_2026-01"], ["sum", "extra_eu_mwh_2026-02", "ex_2026-02"], ["sum", "extra_eu_mwh_2025-06", "ex_2025-06"], ["sum", "extra_eu_mwh_2025-07", "ex_2025-07"], ["sum", "extra_eu_mwh_2025-08", "ex_2025-08"]]
EXPECTED = {"extra_eu_mwh_2025-12": 293863082.779, "extra_eu_mwh_2026-01": 291388434.445, "extra_eu_mwh_2026-02": 283720860.834, "extra_eu_mwh_2025-06": 294516970.278, "extra_eu_mwh_2025-07": 304623544.999, "extra_eu_mwh_2025-08": 276762114.999}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q582.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
