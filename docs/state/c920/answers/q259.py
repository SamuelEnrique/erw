"""Reprint the figures of question q259 of chain 920 from q259.csv alone.

Which state added the most power plant capacity in 2026, and of what kind?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q259.py [q259.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_2025", "AK_2025"], ["sum", "AK_2026", "AK_2026"], ["sum", "AL_2026", "AL_2026"], ["sum", "AR_2025", "AR_2025"], ["sum", "AR_2026", "AR_2026"], ["sum", "AZ_2025", "AZ_2025"], ["sum", "AZ_2026", "AZ_2026"], ["sum", "CA_2025", "CA_2025"], ["sum", "CA_2026", "CA_2026"], ["sum", "CO_2025", "CO_2025"], ["sum", "CO_2026", "CO_2026"], ["sum", "CT_2025", "CT_2025"], ["sum", "CT_2026", "CT_2026"], ["sum", "DC_2025", "DC_2025"], ["sum", "DE_2025", "DE_2025"], ["sum", "DE_2026", "DE_2026"], ["sum", "FL_2025", "FL_2025"], ["sum", "FL_2026", "FL_2026"], ["sum", "GA_2025", "GA_2025"], ["sum", "GA_2026", "GA_2026"], ["sum", "HI_2025", "HI_2025"], ["sum", "IA_2025", "IA_2025"], ["sum", "IA_2026", "IA_2026"], ["sum", "ID_2025", "ID_2025"], ["sum", "ID_2026", "ID_2026"], ["sum", "IL_2025", "IL_2025"], ["sum", "IL_2026", "IL_2026"], ["sum", "IN_2025", "IN_2025"], ["sum", "IN_2026", "IN_2026"], ["sum", "KS_2025", "KS_2025"], ["sum", "KS_2026", "KS_2026"], ["sum", "KY_2025", "KY_2025"], ["sum", "KY_2026", "KY_2026"], ["sum", "LA_2025", "LA_2025"], ["sum", "LA_2026", "LA_2026"], ["sum", "MA_2025", "MA_2025"], ["sum", "MA_2026", "MA_2026"], ["sum", "MD_2025", "MD_2025"], ["sum", "MD_2026", "MD_2026"], ["sum", "ME_2025", "ME_2025"], ["sum", "ME_2026", "ME_2026"], ["sum", "MI_2025", "MI_2025"], ["sum", "MI_2026", "MI_2026"], ["sum", "MN_2025", "MN_2025"], ["sum", "MN_2026", "MN_2026"], ["sum", "MO_2025", "MO_2025"], ["sum", "MO_2026", "MO_2026"], ["sum", "MS_2025", "MS_2025"], ["sum", "MS_2026", "MS_2026"], ["sum", "MT_2025", "MT_2025"], ["sum", "NC_2025", "NC_2025"], ["sum", "NC_2026", "NC_2026"], ["sum", "ND_2025", "ND_2025"], ["sum", "ND_2026", "ND_2026"], ["sum", "NE_2025", "NE_2025"], ["sum", "NE_2026", "NE_2026"], ["sum", "NH_2026", "NH_2026"], ["sum", "NJ_2025", "NJ_2025"], ["sum", "NJ_2026", "NJ_2026"], ["sum", "NM_2025", "NM_2025"], ["sum", "NM_2026", "NM_2026"], ["sum", "NV_2025", "NV_2025"], ["sum", "NV_2026", "NV_2026"], ["sum", "NY_2025", "NY_2025"], ["sum", "NY_2026", "NY_2026"], ["sum", "OH_2025", "OH_2025"], ["sum", "OH_2026", "OH_2026"], ["sum", "OK_2025", "OK_2025"], ["sum", "OK_2026", "OK_2026"], ["sum", "OR_2025", "OR_2025"], ["sum", "OR_2026", "OR_2026"], ["sum", "PA_2025", "PA_2025"], ["sum", "PA_2026", "PA_2026"], ["sum", "RI_2025", "RI_2025"], ["sum", "RI_2026", "RI_2026"], ["sum", "SC_2025", "SC_2025"], ["sum", "SC_2026", "SC_2026"], ["sum", "SD_2026", "SD_2026"], ["sum", "TN_2025", "TN_2025"], ["sum", "TN_2026", "TN_2026"], ["sum", "TX_2025", "TX_2025"], ["sum", "TX_2026", "TX_2026"], ["sum", "UT_2025", "UT_2025"], ["sum", "UT_2026", "UT_2026"], ["sum", "VA_2025", "VA_2025"], ["sum", "VA_2026", "VA_2026"], ["sum", "WA_2026", "WA_2026"], ["sum", "WI_2025", "WI_2025"], ["sum", "WI_2026", "WI_2026"], ["sum", "WV_2025", "WV_2025"], ["sum", "WY_2025", "WY_2025"], ["sum", "US_2025", "US_2025"], ["sum", "US_2026", "US_2026"]]
EXPECTED = {"AK_2025": 13.9, "AK_2026": 0.4, "AL_2026": 240.0, "AR_2025": 682.0, "AR_2026": 508.4, "AZ_2025": 4048.1, "AZ_2026": 5560.5, "CA_2025": 4213.5, "CA_2026": 2928.4, "CO_2025": 698.9, "CO_2026": 1407.3, "CT_2025": 158.7, "CT_2026": 8.8, "DC_2025": 3.3, "DE_2025": 4.0, "DE_2026": 20.3, "FL_2025": 1227.0, "FL_2026": 1213.6, "GA_2025": 653.8, "GA_2026": 857.2, "HI_2025": 191.3, "IA_2025": 3.9, "IA_2026": 249.0, "ID_2025": 637.5, "ID_2026": 342.5, "IL_2025": 944.2, "IL_2026": 1843.8999999999999, "IN_2025": 2419.5, "IN_2026": 951.0, "KS_2025": 811.1, "KS_2026": 373.6, "KY_2025": 710.0, "KY_2026": 236.0, "LA_2025": 172.5, "LA_2026": 203.5, "MA_2025": 206.7, "MA_2026": 1062.0, "MD_2025": 171.6, "MD_2026": 249.9, "ME_2025": 193.8, "ME_2026": 1.0, "MI_2025": 725.9, "MI_2026": 1513.2, "MN_2025": 256.7, "MN_2026": 258.9, "MO_2025": 500.0, "MO_2026": 485.9, "MS_2025": 250.0, "MS_2026": 254.8, "MT_2025": 253.5, "NC_2025": 104.3, "NC_2026": 317.2, "ND_2025": 604.1999999999999, "ND_2026": 250.0, "NE_2025": 555.2, "NE_2026": 3.0, "NH_2026": 4.0, "NJ_2025": 58.800000000000004, "NJ_2026": 91.7, "NM_2025": 617.8, "NM_2026": 4514.2, "NV_2025": 672.8, "NV_2026": 400.0, "NY_2025": 370.7, "NY_2026": 226.0, "OH_2025": 1077.6, "OH_2026": 1727.1, "OK_2025": 270.0, "OK_2026": 1749.1, "OR_2025": 573.8, "OR_2026": 170.5, "PA_2025": 253.1, "PA_2026": 234.3, "RI_2025": 12.8, "RI_2026": 715.0, "SC_2025": 101.3, "SC_2026": 117.7, "SD_2026": 4.9, "TN_2025": 869.5, "TN_2026": 424.2, "TX_2025": 12094.1, "TX_2026": 13247.0, "UT_2025": 1373.1, "UT_2026": 1341.1, "VA_2025": 193.8, "VA_2026": 353.0, "WA_2026": 80.0, "WI_2025": 550.6, "WI_2026": 286.0, "WV_2025": 5.8, "WY_2025": 580.4, "US_2025": 41091.1, "US_2026": 47026.1}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q259.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
