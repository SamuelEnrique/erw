"""Reprint the figures of question q179 of chain 920 from q179.csv alone.

Which states still make electricity by burning oil, and how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q179.py [q179.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_p", "AK_p"], ["sum", "AK_a", "AK_a"], ["share", "AK_sh", "AK_p", "AK_a"], ["sum", "AL_p", "AL_p"], ["sum", "AL_a", "AL_a"], ["share", "AL_sh", "AL_p", "AL_a"], ["sum", "AR_p", "AR_p"], ["sum", "AR_a", "AR_a"], ["share", "AR_sh", "AR_p", "AR_a"], ["sum", "AZ_p", "AZ_p"], ["sum", "AZ_a", "AZ_a"], ["share", "AZ_sh", "AZ_p", "AZ_a"], ["sum", "CA_p", "CA_p"], ["sum", "CA_a", "CA_a"], ["share", "CA_sh", "CA_p", "CA_a"], ["sum", "CO_p", "CO_p"], ["sum", "CO_a", "CO_a"], ["share", "CO_sh", "CO_p", "CO_a"], ["sum", "CT_p", "CT_p"], ["sum", "CT_a", "CT_a"], ["share", "CT_sh", "CT_p", "CT_a"], ["sum", "DC_p", "DC_p"], ["sum", "DC_a", "DC_a"], ["share", "DC_sh", "DC_p", "DC_a"], ["sum", "DE_p", "DE_p"], ["sum", "DE_a", "DE_a"], ["share", "DE_sh", "DE_p", "DE_a"], ["sum", "FL_p", "FL_p"], ["sum", "FL_a", "FL_a"], ["share", "FL_sh", "FL_p", "FL_a"], ["sum", "GA_p", "GA_p"], ["sum", "GA_a", "GA_a"], ["share", "GA_sh", "GA_p", "GA_a"], ["sum", "HI_p", "HI_p"], ["sum", "HI_a", "HI_a"], ["share", "HI_sh", "HI_p", "HI_a"], ["sum", "IA_p", "IA_p"], ["sum", "IA_a", "IA_a"], ["share", "IA_sh", "IA_p", "IA_a"], ["sum", "ID_p", "ID_p"], ["sum", "ID_a", "ID_a"], ["share", "ID_sh", "ID_p", "ID_a"], ["sum", "IL_p", "IL_p"], ["sum", "IL_a", "IL_a"], ["share", "IL_sh", "IL_p", "IL_a"], ["sum", "IN_p", "IN_p"], ["sum", "IN_a", "IN_a"], ["share", "IN_sh", "IN_p", "IN_a"], ["sum", "KS_p", "KS_p"], ["sum", "KS_a", "KS_a"], ["share", "KS_sh", "KS_p", "KS_a"], ["sum", "KY_p", "KY_p"], ["sum", "KY_a", "KY_a"], ["share", "KY_sh", "KY_p", "KY_a"], ["sum", "LA_p", "LA_p"], ["sum", "LA_a", "LA_a"], ["share", "LA_sh", "LA_p", "LA_a"], ["sum", "MA_p", "MA_p"], ["sum", "MA_a", "MA_a"], ["share", "MA_sh", "MA_p", "MA_a"], ["sum", "MD_p", "MD_p"], ["sum", "MD_a", "MD_a"], ["share", "MD_sh", "MD_p", "MD_a"], ["sum", "ME_p", "ME_p"], ["sum", "ME_a", "ME_a"], ["share", "ME_sh", "ME_p", "ME_a"], ["sum", "MI_p", "MI_p"], ["sum", "MI_a", "MI_a"], ["share", "MI_sh", "MI_p", "MI_a"], ["sum", "MN_p", "MN_p"], ["sum", "MN_a", "MN_a"], ["share", "MN_sh", "MN_p", "MN_a"], ["sum", "MO_p", "MO_p"], ["sum", "MO_a", "MO_a"], ["share", "MO_sh", "MO_p", "MO_a"], ["sum", "MS_p", "MS_p"], ["sum", "MS_a", "MS_a"], ["share", "MS_sh", "MS_p", "MS_a"], ["sum", "MT_p", "MT_p"], ["sum", "MT_a", "MT_a"], ["share", "MT_sh", "MT_p", "MT_a"], ["sum", "NC_p", "NC_p"], ["sum", "NC_a", "NC_a"], ["share", "NC_sh", "NC_p", "NC_a"], ["sum", "ND_p", "ND_p"], ["sum", "ND_a", "ND_a"], ["share", "ND_sh", "ND_p", "ND_a"], ["sum", "NE_p", "NE_p"], ["sum", "NE_a", "NE_a"], ["share", "NE_sh", "NE_p", "NE_a"], ["sum", "NH_p", "NH_p"], ["sum", "NH_a", "NH_a"], ["share", "NH_sh", "NH_p", "NH_a"], ["sum", "NJ_p", "NJ_p"], ["sum", "NJ_a", "NJ_a"], ["share", "NJ_sh", "NJ_p", "NJ_a"], ["sum", "NM_p", "NM_p"], ["sum", "NM_a", "NM_a"], ["share", "NM_sh", "NM_p", "NM_a"], ["sum", "NV_p", "NV_p"], ["sum", "NV_a", "NV_a"], ["share", "NV_sh", "NV_p", "NV_a"], ["sum", "NY_p", "NY_p"], ["sum", "NY_a", "NY_a"], ["share", "NY_sh", "NY_p", "NY_a"], ["sum", "OH_p", "OH_p"], ["sum", "OH_a", "OH_a"], ["share", "OH_sh", "OH_p", "OH_a"], ["sum", "OK_p", "OK_p"], ["sum", "OK_a", "OK_a"], ["share", "OK_sh", "OK_p", "OK_a"], ["sum", "OR_p", "OR_p"], ["sum", "OR_a", "OR_a"], ["share", "OR_sh", "OR_p", "OR_a"], ["sum", "PA_p", "PA_p"], ["sum", "PA_a", "PA_a"], ["share", "PA_sh", "PA_p", "PA_a"], ["sum", "RI_p", "RI_p"], ["sum", "RI_a", "RI_a"], ["share", "RI_sh", "RI_p", "RI_a"], ["sum", "SC_p", "SC_p"], ["sum", "SC_a", "SC_a"], ["share", "SC_sh", "SC_p", "SC_a"], ["sum", "SD_p", "SD_p"], ["sum", "SD_a", "SD_a"], ["share", "SD_sh", "SD_p", "SD_a"], ["sum", "TN_p", "TN_p"], ["sum", "TN_a", "TN_a"], ["share", "TN_sh", "TN_p", "TN_a"], ["sum", "TX_p", "TX_p"], ["sum", "TX_a", "TX_a"], ["share", "TX_sh", "TX_p", "TX_a"], ["sum", "UT_p", "UT_p"], ["sum", "UT_a", "UT_a"], ["share", "UT_sh", "UT_p", "UT_a"], ["sum", "VA_p", "VA_p"], ["sum", "VA_a", "VA_a"], ["share", "VA_sh", "VA_p", "VA_a"], ["sum", "VT_p", "VT_p"], ["sum", "VT_a", "VT_a"], ["share", "VT_sh", "VT_p", "VT_a"], ["sum", "WA_p", "WA_p"], ["sum", "WA_a", "WA_a"], ["share", "WA_sh", "WA_p", "WA_a"], ["sum", "WI_p", "WI_p"], ["sum", "WI_a", "WI_a"], ["share", "WI_sh", "WI_p", "WI_a"], ["sum", "WV_p", "WV_p"], ["sum", "WV_a", "WV_a"], ["share", "WV_sh", "WV_p", "WV_a"], ["sum", "WY_p", "WY_p"], ["sum", "WY_a", "WY_a"], ["share", "WY_sh", "WY_p", "WY_a"], ["sum", "US_p", "US_p"], ["sum", "US_a", "US_a"], ["share", "US_sh", "US_p", "US_a"]]
EXPECTED = {"AK_p": 1041274.6699999999, "AK_a": 7537732.25, "AK_sh": 13.814163669716445, "AL_p": 10445.169999999998, "AL_a": 142994795.07, "AL_sh": 0.00730458055825514, "AR_p": 44355.12, "AR_a": 68607241.02, "AR_sh": 0.06465078516576676, "AZ_p": 40820.13, "AZ_a": 116470875.97, "AZ_sh": 0.035047499780558225, "CA_p": 54307.22, "CA_a": 205105814.24, "CA_sh": 0.026477659934327172, "CO_p": 13069.0, "CO_a": 56644901.15, "CO_sh": 0.023071802994928524, "CT_p": 334111.77, "CT_a": 43773266.27, "CT_sh": 0.7632781340536688, "DC_p": 772.23, "DC_a": 198158.72, "DC_sh": 0.389702759484922, "DE_p": 71442.51000000001, "DE_a": 5461634.0200000005, "DE_sh": 1.3080794088066707, "FL_p": 1223899.13, "FL_a": 268262996.45, "FL_sh": 0.456231066601135, "GA_p": 260938.56, "GA_a": 145688390.72, "GA_sh": 0.17910731164674643, "HI_p": 6978740.36, "HI_a": 9323134.87, "HI_sh": 74.85401055878967, "IA_p": 69068.0, "IA_a": 74504731.93, "IA_sh": 0.09270283673376876, "ID_p": 170.64, "ID_a": 20285349.3, "ID_sh": 0.0008411982336434305, "IL_p": 34232.85, "IL_a": 191820799.09, "IL_sh": 0.01784626597449339, "IN_p": 130045.61, "IN_a": 106896527.33, "IN_sh": 0.12165559840736127, "KS_p": 74864.84, "KS_a": 61984540.02, "KS_sh": 0.12077985893876766, "KY_p": 76839.39, "KY_a": 74373406.58, "KY_sh": 0.10331567899521646, "LA_p": 450892.82, "LA_a": 102391851.00999999, "LA_sh": 0.44036006337649275, "MA_p": 430143.0, "MA_a": 22455567.38, "MA_sh": 1.9155294218177088, "MD_p": 360344.51, "MD_a": 37605845.97, "MD_sh": 0.9582140773736728, "ME_p": 166848.33, "ME_a": 14843055.42, "ME_sh": 1.1240834537017446, "MI_p": 1734445.11, "MI_a": 128531694.39, "MI_sh": 1.3494298960513378, "MN_p": 22742.57, "MN_a": 58830394.84, "MN_sh": 0.03865785715335171, "MO_p": 133564.87, "MO_a": 71526875.37, "MO_sh": 0.18673382460660393, "MS_p": 10576.81, "MS_a": 78429347.65, "MS_sh": 0.013485780918643149, "MT_p": 468033.39, "MT_a": 26725203.009999998, "MT_sh": 1.7512809531320377, "NC_p": 250772.38, "NC_a": 134695641.93, "NC_sh": 0.18617705547617044, "ND_p": 31552.45, "ND_a": 42873330.01, "ND_sh": 0.07359458664078705, "NE_p": 76108.95, "NE_a": 39808303.87, "NE_sh": 0.1911886280022008, "NH_p": 179899.02, "NH_a": 19112245.580000002, "NH_sh": 0.9412762055980236, "NJ_p": 165083.79, "NJ_a": 60963388.35, "NJ_sh": 0.2707916906655993, "NM_p": 423.38, "NM_a": 39439512.81, "NM_sh": 0.0010734919623364384, "NV_p": 7317.88, "NV_a": 45192785.01, "NV_sh": 0.016192584719841325, "NY_p": 1231205.53, "NY_a": 130936043.14, "NY_sh": 0.9403106283604166, "OH_p": 1162109.74, "OH_a": 145331001.56, "OH_sh": 0.7996296230850802, "OK_p": 34911.71, "OK_a": 89894620.03, "OK_sh": 0.038836261823398464, "OR_p": 156.8, "OR_a": 64282545.17, "OR_sh": 0.00024392313587666867, "PA_p": 294323.85, "PA_a": 245720750.91, "PA_sh": 0.11977981058172893, "RI_p": 68930.32, "RI_a": 9812010.14, "RI_sh": 0.70250966944068, "SC_p": 115989.15, "SC_a": 103942989.53999999, "SC_sh": 0.11158919953458173, "SD_p": 7398.13, "SD_a": 21865727.34, "SD_sh": 0.03383436500859614, "TN_p": 109459.78, "TN_a": 75446353.13, "TN_sh": 0.14508293039875922, "TX_p": 244673.22999999998, "TX_a": 600981979.53, "TX_sh": 0.04071224068837264, "UT_p": 31072.87, "UT_a": 38144054.78, "UT_sh": 0.0814618953837398, "VA_p": 644514.9, "VA_a": 106388642.5, "VA_sh": 0.6058117528851823, "VT_p": 3891.38, "VT_a": 2033030.3699999999, "VT_sh": 0.19140786372020602, "WA_p": 13636.6, "WA_a": 101670382.0, "WA_sh": 0.013412559028252693, "WI_p": 109587.46, "WI_a": 66253086.199999996, "WI_sh": 0.16540732860230142, "WV_p": 141933.06, "WV_a": 53389455.5, "WV_sh": 0.26584474157073956, "WY_p": 52701.83, "WY_a": 45576516.81, "WY_sh": 0.11563373791749838, "US_p": 19244770.96, "US_a": 4425028525.98, "US_sh": 0.43490727454096834}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q179.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
