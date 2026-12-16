"""Reprint the figures of question q597 of chain 920 from q597.csv alone.

Which part of California's grid uses the most power at its winter peak, against its summer peak?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q597.py [q597.csv]
"""
import csv, os, sys

SPEC = [["max", "pge_winter_peak_mw", "pge_winter"], ["max", "pge_summer_peak_mw", "pge_summer"], ["share", "pge_winter_over_summer_pct", "pge_winter_peak_mw", "pge_summer_peak_mw"], ["max", "sce_winter_peak_mw", "sce_winter"], ["max", "sce_summer_peak_mw", "sce_summer"], ["share", "sce_winter_over_summer_pct", "sce_winter_peak_mw", "sce_summer_peak_mw"], ["max", "sdge_winter_peak_mw", "sdge_winter"], ["max", "sdge_summer_peak_mw", "sdge_summer"], ["share", "sdge_winter_over_summer_pct", "sdge_winter_peak_mw", "sdge_summer_peak_mw"], ["max", "mwd_winter_peak_mw", "mwd_winter"], ["max", "mwd_summer_peak_mw", "mwd_summer"], ["share", "mwd_winter_over_summer_pct", "mwd_winter_peak_mw", "mwd_summer_peak_mw"], ["max", "vea_winter_peak_mw", "vea_winter"], ["max", "vea_summer_peak_mw", "vea_summer"], ["share", "vea_winter_over_summer_pct", "vea_winter_peak_mw", "vea_summer_peak_mw"], ["max", "system_winter_peak_mw", "system_winter"], ["max", "system_summer_peak_mw", "system_summer"], ["share", "system_winter_over_summer_pct", "system_winter_peak_mw", "system_summer_peak_mw"]]
EXPECTED = {"pge_winter_peak_mw": 13707.0, "pge_summer_peak_mw": 18875.0, "pge_winter_over_summer_pct": 72.61986754966887, "sce_winter_peak_mw": 16569.0, "sce_summer_peak_mw": 21966.0, "sce_winter_over_summer_pct": 75.4302103250478, "sdge_winter_peak_mw": 3195.0, "sdge_summer_peak_mw": 4022.0, "sdge_winter_over_summer_pct": 79.43809050223769, "mwd_winter_peak_mw": 167.0, "mwd_summer_peak_mw": 290.0, "mwd_winter_over_summer_pct": 57.58620689655173, "vea_winter_peak_mw": 124.0, "vea_summer_peak_mw": 148.0, "vea_winter_over_summer_pct": 83.78378378378379, "system_winter_peak_mw": 31086.0, "system_summer_peak_mw": 43921.0, "system_winter_over_summer_pct": 70.77707702465791}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q597.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
