"""Reprint the figures of question q651 of chain 920 from q651.csv alone.

How much of Canada's electricity do factories, mines and other industries make for themselves, against the utilities?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q651.py [q651.csv]
"""
import csv, os, sys

SPEC = [["val", "i2005", "ca_industries2005"], ["val", "t2005", "ca_all2005"], ["share", "industries_share_pct_2005", "i2005", "t2005"], ["val", "i2015", "ca_industries2015"], ["val", "t2015", "ca_all2015"], ["share", "industries_share_pct_2015", "i2015", "t2015"], ["val", "i2024", "ca_industries2024"], ["val", "t2024", "ca_all2024"], ["share", "industries_share_pct_2024", "i2024", "t2024"], ["val", "i2025", "ca_industries2025"], ["val", "t2025", "ca_all2025"], ["share", "industries_share_pct_2025", "i2025", "t2025"], ["scale", "industries_mwh_2025", "i2025", 1], ["scale", "all_mwh_2025", "t2025", 1], ["val", "ab_industries_mwh_2025", "ab_industries2025"], ["val", "ab_industries_mwh_2005", "ab_industries2005"], ["val", "ab_all_mwh_2025", "ab_all2025"], ["share", "ab_share_of_industries_pct_2025", "ab_industries_mwh_2025", "industries_mwh_2025"], ["share", "ab_industries_share_of_ab_pct_2025", "ab_industries_mwh_2025", "ab_all_mwh_2025"]]
EXPECTED = {"i2005": 47853169.0, "t2005": 604369965.0, "industries_share_pct_2005": 7.917860213321487, "i2015": 63945021.0, "t2015": 640327058.0, "industries_share_pct_2015": 9.986306247892465, "i2024": 60924362.0, "t2024": 621610450.0, "industries_share_pct_2024": 9.801051768032536, "i2025": 66575028.0, "t2025": 639456390.0, "industries_share_pct_2025": 10.411191293279593, "industries_mwh_2025": 66575028.0, "all_mwh_2025": 639456390.0, "ab_industries_mwh_2025": 26361818.0, "ab_industries_mwh_2005": 6429818.0, "ab_all_mwh_2025": 91706124.0, "ab_share_of_industries_pct_2025": 39.59715645932586, "ab_industries_share_of_ab_pct_2025": 28.745973387775063}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q651.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
