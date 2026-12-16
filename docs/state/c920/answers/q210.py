"""Reprint the figures of question q210 of chain 920 from q210.csv alone.

Did Americans burn more jet fuel this year than in 2019, before the pandemic?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q210.py [q210.csv]
"""
import csv, os, sys

SPEC = [["sum", "jet_2017", "j2017"], ["sum", "jet_2018", "j2018"], ["sum", "jet_2019", "j2019"], ["sum", "jet_2020", "j2020"], ["sum", "jet_2021", "j2021"], ["sum", "jet_2022", "j2022"], ["sum", "jet_2023", "j2023"], ["sum", "jet_2024", "j2024"], ["sum", "jet_2025", "j2025"], ["sum", "jet_2026", "j2026"], ["pct", "pct_2019", "jet_2026", "jet_2019"], ["pct", "pct_2025", "jet_2026", "jet_2025"], ["pct", "pct_2020_2019", "jet_2020", "jet_2019"]]
EXPECTED = {"jet_2017": 351307.0, "jet_2018": 357790.0, "jet_2019": 367232.0, "jet_2020": 234192.0, "jet_2021": 269275.0, "jet_2022": 326785.0, "jet_2023": 346741.0, "jet_2024": 357064.0, "jet_2025": 367766.0, "jet_2026": 369023.0, "pct_2019": 0.48770259672359373, "pct_2025": 0.3417934229917874, "pct_2020_2019": -36.22777971418613}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q210.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
