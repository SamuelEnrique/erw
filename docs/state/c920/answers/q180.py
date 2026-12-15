"""Reprint the figures of question q180 of chain 920 from q180.csv alone.

In which states do dams make most of the electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q180.py [q180.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_p", "AK_p"], ["sum", "AK_a", "AK_a"], ["share", "AK_sh", "AK_p", "AK_a"], ["sum", "AL_p", "AL_p"], ["sum", "AL_a", "AL_a"], ["share", "AL_sh", "AL_p", "AL_a"], ["sum", "AR_p", "AR_p"], ["sum", "AR_a", "AR_a"], ["share", "AR_sh", "AR_p", "AR_a"], ["sum", "AZ_p", "AZ_p"], ["sum", "AZ_a", "AZ_a"], ["share", "AZ_sh", "AZ_p", "AZ_a"], ["sum", "CA_p", "CA_p"], ["sum", "CA_a", "CA_a"], ["share", "CA_sh", "CA_p", "CA_a"], ["sum", "CO_p", "CO_p"], ["sum", "CO_a", "CO_a"], ["share", "CO_sh", "CO_p", "CO_a"], ["sum", "CT_p", "CT_p"], ["sum", "CT_a", "CT_a"], ["share", "CT_sh", "CT_p", "CT_a"], ["sum", "FL_p", "FL_p"], ["sum", "FL_a", "FL_a"], ["share", "FL_sh", "FL_p", "FL_a"], ["sum", "GA_p", "GA_p"], ["sum", "GA_a", "GA_a"], ["share", "GA_sh", "GA_p", "GA_a"], ["sum", "HI_p", "HI_p"], ["sum", "HI_a", "HI_a"], ["share", "HI_sh", "HI_p", "HI_a"], ["sum", "IA_p", "IA_p"], ["sum", "IA_a", "IA_a"], ["share", "IA_sh", "IA_p", "IA_a"], ["sum", "ID_p", "ID_p"], ["sum", "ID_a", "ID_a"], ["share", "ID_sh", "ID_p", "ID_a"], ["sum", "IL_p", "IL_p"], ["sum", "IL_a", "IL_a"], ["share", "IL_sh", "IL_p", "IL_a"], ["sum", "IN_p", "IN_p"], ["sum", "IN_a", "IN_a"], ["share", "IN_sh", "IN_p", "IN_a"], ["sum", "KS_p", "KS_p"], ["sum", "KS_a", "KS_a"], ["share", "KS_sh", "KS_p", "KS_a"], ["sum", "KY_p", "KY_p"], ["sum", "KY_a", "KY_a"], ["share", "KY_sh", "KY_p", "KY_a"], ["sum", "LA_p", "LA_p"], ["sum", "LA_a", "LA_a"], ["share", "LA_sh", "LA_p", "LA_a"], ["sum", "MA_p", "MA_p"], ["sum", "MA_a", "MA_a"], ["share", "MA_sh", "MA_p", "MA_a"], ["sum", "MD_p", "MD_p"], ["sum", "MD_a", "MD_a"], ["share", "MD_sh", "MD_p", "MD_a"], ["sum", "ME_p", "ME_p"], ["sum", "ME_a", "ME_a"], ["share", "ME_sh", "ME_p", "ME_a"], ["sum", "MI_p", "MI_p"], ["sum", "MI_a", "MI_a"], ["share", "MI_sh", "MI_p", "MI_a"], ["sum", "MN_p", "MN_p"], ["sum", "MN_a", "MN_a"], ["share", "MN_sh", "MN_p", "MN_a"], ["sum", "MO_p", "MO_p"], ["sum", "MO_a", "MO_a"], ["share", "MO_sh", "MO_p", "MO_a"], ["sum", "MT_p", "MT_p"], ["sum", "MT_a", "MT_a"], ["share", "MT_sh", "MT_p", "MT_a"], ["sum", "NC_p", "NC_p"], ["sum", "NC_a", "NC_a"], ["share", "NC_sh", "NC_p", "NC_a"], ["sum", "ND_p", "ND_p"], ["sum", "ND_a", "ND_a"], ["share", "ND_sh", "ND_p", "ND_a"], ["sum", "NE_p", "NE_p"], ["sum", "NE_a", "NE_a"], ["share", "NE_sh", "NE_p", "NE_a"], ["sum", "NH_p", "NH_p"], ["sum", "NH_a", "NH_a"], ["share", "NH_sh", "NH_p", "NH_a"], ["sum", "NJ_p", "NJ_p"], ["sum", "NJ_a", "NJ_a"], ["share", "NJ_sh", "NJ_p", "NJ_a"], ["sum", "NM_p", "NM_p"], ["sum", "NM_a", "NM_a"], ["share", "NM_sh", "NM_p", "NM_a"], ["sum", "NV_p", "NV_p"], ["sum", "NV_a", "NV_a"], ["share", "NV_sh", "NV_p", "NV_a"], ["sum", "NY_p", "NY_p"], ["sum", "NY_a", "NY_a"], ["share", "NY_sh", "NY_p", "NY_a"], ["sum", "OH_p", "OH_p"], ["sum", "OH_a", "OH_a"], ["share", "OH_sh", "OH_p", "OH_a"], ["sum", "OK_p", "OK_p"], ["sum", "OK_a", "OK_a"], ["share", "OK_sh", "OK_p", "OK_a"], ["sum", "OR_p", "OR_p"], ["sum", "OR_a", "OR_a"], ["share", "OR_sh", "OR_p", "OR_a"], ["sum", "PA_p", "PA_p"], ["sum", "PA_a", "PA_a"], ["share", "PA_sh", "PA_p", "PA_a"], ["sum", "SC_p", "SC_p"], ["sum", "SC_a", "SC_a"], ["share", "SC_sh", "SC_p", "SC_a"], ["sum", "SD_p", "SD_p"], ["sum", "SD_a", "SD_a"], ["share", "SD_sh", "SD_p", "SD_a"], ["sum", "TN_p", "TN_p"], ["sum", "TN_a", "TN_a"], ["share", "TN_sh", "TN_p", "TN_a"], ["sum", "TX_p", "TX_p"], ["sum", "TX_a", "TX_a"], ["share", "TX_sh", "TX_p", "TX_a"], ["sum", "UT_p", "UT_p"], ["sum", "UT_a", "UT_a"], ["share", "UT_sh", "UT_p", "UT_a"], ["sum", "VA_p", "VA_p"], ["sum", "VA_a", "VA_a"], ["share", "VA_sh", "VA_p", "VA_a"], ["sum", "VT_p", "VT_p"], ["sum", "VT_a", "VT_a"], ["share", "VT_sh", "VT_p", "VT_a"], ["sum", "WA_p", "WA_p"], ["sum", "WA_a", "WA_a"], ["share", "WA_sh", "WA_p", "WA_a"], ["sum", "WI_p", "WI_p"], ["sum", "WI_a", "WI_a"], ["share", "WI_sh", "WI_p", "WI_a"], ["sum", "WV_p", "WV_p"], ["sum", "WV_a", "WV_a"], ["share", "WV_sh", "WV_p", "WV_a"], ["sum", "WY_p", "WY_p"], ["sum", "WY_a", "WY_a"], ["share", "WY_sh", "WY_p", "WY_a"], ["sum", "US_p", "US_p"], ["sum", "US_a", "US_a"], ["share", "US_sh", "US_p", "US_a"]]
EXPECTED = {"AK_p": 1772606.93, "AK_a": 7537732.25, "AK_sh": 23.51644859765349, "AL_p": 8582855.84, "AL_a": 142994795.07, "AL_sh": 6.002215560222628, "AR_p": 3920304.0, "AR_a": 68607241.02, "AR_sh": 5.714125712848845, "AZ_p": 4782575.0, "AZ_a": 116470875.97, "AZ_sh": 4.106241118364966, "CA_p": 28146479.74, "CA_a": 205105814.24, "CA_sh": 13.722906805101594, "CO_p": 1725375.28, "CO_a": 56644901.15, "CO_sh": 3.0459498471558373, "CT_p": 292042.66, "CT_a": 43773266.27, "CT_sh": 0.6671712780093619, "FL_p": 228459.0, "FL_a": 268262996.45, "FL_sh": 0.08516232317660746, "GA_p": 2740445.54, "GA_a": 145688390.72, "GA_sh": 1.8810321992415238, "HI_p": 70279.0, "HI_a": 9323134.87, "HI_sh": 0.7538129714946407, "IA_p": 1149742.0, "IA_a": 74504731.93, "IA_sh": 1.5431798359870965, "ID_p": 8850664.959999999, "ID_a": 20285349.3, "ID_sh": 43.63082355204995, "IL_p": 99231.0, "IL_a": 191820799.09, "IL_sh": 0.05173109510061108, "IN_p": 304997.95, "IN_a": 106896527.33, "IN_sh": 0.28532072801433633, "KS_p": 23330.0, "KS_a": 61984540.02, "KS_sh": 0.03763841756746491, "KY_p": 4441156.83, "KY_a": 74373406.58, "KY_sh": 5.9714312335859665, "LA_p": 989487.0, "LA_a": 102391851.00999999, "LA_sh": 0.9663728023662379, "MA_p": 764848.87, "MA_a": 22455567.38, "MA_sh": 3.406054530072622, "MD_p": 1563346.0, "MD_a": 37605845.97, "MD_sh": 4.15718875529926, "ME_p": 2548654.0, "ME_a": 14843055.42, "ME_sh": 17.170683042561866, "MI_p": 1285683.83, "MI_a": 128531694.39, "MI_sh": 1.0002854440702282, "MN_p": 774715.28, "MN_a": 58830394.84, "MN_sh": 1.3168622820006217, "MO_p": 1170100.0, "MO_a": 71526875.37, "MO_sh": 1.6358885998405663, "MT_p": 8441048.0, "MT_a": 26725203.009999998, "MT_sh": 31.58459824174784, "NC_p": 4153183.0100000002, "NC_a": 134695641.93, "NC_sh": 3.0833833600632516, "ND_p": 2004511.0, "ND_a": 42873330.01, "ND_sh": 4.675426423682176, "NE_p": 1151440.0, "NE_a": 39808303.87, "NE_sh": 2.89246184353948, "NH_p": 1097983.0, "NH_a": 19112245.580000002, "NH_sh": 5.74491885531747, "NJ_p": 6342.0, "NJ_a": 60963388.35, "NJ_sh": 0.01040296507731759, "NM_p": 125049.0, "NM_a": 39439512.81, "NM_sh": 0.3170652756346764, "NV_p": 1880946.75, "NV_a": 45192785.01, "NV_sh": 4.16205097690659, "NY_p": 24935141.41, "NY_a": 130936043.14, "NY_sh": 19.04375664028486, "OH_p": 482809.94, "OH_a": 145331001.56, "OH_sh": 0.3322140044570405, "OK_p": 2455645.0, "OK_a": 89894620.03, "OK_sh": 2.7316929524597713, "OR_p": 28706260.0, "OR_a": 64282545.17, "OR_sh": 44.656383663845524, "PA_p": 2532698.0, "PA_a": 245720750.91, "PA_sh": 1.0307220658493144, "SC_p": 1782578.6, "SC_a": 103942989.53999999, "SC_sh": 1.7149579859967536, "SD_p": 4194374.0, "SD_a": 21865727.34, "SD_sh": 19.182412433758994, "TN_p": 8839988.0, "TN_a": 75446353.13, "TN_sh": 11.716918887740016, "TX_p": 884889.0, "TX_a": 600981979.53, "TX_sh": 0.1472405213700468, "UT_p": 527509.4400000001, "UT_a": 38144054.78, "UT_sh": 1.382940128002826, "VA_p": 1035572.37, "VA_a": 106388642.5, "VA_sh": 0.973386205205128, "VT_p": 1010947.0, "VT_a": 2033030.3699999999, "VT_sh": 49.72611402750467, "WA_p": 64661722.05, "WA_a": 101670382.0, "WA_sh": 63.59936962762666, "WI_p": 1898727.0, "WI_a": 66253086.199999996, "WI_sh": 2.8658695147698645, "WV_p": 1422753.0, "WV_a": 53389455.5, "WV_sh": 2.66485767025663, "WY_p": 829623.0, "WY_a": 45576516.81, "WY_sh": 1.820286099217594, "US_p": 241302575.78, "US_a": 4425028525.98, "US_sh": 5.4531304004771215}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q180.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
