"""Reprint the figures of question q682 of chain 920 from q682.csv alone.

How cold was the coldest hour of last winter where each grid's weather is measured, against the winter before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q682.py [q682.csv]
"""
import csv, os, sys

SPEC = [["val", "min_f_miso_w2526", "min_miso_w2526"], ["val", "min_f_spp_w2425", "min_spp_w2425"], ["val", "min_f_miso_w2425", "min_miso_w2425"], ["val", "min_f_spp_w2526", "min_spp_w2526"], ["val", "min_f_isone_w2526", "min_isone_w2526"], ["val", "min_f_pjm_w2526", "min_pjm_w2526"], ["val", "min_f_nyiso_w2526", "min_nyiso_w2526"], ["val", "min_f_pjm_w2425", "min_pjm_w2425"], ["val", "min_f_isone_w2425", "min_isone_w2425"], ["val", "min_f_nyiso_w2425", "min_nyiso_w2425"], ["val", "min_f_ercot_w2425", "min_ercot_w2425"], ["val", "min_f_ercot_w2526", "min_ercot_w2526"], ["val", "min_f_caiso_w2526", "min_caiso_w2526"], ["val", "min_f_caiso_w2425", "min_caiso_w2425"]]
EXPECTED = {"min_f_miso_w2526": -6.87, "min_f_spp_w2425": -4.7, "min_f_miso_w2425": -3.02, "min_f_spp_w2526": 0.41, "min_f_isone_w2526": 1.86, "min_f_pjm_w2526": 2.3, "min_f_nyiso_w2526": 3.5, "min_f_pjm_w2425": 4.39, "min_f_isone_w2425": 7.24, "min_f_nyiso_w2425": 9.54, "min_f_ercot_w2425": 20.26, "min_f_ercot_w2526": 20.68, "min_f_caiso_w2526": 43.1, "min_f_caiso_w2425": 43.87}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q682.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
