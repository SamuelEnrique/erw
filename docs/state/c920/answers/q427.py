"""Reprint the figures of question q427 of chain 920 from q427.csv alone.

On how many days this year did Portugal make all the electricity it used from renewables?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q427.py [q427.csv]
"""
import csv, os, sys

SPEC = [["count", "days_2020", "ok2020"], ["count", "full_days_2020", "l2020"], ["sum", "ren_2020", "r2020"], ["sum", "load_2020", "l2020"], ["share", "share_2020", "ren_2020", "load_2020"], ["count", "days_2021", "ok2021"], ["count", "full_days_2021", "l2021"], ["sum", "ren_2021", "r2021"], ["sum", "load_2021", "l2021"], ["share", "share_2021", "ren_2021", "load_2021"], ["count", "days_2022", "ok2022"], ["count", "full_days_2022", "l2022"], ["sum", "ren_2022", "r2022"], ["sum", "load_2022", "l2022"], ["share", "share_2022", "ren_2022", "load_2022"], ["count", "days_2023", "ok2023"], ["count", "full_days_2023", "l2023"], ["sum", "ren_2023", "r2023"], ["sum", "load_2023", "l2023"], ["share", "share_2023", "ren_2023", "load_2023"], ["count", "days_2024", "ok2024"], ["count", "full_days_2024", "l2024"], ["sum", "ren_2024", "r2024"], ["sum", "load_2024", "l2024"], ["share", "share_2024", "ren_2024", "load_2024"], ["count", "days_2025", "ok2025"], ["count", "full_days_2025", "l2025"], ["sum", "ren_2025", "r2025"], ["sum", "load_2025", "l2025"], ["share", "share_2025", "ren_2025", "load_2025"], ["count", "days_2026", "ok2026"], ["count", "full_days_2026", "l2026"], ["sum", "ren_2026", "r2026"], ["sum", "load_2026", "l2026"], ["share", "share_2026", "ren_2026", "load_2026"], ["count", "days_2025_same", "oks2025"], ["count", "days_all", "okall"]]
EXPECTED = {"days_2020": 3.0, "full_days_2020": 366.0, "ren_2020": 27101328.4, "load_2020": 48809352.0, "share_2020": 55.52486826704849, "days_2021": 13.0, "full_days_2021": 365.0, "ren_2021": 27864000.2, "load_2021": 49469726.3, "share_2021": 56.32535751466246, "days_2022": 7.0, "full_days_2022": 365.0, "ren_2022": 24224078.2, "load_2022": 50308200.6, "share_2022": 48.151350895265374, "days_2023": 12.0, "full_days_2023": 365.0, "ren_2023": 29286921.2, "load_2023": 50703111.4, "share_2023": 57.76158581068853, "days_2024": 23.0, "full_days_2024": 366.0, "ren_2024": 34222578.9, "load_2024": 51406588.1, "share_2024": 66.57236001235414, "days_2025": 17.0, "full_days_2025": 365.0, "ren_2025": 34704752.8, "load_2025": 53036063.7, "share_2025": 65.43613982423058, "days_2026": 1.0, "full_days_2026": 294.0, "ren_2026": 25863062.7, "load_2026": 43415889.6, "share_2026": 59.570500428027614, "days_2025_same": 16.0, "days_all": 76.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q427.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
