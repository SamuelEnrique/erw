"""Reprint the figures of question q626 of chain 920 from q626.csv alone.

How much power did the Northwest's federal grid send to its neighbours this November, against last November?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q626.py [q626.csv]
"""
import csv, os, sys

SPEC = [["mean", "sep_2020_mw", "s2020"], ["mean", "sep_2021_mw", "s2021"], ["mean", "sep_2022_mw", "s2022"], ["mean", "sep_2023_mw", "s2023"], ["mean", "sep_2024_mw", "s2024"], ["mean", "sep_2025_mw", "s2025"], ["mean", "sep_2026_mw", "s2026"], ["pct", "sep_pct_2026_on_2025", "sep_2026_mw", "sep_2025_mw"], ["mean", "sep_hydro_2026_mw", "h2026"], ["mean", "sep_hydro_2025_mw", "h2025"], ["count", "oct_2026_hours", "o26"], ["mean", "oct_2026_mw", "o26"]]
EXPECTED = {"sep_2020_mw": 3608.7705583333336, "sep_2021_mw": 2503.8271194444446, "sep_2022_mw": 3281.2077222222224, "sep_2023_mw": 1849.2940041666666, "sep_2024_mw": 1907.0699208333335, "sep_2025_mw": 1491.3422777777778, "sep_2026_mw": 888.2725763888889, "sep_pct_2026_on_2025": -40.43804768195214, "sep_hydro_2026_mw": 4457.627305980528, "sep_hydro_2025_mw": 4754.499884722222, "oct_2026_hours": 535.0, "oct_2026_mw": 332.3744093457944}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q626.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
