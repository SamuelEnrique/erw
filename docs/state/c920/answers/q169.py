"""Reprint the figures of question q169 of chain 920 from q169.csv alone.

Which states make more electricity than they use, and which use more than they make?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q169.py [q169.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_g", "AK_g"], ["sum", "AK_u", "AK_u"], ["ratio", "AK_r", "AK_g", "AK_u"], ["sum", "AL_g", "AL_g"], ["sum", "AL_u", "AL_u"], ["ratio", "AL_r", "AL_g", "AL_u"], ["sum", "AR_g", "AR_g"], ["sum", "AR_u", "AR_u"], ["ratio", "AR_r", "AR_g", "AR_u"], ["sum", "AZ_g", "AZ_g"], ["sum", "AZ_u", "AZ_u"], ["ratio", "AZ_r", "AZ_g", "AZ_u"], ["sum", "CA_g", "CA_g"], ["sum", "CA_u", "CA_u"], ["ratio", "CA_r", "CA_g", "CA_u"], ["sum", "CO_g", "CO_g"], ["sum", "CO_u", "CO_u"], ["ratio", "CO_r", "CO_g", "CO_u"], ["sum", "CT_g", "CT_g"], ["sum", "CT_u", "CT_u"], ["ratio", "CT_r", "CT_g", "CT_u"], ["sum", "DC_g", "DC_g"], ["sum", "DC_u", "DC_u"], ["ratio", "DC_r", "DC_g", "DC_u"], ["sum", "DE_g", "DE_g"], ["sum", "DE_u", "DE_u"], ["ratio", "DE_r", "DE_g", "DE_u"], ["sum", "FL_g", "FL_g"], ["sum", "FL_u", "FL_u"], ["ratio", "FL_r", "FL_g", "FL_u"], ["sum", "GA_g", "GA_g"], ["sum", "GA_u", "GA_u"], ["ratio", "GA_r", "GA_g", "GA_u"], ["sum", "HI_g", "HI_g"], ["sum", "HI_u", "HI_u"], ["ratio", "HI_r", "HI_g", "HI_u"], ["sum", "IA_g", "IA_g"], ["sum", "IA_u", "IA_u"], ["ratio", "IA_r", "IA_g", "IA_u"], ["sum", "ID_g", "ID_g"], ["sum", "ID_u", "ID_u"], ["ratio", "ID_r", "ID_g", "ID_u"], ["sum", "IL_g", "IL_g"], ["sum", "IL_u", "IL_u"], ["ratio", "IL_r", "IL_g", "IL_u"], ["sum", "IN_g", "IN_g"], ["sum", "IN_u", "IN_u"], ["ratio", "IN_r", "IN_g", "IN_u"], ["sum", "KS_g", "KS_g"], ["sum", "KS_u", "KS_u"], ["ratio", "KS_r", "KS_g", "KS_u"], ["sum", "KY_g", "KY_g"], ["sum", "KY_u", "KY_u"], ["ratio", "KY_r", "KY_g", "KY_u"], ["sum", "LA_g", "LA_g"], ["sum", "LA_u", "LA_u"], ["ratio", "LA_r", "LA_g", "LA_u"], ["sum", "MA_g", "MA_g"], ["sum", "MA_u", "MA_u"], ["ratio", "MA_r", "MA_g", "MA_u"], ["sum", "MD_g", "MD_g"], ["sum", "MD_u", "MD_u"], ["ratio", "MD_r", "MD_g", "MD_u"], ["sum", "ME_g", "ME_g"], ["sum", "ME_u", "ME_u"], ["ratio", "ME_r", "ME_g", "ME_u"], ["sum", "MI_g", "MI_g"], ["sum", "MI_u", "MI_u"], ["ratio", "MI_r", "MI_g", "MI_u"], ["sum", "MN_g", "MN_g"], ["sum", "MN_u", "MN_u"], ["ratio", "MN_r", "MN_g", "MN_u"], ["sum", "MO_g", "MO_g"], ["sum", "MO_u", "MO_u"], ["ratio", "MO_r", "MO_g", "MO_u"], ["sum", "MS_g", "MS_g"], ["sum", "MS_u", "MS_u"], ["ratio", "MS_r", "MS_g", "MS_u"], ["sum", "MT_g", "MT_g"], ["sum", "MT_u", "MT_u"], ["ratio", "MT_r", "MT_g", "MT_u"], ["sum", "NC_g", "NC_g"], ["sum", "NC_u", "NC_u"], ["ratio", "NC_r", "NC_g", "NC_u"], ["sum", "ND_g", "ND_g"], ["sum", "ND_u", "ND_u"], ["ratio", "ND_r", "ND_g", "ND_u"], ["sum", "NE_g", "NE_g"], ["sum", "NE_u", "NE_u"], ["ratio", "NE_r", "NE_g", "NE_u"], ["sum", "NH_g", "NH_g"], ["sum", "NH_u", "NH_u"], ["ratio", "NH_r", "NH_g", "NH_u"], ["sum", "NJ_g", "NJ_g"], ["sum", "NJ_u", "NJ_u"], ["ratio", "NJ_r", "NJ_g", "NJ_u"], ["sum", "NM_g", "NM_g"], ["sum", "NM_u", "NM_u"], ["ratio", "NM_r", "NM_g", "NM_u"], ["sum", "NV_g", "NV_g"], ["sum", "NV_u", "NV_u"], ["ratio", "NV_r", "NV_g", "NV_u"], ["sum", "NY_g", "NY_g"], ["sum", "NY_u", "NY_u"], ["ratio", "NY_r", "NY_g", "NY_u"], ["sum", "OH_g", "OH_g"], ["sum", "OH_u", "OH_u"], ["ratio", "OH_r", "OH_g", "OH_u"], ["sum", "OK_g", "OK_g"], ["sum", "OK_u", "OK_u"], ["ratio", "OK_r", "OK_g", "OK_u"], ["sum", "OR_g", "OR_g"], ["sum", "OR_u", "OR_u"], ["ratio", "OR_r", "OR_g", "OR_u"], ["sum", "PA_g", "PA_g"], ["sum", "PA_u", "PA_u"], ["ratio", "PA_r", "PA_g", "PA_u"], ["sum", "RI_g", "RI_g"], ["sum", "RI_u", "RI_u"], ["ratio", "RI_r", "RI_g", "RI_u"], ["sum", "SC_g", "SC_g"], ["sum", "SC_u", "SC_u"], ["ratio", "SC_r", "SC_g", "SC_u"], ["sum", "SD_g", "SD_g"], ["sum", "SD_u", "SD_u"], ["ratio", "SD_r", "SD_g", "SD_u"], ["sum", "TN_g", "TN_g"], ["sum", "TN_u", "TN_u"], ["ratio", "TN_r", "TN_g", "TN_u"], ["sum", "TX_g", "TX_g"], ["sum", "TX_u", "TX_u"], ["ratio", "TX_r", "TX_g", "TX_u"], ["sum", "UT_g", "UT_g"], ["sum", "UT_u", "UT_u"], ["ratio", "UT_r", "UT_g", "UT_u"], ["sum", "VA_g", "VA_g"], ["sum", "VA_u", "VA_u"], ["ratio", "VA_r", "VA_g", "VA_u"], ["sum", "VT_g", "VT_g"], ["sum", "VT_u", "VT_u"], ["ratio", "VT_r", "VT_g", "VT_u"], ["sum", "WA_g", "WA_g"], ["sum", "WA_u", "WA_u"], ["ratio", "WA_r", "WA_g", "WA_u"], ["sum", "WI_g", "WI_g"], ["sum", "WI_u", "WI_u"], ["ratio", "WI_r", "WI_g", "WI_u"], ["sum", "WV_g", "WV_g"], ["sum", "WV_u", "WV_u"], ["ratio", "WV_r", "WV_g", "WV_u"], ["sum", "WY_g", "WY_g"], ["sum", "WY_u", "WY_u"], ["ratio", "WY_r", "WY_g", "WY_u"], ["sum", "US_g", "US_g"], ["sum", "US_u", "US_u"], ["ratio", "US_r", "US_g", "US_u"]]
EXPECTED = {"AK_g": 7537732.25, "AK_u": 6052069.97, "AK_r": 1.2454800237545833, "AL_g": 142994795.07, "AL_u": 88781780.99000001, "AL_r": 1.6106321981320277, "AR_g": 68607241.02, "AR_u": 52936686.0, "AR_r": 1.296024481396512, "AZ_g": 116470875.97, "AZ_u": 92082779.01, "AZ_r": 1.264849706125306, "CA_g": 205105814.24, "CA_u": 242973989.0, "CA_r": 0.8441472072140199, "CO_g": 56644901.15, "CO_u": 56894225.98, "CO_r": 0.9956177480982403, "CT_g": 43773266.27, "CT_u": 27719996.03, "CT_r": 1.579122385970991, "DC_g": 198158.72, "DC_u": 10250948.01, "DC_r": 0.01933077016942163, "DE_g": 5461634.0200000005, "DE_u": 11569836.98, "DE_r": 0.472057992644249, "FL_g": 268262996.45, "FL_u": 259077420.01, "FL_r": 1.0354549479443074, "GA_g": 145688390.72, "GA_u": 153163001.98, "GA_r": 0.9511983235939968, "HI_g": 9323134.87, "HI_u": 9178678.02, "HI_r": 1.015738306724044, "IA_g": 74504731.93, "IA_u": 58952691.99, "IA_r": 1.2638054245705703, "ID_g": 20285349.3, "ID_u": 26808107.009999998, "ID_r": 0.7566871205204131, "IL_g": 191820799.09, "IL_u": 136323455.98, "IL_r": 1.407100470796031, "IN_g": 106896527.33, "IN_u": 103504028.98, "IN_r": 1.0327764859342385, "KS_g": 61984540.02, "KS_u": 41529087.95, "KS_r": 1.4925572190419365, "KY_g": 74373406.58, "KY_u": 76156122.98, "KY_r": 0.976591292594186, "LA_g": 102391851.00999999, "LA_u": 97288589.01, "LA_r": 1.0524548875868212, "MA_g": 22455567.38, "MA_u": 51640516.980000004, "MA_r": 0.43484396929443747, "MD_g": 37605845.97, "MD_u": 59635939.02, "MD_r": 0.6305903216747906, "ME_g": 14843055.42, "ME_u": 11220316.0, "ME_r": 1.3228732078490482, "MI_g": 128531694.39, "MI_u": 100460616.02, "MI_r": 1.2794237133128024, "MN_g": 58830394.84, "MN_u": 65061536.0, "MN_r": 0.9042269589208592, "MO_g": 71526875.37, "MO_u": 80043851.98, "MO_r": 0.8935961176365166, "MS_g": 78429347.65, "MS_u": 49466436.0, "MS_r": 1.585506335043018, "MT_g": 26725203.009999998, "MT_u": 15352668.0, "MT_r": 1.7407530085324583, "NC_g": 134695641.93, "NC_u": 140436905.01, "NC_r": 0.9591185587606679, "ND_g": 42873330.01, "ND_u": 30276856.02, "ND_r": 1.4160429993682018, "NE_g": 39808303.87, "NE_u": 37554507.99, "NE_r": 1.060013990347048, "NH_g": 19112245.580000002, "NH_u": 11110327.01, "NH_r": 1.72022349682397, "NJ_g": 60963388.35, "NJ_u": 74000549.01, "NJ_r": 0.8238234603065142, "NM_g": 39439512.81, "NM_u": 31509274.009999998, "NM_r": 1.2516795149733762, "NV_g": 45192785.01, "NV_u": 39842342.03, "NV_r": 1.1342903731906946, "NY_g": 130936043.14, "NY_u": 143761123.01, "NY_r": 0.910788956002327, "OH_g": 145331001.56, "OH_u": 161909384.04, "OH_r": 0.8976070313756226, "OK_g": 89894620.03, "OK_u": 74470647.0, "OK_r": 1.207114798264073, "OR_g": 64282545.17, "OR_u": 61544832.99, "OR_r": 1.0444832173067207, "PA_g": 245720750.91, "PA_u": 143390782.06, "PA_r": 1.71364398310612, "RI_g": 9812010.14, "RI_u": 7438310.99, "RI_r": 1.319118030046227, "SC_g": 103942989.53999999, "SC_u": 84955054.03, "SC_r": 1.223505661043954, "SD_g": 21865727.34, "SD_u": 13852628.99, "SD_r": 1.5784532564746037, "TN_g": 75446353.13, "TN_u": 107052930.98, "TN_r": 0.7047574731428432, "TX_g": 600981979.53, "TX_u": 533260492.95, "TX_r": 1.1269951317889018, "UT_g": 38144054.78, "UT_u": 35294350.01, "UT_r": 1.0807411035815249, "VA_g": 106388642.5, "VA_u": 147590481.02, "VA_r": 0.7208367488522736, "VT_g": 2033030.3699999999, "VT_u": 5486548.0, "VT_r": 0.37054817892780667, "WA_g": 101670382.0, "WA_u": 90115305.01, "WA_r": 1.1282254661260676, "WI_g": 66253086.199999996, "WI_u": 69937923.01, "WI_r": 0.9473127503447144, "WV_g": 53389455.5, "WV_u": 33677743.019999996, "WV_r": 1.5853038449843249, "WY_g": 45576516.81, "WY_u": 17314680.0, "WY_r": 2.632247134223676, "US_g": 4425028525.98, "US_u": 4079909353.79, "US_r": 1.084589911751202}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q169.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
