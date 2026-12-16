"""Reprint the figures of question q240 of chain 920 from q240.csv alone.

In which month of the year are most new solar farms switched on?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q240.py [q240.csv]
"""
import csv, os, sys

SPEC = [["sum", "all3_mw", "y3"], ["sum", "m01_mw", "m01"], ["count", "m01_units", "m01"], ["share", "m01_pct", "m01_mw", "all3_mw"], ["sum", "y2023m01_mw", "y2023m01"], ["sum", "y2024m01_mw", "y2024m01"], ["sum", "y2025m01_mw", "y2025m01"], ["sum", "m02_mw", "m02"], ["count", "m02_units", "m02"], ["share", "m02_pct", "m02_mw", "all3_mw"], ["sum", "y2023m02_mw", "y2023m02"], ["sum", "y2024m02_mw", "y2024m02"], ["sum", "y2025m02_mw", "y2025m02"], ["sum", "m03_mw", "m03"], ["count", "m03_units", "m03"], ["share", "m03_pct", "m03_mw", "all3_mw"], ["sum", "y2023m03_mw", "y2023m03"], ["sum", "y2024m03_mw", "y2024m03"], ["sum", "y2025m03_mw", "y2025m03"], ["sum", "m04_mw", "m04"], ["count", "m04_units", "m04"], ["share", "m04_pct", "m04_mw", "all3_mw"], ["sum", "y2023m04_mw", "y2023m04"], ["sum", "y2024m04_mw", "y2024m04"], ["sum", "y2025m04_mw", "y2025m04"], ["sum", "m05_mw", "m05"], ["count", "m05_units", "m05"], ["share", "m05_pct", "m05_mw", "all3_mw"], ["sum", "y2023m05_mw", "y2023m05"], ["sum", "y2024m05_mw", "y2024m05"], ["sum", "y2025m05_mw", "y2025m05"], ["sum", "m06_mw", "m06"], ["count", "m06_units", "m06"], ["share", "m06_pct", "m06_mw", "all3_mw"], ["sum", "y2023m06_mw", "y2023m06"], ["sum", "y2024m06_mw", "y2024m06"], ["sum", "y2025m06_mw", "y2025m06"], ["sum", "m07_mw", "m07"], ["count", "m07_units", "m07"], ["share", "m07_pct", "m07_mw", "all3_mw"], ["sum", "y2023m07_mw", "y2023m07"], ["sum", "y2024m07_mw", "y2024m07"], ["sum", "y2025m07_mw", "y2025m07"], ["sum", "m08_mw", "m08"], ["count", "m08_units", "m08"], ["share", "m08_pct", "m08_mw", "all3_mw"], ["sum", "y2023m08_mw", "y2023m08"], ["sum", "y2024m08_mw", "y2024m08"], ["sum", "y2025m08_mw", "y2025m08"], ["sum", "m09_mw", "m09"], ["count", "m09_units", "m09"], ["share", "m09_pct", "m09_mw", "all3_mw"], ["sum", "y2023m09_mw", "y2023m09"], ["sum", "y2024m09_mw", "y2024m09"], ["sum", "y2025m09_mw", "y2025m09"], ["sum", "m10_mw", "m10"], ["count", "m10_units", "m10"], ["share", "m10_pct", "m10_mw", "all3_mw"], ["sum", "y2023m10_mw", "y2023m10"], ["sum", "y2024m10_mw", "y2024m10"], ["sum", "y2025m10_mw", "y2025m10"], ["sum", "m11_mw", "m11"], ["count", "m11_units", "m11"], ["share", "m11_pct", "m11_mw", "all3_mw"], ["sum", "y2023m11_mw", "y2023m11"], ["sum", "y2024m11_mw", "y2024m11"], ["sum", "y2025m11_mw", "y2025m11"], ["sum", "m12_mw", "m12"], ["count", "m12_units", "m12"], ["share", "m12_pct", "m12_mw", "all3_mw"], ["sum", "y2023m12_mw", "y2023m12"], ["sum", "y2024m12_mw", "y2024m12"], ["sum", "y2025m12_mw", "y2025m12"]]
EXPECTED = {"all3_mw": 80703.9, "m01_mw": 7054.1, "m01_units": 138.0, "m01_pct": 8.74071761092091, "y2023m01_mw": 1213.8, "y2024m01_mw": 2555.7, "y2025m01_mw": 3284.6, "m02_mw": 2347.4, "m02_units": 91.0, "m02_pct": 2.908657450259529, "y2023m02_mw": 557.3, "y2024m02_mw": 624.6, "y2025m02_mw": 1165.5, "m03_mw": 6165.5, "m03_units": 148.0, "m03_pct": 7.639655580461416, "y2023m03_mw": 559.2, "y2024m03_mw": 2993.9, "y2025m03_mw": 2612.4, "m04_mw": 4526.2, "m04_units": 122.0, "m04_pct": 5.608403063544637, "y2023m04_mw": 974.5, "y2024m04_mw": 1425.4, "y2025m04_mw": 2126.3, "m05_mw": 5087.7, "m05_units": 133.0, "m05_pct": 6.304156304713898, "y2023m05_mw": 1119.8, "y2024m05_mw": 2576.8, "y2025m05_mw": 1391.1, "m06_mw": 6920.0, "m06_units": 152.0, "m06_pct": 8.574554637384315, "y2023m06_mw": 1636.6, "y2024m06_mw": 2736.0, "y2025m06_mw": 2547.4, "m07_mw": 3922.7, "m07_units": 149.0, "m07_pct": 4.860607727755412, "y2023m07_mw": 1407.4, "y2024m07_mw": 986.1, "y2025m07_mw": 1529.2, "m08_mw": 4486.5, "m08_units": 129.0, "m08_pct": 5.559210893153862, "y2023m08_mw": 750.8, "y2024m08_mw": 1235.2, "y2025m08_mw": 2500.5, "m09_mw": 5923.3, "m09_units": 149.0, "m09_pct": 7.339546168152965, "y2023m09_mw": 1144.7, "y2024m09_mw": 2292.1, "y2025m09_mw": 2486.5, "m10_mw": 6338.3, "m10_units": 164.0, "m10_pct": 7.853771626897833, "y2023m10_mw": 1796.7, "y2024m10_mw": 2873.5, "y2025m10_mw": 1668.1, "m11_mw": 8939.1, "m11_units": 217.0, "m11_pct": 11.07641638136447, "y2023m11_mw": 1101.4, "y2024m11_mw": 5136.3, "y2025m11_mw": 2701.4, "m12_mw": 18993.1, "m12_units": 545.0, "m12_pct": 23.534302555390756, "y2023m12_mw": 7559.6, "y2024m12_mw": 5737.3, "y2025m12_mw": 5696.2}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q240.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
