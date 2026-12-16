"""Reprint the figures of question q371 of chain 920 from q371.csv alone.

How many fires, injuries and spills were there on offshore oil and gas platforms in 2025, against 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q371.py [q371.csv]
"""
import csv, os, sys

SPEC = [["count", "n_2018", "n2018"], ["count", "fires_2018", "fire2018"], ["sum", "injuries_2018", "inj2018"], ["sum", "deaths_2018", "fat2018"], ["count", "n_2020", "n2020"], ["count", "fires_2020", "fire2020"], ["sum", "injuries_2020", "inj2020"], ["sum", "deaths_2020", "fat2020"], ["count", "n_2021", "n2021"], ["count", "fires_2021", "fire2021"], ["sum", "injuries_2021", "inj2021"], ["sum", "deaths_2021", "fat2021"], ["count", "n_2022", "n2022"], ["count", "fires_2022", "fire2022"], ["sum", "injuries_2022", "inj2022"], ["sum", "deaths_2022", "fat2022"], ["count", "n_2023", "n2023"], ["count", "fires_2023", "fire2023"], ["sum", "injuries_2023", "inj2023"], ["count", "n_2024", "n2024"], ["count", "fires_2024", "fire2024"], ["sum", "injuries_2024", "inj2024"], ["sum", "deaths_2024", "fat2024"]]
EXPECTED = {"n_2018": 503.0, "fires_2018": 77.0, "injuries_2018": 168.0, "deaths_2018": 1.0, "n_2020": 687.0, "fires_2020": 87.0, "injuries_2020": 160.0, "deaths_2020": 6.0, "n_2021": 773.0, "fires_2021": 117.0, "injuries_2021": 164.0, "deaths_2021": 8.0, "n_2022": 870.0, "fires_2022": 126.0, "injuries_2022": 199.0, "deaths_2022": 1.0, "n_2023": 943.0, "fires_2023": 149.0, "injuries_2023": 203.0, "n_2024": 1042.0, "fires_2024": 160.0, "injuries_2024": 223.0, "deaths_2024": 3.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q371.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
