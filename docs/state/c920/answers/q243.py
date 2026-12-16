"""Reprint the figures of question q243 of chain 920 from q243.csv alone.

In which states do most homes heat with electricity, and in which with gas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q243.py [q243.csv]
"""
import csv, os, sys

SPEC = [["val", "US_gas", "US_gas"], ["mean", "US_el", "US_el"], ["share", "US_gas_pct", "US_gas", "US_el"], ["val", "AK_gas", "AK_gas"], ["mean", "AK_el", "AK_el"], ["share", "AK_gas_pct", "AK_gas", "AK_el"], ["val", "AL_gas", "AL_gas"], ["mean", "AL_el", "AL_el"], ["share", "AL_gas_pct", "AL_gas", "AL_el"], ["val", "AR_gas", "AR_gas"], ["mean", "AR_el", "AR_el"], ["share", "AR_gas_pct", "AR_gas", "AR_el"], ["val", "AZ_gas", "AZ_gas"], ["mean", "AZ_el", "AZ_el"], ["share", "AZ_gas_pct", "AZ_gas", "AZ_el"], ["val", "CA_gas", "CA_gas"], ["mean", "CA_el", "CA_el"], ["share", "CA_gas_pct", "CA_gas", "CA_el"], ["val", "CO_gas", "CO_gas"], ["mean", "CO_el", "CO_el"], ["share", "CO_gas_pct", "CO_gas", "CO_el"], ["val", "CT_gas", "CT_gas"], ["mean", "CT_el", "CT_el"], ["share", "CT_gas_pct", "CT_gas", "CT_el"], ["val", "DC_gas", "DC_gas"], ["mean", "DC_el", "DC_el"], ["share", "DC_gas_pct", "DC_gas", "DC_el"], ["val", "DE_gas", "DE_gas"], ["mean", "DE_el", "DE_el"], ["share", "DE_gas_pct", "DE_gas", "DE_el"], ["val", "FL_gas", "FL_gas"], ["mean", "FL_el", "FL_el"], ["share", "FL_gas_pct", "FL_gas", "FL_el"], ["val", "GA_gas", "GA_gas"], ["mean", "GA_el", "GA_el"], ["share", "GA_gas_pct", "GA_gas", "GA_el"], ["val", "HI_gas", "HI_gas"], ["mean", "HI_el", "HI_el"], ["share", "HI_gas_pct", "HI_gas", "HI_el"], ["val", "IA_gas", "IA_gas"], ["mean", "IA_el", "IA_el"], ["share", "IA_gas_pct", "IA_gas", "IA_el"], ["val", "ID_gas", "ID_gas"], ["mean", "ID_el", "ID_el"], ["share", "ID_gas_pct", "ID_gas", "ID_el"], ["val", "IL_gas", "IL_gas"], ["mean", "IL_el", "IL_el"], ["share", "IL_gas_pct", "IL_gas", "IL_el"], ["val", "IN_gas", "IN_gas"], ["mean", "IN_el", "IN_el"], ["share", "IN_gas_pct", "IN_gas", "IN_el"], ["val", "KS_gas", "KS_gas"], ["mean", "KS_el", "KS_el"], ["share", "KS_gas_pct", "KS_gas", "KS_el"], ["val", "KY_gas", "KY_gas"], ["mean", "KY_el", "KY_el"], ["share", "KY_gas_pct", "KY_gas", "KY_el"], ["val", "LA_gas", "LA_gas"], ["mean", "LA_el", "LA_el"], ["share", "LA_gas_pct", "LA_gas", "LA_el"], ["val", "MA_gas", "MA_gas"], ["mean", "MA_el", "MA_el"], ["share", "MA_gas_pct", "MA_gas", "MA_el"], ["val", "MD_gas", "MD_gas"], ["mean", "MD_el", "MD_el"], ["share", "MD_gas_pct", "MD_gas", "MD_el"], ["val", "ME_gas", "ME_gas"], ["mean", "ME_el", "ME_el"], ["share", "ME_gas_pct", "ME_gas", "ME_el"], ["val", "MI_gas", "MI_gas"], ["mean", "MI_el", "MI_el"], ["share", "MI_gas_pct", "MI_gas", "MI_el"], ["val", "MN_gas", "MN_gas"], ["mean", "MN_el", "MN_el"], ["share", "MN_gas_pct", "MN_gas", "MN_el"], ["val", "MO_gas", "MO_gas"], ["mean", "MO_el", "MO_el"], ["share", "MO_gas_pct", "MO_gas", "MO_el"], ["val", "MS_gas", "MS_gas"], ["mean", "MS_el", "MS_el"], ["share", "MS_gas_pct", "MS_gas", "MS_el"], ["val", "MT_gas", "MT_gas"], ["mean", "MT_el", "MT_el"], ["share", "MT_gas_pct", "MT_gas", "MT_el"], ["val", "NC_gas", "NC_gas"], ["mean", "NC_el", "NC_el"], ["share", "NC_gas_pct", "NC_gas", "NC_el"], ["val", "ND_gas", "ND_gas"], ["mean", "ND_el", "ND_el"], ["share", "ND_gas_pct", "ND_gas", "ND_el"], ["val", "NE_gas", "NE_gas"], ["mean", "NE_el", "NE_el"], ["share", "NE_gas_pct", "NE_gas", "NE_el"], ["val", "NH_gas", "NH_gas"], ["mean", "NH_el", "NH_el"], ["share", "NH_gas_pct", "NH_gas", "NH_el"], ["val", "NJ_gas", "NJ_gas"], ["mean", "NJ_el", "NJ_el"], ["share", "NJ_gas_pct", "NJ_gas", "NJ_el"], ["val", "NM_gas", "NM_gas"], ["mean", "NM_el", "NM_el"], ["share", "NM_gas_pct", "NM_gas", "NM_el"], ["val", "NV_gas", "NV_gas"], ["mean", "NV_el", "NV_el"], ["share", "NV_gas_pct", "NV_gas", "NV_el"], ["val", "NY_gas", "NY_gas"], ["mean", "NY_el", "NY_el"], ["share", "NY_gas_pct", "NY_gas", "NY_el"], ["val", "OH_gas", "OH_gas"], ["mean", "OH_el", "OH_el"], ["share", "OH_gas_pct", "OH_gas", "OH_el"], ["val", "OK_gas", "OK_gas"], ["mean", "OK_el", "OK_el"], ["share", "OK_gas_pct", "OK_gas", "OK_el"], ["val", "OR_gas", "OR_gas"], ["mean", "OR_el", "OR_el"], ["share", "OR_gas_pct", "OR_gas", "OR_el"], ["val", "PA_gas", "PA_gas"], ["mean", "PA_el", "PA_el"], ["share", "PA_gas_pct", "PA_gas", "PA_el"], ["val", "RI_gas", "RI_gas"], ["mean", "RI_el", "RI_el"], ["share", "RI_gas_pct", "RI_gas", "RI_el"], ["val", "SC_gas", "SC_gas"], ["mean", "SC_el", "SC_el"], ["share", "SC_gas_pct", "SC_gas", "SC_el"], ["val", "SD_gas", "SD_gas"], ["mean", "SD_el", "SD_el"], ["share", "SD_gas_pct", "SD_gas", "SD_el"], ["val", "TN_gas", "TN_gas"], ["mean", "TN_el", "TN_el"], ["share", "TN_gas_pct", "TN_gas", "TN_el"], ["val", "TX_gas", "TX_gas"], ["mean", "TX_el", "TX_el"], ["share", "TX_gas_pct", "TX_gas", "TX_el"], ["val", "UT_gas", "UT_gas"], ["mean", "UT_el", "UT_el"], ["share", "UT_gas_pct", "UT_gas", "UT_el"], ["val", "VA_gas", "VA_gas"], ["mean", "VA_el", "VA_el"], ["share", "VA_gas_pct", "VA_gas", "VA_el"], ["val", "VT_gas", "VT_gas"], ["mean", "VT_el", "VT_el"], ["share", "VT_gas_pct", "VT_gas", "VT_el"], ["val", "WA_gas", "WA_gas"], ["mean", "WA_el", "WA_el"], ["share", "WA_gas_pct", "WA_gas", "WA_el"], ["val", "WI_gas", "WI_gas"], ["mean", "WI_el", "WI_el"], ["share", "WI_gas_pct", "WI_gas", "WI_el"], ["val", "WV_gas", "WV_gas"], ["mean", "WV_el", "WV_el"], ["share", "WV_gas_pct", "WV_gas", "WV_el"], ["val", "WY_gas", "WY_gas"], ["mean", "WY_el", "WY_el"], ["share", "WY_gas_pct", "WY_gas", "WY_el"]]
EXPECTED = {"US_gas": 73719064.0, "US_el": 143144073.08333334, "US_gas_pct": 51.49990664097102, "AK_gas": 143614.0, "AK_el": 298394.5833333333, "AK_gas_pct": 48.12888973911781, "AL_gas": 799428.0, "AL_el": 2398170.9166666665, "AL_gas_pct": 33.33490513308215, "AR_gas": 568727.0, "AR_el": 1476943.5833333333, "AR_gas_pct": 38.507022639038965, "AZ_gas": 1395584.0, "AZ_el": 3134731.6666666665, "AZ_gas_pct": 44.52004663876068, "CA_gas": 11428636.0, "CA_el": 14217179.083333334, "CA_gas_pct": 80.38610144116201, "CO_gas": 1937980.0, "CO_el": 2557727.3333333335, "CO_gas_pct": 75.76960900966509, "CT_gas": 597512.0, "CT_el": 1552745.4166666667, "CT_gas_pct": 38.48100233215951, "DC_gas": 153561.0, "DC_el": 318780.25, "DC_gas_pct": 48.171428436987554, "DE_gas": 203443.0, "DE_el": 473507.0833333333, "DE_gas_pct": 42.96514395683979, "FL_gas": 945906.0, "FL_el": 10443370.166666666, "FL_gas_pct": 9.05747842798065, "GA_gas": 1915244.0, "GA_el": 4815500.25, "GA_gas_pct": 39.77248262005593, "HI_gas": 28624.0, "HI_el": 446510.8333333333, "HI_gas_pct": 6.410594741075712, "IA_gas": 969793.0, "IA_el": 1448810.75, "IA_gas_pct": 66.93717588718886, "ID_gas": 475518.0, "ID_el": 868141.0, "ID_gas_pct": 54.77428205786848, "IL_gas": 4002563.0, "IL_el": 5392473.416666667, "IL_gas_pct": 74.22499270240567, "IN_gas": 1866080.0, "IN_el": 3056214.75, "IN_gas_pct": 61.058536544266076, "KS_gas": 892739.0, "KS_el": 1317084.8333333333, "KS_gas_pct": 67.78143498476243, "KY_gas": 795860.0, "KY_el": 2077213.4166666667, "KY_gas_pct": 38.313829172022565, "LA_gas": 927737.0, "LA_el": 2147741.9166666665, "LA_gas_pct": 43.19592558121994, "MA_gas": 1604279.0, "MA_el": 2924530.3333333335, "MA_gas_pct": 54.85595350866025, "MD_gas": 1210355.0, "MD_el": 2451753.75, "MD_gas_pct": 49.36690725975233, "ME_gas": 42989.0, "ME_el": 742548.5, "ME_gas_pct": 5.789386147840848, "MI_gas": 3441467.0, "MI_el": 4516364.25, "MI_gas_pct": 76.19994335045052, "MN_gas": 1663597.0, "MN_el": 2581181.6666666665, "MN_gas_pct": 64.4509846588352, "MO_gas": 1461770.0, "MO_el": 2933903.6666666665, "MO_gas_pct": 49.82338093127575, "MS_gas": 425053.0, "MS_el": 1340457.75, "MS_gas_pct": 31.70954101313525, "MT_gas": 295415.0, "MT_el": 557429.4166666666, "MT_gas_pct": 52.995947319488735, "NC_gas": 1444353.0, "NC_el": 5067754.666666667, "NC_gas_pct": 28.5008469233975, "ND_gas": 158611.0, "ND_el": 397836.3333333333, "ND_gas_pct": 39.868404846549126, "NE_gas": 560551.0, "NE_el": 905413.6666666666, "NE_gas_pct": 61.91103808535399, "NH_gas": 116692.0, "NH_el": 652607.6666666666, "NH_gas_pct": 17.880880958084568, "NJ_gas": 2839369.0, "NJ_el": 3735635.6666666665, "NJ_gas_pct": 76.00765313748032, "NM_gas": 619406.0, "NM_el": 936097.0833333334, "NM_gas_pct": 66.16899155313752, "NV_gas": 966710.0, "NV_el": 1311755.3333333333, "NV_gas_pct": 73.69590772262917, "NY_gas": 4617162.0, "NY_el": 7420207.916666667, "NY_gas_pct": 62.22415937468958, "OH_gas": 3501459.0, "OH_el": 5142103.583333333, "OH_gas_pct": 68.09390249058738, "OK_gas": 989595.0, "OK_el": 1878819.1666666667, "OK_gas_pct": 52.67111479151577, "OR_gas": 809918.0, "OR_el": 1868009.0, "OR_gas_pct": 43.35728575183524, "PA_gas": 2895337.0, "PA_el": 5534578.25, "PA_gas_pct": 52.3135976982528, "RI_gas": 253412.0, "RI_el": 457382.5, "RI_gas_pct": 55.40483074888086, "SC_gas": 837026.0, "SC_el": 2581881.0833333335, "SC_gas_pct": 32.419231288505316, "SD_gas": 212508.0, "SD_el": 433542.6666666667, "SD_gas_pct": 49.01662889004388, "TN_gas": 1252232.0, "TN_el": 3166100.0833333335, "TN_gas_pct": 39.55124497143581, "TX_gas": 5308705.0, "TX_el": 12547859.75, "TX_gas_pct": 42.30765330318583, "UT_gas": 1102955.0, "UT_el": 1272857.1666666667, "UT_gas_pct": 86.65190634770096, "VA_gas": 1303910.0, "VA_el": 3654479.8333333335, "VA_gas_pct": 35.679770021077786, "VT_gas": 49358.0, "VT_el": 323960.25, "VT_gas_pct": 15.235819826660832, "WA_gas": 1287447.0, "WA_el": 3368974.6666666665, "WA_gas_pct": 38.21480205055465, "WI_gas": 1887729.0, "WI_el": 2843873.6666666665, "WI_gas_pct": 66.37879249441578, "WV_gas": 336511.0, "WV_el": 866456.0, "WV_gas_pct": 38.837632839982646, "WY_gas": 174634.0, "WY_el": 286476.5, "WY_gas_pct": 60.95927589173981}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q243.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
