"""Reprint the figures of question q693 of chain 920 from q693.csv alone.

Which American grid cut the CO2 of each unit of its power the most in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q693.py [q693.csv]
"""
import csv, os, sys

SPEC = [["val", "t_eia930:AECI_2025", "t_eia930:AECI_2025"], ["val", "t_eia930:AECI_2026", "t_eia930:AECI_2026"], ["pct", "pct_eia930:AECI", "t_eia930:AECI_2026", "t_eia930:AECI_2025"], ["val", "t_eia930:AZPS_2025", "t_eia930:AZPS_2025"], ["val", "t_eia930:AZPS_2026", "t_eia930:AZPS_2026"], ["pct", "pct_eia930:AZPS", "t_eia930:AZPS_2026", "t_eia930:AZPS_2025"], ["val", "t_eia930:BPAT_2025", "t_eia930:BPAT_2025"], ["val", "t_eia930:BPAT_2026", "t_eia930:BPAT_2026"], ["pct", "pct_eia930:BPAT", "t_eia930:BPAT_2026", "t_eia930:BPAT_2025"], ["val", "t_eia930:CAL_2025", "t_eia930:CAL_2025"], ["val", "t_eia930:CAL_2026", "t_eia930:CAL_2026"], ["pct", "pct_eia930:CAL", "t_eia930:CAL_2026", "t_eia930:CAL_2025"], ["val", "t_eia930:CAR_2025", "t_eia930:CAR_2025"], ["val", "t_eia930:CAR_2026", "t_eia930:CAR_2026"], ["pct", "pct_eia930:CAR", "t_eia930:CAR_2026", "t_eia930:CAR_2025"], ["val", "t_eia930:CENT_2025", "t_eia930:CENT_2025"], ["val", "t_eia930:CENT_2026", "t_eia930:CENT_2026"], ["pct", "pct_eia930:CENT", "t_eia930:CENT_2026", "t_eia930:CENT_2025"], ["val", "t_eia930:CPLE_2025", "t_eia930:CPLE_2025"], ["val", "t_eia930:CPLE_2026", "t_eia930:CPLE_2026"], ["pct", "pct_eia930:CPLE", "t_eia930:CPLE_2026", "t_eia930:CPLE_2025"], ["val", "t_eia930:DUK_2025", "t_eia930:DUK_2025"], ["val", "t_eia930:DUK_2026", "t_eia930:DUK_2026"], ["pct", "pct_eia930:DUK", "t_eia930:DUK_2026", "t_eia930:DUK_2025"], ["val", "t_eia930:FLA_2025", "t_eia930:FLA_2025"], ["val", "t_eia930:FLA_2026", "t_eia930:FLA_2026"], ["pct", "pct_eia930:FLA", "t_eia930:FLA_2026", "t_eia930:FLA_2025"], ["val", "t_eia930:FPC_2025", "t_eia930:FPC_2025"], ["val", "t_eia930:FPC_2026", "t_eia930:FPC_2026"], ["pct", "pct_eia930:FPC", "t_eia930:FPC_2026", "t_eia930:FPC_2025"], ["val", "t_eia930:FPL_2025", "t_eia930:FPL_2025"], ["val", "t_eia930:FPL_2026", "t_eia930:FPL_2026"], ["pct", "pct_eia930:FPL", "t_eia930:FPL_2026", "t_eia930:FPL_2025"], ["val", "t_eia930:LDWP_2025", "t_eia930:LDWP_2025"], ["val", "t_eia930:LDWP_2026", "t_eia930:LDWP_2026"], ["pct", "pct_eia930:LDWP", "t_eia930:LDWP_2026", "t_eia930:LDWP_2025"], ["val", "t_eia930:LGEE_2025", "t_eia930:LGEE_2025"], ["val", "t_eia930:LGEE_2026", "t_eia930:LGEE_2026"], ["pct", "pct_eia930:LGEE", "t_eia930:LGEE_2026", "t_eia930:LGEE_2025"], ["val", "t_eia930:MIDA_2025", "t_eia930:MIDA_2025"], ["val", "t_eia930:MIDA_2026", "t_eia930:MIDA_2026"], ["pct", "pct_eia930:MIDA", "t_eia930:MIDA_2026", "t_eia930:MIDA_2025"], ["val", "t_eia930:MIDW_2025", "t_eia930:MIDW_2025"], ["val", "t_eia930:MIDW_2026", "t_eia930:MIDW_2026"], ["pct", "pct_eia930:MIDW", "t_eia930:MIDW_2026", "t_eia930:MIDW_2025"], ["val", "t_eia930:NE_2025", "t_eia930:NE_2025"], ["val", "t_eia930:NE_2026", "t_eia930:NE_2026"], ["pct", "pct_eia930:NE", "t_eia930:NE_2026", "t_eia930:NE_2025"], ["val", "t_eia930:NEVP_2025", "t_eia930:NEVP_2025"], ["val", "t_eia930:NEVP_2026", "t_eia930:NEVP_2026"], ["pct", "pct_eia930:NEVP", "t_eia930:NEVP_2026", "t_eia930:NEVP_2025"], ["val", "t_eia930:NW_2025", "t_eia930:NW_2025"], ["val", "t_eia930:NW_2026", "t_eia930:NW_2026"], ["pct", "pct_eia930:NW", "t_eia930:NW_2026", "t_eia930:NW_2025"], ["val", "t_eia930:NY_2025", "t_eia930:NY_2025"], ["val", "t_eia930:NY_2026", "t_eia930:NY_2026"], ["pct", "pct_eia930:NY", "t_eia930:NY_2026", "t_eia930:NY_2025"], ["val", "t_eia930:PACE_2025", "t_eia930:PACE_2025"], ["val", "t_eia930:PACE_2026", "t_eia930:PACE_2026"], ["pct", "pct_eia930:PACE", "t_eia930:PACE_2026", "t_eia930:PACE_2025"], ["val", "t_eia930:PSCO_2025", "t_eia930:PSCO_2025"], ["val", "t_eia930:PSCO_2026", "t_eia930:PSCO_2026"], ["pct", "pct_eia930:PSCO", "t_eia930:PSCO_2026", "t_eia930:PSCO_2025"], ["val", "t_eia930:SE_2025", "t_eia930:SE_2025"], ["val", "t_eia930:SE_2026", "t_eia930:SE_2026"], ["pct", "pct_eia930:SE", "t_eia930:SE_2026", "t_eia930:SE_2025"], ["val", "t_eia930:SOCO_2025", "t_eia930:SOCO_2025"], ["val", "t_eia930:SOCO_2026", "t_eia930:SOCO_2026"], ["pct", "pct_eia930:SOCO", "t_eia930:SOCO_2026", "t_eia930:SOCO_2025"], ["val", "t_eia930:SRP_2025", "t_eia930:SRP_2025"], ["val", "t_eia930:SRP_2026", "t_eia930:SRP_2026"], ["pct", "pct_eia930:SRP", "t_eia930:SRP_2026", "t_eia930:SRP_2025"], ["val", "t_eia930:SW_2025", "t_eia930:SW_2025"], ["val", "t_eia930:SW_2026", "t_eia930:SW_2026"], ["pct", "pct_eia930:SW", "t_eia930:SW_2026", "t_eia930:SW_2025"], ["val", "t_eia930:TEN_2025", "t_eia930:TEN_2025"], ["val", "t_eia930:TEN_2026", "t_eia930:TEN_2026"], ["pct", "pct_eia930:TEN", "t_eia930:TEN_2026", "t_eia930:TEN_2025"], ["val", "t_eia930:TEX_2025", "t_eia930:TEX_2025"], ["val", "t_eia930:TEX_2026", "t_eia930:TEX_2026"], ["pct", "pct_eia930:TEX", "t_eia930:TEX_2026", "t_eia930:TEX_2025"], ["val", "t_eia930:TVA_2025", "t_eia930:TVA_2025"], ["val", "t_eia930:TVA_2026", "t_eia930:TVA_2026"], ["pct", "pct_eia930:TVA", "t_eia930:TVA_2026", "t_eia930:TVA_2025"]]
EXPECTED = {"t_eia930:AECI_2025": 14633868.140331347, "t_eia930:AECI_2026": 13218124.48585693, "pct_eia930:AECI": -9.674432220504903, "t_eia930:AZPS_2025": 10670751.854464352, "t_eia930:AZPS_2026": 10811784.71256649, "pct_eia930:AZPS": 1.321676860502885, "t_eia930:BPAT_2025": 2664862.484044941, "t_eia930:BPAT_2026": 1770752.878605757, "pct_eia930:BPAT": -33.551810301371845, "t_eia930:CAL_2025": 41660386.35144243, "t_eia930:CAL_2026": 28443141.241253674, "pct_eia930:CAL": -31.726170272857125, "t_eia930:CAR_2025": 66910146.603468716, "t_eia930:CAR_2026": 70575428.28526686, "pct_eia930:CAR": 5.477916082772616, "t_eia930:CENT_2025": 123194479.74250782, "t_eia930:CENT_2026": 120509448.98248488, "pct_eia930:CENT": -2.179505742168797, "t_eia930:CPLE_2025": 13198048.693981733, "t_eia930:CPLE_2026": 13840796.302393023, "pct_eia930:CPLE": 4.870019980335272, "t_eia930:DUK_2025": 29765790.794489413, "t_eia930:DUK_2026": 32459881.209530883, "pct_eia930:DUK": 9.05096200414144, "t_eia930:FLA_2025": 84152841.91313523, "t_eia930:FLA_2026": 87488915.91518366, "pct_eia930:FLA": 3.9643034343296746, "t_eia930:FPC_2025": 18532340.850659847, "t_eia930:FPC_2026": 19157599.673008252, "pct_eia930:FPC": 3.373879357103138, "t_eia930:FPL_2025": 34756019.99803065, "t_eia930:FPL_2026": 36341571.07119682, "pct_eia930:FPL": 4.561946601641997, "t_eia930:LDWP_2025": 5746431.668780711, "t_eia930:LDWP_2026": 4001959.8155626482, "pct_eia930:LDWP": -30.35748015060289, "t_eia930:LGEE_2025": 27974312.820964135, "t_eia930:LGEE_2026": 27048771.29110265, "pct_eia930:LGEE": -3.308540716567221, "t_eia930:MIDA_2025": 276250236.95732015, "t_eia930:MIDA_2026": 277639019.45125127, "pct_eia930:MIDA": 0.5027262634151874, "t_eia930:MIDW_2025": 324166837.73156464, "t_eia930:MIDW_2026": 311780789.08716416, "pct_eia930:MIDW": -3.8208870256670413, "t_eia930:NE_2025": 23639366.17277722, "t_eia930:NE_2026": 23687112.585850224, "pct_eia930:NE": 0.20197839791487038, "t_eia930:NEVP_2025": 10621781.745319933, "t_eia930:NEVP_2026": 10684825.978258412, "pct_eia930:NEVP": 0.593537265687627, "t_eia930:NW_2025": 110249785.99446268, "t_eia930:NW_2026": 86019484.7366805, "pct_eia930:NW": -21.9776401733779, "t_eia930:NY_2025": 30293649.37627484, "t_eia930:NY_2026": 30836499.37225593, "pct_eia930:NY": 1.7919597247541663, "t_eia930:PACE_2025": 32146639.07305494, "t_eia930:PACE_2026": 29716110.671661377, "pct_eia930:PACE": -7.560754316711171, "t_eia930:PSCO_2025": 16096205.252580767, "t_eia930:PSCO_2026": 16366737.577535562, "pct_eia930:PSCO": 1.6807211433354396, "t_eia930:SE_2025": 90585839.4573954, "t_eia930:SE_2026": 94533969.38978635, "pct_eia930:SE": 4.358440520107831, "t_eia930:SOCO_2025": 90603253.87665495, "t_eia930:SOCO_2026": 94529992.06682384, "pct_eia930:SOCO": 4.3339924584989475, "t_eia930:SRP_2025": 12066537.008402212, "t_eia930:SRP_2026": 12635509.010234065, "pct_eia930:SRP": 4.715288250768768, "t_eia930:SW_2025": 37545511.18168401, "t_eia930:SW_2026": 39035908.316320024, "pct_eia930:SW": 3.9695747580154928, "t_eia930:TEN_2025": 47683706.46288049, "t_eia930:TEN_2026": 46908532.153406665, "pct_eia930:TEN": -1.6256586724802236, "t_eia930:TEX_2025": 145840254.18326068, "t_eia930:TEX_2026": 147932285.0038429, "pct_eia930:TEX": 1.4344673439429023, "t_eia930:TVA_2025": 47570843.61983986, "t_eia930:TVA_2026": 48209446.55792539, "pct_eia930:TVA": 1.342425085392418}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q693.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
