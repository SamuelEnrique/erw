"""Reprint the figures of question q10 of chain 920 from q10.csv alone.

Which part of the country slows down most on Christmas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q10.py [q10.csv]
"""
import csv, os, sys

SPEC = [["val", "CAL_xmas", "CAL_xmas"], ["mean", "CAL_thu", "CAL_thu"], ["pct", "CAL_pct", "CAL_xmas", "CAL_thu"], ["val", "CAR_xmas", "CAR_xmas"], ["mean", "CAR_thu", "CAR_thu"], ["pct", "CAR_pct", "CAR_xmas", "CAR_thu"], ["val", "CENT_xmas", "CENT_xmas"], ["mean", "CENT_thu", "CENT_thu"], ["pct", "CENT_pct", "CENT_xmas", "CENT_thu"], ["val", "FLA_xmas", "FLA_xmas"], ["mean", "FLA_thu", "FLA_thu"], ["pct", "FLA_pct", "FLA_xmas", "FLA_thu"], ["val", "MIDA_xmas", "MIDA_xmas"], ["mean", "MIDA_thu", "MIDA_thu"], ["pct", "MIDA_pct", "MIDA_xmas", "MIDA_thu"], ["val", "MIDW_xmas", "MIDW_xmas"], ["mean", "MIDW_thu", "MIDW_thu"], ["pct", "MIDW_pct", "MIDW_xmas", "MIDW_thu"], ["val", "NE_xmas", "NE_xmas"], ["mean", "NE_thu", "NE_thu"], ["pct", "NE_pct", "NE_xmas", "NE_thu"], ["val", "NW_xmas", "NW_xmas"], ["mean", "NW_thu", "NW_thu"], ["pct", "NW_pct", "NW_xmas", "NW_thu"], ["val", "NY_xmas", "NY_xmas"], ["mean", "NY_thu", "NY_thu"], ["pct", "NY_pct", "NY_xmas", "NY_thu"], ["val", "SE_xmas", "SE_xmas"], ["mean", "SE_thu", "SE_thu"], ["pct", "SE_pct", "SE_xmas", "SE_thu"], ["val", "SW_xmas", "SW_xmas"], ["mean", "SW_thu", "SW_thu"], ["pct", "SW_pct", "SW_xmas", "SW_thu"], ["val", "TEN_xmas", "TEN_xmas"], ["mean", "TEN_thu", "TEN_thu"], ["pct", "TEN_pct", "TEN_xmas", "TEN_thu"], ["val", "TEX_xmas", "TEX_xmas"], ["mean", "TEX_thu", "TEX_thu"], ["pct", "TEX_pct", "TEX_xmas", "TEX_thu"]]
EXPECTED = {"CAL_xmas": 648620.0, "CAL_thu": 753306.0, "CAL_pct": -13.896875904346972, "CAR_xmas": 426757.0, "CAR_thu": 658768.0, "CAR_pct": -35.218923809292505, "CENT_xmas": 704951.0, "CENT_thu": 882631.0, "CENT_pct": -20.13072280488676, "FLA_xmas": 564735.0, "FLA_thu": 611266.3333333334, "FLA_pct": -7.612284661514169, "MIDA_xmas": 2054680.0, "MIDA_thu": 2568245.3333333335, "MIDA_pct": -19.996739667653774, "MIDW_xmas": 1671384.0, "MIDW_thu": 2129715.0, "MIDW_pct": -21.520766863171836, "NE_xmas": 345401.0, "NE_thu": 354584.6666666667, "NE_pct": -2.5899785100690575, "NW_xmas": 952204.0, "NW_thu": 1055439.0, "NW_pct": -9.781237949327249, "NY_xmas": 403690.0, "NY_thu": 447139.3333333333, "NY_pct": -9.717179879798831, "SE_xmas": 486400.0, "SE_thu": 673699.0, "SE_pct": -27.80158498082972, "SW_xmas": 266642.0, "SW_thu": 294936.6666666667, "SW_pct": -9.593472044845797, "TEN_xmas": 335647.0, "TEN_thu": 508187.3333333333, "TEN_pct": -33.952112147620106, "TEX_xmas": 1131463.0, "TEX_thu": 1215151.0, "TEX_pct": -6.887045313709983}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q10.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
