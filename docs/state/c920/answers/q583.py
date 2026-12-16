"""Reprint the figures of question q583 of chain 920 from q583.csv alone.

How much hard coal did the European Union use last winter, against the same months ten years earlier?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q583.py [q583.csv]
"""
import csv, os, sys

SPEC = [["sum", "winter_t_2016_2017", "w2016"], ["sum", "winter_t_2017_2018", "w2017"], ["sum", "winter_t_2018_2019", "w2018"], ["sum", "winter_t_2019_2020", "w2019"], ["sum", "winter_t_2020_2021", "w2020"], ["sum", "winter_t_2021_2022", "w2021"], ["sum", "winter_t_2022_2023", "w2022"], ["sum", "winter_t_2023_2024", "w2023"], ["sum", "winter_t_2024_2025", "w2024"], ["sum", "winter_t_2025_2026", "w2025"], ["pct", "change_pct_2025_26_vs_2016_17", "winter_t_2025_2026", "winter_t_2016_2017"]]
EXPECTED = {"winter_t_2016_2017": 61338716.0, "winter_t_2017_2018": 56476774.0, "winter_t_2018_2019": 55215473.0, "winter_t_2019_2020": 39779993.0, "winter_t_2020_2021": 41342078.0, "winter_t_2021_2022": 44446203.0, "winter_t_2022_2023": 42388256.0, "winter_t_2023_2024": 29917296.0, "winter_t_2024_2025": 30910398.0, "winter_t_2025_2026": 28052640.0, "change_pct_2025_26_vs_2016_17": -54.26601365441037}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q583.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
