"""Reprint the figures of question q236 of chain 920 from q236.csv alone.

In which state are there most electric cars for each public charger, and in which fewest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q236.py [q236.csv]
"""
import csv, os, sys

SPEC = [["val", "AK_ev", "AK_ev"], ["val", "AK_ports", "AK_ports"], ["ratio", "AK_ev_per_port", "AK_ev", "AK_ports"], ["val", "AL_ev", "AL_ev"], ["val", "AL_ports", "AL_ports"], ["ratio", "AL_ev_per_port", "AL_ev", "AL_ports"], ["val", "AR_ev", "AR_ev"], ["val", "AR_ports", "AR_ports"], ["ratio", "AR_ev_per_port", "AR_ev", "AR_ports"], ["val", "AZ_ev", "AZ_ev"], ["val", "AZ_ports", "AZ_ports"], ["ratio", "AZ_ev_per_port", "AZ_ev", "AZ_ports"], ["val", "CA_ev", "CA_ev"], ["val", "CA_ports", "CA_ports"], ["ratio", "CA_ev_per_port", "CA_ev", "CA_ports"], ["val", "CO_ev", "CO_ev"], ["val", "CO_ports", "CO_ports"], ["ratio", "CO_ev_per_port", "CO_ev", "CO_ports"], ["val", "CT_ev", "CT_ev"], ["val", "CT_ports", "CT_ports"], ["ratio", "CT_ev_per_port", "CT_ev", "CT_ports"], ["val", "DC_ev", "DC_ev"], ["val", "DC_ports", "DC_ports"], ["ratio", "DC_ev_per_port", "DC_ev", "DC_ports"], ["val", "DE_ev", "DE_ev"], ["val", "DE_ports", "DE_ports"], ["ratio", "DE_ev_per_port", "DE_ev", "DE_ports"], ["val", "FL_ev", "FL_ev"], ["val", "FL_ports", "FL_ports"], ["ratio", "FL_ev_per_port", "FL_ev", "FL_ports"], ["val", "GA_ev", "GA_ev"], ["val", "GA_ports", "GA_ports"], ["ratio", "GA_ev_per_port", "GA_ev", "GA_ports"], ["val", "HI_ev", "HI_ev"], ["val", "HI_ports", "HI_ports"], ["ratio", "HI_ev_per_port", "HI_ev", "HI_ports"], ["val", "IA_ev", "IA_ev"], ["val", "IA_ports", "IA_ports"], ["ratio", "IA_ev_per_port", "IA_ev", "IA_ports"], ["val", "ID_ev", "ID_ev"], ["val", "ID_ports", "ID_ports"], ["ratio", "ID_ev_per_port", "ID_ev", "ID_ports"], ["val", "IL_ev", "IL_ev"], ["val", "IL_ports", "IL_ports"], ["ratio", "IL_ev_per_port", "IL_ev", "IL_ports"], ["val", "IN_ev", "IN_ev"], ["val", "IN_ports", "IN_ports"], ["ratio", "IN_ev_per_port", "IN_ev", "IN_ports"], ["val", "KS_ev", "KS_ev"], ["val", "KS_ports", "KS_ports"], ["ratio", "KS_ev_per_port", "KS_ev", "KS_ports"], ["val", "KY_ev", "KY_ev"], ["val", "KY_ports", "KY_ports"], ["ratio", "KY_ev_per_port", "KY_ev", "KY_ports"], ["val", "LA_ev", "LA_ev"], ["val", "LA_ports", "LA_ports"], ["ratio", "LA_ev_per_port", "LA_ev", "LA_ports"], ["val", "MA_ev", "MA_ev"], ["val", "MA_ports", "MA_ports"], ["ratio", "MA_ev_per_port", "MA_ev", "MA_ports"], ["val", "MD_ev", "MD_ev"], ["val", "MD_ports", "MD_ports"], ["ratio", "MD_ev_per_port", "MD_ev", "MD_ports"], ["val", "ME_ev", "ME_ev"], ["val", "ME_ports", "ME_ports"], ["ratio", "ME_ev_per_port", "ME_ev", "ME_ports"], ["val", "MI_ev", "MI_ev"], ["val", "MI_ports", "MI_ports"], ["ratio", "MI_ev_per_port", "MI_ev", "MI_ports"], ["val", "MN_ev", "MN_ev"], ["val", "MN_ports", "MN_ports"], ["ratio", "MN_ev_per_port", "MN_ev", "MN_ports"], ["val", "MO_ev", "MO_ev"], ["val", "MO_ports", "MO_ports"], ["ratio", "MO_ev_per_port", "MO_ev", "MO_ports"], ["val", "MS_ev", "MS_ev"], ["val", "MS_ports", "MS_ports"], ["ratio", "MS_ev_per_port", "MS_ev", "MS_ports"], ["val", "MT_ev", "MT_ev"], ["val", "MT_ports", "MT_ports"], ["ratio", "MT_ev_per_port", "MT_ev", "MT_ports"], ["val", "NC_ev", "NC_ev"], ["val", "NC_ports", "NC_ports"], ["ratio", "NC_ev_per_port", "NC_ev", "NC_ports"], ["val", "ND_ev", "ND_ev"], ["val", "ND_ports", "ND_ports"], ["ratio", "ND_ev_per_port", "ND_ev", "ND_ports"], ["val", "NE_ev", "NE_ev"], ["val", "NE_ports", "NE_ports"], ["ratio", "NE_ev_per_port", "NE_ev", "NE_ports"], ["val", "NH_ev", "NH_ev"], ["val", "NH_ports", "NH_ports"], ["ratio", "NH_ev_per_port", "NH_ev", "NH_ports"], ["val", "NJ_ev", "NJ_ev"], ["val", "NJ_ports", "NJ_ports"], ["ratio", "NJ_ev_per_port", "NJ_ev", "NJ_ports"], ["val", "NM_ev", "NM_ev"], ["val", "NM_ports", "NM_ports"], ["ratio", "NM_ev_per_port", "NM_ev", "NM_ports"], ["val", "NV_ev", "NV_ev"], ["val", "NV_ports", "NV_ports"], ["ratio", "NV_ev_per_port", "NV_ev", "NV_ports"], ["val", "NY_ev", "NY_ev"], ["val", "NY_ports", "NY_ports"], ["ratio", "NY_ev_per_port", "NY_ev", "NY_ports"], ["val", "OH_ev", "OH_ev"], ["val", "OH_ports", "OH_ports"], ["ratio", "OH_ev_per_port", "OH_ev", "OH_ports"], ["val", "OK_ev", "OK_ev"], ["val", "OK_ports", "OK_ports"], ["ratio", "OK_ev_per_port", "OK_ev", "OK_ports"], ["val", "OR_ev", "OR_ev"], ["val", "OR_ports", "OR_ports"], ["ratio", "OR_ev_per_port", "OR_ev", "OR_ports"], ["val", "PA_ev", "PA_ev"], ["val", "PA_ports", "PA_ports"], ["ratio", "PA_ev_per_port", "PA_ev", "PA_ports"], ["val", "RI_ev", "RI_ev"], ["val", "RI_ports", "RI_ports"], ["ratio", "RI_ev_per_port", "RI_ev", "RI_ports"], ["val", "SC_ev", "SC_ev"], ["val", "SC_ports", "SC_ports"], ["ratio", "SC_ev_per_port", "SC_ev", "SC_ports"], ["val", "SD_ev", "SD_ev"], ["val", "SD_ports", "SD_ports"], ["ratio", "SD_ev_per_port", "SD_ev", "SD_ports"], ["val", "TN_ev", "TN_ev"], ["val", "TN_ports", "TN_ports"], ["ratio", "TN_ev_per_port", "TN_ev", "TN_ports"], ["val", "TX_ev", "TX_ev"], ["val", "TX_ports", "TX_ports"], ["ratio", "TX_ev_per_port", "TX_ev", "TX_ports"], ["val", "UT_ev", "UT_ev"], ["val", "UT_ports", "UT_ports"], ["ratio", "UT_ev_per_port", "UT_ev", "UT_ports"], ["val", "VA_ev", "VA_ev"], ["val", "VA_ports", "VA_ports"], ["ratio", "VA_ev_per_port", "VA_ev", "VA_ports"], ["val", "VT_ev", "VT_ev"], ["val", "VT_ports", "VT_ports"], ["ratio", "VT_ev_per_port", "VT_ev", "VT_ports"], ["val", "WA_ev", "WA_ev"], ["val", "WA_ports", "WA_ports"], ["ratio", "WA_ev_per_port", "WA_ev", "WA_ports"], ["val", "WI_ev", "WI_ev"], ["val", "WI_ports", "WI_ports"], ["ratio", "WI_ev_per_port", "WI_ev", "WI_ports"], ["val", "WV_ev", "WV_ev"], ["val", "WV_ports", "WV_ports"], ["ratio", "WV_ev_per_port", "WV_ev", "WV_ports"], ["val", "WY_ev", "WY_ev"], ["val", "WY_ports", "WY_ports"], ["ratio", "WY_ev_per_port", "WY_ev", "WY_ports"], ["sum", "us_ev", "us_ev"], ["sum", "us_ports", "us_ports"], ["ratio", "us_ev_per_port", "us_ev", "us_ports"]]
EXPECTED = {"AK_ev": 4100.0, "AK_ports": 213.0, "AK_ev_per_port": 19.248826291079812, "AL_ev": 24400.0, "AL_ports": 2119.0, "AL_ev_per_port": 11.514865502595564, "AR_ev": 12300.0, "AR_ports": 1192.0, "AR_ev_per_port": 10.318791946308725, "AZ_ev": 141800.0, "AZ_ports": 5072.0, "AZ_ev_per_port": 27.957413249211356, "CA_ev": 1843100.0, "CA_ports": 74599.0, "CA_ev_per_port": 24.70676550624003, "CO_ev": 162800.0, "CO_ports": 7547.0, "CO_ev_per_port": 21.571485358420563, "CT_ev": 48800.0, "CT_ports": 5087.0, "CT_ev_per_port": 9.593080401022213, "DC_ev": 12900.0, "DC_ports": 1391.0, "DC_ev_per_port": 9.273903666427032, "DE_ev": 16000.0, "DE_ports": 824.0, "DE_ev_per_port": 19.41747572815534, "FL_ev": 450400.0, "FL_ports": 15377.0, "FL_ev_per_port": 29.29049879690447, "GA_ev": 161200.0, "GA_ports": 8434.0, "GA_ev_per_port": 19.113113587858667, "HI_ev": 35100.0, "HI_ports": 1156.0, "HI_ev_per_port": 30.363321799307958, "IA_ev": 15100.0, "IA_ports": 1314.0, "IA_ev_per_port": 11.491628614916285, "ID_ev": 14100.0, "ID_ports": 745.0, "ID_ev_per_port": 18.926174496644297, "IL_ev": 164900.0, "IL_ports": 6022.0, "IL_ev_per_port": 27.382929259382266, "IN_ev": 47200.0, "IN_ports": 2419.0, "IN_ev_per_port": 19.51219512195122, "KS_ev": 18700.0, "KS_ports": 1540.0, "KS_ev_per_port": 12.142857142857142, "KY_ev": 20700.0, "KY_ports": 1264.0, "KY_ev_per_port": 16.376582278481013, "LA_ev": 22600.0, "LA_ports": 1020.0, "LA_ev_per_port": 22.15686274509804, "MA_ev": 113900.0, "MA_ports": 11081.0, "MA_ev_per_port": 10.278855698944138, "MD_ev": 120500.0, "MD_ports": 6187.0, "MD_ev_per_port": 19.476321318894456, "ME_ev": 11900.0, "ME_ports": 1664.0, "ME_ev_per_port": 7.1514423076923075, "MI_ev": 112600.0, "MI_ports": 5870.0, "MI_ev_per_port": 19.18228279386712, "MN_ev": 59800.0, "MN_ports": 3099.0, "MN_ev_per_port": 19.296547273313973, "MO_ev": 43700.0, "MO_ports": 3406.0, "MO_ev_per_port": 12.830299471520846, "MS_ev": 7200.0, "MS_ports": 859.0, "MS_ev_per_port": 8.381839348079161, "MT_ev": 6900.0, "MT_ports": 490.0, "MT_ev_per_port": 14.081632653061224, "NC_ev": 121000.0, "NC_ports": 6438.0, "NC_ev_per_port": 18.79465672569121, "ND_ev": 1900.0, "ND_ports": 284.0, "ND_ev_per_port": 6.690140845070423, "NE_ev": 11800.0, "NE_ports": 732.0, "NE_ev_per_port": 16.120218579234972, "NH_ev": 16100.0, "NH_ports": 887.0, "NH_ev_per_port": 18.1510710259301, "NJ_ev": 210000.0, "NJ_ports": 6270.0, "NJ_ev_per_port": 33.49282296650718, "NM_ev": 16600.0, "NM_ports": 1304.0, "NM_ev_per_port": 12.730061349693251, "NV_ev": 85600.0, "NV_ports": 3003.0, "NV_ev_per_port": 28.504828504828506, "NY_ev": 209300.0, "NY_ports": 20363.0, "NY_ev_per_port": 10.278446201443796, "OH_ev": 94200.0, "OH_ports": 5657.0, "OH_ev_per_port": 16.651935654940782, "OK_ev": 26800.0, "OK_ports": 1980.0, "OK_ev_per_port": 13.535353535353535, "OR_ev": 98000.0, "OR_ports": 4489.0, "OR_ev_per_port": 21.83114279349521, "PA_ev": 113400.0, "PA_ports": 6145.0, "PA_ev_per_port": 18.454027664768105, "RI_ev": 9800.0, "RI_ports": 1042.0, "RI_ev_per_port": 9.404990403071018, "SC_ev": 35700.0, "SC_ports": 2322.0, "SC_ev_per_port": 15.37467700258398, "SD_ev": 3000.0, "SD_ports": 323.0, "SD_ev_per_port": 9.287925696594428, "TN_ev": 55400.0, "TN_ports": 3471.0, "TN_ev_per_port": 15.960818208009218, "TX_ev": 387400.0, "TX_ports": 13539.0, "TX_ev_per_port": 28.61363468498412, "UT_ev": 68400.0, "UT_ports": 3133.0, "UT_ev_per_port": 21.83210979891478, "VA_ev": 134900.0, "VA_ports": 6540.0, "VA_ev_per_port": 20.62691131498471, "VT_ev": 11900.0, "VT_ports": 1462.0, "VT_ev_per_port": 8.13953488372093, "WA_ev": 236400.0, "WA_ports": 8828.0, "WA_ev_per_port": 26.778432260987767, "WI_ev": 41900.0, "WI_ports": 2294.0, "WI_ev_per_port": 18.265039232781167, "WV_ev": 5000.0, "WV_ports": 633.0, "WV_ev_per_port": 7.898894154818326, "WY_ev": 1900.0, "WY_ports": 358.0, "WY_ev_per_port": 5.307262569832402, "us_ev": 5689100.0, "us_ports": 271488.0, "us_ev_per_port": 20.955254007543612}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q236.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
