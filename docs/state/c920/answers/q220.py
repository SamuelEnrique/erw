"""Reprint the figures of question q220 of chain 920 from q220.csv alone.

Do the states that make most of their power from wind pay less for it at home?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q220.py [q220.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_a", "AK_a"], ["mean", "AK_p", "AK_p"], ["sum", "AK_w", "AK_w"], ["share", "AK_ws", "AK_w", "AK_a"], ["sum", "AL_a", "AL_a"], ["mean", "AL_p", "AL_p"], ["sum", "AR_a", "AR_a"], ["mean", "AR_p", "AR_p"], ["sum", "AR_w", "AR_w"], ["share", "AR_ws", "AR_w", "AR_a"], ["sum", "AZ_a", "AZ_a"], ["mean", "AZ_p", "AZ_p"], ["sum", "AZ_w", "AZ_w"], ["share", "AZ_ws", "AZ_w", "AZ_a"], ["sum", "CA_a", "CA_a"], ["mean", "CA_p", "CA_p"], ["sum", "CA_w", "CA_w"], ["share", "CA_ws", "CA_w", "CA_a"], ["sum", "CO_a", "CO_a"], ["mean", "CO_p", "CO_p"], ["sum", "CO_w", "CO_w"], ["share", "CO_ws", "CO_w", "CO_a"], ["sum", "CT_a", "CT_a"], ["mean", "CT_p", "CT_p"], ["sum", "CT_w", "CT_w"], ["share", "CT_ws", "CT_w", "CT_a"], ["sum", "DC_a", "DC_a"], ["mean", "DC_p", "DC_p"], ["sum", "DE_a", "DE_a"], ["mean", "DE_p", "DE_p"], ["sum", "DE_w", "DE_w"], ["share", "DE_ws", "DE_w", "DE_a"], ["sum", "FL_a", "FL_a"], ["mean", "FL_p", "FL_p"], ["sum", "GA_a", "GA_a"], ["mean", "GA_p", "GA_p"], ["sum", "HI_a", "HI_a"], ["mean", "HI_p", "HI_p"], ["sum", "HI_w", "HI_w"], ["share", "HI_ws", "HI_w", "HI_a"], ["sum", "IA_a", "IA_a"], ["mean", "IA_p", "IA_p"], ["sum", "IA_w", "IA_w"], ["share", "IA_ws", "IA_w", "IA_a"], ["sum", "ID_a", "ID_a"], ["mean", "ID_p", "ID_p"], ["sum", "ID_w", "ID_w"], ["share", "ID_ws", "ID_w", "ID_a"], ["sum", "IL_a", "IL_a"], ["mean", "IL_p", "IL_p"], ["sum", "IL_w", "IL_w"], ["share", "IL_ws", "IL_w", "IL_a"], ["sum", "IN_a", "IN_a"], ["mean", "IN_p", "IN_p"], ["sum", "IN_w", "IN_w"], ["share", "IN_ws", "IN_w", "IN_a"], ["sum", "KS_a", "KS_a"], ["mean", "KS_p", "KS_p"], ["sum", "KS_w", "KS_w"], ["share", "KS_ws", "KS_w", "KS_a"], ["sum", "KY_a", "KY_a"], ["mean", "KY_p", "KY_p"], ["sum", "LA_a", "LA_a"], ["mean", "LA_p", "LA_p"], ["sum", "MA_a", "MA_a"], ["mean", "MA_p", "MA_p"], ["sum", "MA_w", "MA_w"], ["share", "MA_ws", "MA_w", "MA_a"], ["sum", "MD_a", "MD_a"], ["mean", "MD_p", "MD_p"], ["sum", "MD_w", "MD_w"], ["share", "MD_ws", "MD_w", "MD_a"], ["sum", "ME_a", "ME_a"], ["mean", "ME_p", "ME_p"], ["sum", "ME_w", "ME_w"], ["share", "ME_ws", "ME_w", "ME_a"], ["sum", "MI_a", "MI_a"], ["mean", "MI_p", "MI_p"], ["sum", "MI_w", "MI_w"], ["share", "MI_ws", "MI_w", "MI_a"], ["sum", "MN_a", "MN_a"], ["mean", "MN_p", "MN_p"], ["sum", "MN_w", "MN_w"], ["share", "MN_ws", "MN_w", "MN_a"], ["sum", "MO_a", "MO_a"], ["mean", "MO_p", "MO_p"], ["sum", "MO_w", "MO_w"], ["share", "MO_ws", "MO_w", "MO_a"], ["sum", "MS_a", "MS_a"], ["mean", "MS_p", "MS_p"], ["sum", "MS_w", "MS_w"], ["share", "MS_ws", "MS_w", "MS_a"], ["sum", "MT_a", "MT_a"], ["mean", "MT_p", "MT_p"], ["sum", "MT_w", "MT_w"], ["share", "MT_ws", "MT_w", "MT_a"], ["sum", "NC_a", "NC_a"], ["mean", "NC_p", "NC_p"], ["sum", "NC_w", "NC_w"], ["share", "NC_ws", "NC_w", "NC_a"], ["sum", "ND_a", "ND_a"], ["mean", "ND_p", "ND_p"], ["sum", "ND_w", "ND_w"], ["share", "ND_ws", "ND_w", "ND_a"], ["sum", "NE_a", "NE_a"], ["mean", "NE_p", "NE_p"], ["sum", "NE_w", "NE_w"], ["share", "NE_ws", "NE_w", "NE_a"], ["sum", "NH_a", "NH_a"], ["mean", "NH_p", "NH_p"], ["sum", "NH_w", "NH_w"], ["share", "NH_ws", "NH_w", "NH_a"], ["sum", "NJ_a", "NJ_a"], ["mean", "NJ_p", "NJ_p"], ["sum", "NJ_w", "NJ_w"], ["share", "NJ_ws", "NJ_w", "NJ_a"], ["sum", "NM_a", "NM_a"], ["mean", "NM_p", "NM_p"], ["sum", "NM_w", "NM_w"], ["share", "NM_ws", "NM_w", "NM_a"], ["sum", "NV_a", "NV_a"], ["mean", "NV_p", "NV_p"], ["sum", "NV_w", "NV_w"], ["share", "NV_ws", "NV_w", "NV_a"], ["sum", "NY_a", "NY_a"], ["mean", "NY_p", "NY_p"], ["sum", "NY_w", "NY_w"], ["share", "NY_ws", "NY_w", "NY_a"], ["sum", "OH_a", "OH_a"], ["mean", "OH_p", "OH_p"], ["sum", "OH_w", "OH_w"], ["share", "OH_ws", "OH_w", "OH_a"], ["sum", "OK_a", "OK_a"], ["mean", "OK_p", "OK_p"], ["sum", "OK_w", "OK_w"], ["share", "OK_ws", "OK_w", "OK_a"], ["sum", "OR_a", "OR_a"], ["mean", "OR_p", "OR_p"], ["sum", "OR_w", "OR_w"], ["share", "OR_ws", "OR_w", "OR_a"], ["sum", "PA_a", "PA_a"], ["mean", "PA_p", "PA_p"], ["sum", "PA_w", "PA_w"], ["share", "PA_ws", "PA_w", "PA_a"], ["sum", "RI_a", "RI_a"], ["mean", "RI_p", "RI_p"], ["sum", "RI_w", "RI_w"], ["share", "RI_ws", "RI_w", "RI_a"], ["sum", "SC_a", "SC_a"], ["mean", "SC_p", "SC_p"], ["sum", "SD_a", "SD_a"], ["mean", "SD_p", "SD_p"], ["sum", "SD_w", "SD_w"], ["share", "SD_ws", "SD_w", "SD_a"], ["sum", "TN_a", "TN_a"], ["mean", "TN_p", "TN_p"], ["sum", "TN_w", "TN_w"], ["share", "TN_ws", "TN_w", "TN_a"], ["sum", "TX_a", "TX_a"], ["mean", "TX_p", "TX_p"], ["sum", "TX_w", "TX_w"], ["share", "TX_ws", "TX_w", "TX_a"], ["sum", "UT_a", "UT_a"], ["mean", "UT_p", "UT_p"], ["sum", "UT_w", "UT_w"], ["share", "UT_ws", "UT_w", "UT_a"], ["sum", "VA_a", "VA_a"], ["mean", "VA_p", "VA_p"], ["sum", "VA_w", "VA_w"], ["share", "VA_ws", "VA_w", "VA_a"], ["sum", "VT_a", "VT_a"], ["mean", "VT_p", "VT_p"], ["sum", "VT_w", "VT_w"], ["share", "VT_ws", "VT_w", "VT_a"], ["sum", "WA_a", "WA_a"], ["mean", "WA_p", "WA_p"], ["sum", "WA_w", "WA_w"], ["share", "WA_ws", "WA_w", "WA_a"], ["sum", "WI_a", "WI_a"], ["mean", "WI_p", "WI_p"], ["sum", "WI_w", "WI_w"], ["share", "WI_ws", "WI_w", "WI_a"], ["sum", "WV_a", "WV_a"], ["mean", "WV_p", "WV_p"], ["sum", "WV_w", "WV_w"], ["share", "WV_ws", "WV_w", "WV_a"], ["sum", "WY_a", "WY_a"], ["mean", "WY_p", "WY_p"], ["sum", "WY_w", "WY_w"], ["share", "WY_ws", "WY_w", "WY_a"]]
EXPECTED = {"AK_a": 7537732.25, "AK_p": 262.3833333333333, "AK_w": 123812.0, "AK_ws": 1.6425629870310134, "AL_a": 142994795.07, "AL_p": 161.525, "AR_a": 68607241.02, "AR_p": 129.46666666666667, "AR_w": 176213.0, "AR_ws": 0.25684315151024856, "AZ_a": 116470875.97, "AZ_p": 152.84166666666667, "AZ_w": 3149873.7199999997, "AZ_ws": 2.704430351164637, "CA_a": 205105814.24, "CA_p": 313.43333333333334, "CA_w": 15094716.290000001, "CA_ws": 7.359477519412129, "CO_a": 56644901.15, "CO_p": 156.76666666666668, "CO_w": 17017088.0, "CO_ws": 30.04169422934901, "CT_a": 43773266.27, "CT_p": 295.2416666666667, "CT_w": 12250.0, "CT_ws": 0.02798511750171939, "DC_a": 198158.72, "DC_p": 219.6916666666667, "DE_a": 5461634.0200000005, "DE_p": 173.48333333333335, "DE_w": 4952.0, "DE_ws": 0.09066883613706507, "FL_a": 268262996.45, "FL_p": 152.06666666666666, "GA_a": 145688390.72, "GA_p": 147.08333333333334, "HI_a": 9323134.87, "HI_p": 404.75, "HI_w": 579268.13, "HI_ws": 6.2132334035408, "IA_a": 74504731.93, "IA_p": 136.32500000000002, "IA_w": 43572980.0, "IA_ws": 58.48350684750929, "ID_a": 20285349.3, "ID_p": 118.94166666666666, "ID_w": 2825418.0, "ID_ws": 13.92836750412772, "IL_a": 191820799.09, "IL_p": 177.6, "IL_w": 25109430.0, "IL_ws": 13.090045562900068, "IN_a": 106896527.33, "IN_p": 161.03333333333333, "IN_w": 10186258.0, "IN_ws": 9.529082239083435, "KS_a": 61984540.02, "KS_p": 144.65833333333333, "KS_w": 29220852.0, "KS_ws": 47.1421615624986, "KY_a": 74373406.58, "KY_p": 132.125, "LA_a": 102391851.00999999, "LA_p": 125.52499999999999, "MA_a": 22455567.38, "MA_p": 304.325, "MA_w": 194008.79, "MA_ws": 0.8639674371924064, "MD_a": 37605845.97, "MD_p": 196.9416666666667, "MD_w": 684996.0, "MD_ws": 1.8215146670186717, "ME_a": 14843055.42, "ME_p": 277.40000000000003, "ME_w": 2916095.27, "ME_ws": 19.646192697433182, "MI_a": 128531694.39, "MI_p": 200.275, "MI_w": 10125161.0, "MI_ws": 7.87755973190357, "MN_a": 58830394.84, "MN_p": 158.50833333333333, "MN_w": 14973567.49, "MN_ws": 25.452094161059684, "MO_a": 71526875.37, "MO_p": 132.49166666666667, "MO_w": 6483476.0, "MO_ws": 9.064391484266231, "MS_a": 78429347.65, "MS_p": 141.53333333333333, "MS_w": 500177.0, "MS_ws": 0.637742139883781, "MT_a": 26725203.009999998, "MT_p": 131.83333333333334, "MT_w": 6231948.0, "MT_ws": 23.318618001397926, "NC_a": 134695641.93, "NC_p": 141.43333333333334, "NC_w": 936254.0, "NC_ws": 0.6950885615783783, "ND_a": 42873330.01, "ND_p": 121.3, "ND_w": 15394895.0, "ND_ws": 35.90785925984573, "NE_a": 39808303.87, "NE_p": 121.65833333333335, "NE_w": 11676802.0, "NE_ws": 29.33257854474874, "NH_a": 19112245.580000002, "NH_p": 246.66666666666666, "NH_w": 476038.0, "NH_ws": 2.490748656443331, "NJ_a": 60963388.35, "NJ_p": 220.89166666666665, "NJ_w": 20309.0, "NJ_ws": 0.03331343704749967, "NM_a": 39439512.81, "NM_p": 147.79166666666666, "NM_w": 14389284.0, "NM_ws": 36.48443648206413, "NV_a": 45192785.01, "NV_p": 135.01666666666668, "NV_w": 350636.0, "NV_ws": 0.7758672096052794, "NY_a": 130936043.14, "NY_p": 264.0416666666667, "NY_w": 7068160.1, "NY_ws": 5.398177560965816, "OH_a": 145331001.56, "OH_p": 169.34166666666667, "OH_w": 2949851.52, "OH_ws": 2.0297469145164815, "OK_a": 89894620.03, "OK_p": 132.15833333333333, "OK_w": 37273075.77, "OK_ws": 41.46307727599392, "OR_a": 64282545.17, "OR_p": 155.48333333333332, "OR_w": 8965309.43, "OR_ws": 13.946724427744059, "PA_a": 245720750.91, "PA_p": 193.75833333333333, "PA_w": 3852325.2199999997, "PA_ws": 1.56776552478101, "RI_a": 9812010.14, "RI_p": 296.9583333333333, "RI_w": 192498.0, "RI_ws": 1.9618609974245298, "SC_a": 103942989.53999999, "SC_p": 152.17499999999998, "SD_a": 21865727.34, "SD_p": 134.64166666666668, "SD_w": 12727932.0, "SD_ws": 58.209506604046034, "TN_a": 75446353.13, "TN_p": 132.82500000000002, "TN_w": 0.0, "TN_ws": 0.0, "TX_a": 600981979.53, "TX_p": 154.13333333333335, "TX_w": 130135820.25, "TX_ws": 21.65386395641566, "UT_a": 38144054.78, "UT_p": 129.53333333333333, "UT_w": 793706.0, "UT_ws": 2.0808118187166675, "VA_a": 106388642.5, "VA_p": 153.89166666666668, "VA_w": 49933.0, "VA_ws": 0.046934521229557, "VT_a": 2033030.3699999999, "VT_p": 228.95000000000002, "VT_w": 384315.0, "VT_ws": 18.903554303519826, "WA_a": 101670382.0, "WA_p": 132.9, "WA_w": 8080924.100000001, "WA_ws": 7.948159474801619, "WI_a": 66253086.199999996, "WI_p": 181.11666666666667, "WI_w": 1959761.0, "WI_ws": 2.957992015774203, "WV_a": 53389455.5, "WV_p": 155.5, "WV_w": 1991205.0, "WV_ws": 3.7295847679135816, "WY_a": 45576516.81, "WY_p": 136.025, "WY_w": 12725057.0, "WY_ws": 27.920205164094458}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q220.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
