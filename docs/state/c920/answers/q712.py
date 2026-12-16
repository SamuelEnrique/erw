"""Reprint the figures of question q712 of chain 920 from q712.csv alone.

How much of the price of power at the hubs was paid for crowded wires in December, against July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q712.py [q712.csv]
"""
import csv, os, sys

SPEC = [["count", "hours_SPPNORTH_HUB_202507", "cg_SPPNORTH_HUB_202507"], ["mean", "mean_cong_SPPNORTH_HUB_202507", "cg_SPPNORTH_HUB_202507"], ["mean", "mean_lmp_SPPNORTH_HUB_202507", "lmp_SPPNORTH_HUB_202507"], ["count", "hours_SPPNORTH_HUB_202512", "cg_SPPNORTH_HUB_202512"], ["mean", "mean_cong_SPPNORTH_HUB_202512", "cg_SPPNORTH_HUB_202512"], ["mean", "mean_lmp_SPPNORTH_HUB_202512", "lmp_SPPNORTH_HUB_202512"], ["count", "hours_SPPSOUTH_HUB_202507", "cg_SPPSOUTH_HUB_202507"], ["mean", "mean_cong_SPPSOUTH_HUB_202507", "cg_SPPSOUTH_HUB_202507"], ["mean", "mean_lmp_SPPSOUTH_HUB_202507", "lmp_SPPSOUTH_HUB_202507"], ["count", "hours_SPPSOUTH_HUB_202512", "cg_SPPSOUTH_HUB_202512"], ["mean", "mean_cong_SPPSOUTH_HUB_202512", "cg_SPPSOUTH_HUB_202512"], ["mean", "mean_lmp_SPPSOUTH_HUB_202512", "lmp_SPPSOUTH_HUB_202512"], ["count", "hours_TH_NP15_GEN-APND_202507", "cg_TH_NP15_GEN-APND_202507"], ["mean", "mean_cong_TH_NP15_GEN-APND_202507", "cg_TH_NP15_GEN-APND_202507"], ["mean", "mean_lmp_TH_NP15_GEN-APND_202507", "lmp_TH_NP15_GEN-APND_202507"], ["count", "hours_TH_NP15_GEN-APND_202512", "cg_TH_NP15_GEN-APND_202512"], ["mean", "mean_cong_TH_NP15_GEN-APND_202512", "cg_TH_NP15_GEN-APND_202512"], ["mean", "mean_lmp_TH_NP15_GEN-APND_202512", "lmp_TH_NP15_GEN-APND_202512"], ["count", "hours_TH_SP15_GEN-APND_202507", "cg_TH_SP15_GEN-APND_202507"], ["mean", "mean_cong_TH_SP15_GEN-APND_202507", "cg_TH_SP15_GEN-APND_202507"], ["mean", "mean_lmp_TH_SP15_GEN-APND_202507", "lmp_TH_SP15_GEN-APND_202507"], ["count", "hours_TH_SP15_GEN-APND_202512", "cg_TH_SP15_GEN-APND_202512"], ["mean", "mean_cong_TH_SP15_GEN-APND_202512", "cg_TH_SP15_GEN-APND_202512"], ["mean", "mean_lmp_TH_SP15_GEN-APND_202512", "lmp_TH_SP15_GEN-APND_202512"], ["count", "hours_TH_ZP26_GEN-APND_202507", "cg_TH_ZP26_GEN-APND_202507"], ["mean", "mean_cong_TH_ZP26_GEN-APND_202507", "cg_TH_ZP26_GEN-APND_202507"], ["mean", "mean_lmp_TH_ZP26_GEN-APND_202507", "lmp_TH_ZP26_GEN-APND_202507"], ["count", "hours_TH_ZP26_GEN-APND_202512", "cg_TH_ZP26_GEN-APND_202512"], ["mean", "mean_cong_TH_ZP26_GEN-APND_202512", "cg_TH_ZP26_GEN-APND_202512"], ["mean", "mean_lmp_TH_ZP26_GEN-APND_202512", "lmp_TH_ZP26_GEN-APND_202512"]]
EXPECTED = {"hours_SPPNORTH_HUB_202507": 744.0, "mean_cong_SPPNORTH_HUB_202507": 0.6817872311827957, "mean_lmp_SPPNORTH_HUB_202507": 37.31248225806451, "hours_SPPNORTH_HUB_202512": 744.0, "mean_cong_SPPNORTH_HUB_202512": 0.13445013440860215, "mean_lmp_SPPNORTH_HUB_202512": 29.80260887096774, "hours_SPPSOUTH_HUB_202507": 744.0, "mean_cong_SPPSOUTH_HUB_202507": -0.23595994623655916, "mean_lmp_SPPSOUTH_HUB_202507": 35.73068844086021, "hours_SPPSOUTH_HUB_202512": 744.0, "mean_cong_SPPSOUTH_HUB_202512": -3.647527822580645, "mean_lmp_SPPSOUTH_HUB_202512": 25.62593817204301, "hours_TH_NP15_GEN-APND_202507": 744.0, "mean_cong_TH_NP15_GEN-APND_202507": -0.2707374731182796, "mean_lmp_TH_NP15_GEN-APND_202507": 37.77141985215054, "hours_TH_NP15_GEN-APND_202512": 744.0, "mean_cong_TH_NP15_GEN-APND_202512": 0.5172652284946236, "mean_lmp_TH_NP15_GEN-APND_202512": 40.67597033602151, "hours_TH_SP15_GEN-APND_202507": 744.0, "mean_cong_TH_SP15_GEN-APND_202507": -1.6497949596774193, "mean_lmp_TH_SP15_GEN-APND_202507": 35.793275389784945, "hours_TH_SP15_GEN-APND_202512": 744.0, "mean_cong_TH_SP15_GEN-APND_202512": -1.7147559139784945, "mean_lmp_TH_SP15_GEN-APND_202512": 36.64383680107527, "hours_TH_ZP26_GEN-APND_202507": 744.0, "mean_cong_TH_ZP26_GEN-APND_202507": -3.1096810215053763, "mean_lmp_TH_ZP26_GEN-APND_202507": 33.873377862903226, "hours_TH_ZP26_GEN-APND_202512": 744.0, "mean_cong_TH_ZP26_GEN-APND_202512": -0.8471515188172042, "mean_lmp_TH_ZP26_GEN-APND_202512": 37.78642951612903}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q712.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
