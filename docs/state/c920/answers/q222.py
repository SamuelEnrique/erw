"""Reprint the figures of question q222 of chain 920 from q222.csv alone.

In which state did homes' natural gas get dearer fastest this year, and did it get cheaper anywhere?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q222.py [q222.csv]
"""
import csv, os, sys

SPEC = [["mean", "US_plain_2026", "US_p2026"], ["mean", "US_plain_2025", "US_p2025"], ["pct", "US_plain_pct", "US_plain_2026", "US_plain_2025"], ["mean", "AK_plain_2026", "AK_p2026"], ["mean", "AK_plain_2025", "AK_p2025"], ["pct", "AK_plain_pct", "AK_plain_2026", "AK_plain_2025"], ["mean", "AL_plain_2026", "AL_p2026"], ["mean", "AL_plain_2025", "AL_p2025"], ["pct", "AL_plain_pct", "AL_plain_2026", "AL_plain_2025"], ["mean", "AR_plain_2026", "AR_p2026"], ["mean", "AR_plain_2025", "AR_p2025"], ["pct", "AR_plain_pct", "AR_plain_2026", "AR_plain_2025"], ["mean", "AZ_plain_2026", "AZ_p2026"], ["mean", "AZ_plain_2025", "AZ_p2025"], ["pct", "AZ_plain_pct", "AZ_plain_2026", "AZ_plain_2025"], ["mean", "CO_plain_2026", "CO_p2026"], ["mean", "CO_plain_2025", "CO_p2025"], ["pct", "CO_plain_pct", "CO_plain_2026", "CO_plain_2025"], ["mean", "DC_plain_2026", "DC_p2026"], ["mean", "DC_plain_2025", "DC_p2025"], ["pct", "DC_plain_pct", "DC_plain_2026", "DC_plain_2025"], ["mean", "DE_plain_2026", "DE_p2026"], ["mean", "DE_plain_2025", "DE_p2025"], ["pct", "DE_plain_pct", "DE_plain_2026", "DE_plain_2025"], ["mean", "GA_plain_2026", "GA_p2026"], ["mean", "GA_plain_2025", "GA_p2025"], ["pct", "GA_plain_pct", "GA_plain_2026", "GA_plain_2025"], ["mean", "IA_plain_2026", "IA_p2026"], ["mean", "IA_plain_2025", "IA_p2025"], ["pct", "IA_plain_pct", "IA_plain_2026", "IA_plain_2025"], ["mean", "ID_plain_2026", "ID_p2026"], ["mean", "ID_plain_2025", "ID_p2025"], ["pct", "ID_plain_pct", "ID_plain_2026", "ID_plain_2025"], ["mean", "IL_plain_2026", "IL_p2026"], ["mean", "IL_plain_2025", "IL_p2025"], ["pct", "IL_plain_pct", "IL_plain_2026", "IL_plain_2025"], ["mean", "IN_plain_2026", "IN_p2026"], ["mean", "IN_plain_2025", "IN_p2025"], ["pct", "IN_plain_pct", "IN_plain_2026", "IN_plain_2025"], ["mean", "KY_plain_2026", "KY_p2026"], ["mean", "KY_plain_2025", "KY_p2025"], ["pct", "KY_plain_pct", "KY_plain_2026", "KY_plain_2025"], ["mean", "MA_plain_2026", "MA_p2026"], ["mean", "MA_plain_2025", "MA_p2025"], ["pct", "MA_plain_pct", "MA_plain_2026", "MA_plain_2025"], ["mean", "MI_plain_2026", "MI_p2026"], ["mean", "MI_plain_2025", "MI_p2025"], ["pct", "MI_plain_pct", "MI_plain_2026", "MI_plain_2025"], ["mean", "MN_plain_2026", "MN_p2026"], ["mean", "MN_plain_2025", "MN_p2025"], ["pct", "MN_plain_pct", "MN_plain_2026", "MN_plain_2025"], ["mean", "MO_plain_2026", "MO_p2026"], ["mean", "MO_plain_2025", "MO_p2025"], ["pct", "MO_plain_pct", "MO_plain_2026", "MO_plain_2025"], ["mean", "MS_plain_2026", "MS_p2026"], ["mean", "MS_plain_2025", "MS_p2025"], ["pct", "MS_plain_pct", "MS_plain_2026", "MS_plain_2025"], ["mean", "MT_plain_2026", "MT_p2026"], ["mean", "MT_plain_2025", "MT_p2025"], ["pct", "MT_plain_pct", "MT_plain_2026", "MT_plain_2025"], ["mean", "ND_plain_2026", "ND_p2026"], ["mean", "ND_plain_2025", "ND_p2025"], ["pct", "ND_plain_pct", "ND_plain_2026", "ND_plain_2025"], ["mean", "NE_plain_2026", "NE_p2026"], ["mean", "NE_plain_2025", "NE_p2025"], ["pct", "NE_plain_pct", "NE_plain_2026", "NE_plain_2025"], ["mean", "NJ_plain_2026", "NJ_p2026"], ["mean", "NJ_plain_2025", "NJ_p2025"], ["pct", "NJ_plain_pct", "NJ_plain_2026", "NJ_plain_2025"], ["mean", "NV_plain_2026", "NV_p2026"], ["mean", "NV_plain_2025", "NV_p2025"], ["pct", "NV_plain_pct", "NV_plain_2026", "NV_plain_2025"], ["mean", "NY_plain_2026", "NY_p2026"], ["mean", "NY_plain_2025", "NY_p2025"], ["pct", "NY_plain_pct", "NY_plain_2026", "NY_plain_2025"], ["mean", "OR_plain_2026", "OR_p2026"], ["mean", "OR_plain_2025", "OR_p2025"], ["pct", "OR_plain_pct", "OR_plain_2026", "OR_plain_2025"], ["mean", "PA_plain_2026", "PA_p2026"], ["mean", "PA_plain_2025", "PA_p2025"], ["pct", "PA_plain_pct", "PA_plain_2026", "PA_plain_2025"], ["mean", "RI_plain_2026", "RI_p2026"], ["mean", "RI_plain_2025", "RI_p2025"], ["pct", "RI_plain_pct", "RI_plain_2026", "RI_plain_2025"], ["mean", "SD_plain_2026", "SD_p2026"], ["mean", "SD_plain_2025", "SD_p2025"], ["pct", "SD_plain_pct", "SD_plain_2026", "SD_plain_2025"], ["mean", "TN_plain_2026", "TN_p2026"], ["mean", "TN_plain_2025", "TN_p2025"], ["pct", "TN_plain_pct", "TN_plain_2026", "TN_plain_2025"], ["mean", "TX_plain_2026", "TX_p2026"], ["mean", "TX_plain_2025", "TX_p2025"], ["pct", "TX_plain_pct", "TX_plain_2026", "TX_plain_2025"], ["mean", "UT_plain_2026", "UT_p2026"], ["mean", "UT_plain_2025", "UT_p2025"], ["pct", "UT_plain_pct", "UT_plain_2026", "UT_plain_2025"], ["mean", "VA_plain_2026", "VA_p2026"], ["mean", "VA_plain_2025", "VA_p2025"], ["pct", "VA_plain_pct", "VA_plain_2026", "VA_plain_2025"], ["mean", "VT_plain_2026", "VT_p2026"], ["mean", "VT_plain_2025", "VT_p2025"], ["pct", "VT_plain_pct", "VT_plain_2026", "VT_plain_2025"], ["mean", "WY_plain_2026", "WY_p2026"], ["mean", "WY_plain_2025", "WY_p2025"], ["pct", "WY_plain_pct", "WY_plain_2026", "WY_plain_2025"]]
EXPECTED = {"US_plain_2026": 19.054285714285715, "US_plain_2025": 17.73, "US_plain_pct": 7.469180565627265, "AK_plain_2026": 14.552857142857144, "AK_plain_2025": 13.29857142857143, "AK_plain_pct": 9.431732731764964, "AL_plain_2026": 20.365714285714287, "AL_plain_2025": 19.482857142857142, "AL_plain_pct": 4.531456225252972, "AR_plain_2026": 25.39428571428571, "AR_plain_2025": 23.045714285714286, "AR_plain_pct": 10.190924869823936, "AZ_plain_2026": 21.29, "AZ_plain_2025": 19.47, "AZ_plain_pct": 9.347714432460208, "CO_plain_2026": 12.680000000000001, "CO_plain_2025": 12.602857142857143, "CO_plain_pct": 0.612106098390397, "DC_plain_2026": 21.59714285714286, "DC_plain_2025": 19.238571428571426, "DC_plain_pct": 12.259597534714505, "DE_plain_2026": 22.08857142857143, "DE_plain_2025": 19.057142857142857, "DE_plain_pct": 15.907046476761622, "GA_plain_2026": 26.97714285714286, "GA_plain_2025": 24.575714285714287, "GA_plain_pct": 9.771551473580198, "IA_plain_2026": 15.75, "IA_plain_2025": 14.98, "IA_plain_pct": 5.1401869158878455, "ID_plain_2026": 9.430000000000001, "ID_plain_2025": 9.301428571428572, "ID_plain_pct": 1.3822761480571488, "IL_plain_2026": 14.797142857142857, "IL_plain_2025": 14.51142857142857, "IL_plain_pct": 1.9688915140775753, "IN_plain_2026": 15.782857142857143, "IN_plain_2025": 15.302857142857144, "IN_plain_pct": 3.1366691560866133, "KY_plain_2026": 24.681428571428572, "KY_plain_2025": 20.60571428571429, "KY_plain_pct": 19.779534109816964, "MA_plain_2026": 28.79714285714286, "MA_plain_2025": 25.677142857142858, "MA_plain_pct": 12.150884611104939, "MI_plain_2026": 14.092857142857143, "MI_plain_2025": 12.734285714285715, "MI_plain_pct": 10.66861117343505, "MN_plain_2026": 13.04857142857143, "MN_plain_2025": 12.717142857142857, "MN_plain_pct": 2.606155920017983, "MO_plain_2026": 21.240000000000002, "MO_plain_2025": 18.274285714285714, "MO_plain_pct": 16.228893058161354, "MS_plain_2026": 22.657142857142855, "MS_plain_2025": 20.965714285714284, "MS_plain_pct": 8.067593349686565, "MT_plain_2026": 9.377142857142857, "MT_plain_2025": 9.607142857142858, "MT_plain_pct": -2.3940520446096736, "ND_plain_2026": 13.182857142857143, "ND_plain_2025": 12.155714285714286, "ND_plain_pct": 8.449876601245743, "NE_plain_2026": 14.8, "NE_plain_2025": 13.459999999999999, "NE_plain_pct": 9.955423476968805, "NJ_plain_2026": 15.610000000000001, "NJ_plain_2025": 14.774285714285714, "NJ_plain_pct": 5.656546122606865, "NV_plain_2026": 11.698571428571428, "NV_plain_2025": 14.33, "NV_plain_pct": -18.363074469145644, "NY_plain_2026": 21.87, "NY_plain_2025": 19.90142857142857, "NY_plain_pct": 9.891608642595662, "OR_plain_2026": 18.842857142857145, "OR_plain_2025": 17.984285714285715, "OR_plain_pct": 4.774009055524675, "PA_plain_2026": 19.639999999999997, "PA_plain_2025": 18.201428571428572, "PA_plain_pct": 7.903618240326482, "RI_plain_2026": 17.812857142857144, "RI_plain_2025": 19.037142857142857, "RI_plain_pct": -6.431037070388712, "SD_plain_2026": 12.397142857142857, "SD_plain_2025": 12.077142857142857, "SD_plain_pct": 2.6496333096758917, "TN_plain_2026": 15.98, "TN_plain_2025": 14.484285714285715, "TN_plain_pct": 10.326462175756967, "TX_plain_2026": 26.2, "TX_plain_2025": 22.17142857142857, "TX_plain_pct": 18.170103092783506, "UT_plain_2026": 11.315714285714284, "UT_plain_2025": 10.284285714285716, "UT_plain_pct": 10.029170718155278, "VA_plain_2026": 22.114285714285717, "VA_plain_2025": 20.925714285714285, "VA_plain_pct": 5.679956308028422, "VT_plain_2026": 20.784285714285716, "VT_plain_2025": 19.915714285714284, "VT_plain_pct": 4.361236640126265, "WY_plain_2026": 14.788571428571428, "WY_plain_2025": 13.587142857142856, "WY_plain_pct": 8.842393018610029}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q222.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
