"""Reprint the figures of question q527 of chain 920 from q527.csv alone.

Where does Europe buy its coal now, against before the war in Ukraine?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q527.py [q527.csv]
"""
import csv, os, sys

SPEC = [["val", "total_t_2024", "total_2024"], ["max", "top_t_2024", "partner_2024"], ["argmax", "top_partner_2024", "partner_2024"], ["share", "top_share_pct_2024", "top_t_2024", "total_t_2024"], ["val", "RU_t_2024", "RU_2024"], ["share", "share_pct_RU_2024", "RU_t_2024", "total_t_2024"], ["val", "US_t_2024", "US_2024"], ["share", "share_pct_US_2024", "US_t_2024", "total_t_2024"], ["val", "AU_t_2024", "AU_2024"], ["share", "share_pct_AU_2024", "AU_t_2024", "total_t_2024"], ["val", "CO_t_2024", "CO_2024"], ["share", "share_pct_CO_2024", "CO_t_2024", "total_t_2024"], ["val", "ZA_t_2024", "ZA_2024"], ["share", "share_pct_ZA_2024", "ZA_t_2024", "total_t_2024"], ["val", "KZ_t_2024", "KZ_2024"], ["share", "share_pct_KZ_2024", "KZ_t_2024", "total_t_2024"], ["val", "total_t_2021", "total_2021"], ["max", "top_t_2021", "partner_2021"], ["argmax", "top_partner_2021", "partner_2021"], ["share", "top_share_pct_2021", "top_t_2021", "total_t_2021"], ["val", "RU_t_2021", "RU_2021"], ["share", "share_pct_RU_2021", "RU_t_2021", "total_t_2021"], ["val", "US_t_2021", "US_2021"], ["share", "share_pct_US_2021", "US_t_2021", "total_t_2021"], ["val", "AU_t_2021", "AU_2021"], ["share", "share_pct_AU_2021", "AU_t_2021", "total_t_2021"], ["val", "CO_t_2021", "CO_2021"], ["share", "share_pct_CO_2021", "CO_t_2021", "total_t_2021"], ["val", "ZA_t_2021", "ZA_2021"], ["share", "share_pct_ZA_2021", "ZA_t_2021", "total_t_2021"], ["val", "KZ_t_2021", "KZ_2021"], ["share", "share_pct_KZ_2021", "KZ_t_2021", "total_t_2021"], ["pct", "total_change_pct", "total_t_2024", "total_t_2021"]]
EXPECTED = {"total_t_2024": 67665583.0, "top_t_2024": 19166317.0, "top_partner_2024": "AU", "top_share_pct_2024": 28.32506002349821, "RU_t_2024": 240870.0, "share_pct_RU_2024": 0.35597121804152637, "US_t_2024": 17103416.0, "share_pct_US_2024": 25.276389032220415, "AU_t_2024": 19166317.0, "share_pct_AU_2024": 28.32506002349821, "CO_t_2024": 8810216.0, "share_pct_CO_2024": 13.020232161452006, "ZA_t_2024": 3961476.0, "share_pct_ZA_2024": 5.85449178794484, "KZ_t_2024": 5009178.0, "share_pct_KZ_2024": 7.402844663290642, "total_t_2021": 104130919.0, "top_t_2021": 49329183.0, "top_partner_2021": "RU", "top_share_pct_2021": 47.372272782880174, "RU_t_2021": 49329183.0, "share_pct_RU_2021": 47.372272782880174, "US_t_2021": 14491318.0, "share_pct_US_2021": 13.9164410908541, "AU_t_2021": 16157157.0, "share_pct_AU_2021": 15.51619553074337, "CO_t_2021": 6179972.0, "share_pct_CO_2021": 5.934809813788353, "ZA_t_2021": 2463355.0, "share_pct_ZA_2021": 2.365632632129176, "KZ_t_2021": 1210296.0, "share_pct_KZ_2021": 1.1622830295005846, "total_change_pct": -35.01874020721934}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q527.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
