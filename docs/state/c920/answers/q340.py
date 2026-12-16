"""Reprint the figures of question q340 of chain 920 from q340.csv alone.

Has working from home narrowed the gap between weekdays and weekends on the grid since 2019?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q340.py [q340.csv]
"""
import csv, os, sys

SPEC = [["mean", "wk_2019", "wk2019"], ["mean", "we_2019", "we2019"], ["pct", "gap_2019", "we_2019", "wk_2019"], ["mean", "wk_2020", "wk2020"], ["mean", "we_2020", "we2020"], ["pct", "gap_2020", "we_2020", "wk_2020"], ["mean", "wk_2021", "wk2021"], ["mean", "we_2021", "we2021"], ["pct", "gap_2021", "we_2021", "wk_2021"], ["mean", "wk_2022", "wk2022"], ["mean", "we_2022", "we2022"], ["pct", "gap_2022", "we_2022", "wk_2022"], ["mean", "wk_2023", "wk2023"], ["mean", "we_2023", "we2023"], ["pct", "gap_2023", "we_2023", "wk_2023"], ["mean", "wk_2024", "wk2024"], ["mean", "we_2024", "we2024"], ["pct", "gap_2024", "we_2024", "wk_2024"], ["mean", "wk_2025", "wk2025"], ["mean", "we_2025", "we2025"], ["pct", "gap_2025", "we_2025", "wk_2025"]]
EXPECTED = {"wk_2019": 11224143.375478927, "we_2019": 10454803.721153846, "gap_2019": -6.854328464886117, "wk_2020": 10830109.152671756, "we_2020": 10172651.442307692, "gap_2020": -6.070647129183104, "wk_2021": 11187069.065134099, "we_2021": 10495391.788461538, "gap_2021": -6.1828283408767, "wk_2022": 11527554.35, "we_2022": 10903172.123809524, "gap_2022": -5.416432724869136, "wk_2023": 11363512.86923077, "we_2023": 10705550.514285713, "gap_2023": -5.790131647816721, "wk_2024": 11629432.251908397, "we_2024": 11049103.028846154, "gap_2024": -4.990176738567875, "wk_2025": 11973822.287356323, "we_2025": 11280196.057692308, "gap_2025": -5.79285555621153}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q340.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
