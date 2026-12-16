"""Reprint the figures of question q388 of chain 920 from q388.csv alone.

How many oil refineries does the country have now, and can they make more fuel than when there were more of them?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q388.py [q388.csv]
"""
import csv, os, sys

SPEC = [["val", "refineries_1982", "n1982"], ["val", "kbd_1982", "k1982"], ["val", "refineries_2026", "n2026"], ["val", "kbd_2026", "k2026"], ["ratio", "kbd_per_refinery_2026", "kbd_2026", "refineries_2026"], ["ratio", "kbd_per_refinery_1982", "kbd_1982", "refineries_1982"], ["pct", "refineries_change", "refineries_2026", "refineries_1982"], ["pct", "kbd_change", "kbd_2026", "kbd_1982"], ["min", "refineries_min", "n_all"], ["argmin", "refineries_min_at", "n_all"]]
EXPECTED = {"refineries_1982": 301.0, "kbd_1982": 17889.734, "refineries_2026": 130.0, "kbd_2026": 18160.493, "kbd_per_refinery_2026": 139.6961, "kbd_per_refinery_1982": 59.43433222591362, "refineries_change": -56.81063122923589, "kbd_change": 1.5134881267658828, "refineries_min": 129.0, "refineries_min_at": "2021"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q388.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
