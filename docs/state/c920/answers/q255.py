"""Reprint the figures of question q255 of chain 920 from q255.csv alone.

Which state burns the most coal for power, and how far has it fallen since 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q255.py [q255.csv]
"""
import csv, os, sys

SPEC = [["sum", "AK_COW_2010", "AK_COW_2010"], ["sum", "AL_COW_2010", "AL_COW_2010"], ["sum", "AR_COW_2010", "AR_COW_2010"], ["sum", "AZ_COW_2010", "AZ_COW_2010"], ["sum", "CA_COW_2010", "CA_COW_2010"], ["sum", "CO_COW_2010", "CO_COW_2010"], ["sum", "CT_COW_2010", "CT_COW_2010"], ["sum", "DE_COW_2010", "DE_COW_2010"], ["sum", "FL_COW_2010", "FL_COW_2010"], ["sum", "GA_COW_2010", "GA_COW_2010"], ["sum", "HI_COW_2010", "HI_COW_2010"], ["sum", "IA_COW_2010", "IA_COW_2010"], ["sum", "ID_COW_2010", "ID_COW_2010"], ["sum", "IL_COW_2010", "IL_COW_2010"], ["sum", "IN_COW_2010", "IN_COW_2010"], ["sum", "KS_COW_2010", "KS_COW_2010"], ["sum", "KY_COW_2010", "KY_COW_2010"], ["sum", "LA_COW_2010", "LA_COW_2010"], ["sum", "MA_COW_2010", "MA_COW_2010"], ["sum", "MD_COW_2010", "MD_COW_2010"], ["sum", "ME_COW_2010", "ME_COW_2010"], ["sum", "MI_COW_2010", "MI_COW_2010"], ["sum", "MN_COW_2010", "MN_COW_2010"], ["sum", "MO_COW_2010", "MO_COW_2010"], ["sum", "MS_COW_2010", "MS_COW_2010"], ["sum", "MT_COW_2010", "MT_COW_2010"], ["sum", "NC_COW_2010", "NC_COW_2010"], ["sum", "ND_COW_2010", "ND_COW_2010"], ["sum", "NE_COW_2010", "NE_COW_2010"], ["sum", "NH_COW_2010", "NH_COW_2010"], ["sum", "NJ_COW_2010", "NJ_COW_2010"], ["sum", "NM_COW_2010", "NM_COW_2010"], ["sum", "NV_COW_2010", "NV_COW_2010"], ["sum", "NY_COW_2010", "NY_COW_2010"], ["sum", "OH_COW_2010", "OH_COW_2010"], ["sum", "OK_COW_2010", "OK_COW_2010"], ["sum", "OR_COW_2010", "OR_COW_2010"], ["sum", "PA_COW_2010", "PA_COW_2010"], ["sum", "SC_COW_2010", "SC_COW_2010"], ["sum", "SD_COW_2010", "SD_COW_2010"], ["sum", "TN_COW_2010", "TN_COW_2010"], ["sum", "TX_COW_2010", "TX_COW_2010"], ["sum", "UT_COW_2010", "UT_COW_2010"], ["sum", "VA_COW_2010", "VA_COW_2010"], ["sum", "WA_COW_2010", "WA_COW_2010"], ["sum", "WI_COW_2010", "WI_COW_2010"], ["sum", "WV_COW_2010", "WV_COW_2010"], ["sum", "WY_COW_2010", "WY_COW_2010"], ["sum", "US_COW_2010", "US_COW_2010"], ["sum", "AK_COW_2026", "AK_COW_2026"], ["sum", "AL_COW_2026", "AL_COW_2026"], ["sum", "AR_COW_2026", "AR_COW_2026"], ["sum", "AZ_COW_2026", "AZ_COW_2026"], ["sum", "CA_COW_2026", "CA_COW_2026"], ["sum", "CO_COW_2026", "CO_COW_2026"], ["sum", "CT_COW_2026", "CT_COW_2026"], ["sum", "DE_COW_2026", "DE_COW_2026"], ["sum", "FL_COW_2026", "FL_COW_2026"], ["sum", "GA_COW_2026", "GA_COW_2026"], ["sum", "IA_COW_2026", "IA_COW_2026"], ["sum", "ID_COW_2026", "ID_COW_2026"], ["sum", "IL_COW_2026", "IL_COW_2026"], ["sum", "IN_COW_2026", "IN_COW_2026"], ["sum", "KS_COW_2026", "KS_COW_2026"], ["sum", "KY_COW_2026", "KY_COW_2026"], ["sum", "LA_COW_2026", "LA_COW_2026"], ["sum", "MA_COW_2026", "MA_COW_2026"], ["sum", "MD_COW_2026", "MD_COW_2026"], ["sum", "ME_COW_2026", "ME_COW_2026"], ["sum", "MI_COW_2026", "MI_COW_2026"], ["sum", "MN_COW_2026", "MN_COW_2026"], ["sum", "MO_COW_2026", "MO_COW_2026"], ["sum", "MS_COW_2026", "MS_COW_2026"], ["sum", "MT_COW_2026", "MT_COW_2026"], ["sum", "NC_COW_2026", "NC_COW_2026"], ["sum", "ND_COW_2026", "ND_COW_2026"], ["sum", "NE_COW_2026", "NE_COW_2026"], ["sum", "NH_COW_2026", "NH_COW_2026"], ["sum", "NJ_COW_2026", "NJ_COW_2026"], ["sum", "NM_COW_2026", "NM_COW_2026"], ["sum", "NV_COW_2026", "NV_COW_2026"], ["sum", "NY_COW_2026", "NY_COW_2026"], ["sum", "OH_COW_2026", "OH_COW_2026"], ["sum", "OK_COW_2026", "OK_COW_2026"], ["sum", "PA_COW_2026", "PA_COW_2026"], ["sum", "RI_COW_2026", "RI_COW_2026"], ["sum", "SC_COW_2026", "SC_COW_2026"], ["sum", "SD_COW_2026", "SD_COW_2026"], ["sum", "TN_COW_2026", "TN_COW_2026"], ["sum", "TX_COW_2026", "TX_COW_2026"], ["sum", "UT_COW_2026", "UT_COW_2026"], ["sum", "VA_COW_2026", "VA_COW_2026"], ["sum", "WA_COW_2026", "WA_COW_2026"], ["sum", "WI_COW_2026", "WI_COW_2026"], ["sum", "WV_COW_2026", "WV_COW_2026"], ["sum", "WY_COW_2026", "WY_COW_2026"], ["sum", "US_COW_2026", "US_COW_2026"], ["pct", "US_pct", "US_COW_2026", "US_COW_2010"]]
EXPECTED = {"AK_COW_2010": 447567.53, "AL_COW_2010": 49616477.12, "AR_COW_2010": 21320100.75, "AZ_COW_2010": 32456286.21, "CA_COW_2010": 1607297.47, "CO_COW_2010": 25652753.43, "CT_COW_2010": 2092357.82, "DE_COW_2010": 2183431.71, "FL_COW_2010": 45722242.75, "GA_COW_2010": 57683078.9, "HI_COW_2010": 1143509.42, "IA_COW_2010": 31234029.63, "ID_COW_2010": 58490.36, "IL_COW_2010": 69756580.95, "IN_COW_2010": 84929885.28999999, "KS_COW_2010": 25183596.64, "KY_COW_2010": 68855870.01, "LA_COW_2010": 17677842.61, "MA_COW_2010": 6673768.39, "MD_COW_2010": 18550941.81, "ME_COW_2010": 68740.46, "MI_COW_2010": 50342890.93, "MN_COW_2010": 21942591.85, "MO_COW_2010": 56396036.16, "MS_COW_2010": 10646333.39, "MT_COW_2010": 13826207.62, "NC_COW_2010": 55728342.19, "ND_COW_2010": 21563947.83, "NE_COW_2010": 17861977.63, "NH_COW_2010": 2585185.76, "NJ_COW_2010": 5373459.2700000005, "NM_COW_2010": 18505039.57, "NV_COW_2010": 5409089.57, "NY_COW_2010": 10707162.8, "OH_COW_2010": 90701828.22, "OK_COW_2010": 24455114.82, "OR_COW_2010": 2889463.59, "PA_COW_2010": 83612038.43, "SC_COW_2010": 29771808.57, "SD_COW_2010": 2516368.42, "TN_COW_2010": 33694438.85, "TX_COW_2010": 113453786.41, "UT_COW_2010": 26946648.68, "VA_COW_2010": 20929480.16, "WA_COW_2010": 6077164.3, "WI_COW_2010": 30595315.35, "WV_COW_2010": 61610987.75, "WY_COW_2010": 31519754.72, "US_COW_2010": 1412577311.91, "AK_COW_2026": 577092.49, "AL_COW_2026": 15802311.33, "AR_COW_2026": 13681301.78, "AZ_COW_2026": 5853824.81, "CA_COW_2026": 13728.460000000001, "CO_COW_2026": 6380203.05, "CT_COW_2026": 0.0, "DE_COW_2026": 0.0, "FL_COW_2026": 9709076.73, "GA_COW_2026": 17531831.59, "IA_COW_2026": 16060272.46, "ID_COW_2026": 0.0, "IL_COW_2026": 21824156.79, "IN_COW_2026": 34929481.18, "KS_COW_2026": 13968072.32, "KY_COW_2026": 34838052.56, "LA_COW_2026": 4382000.91, "MA_COW_2026": 0.0, "MD_COW_2026": 2931892.59, "ME_COW_2026": 16270.64, "MI_COW_2026": 16528922.45, "MN_COW_2026": 9448473.83, "MO_COW_2026": 29690912.37, "MS_COW_2026": 2490972.61, "MT_COW_2026": 5930481.17, "NC_COW_2026": 15827274.61, "ND_COW_2026": 17872650.32, "NE_COW_2026": 13667576.62, "NH_COW_2026": 0.0, "NJ_COW_2026": 0.0, "NM_COW_2026": 6942138.19, "NV_COW_2026": 801202.38, "NY_COW_2026": 0.0, "OH_COW_2026": 25570683.57, "OK_COW_2026": 5053157.07, "PA_COW_2026": 12981566.92, "RI_COW_2026": 0.0, "SC_COW_2026": 14388846.32, "SD_COW_2026": 1179610.73, "TN_COW_2026": 14651449.64, "TX_COW_2026": 50219721.67, "UT_COW_2026": 9594045.86, "VA_COW_2026": 2283119.77, "WA_COW_2026": 7129.83, "WI_COW_2026": 16343959.84, "WV_COW_2026": 37333429.31, "WY_COW_2026": 15586834.08, "US_COW_2026": 522893728.67, "US_pct": -62.983001053374174}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q255.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
