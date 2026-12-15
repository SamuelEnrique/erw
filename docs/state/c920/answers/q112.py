"""Reprint the figures of question q112 of chain 920 from q112.csv alone.

How many homes have solar panels on the roof that feed the grid, state by state?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q112.py [q112.csv]
"""
import csv, os, sys

SPEC = [["sum", "us_now", "us24"], ["sum", "us_19", "us19"], ["pct", "us_pct", "us_now", "us_19"], ["max", "top_now", "us24"], ["argmax", "top_state", "us24"], ["sum", "pv19", "pv19"], ["share", "pv_share19_pct", "pv19", "us_19"], ["sum", "AK_now", "AK24"], ["share", "AK_share_pct", "AK_now", "us_now"], ["sum", "AL_now", "AL24"], ["share", "AL_share_pct", "AL_now", "us_now"], ["sum", "AR_now", "AR24"], ["share", "AR_share_pct", "AR_now", "us_now"], ["sum", "AZ_now", "AZ24"], ["share", "AZ_share_pct", "AZ_now", "us_now"], ["sum", "CA_now", "CA24"], ["share", "CA_share_pct", "CA_now", "us_now"], ["sum", "CO_now", "CO24"], ["share", "CO_share_pct", "CO_now", "us_now"], ["sum", "CT_now", "CT24"], ["share", "CT_share_pct", "CT_now", "us_now"], ["sum", "DC_now", "DC24"], ["share", "DC_share_pct", "DC_now", "us_now"], ["sum", "DE_now", "DE24"], ["share", "DE_share_pct", "DE_now", "us_now"], ["sum", "FL_now", "FL24"], ["share", "FL_share_pct", "FL_now", "us_now"], ["sum", "GA_now", "GA24"], ["share", "GA_share_pct", "GA_now", "us_now"], ["sum", "HI_now", "HI24"], ["share", "HI_share_pct", "HI_now", "us_now"], ["sum", "IA_now", "IA24"], ["share", "IA_share_pct", "IA_now", "us_now"], ["sum", "ID_now", "ID24"], ["share", "ID_share_pct", "ID_now", "us_now"], ["sum", "IL_now", "IL24"], ["share", "IL_share_pct", "IL_now", "us_now"], ["sum", "IN_now", "IN24"], ["share", "IN_share_pct", "IN_now", "us_now"], ["sum", "KS_now", "KS24"], ["share", "KS_share_pct", "KS_now", "us_now"], ["sum", "KY_now", "KY24"], ["share", "KY_share_pct", "KY_now", "us_now"], ["sum", "LA_now", "LA24"], ["share", "LA_share_pct", "LA_now", "us_now"], ["sum", "MA_now", "MA24"], ["share", "MA_share_pct", "MA_now", "us_now"], ["sum", "MD_now", "MD24"], ["share", "MD_share_pct", "MD_now", "us_now"], ["sum", "ME_now", "ME24"], ["share", "ME_share_pct", "ME_now", "us_now"], ["sum", "MI_now", "MI24"], ["share", "MI_share_pct", "MI_now", "us_now"], ["sum", "MN_now", "MN24"], ["share", "MN_share_pct", "MN_now", "us_now"], ["sum", "MO_now", "MO24"], ["share", "MO_share_pct", "MO_now", "us_now"], ["sum", "MS_now", "MS24"], ["share", "MS_share_pct", "MS_now", "us_now"], ["sum", "MT_now", "MT24"], ["share", "MT_share_pct", "MT_now", "us_now"], ["sum", "NC_now", "NC24"], ["share", "NC_share_pct", "NC_now", "us_now"], ["sum", "ND_now", "ND24"], ["share", "ND_share_pct", "ND_now", "us_now"], ["sum", "NE_now", "NE24"], ["share", "NE_share_pct", "NE_now", "us_now"], ["sum", "NH_now", "NH24"], ["share", "NH_share_pct", "NH_now", "us_now"], ["sum", "NJ_now", "NJ24"], ["share", "NJ_share_pct", "NJ_now", "us_now"], ["sum", "NM_now", "NM24"], ["share", "NM_share_pct", "NM_now", "us_now"], ["sum", "NV_now", "NV24"], ["share", "NV_share_pct", "NV_now", "us_now"], ["sum", "NY_now", "NY24"], ["share", "NY_share_pct", "NY_now", "us_now"], ["sum", "OH_now", "OH24"], ["share", "OH_share_pct", "OH_now", "us_now"], ["sum", "OK_now", "OK24"], ["share", "OK_share_pct", "OK_now", "us_now"], ["sum", "OR_now", "OR24"], ["share", "OR_share_pct", "OR_now", "us_now"], ["sum", "PA_now", "PA24"], ["share", "PA_share_pct", "PA_now", "us_now"], ["sum", "RI_now", "RI24"], ["share", "RI_share_pct", "RI_now", "us_now"], ["sum", "SC_now", "SC24"], ["share", "SC_share_pct", "SC_now", "us_now"], ["sum", "SD_now", "SD24"], ["share", "SD_share_pct", "SD_now", "us_now"], ["sum", "TN_now", "TN24"], ["share", "TN_share_pct", "TN_now", "us_now"], ["sum", "TX_now", "TX24"], ["share", "TX_share_pct", "TX_now", "us_now"], ["sum", "UT_now", "UT24"], ["share", "UT_share_pct", "UT_now", "us_now"], ["sum", "VA_now", "VA24"], ["share", "VA_share_pct", "VA_now", "us_now"], ["sum", "VT_now", "VT24"], ["share", "VT_share_pct", "VT_now", "us_now"], ["sum", "WA_now", "WA24"], ["share", "WA_share_pct", "WA_now", "us_now"], ["sum", "WI_now", "WI24"], ["share", "WI_share_pct", "WI_now", "us_now"], ["sum", "WV_now", "WV24"], ["share", "WV_share_pct", "WV_now", "us_now"], ["sum", "WY_now", "WY24"], ["share", "WY_share_pct", "WY_now", "us_now"]]
EXPECTED = {"us_now": 5176025.0, "us_19": 2311899.0, "us_pct": 123.886294340713, "top_now": 2100679.0, "top_state": "CA", "pv19": 2283702.0, "pv_share19_pct": 98.78035329398041, "AK_now": 2771.0, "AK_share_pct": 0.0535352901116204, "AL_now": 77.0, "AL_share_pct": 0.0014876280543467235, "AR_now": 19659.0, "AR_share_pct": 0.37980883013509403, "AZ_now": 317286.0, "AZ_share_pct": 6.129916296772137, "CA_now": 2100679.0, "CA_share_pct": 40.58479238411716, "CO_now": 182390.0, "CO_share_pct": 3.5237465043155702, "CT_now": 103856.0, "CT_share_pct": 2.0064818079510824, "DC_now": 28371.0, "DC_share_pct": 0.5481233185697519, "DE_now": 14174.0, "DE_share_pct": 0.27383948106896705, "FL_now": 290580.0, "FL_share_pct": 5.6139605198970255, "GA_now": 22579.0, "GA_share_pct": 0.43622277713109964, "HI_now": 98447.0, "HI_share_pct": 1.9019807670944404, "IA_now": 18554.0, "IA_share_pct": 0.35846040156297543, "ID_now": 23062.0, "ID_share_pct": 0.4455542621992745, "IL_now": 136536.0, "IL_share_pct": 2.6378543380296655, "IN_now": 11166.0, "IN_share_pct": 0.21572538772513658, "KS_now": 9665.0, "KS_share_pct": 0.1867263005878063, "KY_now": 10137.0, "KY_share_pct": 0.19584526736250307, "LA_now": 34424.0, "LA_share_pct": 0.6650663395172938, "MA_now": 189826.0, "MA_share_pct": 3.6674088707067685, "MD_now": 117422.0, "MD_share_pct": 2.2685748233441685, "ME_now": 15328.0, "ME_share_pct": 0.2961345820393062, "MI_now": 26544.0, "MI_share_pct": 0.5128259620075251, "MN_now": 23858.0, "MN_share_pct": 0.4609328587091446, "MO_now": 30816.0, "MO_share_pct": 0.5953603392564758, "MS_now": 1790.0, "MS_share_pct": 0.03458252230234592, "MT_now": 9735.0, "MT_share_pct": 0.18807868972812147, "NC_now": 58743.0, "NC_share_pct": 1.134905646707657, "ND_now": 250.0, "ND_share_pct": 0.00482996121541144, "NE_now": 3697.0, "NE_share_pct": 0.07142546645350438, "NH_now": 22585.0, "NH_share_pct": 0.4363386962002695, "NJ_now": 201596.0, "NJ_share_pct": 3.894803444728339, "NM_now": 62069.0, "NM_share_pct": 1.1991634507174906, "NV_now": 134326.0, "NV_share_pct": 2.5951574808854283, "NY_now": 227703.0, "NY_share_pct": 4.399186634531325, "OH_now": 27793.0, "OH_share_pct": 0.5369564482397207, "OK_now": 19894.0, "OK_share_pct": 0.3843489936775808, "OR_now": 52939.0, "OR_share_pct": 1.0227732671306649, "PA_now": 81937.0, "PA_share_pct": 1.5830101284286686, "RI_now": 17335.0, "RI_share_pct": 0.3349095106766293, "SC_now": 40305.0, "SC_share_pct": 0.7786863471486324, "SD_now": 489.0, "SD_share_pct": 0.009447404137344777, "TN_now": 87.0, "TN_share_pct": 0.0016808265029631812, "TX_now": 137209.0, "TX_share_pct": 2.6508565936215533, "UT_now": 81212.0, "UT_share_pct": 1.5690032409039756, "VA_now": 69622.0, "VA_share_pct": 1.3450862389575011, "VT_now": 9466.0, "VT_share_pct": 0.18288165146033877, "WA_now": 61047.0, "WA_share_pct": 1.1794185692688888, "WI_now": 19222.0, "WI_share_pct": 0.3713660579305548, "WV_now": 3648.0, "WV_share_pct": 0.07047879405528373, "WY_now": 3119.0, "WY_share_pct": 0.060258596123473125}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q112.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
