"""Reprint the figures of question q66 of chain 920 from q66.csv alone.

Which state's homes use the most electricity each, and which the least?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q66.py [q66.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_mwh", "AK_mwh"], ["mean", "AK_cust", "AK_cust"], ["ratio", "AK_mwh_per_home", "AK_mwh", "AK_cust"], ["sum", "AL_mwh", "AL_mwh"], ["mean", "AL_cust", "AL_cust"], ["ratio", "AL_mwh_per_home", "AL_mwh", "AL_cust"], ["sum", "AR_mwh", "AR_mwh"], ["mean", "AR_cust", "AR_cust"], ["ratio", "AR_mwh_per_home", "AR_mwh", "AR_cust"], ["sum", "AZ_mwh", "AZ_mwh"], ["mean", "AZ_cust", "AZ_cust"], ["ratio", "AZ_mwh_per_home", "AZ_mwh", "AZ_cust"], ["sum", "CA_mwh", "CA_mwh"], ["mean", "CA_cust", "CA_cust"], ["ratio", "CA_mwh_per_home", "CA_mwh", "CA_cust"], ["sum", "CT_mwh", "CT_mwh"], ["mean", "CT_cust", "CT_cust"], ["ratio", "CT_mwh_per_home", "CT_mwh", "CT_cust"], ["sum", "DC_mwh", "DC_mwh"], ["mean", "DC_cust", "DC_cust"], ["ratio", "DC_mwh_per_home", "DC_mwh", "DC_cust"], ["sum", "DE_mwh", "DE_mwh"], ["mean", "DE_cust", "DE_cust"], ["ratio", "DE_mwh_per_home", "DE_mwh", "DE_cust"], ["sum", "FL_mwh", "FL_mwh"], ["mean", "FL_cust", "FL_cust"], ["ratio", "FL_mwh_per_home", "FL_mwh", "FL_cust"], ["sum", "GA_mwh", "GA_mwh"], ["mean", "GA_cust", "GA_cust"], ["ratio", "GA_mwh_per_home", "GA_mwh", "GA_cust"], ["sum", "HI_mwh", "HI_mwh"], ["mean", "HI_cust", "HI_cust"], ["ratio", "HI_mwh_per_home", "HI_mwh", "HI_cust"], ["sum", "IA_mwh", "IA_mwh"], ["mean", "IA_cust", "IA_cust"], ["ratio", "IA_mwh_per_home", "IA_mwh", "IA_cust"], ["sum", "ID_mwh", "ID_mwh"], ["mean", "ID_cust", "ID_cust"], ["ratio", "ID_mwh_per_home", "ID_mwh", "ID_cust"], ["sum", "IL_mwh", "IL_mwh"], ["mean", "IL_cust", "IL_cust"], ["ratio", "IL_mwh_per_home", "IL_mwh", "IL_cust"], ["sum", "IN_mwh", "IN_mwh"], ["mean", "IN_cust", "IN_cust"], ["ratio", "IN_mwh_per_home", "IN_mwh", "IN_cust"], ["sum", "KS_mwh", "KS_mwh"], ["mean", "KS_cust", "KS_cust"], ["ratio", "KS_mwh_per_home", "KS_mwh", "KS_cust"], ["sum", "KY_mwh", "KY_mwh"], ["mean", "KY_cust", "KY_cust"], ["ratio", "KY_mwh_per_home", "KY_mwh", "KY_cust"], ["sum", "LA_mwh", "LA_mwh"], ["mean", "LA_cust", "LA_cust"], ["ratio", "LA_mwh_per_home", "LA_mwh", "LA_cust"], ["sum", "MA_mwh", "MA_mwh"], ["mean", "MA_cust", "MA_cust"], ["ratio", "MA_mwh_per_home", "MA_mwh", "MA_cust"], ["sum", "MD_mwh", "MD_mwh"], ["mean", "MD_cust", "MD_cust"], ["ratio", "MD_mwh_per_home", "MD_mwh", "MD_cust"], ["sum", "ME_mwh", "ME_mwh"], ["mean", "ME_cust", "ME_cust"], ["ratio", "ME_mwh_per_home", "ME_mwh", "ME_cust"], ["sum", "MI_mwh", "MI_mwh"], ["mean", "MI_cust", "MI_cust"], ["ratio", "MI_mwh_per_home", "MI_mwh", "MI_cust"], ["sum", "MN_mwh", "MN_mwh"], ["mean", "MN_cust", "MN_cust"], ["ratio", "MN_mwh_per_home", "MN_mwh", "MN_cust"], ["sum", "MO_mwh", "MO_mwh"], ["mean", "MO_cust", "MO_cust"], ["ratio", "MO_mwh_per_home", "MO_mwh", "MO_cust"], ["sum", "MS_mwh", "MS_mwh"], ["mean", "MS_cust", "MS_cust"], ["ratio", "MS_mwh_per_home", "MS_mwh", "MS_cust"], ["sum", "MT_mwh", "MT_mwh"], ["mean", "MT_cust", "MT_cust"], ["ratio", "MT_mwh_per_home", "MT_mwh", "MT_cust"], ["sum", "NC_mwh", "NC_mwh"], ["mean", "NC_cust", "NC_cust"], ["ratio", "NC_mwh_per_home", "NC_mwh", "NC_cust"], ["sum", "ND_mwh", "ND_mwh"], ["mean", "ND_cust", "ND_cust"], ["ratio", "ND_mwh_per_home", "ND_mwh", "ND_cust"], ["sum", "NE_mwh", "NE_mwh"], ["mean", "NE_cust", "NE_cust"], ["ratio", "NE_mwh_per_home", "NE_mwh", "NE_cust"], ["sum", "NH_mwh", "NH_mwh"], ["mean", "NH_cust", "NH_cust"], ["ratio", "NH_mwh_per_home", "NH_mwh", "NH_cust"], ["sum", "NJ_mwh", "NJ_mwh"], ["mean", "NJ_cust", "NJ_cust"], ["ratio", "NJ_mwh_per_home", "NJ_mwh", "NJ_cust"], ["sum", "NV_mwh", "NV_mwh"], ["mean", "NV_cust", "NV_cust"], ["ratio", "NV_mwh_per_home", "NV_mwh", "NV_cust"], ["sum", "NY_mwh", "NY_mwh"], ["mean", "NY_cust", "NY_cust"], ["ratio", "NY_mwh_per_home", "NY_mwh", "NY_cust"], ["sum", "OH_mwh", "OH_mwh"], ["mean", "OH_cust", "OH_cust"], ["ratio", "OH_mwh_per_home", "OH_mwh", "OH_cust"], ["sum", "OK_mwh", "OK_mwh"], ["mean", "OK_cust", "OK_cust"], ["ratio", "OK_mwh_per_home", "OK_mwh", "OK_cust"], ["sum", "OR_mwh", "OR_mwh"], ["mean", "OR_cust", "OR_cust"], ["ratio", "OR_mwh_per_home", "OR_mwh", "OR_cust"], ["sum", "PA_mwh", "PA_mwh"], ["mean", "PA_cust", "PA_cust"], ["ratio", "PA_mwh_per_home", "PA_mwh", "PA_cust"], ["sum", "RI_mwh", "RI_mwh"], ["mean", "RI_cust", "RI_cust"], ["ratio", "RI_mwh_per_home", "RI_mwh", "RI_cust"], ["sum", "SC_mwh", "SC_mwh"], ["mean", "SC_cust", "SC_cust"], ["ratio", "SC_mwh_per_home", "SC_mwh", "SC_cust"], ["sum", "SD_mwh", "SD_mwh"], ["mean", "SD_cust", "SD_cust"], ["ratio", "SD_mwh_per_home", "SD_mwh", "SD_cust"], ["sum", "TN_mwh", "TN_mwh"], ["mean", "TN_cust", "TN_cust"], ["ratio", "TN_mwh_per_home", "TN_mwh", "TN_cust"], ["sum", "TX_mwh", "TX_mwh"], ["mean", "TX_cust", "TX_cust"], ["ratio", "TX_mwh_per_home", "TX_mwh", "TX_cust"], ["sum", "UT_mwh", "UT_mwh"], ["mean", "UT_cust", "UT_cust"], ["ratio", "UT_mwh_per_home", "UT_mwh", "UT_cust"], ["sum", "VA_mwh", "VA_mwh"], ["mean", "VA_cust", "VA_cust"], ["ratio", "VA_mwh_per_home", "VA_mwh", "VA_cust"], ["sum", "VT_mwh", "VT_mwh"], ["mean", "VT_cust", "VT_cust"], ["ratio", "VT_mwh_per_home", "VT_mwh", "VT_cust"], ["sum", "WA_mwh", "WA_mwh"], ["mean", "WA_cust", "WA_cust"], ["ratio", "WA_mwh_per_home", "WA_mwh", "WA_cust"], ["sum", "WI_mwh", "WI_mwh"], ["mean", "WI_cust", "WI_cust"], ["ratio", "WI_mwh_per_home", "WI_mwh", "WI_cust"], ["sum", "WV_mwh", "WV_mwh"], ["mean", "WV_cust", "WV_cust"], ["ratio", "WV_mwh_per_home", "WV_mwh", "WV_cust"], ["sum", "WY_mwh", "WY_mwh"], ["mean", "WY_cust", "WY_cust"], ["ratio", "WY_mwh_per_home", "WY_mwh", "WY_cust"], ["sum", "US_mwh", "US_mwh"], ["mean", "US_cust", "US_cust"], ["ratio", "US_mwh_per_home", "US_mwh", "US_cust"]]
EXPECTED = {"AK_mwh": 1580359.69, "AK_cust": 304998.8888888889, "AK_mwh_per_home": 5.181526056561226, "AL_mwh": 26725274.15, "AL_cust": 2449342.222222222, "AL_mwh_per_home": 10.911204611396801, "AR_mwh": 15509023.62, "AR_cust": 1506214.6666666667, "AR_mwh_per_home": 10.296688754413934, "AZ_mwh": 33505709.09, "AZ_cust": 3206688.5555555555, "AZ_mwh_per_home": 10.448694505099878, "CA_mwh": 67971743.2, "CA_cust": 14303813.666666666, "CA_mwh_per_home": 4.752001444090401, "CT_mwh": 10382082.6, "CT_cust": 1607822.0, "CT_mwh_per_home": 6.45723382314709, "DC_mwh": 1957448.96, "DC_cust": 326777.6666666667, "DC_mwh_per_home": 5.990155263568603, "DE_mwh": 4265258.97, "DE_cust": 482082.77777777775, "DE_mwh_per_home": 8.847565535656049, "FL_mwh": 112216289.08, "FL_cust": 10768701.333333334, "FL_mwh_per_home": 10.420596282361995, "GA_mwh": 50853846.22, "GA_cust": 4906851.777777778, "GA_mwh_per_home": 10.363843972281298, "HI_mwh": 2063896.42, "HI_cust": 451185.8888888889, "HI_mwh_per_home": 4.574381581575271, "IA_mwh": 11742063.69, "IA_cust": 1485097.4444444445, "IA_mwh_per_home": 7.906594771895626, "ID_mwh": 7373157.22, "ID_cust": 905020.2222222222, "ID_mwh_per_home": 8.14695300608384, "IL_mwh": 36227983.480000004, "IL_cust": 5416957.888888889, "IL_mwh_per_home": 6.687883535943637, "IN_mwh": 26668394.93, "IN_cust": 3035720.222222222, "IN_mwh_per_home": 8.784865856471477, "KS_mwh": 11827857.21, "KS_cust": 1357588.6666666667, "KS_mwh_per_home": 8.71240125997909, "KY_mwh": 21439255.75, "KY_cust": 2029650.0, "KY_mwh_per_home": 10.563030941295297, "LA_mwh": 25356337.0, "LA_cust": 2176801.0, "LA_mwh_per_home": 11.648440532689943, "MA_mwh": 16737355.28, "MA_cust": 2939363.888888889, "MA_mwh_per_home": 5.694210010291342, "MD_mwh": 22006676.37, "MD_cust": 2481959.888888889, "MD_mwh_per_home": 8.866652708014486, "ME_mwh": 3624203.0, "ME_cust": 756073.6666666666, "ME_mwh_per_home": 4.793452225334304, "MI_mwh": 26568824.21, "MI_cust": 4558929.666666667, "MI_mwh_per_home": 5.827864466579107, "MN_mwh": 18041782.31, "MN_cust": 2638849.777777778, "MN_mwh_per_home": 6.836987259348011, "MO_mwh": 29104654.45, "MO_cust": 2909998.3333333335, "MO_mwh_per_home": 10.001605195650168, "MS_mwh": 15323555.52, "MS_cust": 1358536.0, "MS_mwh_per_home": 11.279462244651596, "MT_mwh": 4274520.13, "MT_cust": 573057.5555555555, "MT_mwh_per_home": 7.459146273459443, "NC_mwh": 51829787.78, "NC_cust": 5236271.111111111, "NC_mwh_per_home": 9.898224648838317, "ND_mwh": 3816111.7800000003, "ND_cust": 401778.6666666667, "ND_mwh_per_home": 9.49804481074157, "NE_mwh": 8311969.65, "NE_cust": 931855.1111111111, "NE_mwh_per_home": 8.919809046375354, "NH_mwh": 3917766.66, "NH_cust": 663348.7777777778, "NH_mwh_per_home": 5.906043383579512, "NJ_mwh": 24487093.68, "NJ_cust": 3811989.777777778, "NJ_mwh_per_home": 6.423703920390599, "NV_mwh": 12230290.48, "NV_cust": 1350749.2222222222, "NV_mwh_per_home": 9.054449396520104, "NY_mwh": 41366994.68, "NY_cust": 7499126.0, "NY_mwh_per_home": 5.516242116748005, "OH_mwh": 41553351.57, "OH_cust": 5126517.444444444, "OH_mwh_per_home": 8.105571086085146, "OK_mwh": 20371802.64, "OK_cust": 1921316.111111111, "OK_mwh_per_home": 10.603045757118458, "OR_mwh": 14213509.29, "OR_cust": 1903891.6666666667, "OR_mwh_per_home": 7.465503179014911, "PA_mwh": 42982470.0, "PA_cust": 5562472.777777778, "PA_mwh_per_home": 7.727223434102199, "RI_mwh": 2500618.65, "RI_cust": 483989.1111111111, "RI_mwh_per_home": 5.166683697199799, "SC_mwh": 27375595.89, "SC_cust": 2660575.6666666665, "SC_mwh_per_home": 10.28935062173888, "SD_mwh": 4056695.75, "SD_cust": 448712.8888888889, "SD_mwh_per_home": 9.040738187942996, "TN_mwh": 36307236.58, "TN_cust": 3147596.777777778, "TN_mwh_per_home": 11.534907150855938, "TX_mwh": 138964799.19, "TX_cust": 12892143.333333334, "TX_mwh_per_home": 10.779029956229154, "UT_mwh": 9729479.02, "UT_cust": 1282353.2222222222, "UT_mwh_per_home": 7.587206747248266, "VA_mwh": 36987917.48, "VA_cust": 3719088.0, "VA_mwh_per_home": 9.945426803560443, "VT_mwh": 1661314.69, "VT_cust": 313589.22222222225, "VT_mwh_per_home": 5.297741670543523, "WA_mwh": 28372061.32, "WA_cust": 3433460.3333333335, "WA_mwh_per_home": 8.263401514953669, "WI_mwh": 17661087.17, "WI_cust": 2895082.222222222, "WI_mwh_per_home": 6.100374985703727, "WV_mwh": 8354956.13, "WV_cust": 868326.1111111111, "WV_mwh_per_home": 9.621910504693897, "WY_mwh": 2182671.67, "WY_cust": 292223.77777777775, "WY_mwh_per_home": 7.469178882697963, "US_mwh": 1204880777.0, "US_cust": 145254094.66666666, "US_mwh_per_home": 8.294986656073247}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q66.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
