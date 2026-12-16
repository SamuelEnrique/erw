"""Reprint the figures of question q533 of chain 920 from q533.csv alone.

How many new high-voltage power line projects is Texas building, and what will they cost?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q533.py [q533.csv]
"""
import csv, os, sys

SPEC = [["count", "phases_cancelled", "ph_cancelled"], ["count", "phases_completed", "ph_completed"], ["count", "phases_future", "ph_future"], ["count", "phases_planned", "ph_planned"], ["sum", "new_miles_not_in_service", "miles"], ["sum", "new_miles_345kv", "miles345"], ["count", "phases_345kv", "miles345"], ["count", "phases_live", "miles"], ["share", "miles_345_share_pct", "new_miles_345kv", "new_miles_not_in_service"]]
EXPECTED = {"phases_cancelled": 99.0, "phases_completed": 319.0, "phases_future": 1508.0, "phases_planned": 277.0, "new_miles_not_in_service": 7198.699, "new_miles_345kv": 6107.74, "phases_345kv": 576.0, "phases_live": 1785.0, "miles_345_share_pct": 84.84505325198344}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q533.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
