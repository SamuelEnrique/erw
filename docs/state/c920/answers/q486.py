"""Reprint the figures of question q486 of chain 920 from q486.csv alone.

How much of what the country counts as oil is natural gas liquids, against 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q486.py [q486.csv]
"""
import csv, os, sys

SPEC = [["mean", "ngl_kbd_2010", "ngl_2010"], ["mean", "ngl_kbd_2025", "ngl_2025"], ["mean", "crude_kbd_2025", "crude_2025"], ["sum", "ngl_sum_2025", "ngl_2025"], ["sum", "both_sum_2025", "both_2025"], ["share", "ngl_share_pct_2025", "ngl_sum_2025", "both_sum_2025"], ["mean", "ngl_kbd_2015", "ngl_2015"], ["mean", "crude_kbd_2015", "crude_2015"], ["sum", "ngl_sum_2015", "ngl_2015"], ["sum", "both_sum_2015", "both_2015"], ["share", "ngl_share_pct_2015", "ngl_sum_2015", "both_sum_2015"], ["ratio", "ngl_x_2010", "ngl_kbd_2025", "ngl_kbd_2010"]]
EXPECTED = {"ngl_kbd_2010": 2074.0, "ngl_kbd_2025": 7512.916666666667, "crude_kbd_2025": 13660.0, "ngl_sum_2025": 90155.0, "both_sum_2025": 254075.0, "ngl_share_pct_2025": 35.48361704221195, "ngl_kbd_2015": 3341.6666666666665, "crude_kbd_2015": 9434.083333333334, "ngl_sum_2015": 40100.0, "both_sum_2015": 153309.0, "ngl_share_pct_2015": 26.156324808067367, "ngl_x_2010": 3.622428479588557}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q486.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
