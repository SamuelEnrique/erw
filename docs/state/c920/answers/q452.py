"""Reprint the figures of question q452 of chain 920 from q452.csv alone.

What does solar power with a battery cost on a long contract, against solar alone?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q452.py [q452.csv]
"""
import csv, os, sys

SPEC = [["count", "ppas", "all"], ["count", "greenfield", "green"], ["count", "split", "pvpart"], ["count", "n_2015", "y2015"], ["count", "n_2016", "y2016"], ["count", "n_2017", "y2017"], ["count", "n_2018", "y2018"], ["count", "n_2019", "y2019"], ["count", "n_2020", "y2020"], ["count", "n_2021", "y2021"], ["count", "n_2022", "y2022"], ["count", "n_2023", "y2023"], ["count", "n_2024", "y2024"], ["count", "n_2025", "y2025"]]
EXPECTED = {"ppas": 113.0, "greenfield": 102.0, "split": 74.0, "n_2015": 1.0, "n_2016": 1.0, "n_2017": 4.0, "n_2018": 11.0, "n_2019": 20.0, "n_2020": 31.0, "n_2021": 20.0, "n_2022": 10.0, "n_2023": 5.0, "n_2024": 6.0, "n_2025": 4.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q452.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
