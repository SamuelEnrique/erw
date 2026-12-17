"""Reprint the figures of question q380 of chain 920 from q380.csv alone.

How much of Germany's electricity came from wind and sun in 2026, against the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q380.py [q380.csv]
"""
import csv, os, sys

SPEC = [["sum", "de_2015", "de2015"], ["sum", "de_ws_2015", "dews2015"], ["share", "de_share_2015", "de_ws_2015", "de_2015"], ["sum", "us_2015", "us2015"], ["sum", "us_ws_2015", "usws2015"], ["share", "us_share_2015", "us_ws_2015", "us_2015"], ["sum", "de_2025", "de2025"], ["sum", "de_ws_2025", "dews2025"], ["share", "de_share_2025", "de_ws_2025", "de_2025"], ["sum", "us_2025", "us2025"], ["sum", "us_ws_2025", "usws2025"], ["share", "us_share_2025", "us_ws_2025", "us_2025"], ["sum", "de_2026", "de2026"], ["sum", "de_ws_2026", "dews2026"], ["share", "de_share_2026", "de_ws_2026", "de_2026"], ["sum", "us_2026", "us2026"], ["sum", "us_ws_2026", "usws2026"], ["share", "us_share_2026", "us_ws_2026", "us_2026"]]
EXPECTED = {"de_2015": 368218973.43, "de_ws_2015": 83559741.07, "de_share_2015": 22.69294824534213, "us_2015": 3152233386.27, "us_ws_2015": 165287735.81, "us_share_2015": 5.243511997872181, "de_2025": 320333481.76, "de_ws_2025": 154218425.98, "de_share_2025": 48.14308673969442, "us_2025": 3444883234.15, "us_ws_2025": 650742361.79, "us_share_2025": 18.89011375883589, "de_2026": 342439873.32, "de_ws_2026": 174840758.41, "de_share_2026": 51.05735985558447, "us_2026": 3551074042.75, "us_ws_2026": 738442666.21, "us_share_2026": 20.794910422035016}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q380.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
