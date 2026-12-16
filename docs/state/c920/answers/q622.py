"""Reprint the figures of question q622 of chain 920 from q622.csv alone.

Do America's refineries make more diesel, against gasoline, in winter than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q622.py [q622.csv]
"""
import csv, os, sys

SPEC = [["sum", "w_d", "w_d"], ["sum", "w_g", "w_g"], ["ratio", "winter_ratio", "w_d", "w_g"], ["mean", "winter_distillate_kbd", "w_d"], ["sum", "s_d", "s_d"], ["sum", "s_g", "s_g"], ["ratio", "summer_ratio", "s_d", "s_g"], ["mean", "summer_distillate_kbd", "s_d"], ["argmax", "max_distillate_month", "d_all"], ["max", "max_distillate_kbd", "d_all"]]
EXPECTED = {"w_d": 15174.0, "w_g": 27352.0, "winter_ratio": 0.5547674758701374, "winter_distillate_kbd": 5058.0, "s_d": 15624.0, "s_g": 28998.0, "summer_ratio": 0.5387957790192427, "summer_distillate_kbd": 5208.0, "max_distillate_month": "2018-12", "max_distillate_kbd": 5576.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q622.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
