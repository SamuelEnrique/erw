"""Reprint the figures of question q75 of chain 920 from q75.csv alone.

Which state switched on the most new batteries in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q75.py [q75.csv]
"""
import csv, os, sys

SPEC = [["sum", "us_mw", "all"], ["sum", "AZ_mw", "AZ_mw"], ["share", "AZ_share_pct", "AZ_mw", "us_mw"], ["sum", "AZ_mwh", "AZ_mwh"], ["sum", "CA_mw", "CA_mw"], ["share", "CA_share_pct", "CA_mw", "us_mw"], ["sum", "CA_mwh", "CA_mwh"], ["sum", "CO_mw", "CO_mw"], ["share", "CO_share_pct", "CO_mw", "us_mw"], ["sum", "CO_mwh", "CO_mwh"], ["sum", "FL_mw", "FL_mw"], ["share", "FL_share_pct", "FL_mw", "us_mw"], ["sum", "FL_mwh", "FL_mwh"], ["sum", "GA_mw", "GA_mw"], ["share", "GA_share_pct", "GA_mw", "us_mw"], ["sum", "GA_mwh", "GA_mwh"], ["sum", "IA_mw", "IA_mw"], ["share", "IA_share_pct", "IA_mw", "us_mw"], ["sum", "IA_mwh", "IA_mwh"], ["sum", "ID_mw", "ID_mw"], ["share", "ID_share_pct", "ID_mw", "us_mw"], ["sum", "ID_mwh", "ID_mwh"], ["sum", "IL_mw", "IL_mw"], ["share", "IL_share_pct", "IL_mw", "us_mw"], ["sum", "IL_mwh", "IL_mwh"], ["sum", "IN_mw", "IN_mw"], ["share", "IN_share_pct", "IN_mw", "us_mw"], ["sum", "IN_mwh", "IN_mwh"], ["sum", "MA_mw", "MA_mw"], ["share", "MA_share_pct", "MA_mw", "us_mw"], ["sum", "MA_mwh", "MA_mwh"], ["sum", "MS_mw", "MS_mw"], ["share", "MS_share_pct", "MS_mw", "us_mw"], ["sum", "MS_mwh", "MS_mwh"], ["sum", "NC_mw", "NC_mw"], ["share", "NC_share_pct", "NC_mw", "us_mw"], ["sum", "NC_mwh", "NC_mwh"], ["sum", "NE_mw", "NE_mw"], ["share", "NE_share_pct", "NE_mw", "us_mw"], ["sum", "NE_mwh", "NE_mwh"], ["sum", "NJ_mw", "NJ_mw"], ["share", "NJ_share_pct", "NJ_mw", "us_mw"], ["sum", "NJ_mwh", "NJ_mwh"], ["sum", "NM_mw", "NM_mw"], ["share", "NM_share_pct", "NM_mw", "us_mw"], ["sum", "NM_mwh", "NM_mwh"], ["sum", "NV_mw", "NV_mw"], ["share", "NV_share_pct", "NV_mw", "us_mw"], ["sum", "NV_mwh", "NV_mwh"], ["sum", "NY_mw", "NY_mw"], ["share", "NY_share_pct", "NY_mw", "us_mw"], ["sum", "NY_mwh", "NY_mwh"], ["sum", "OH_mw", "OH_mw"], ["share", "OH_share_pct", "OH_mw", "us_mw"], ["sum", "OH_mwh", "OH_mwh"], ["sum", "TX_mw", "TX_mw"], ["share", "TX_share_pct", "TX_mw", "us_mw"], ["sum", "TX_mwh", "TX_mwh"], ["sum", "UT_mw", "UT_mw"], ["share", "UT_share_pct", "UT_mw", "us_mw"], ["sum", "UT_mwh", "UT_mwh"], ["sum", "VA_mw", "VA_mw"], ["share", "VA_share_pct", "VA_mw", "us_mw"], ["sum", "VA_mwh", "VA_mwh"], ["sum", "WI_mw", "WI_mw"], ["share", "WI_share_pct", "WI_mw", "us_mw"], ["sum", "WI_mwh", "WI_mwh"]]
EXPECTED = {"us_mw": 13099.0, "AZ_mw": 1937.0, "AZ_share_pct": 14.787388350255744, "AZ_mwh": 6118.0, "CA_mw": 1565.8, "CA_share_pct": 11.953584243071989, "CA_mwh": 5883.6, "CO_mw": 200.0, "CO_share_pct": 1.5268341094740057, "CO_mwh": 800.0, "FL_mw": 20.0, "FL_share_pct": 0.15268341094740057, "FL_mwh": 40.0, "GA_mw": 775.0, "GA_share_pct": 5.916482174211772, "GA_mwh": 2600.0, "IA_mw": 99.0, "IA_share_pct": 0.7557828841896328, "IA_mwh": 99.0, "ID_mw": 200.0, "ID_share_pct": 1.5268341094740057, "ID_mwh": 800.0, "IL_mw": 2.0, "IL_share_pct": 0.015268341094740057, "IL_mwh": 8.0, "IN_mw": 250.0, "IN_share_pct": 1.9085426368425071, "IN_mwh": 180.0, "MA_mw": 250.0, "MA_share_pct": 1.9085426368425071, "MA_mwh": 500.0, "MS_mw": 50.0, "MS_share_pct": 0.3817085273685014, "MS_mwh": 200.0, "NC_mw": 82.3, "NC_share_pct": 0.6282922360485532, "NC_mwh": 234.5, "NE_mw": 3.0, "NE_share_pct": 0.022902511642110084, "NE_mwh": 12.0, "NJ_mw": 23.2, "NJ_share_pct": 0.17711275669898466, "NJ_mwh": 40.1, "NM_mw": 476.0, "NM_share_pct": 3.6338651805481335, "NM_mwh": 1536.0, "NV_mw": 400.0, "NV_share_pct": 3.0536682189480113, "NV_mwh": 1600.0, "NY_mw": 13.5, "NY_share_pct": 0.10306130238949539, "NY_mwh": 58.9, "OH_mw": 15.6, "OH_share_pct": 0.11909306053897245, "OH_mwh": 30.8, "TX_mw": 5695.6, "TX_share_pct": 43.48118176960074, "TX_mwh": 11441.8, "UT_mw": 870.0, "UT_share_pct": 6.641728376211925, "UT_mwh": 2520.0, "VA_mw": 150.0, "VA_share_pct": 1.1451255821055042, "VA_mwh": 734.0, "WI_mw": 21.0, "WI_share_pct": 0.1603175814947706, "WI_mwh": 84.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q75.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
