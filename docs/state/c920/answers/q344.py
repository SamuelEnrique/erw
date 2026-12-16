"""Reprint the figures of question q344 of chain 920 from q344.csv alone.

How many times did a winter storm cut the power to 50,000 customers or more last winter, against the winters before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q344.py [q344.csv]
"""
import csv, os, sys

SPEC = [["count", "n_2017", "w2017"], ["sum", "cust_2017", "w2017"], ["max", "max_2017", "w2017"], ["count", "n_2018", "w2018"], ["sum", "cust_2018", "w2018"], ["max", "max_2018", "w2018"], ["count", "n_2019", "w2019"], ["sum", "cust_2019", "w2019"], ["max", "max_2019", "w2019"], ["count", "n_2020", "w2020"], ["sum", "cust_2020", "w2020"], ["max", "max_2020", "w2020"], ["count", "n_2021", "w2021"], ["sum", "cust_2021", "w2021"], ["max", "max_2021", "w2021"], ["count", "n_2022", "w2022"], ["sum", "cust_2022", "w2022"], ["max", "max_2022", "w2022"], ["count", "n_2023", "w2023"], ["sum", "cust_2023", "w2023"], ["max", "max_2023", "w2023"], ["count", "n_2024", "w2024"], ["sum", "cust_2024", "w2024"], ["max", "max_2024", "w2024"], ["count", "n_2025", "w2025"], ["sum", "cust_2025", "w2025"], ["max", "max_2025", "w2025"]]
EXPECTED = {"n_2017": 8.0, "cust_2017": 801104.0, "max_2017": 169250.0, "n_2018": 5.0, "cust_2018": 1303372.0, "max_2018": 717000.0, "n_2019": 20.0, "cust_2019": 2582803.0, "max_2019": 233000.0, "n_2020": 6.0, "cust_2020": 559972.0, "max_2020": 145000.0, "n_2021": 28.0, "cust_2021": 7953679.0, "max_2021": 2000000.0, "n_2022": 17.0, "cust_2022": 2126664.0, "max_2022": 258000.0, "n_2023": 20.0, "cust_2023": 3789863.0, "max_2023": 623358.0, "n_2024": 22.0, "cust_2024": 2965828.0, "max_2024": 730000.0, "n_2025": 19.0, "cust_2025": 1229153.0, "max_2025": 118000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q344.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
