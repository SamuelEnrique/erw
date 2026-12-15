"""Reprint the figures of question q49 of chain 920 from q49.csv alone.

Where in the country is a unit of household electricity cheapest, and where dearest, and how far apart are they?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q49.py [q49.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_usd", "AK_usd"], ["sum", "AK_mwh", "AK_mwh"], ["ratio", "AK_usd_mwh", "AK_usd", "AK_mwh"], ["sum", "AL_usd", "AL_usd"], ["sum", "AL_mwh", "AL_mwh"], ["ratio", "AL_usd_mwh", "AL_usd", "AL_mwh"], ["sum", "AR_usd", "AR_usd"], ["sum", "AR_mwh", "AR_mwh"], ["ratio", "AR_usd_mwh", "AR_usd", "AR_mwh"], ["sum", "AZ_usd", "AZ_usd"], ["sum", "AZ_mwh", "AZ_mwh"], ["ratio", "AZ_usd_mwh", "AZ_usd", "AZ_mwh"], ["sum", "CA_usd", "CA_usd"], ["sum", "CA_mwh", "CA_mwh"], ["ratio", "CA_usd_mwh", "CA_usd", "CA_mwh"], ["sum", "CT_usd", "CT_usd"], ["sum", "CT_mwh", "CT_mwh"], ["ratio", "CT_usd_mwh", "CT_usd", "CT_mwh"], ["sum", "DC_usd", "DC_usd"], ["sum", "DC_mwh", "DC_mwh"], ["ratio", "DC_usd_mwh", "DC_usd", "DC_mwh"], ["sum", "DE_usd", "DE_usd"], ["sum", "DE_mwh", "DE_mwh"], ["ratio", "DE_usd_mwh", "DE_usd", "DE_mwh"], ["sum", "FL_usd", "FL_usd"], ["sum", "FL_mwh", "FL_mwh"], ["ratio", "FL_usd_mwh", "FL_usd", "FL_mwh"], ["sum", "GA_usd", "GA_usd"], ["sum", "GA_mwh", "GA_mwh"], ["ratio", "GA_usd_mwh", "GA_usd", "GA_mwh"], ["sum", "HI_usd", "HI_usd"], ["sum", "HI_mwh", "HI_mwh"], ["ratio", "HI_usd_mwh", "HI_usd", "HI_mwh"], ["sum", "IA_usd", "IA_usd"], ["sum", "IA_mwh", "IA_mwh"], ["ratio", "IA_usd_mwh", "IA_usd", "IA_mwh"], ["sum", "ID_usd", "ID_usd"], ["sum", "ID_mwh", "ID_mwh"], ["ratio", "ID_usd_mwh", "ID_usd", "ID_mwh"], ["sum", "IL_usd", "IL_usd"], ["sum", "IL_mwh", "IL_mwh"], ["ratio", "IL_usd_mwh", "IL_usd", "IL_mwh"], ["sum", "IN_usd", "IN_usd"], ["sum", "IN_mwh", "IN_mwh"], ["ratio", "IN_usd_mwh", "IN_usd", "IN_mwh"], ["sum", "KS_usd", "KS_usd"], ["sum", "KS_mwh", "KS_mwh"], ["ratio", "KS_usd_mwh", "KS_usd", "KS_mwh"], ["sum", "KY_usd", "KY_usd"], ["sum", "KY_mwh", "KY_mwh"], ["ratio", "KY_usd_mwh", "KY_usd", "KY_mwh"], ["sum", "LA_usd", "LA_usd"], ["sum", "LA_mwh", "LA_mwh"], ["ratio", "LA_usd_mwh", "LA_usd", "LA_mwh"], ["sum", "MA_usd", "MA_usd"], ["sum", "MA_mwh", "MA_mwh"], ["ratio", "MA_usd_mwh", "MA_usd", "MA_mwh"], ["sum", "MD_usd", "MD_usd"], ["sum", "MD_mwh", "MD_mwh"], ["ratio", "MD_usd_mwh", "MD_usd", "MD_mwh"], ["sum", "ME_usd", "ME_usd"], ["sum", "ME_mwh", "ME_mwh"], ["ratio", "ME_usd_mwh", "ME_usd", "ME_mwh"], ["sum", "MI_usd", "MI_usd"], ["sum", "MI_mwh", "MI_mwh"], ["ratio", "MI_usd_mwh", "MI_usd", "MI_mwh"], ["sum", "MN_usd", "MN_usd"], ["sum", "MN_mwh", "MN_mwh"], ["ratio", "MN_usd_mwh", "MN_usd", "MN_mwh"], ["sum", "MO_usd", "MO_usd"], ["sum", "MO_mwh", "MO_mwh"], ["ratio", "MO_usd_mwh", "MO_usd", "MO_mwh"], ["sum", "MS_usd", "MS_usd"], ["sum", "MS_mwh", "MS_mwh"], ["ratio", "MS_usd_mwh", "MS_usd", "MS_mwh"], ["sum", "MT_usd", "MT_usd"], ["sum", "MT_mwh", "MT_mwh"], ["ratio", "MT_usd_mwh", "MT_usd", "MT_mwh"], ["sum", "NC_usd", "NC_usd"], ["sum", "NC_mwh", "NC_mwh"], ["ratio", "NC_usd_mwh", "NC_usd", "NC_mwh"], ["sum", "ND_usd", "ND_usd"], ["sum", "ND_mwh", "ND_mwh"], ["ratio", "ND_usd_mwh", "ND_usd", "ND_mwh"], ["sum", "NE_usd", "NE_usd"], ["sum", "NE_mwh", "NE_mwh"], ["ratio", "NE_usd_mwh", "NE_usd", "NE_mwh"], ["sum", "NH_usd", "NH_usd"], ["sum", "NH_mwh", "NH_mwh"], ["ratio", "NH_usd_mwh", "NH_usd", "NH_mwh"], ["sum", "NJ_usd", "NJ_usd"], ["sum", "NJ_mwh", "NJ_mwh"], ["ratio", "NJ_usd_mwh", "NJ_usd", "NJ_mwh"], ["sum", "NV_usd", "NV_usd"], ["sum", "NV_mwh", "NV_mwh"], ["ratio", "NV_usd_mwh", "NV_usd", "NV_mwh"], ["sum", "NY_usd", "NY_usd"], ["sum", "NY_mwh", "NY_mwh"], ["ratio", "NY_usd_mwh", "NY_usd", "NY_mwh"], ["sum", "OH_usd", "OH_usd"], ["sum", "OH_mwh", "OH_mwh"], ["ratio", "OH_usd_mwh", "OH_usd", "OH_mwh"], ["sum", "OK_usd", "OK_usd"], ["sum", "OK_mwh", "OK_mwh"], ["ratio", "OK_usd_mwh", "OK_usd", "OK_mwh"], ["sum", "OR_usd", "OR_usd"], ["sum", "OR_mwh", "OR_mwh"], ["ratio", "OR_usd_mwh", "OR_usd", "OR_mwh"], ["sum", "PA_usd", "PA_usd"], ["sum", "PA_mwh", "PA_mwh"], ["ratio", "PA_usd_mwh", "PA_usd", "PA_mwh"], ["sum", "RI_usd", "RI_usd"], ["sum", "RI_mwh", "RI_mwh"], ["ratio", "RI_usd_mwh", "RI_usd", "RI_mwh"], ["sum", "SC_usd", "SC_usd"], ["sum", "SC_mwh", "SC_mwh"], ["ratio", "SC_usd_mwh", "SC_usd", "SC_mwh"], ["sum", "SD_usd", "SD_usd"], ["sum", "SD_mwh", "SD_mwh"], ["ratio", "SD_usd_mwh", "SD_usd", "SD_mwh"], ["sum", "TN_usd", "TN_usd"], ["sum", "TN_mwh", "TN_mwh"], ["ratio", "TN_usd_mwh", "TN_usd", "TN_mwh"], ["sum", "TX_usd", "TX_usd"], ["sum", "TX_mwh", "TX_mwh"], ["ratio", "TX_usd_mwh", "TX_usd", "TX_mwh"], ["sum", "UT_usd", "UT_usd"], ["sum", "UT_mwh", "UT_mwh"], ["ratio", "UT_usd_mwh", "UT_usd", "UT_mwh"], ["sum", "VA_usd", "VA_usd"], ["sum", "VA_mwh", "VA_mwh"], ["ratio", "VA_usd_mwh", "VA_usd", "VA_mwh"], ["sum", "VT_usd", "VT_usd"], ["sum", "VT_mwh", "VT_mwh"], ["ratio", "VT_usd_mwh", "VT_usd", "VT_mwh"], ["sum", "WA_usd", "WA_usd"], ["sum", "WA_mwh", "WA_mwh"], ["ratio", "WA_usd_mwh", "WA_usd", "WA_mwh"], ["sum", "WI_usd", "WI_usd"], ["sum", "WI_mwh", "WI_mwh"], ["ratio", "WI_usd_mwh", "WI_usd", "WI_mwh"], ["sum", "WV_usd", "WV_usd"], ["sum", "WV_mwh", "WV_mwh"], ["ratio", "WV_usd_mwh", "WV_usd", "WV_mwh"], ["sum", "WY_usd", "WY_usd"], ["sum", "WY_mwh", "WY_mwh"], ["ratio", "WY_usd_mwh", "WY_usd", "WY_mwh"]]
EXPECTED = {"AK_usd": 432702705.39100003, "AK_mwh": 1580359.69, "AK_usd_mwh": 273.8001406445643, "AL_usd": 4416717887.8619995, "AL_mwh": 26725274.15, "AL_usd_mwh": 165.26370742064023, "AR_usd": 2148366471.587, "AR_mwh": 15509023.62, "AR_usd_mwh": 138.523644313529, "AZ_usd": 5127358356.64, "AZ_mwh": 33505709.09, "AZ_usd_mwh": 153.0293939718558, "CA_usd": 21989440018.179, "CA_mwh": 67971743.2, "CA_usd_mwh": 323.5085490374624, "CT_usd": 2848482754.578, "CT_mwh": 10382082.6, "CT_usd_mwh": 274.3652564060702, "DC_usd": 488553436.47, "DC_mwh": 1957448.96, "DC_usd_mwh": 249.58680734643525, "DE_usd": 771198531.858, "DE_mwh": 4265258.97, "DE_usd_mwh": 180.8093101221472, "FL_usd": 17110254307.556, "FL_mwh": 112216289.08, "FL_usd_mwh": 152.47567396706503, "GA_usd": 7920987984.4, "GA_mwh": 50853846.22, "GA_usd_mwh": 155.7598603286137, "HI_usd": 962502431.973, "HI_mwh": 2063896.42, "HI_usd_mwh": 466.352101125792, "IA_usd": 1713972542.049, "IA_mwh": 11742063.69, "IA_usd_mwh": 145.96859524009275, "ID_usd": 968673343.58, "ID_mwh": 7373157.22, "ID_usd_mwh": 131.37836542430327, "IL_usd": 6963081300.46, "IL_mwh": 36227983.480000004, "IL_usd_mwh": 192.20173555351303, "IN_usd": 4544636709.544, "IN_mwh": 26668394.93, "IN_usd_mwh": 170.41283217354842, "KS_usd": 1813404324.766, "KS_mwh": 11827857.21, "KS_usd_mwh": 153.31638627094992, "KY_usd": 3027544142.075, "KY_mwh": 21439255.75, "KY_usd_mwh": 141.2149832708162, "LA_usd": 3366322397.133, "LA_mwh": 25356337.0, "LA_usd_mwh": 132.76059539408234, "MA_usd": 5067326912.608, "MA_mwh": 16737355.28, "MA_usd_mwh": 302.75553262964496, "MD_usd": 4694781830.337, "MD_mwh": 22006676.37, "MD_usd_mwh": 213.33443321486894, "ME_usd": 1099196204.242, "ME_mwh": 3624203.0, "ME_usd_mwh": 303.2932217764844, "MI_usd": 5812571699.65, "MI_mwh": 26568824.21, "MI_usd_mwh": 218.77414121556265, "MN_usd": 2983706983.277, "MN_mwh": 18041782.31, "MN_usd_mwh": 165.3776180207664, "MO_usd": 4218100799.956, "MO_mwh": 29104654.45, "MO_usd_mwh": 144.9287366459697, "MS_usd": 2295186663.009, "MS_mwh": 15323555.52, "MS_usd_mwh": 149.78159996962637, "MT_usd": 610170008.775, "MT_mwh": 4274520.13, "MT_usd_mwh": 142.7458498774224, "NC_usd": 7773377518.072, "NC_mwh": 51829787.78, "NC_usd_mwh": 149.97895710218552, "ND_usd": 481503506.852, "ND_mwh": 3816111.7800000003, "ND_usd_mwh": 126.1764682511475, "NE_usd": 1082996445.323, "NE_mwh": 8311969.65, "NE_usd_mwh": 130.2935995829821, "NH_usd": 1062597847.6489999, "NH_mwh": 3917766.66, "NH_usd_mwh": 271.22540464137796, "NJ_usd": 5911472779.273001, "NJ_mwh": 24487093.68, "NJ_usd_mwh": 241.4117762003433, "NV_usd": 1632477195.993, "NV_mwh": 12230290.48, "NV_usd_mwh": 133.47820304534582, "NY_usd": 12066350196.5, "NY_mwh": 41366994.68, "NY_usd_mwh": 291.6902784415665, "OH_usd": 7829786096.889, "OH_mwh": 41553351.57, "OH_usd_mwh": 188.42730612713848, "OK_usd": 2853204629.36, "OK_mwh": 20371802.64, "OK_usd_mwh": 140.05656150220784, "OR_usd": 2201323515.049, "OR_mwh": 14213509.29, "OR_usd_mwh": 154.875440690622, "PA_usd": 9131065464.712, "PA_mwh": 42982470.0, "PA_usd_mwh": 212.43696476056402, "RI_usd": 728610020.161, "RI_mwh": 2500618.65, "RI_usd_mwh": 291.371905172746, "SC_usd": 4372340362.316, "SC_mwh": 27375595.89, "SC_usd_mwh": 159.71671922265506, "SD_usd": 598385289.147, "SD_mwh": 4056695.75, "SD_usd_mwh": 147.50558731129885, "TN_usd": 4985341580.976, "TN_mwh": 36307236.58, "TN_usd_mwh": 137.3098602530989, "TX_usd": 22254527158.26, "TX_mwh": 138964799.19, "TX_usd_mwh": 160.1450675852986, "UT_usd": 1285420902.428, "UT_mwh": 9729479.02, "UT_usd_mwh": 132.1161081477927, "VA_usd": 6298451703.877, "VA_mwh": 36987917.48, "VA_usd_mwh": 170.2840314619681, "VT_usd": 398998515.805, "VT_mwh": 1661314.69, "VT_usd_mwh": 240.17034112001986, "WA_usd": 4104682045.5950003, "WA_mwh": 28372061.32, "WA_usd_mwh": 144.67338129928305, "WI_usd": 3371918743.656, "WI_mwh": 17661087.17, "WI_usd_mwh": 190.92362271920092, "WV_usd": 1306549097.453, "WV_mwh": 8354956.13, "WV_usd_mwh": 156.3801266127055, "WY_usd": 307625758.425, "WY_mwh": 2182671.67, "WY_usd_mwh": 140.9400060729244}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q49.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
