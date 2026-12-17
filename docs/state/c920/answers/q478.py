"""Reprint the figures of question q478 of chain 920 from q478.csv alone.

How much of the country's new solar follows the sun across the sky, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q478.py [q478.csv]
"""
import csv, os, sys

SPEC = [["sum", "mw_all_2015", "all_2015"], ["sum", "mw_track_2015", "track_2015"], ["share", "track_share_2015", "mw_track_2015", "mw_all_2015"], ["sum", "mw_all_2020", "all_2020"], ["sum", "mw_track_2020", "track_2020"], ["share", "track_share_2020", "mw_track_2020", "mw_all_2020"], ["sum", "mw_all_2025", "all_2025"], ["sum", "mw_track_2025", "track_2025"], ["share", "track_share_2025", "mw_track_2025", "mw_all_2025"]]
EXPECTED = {"mw_all_2015": 3548.8, "mw_track_2015": 2116.7, "track_share_2015": 59.64551397655544, "mw_all_2020": 10650.7, "mw_track_2020": 8936.6, "track_share_2020": 83.90622212624523, "mw_all_2025": 29644.6, "mw_track_2025": 26981.7, "track_share_2025": 91.01725103391513}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q478.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
