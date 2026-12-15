"""Reprint the figures of question q62 of chain 920 from q62.csv alone.

What happens to the grid at midnight on New Year's Eve: does use rise, fall or stay flat over the hours around it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q62.py [q62.csv]
"""
import csv, os, sys

SPEC = [["val", "nye_20_mw", "nye_20"], ["val", "nye_21_mw", "nye_21"], ["val", "nye_22_mw", "nye_22"], ["val", "nye_23_mw", "nye_23"], ["val", "nye_00_mw", "nye_00"], ["val", "nye_01_mw", "nye_01"], ["val", "nye_02_mw", "nye_02"], ["pct", "nye_midnight_change_pct", "nye_00_mw", "nye_23_mw"], ["mean", "dec_23_mean_mw", "dec_23"], ["mean", "dec_00_mean_mw", "dec_00"], ["pct", "dec_midnight_change_pct", "dec_00_mean_mw", "dec_23_mean_mw"], ["count", "dec_nights", "dec_00"]]
EXPECTED = {"nye_20_mw": 20282.0, "nye_21_mw": 19477.0, "nye_22_mw": 18779.0, "nye_23_mw": 18173.0, "nye_00_mw": 17570.0, "nye_01_mw": 17118.0, "nye_02_mw": 16746.0, "nye_midnight_change_pct": -3.3181092830022574, "dec_23_mean_mw": 17799.36842105263, "dec_00_mean_mw": 17085.736842105263, "dec_midnight_change_pct": -4.009308431996395, "dec_nights": 19.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q62.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
