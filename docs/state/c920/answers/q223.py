"""Reprint the figures of question q223 of chain 920 from q223.csv alone.

Is it cheaper to heat a home with gas or with electricity, counted for the same amount of heat?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q223.py [q223.csv]
"""
import csv, os, sys

SPEC = [["mean", "US_hc_mean", "US_hc"], ["mean", "US_gp_plain", "US_gp"], ["mean", "US_ep_plain", "US_ep"], ["mean", "AK_hc_mean", "AK_hc"], ["mean", "AK_gp_plain", "AK_gp"], ["mean", "AK_ep_plain", "AK_ep"], ["mean", "AL_hc_mean", "AL_hc"], ["mean", "AL_gp_plain", "AL_gp"], ["mean", "AL_ep_plain", "AL_ep"], ["mean", "AR_hc_mean", "AR_hc"], ["mean", "AR_gp_plain", "AR_gp"], ["mean", "AR_ep_plain", "AR_ep"], ["mean", "AZ_hc_mean", "AZ_hc"], ["mean", "AZ_gp_plain", "AZ_gp"], ["mean", "AZ_ep_plain", "AZ_ep"], ["mean", "DC_hc_mean", "DC_hc"], ["mean", "DC_gp_plain", "DC_gp"], ["mean", "DC_ep_plain", "DC_ep"], ["mean", "DE_hc_mean", "DE_hc"], ["mean", "DE_gp_plain", "DE_gp"], ["mean", "DE_ep_plain", "DE_ep"], ["mean", "GA_hc_mean", "GA_hc"], ["mean", "GA_gp_plain", "GA_gp"], ["mean", "GA_ep_plain", "GA_ep"], ["mean", "IA_hc_mean", "IA_hc"], ["mean", "IA_gp_plain", "IA_gp"], ["mean", "IA_ep_plain", "IA_ep"], ["mean", "ID_hc_mean", "ID_hc"], ["mean", "ID_gp_plain", "ID_gp"], ["mean", "ID_ep_plain", "ID_ep"], ["mean", "IL_hc_mean", "IL_hc"], ["mean", "IL_gp_plain", "IL_gp"], ["mean", "IL_ep_plain", "IL_ep"], ["mean", "IN_hc_mean", "IN_hc"], ["mean", "IN_gp_plain", "IN_gp"], ["mean", "IN_ep_plain", "IN_ep"], ["mean", "KY_hc_mean", "KY_hc"], ["mean", "KY_gp_plain", "KY_gp"], ["mean", "KY_ep_plain", "KY_ep"], ["mean", "MA_hc_mean", "MA_hc"], ["mean", "MA_gp_plain", "MA_gp"], ["mean", "MA_ep_plain", "MA_ep"], ["mean", "MI_hc_mean", "MI_hc"], ["mean", "MI_gp_plain", "MI_gp"], ["mean", "MI_ep_plain", "MI_ep"], ["mean", "MN_hc_mean", "MN_hc"], ["mean", "MN_gp_plain", "MN_gp"], ["mean", "MN_ep_plain", "MN_ep"], ["mean", "MO_hc_mean", "MO_hc"], ["mean", "MO_gp_plain", "MO_gp"], ["mean", "MO_ep_plain", "MO_ep"], ["mean", "MS_hc_mean", "MS_hc"], ["mean", "MS_gp_plain", "MS_gp"], ["mean", "MS_ep_plain", "MS_ep"], ["mean", "MT_hc_mean", "MT_hc"], ["mean", "MT_gp_plain", "MT_gp"], ["mean", "MT_ep_plain", "MT_ep"], ["mean", "ND_hc_mean", "ND_hc"], ["mean", "ND_gp_plain", "ND_gp"], ["mean", "ND_ep_plain", "ND_ep"], ["mean", "NE_hc_mean", "NE_hc"], ["mean", "NE_gp_plain", "NE_gp"], ["mean", "NE_ep_plain", "NE_ep"], ["mean", "NJ_hc_mean", "NJ_hc"], ["mean", "NJ_gp_plain", "NJ_gp"], ["mean", "NJ_ep_plain", "NJ_ep"], ["mean", "NV_hc_mean", "NV_hc"], ["mean", "NV_gp_plain", "NV_gp"], ["mean", "NV_ep_plain", "NV_ep"], ["mean", "NY_hc_mean", "NY_hc"], ["mean", "NY_gp_plain", "NY_gp"], ["mean", "NY_ep_plain", "NY_ep"], ["mean", "OR_hc_mean", "OR_hc"], ["mean", "OR_gp_plain", "OR_gp"], ["mean", "OR_ep_plain", "OR_ep"], ["mean", "PA_hc_mean", "PA_hc"], ["mean", "PA_gp_plain", "PA_gp"], ["mean", "PA_ep_plain", "PA_ep"], ["mean", "RI_hc_mean", "RI_hc"], ["mean", "RI_gp_plain", "RI_gp"], ["mean", "RI_ep_plain", "RI_ep"], ["mean", "SD_hc_mean", "SD_hc"], ["mean", "SD_gp_plain", "SD_gp"], ["mean", "SD_ep_plain", "SD_ep"], ["mean", "TN_hc_mean", "TN_hc"], ["mean", "TN_gp_plain", "TN_gp"], ["mean", "TN_ep_plain", "TN_ep"], ["mean", "TX_hc_mean", "TX_hc"], ["mean", "TX_gp_plain", "TX_gp"], ["mean", "TX_ep_plain", "TX_ep"], ["mean", "UT_hc_mean", "UT_hc"], ["mean", "UT_gp_plain", "UT_gp"], ["mean", "UT_ep_plain", "UT_ep"], ["mean", "VA_hc_mean", "VA_hc"], ["mean", "VA_gp_plain", "VA_gp"], ["mean", "VA_ep_plain", "VA_ep"], ["mean", "VT_hc_mean", "VT_hc"], ["mean", "VT_gp_plain", "VT_gp"], ["mean", "VT_ep_plain", "VT_ep"], ["mean", "WY_hc_mean", "WY_hc"], ["mean", "WY_gp_plain", "WY_gp"], ["mean", "WY_ep_plain", "WY_ep"]]
EXPECTED = {"US_hc_mean": 1035.142857142857, "US_gp_plain": 19.054285714285715, "US_ep_plain": 182.37142857142857, "AK_hc_mean": 992.0, "AK_gp_plain": 14.552857142857144, "AK_ep_plain": 272.9142857142857, "AL_hc_mean": 1032.0, "AL_gp_plain": 20.365714285714287, "AL_ep_plain": 166.24285714285716, "AR_hc_mean": 1023.8571428571429, "AR_gp_plain": 25.39428571428571, "AR_ep_plain": 136.68571428571428, "AZ_hc_mean": 1018.8571428571429, "AZ_gp_plain": 21.29, "AZ_ep_plain": 155.02857142857144, "DC_hc_mean": 1030.2857142857142, "DC_gp_plain": 21.59714285714286, "DC_ep_plain": 247.27142857142857, "DE_hc_mean": 1032.4285714285713, "DE_gp_plain": 22.08857142857143, "DE_ep_plain": 180.5142857142857, "GA_hc_mean": 1030.7142857142858, "GA_gp_plain": 26.97714285714286, "GA_ep_plain": 153.47142857142856, "IA_hc_mean": 1058.142857142857, "IA_gp_plain": 15.75, "IA_ep_plain": 141.24285714285716, "ID_hc_mean": 1036.7142857142858, "ID_gp_plain": 9.430000000000001, "ID_ep_plain": 129.77142857142857, "IL_hc_mean": 1050.4285714285713, "IL_gp_plain": 14.797142857142857, "IL_ep_plain": 194.95714285714286, "IN_hc_mean": 1057.2857142857142, "IN_gp_plain": 15.782857142857143, "IN_ep_plain": 171.9857142857143, "KY_hc_mean": 1050.4285714285713, "KY_gp_plain": 24.681428571428572, "KY_ep_plain": 143.78571428571428, "MA_hc_mean": 1030.5714285714287, "MA_gp_plain": 28.79714285714286, "MA_ep_plain": 300.2857142857143, "MI_hc_mean": 1060.142857142857, "MI_gp_plain": 14.092857142857143, "MI_ep_plain": 214.4857142857143, "MN_hc_mean": 1046.857142857143, "MN_gp_plain": 13.04857142857143, "MN_ep_plain": 163.32857142857142, "MO_hc_mean": 1024.4285714285713, "MO_gp_plain": 21.240000000000002, "MO_ep_plain": 139.15714285714287, "MS_hc_mean": 1020.2857142857143, "MS_gp_plain": 22.657142857142855, "MS_ep_plain": 153.71428571428572, "MT_hc_mean": 1058.857142857143, "MT_gp_plain": 9.377142857142857, "MT_ep_plain": 140.4857142857143, "ND_hc_mean": 1053.142857142857, "ND_gp_plain": 13.182857142857143, "ND_ep_plain": 125.7, "NE_hc_mean": 1058.7142857142858, "NE_gp_plain": 14.8, "NE_ep_plain": 128.5857142857143, "NJ_hc_mean": 1037.0, "NJ_gp_plain": 15.610000000000001, "NJ_ep_plain": 238.1, "NV_hc_mean": 1038.2857142857142, "NV_gp_plain": 11.698571428571428, "NV_ep_plain": 137.55714285714285, "NY_hc_mean": 1031.4285714285713, "NY_gp_plain": 21.87, "NY_ep_plain": 293.7142857142857, "OR_hc_mean": 1076.4285714285713, "OR_gp_plain": 18.842857142857145, "OR_ep_plain": 155.0, "PA_hc_mean": 1036.2857142857142, "PA_gp_plain": 19.639999999999997, "PA_ep_plain": 211.24285714285716, "RI_hc_mean": 1030.2857142857142, "RI_gp_plain": 17.812857142857144, "RI_ep_plain": 292.54285714285714, "SD_hc_mean": 1072.857142857143, "SD_gp_plain": 12.397142857142857, "SD_ep_plain": 145.8, "TN_hc_mean": 1024.2857142857142, "TN_gp_plain": 15.98, "TN_ep_plain": 140.27142857142857, "TX_hc_mean": 1013.8571428571429, "TX_gp_plain": 26.2, "TX_ep_plain": 161.05714285714288, "UT_hc_mean": 1047.5714285714287, "UT_gp_plain": 11.315714285714284, "UT_ep_plain": 131.6, "VA_hc_mean": 1047.5714285714287, "VA_gp_plain": 22.114285714285717, "VA_ep_plain": 169.4857142857143, "VT_hc_mean": 1048.4285714285713, "VT_gp_plain": 20.784285714285716, "VT_ep_plain": 240.45714285714286, "WY_hc_mean": 1053.0, "WY_gp_plain": 14.788571428571428, "WY_ep_plain": 140.77142857142857}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q223.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
