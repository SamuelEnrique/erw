"""Reprint the figures of question q27 of chain 920 from q27.csv alone.

Were there more hours this year when power in Texas was free or cost less than nothing?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q27.py [q27.csv]
"""
import csv, os, sys

SPEC = [["sum", "HB_WEST_2019", "HB_WEST_2019"], ["sum", "HB_WEST_2020", "HB_WEST_2020"], ["sum", "HB_WEST_2021", "HB_WEST_2021"], ["sum", "HB_WEST_2022", "HB_WEST_2022"], ["sum", "HB_WEST_2023", "HB_WEST_2023"], ["sum", "HB_WEST_2024", "HB_WEST_2024"], ["sum", "HB_WEST_2025", "HB_WEST_2025"], ["sum", "HB_WEST_2026", "HB_WEST_2026"], ["sum", "HB_HOUSTON_2019", "HB_HOUSTON_2019"], ["sum", "HB_HOUSTON_2020", "HB_HOUSTON_2020"], ["sum", "HB_HOUSTON_2021", "HB_HOUSTON_2021"], ["sum", "HB_HOUSTON_2022", "HB_HOUSTON_2022"], ["sum", "HB_HOUSTON_2023", "HB_HOUSTON_2023"], ["sum", "HB_HOUSTON_2024", "HB_HOUSTON_2024"], ["sum", "HB_HOUSTON_2025", "HB_HOUSTON_2025"], ["sum", "HB_HOUSTON_2026", "HB_HOUSTON_2026"]]
EXPECTED = {"HB_WEST_2019": 323.0, "HB_WEST_2020": 615.75, "HB_WEST_2021": 648.75, "HB_WEST_2022": 966.25, "HB_WEST_2023": 672.25, "HB_WEST_2024": 836.75, "HB_WEST_2025": 602.0, "HB_WEST_2026": 1021.75, "HB_HOUSTON_2019": 36.0, "HB_HOUSTON_2020": 75.75, "HB_HOUSTON_2021": 139.75, "HB_HOUSTON_2022": 67.5, "HB_HOUSTON_2023": 111.5, "HB_HOUSTON_2024": 115.5, "HB_HOUSTON_2025": 141.25, "HB_HOUSTON_2026": 127.5}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q27.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
