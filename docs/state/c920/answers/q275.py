"""Reprint the figures of question q275 of chain 920 from q275.csv alone.

Which state's power plants burn the most natural gas, and how much more than in 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q275.py [q275.csv]
"""
import csv, os, sys

SPEC = [["sum", "AL_2010", "AL2010"], ["sum", "AL_2025", "AL2025"], ["diff", "AL_more", "AL_2025", "AL_2010"], ["sum", "AR_2010", "AR2010"], ["sum", "AR_2025", "AR2025"], ["diff", "AR_more", "AR_2025", "AR_2010"], ["sum", "AZ_2010", "AZ2010"], ["sum", "AZ_2025", "AZ2025"], ["diff", "AZ_more", "AZ_2025", "AZ_2010"], ["sum", "CA_2010", "CA2010"], ["sum", "CA_2025", "CA2025"], ["diff", "CA_more", "CA_2025", "CA_2010"], ["sum", "CO_2010", "CO2010"], ["sum", "CO_2025", "CO2025"], ["diff", "CO_more", "CO_2025", "CO_2010"], ["sum", "CT_2010", "CT2010"], ["sum", "CT_2025", "CT2025"], ["diff", "CT_more", "CT_2025", "CT_2010"], ["sum", "DE_2010", "DE2010"], ["sum", "DE_2025", "DE2025"], ["diff", "DE_more", "DE_2025", "DE_2010"], ["sum", "FL_2010", "FL2010"], ["sum", "FL_2025", "FL2025"], ["diff", "FL_more", "FL_2025", "FL_2010"], ["sum", "GA_2010", "GA2010"], ["sum", "GA_2025", "GA2025"], ["diff", "GA_more", "GA_2025", "GA_2010"], ["sum", "IA_2010", "IA2010"], ["sum", "IA_2025", "IA2025"], ["diff", "IA_more", "IA_2025", "IA_2010"], ["sum", "ID_2010", "ID2010"], ["sum", "ID_2025", "ID2025"], ["diff", "ID_more", "ID_2025", "ID_2010"], ["sum", "IL_2010", "IL2010"], ["sum", "IL_2025", "IL2025"], ["diff", "IL_more", "IL_2025", "IL_2010"], ["sum", "IN_2010", "IN2010"], ["sum", "IN_2025", "IN2025"], ["diff", "IN_more", "IN_2025", "IN_2010"], ["sum", "KS_2010", "KS2010"], ["sum", "KS_2025", "KS2025"], ["diff", "KS_more", "KS_2025", "KS_2010"], ["sum", "KY_2010", "KY2010"], ["sum", "KY_2025", "KY2025"], ["diff", "KY_more", "KY_2025", "KY_2010"], ["sum", "LA_2010", "LA2010"], ["sum", "LA_2025", "LA2025"], ["diff", "LA_more", "LA_2025", "LA_2010"], ["sum", "MA_2010", "MA2010"], ["sum", "MA_2025", "MA2025"], ["diff", "MA_more", "MA_2025", "MA_2010"], ["sum", "MD_2010", "MD2010"], ["sum", "MD_2025", "MD2025"], ["diff", "MD_more", "MD_2025", "MD_2010"], ["sum", "ME_2010", "ME2010"], ["sum", "ME_2025", "ME2025"], ["diff", "ME_more", "ME_2025", "ME_2010"], ["sum", "MI_2010", "MI2010"], ["sum", "MI_2025", "MI2025"], ["diff", "MI_more", "MI_2025", "MI_2010"], ["sum", "MN_2010", "MN2010"], ["sum", "MN_2025", "MN2025"], ["diff", "MN_more", "MN_2025", "MN_2010"], ["sum", "MO_2010", "MO2010"], ["sum", "MO_2025", "MO2025"], ["diff", "MO_more", "MO_2025", "MO_2010"], ["sum", "MS_2010", "MS2010"], ["sum", "MS_2025", "MS2025"], ["diff", "MS_more", "MS_2025", "MS_2010"], ["sum", "MT_2010", "MT2010"], ["sum", "MT_2025", "MT2025"], ["diff", "MT_more", "MT_2025", "MT_2010"], ["sum", "NC_2010", "NC2010"], ["sum", "NC_2025", "NC2025"], ["diff", "NC_more", "NC_2025", "NC_2010"], ["sum", "ND_2010", "ND2010"], ["sum", "ND_2025", "ND2025"], ["diff", "ND_more", "ND_2025", "ND_2010"], ["sum", "NH_2010", "NH2010"], ["sum", "NH_2025", "NH2025"], ["diff", "NH_more", "NH_2025", "NH_2010"], ["sum", "NJ_2010", "NJ2010"], ["sum", "NJ_2025", "NJ2025"], ["diff", "NJ_more", "NJ_2025", "NJ_2010"], ["sum", "NM_2010", "NM2010"], ["sum", "NM_2025", "NM2025"], ["diff", "NM_more", "NM_2025", "NM_2010"], ["sum", "NV_2010", "NV2010"], ["sum", "NV_2025", "NV2025"], ["diff", "NV_more", "NV_2025", "NV_2010"], ["sum", "NY_2010", "NY2010"], ["sum", "NY_2025", "NY2025"], ["diff", "NY_more", "NY_2025", "NY_2010"], ["sum", "OH_2010", "OH2010"], ["sum", "OH_2025", "OH2025"], ["diff", "OH_more", "OH_2025", "OH_2010"], ["sum", "OK_2010", "OK2010"], ["sum", "OK_2025", "OK2025"], ["diff", "OK_more", "OK_2025", "OK_2010"], ["sum", "OR_2010", "OR2010"], ["sum", "OR_2025", "OR2025"], ["diff", "OR_more", "OR_2025", "OR_2010"], ["sum", "PA_2010", "PA2010"], ["sum", "PA_2025", "PA2025"], ["diff", "PA_more", "PA_2025", "PA_2010"], ["sum", "RI_2010", "RI2010"], ["sum", "RI_2025", "RI2025"], ["diff", "RI_more", "RI_2025", "RI_2010"], ["sum", "SC_2010", "SC2010"], ["sum", "SC_2025", "SC2025"], ["diff", "SC_more", "SC_2025", "SC_2010"], ["sum", "TN_2010", "TN2010"], ["sum", "TN_2025", "TN2025"], ["diff", "TN_more", "TN_2025", "TN_2010"], ["sum", "TX_2010", "TX2010"], ["sum", "TX_2025", "TX2025"], ["diff", "TX_more", "TX_2025", "TX_2010"], ["sum", "UT_2010", "UT2010"], ["sum", "UT_2025", "UT2025"], ["diff", "UT_more", "UT_2025", "UT_2010"], ["sum", "VA_2010", "VA2010"], ["sum", "VA_2025", "VA2025"], ["diff", "VA_more", "VA_2025", "VA_2010"], ["sum", "WA_2010", "WA2010"], ["sum", "WA_2025", "WA2025"], ["diff", "WA_more", "WA_2025", "WA_2010"], ["sum", "WI_2010", "WI2010"], ["sum", "WI_2025", "WI2025"], ["diff", "WI_more", "WI_2025", "WI_2010"], ["sum", "WV_2010", "WV2010"], ["sum", "WV_2025", "WV2025"], ["diff", "WV_more", "WV_2025", "WV_2010"], ["sum", "WY_2010", "WY2010"], ["sum", "WY_2025", "WY2025"], ["diff", "WY_more", "WY_2025", "WY_2010"], ["sum", "US_2010", "US2010"], ["sum", "US_2025", "US2025"], ["pct", "US_pct", "US_2025", "US_2010"]]
EXPECTED = {"AL_2010": 281723.0, "AL_2025": 462065.0, "AL_more": 180342.0, "AR_2010": 96554.0, "AR_2025": 175690.0, "AR_more": 79136.0, "AZ_2010": 224430.0, "AZ_2025": 398467.0, "AZ_more": 174037.0, "CA_2010": 736092.0, "CA_2025": 473610.0, "CA_more": -262482.0, "CO_2010": 92657.0, "CO_2025": 141757.0, "CO_more": 49100.0, "CT_2010": 85144.0, "CT_2025": 164495.0, "CT_more": 79351.0, "DE_2010": 24382.0, "DE_2025": 29569.0, "DE_more": 5187.0, "FL_2010": 981751.0, "FL_2025": 1396732.0, "FL_more": 414981.0, "GA_2010": 175080.0, "GA_2025": 401349.0, "GA_more": 226269.0, "IA_2010": 12558.0, "IA_2025": 61478.0, "IA_more": 48920.0, "ID_2010": 12374.0, "ID_2025": 49329.0, "ID_more": 36955.0, "IL_2010": 45899.0, "IL_2025": 227045.0, "IL_more": 181146.0, "IN_2010": 61243.0, "IN_2025": 288397.0, "IN_more": 227154.0, "KS_2010": 27907.0, "KS_2025": 35403.0, "KS_more": 7496.0, "KY_2010": 19284.0, "KY_2025": 153415.0, "KY_more": 134131.0, "LA_2010": 270527.0, "LA_2025": 384692.0, "LA_more": 114165.0, "MA_2010": 185843.0, "MA_2025": 131819.0, "MA_more": -54024.0, "MD_2010": 30728.0, "MD_2025": 117619.0, "MD_more": 86891.0, "ME_2010": 40392.0, "ME_2025": 44764.0, "ME_more": 4372.0, "MI_2010": 113245.0, "MI_2025": 405449.0, "MI_more": 292204.0, "MN_2010": 36077.0, "MN_2025": 98306.0, "MN_more": 62229.0, "MO_2010": 40216.0, "MO_2025": 81292.0, "MO_more": 41076.0, "MS_2010": 235249.0, "MS_2025": 422045.0, "MS_more": 186796.0, "MT_2010": 705.0, "MT_2025": 12539.0, "MT_more": 11834.0, "NC_2010": 73072.0, "NC_2025": 417715.0, "NC_more": 344643.0, "ND_2010": 0.0, "ND_2025": 25051.0, "ND_more": 25051.0, "NH_2010": 38935.0, "NH_2025": 38325.0, "NH_more": -610.0, "NJ_2010": 199058.0, "NJ_2025": 226749.0, "NJ_more": 27691.0, "NM_2010": 70694.0, "NM_2025": 94965.0, "NM_more": 24271.0, "NV_2010": 175838.0, "NV_2025": 167701.0, "NV_more": -8137.0, "NY_2010": 425488.0, "NY_2025": 507500.0, "NY_more": 82012.0, "OH_2010": 58161.0, "OH_2025": 564571.0, "OH_more": 506410.0, "OK_2010": 288986.0, "OK_2025": 323059.0, "OK_more": 34073.0, "OR_2010": 108827.0, "OR_2025": 158296.0, "OR_more": 49469.0, "PA_2010": 245559.0, "PA_2025": 999090.0, "PA_more": 753531.0, "RI_2010": 57121.0, "RI_2025": 68547.0, "RI_more": 11426.0, "SC_2010": 86830.0, "SC_2025": 172011.0, "SC_more": 85181.0, "TN_2010": 22156.0, "TN_2025": 124503.0, "TN_more": 102347.0, "TX_2010": 1348657.0, "TX_2025": 2077381.0, "TX_more": 728724.0, "UT_2010": 48400.0, "UT_2025": 83374.0, "UT_more": 34974.0, "VA_2010": 139756.0, "VA_2025": 434763.0, "VA_more": 295007.0, "WA_2010": 79535.0, "WA_2025": 111962.0, "WA_more": 32427.0, "WI_2010": 42639.0, "WI_2025": 172494.0, "WI_more": 129855.0, "WV_2010": 1482.0, "WV_2025": 27575.0, "WV_more": 26093.0, "WY_2010": 593.0, "WY_2025": 40894.0, "WY_more": 40301.0, "US_2010": 7387184.0, "US_2025": 13054265.0, "US_pct": 76.71503782767562}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q275.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
