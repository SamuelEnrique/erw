"""Reprint the figures of question q474 of chain 920 from q474.csv alone.

How much new gas pipeline capacity came into service this year, against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q474.py [q474.csv]
"""
import csv, os, sys

SPEC = [["count", "n_2023", "cap2023"], ["sum", "mmcfd_2023", "cap2023"], ["sum", "miles_2023", "mi2023"], ["count", "n_2024", "cap2024"], ["sum", "mmcfd_2024", "cap2024"], ["sum", "miles_2024", "mi2024"], ["count", "n_2025", "cap2025"], ["sum", "mmcfd_2025", "cap2025"], ["sum", "miles_2025", "mi2025"], ["count", "n_2026", "cap2026"], ["sum", "mmcfd_2026", "cap2026"], ["sum", "miles_2026", "mi2026"], ["pct", "mmcfd_2025_on_2024", "mmcfd_2025", "mmcfd_2024"]]
EXPECTED = {"n_2023": 21.0, "mmcfd_2023": 6803.0, "miles_2023": 609.12, "n_2024": 26.0, "mmcfd_2024": 18696.5, "miles_2024": 1441.98, "n_2025": 17.0, "mmcfd_2025": 7921.8, "miles_2025": 790.39, "n_2026": 5.0, "mmcfd_2026": 3661.0, "miles_2026": 109.62, "mmcfd_2025_on_2024": -57.62950284812665}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q474.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
