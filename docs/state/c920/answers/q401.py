"""Reprint the figures of question q401 of chain 920 from q401.csv alone.

How full is Lake Powell going into this winter, against a year ago and against its fullest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q401.py [q401.csv]
"""
import csv, os, sys

SPEC = [["val", "af_913_newest", "n913"], ["val", "af_913_year_before", "y913"], ["val", "af_913_max", "m913"], ["pct", "change_913", "af_913_newest", "af_913_year_before"], ["share", "of_max_913", "af_913_newest", "af_913_max"], ["val", "af_914_newest", "n914"], ["val", "af_914_year_before", "y914"], ["val", "af_914_max", "m914"], ["pct", "change_914", "af_914_newest", "af_914_year_before"], ["share", "of_max_914", "af_914_newest", "af_914_max"], ["val", "af_915_newest", "n915"], ["val", "af_915_year_before", "y915"], ["val", "af_915_max", "m915"], ["pct", "change_915", "af_915_newest", "af_915_year_before"], ["share", "of_max_915", "af_915_newest", "af_915_max"], ["val", "af_917_newest", "n917"], ["val", "af_917_year_before", "y917"], ["val", "af_917_max", "m917"], ["pct", "change_917", "af_917_newest", "af_917_year_before"], ["share", "of_max_917", "af_917_newest", "af_917_max"]]
EXPECTED = {"af_913_newest": 139818.46, "af_913_year_before": 396160.01, "af_913_max": 831720.813, "change_913": -64.7065689442001, "of_max_913": 16.81074440059732, "af_914_newest": 109246.04, "af_914_year_before": 112357.8, "af_914_max": 120132.031, "change_914": -2.7695095489587818, "of_max_914": 90.9383110321343, "af_915_newest": 15767.97, "af_915_year_before": 16492.25, "af_915_max": 20097.0, "change_915": -4.391638496869743, "of_max_915": 78.45932228690849, "af_917_newest": 2441796.7, "af_917_year_before": 2994774.87, "af_917_max": 3913631.0, "change_917": -18.464765934141813, "of_max_917": 62.39210339452034}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q401.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
