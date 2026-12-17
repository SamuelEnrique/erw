"""Reprint the figures of question q191 of chain 920 from q191.csv alone.

Which states get the largest share of their electricity from nuclear plants?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q191.py [q191.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_a", "AK_a"], ["sum", "AL_a", "AL_a"], ["sum", "AL_n", "AL_n"], ["share", "AL_s", "AL_n", "AL_a"], ["sum", "AR_a", "AR_a"], ["sum", "AR_n", "AR_n"], ["share", "AR_s", "AR_n", "AR_a"], ["sum", "AZ_a", "AZ_a"], ["sum", "AZ_n", "AZ_n"], ["share", "AZ_s", "AZ_n", "AZ_a"], ["sum", "CA_a", "CA_a"], ["sum", "CA_n", "CA_n"], ["share", "CA_s", "CA_n", "CA_a"], ["sum", "CO_a", "CO_a"], ["sum", "CT_a", "CT_a"], ["sum", "CT_n", "CT_n"], ["share", "CT_s", "CT_n", "CT_a"], ["sum", "DC_a", "DC_a"], ["sum", "DE_a", "DE_a"], ["sum", "FL_a", "FL_a"], ["sum", "FL_n", "FL_n"], ["share", "FL_s", "FL_n", "FL_a"], ["sum", "GA_a", "GA_a"], ["sum", "GA_n", "GA_n"], ["share", "GA_s", "GA_n", "GA_a"], ["sum", "HI_a", "HI_a"], ["sum", "IA_a", "IA_a"], ["sum", "ID_a", "ID_a"], ["sum", "IL_a", "IL_a"], ["sum", "IL_n", "IL_n"], ["share", "IL_s", "IL_n", "IL_a"], ["sum", "IN_a", "IN_a"], ["sum", "KS_a", "KS_a"], ["sum", "KS_n", "KS_n"], ["share", "KS_s", "KS_n", "KS_a"], ["sum", "KY_a", "KY_a"], ["sum", "LA_a", "LA_a"], ["sum", "LA_n", "LA_n"], ["share", "LA_s", "LA_n", "LA_a"], ["sum", "MA_a", "MA_a"], ["sum", "MD_a", "MD_a"], ["sum", "MD_n", "MD_n"], ["share", "MD_s", "MD_n", "MD_a"], ["sum", "ME_a", "ME_a"], ["sum", "MI_a", "MI_a"], ["sum", "MI_n", "MI_n"], ["share", "MI_s", "MI_n", "MI_a"], ["sum", "MN_a", "MN_a"], ["sum", "MN_n", "MN_n"], ["share", "MN_s", "MN_n", "MN_a"], ["sum", "MO_a", "MO_a"], ["sum", "MO_n", "MO_n"], ["share", "MO_s", "MO_n", "MO_a"], ["sum", "MS_a", "MS_a"], ["sum", "MS_n", "MS_n"], ["share", "MS_s", "MS_n", "MS_a"], ["sum", "MT_a", "MT_a"], ["sum", "NC_a", "NC_a"], ["sum", "NC_n", "NC_n"], ["share", "NC_s", "NC_n", "NC_a"], ["sum", "ND_a", "ND_a"], ["sum", "NE_a", "NE_a"], ["sum", "NE_n", "NE_n"], ["share", "NE_s", "NE_n", "NE_a"], ["sum", "NH_a", "NH_a"], ["sum", "NH_n", "NH_n"], ["share", "NH_s", "NH_n", "NH_a"], ["sum", "NJ_a", "NJ_a"], ["sum", "NJ_n", "NJ_n"], ["share", "NJ_s", "NJ_n", "NJ_a"], ["sum", "NM_a", "NM_a"], ["sum", "NV_a", "NV_a"], ["sum", "NY_a", "NY_a"], ["sum", "NY_n", "NY_n"], ["share", "NY_s", "NY_n", "NY_a"], ["sum", "OH_a", "OH_a"], ["sum", "OH_n", "OH_n"], ["share", "OH_s", "OH_n", "OH_a"], ["sum", "OK_a", "OK_a"], ["sum", "OR_a", "OR_a"], ["sum", "PA_a", "PA_a"], ["sum", "PA_n", "PA_n"], ["share", "PA_s", "PA_n", "PA_a"], ["sum", "RI_a", "RI_a"], ["sum", "SC_a", "SC_a"], ["sum", "SC_n", "SC_n"], ["share", "SC_s", "SC_n", "SC_a"], ["sum", "SD_a", "SD_a"], ["sum", "TN_a", "TN_a"], ["sum", "TN_n", "TN_n"], ["share", "TN_s", "TN_n", "TN_a"], ["sum", "TX_a", "TX_a"], ["sum", "TX_n", "TX_n"], ["share", "TX_s", "TX_n", "TX_a"], ["sum", "UT_a", "UT_a"], ["sum", "VA_a", "VA_a"], ["sum", "VA_n", "VA_n"], ["share", "VA_s", "VA_n", "VA_a"], ["sum", "VT_a", "VT_a"], ["sum", "WA_a", "WA_a"], ["sum", "WA_n", "WA_n"], ["share", "WA_s", "WA_n", "WA_a"], ["sum", "WI_a", "WI_a"], ["sum", "WI_n", "WI_n"], ["share", "WI_s", "WI_n", "WI_a"], ["sum", "WV_a", "WV_a"], ["sum", "WY_a", "WY_a"], ["sum", "US_a", "US_a"], ["sum", "US_n", "US_n"], ["share", "US_s", "US_n", "US_a"]]
EXPECTED = {"AK_a": 7537732.25, "AL_a": 142994795.07, "AL_n": 42672668.0, "AL_s": 29.842112769986155, "AR_a": 68607241.02, "AR_n": 15193050.0, "AR_s": 22.144965712250414, "AZ_a": 116470875.97, "AZ_n": 31321808.0, "AZ_s": 26.892394977837824, "CA_a": 205105814.24, "CA_n": 17558394.0, "CA_s": 8.560651517881613, "CO_a": 56644901.15, "CT_a": 43773266.27, "CT_n": 16708717.0, "CT_s": 38.17105375901847, "DC_a": 198158.72, "DE_a": 5461634.0200000005, "FL_a": 268262996.45, "FL_n": 30587612.0, "FL_s": 11.402098837623715, "GA_a": 145688390.72, "GA_n": 51224793.0, "GA_s": 35.16051810775331, "HI_a": 9323134.87, "IA_a": 74504731.93, "ID_a": 20285349.3, "IL_a": 191820799.09, "IL_n": 97670262.0, "IL_s": 50.91745132089367, "IN_a": 106896527.33, "KS_a": 61984540.02, "KS_n": 9269040.0, "KS_s": 14.953793312024644, "KY_a": 74373406.58, "LA_a": 102391851.00999999, "LA_n": 15254572.0, "LA_s": 14.89822856948858, "MA_a": 22455567.38, "MD_a": 37605845.97, "MD_n": 14795150.0, "MD_s": 39.3426862722429, "ME_a": 14843055.42, "MI_a": 128531694.39, "MI_n": 27533963.0, "MI_s": 21.421924865048844, "MN_a": 58830394.84, "MN_n": 13213321.0, "MN_s": 22.460024339350497, "MO_a": 71526875.37, "MO_n": 7116161.0, "MO_s": 9.948933129245402, "MS_a": 78429347.65, "MS_n": 11807221.0, "MS_s": 15.054595446453389, "MT_a": 26725203.009999998, "NC_a": 134695641.93, "NC_n": 43046739.0, "NC_s": 31.958523960538354, "ND_a": 42873330.01, "NE_a": 39808303.87, "NE_n": 6921979.0, "NE_s": 17.38827914548875, "NH_a": 19112245.580000002, "NH_n": 10910165.0, "NH_s": 57.08468402800839, "NJ_a": 60963388.35, "NJ_n": 27917718.0, "NJ_s": 45.794236107284874, "NM_a": 39439512.81, "NV_a": 45192785.01, "NY_a": 130936043.14, "NY_n": 28407580.0, "NY_s": 21.695767886941507, "OH_a": 145331001.56, "OH_n": 17141858.0, "OH_s": 11.795045665410193, "OK_a": 89894620.03, "OR_a": 64282545.17, "PA_a": 245720750.91, "PA_n": 75049210.0, "PA_s": 30.542479510608462, "RI_a": 9812010.14, "SC_a": 103942989.53999999, "SC_n": 56670524.0, "SC_s": 54.52077552396325, "SD_a": 21865727.34, "TN_a": 75446353.13, "TN_n": 29333225.0, "TN_s": 38.87957970540544, "TX_a": 600981979.53, "TX_n": 41840814.0, "TX_s": 6.962074642025332, "UT_a": 38144054.78, "VA_a": 106388642.5, "VA_n": 28214205.0, "VA_s": 26.519940791612225, "VT_a": 2033030.3699999999, "WA_a": 101670382.0, "WA_n": 7748114.0, "WA_s": 7.620817240560776, "WI_a": 66253086.199999996, "WI_n": 10175529.0, "WI_s": 15.35857359049336, "WV_a": 53389455.5, "WY_a": 45576516.81, "US_a": 4425028525.98, "US_n": 785304392.0, "US_s": 17.74687750348639}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q191.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
