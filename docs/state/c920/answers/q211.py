"""Reprint the figures of question q211 of chain 920 from q211.csv alone.

How much of the oil the US pumps comes from Texas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q211.py [q211.csv]
"""
import csv, os, sys

SPEC = [["sum", "NUS_01", "NUS_01"], ["sum", "NUS_26", "NUS_26"], ["sum", "R3FM_01", "R3FM_01"], ["share", "R3FM_share_01", "R3FM_01", "NUS_01"], ["sum", "R5F_01", "R5F_01"], ["share", "R5F_share_01", "R5F_01", "NUS_01"], ["sum", "SAK_01", "SAK_01"], ["share", "SAK_share_01", "SAK_01", "NUS_01"], ["sum", "SAL_01", "SAL_01"], ["share", "SAL_share_01", "SAL_01", "NUS_01"], ["sum", "SAR_01", "SAR_01"], ["share", "SAR_share_01", "SAR_01", "NUS_01"], ["sum", "SAZ_01", "SAZ_01"], ["share", "SAZ_share_01", "SAZ_01", "NUS_01"], ["sum", "SCA_01", "SCA_01"], ["share", "SCA_share_01", "SCA_01", "NUS_01"], ["sum", "SCO_01", "SCO_01"], ["share", "SCO_share_01", "SCO_01", "NUS_01"], ["sum", "SFL_01", "SFL_01"], ["share", "SFL_share_01", "SFL_01", "NUS_01"], ["sum", "SIL_01", "SIL_01"], ["share", "SIL_share_01", "SIL_01", "NUS_01"], ["sum", "SIN_01", "SIN_01"], ["share", "SIN_share_01", "SIN_01", "NUS_01"], ["sum", "SKS_01", "SKS_01"], ["share", "SKS_share_01", "SKS_01", "NUS_01"], ["sum", "SKY_01", "SKY_01"], ["share", "SKY_share_01", "SKY_01", "NUS_01"], ["sum", "SLA_01", "SLA_01"], ["share", "SLA_share_01", "SLA_01", "NUS_01"], ["sum", "SMI_01", "SMI_01"], ["share", "SMI_share_01", "SMI_01", "NUS_01"], ["sum", "SMO_01", "SMO_01"], ["share", "SMO_share_01", "SMO_01", "NUS_01"], ["sum", "SMS_01", "SMS_01"], ["share", "SMS_share_01", "SMS_01", "NUS_01"], ["sum", "SMT_01", "SMT_01"], ["share", "SMT_share_01", "SMT_01", "NUS_01"], ["sum", "SND_01", "SND_01"], ["share", "SND_share_01", "SND_01", "NUS_01"], ["sum", "SNE_01", "SNE_01"], ["share", "SNE_share_01", "SNE_01", "NUS_01"], ["sum", "SNM_01", "SNM_01"], ["share", "SNM_share_01", "SNM_01", "NUS_01"], ["sum", "SNV_01", "SNV_01"], ["share", "SNV_share_01", "SNV_01", "NUS_01"], ["sum", "SNY_01", "SNY_01"], ["share", "SNY_share_01", "SNY_01", "NUS_01"], ["sum", "SOH_01", "SOH_01"], ["share", "SOH_share_01", "SOH_01", "NUS_01"], ["sum", "SOK_01", "SOK_01"], ["share", "SOK_share_01", "SOK_01", "NUS_01"], ["sum", "SPA_01", "SPA_01"], ["share", "SPA_share_01", "SPA_01", "NUS_01"], ["sum", "SSD_01", "SSD_01"], ["share", "SSD_share_01", "SSD_01", "NUS_01"], ["sum", "STN_01", "STN_01"], ["share", "STN_share_01", "STN_01", "NUS_01"], ["sum", "STX_01", "STX_01"], ["share", "STX_share_01", "STX_01", "NUS_01"], ["sum", "SUT_01", "SUT_01"], ["share", "SUT_share_01", "SUT_01", "NUS_01"], ["sum", "SVA_01", "SVA_01"], ["share", "SVA_share_01", "SVA_01", "NUS_01"], ["sum", "SWV_01", "SWV_01"], ["share", "SWV_share_01", "SWV_01", "NUS_01"], ["sum", "SWY_01", "SWY_01"], ["share", "SWY_share_01", "SWY_01", "NUS_01"], ["sum", "R3FM_26", "R3FM_26"], ["share", "R3FM_share_26", "R3FM_26", "NUS_26"], ["sum", "R5F_26", "R5F_26"], ["share", "R5F_share_26", "R5F_26", "NUS_26"], ["sum", "SAK_26", "SAK_26"], ["share", "SAK_share_26", "SAK_26", "NUS_26"], ["sum", "SAL_26", "SAL_26"], ["share", "SAL_share_26", "SAL_26", "NUS_26"], ["sum", "SAR_26", "SAR_26"], ["share", "SAR_share_26", "SAR_26", "NUS_26"], ["sum", "SAZ_26", "SAZ_26"], ["share", "SAZ_share_26", "SAZ_26", "NUS_26"], ["sum", "SCA_26", "SCA_26"], ["share", "SCA_share_26", "SCA_26", "NUS_26"], ["sum", "SCO_26", "SCO_26"], ["share", "SCO_share_26", "SCO_26", "NUS_26"], ["sum", "SFL_26", "SFL_26"], ["share", "SFL_share_26", "SFL_26", "NUS_26"], ["sum", "SID_26", "SID_26"], ["share", "SID_share_26", "SID_26", "NUS_26"], ["sum", "SIL_26", "SIL_26"], ["share", "SIL_share_26", "SIL_26", "NUS_26"], ["sum", "SIN_26", "SIN_26"], ["share", "SIN_share_26", "SIN_26", "NUS_26"], ["sum", "SKS_26", "SKS_26"], ["share", "SKS_share_26", "SKS_26", "NUS_26"], ["sum", "SKY_26", "SKY_26"], ["share", "SKY_share_26", "SKY_26", "NUS_26"], ["sum", "SLA_26", "SLA_26"], ["share", "SLA_share_26", "SLA_26", "NUS_26"], ["sum", "SMI_26", "SMI_26"], ["share", "SMI_share_26", "SMI_26", "NUS_26"], ["sum", "SMO_26", "SMO_26"], ["share", "SMO_share_26", "SMO_26", "NUS_26"], ["sum", "SMS_26", "SMS_26"], ["share", "SMS_share_26", "SMS_26", "NUS_26"], ["sum", "SMT_26", "SMT_26"], ["share", "SMT_share_26", "SMT_26", "NUS_26"], ["sum", "SND_26", "SND_26"], ["share", "SND_share_26", "SND_26", "NUS_26"], ["sum", "SNE_26", "SNE_26"], ["share", "SNE_share_26", "SNE_26", "NUS_26"], ["sum", "SNM_26", "SNM_26"], ["share", "SNM_share_26", "SNM_26", "NUS_26"], ["sum", "SNV_26", "SNV_26"], ["share", "SNV_share_26", "SNV_26", "NUS_26"], ["sum", "SNY_26", "SNY_26"], ["share", "SNY_share_26", "SNY_26", "NUS_26"], ["sum", "SOH_26", "SOH_26"], ["share", "SOH_share_26", "SOH_26", "NUS_26"], ["sum", "SOK_26", "SOK_26"], ["share", "SOK_share_26", "SOK_26", "NUS_26"], ["sum", "SPA_26", "SPA_26"], ["share", "SPA_share_26", "SPA_26", "NUS_26"], ["sum", "SSD_26", "SSD_26"], ["share", "SSD_share_26", "SSD_26", "NUS_26"], ["sum", "STN_26", "STN_26"], ["share", "STN_share_26", "STN_26", "NUS_26"], ["sum", "STX_26", "STX_26"], ["share", "STX_share_26", "STX_26", "NUS_26"], ["sum", "SUT_26", "SUT_26"], ["share", "SUT_share_26", "SUT_26", "NUS_26"], ["sum", "SVA_26", "SVA_26"], ["share", "SVA_share_26", "SVA_26", "NUS_26"], ["sum", "SWV_26", "SWV_26"], ["share", "SWV_share_26", "SWV_26", "NUS_26"], ["sum", "SWY_26", "SWY_26"], ["share", "SWY_share_26", "SWY_26", "NUS_26"]]
EXPECTED = {"NUS_01": 1231673.0, "NUS_26": 2917106.0, "R3FM_01": 320178.0, "R3FM_share_01": 25.995373772096976, "R5F_01": 17925.0, "R5F_share_01": 1.4553375774251769, "SAK_01": 205058.0, "SAK_share_01": 16.64873712422047, "SAL_01": 5486.0, "SAL_share_01": 0.4454104295539481, "SAR_01": 4481.0, "SAR_share_01": 0.3638140967610721, "SAZ_01": 32.0, "SAZ_share_01": 0.002598092188429884, "SCA_01": 152100.0, "SCA_share_01": 12.349056933130791, "SCO_01": 9770.0, "SCO_share_01": 0.7932300212799988, "SFL_01": 2667.0, "SFL_share_01": 0.2165347458294531, "SIL_01": 5919.0, "SIL_share_01": 0.48056586447864, "SIN_01": 1158.0, "SIN_share_01": 0.0940184610688064, "SKS_01": 19950.0, "SKS_share_01": 1.6197480987242556, "SKY_01": 1761.0, "SKY_share_01": 0.14297626074453204, "SLA_01": 61870.0, "SLA_share_01": 5.023248865567402, "SMI_01": 3756.0, "SMI_share_01": 0.3049510706169576, "SMO_01": 54.0, "SMO_share_01": 0.004384280567975429, "SMS_01": 11597.0, "SMS_share_01": 0.9415648471631675, "SMT_01": 9097.0, "SMT_share_01": 0.7385888949420829, "SND_01": 18600.0, "SND_share_01": 1.5101410845248697, "SNE_01": 1709.0, "SNE_share_01": 0.1387543609383335, "SNM_01": 39676.0, "SNM_share_01": 3.221309552129502, "SNV_01": 335.0, "SNV_share_01": 0.027198777597625342, "SNY_01": 98.0, "SNY_share_01": 0.007956657327066519, "SOH_01": 3613.0, "SOH_share_01": 0.29334084614991157, "SOK_01": 40560.0, "SOK_share_01": 3.293081848834877, "SPA_01": 952.0, "SPA_share_01": 0.07729324260578904, "SSD_01": 726.0, "SSD_share_01": 0.058944216525002986, "STN_01": 223.0, "STN_share_01": 0.01810545493812075, "STX_01": 248914.0, "STX_share_01": 20.209422468463625, "SUT_01": 8979.0, "SUT_share_01": 0.7290084299972476, "SVA_01": 7.0, "SVA_share_01": 0.000568332666219037, "SWV_01": 715.0, "SWV_share_01": 0.05805112233523021, "SWY_01": 33711.0, "SWY_share_01": 2.737008930129994, "R3FM_26": 430116.0, "R3FM_share_26": 14.744613325672773, "R5F_26": 6195.0, "R5F_share_26": 0.2123680113098393, "SAK_26": 88849.0, "SAK_share_26": 3.045792645176418, "SAL_26": 1776.0, "SAL_share_26": 0.060882257963886126, "SAR_26": 2091.0, "SAR_share_26": 0.07168063142031864, "SAZ_26": 2.0, "SAZ_share_26": 6.856110131068258e-05, "SCA_26": 51992.0, "SCA_share_26": 1.782314389672504, "SCO_26": 95661.0, "SCO_share_26": 3.279311756240603, "SFL_26": 494.0, "SFL_share_26": 0.016934592023738596, "SID_26": 7.0, "SID_share_26": 0.00023996385458738902, "SIL_26": 3682.0, "SIL_share_26": 0.12622098751296662, "SIN_26": 753.0, "SIN_share_26": 0.02581325464347199, "SKS_26": 14428.0, "SKS_share_26": 0.4945997848552641, "SKY_26": 960.0, "SKY_share_26": 0.032909328629127634, "SLA_26": 14011.0, "SLA_share_26": 0.48030479523198677, "SMI_26": 2052.0, "SMI_share_26": 0.07034368994476031, "SMO_26": 27.0, "SMO_share_26": 0.0009255748676942148, "SMS_26": 5201.0, "SMS_share_26": 0.17829314395843004, "SMT_26": 16109.0, "SMT_share_26": 0.5522253905068928, "SND_26": 240730.0, "SND_share_26": 8.252356959260307, "SNE_26": 800.0, "SNE_share_26": 0.02742444052427303, "SNM_26": 492840.0, "SNM_share_26": 16.8948265849784, "SNV_26": 72.0, "SNV_share_26": 0.0024681996471845723, "SNY_26": 90.0, "SNY_share_26": 0.003085249558980716, "SOH_26": 30170.0, "SOH_share_26": 1.0342442132716467, "SOK_26": 82453.0, "SOK_share_26": 2.826534243184855, "SPA_26": 3332.0, "SPA_share_26": 0.11422279478359716, "SSD_26": 479.0, "SSD_share_26": 0.01642038376390848, "STN_26": 97.0, "STN_share_26": 0.003325213413568105, "STX_26": 1220902.0, "STX_share_26": 41.853192856207485, "SUT_26": 40479.0, "SUT_share_26": 1.38764240997756, "SVA_26": 2.0, "SVA_share_26": 6.856110131068258e-05, "SWV_26": 8414.0, "SWV_share_26": 0.2884365532140416, "SWY_26": 61848.0, "SWY_share_26": 2.120183496931548}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q211.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
