"""Reprint the figures of question q216 of chain 920 from q216.csv alone.

Which part of the grid leans most on power from its neighbours?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q216.py [q216.csv]
"""
import csv, os, sys

SPEC = [["sum", "CAL_ti", "CAL_ti"], ["sum", "CAL_d", "CAL_d"], ["share", "CAL_ti_share", "CAL_ti", "CAL_d"], ["count", "CAL_days", "CAL_d"], ["sum", "CAR_ti", "CAR_ti"], ["sum", "CAR_d", "CAR_d"], ["share", "CAR_ti_share", "CAR_ti", "CAR_d"], ["count", "CAR_days", "CAR_d"], ["sum", "CENT_ti", "CENT_ti"], ["sum", "CENT_d", "CENT_d"], ["share", "CENT_ti_share", "CENT_ti", "CENT_d"], ["count", "CENT_days", "CENT_d"], ["sum", "FLA_ti", "FLA_ti"], ["sum", "FLA_d", "FLA_d"], ["share", "FLA_ti_share", "FLA_ti", "FLA_d"], ["count", "FLA_days", "FLA_d"], ["sum", "MIDA_ti", "MIDA_ti"], ["sum", "MIDA_d", "MIDA_d"], ["share", "MIDA_ti_share", "MIDA_ti", "MIDA_d"], ["count", "MIDA_days", "MIDA_d"], ["sum", "MIDW_ti", "MIDW_ti"], ["sum", "MIDW_d", "MIDW_d"], ["share", "MIDW_ti_share", "MIDW_ti", "MIDW_d"], ["count", "MIDW_days", "MIDW_d"], ["sum", "NE_ti", "NE_ti"], ["sum", "NE_d", "NE_d"], ["share", "NE_ti_share", "NE_ti", "NE_d"], ["count", "NE_days", "NE_d"], ["sum", "NW_ti", "NW_ti"], ["sum", "NW_d", "NW_d"], ["share", "NW_ti_share", "NW_ti", "NW_d"], ["count", "NW_days", "NW_d"], ["sum", "NY_ti", "NY_ti"], ["sum", "NY_d", "NY_d"], ["share", "NY_ti_share", "NY_ti", "NY_d"], ["count", "NY_days", "NY_d"], ["sum", "SE_ti", "SE_ti"], ["sum", "SE_d", "SE_d"], ["share", "SE_ti_share", "SE_ti", "SE_d"], ["count", "SE_days", "SE_d"], ["sum", "SW_ti", "SW_ti"], ["sum", "SW_d", "SW_d"], ["share", "SW_ti_share", "SW_ti", "SW_d"], ["count", "SW_days", "SW_d"], ["sum", "TEN_ti", "TEN_ti"], ["sum", "TEN_d", "TEN_d"], ["share", "TEN_ti_share", "TEN_ti", "TEN_d"], ["count", "TEN_days", "TEN_d"], ["sum", "TEX_ti", "TEX_ti"], ["sum", "TEX_d", "TEX_d"], ["share", "TEX_ti_share", "TEX_ti", "TEX_d"], ["count", "TEX_days", "TEX_d"]]
EXPECTED = {"CAL_ti": -43588150.0, "CAL_d": 270765415.0, "CAL_ti_share": -16.098123166874913, "CAL_days": 344.0, "CAR_ti": -3911339.0, "CAR_d": 221191261.0, "CAR_ti_share": -1.768306298502453, "CAR_days": 343.0, "CENT_ti": 6054269.0, "CENT_d": 294208268.0, "CENT_ti_share": 2.057817423404294, "CENT_days": 344.0, "FLA_ti": -3263750.0, "FLA_d": 260436251.0, "FLA_ti_share": -1.2531857556189443, "FLA_days": 344.0, "MIDA_ti": 8962556.0, "MIDA_d": 809850704.0, "MIDA_ti_share": 1.106692376228397, "MIDA_days": 342.0, "MIDW_ti": -21428424.0, "MIDW_d": 697693682.0, "MIDW_ti_share": -3.0713226381201486, "MIDW_days": 344.0, "NE_ti": -5242351.0, "NE_d": 107561620.0, "NE_ti_share": -4.873811867095345, "NE_days": 339.0, "NW_ti": 10546561.0, "NW_d": 353773844.0, "NW_ti_share": 2.981159059345269, "NW_days": 344.0, "NY_ti": -15986547.0, "NY_d": 139007713.0, "NY_ti_share": -11.500474797394876, "NY_days": 340.0, "SE_ti": 12720724.0, "SE_d": 231101808.0, "SE_ti_share": 5.504380995582691, "SE_days": 344.0, "SW_ti": 14310386.0, "SW_d": 119550695.0, "SW_ti_share": 11.970140365976125, "SW_days": 344.0, "TEN_ti": -6725233.0, "TEN_d": 155278148.0, "TEN_ti_share": -4.331087848883927, "TEN_days": 324.0, "TEX_ti": -430522.0, "TEX_d": 471628957.0, "TEX_ti_share": -0.0912840472600583, "TEX_days": 336.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q216.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
