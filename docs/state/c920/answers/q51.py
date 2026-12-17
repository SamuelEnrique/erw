"""Reprint the figures of question q51 of chain 920 from q51.csv alone.

What did a barrel of crude oil cost on average this year, against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q51.py [q51.csv]
"""
import csv, os, sys

SPEC = [["mean", "wti_cushing_2019_usd", "wti_cushing_2019"], ["mean", "wti_cushing_2020_usd", "wti_cushing_2020"], ["mean", "wti_cushing_2021_usd", "wti_cushing_2021"], ["mean", "wti_cushing_2022_usd", "wti_cushing_2022"], ["mean", "wti_cushing_2023_usd", "wti_cushing_2023"], ["mean", "wti_cushing_2024_usd", "wti_cushing_2024"], ["mean", "wti_cushing_2025_usd", "wti_cushing_2025"], ["mean", "wti_cushing_2026_usd", "wti_cushing_2026"], ["pct", "wti_cushing_26_vs_25_pct", "wti_cushing_2026_usd", "wti_cushing_2025_usd"], ["max", "wti_cushing_2026_max", "wti_cushing_2026"], ["argmax", "wti_cushing_2026_max_day", "wti_cushing_2026"], ["mean", "brent_2019_usd", "brent_2019"], ["mean", "brent_2020_usd", "brent_2020"], ["mean", "brent_2021_usd", "brent_2021"], ["mean", "brent_2022_usd", "brent_2022"], ["mean", "brent_2023_usd", "brent_2023"], ["mean", "brent_2024_usd", "brent_2024"], ["mean", "brent_2025_usd", "brent_2025"], ["mean", "brent_2026_usd", "brent_2026"], ["pct", "brent_26_vs_25_pct", "brent_2026_usd", "brent_2025_usd"], ["max", "brent_2026_max", "brent_2026"], ["argmax", "brent_2026_max_day", "brent_2026"]]
EXPECTED = {"wti_cushing_2019_usd": 56.722259414225945, "wti_cushing_2020_usd": 38.58851694915254, "wti_cushing_2021_usd": 67.8156170212766, "wti_cushing_2022_usd": 96.1008510638298, "wti_cushing_2023_usd": 77.9002575107296, "wti_cushing_2024_usd": 76.99517094017094, "wti_cushing_2025_usd": 65.93672413793104, "wti_cushing_2026_usd": 87.13000000000001, "wti_cushing_26_vs_25_pct": 32.14183922412555, "wti_cushing_2026_max": 114.58, "wti_cushing_2026_max_day": "2026-04-07", "brent_2019_usd": 64.07128099173553, "brent_2020_usd": 41.37661087866109, "brent_2021_usd": 70.60705882352941, "brent_2022_usd": 102.16742616033756, "brent_2023_usd": 82.72814345991561, "brent_2024_usd": 80.90067510548523, "brent_2025_usd": 69.59189075630252, "brent_2026_usd": 96.35865546218487, "brent_26_vs_25_pct": 38.46247661184323, "brent_2026_max": 138.21, "brent_2026_max_day": "2026-04-07"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q51.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
