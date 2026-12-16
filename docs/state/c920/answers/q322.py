"""Reprint the figures of question q322 of chain 920 from q322.csv alone.

Was last winter's busiest day the busiest winter day the lower 48 has had?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q322.py [q322.csv]
"""
import csv, os, sys

SPEC = [["max", "wmax_2019", "w2019"], ["argmax", "wmax_at_2019", "w2019"], ["count", "wn_2019", "w2019"], ["max", "wmax_2020", "w2020"], ["argmax", "wmax_at_2020", "w2020"], ["count", "wn_2020", "w2020"], ["max", "wmax_2021", "w2021"], ["argmax", "wmax_at_2021", "w2021"], ["count", "wn_2021", "w2021"], ["max", "wmax_2022", "w2022"], ["argmax", "wmax_at_2022", "w2022"], ["count", "wn_2022", "w2022"], ["max", "wmax_2023", "w2023"], ["argmax", "wmax_at_2023", "w2023"], ["count", "wn_2023", "w2023"], ["max", "wmax_2024", "w2024"], ["argmax", "wmax_at_2024", "w2024"], ["count", "wn_2024", "w2024"], ["max", "wmax_2025", "w2025"], ["argmax", "wmax_at_2025", "w2025"], ["count", "wn_2025", "w2025"], ["max", "wmax_2026", "w2026"], ["argmax", "wmax_at_2026", "w2026"], ["count", "wn_2026", "w2026"], ["max", "smax_2019", "s2019"], ["argmax", "smax_at_2019", "s2019"], ["max", "smax_2020", "s2020"], ["argmax", "smax_at_2020", "s2020"], ["max", "smax_2021", "s2021"], ["argmax", "smax_at_2021", "s2021"], ["max", "smax_2022", "s2022"], ["argmax", "smax_at_2022", "s2022"], ["max", "smax_2023", "s2023"], ["argmax", "smax_at_2023", "s2023"], ["max", "smax_2024", "s2024"], ["argmax", "smax_at_2024", "s2024"], ["max", "smax_2025", "s2025"], ["argmax", "smax_at_2025", "s2025"], ["max", "smax_2026", "s2026"], ["argmax", "smax_at_2026", "s2026"], ["pct", "w2026_vs_s2025", "wmax_2026", "smax_2025"], ["pct", "w2026_vs_w2025", "wmax_2026", "wmax_2025"]]
EXPECTED = {"wmax_2019": 12950136.0, "wmax_at_2019": "2019-01-30", "wn_2019": 59.0, "wmax_2020": 12171086.0, "wmax_at_2020": "2020-01-21", "wn_2020": 91.0, "wmax_2021": 12611260.0, "wmax_at_2021": "2021-02-15", "wn_2021": 90.0, "wmax_2022": 13026840.0, "wmax_at_2022": "2022-01-21", "wn_2022": 90.0, "wmax_2023": 14024834.0, "wmax_at_2023": "2022-12-24", "wn_2023": 90.0, "wmax_2024": 14282931.0, "wmax_at_2024": "2024-01-17", "wn_2024": 91.0, "wmax_2025": 15145540.0, "wmax_at_2025": "2025-01-21", "wn_2025": 90.0, "wmax_2026": 14499670.0, "wmax_at_2026": "2026-01-27", "wn_2026": 90.0, "smax_2019": 14183758.0, "smax_at_2019": "2019-07-19", "smax_2020": 13690970.0, "smax_at_2020": "2020-07-20", "smax_2021": 14192700.0, "smax_at_2021": "2021-08-12", "smax_2022": 14798640.0, "smax_at_2022": "2022-07-20", "smax_2023": 14768579.0, "smax_at_2023": "2023-07-27", "smax_2024": 14842467.0, "smax_at_2024": "2024-07-15", "smax_2025": 15349589.0, "smax_at_2025": "2025-07-29", "smax_2026": 15289292.0, "smax_at_2026": "2026-07-02", "w2026_vs_s2025": -5.537079852756966, "w2026_vs_w2025": -4.264423718137489}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q322.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
