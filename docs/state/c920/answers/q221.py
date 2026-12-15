"""Reprint the figures of question q221 of chain 920 from q221.csv alone.

Does a home in the South pay more for electricity over a year than a home in New England, though its kilowatt-hour is cheaper?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q221.py [q221.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_mwh", "AK_mwh"], ["mean", "AK_cus", "AK_cus"], ["ratio", "AK_mwh_home", "AK_mwh", "AK_cus"], ["sum", "AL_mwh", "AL_mwh"], ["mean", "AL_cus", "AL_cus"], ["ratio", "AL_mwh_home", "AL_mwh", "AL_cus"], ["sum", "AR_mwh", "AR_mwh"], ["mean", "AR_cus", "AR_cus"], ["ratio", "AR_mwh_home", "AR_mwh", "AR_cus"], ["sum", "AZ_mwh", "AZ_mwh"], ["mean", "AZ_cus", "AZ_cus"], ["ratio", "AZ_mwh_home", "AZ_mwh", "AZ_cus"], ["sum", "CA_mwh", "CA_mwh"], ["mean", "CA_cus", "CA_cus"], ["ratio", "CA_mwh_home", "CA_mwh", "CA_cus"], ["sum", "CO_mwh", "CO_mwh"], ["mean", "CO_cus", "CO_cus"], ["ratio", "CO_mwh_home", "CO_mwh", "CO_cus"], ["sum", "CT_mwh", "CT_mwh"], ["mean", "CT_cus", "CT_cus"], ["ratio", "CT_mwh_home", "CT_mwh", "CT_cus"], ["sum", "DC_mwh", "DC_mwh"], ["mean", "DC_cus", "DC_cus"], ["ratio", "DC_mwh_home", "DC_mwh", "DC_cus"], ["sum", "DE_mwh", "DE_mwh"], ["mean", "DE_cus", "DE_cus"], ["ratio", "DE_mwh_home", "DE_mwh", "DE_cus"], ["sum", "FL_mwh", "FL_mwh"], ["mean", "FL_cus", "FL_cus"], ["ratio", "FL_mwh_home", "FL_mwh", "FL_cus"], ["sum", "GA_mwh", "GA_mwh"], ["mean", "GA_cus", "GA_cus"], ["ratio", "GA_mwh_home", "GA_mwh", "GA_cus"], ["sum", "HI_mwh", "HI_mwh"], ["mean", "HI_cus", "HI_cus"], ["ratio", "HI_mwh_home", "HI_mwh", "HI_cus"], ["sum", "IA_mwh", "IA_mwh"], ["mean", "IA_cus", "IA_cus"], ["ratio", "IA_mwh_home", "IA_mwh", "IA_cus"], ["sum", "ID_mwh", "ID_mwh"], ["mean", "ID_cus", "ID_cus"], ["ratio", "ID_mwh_home", "ID_mwh", "ID_cus"], ["sum", "IL_mwh", "IL_mwh"], ["mean", "IL_cus", "IL_cus"], ["ratio", "IL_mwh_home", "IL_mwh", "IL_cus"], ["sum", "IN_mwh", "IN_mwh"], ["mean", "IN_cus", "IN_cus"], ["ratio", "IN_mwh_home", "IN_mwh", "IN_cus"], ["sum", "KS_mwh", "KS_mwh"], ["mean", "KS_cus", "KS_cus"], ["ratio", "KS_mwh_home", "KS_mwh", "KS_cus"], ["sum", "KY_mwh", "KY_mwh"], ["mean", "KY_cus", "KY_cus"], ["ratio", "KY_mwh_home", "KY_mwh", "KY_cus"], ["sum", "LA_mwh", "LA_mwh"], ["mean", "LA_cus", "LA_cus"], ["ratio", "LA_mwh_home", "LA_mwh", "LA_cus"], ["sum", "MA_mwh", "MA_mwh"], ["mean", "MA_cus", "MA_cus"], ["ratio", "MA_mwh_home", "MA_mwh", "MA_cus"], ["sum", "MD_mwh", "MD_mwh"], ["mean", "MD_cus", "MD_cus"], ["ratio", "MD_mwh_home", "MD_mwh", "MD_cus"], ["sum", "ME_mwh", "ME_mwh"], ["mean", "ME_cus", "ME_cus"], ["ratio", "ME_mwh_home", "ME_mwh", "ME_cus"], ["sum", "MI_mwh", "MI_mwh"], ["mean", "MI_cus", "MI_cus"], ["ratio", "MI_mwh_home", "MI_mwh", "MI_cus"], ["sum", "MN_mwh", "MN_mwh"], ["mean", "MN_cus", "MN_cus"], ["ratio", "MN_mwh_home", "MN_mwh", "MN_cus"], ["sum", "MO_mwh", "MO_mwh"], ["mean", "MO_cus", "MO_cus"], ["ratio", "MO_mwh_home", "MO_mwh", "MO_cus"], ["sum", "MS_mwh", "MS_mwh"], ["mean", "MS_cus", "MS_cus"], ["ratio", "MS_mwh_home", "MS_mwh", "MS_cus"], ["sum", "MT_mwh", "MT_mwh"], ["mean", "MT_cus", "MT_cus"], ["ratio", "MT_mwh_home", "MT_mwh", "MT_cus"], ["sum", "NC_mwh", "NC_mwh"], ["mean", "NC_cus", "NC_cus"], ["ratio", "NC_mwh_home", "NC_mwh", "NC_cus"], ["sum", "ND_mwh", "ND_mwh"], ["mean", "ND_cus", "ND_cus"], ["ratio", "ND_mwh_home", "ND_mwh", "ND_cus"], ["sum", "NE_mwh", "NE_mwh"], ["mean", "NE_cus", "NE_cus"], ["ratio", "NE_mwh_home", "NE_mwh", "NE_cus"], ["sum", "NH_mwh", "NH_mwh"], ["mean", "NH_cus", "NH_cus"], ["ratio", "NH_mwh_home", "NH_mwh", "NH_cus"], ["sum", "NJ_mwh", "NJ_mwh"], ["mean", "NJ_cus", "NJ_cus"], ["ratio", "NJ_mwh_home", "NJ_mwh", "NJ_cus"], ["sum", "NM_mwh", "NM_mwh"], ["mean", "NM_cus", "NM_cus"], ["ratio", "NM_mwh_home", "NM_mwh", "NM_cus"], ["sum", "NV_mwh", "NV_mwh"], ["mean", "NV_cus", "NV_cus"], ["ratio", "NV_mwh_home", "NV_mwh", "NV_cus"], ["sum", "NY_mwh", "NY_mwh"], ["mean", "NY_cus", "NY_cus"], ["ratio", "NY_mwh_home", "NY_mwh", "NY_cus"], ["sum", "OH_mwh", "OH_mwh"], ["mean", "OH_cus", "OH_cus"], ["ratio", "OH_mwh_home", "OH_mwh", "OH_cus"], ["sum", "OK_mwh", "OK_mwh"], ["mean", "OK_cus", "OK_cus"], ["ratio", "OK_mwh_home", "OK_mwh", "OK_cus"], ["sum", "OR_mwh", "OR_mwh"], ["mean", "OR_cus", "OR_cus"], ["ratio", "OR_mwh_home", "OR_mwh", "OR_cus"], ["sum", "PA_mwh", "PA_mwh"], ["mean", "PA_cus", "PA_cus"], ["ratio", "PA_mwh_home", "PA_mwh", "PA_cus"], ["sum", "RI_mwh", "RI_mwh"], ["mean", "RI_cus", "RI_cus"], ["ratio", "RI_mwh_home", "RI_mwh", "RI_cus"], ["sum", "SC_mwh", "SC_mwh"], ["mean", "SC_cus", "SC_cus"], ["ratio", "SC_mwh_home", "SC_mwh", "SC_cus"], ["sum", "SD_mwh", "SD_mwh"], ["mean", "SD_cus", "SD_cus"], ["ratio", "SD_mwh_home", "SD_mwh", "SD_cus"], ["sum", "TN_mwh", "TN_mwh"], ["mean", "TN_cus", "TN_cus"], ["ratio", "TN_mwh_home", "TN_mwh", "TN_cus"], ["sum", "TX_mwh", "TX_mwh"], ["mean", "TX_cus", "TX_cus"], ["ratio", "TX_mwh_home", "TX_mwh", "TX_cus"], ["sum", "UT_mwh", "UT_mwh"], ["mean", "UT_cus", "UT_cus"], ["ratio", "UT_mwh_home", "UT_mwh", "UT_cus"], ["sum", "VA_mwh", "VA_mwh"], ["mean", "VA_cus", "VA_cus"], ["ratio", "VA_mwh_home", "VA_mwh", "VA_cus"], ["sum", "VT_mwh", "VT_mwh"], ["mean", "VT_cus", "VT_cus"], ["ratio", "VT_mwh_home", "VT_mwh", "VT_cus"], ["sum", "WA_mwh", "WA_mwh"], ["mean", "WA_cus", "WA_cus"], ["ratio", "WA_mwh_home", "WA_mwh", "WA_cus"], ["sum", "WI_mwh", "WI_mwh"], ["mean", "WI_cus", "WI_cus"], ["ratio", "WI_mwh_home", "WI_mwh", "WI_cus"], ["sum", "WV_mwh", "WV_mwh"], ["mean", "WV_cus", "WV_cus"], ["ratio", "WV_mwh_home", "WV_mwh", "WV_cus"], ["sum", "WY_mwh", "WY_mwh"], ["mean", "WY_cus", "WY_cus"], ["ratio", "WY_mwh_home", "WY_mwh", "WY_cus"]]
EXPECTED = {"AK_mwh": 2039337.02, "AK_cus": 301472.5833333333, "AK_mwh_home": 6.764585347866072, "AL_mwh": 33304290.0, "AL_cus": 2422978.9166666665, "AL_mwh_home": 13.745183571723885, "AR_mwh": 19246458.01, "AR_cus": 1491029.0833333333, "AR_mwh_home": 12.908170756114808, "AZ_mwh": 39595028.01, "AZ_cus": 3203579.75, "AZ_mwh_home": 12.35961989396393, "CA_mwh": 85113825.0, "CA_cus": 14371584.333333334, "CA_mwh_home": 5.9223689626611105, "CO_mwh": 20548680.990000002, "CO_cus": 2601457.3333333335, "CO_mwh_home": 7.898911401199226, "CT_mwh": 13367238.02, "CT_cus": 1581524.1666666667, "CT_mwh_home": 8.452123781436578, "DC_mwh": 2489890.02, "DC_cus": 324762.25, "DC_mwh_home": 7.666808626926313, "DE_mwh": 5320069.01, "DE_cus": 481800.8333333333, "DE_mwh_home": 11.042050245519846, "FL_mwh": 141435638.99, "FL_cus": 10682968.5, "FL_mwh_home": 13.239357486638664, "GA_mwh": 62917702.99, "GA_cus": 4870225.583333333, "GA_mwh_home": 12.918847785062388, "HI_mwh": 2772081.0, "HI_cus": 448868.9166666667, "HI_mwh_home": 6.175702743209923, "IA_mwh": 15089329.0, "IA_cus": 1460587.1666666667, "IA_mwh_home": 10.33100204107412, "ID_mwh": 9936216.01, "ID_cus": 887744.6666666666, "ID_mwh_home": 11.192650750929134, "IL_mwh": 46625606.0, "IL_cus": 5423182.416666667, "IL_mwh_home": 8.597462231163194, "IN_mwh": 34713250.0, "IN_cus": 3084068.5, "IN_mwh_home": 11.255667635138455, "KS_mwh": 13943811.98, "KS_cus": 1326775.5, "KS_mwh_home": 10.509548887509606, "KY_mwh": 27428973.0, "KY_cus": 2088932.3333333333, "KY_mwh_home": 13.13061824086531, "LA_mwh": 31699833.03, "LA_cus": 2156710.75, "LA_mwh_home": 14.69823110493607, "MA_mwh": 20861216.0, "MA_cus": 2919186.5833333335, "MA_mwh_home": 7.146242764715365, "MD_mwh": 28008354.01, "MD_cus": 2471218.5, "MD_mwh_home": 11.333823379033461, "ME_mwh": 4793977.02, "ME_cus": 749230.1666666666, "ME_mwh_home": 6.398537102861804, "MI_mwh": 34574788.01, "MI_cus": 4538578.916666667, "MI_mwh_home": 7.6179766056361204, "MN_mwh": 23246776.0, "MN_cus": 2605550.75, "MN_mwh_home": 8.922020037414354, "MO_mwh": 36770042.02, "MO_cus": 2953505.1666666665, "MO_mwh_home": 12.449628473648064, "MS_mwh": 19147827.009999998, "MS_cus": 1347949.25, "MS_mwh_home": 14.205154244493995, "MT_mwh": 5790124.99, "MT_cus": 565902.6666666666, "MT_mwh_home": 10.231662317665936, "NC_mwh": 64684660.03, "NC_cus": 5162891.416666667, "NC_mwh_home": 12.528766307419758, "ND_mwh": 5137259.02, "ND_cus": 400160.3333333333, "ND_mwh_home": 12.838001651004888, "NE_mwh": 10687424.02, "NE_cus": 915753.6666666666, "NE_mwh_home": 11.670631971261558, "NH_mwh": 5053198.02, "NH_cus": 658104.0833333334, "NH_mwh_home": 7.678417666709001, "NJ_mwh": 30403688.0, "NJ_cus": 3782912.25, "NJ_mwh_home": 8.037111619493684, "NM_mwh": 7239364.01, "NM_cus": 946306.25, "NM_mwh_home": 7.650128074288847, "NV_mwh": 13905209.02, "NV_cus": 1335578.1666666667, "NV_mwh_home": 10.41137790886818, "NY_mwh": 52505369.04, "NY_cus": 7462706.916666667, "NY_mwh_home": 7.03570026617799, "OH_mwh": 54014836.019999996, "OH_cus": 5149875.583333333, "OH_mwh_home": 10.4885710627281, "OK_mwh": 24229540.03, "OK_cus": 1897460.3333333333, "OK_mwh_home": 12.769457998331456, "OR_mwh": 19630147.990000002, "OR_cus": 1889289.0833333333, "OR_mwh_home": 10.390229935254748, "PA_mwh": 56056917.019999996, "PA_cus": 5565990.0, "PA_mwh_home": 10.071329093296969, "RI_mwh": 3134178.0100000002, "RI_cus": 464880.0, "RI_mwh_home": 6.741907610566168, "SC_mwh": 33649192.01, "SC_cus": 2629290.0, "SC_mwh_home": 12.797824511560155, "SD_mwh": 5266829.01, "SD_cus": 446015.0, "SD_mwh_home": 11.808636503256617, "TN_mwh": 45320108.0, "TN_cus": 3199487.6666666665, "TN_mwh_home": 14.164801593755168, "TX_mwh": 170458129.01, "TX_cus": 12794150.333333334, "TX_mwh_home": 13.323130068738966, "UT_mwh": 11922485.01, "UT_cus": 1305509.9166666667, "UT_mwh_home": 9.132435424497924, "VA_mwh": 47172714.01, "VA_cus": 3684498.5, "VA_mwh_home": 12.803021635101764, "VT_mwh": 2228407.0, "VT_cus": 313954.25, "VT_mwh_home": 7.09787174405188, "WA_mwh": 38623803.99, "WA_cus": 3407720.5833333335, "WA_mwh_home": 11.33420509266617, "WI_mwh": 22954686.0, "WI_cus": 2867569.25, "WI_mwh_home": 8.004928215770203, "WV_mwh": 11161711.01, "WV_cus": 866816.6666666666, "WV_mwh_home": 12.876668665038743, "WY_mwh": 2930750.99, "WY_cus": 292566.1666666667, "WY_mwh_home": 10.017395460969798}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q221.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
