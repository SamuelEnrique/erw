"""Reprint the figures of question q20 of chain 920 from q20.csv alone.

Did the country use more electricity this year than last, and where did use grow most?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q20.py [q20.csv]
"""
import csv, os, sys

SPEC = [["sum", "US48_26", "US48_26"], ["sum", "US48_25", "US48_25"], ["pct", "US48_pct", "US48_26", "US48_25"], ["count", "US48_days", "US48_26"], ["sum", "CAL_26", "CAL_26"], ["sum", "CAL_25", "CAL_25"], ["pct", "CAL_pct", "CAL_26", "CAL_25"], ["count", "CAL_days", "CAL_26"], ["sum", "CAR_26", "CAR_26"], ["sum", "CAR_25", "CAR_25"], ["pct", "CAR_pct", "CAR_26", "CAR_25"], ["count", "CAR_days", "CAR_26"], ["sum", "CENT_26", "CENT_26"], ["sum", "CENT_25", "CENT_25"], ["pct", "CENT_pct", "CENT_26", "CENT_25"], ["count", "CENT_days", "CENT_26"], ["sum", "FLA_26", "FLA_26"], ["sum", "FLA_25", "FLA_25"], ["pct", "FLA_pct", "FLA_26", "FLA_25"], ["count", "FLA_days", "FLA_26"], ["sum", "MIDA_26", "MIDA_26"], ["sum", "MIDA_25", "MIDA_25"], ["pct", "MIDA_pct", "MIDA_26", "MIDA_25"], ["count", "MIDA_days", "MIDA_26"], ["sum", "MIDW_26", "MIDW_26"], ["sum", "MIDW_25", "MIDW_25"], ["pct", "MIDW_pct", "MIDW_26", "MIDW_25"], ["count", "MIDW_days", "MIDW_26"], ["sum", "NE_26", "NE_26"], ["sum", "NE_25", "NE_25"], ["pct", "NE_pct", "NE_26", "NE_25"], ["count", "NE_days", "NE_26"], ["sum", "NW_26", "NW_26"], ["sum", "NW_25", "NW_25"], ["pct", "NW_pct", "NW_26", "NW_25"], ["count", "NW_days", "NW_26"], ["sum", "NY_26", "NY_26"], ["sum", "NY_25", "NY_25"], ["pct", "NY_pct", "NY_26", "NY_25"], ["count", "NY_days", "NY_26"], ["sum", "SE_26", "SE_26"], ["sum", "SE_25", "SE_25"], ["pct", "SE_pct", "SE_26", "SE_25"], ["count", "SE_days", "SE_26"], ["sum", "SW_26", "SW_26"], ["sum", "SW_25", "SW_25"], ["pct", "SW_pct", "SW_26", "SW_25"], ["count", "SW_days", "SW_26"], ["sum", "TEN_26", "TEN_26"], ["sum", "TEN_25", "TEN_25"], ["pct", "TEN_pct", "TEN_26", "TEN_25"], ["count", "TEN_days", "TEN_26"], ["sum", "TEX_26", "TEX_26"], ["sum", "TEX_25", "TEX_25"], ["pct", "TEX_pct", "TEX_26", "TEX_25"], ["count", "TEX_days", "TEX_26"]]
EXPECTED = {"US48_26": 4013879807.0, "US48_25": 3898656956.0, "US48_pct": 2.9554498459443357, "US48_days": 331.0, "CAL_26": 261197487.0, "CAL_25": 248039172.0, "CAL_pct": 5.3049342544975175, "CAL_days": 331.0, "CAR_26": 213948472.0, "CAR_25": 207079805.0, "CAR_pct": 3.3169178423748225, "CAR_days": 331.0, "CENT_26": 283967959.0, "CENT_25": 271934792.0, "CENT_pct": 4.42501928918313, "CENT_days": 331.0, "FLA_26": 251744406.0, "FLA_25": 246734183.0, "FLA_pct": 2.0306156767909256, "FLA_days": 331.0, "MIDA_26": 783828951.0, "MIDA_25": 758479419.0, "MIDA_pct": 3.342151595019094, "MIDA_days": 331.0, "MIDW_26": 672686391.0, "MIDW_25": 657260771.0, "MIDW_pct": 2.346955832542763, "MIDW_days": 331.0, "NE_26": 105011378.0, "NE_25": 103121135.0, "NE_pct": 1.8330316088937648, "NE_days": 331.0, "NW_26": 340053682.0, "NW_25": 337422812.0, "NW_pct": 0.7796953574081389, "NW_days": 331.0, "NY_26": 135708345.0, "NY_25": 136457678.0, "NY_pct": -0.54913216389334, "NY_days": 331.0, "SE_26": 223363049.0, "SE_25": 217338130.0, "SE_pct": 2.7721408111867074, "SE_days": 331.0, "SW_26": 115695133.0, "SW_25": 112816517.0, "SW_pct": 2.5515909164258277, "SW_days": 331.0, "TEN_26": 158093529.0, "TEN_25": 154537558.0, "TEN_pct": 2.301039984079467, "TEN_days": 331.0, "TEX_26": 468581013.0, "TEX_25": 447434984.0, "TEX_pct": 4.726056244184962, "TEX_days": 331.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q20.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
