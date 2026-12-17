"""Reprint the figures of question q392 of chain 920 from q392.csv alone.

How many people work in data centres and hosting in each state, and where are the most?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q392.py [q392.csv]
"""
import csv, os, sys

SPEC = [["sum", "jobs_states_2023", "all2023"], ["sum", "jobs_states_2012", "all2012"], ["argmax", "top_state", "all2023"], ["val", "jobs_AK_newest", "s_AK"], ["val", "jobs_AL_newest", "s_AL"], ["val", "jobs_AR_newest", "s_AR"], ["val", "jobs_AZ_newest", "s_AZ"], ["val", "jobs_CA_newest", "s_CA"], ["val", "jobs_CO_newest", "s_CO"], ["val", "jobs_CT_newest", "s_CT"], ["val", "jobs_DC_newest", "s_DC"], ["val", "jobs_DE_newest", "s_DE"], ["val", "jobs_FL_newest", "s_FL"], ["val", "jobs_GA_newest", "s_GA"], ["val", "jobs_HI_newest", "s_HI"], ["val", "jobs_IA_newest", "s_IA"], ["val", "jobs_ID_newest", "s_ID"], ["val", "jobs_IL_newest", "s_IL"], ["val", "jobs_IN_newest", "s_IN"], ["val", "jobs_KS_newest", "s_KS"], ["val", "jobs_KY_newest", "s_KY"], ["val", "jobs_LA_newest", "s_LA"], ["val", "jobs_MA_newest", "s_MA"], ["val", "jobs_MD_newest", "s_MD"], ["val", "jobs_ME_newest", "s_ME"], ["val", "jobs_MI_newest", "s_MI"], ["val", "jobs_MN_newest", "s_MN"], ["val", "jobs_MO_newest", "s_MO"], ["val", "jobs_MS_newest", "s_MS"], ["val", "jobs_MT_newest", "s_MT"], ["val", "jobs_NC_newest", "s_NC"], ["val", "jobs_ND_newest", "s_ND"], ["val", "jobs_NE_newest", "s_NE"], ["val", "jobs_NH_newest", "s_NH"], ["val", "jobs_NJ_newest", "s_NJ"], ["val", "jobs_NM_newest", "s_NM"], ["val", "jobs_NV_newest", "s_NV"], ["val", "jobs_NY_newest", "s_NY"], ["val", "jobs_OH_newest", "s_OH"], ["val", "jobs_OK_newest", "s_OK"], ["val", "jobs_OR_newest", "s_OR"], ["val", "jobs_PA_newest", "s_PA"], ["val", "jobs_RI_newest", "s_RI"], ["val", "jobs_SC_newest", "s_SC"], ["val", "jobs_SD_newest", "s_SD"], ["val", "jobs_TN_newest", "s_TN"], ["val", "jobs_TX_newest", "s_TX"], ["val", "jobs_UT_newest", "s_UT"], ["val", "jobs_VA_newest", "s_VA"], ["val", "jobs_VT_newest", "s_VT"], ["val", "jobs_WA_newest", "s_WA"], ["val", "jobs_WI_newest", "s_WI"], ["val", "jobs_WV_newest", "s_WV"], ["val", "jobs_WY_newest", "s_WY"]]
EXPECTED = {"jobs_states_2023": 629527.0, "jobs_states_2012": 433438.0, "top_state": "CA", "jobs_AK_newest": 1074.0, "jobs_AL_newest": 3588.0, "jobs_AR_newest": 6131.0, "jobs_AZ_newest": 14607.0, "jobs_CA_newest": 123859.0, "jobs_CO_newest": 17689.0, "jobs_CT_newest": 4962.0, "jobs_DC_newest": 3494.0, "jobs_DE_newest": 1743.0, "jobs_FL_newest": 30385.0, "jobs_GA_newest": 26230.0, "jobs_HI_newest": 528.0, "jobs_IA_newest": 3900.0, "jobs_ID_newest": 2002.0, "jobs_IL_newest": 21934.0, "jobs_IN_newest": 4977.0, "jobs_KS_newest": 3679.0, "jobs_KY_newest": 6971.0, "jobs_LA_newest": 2884.0, "jobs_MA_newest": 27905.0, "jobs_MD_newest": 13631.0, "jobs_ME_newest": 1840.0, "jobs_MI_newest": 10198.0, "jobs_MN_newest": 15633.0, "jobs_MO_newest": 7389.0, "jobs_MS_newest": 1621.0, "jobs_MT_newest": 701.0, "jobs_NC_newest": 17241.0, "jobs_ND_newest": 234.0, "jobs_NE_newest": 6313.0, "jobs_NH_newest": 3418.0, "jobs_NJ_newest": 18632.0, "jobs_NM_newest": 943.0, "jobs_NV_newest": 3419.0, "jobs_NY_newest": 39730.0, "jobs_OH_newest": 14692.0, "jobs_OK_newest": 3296.0, "jobs_OR_newest": 6706.0, "jobs_PA_newest": 19443.0, "jobs_RI_newest": 488.0, "jobs_SC_newest": 3727.0, "jobs_SD_newest": 425.0, "jobs_TN_newest": 8802.0, "jobs_TX_newest": 56290.0, "jobs_UT_newest": 9239.0, "jobs_VA_newest": 33404.0, "jobs_VT_newest": 2294.0, "jobs_WA_newest": 14485.0, "jobs_WI_newest": 5998.0, "jobs_WV_newest": 461.0, "jobs_WY_newest": 292.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q392.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
