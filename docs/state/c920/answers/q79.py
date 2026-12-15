"""Reprint the figures of question q79 of chain 920 from q79.csv alone.

On which day of 2026 did wind supply the biggest share of Texas's power?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q79.py [q79.csv]
"""
import csv, os, sys

SPEC = [["sum", "wind26", "wind26"], ["sum", "all26", "all26"], ["share", "year_2026_pct", "wind26", "all26"], ["count", "days_2026", "wind26"], ["sum", "wind25", "wind25"], ["sum", "all25", "all25"], ["share", "year_2025_pct", "wind25", "all25"], ["count", "days_2025", "wind25"], ["val", "best26_w", "best26_w"], ["val", "best26_a", "best26_a"], ["share", "best26_pct", "best26_w", "best26_a"], ["val", "best25_w", "best25_w"], ["val", "best25_a", "best25_a"], ["share", "best25_pct", "best25_w", "best25_a"], ["val", "low26_w", "low26_w"], ["val", "low26_a", "low26_a"], ["share", "low26_pct", "low26_w", "low26_a"]]
EXPECTED = {"wind26": 113682992.0, "all26": 497374089.0, "year_2026_pct": 22.856637391096584, "days_2026": 347.0, "wind25": 111927295.0, "all25": 480749282.0, "year_2025_pct": 23.281843403772363, "days_2025": 355.0, "best26_w": 576035.0, "best26_a": 1209987.0, "best26_pct": 47.60670982415513, "best25_w": 611630.0, "best25_a": 1138856.0, "best25_pct": 53.70564847531206, "low26_w": 57519.0, "low26_a": 1263100.0, "low26_pct": 4.553796215659885}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q79.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
