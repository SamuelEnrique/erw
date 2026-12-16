"""Reprint the figures of question q466 of chain 920 from q466.csv alone.

What does California pay to keep power in reserve now, against three years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q466.py [q466.csv]
"""
import csv, os, sys

SPEC = [["mean", "nr_2023", "nr_2023"], ["count", "nr_hours_2023", "nr_2023"], ["mean", "nr_2024", "nr_2024"], ["count", "nr_hours_2024", "nr_2024"], ["mean", "nr_2025", "nr_2025"], ["count", "nr_hours_2025", "nr_2025"], ["mean", "nr_2026", "nr_2026"], ["count", "nr_hours_2026", "nr_2026"], ["mean", "rd_2023", "rd_2023"], ["count", "rd_hours_2023", "rd_2023"], ["mean", "rd_2024", "rd_2024"], ["count", "rd_hours_2024", "rd_2024"], ["mean", "rd_2025", "rd_2025"], ["count", "rd_hours_2025", "rd_2025"], ["mean", "rd_2026", "rd_2026"], ["count", "rd_hours_2026", "rd_2026"], ["mean", "ru_2023", "ru_2023"], ["count", "ru_hours_2023", "ru_2023"], ["mean", "ru_2024", "ru_2024"], ["count", "ru_hours_2024", "ru_2024"], ["mean", "ru_2025", "ru_2025"], ["count", "ru_hours_2025", "ru_2025"], ["mean", "ru_2026", "ru_2026"], ["count", "ru_hours_2026", "ru_2026"], ["mean", "sr_2023", "sr_2023"], ["count", "sr_hours_2023", "sr_2023"], ["mean", "sr_2024", "sr_2024"], ["count", "sr_hours_2024", "sr_2024"], ["mean", "sr_2025", "sr_2025"], ["count", "sr_hours_2025", "sr_2025"], ["mean", "sr_2026", "sr_2026"], ["count", "sr_hours_2026", "sr_2026"], ["pct", "ru_2026_on_2023", "ru_2026", "ru_2023"], ["pct", "sr_2026_on_2023", "sr_2026", "sr_2023"]]
EXPECTED = {"nr_2023": 3.9459895152505444, "nr_hours_2023": 3672.0, "nr_2024": 2.347704994553377, "nr_hours_2024": 3672.0, "nr_2025": 0.7974915332244009, "nr_hours_2025": 3672.0, "nr_2026": 1.9902497739651417, "nr_hours_2026": 3672.0, "rd_2023": 5.521078265250544, "rd_hours_2023": 3672.0, "rd_2024": 5.33237315087146, "rd_hours_2024": 3672.0, "rd_2025": 3.7751236383442266, "rd_hours_2025": 3672.0, "rd_2026": 3.071627216775599, "rd_hours_2026": 3672.0, "ru_2023": 5.747463828976035, "ru_hours_2023": 3672.0, "ru_2024": 3.2695867347494554, "ru_hours_2024": 3672.0, "ru_2025": 1.7943293464052288, "ru_hours_2025": 3672.0, "ru_2026": 4.181851887254902, "ru_hours_2026": 3672.0, "sr_2023": 4.252199128540305, "sr_hours_2023": 3672.0, "sr_2024": 2.4017331944444447, "sr_hours_2024": 3672.0, "sr_2025": 0.8160655964052288, "sr_hours_2025": 3672.0, "sr_2026": 2.0342157080610024, "sr_hours_2026": 3672.0, "ru_2026_on_2023": -27.24004862506566, "sr_2026_on_2023": -52.160854970136164}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q466.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
