"""Reprint the figures of question q134 of chain 920 from q134.csv alone.

Which state gets the largest share of its electricity from wind?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q134.py [q134.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_a", "AK_a"], ["sum", "AK_w", "AK_w"], ["share", "AK_wind_pct", "AK_w", "AK_a"], ["sum", "AL_a", "AL_a"], ["sum", "AR_a", "AR_a"], ["sum", "AZ_a", "AZ_a"], ["sum", "AZ_w", "AZ_w"], ["share", "AZ_wind_pct", "AZ_w", "AZ_a"], ["sum", "CA_a", "CA_a"], ["sum", "CA_w", "CA_w"], ["share", "CA_wind_pct", "CA_w", "CA_a"], ["sum", "CO_a", "CO_a"], ["sum", "CO_w", "CO_w"], ["share", "CO_wind_pct", "CO_w", "CO_a"], ["sum", "CT_a", "CT_a"], ["sum", "CT_w", "CT_w"], ["share", "CT_wind_pct", "CT_w", "CT_a"], ["sum", "DC_a", "DC_a"], ["sum", "DE_a", "DE_a"], ["sum", "DE_w", "DE_w"], ["share", "DE_wind_pct", "DE_w", "DE_a"], ["sum", "FL_a", "FL_a"], ["sum", "GA_a", "GA_a"], ["sum", "HI_a", "HI_a"], ["sum", "HI_w", "HI_w"], ["share", "HI_wind_pct", "HI_w", "HI_a"], ["sum", "IA_a", "IA_a"], ["sum", "IA_w", "IA_w"], ["share", "IA_wind_pct", "IA_w", "IA_a"], ["sum", "ID_a", "ID_a"], ["sum", "ID_w", "ID_w"], ["share", "ID_wind_pct", "ID_w", "ID_a"], ["sum", "IL_a", "IL_a"], ["sum", "IL_w", "IL_w"], ["share", "IL_wind_pct", "IL_w", "IL_a"], ["sum", "IN_a", "IN_a"], ["sum", "IN_w", "IN_w"], ["share", "IN_wind_pct", "IN_w", "IN_a"], ["sum", "KS_a", "KS_a"], ["sum", "KS_w", "KS_w"], ["share", "KS_wind_pct", "KS_w", "KS_a"], ["sum", "KY_a", "KY_a"], ["sum", "LA_a", "LA_a"], ["sum", "MA_a", "MA_a"], ["sum", "MA_w", "MA_w"], ["share", "MA_wind_pct", "MA_w", "MA_a"], ["sum", "MD_a", "MD_a"], ["sum", "MD_w", "MD_w"], ["share", "MD_wind_pct", "MD_w", "MD_a"], ["sum", "ME_a", "ME_a"], ["sum", "ME_w", "ME_w"], ["share", "ME_wind_pct", "ME_w", "ME_a"], ["sum", "MI_a", "MI_a"], ["sum", "MI_w", "MI_w"], ["share", "MI_wind_pct", "MI_w", "MI_a"], ["sum", "MN_a", "MN_a"], ["sum", "MN_w", "MN_w"], ["share", "MN_wind_pct", "MN_w", "MN_a"], ["sum", "MO_a", "MO_a"], ["sum", "MO_w", "MO_w"], ["share", "MO_wind_pct", "MO_w", "MO_a"], ["sum", "MS_a", "MS_a"], ["sum", "MS_w", "MS_w"], ["share", "MS_wind_pct", "MS_w", "MS_a"], ["sum", "MT_a", "MT_a"], ["sum", "MT_w", "MT_w"], ["share", "MT_wind_pct", "MT_w", "MT_a"], ["sum", "NC_a", "NC_a"], ["sum", "NC_w", "NC_w"], ["share", "NC_wind_pct", "NC_w", "NC_a"], ["sum", "ND_a", "ND_a"], ["sum", "ND_w", "ND_w"], ["share", "ND_wind_pct", "ND_w", "ND_a"], ["sum", "NE_a", "NE_a"], ["sum", "NE_w", "NE_w"], ["share", "NE_wind_pct", "NE_w", "NE_a"], ["sum", "NH_a", "NH_a"], ["sum", "NH_w", "NH_w"], ["share", "NH_wind_pct", "NH_w", "NH_a"], ["sum", "NJ_a", "NJ_a"], ["sum", "NJ_w", "NJ_w"], ["share", "NJ_wind_pct", "NJ_w", "NJ_a"], ["sum", "NM_a", "NM_a"], ["sum", "NM_w", "NM_w"], ["share", "NM_wind_pct", "NM_w", "NM_a"], ["sum", "NV_a", "NV_a"], ["sum", "NV_w", "NV_w"], ["share", "NV_wind_pct", "NV_w", "NV_a"], ["sum", "NY_a", "NY_a"], ["sum", "NY_w", "NY_w"], ["share", "NY_wind_pct", "NY_w", "NY_a"], ["sum", "OH_a", "OH_a"], ["sum", "OH_w", "OH_w"], ["share", "OH_wind_pct", "OH_w", "OH_a"], ["sum", "OK_a", "OK_a"], ["sum", "OK_w", "OK_w"], ["share", "OK_wind_pct", "OK_w", "OK_a"], ["sum", "OR_a", "OR_a"], ["sum", "OR_w", "OR_w"], ["share", "OR_wind_pct", "OR_w", "OR_a"], ["sum", "PA_a", "PA_a"], ["sum", "PA_w", "PA_w"], ["share", "PA_wind_pct", "PA_w", "PA_a"], ["sum", "RI_a", "RI_a"], ["sum", "RI_w", "RI_w"], ["share", "RI_wind_pct", "RI_w", "RI_a"], ["sum", "SC_a", "SC_a"], ["sum", "SD_a", "SD_a"], ["sum", "SD_w", "SD_w"], ["share", "SD_wind_pct", "SD_w", "SD_a"], ["sum", "TN_a", "TN_a"], ["sum", "TN_w", "TN_w"], ["share", "TN_wind_pct", "TN_w", "TN_a"], ["sum", "TX_a", "TX_a"], ["sum", "TX_w", "TX_w"], ["share", "TX_wind_pct", "TX_w", "TX_a"], ["sum", "UT_a", "UT_a"], ["sum", "UT_w", "UT_w"], ["share", "UT_wind_pct", "UT_w", "UT_a"], ["sum", "VA_a", "VA_a"], ["sum", "VA_w", "VA_w"], ["share", "VA_wind_pct", "VA_w", "VA_a"], ["sum", "VT_a", "VT_a"], ["sum", "VT_w", "VT_w"], ["share", "VT_wind_pct", "VT_w", "VT_a"], ["sum", "WA_a", "WA_a"], ["sum", "WA_w", "WA_w"], ["share", "WA_wind_pct", "WA_w", "WA_a"], ["sum", "WI_a", "WI_a"], ["sum", "WI_w", "WI_w"], ["share", "WI_wind_pct", "WI_w", "WI_a"], ["sum", "WV_a", "WV_a"], ["sum", "WV_w", "WV_w"], ["share", "WV_wind_pct", "WV_w", "WV_a"], ["sum", "WY_a", "WY_a"], ["sum", "WY_w", "WY_w"], ["share", "WY_wind_pct", "WY_w", "WY_a"], ["sum", "US_a", "US_a"], ["sum", "US_w", "US_w"], ["share", "US_wind_pct", "US_w", "US_a"]]
EXPECTED = {"AK_a": 7537732.25, "AK_w": 123812.0, "AK_wind_pct": 1.6425629870310134, "AL_a": 142994795.07, "AR_a": 68607241.02, "AZ_a": 116470875.97, "AZ_w": 3149873.7199999997, "AZ_wind_pct": 2.704430351164637, "CA_a": 205105814.24, "CA_w": 15094716.290000001, "CA_wind_pct": 7.359477519412129, "CO_a": 56644901.15, "CO_w": 17017088.0, "CO_wind_pct": 30.04169422934901, "CT_a": 43773266.27, "CT_w": 12250.0, "CT_wind_pct": 0.02798511750171939, "DC_a": 198158.72, "DE_a": 5461634.0200000005, "DE_w": 4952.0, "DE_wind_pct": 0.09066883613706507, "FL_a": 268262996.45, "GA_a": 145688390.72, "HI_a": 9323134.87, "HI_w": 579268.13, "HI_wind_pct": 6.2132334035408, "IA_a": 74504731.93, "IA_w": 43572980.0, "IA_wind_pct": 58.48350684750929, "ID_a": 20285349.3, "ID_w": 2825418.0, "ID_wind_pct": 13.92836750412772, "IL_a": 191820799.09, "IL_w": 25109430.0, "IL_wind_pct": 13.090045562900068, "IN_a": 106896527.33, "IN_w": 10186258.0, "IN_wind_pct": 9.529082239083435, "KS_a": 61984540.02, "KS_w": 29220852.0, "KS_wind_pct": 47.1421615624986, "KY_a": 74373406.58, "LA_a": 102391851.00999999, "MA_a": 22455567.38, "MA_w": 194008.79, "MA_wind_pct": 0.8639674371924064, "MD_a": 37605845.97, "MD_w": 684996.0, "MD_wind_pct": 1.8215146670186717, "ME_a": 14843055.42, "ME_w": 2916095.27, "ME_wind_pct": 19.646192697433182, "MI_a": 128531694.39, "MI_w": 10125161.0, "MI_wind_pct": 7.87755973190357, "MN_a": 58830394.84, "MN_w": 14973567.49, "MN_wind_pct": 25.452094161059684, "MO_a": 71526875.37, "MO_w": 6483476.0, "MO_wind_pct": 9.064391484266231, "MS_a": 78429347.65, "MS_w": 500177.0, "MS_wind_pct": 0.637742139883781, "MT_a": 26725203.009999998, "MT_w": 6231948.0, "MT_wind_pct": 23.318618001397926, "NC_a": 134695641.93, "NC_w": 936254.0, "NC_wind_pct": 0.6950885615783783, "ND_a": 42873330.01, "ND_w": 15394895.0, "ND_wind_pct": 35.90785925984573, "NE_a": 39808303.87, "NE_w": 11676802.0, "NE_wind_pct": 29.33257854474874, "NH_a": 19112245.580000002, "NH_w": 476038.0, "NH_wind_pct": 2.490748656443331, "NJ_a": 60963388.35, "NJ_w": 20309.0, "NJ_wind_pct": 0.03331343704749967, "NM_a": 39439512.81, "NM_w": 14389284.0, "NM_wind_pct": 36.48443648206413, "NV_a": 45192785.01, "NV_w": 350636.0, "NV_wind_pct": 0.7758672096052794, "NY_a": 130936043.14, "NY_w": 7068160.1, "NY_wind_pct": 5.398177560965816, "OH_a": 145331001.56, "OH_w": 2949851.52, "OH_wind_pct": 2.0297469145164815, "OK_a": 89894620.03, "OK_w": 37273075.77, "OK_wind_pct": 41.46307727599392, "OR_a": 64282545.17, "OR_w": 8965309.43, "OR_wind_pct": 13.946724427744059, "PA_a": 245720750.91, "PA_w": 3852325.2199999997, "PA_wind_pct": 1.56776552478101, "RI_a": 9812010.14, "RI_w": 192498.0, "RI_wind_pct": 1.9618609974245298, "SC_a": 103942989.53999999, "SD_a": 21865727.34, "SD_w": 12727932.0, "SD_wind_pct": 58.209506604046034, "TN_a": 75446353.13, "TN_w": 0.0, "TN_wind_pct": 0.0, "TX_a": 600981979.53, "TX_w": 130135820.25, "TX_wind_pct": 21.65386395641566, "UT_a": 38144054.78, "UT_w": 793706.0, "UT_wind_pct": 2.0808118187166675, "VA_a": 106388642.5, "VA_w": 49933.0, "VA_wind_pct": 0.046934521229557, "VT_a": 2033030.3699999999, "VT_w": 384315.0, "VT_wind_pct": 18.903554303519826, "WA_a": 101670382.0, "WA_w": 8080924.100000001, "WA_wind_pct": 7.948159474801619, "WI_a": 66253086.199999996, "WI_w": 1959761.0, "WI_wind_pct": 2.957992015774203, "WV_a": 53389455.5, "WV_w": 1991205.0, "WV_wind_pct": 3.7295847679135816, "WY_a": 45576516.81, "WY_w": 12725057.0, "WY_wind_pct": 27.920205164094458, "US_a": 4425028525.98, "US_w": 461576632.02, "US_wind_pct": 10.43104308390364}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q134.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
