"""Reprint the figures of question q205 of chain 920 from q205.csv alone.

How many times more do homes pay for natural gas than power plants do?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q205.py [q205.csv]
"""
import csv, os, sys

SPEC = [["mean", "res_2026", "res26"], ["mean", "res_2025", "res25"], ["mean", "com_2026", "com26"], ["mean", "com_2025", "com25"], ["mean", "ind_2026", "ind26"], ["mean", "ind_2025", "ind25"], ["mean", "pow_2026", "pow26"], ["mean", "pow_2025", "pow25"], ["ratio", "res_over_pow_2026", "res_2026", "pow_2026"], ["ratio", "res_over_ind_2026", "res_2026", "ind_2026"], ["ratio", "res_over_pow_2025", "res_2025", "pow_2025"], ["ratio", "res_over_ind_2025", "res_2025", "ind_2025"], ["val", "res_01", "res_01"], ["val", "pow_01", "pow_01"], ["ratio", "ratio_01", "res_01", "pow_01"], ["val", "res_02", "res_02"], ["val", "pow_02", "pow_02"], ["ratio", "ratio_02", "res_02", "pow_02"], ["val", "res_03", "res_03"], ["val", "pow_03", "pow_03"], ["ratio", "ratio_03", "res_03", "pow_03"], ["val", "res_04", "res_04"], ["val", "pow_04", "pow_04"], ["ratio", "ratio_04", "res_04", "pow_04"], ["val", "res_05", "res_05"], ["val", "pow_05", "pow_05"], ["ratio", "ratio_05", "res_05", "pow_05"], ["val", "res_06", "res_06"], ["val", "pow_06", "pow_06"], ["ratio", "ratio_06", "res_06", "pow_06"], ["val", "res_07", "res_07"], ["val", "pow_07", "pow_07"], ["ratio", "ratio_07", "res_07", "pow_07"], ["mean", "gate_2026", "gate26"]]
EXPECTED = {"res_2026": 19.054285714285715, "res_2025": 18.63083333333333, "com_2026": 12.282857142857143, "com_2025": 11.435, "ind_2026": 5.547142857142857, "ind_2025": 5.1725, "pow_2026": 4.68, "pow_2025": 4.064166666666667, "res_over_pow_2026": 4.071428571428572, "res_over_ind_2026": 3.4349729590522795, "res_over_pow_2025": 4.584170596678285, "res_over_ind_2025": 3.6019010794264537, "res_01": 13.96, "pow_01": 10.5, "ratio_01": 1.3295238095238096, "res_02": 14.95, "pow_02": 6.57, "ratio_02": 2.2754946727549465, "res_03": 16.16, "pow_03": 3.22, "ratio_03": 5.0186335403726705, "res_04": 18.04, "pow_04": 2.87, "ratio_04": 6.285714285714286, "res_05": 19.73, "pow_05": 2.84, "ratio_05": 6.94718309859155, "res_06": 24.09, "pow_06": 3.28, "ratio_06": 7.344512195121951, "res_07": 26.45, "pow_07": 3.48, "ratio_07": 7.600574712643678, "gate_2026": 5.367142857142857}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q205.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
