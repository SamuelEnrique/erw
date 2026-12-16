"""Reprint the figures of question q518 of chain 920 from q518.csv alone.

How much crude oil flows by pipeline from the middle of the country to the Gulf Coast, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q518.py [q518.csv]
"""
import csv, os, sys

SPEC = [["sum", "south_kbbl_2025", "south_2025"], ["sum", "south_kbbl_2015", "south_2015"], ["scale", "south_kbd_2025", "south_kbbl_2025", 0.0027397260273972603], ["scale", "south_kbd_2015", "south_kbbl_2015", 0.0027397260273972603], ["sum", "south_kbbl_jan_sep_2026", "south_js_2026"], ["sum", "south_kbbl_jan_sep_2025", "south_js_2025"], ["sum", "north_kbbl_2025", "north_2025"], ["sum", "north_kbbl_2015", "north_2015"], ["scale", "north_kbd_2025", "north_kbbl_2025", 0.0027397260273972603], ["scale", "north_kbd_2015", "north_kbbl_2015", 0.0027397260273972603], ["sum", "north_kbbl_jan_sep_2026", "north_js_2026"], ["sum", "north_kbbl_jan_sep_2025", "north_js_2025"]]
EXPECTED = {"south_kbbl_2025": 693829.0, "south_kbbl_2015": 331694.0, "south_kbd_2025": 1900.9013698630138, "south_kbd_2015": 908.7506849315068, "south_kbbl_jan_sep_2026": 491185.0, "south_kbbl_jan_sep_2025": 519089.0, "north_kbbl_2025": 258217.0, "north_kbbl_2015": 302907.0, "north_kbd_2025": 707.4438356164384, "north_kbd_2015": 829.8821917808219, "north_kbbl_jan_sep_2026": 202899.0, "north_kbbl_jan_sep_2025": 192426.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q518.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
