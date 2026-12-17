"""Reprint the figures of question q249 of chain 920 from q249.csv alone.

In which state does energy cost each resident the most, and in which the least?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q249.py [q249.csv]
"""
import csv, os, sys

SPEC = [["val", "US_usd", "US_usd"], ["val", "US_pop", "US_pop"], ["ratio", "US_pp", "US_usd", "US_pop"], ["val", "AK_usd", "AK_usd"], ["val", "AK_pop", "AK_pop"], ["ratio", "AK_pp", "AK_usd", "AK_pop"], ["val", "AL_usd", "AL_usd"], ["val", "AL_pop", "AL_pop"], ["ratio", "AL_pp", "AL_usd", "AL_pop"], ["val", "AR_usd", "AR_usd"], ["val", "AR_pop", "AR_pop"], ["ratio", "AR_pp", "AR_usd", "AR_pop"], ["val", "AZ_usd", "AZ_usd"], ["val", "AZ_pop", "AZ_pop"], ["ratio", "AZ_pp", "AZ_usd", "AZ_pop"], ["val", "CA_usd", "CA_usd"], ["val", "CA_pop", "CA_pop"], ["ratio", "CA_pp", "CA_usd", "CA_pop"], ["val", "CO_usd", "CO_usd"], ["val", "CO_pop", "CO_pop"], ["ratio", "CO_pp", "CO_usd", "CO_pop"], ["val", "CT_usd", "CT_usd"], ["val", "CT_pop", "CT_pop"], ["ratio", "CT_pp", "CT_usd", "CT_pop"], ["val", "DC_usd", "DC_usd"], ["val", "DC_pop", "DC_pop"], ["ratio", "DC_pp", "DC_usd", "DC_pop"], ["val", "DE_usd", "DE_usd"], ["val", "DE_pop", "DE_pop"], ["ratio", "DE_pp", "DE_usd", "DE_pop"], ["val", "FL_usd", "FL_usd"], ["val", "FL_pop", "FL_pop"], ["ratio", "FL_pp", "FL_usd", "FL_pop"], ["val", "GA_usd", "GA_usd"], ["val", "GA_pop", "GA_pop"], ["ratio", "GA_pp", "GA_usd", "GA_pop"], ["val", "HI_usd", "HI_usd"], ["val", "HI_pop", "HI_pop"], ["ratio", "HI_pp", "HI_usd", "HI_pop"], ["val", "IA_usd", "IA_usd"], ["val", "IA_pop", "IA_pop"], ["ratio", "IA_pp", "IA_usd", "IA_pop"], ["val", "ID_usd", "ID_usd"], ["val", "ID_pop", "ID_pop"], ["ratio", "ID_pp", "ID_usd", "ID_pop"], ["val", "IL_usd", "IL_usd"], ["val", "IL_pop", "IL_pop"], ["ratio", "IL_pp", "IL_usd", "IL_pop"], ["val", "IN_usd", "IN_usd"], ["val", "IN_pop", "IN_pop"], ["ratio", "IN_pp", "IN_usd", "IN_pop"], ["val", "KS_usd", "KS_usd"], ["val", "KS_pop", "KS_pop"], ["ratio", "KS_pp", "KS_usd", "KS_pop"], ["val", "KY_usd", "KY_usd"], ["val", "KY_pop", "KY_pop"], ["ratio", "KY_pp", "KY_usd", "KY_pop"], ["val", "LA_usd", "LA_usd"], ["val", "LA_pop", "LA_pop"], ["ratio", "LA_pp", "LA_usd", "LA_pop"], ["val", "MA_usd", "MA_usd"], ["val", "MA_pop", "MA_pop"], ["ratio", "MA_pp", "MA_usd", "MA_pop"], ["val", "MD_usd", "MD_usd"], ["val", "MD_pop", "MD_pop"], ["ratio", "MD_pp", "MD_usd", "MD_pop"], ["val", "ME_usd", "ME_usd"], ["val", "ME_pop", "ME_pop"], ["ratio", "ME_pp", "ME_usd", "ME_pop"], ["val", "MI_usd", "MI_usd"], ["val", "MI_pop", "MI_pop"], ["ratio", "MI_pp", "MI_usd", "MI_pop"], ["val", "MN_usd", "MN_usd"], ["val", "MN_pop", "MN_pop"], ["ratio", "MN_pp", "MN_usd", "MN_pop"], ["val", "MO_usd", "MO_usd"], ["val", "MO_pop", "MO_pop"], ["ratio", "MO_pp", "MO_usd", "MO_pop"], ["val", "MS_usd", "MS_usd"], ["val", "MS_pop", "MS_pop"], ["ratio", "MS_pp", "MS_usd", "MS_pop"], ["val", "MT_usd", "MT_usd"], ["val", "MT_pop", "MT_pop"], ["ratio", "MT_pp", "MT_usd", "MT_pop"], ["val", "NC_usd", "NC_usd"], ["val", "NC_pop", "NC_pop"], ["ratio", "NC_pp", "NC_usd", "NC_pop"], ["val", "ND_usd", "ND_usd"], ["val", "ND_pop", "ND_pop"], ["ratio", "ND_pp", "ND_usd", "ND_pop"], ["val", "NE_usd", "NE_usd"], ["val", "NE_pop", "NE_pop"], ["ratio", "NE_pp", "NE_usd", "NE_pop"], ["val", "NH_usd", "NH_usd"], ["val", "NH_pop", "NH_pop"], ["ratio", "NH_pp", "NH_usd", "NH_pop"], ["val", "NJ_usd", "NJ_usd"], ["val", "NJ_pop", "NJ_pop"], ["ratio", "NJ_pp", "NJ_usd", "NJ_pop"], ["val", "NM_usd", "NM_usd"], ["val", "NM_pop", "NM_pop"], ["ratio", "NM_pp", "NM_usd", "NM_pop"], ["val", "NV_usd", "NV_usd"], ["val", "NV_pop", "NV_pop"], ["ratio", "NV_pp", "NV_usd", "NV_pop"], ["val", "NY_usd", "NY_usd"], ["val", "NY_pop", "NY_pop"], ["ratio", "NY_pp", "NY_usd", "NY_pop"], ["val", "OH_usd", "OH_usd"], ["val", "OH_pop", "OH_pop"], ["ratio", "OH_pp", "OH_usd", "OH_pop"], ["val", "OK_usd", "OK_usd"], ["val", "OK_pop", "OK_pop"], ["ratio", "OK_pp", "OK_usd", "OK_pop"], ["val", "OR_usd", "OR_usd"], ["val", "OR_pop", "OR_pop"], ["ratio", "OR_pp", "OR_usd", "OR_pop"], ["val", "PA_usd", "PA_usd"], ["val", "PA_pop", "PA_pop"], ["ratio", "PA_pp", "PA_usd", "PA_pop"], ["val", "RI_usd", "RI_usd"], ["val", "RI_pop", "RI_pop"], ["ratio", "RI_pp", "RI_usd", "RI_pop"], ["val", "SC_usd", "SC_usd"], ["val", "SC_pop", "SC_pop"], ["ratio", "SC_pp", "SC_usd", "SC_pop"], ["val", "SD_usd", "SD_usd"], ["val", "SD_pop", "SD_pop"], ["ratio", "SD_pp", "SD_usd", "SD_pop"], ["val", "TN_usd", "TN_usd"], ["val", "TN_pop", "TN_pop"], ["ratio", "TN_pp", "TN_usd", "TN_pop"], ["val", "TX_usd", "TX_usd"], ["val", "TX_pop", "TX_pop"], ["ratio", "TX_pp", "TX_usd", "TX_pop"], ["val", "UT_usd", "UT_usd"], ["val", "UT_pop", "UT_pop"], ["ratio", "UT_pp", "UT_usd", "UT_pop"], ["val", "VA_usd", "VA_usd"], ["val", "VA_pop", "VA_pop"], ["ratio", "VA_pp", "VA_usd", "VA_pop"], ["val", "VT_usd", "VT_usd"], ["val", "VT_pop", "VT_pop"], ["ratio", "VT_pp", "VT_usd", "VT_pop"], ["val", "WA_usd", "WA_usd"], ["val", "WA_pop", "WA_pop"], ["ratio", "WA_pp", "WA_usd", "WA_pop"], ["val", "WI_usd", "WI_usd"], ["val", "WI_pop", "WI_pop"], ["ratio", "WI_pp", "WI_usd", "WI_pop"], ["val", "WV_usd", "WV_usd"], ["val", "WV_pop", "WV_pop"], ["ratio", "WV_pp", "WV_usd", "WV_pop"], ["val", "WY_usd", "WY_usd"], ["val", "WY_pop", "WY_pop"], ["ratio", "WY_pp", "WY_usd", "WY_pop"]]
EXPECTED = {"US_usd": 1509651500000.0, "US_pop": 340004000.0, "US_pp": 4440.099234126657, "AK_usd": 8334200000.000001, "AK_pop": 737000.0, "AK_pp": 11308.276797829038, "AL_usd": 27120300000.0, "AL_pop": 5163000.0, "AL_pp": 5252.818128994771, "AR_usd": 14722400000.0, "AR_pop": 3096000.0, "AR_pp": 4755.297157622739, "AZ_usd": 30963800000.0, "AZ_pop": 7556000.0, "AZ_pp": 4097.908946532557, "CA_usd": 192641800000.0, "CA_pop": 39365000.0, "CA_pp": 4893.733011558491, "CO_usd": 21963200000.0, "CO_pop": 5989000.0, "CO_pp": 3667.2566371681414, "CT_usd": 16731400000.000002, "CT_pop": 3674000.0, "CT_pp": 4554.001088731628, "DC_usd": 2589500000.0, "DC_pop": 691000.0, "DC_pp": 3747.467438494935, "DE_usd": 4387200000.0, "DE_pop": 1050000.0, "DE_pp": 4178.285714285715, "FL_usd": 81145600000.0, "FL_pop": 23266000.0, "FL_pp": 3487.733172870283, "GA_usd": 45981000000.0, "GA_pop": 11204000.0, "GA_pp": 4103.98072117101, "HI_usd": 8005400000.0, "HI_pop": 1435000.0, "HI_pp": 5578.675958188153, "IA_usd": 17709300000.0, "IA_pop": 3230000.0, "IA_pp": 5482.755417956656, "ID_usd": 8277299999.999999, "ID_pop": 2001000.0, "ID_pp": 4136.581709145426, "IL_usd": 49440300000.0, "IL_pop": 12703000.0, "IL_pp": 3892.0176336298514, "IN_usd": 32919500000.0, "IN_pop": 6935000.0, "IN_pp": 4746.863734679164, "KS_usd": 14278600000.0, "KS_pop": 2965000.0, "KS_pp": 4815.716694772344, "KY_usd": 22302100000.0, "KY_pop": 4584000.0, "KY_pp": 4865.205061082024, "LA_usd": 33616100000.0, "LA_pop": 4615000.0, "LA_pp": 7284.09534127844, "MA_usd": 31079900000.0, "MA_pop": 7139000.0, "MA_pp": 4353.536909931363, "MD_usd": 23067900000.0, "MD_pop": 6245000.0, "MD_pp": 3693.819055244195, "ME_usd": 7311100000.0, "ME_pop": 1408000.0, "ME_pp": 5192.542613636364, "MI_usd": 40286100000.0, "MI_pop": 10100000.0, "MI_pp": 3988.7227722772277, "MN_usd": 24717700000.0, "MN_pop": 5797000.0, "MN_pp": 4263.877867862688, "MO_usd": 26950000000.0, "MO_pop": 6244000.0, "MO_pp": 4316.143497757847, "MS_usd": 14886200000.0, "MS_pop": 2950000.0, "MS_pp": 5046.169491525424, "MT_usd": 5881400000.0, "MT_pop": 1138000.0, "MT_pp": 5168.189806678383, "NC_usd": 43631900000.0, "NC_pop": 11052000.0, "NC_pp": 3947.8736880202678, "ND_usd": 6850000000.0, "ND_pop": 793000.0, "ND_pp": 8638.083228247162, "NE_usd": 10480000000.0, "NE_pop": 2006000.0, "NE_pp": 5224.3270189431705, "NH_usd": 6708200000.0, "NH_pop": 1409000.0, "NH_pp": 4760.965223562811, "NJ_usd": 35976700000.0, "NJ_pop": 9506000.0, "NJ_pp": 3784.630759520303, "NM_usd": 9511600000.0, "NM_pop": 2127000.0, "NM_pp": 4471.838269863658, "NV_usd": 14557900000.0, "NV_pop": 3254000.0, "NV_pp": 4473.847572218808, "NY_usd": 71851300000.0, "NY_pop": 20001000.0, "NY_pp": 3592.3853807309633, "OH_usd": 50803800000.0, "OH_pop": 11861000.0, "OH_pp": 4283.2644802293225, "OK_usd": 20129700000.0, "OK_pop": 4098000.0, "OK_pp": 4912.07906295754, "OR_usd": 18935400000.0, "OR_pop": 4265000.0, "OR_pp": 4439.718640093786, "PA_usd": 53720900000.0, "PA_pop": 13046000.0, "PA_pp": 4117.806224130001, "RI_usd": 4752100000.0, "RI_pop": 1110000.0, "RI_pp": 4281.171171171171, "SC_usd": 23757300000.0, "SC_pop": 5490000.0, "SC_pp": 4327.377049180328, "SD_usd": 4953500000.0, "SD_pop": 927000.0, "SD_pp": 5343.581445523193, "TN_usd": 30862700000.0, "TN_pop": 7251000.0, "TN_pp": 4256.337056957661, "TX_usd": 169409000000.0, "TX_pop": 31319000.0, "TX_pp": 5409.144608703981, "UT_usd": 13423600000.0, "UT_pop": 3503000.0, "UT_pp": 3832.0296888381386, "VA_usd": 38217500000.0, "VA_pop": 8820000.0, "VA_pp": 4333.049886621316, "VT_usd": 3096600000.0, "VT_pop": 647000.0, "VT_pp": 4786.0896445131375, "WA_usd": 30937200000.0, "WA_pop": 7928000.0, "WA_pp": 3902.270433905146, "WI_usd": 25129000000.0, "WI_pop": 5957000.0, "WI_pp": 4218.398522746349, "WV_usd": 9609300000.0, "WV_pop": 1767000.0, "WV_pp": 5438.200339558573, "WY_usd": 5535000000.0, "WY_pop": 587000.0, "WY_pp": 9429.301533219761}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q249.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
