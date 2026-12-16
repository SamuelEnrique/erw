"""Reprint the figures of question q248 of chain 920 from q248.csv alone.

Did Americans buy more gasoline in 2026 than in 2019, before the pandemic?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q248.py [q248.csv]
"""
import csv, os, sys

SPEC = [["mean", "kbd_2017", "g2017"], ["mean", "kbd_2018", "g2018"], ["mean", "kbd_2019", "g2019"], ["mean", "kbd_2020", "g2020"], ["mean", "kbd_2021", "g2021"], ["mean", "kbd_2022", "g2022"], ["mean", "kbd_2023", "g2023"], ["mean", "kbd_2024", "g2024"], ["mean", "kbd_2025", "g2025"], ["mean", "kbd_2026", "g2026"], ["pct", "pct_26_19", "kbd_2026", "kbd_2019"], ["pct", "pct_26_25", "kbd_2026", "kbd_2025"]]
EXPECTED = {"kbd_2017": 9293.142857142857, "kbd_2018": 9315.285714285714, "kbd_2019": 9311.142857142857, "kbd_2020": 7909.857142857143, "kbd_2021": 8668.42857142857, "kbd_2022": 8788.857142857143, "kbd_2023": 8918.857142857143, "kbd_2024": 8951.857142857143, "kbd_2025": 8919.285714285714, "kbd_2026": 8766.42857142857, "pct_26_19": -5.850133480622299, "pct_26_25": -1.7137823336269786}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q248.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
