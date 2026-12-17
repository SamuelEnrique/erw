"""Reprint the figures of question q439 of chain 920 from q439.csv alone.

How many emergency notices did the Texas grid post this year, against the year of the 2021 winter storm?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q439.py [q439.csv]
"""
import csv, os, sys

SPEC = [["count", "counted_2019", "c2019"], ["count", "appeals_2019", "a2019"], ["count", "counted_2021", "c2021"], ["count", "appeals_2021", "a2021"], ["count", "counted_2022", "c2022"], ["count", "appeals_2022", "a2022"], ["count", "counted_2023", "c2023"], ["count", "appeals_2023", "a2023"], ["count", "counted_2024", "c2024"], ["count", "appeals_2024", "a2024"], ["count", "counted_2025", "c2025"], ["count", "counted_2026", "c2026"]]
EXPECTED = {"counted_2019": 3.0, "appeals_2019": 3.0, "counted_2021": 11.0, "appeals_2021": 9.0, "counted_2022": 15.0, "appeals_2022": 5.0, "counted_2023": 33.0, "appeals_2023": 8.0, "counted_2024": 6.0, "appeals_2024": 2.0, "counted_2025": 12.0, "counted_2026": 10.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q439.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
