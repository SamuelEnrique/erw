"""Reprint the figures of question q168 of chain 920 from q168.csv alone.

In how many states was a month of 2026 the month of most electricity used ever?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q168.py [q168.csv]
"""
import csv, os, sys

SPEC = [["max", "AK_max", "AK_m"], ["argmax", "AK_max_m", "AK_m"], ["count", "AK_n", "AK_m"], ["max", "AL_max", "AL_m"], ["argmax", "AL_max_m", "AL_m"], ["count", "AL_n", "AL_m"], ["max", "AR_max", "AR_m"], ["argmax", "AR_max_m", "AR_m"], ["count", "AR_n", "AR_m"], ["max", "AZ_max", "AZ_m"], ["argmax", "AZ_max_m", "AZ_m"], ["count", "AZ_n", "AZ_m"], ["max", "CA_max", "CA_m"], ["argmax", "CA_max_m", "CA_m"], ["count", "CA_n", "CA_m"], ["max", "CO_max", "CO_m"], ["argmax", "CO_max_m", "CO_m"], ["count", "CO_n", "CO_m"], ["max", "CT_max", "CT_m"], ["argmax", "CT_max_m", "CT_m"], ["count", "CT_n", "CT_m"], ["max", "DC_max", "DC_m"], ["argmax", "DC_max_m", "DC_m"], ["count", "DC_n", "DC_m"], ["max", "DE_max", "DE_m"], ["argmax", "DE_max_m", "DE_m"], ["count", "DE_n", "DE_m"], ["max", "FL_max", "FL_m"], ["argmax", "FL_max_m", "FL_m"], ["count", "FL_n", "FL_m"], ["max", "GA_max", "GA_m"], ["argmax", "GA_max_m", "GA_m"], ["count", "GA_n", "GA_m"], ["max", "HI_max", "HI_m"], ["argmax", "HI_max_m", "HI_m"], ["count", "HI_n", "HI_m"], ["max", "IA_max", "IA_m"], ["argmax", "IA_max_m", "IA_m"], ["count", "IA_n", "IA_m"], ["max", "ID_max", "ID_m"], ["argmax", "ID_max_m", "ID_m"], ["count", "ID_n", "ID_m"], ["max", "IL_max", "IL_m"], ["argmax", "IL_max_m", "IL_m"], ["count", "IL_n", "IL_m"], ["max", "IN_max", "IN_m"], ["argmax", "IN_max_m", "IN_m"], ["count", "IN_n", "IN_m"], ["max", "KS_max", "KS_m"], ["argmax", "KS_max_m", "KS_m"], ["count", "KS_n", "KS_m"], ["max", "KY_max", "KY_m"], ["argmax", "KY_max_m", "KY_m"], ["count", "KY_n", "KY_m"], ["max", "LA_max", "LA_m"], ["argmax", "LA_max_m", "LA_m"], ["count", "LA_n", "LA_m"], ["max", "MA_max", "MA_m"], ["argmax", "MA_max_m", "MA_m"], ["count", "MA_n", "MA_m"], ["max", "MD_max", "MD_m"], ["argmax", "MD_max_m", "MD_m"], ["count", "MD_n", "MD_m"], ["max", "ME_max", "ME_m"], ["argmax", "ME_max_m", "ME_m"], ["count", "ME_n", "ME_m"], ["max", "MI_max", "MI_m"], ["argmax", "MI_max_m", "MI_m"], ["count", "MI_n", "MI_m"], ["max", "MN_max", "MN_m"], ["argmax", "MN_max_m", "MN_m"], ["count", "MN_n", "MN_m"], ["max", "MO_max", "MO_m"], ["argmax", "MO_max_m", "MO_m"], ["count", "MO_n", "MO_m"], ["max", "MS_max", "MS_m"], ["argmax", "MS_max_m", "MS_m"], ["count", "MS_n", "MS_m"], ["max", "MT_max", "MT_m"], ["argmax", "MT_max_m", "MT_m"], ["count", "MT_n", "MT_m"], ["max", "NC_max", "NC_m"], ["argmax", "NC_max_m", "NC_m"], ["count", "NC_n", "NC_m"], ["max", "ND_max", "ND_m"], ["argmax", "ND_max_m", "ND_m"], ["count", "ND_n", "ND_m"], ["max", "NE_max", "NE_m"], ["argmax", "NE_max_m", "NE_m"], ["count", "NE_n", "NE_m"], ["max", "NH_max", "NH_m"], ["argmax", "NH_max_m", "NH_m"], ["count", "NH_n", "NH_m"], ["max", "NJ_max", "NJ_m"], ["argmax", "NJ_max_m", "NJ_m"], ["count", "NJ_n", "NJ_m"], ["max", "NM_max", "NM_m"], ["argmax", "NM_max_m", "NM_m"], ["count", "NM_n", "NM_m"], ["max", "NV_max", "NV_m"], ["argmax", "NV_max_m", "NV_m"], ["count", "NV_n", "NV_m"], ["max", "NY_max", "NY_m"], ["argmax", "NY_max_m", "NY_m"], ["count", "NY_n", "NY_m"], ["max", "OH_max", "OH_m"], ["argmax", "OH_max_m", "OH_m"], ["count", "OH_n", "OH_m"], ["max", "OK_max", "OK_m"], ["argmax", "OK_max_m", "OK_m"], ["count", "OK_n", "OK_m"], ["max", "OR_max", "OR_m"], ["argmax", "OR_max_m", "OR_m"], ["count", "OR_n", "OR_m"], ["max", "PA_max", "PA_m"], ["argmax", "PA_max_m", "PA_m"], ["count", "PA_n", "PA_m"], ["max", "RI_max", "RI_m"], ["argmax", "RI_max_m", "RI_m"], ["count", "RI_n", "RI_m"], ["max", "SC_max", "SC_m"], ["argmax", "SC_max_m", "SC_m"], ["count", "SC_n", "SC_m"], ["max", "SD_max", "SD_m"], ["argmax", "SD_max_m", "SD_m"], ["count", "SD_n", "SD_m"], ["max", "TN_max", "TN_m"], ["argmax", "TN_max_m", "TN_m"], ["count", "TN_n", "TN_m"], ["max", "TX_max", "TX_m"], ["argmax", "TX_max_m", "TX_m"], ["count", "TX_n", "TX_m"], ["max", "UT_max", "UT_m"], ["argmax", "UT_max_m", "UT_m"], ["count", "UT_n", "UT_m"], ["max", "VA_max", "VA_m"], ["argmax", "VA_max_m", "VA_m"], ["count", "VA_n", "VA_m"], ["max", "VT_max", "VT_m"], ["argmax", "VT_max_m", "VT_m"], ["count", "VT_n", "VT_m"], ["max", "WA_max", "WA_m"], ["argmax", "WA_max_m", "WA_m"], ["count", "WA_n", "WA_m"], ["max", "WI_max", "WI_m"], ["argmax", "WI_max_m", "WI_m"], ["count", "WI_n", "WI_m"], ["max", "WV_max", "WV_m"], ["argmax", "WV_max_m", "WV_m"], ["count", "WV_n", "WV_m"], ["max", "WY_max", "WY_m"], ["argmax", "WY_max_m", "WY_m"], ["count", "WY_n", "WY_m"], ["max", "US_max", "US_m"], ["argmax", "US_max_m", "US_m"], ["count", "US_n", "US_m"]]
EXPECTED = {"AK_max": 632249.46, "AK_max_m": "2026-01", "AK_n": 309.0, "AL_max": 9505242.87, "AL_max_m": "2007-08", "AL_n": 309.0, "AR_max": 5718432.63, "AR_max_m": "2026-08", "AR_n": 309.0, "AZ_max": 11723019.58, "AZ_max_m": "2026-08", "AZ_n": 309.0, "CA_max": 29874598.26, "CA_max_m": "2018-08", "CA_n": 309.0, "CO_max": 6115586.18, "CO_max_m": "2026-07", "CO_n": 309.0, "CT_max": 3323599.17, "CT_max_m": "2007-08", "CT_n": 309.0, "DC_max": 1250834.25, "DC_max_m": "2011-07", "DC_n": 309.0, "DE_max": 1283959.28, "DE_max_m": "2012-07", "DE_n": 309.0, "FL_max": 27583090.24, "FL_max_m": "2026-07", "FL_n": 309.0, "GA_max": 16355107.16, "GA_max_m": "2026-08", "GA_n": 309.0, "HI_max": 972049.37, "HI_max_m": "2004-08", "HI_n": 309.0, "IA_max": 5831533.32, "IA_max_m": "2026-07", "IA_n": 309.0, "ID_max": 3007585.36, "ID_max_m": "2026-07", "ID_n": 309.0, "IL_max": 15636181.62, "IL_max_m": "2012-07", "IL_n": 309.0, "IN_max": 10644456.81, "IN_max_m": "2012-07", "IN_n": 309.0, "KS_max": 4643959.86, "KS_max_m": "2026-07", "KS_n": 309.0, "KY_max": 8799075.86, "KY_max_m": "2008-01", "KY_n": 309.0, "LA_max": 10190923.52, "LA_max_m": "2026-08", "LA_n": 309.0, "MA_max": 5684133.98, "MA_max_m": "2013-07", "MA_n": 309.0, "MD_max": 7036272.97, "MD_max_m": "2002-12", "MD_n": 309.0, "ME_max": 1346624.57, "ME_max_m": "2018-01", "ME_n": 309.0, "MI_max": 11002233.67, "MI_max_m": "2012-07", "MI_n": 309.0, "MN_max": 6793567.14, "MN_max_m": "2012-07", "MN_n": 309.0, "MO_max": 9175710.83, "MO_max_m": "2012-07", "MO_n": 309.0, "MS_max": 5367507.02, "MS_max_m": "2026-08", "MS_n": 309.0, "MT_max": 1548344.25, "MT_max_m": "2022-12", "MT_n": 309.0, "NC_max": 14774183.71, "NC_max_m": "2025-07", "NC_n": 309.0, "ND_max": 2871403.32, "ND_max_m": "2025-01", "ND_n": 309.0, "NE_max": 4137539.3, "NE_max_m": "2026-07", "NE_n": 309.0, "NH_max": 1142243.6, "NH_max_m": "2024-07", "NH_n": 309.0, "NJ_max": 8912566.33, "NJ_max_m": "2005-08", "NJ_n": 309.0, "NM_max": 3461547.18, "NM_max_m": "2026-08", "NM_n": 309.0, "NV_max": 4945301.68, "NV_max_m": "2026-07", "NV_n": 309.0, "NY_max": 15262546.1, "NY_max_m": "2016-08", "NY_n": 309.0, "OH_max": 16867448.63, "OH_max_m": "2026-07", "OH_n": 309.0, "OK_max": 8133994.51, "OK_max_m": "2026-08", "OK_n": 309.0, "OR_max": 5877260.04, "OR_max_m": "2025-01", "OR_n": 309.0, "PA_max": 14712164.64, "PA_max_m": "2011-01", "PA_n": 309.0, "RI_max": 902049.31, "RI_max_m": "2013-07", "RI_n": 309.0, "SC_max": 9098757.0, "SC_max_m": "2026-07", "SC_n": 309.0, "SD_max": 1331100.98, "SD_max_m": "2026-07", "SD_n": 309.0, "TN_max": 10886305.51, "TN_max_m": "2026-08", "TN_n": 309.0, "TX_max": 54795756.05, "TX_max_m": "2026-08", "TX_n": 309.0, "UT_max": 4055371.38, "UT_max_m": "2026-08", "UT_n": 309.0, "VA_max": 14628675.5, "VA_max_m": "2026-07", "VA_n": 309.0, "VT_max": 545056.71, "VT_max_m": "2005-01", "VT_n": 309.0, "WA_max": 9528262.35, "WA_max_m": "2017-01", "WA_n": 309.0, "WI_max": 7301037.33, "WI_max_m": "2026-07", "WI_n": 309.0, "WV_max": 3524426.87, "WV_max_m": "2014-01", "WV_n": 309.0, "WY_max": 1618282.25, "WY_max_m": "2025-01", "WY_n": 309.0, "US_max": 415228509.23, "US_max_m": "2026-07", "US_n": 309.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q168.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
