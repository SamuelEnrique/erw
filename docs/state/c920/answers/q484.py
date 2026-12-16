"""Reprint the figures of question q484 of chain 920 from q484.csv alone.

How much of America's oil comes from one basin in Texas and New Mexico, the Permian?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q484.py [q484.csv]
"""
import csv, os, sys

SPEC = [["count", "months_2026", "us_2026"], ["mean", "permian_kbd_2026", "permian_2026"], ["mean", "us_kbd_2026", "us_2026"], ["share", "share_pct_2026", "permian_kbd_2026", "us_kbd_2026"], ["count", "months_2016", "us_2016"], ["mean", "permian_kbd_2016", "permian_2016"], ["mean", "us_kbd_2016", "us_2016"], ["share", "share_pct_2016", "permian_kbd_2016", "us_kbd_2016"]]
EXPECTED = {"months_2026": 7.0, "permian_kbd_2026": 6747.586744428571, "us_kbd_2026": 13760.857142857143, "share_pct_2026": 49.0346398801985, "months_2016": 7.0, "permian_kbd_2016": 2007.5441034285716, "us_kbd_2016": 8927.857142857143, "share_pct_2016": 22.486292861828947}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q484.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
