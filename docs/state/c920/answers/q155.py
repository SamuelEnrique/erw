"""Reprint the figures of question q155 of chain 920 from q155.csv alone.

For how many hours can the batteries built this year run, against those built five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q155.py [q155.csv]
"""
import csv, os, sys

SPEC = [["sum", "mw2026", "mw2026"], ["sum", "mwh2026", "mwh2026"], ["ratio", "h2026", "mwh2026", "mw2026"], ["count", "n2026", "mw2026"], ["sum", "mw2021", "mw2021"], ["sum", "mwh2021", "mwh2021"], ["ratio", "h2021", "mwh2021", "mw2021"], ["count", "n2021", "mw2021"], ["ratio", "grow_mw", "mw2026", "mw2021"]]
EXPECTED = {"mw2026": 13099.0, "mwh2026": 35520.7, "h2026": 2.7117108176196654, "n2026": 156.0, "mw2021": 3131.8, "mwh2021": 9031.6, "h2021": 2.8838367711858997, "n2021": 128.0, "grow_mw": 4.182578708729804}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q155.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
