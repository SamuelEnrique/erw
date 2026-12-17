"""Reprint the figures of question q485 of chain 920 from q485.csv alone.

How much of America's oil and gas comes from federal land and water?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q485.py [q485.csv]
"""
import csv, os, sys

SPEC = [["sum", "onrr_oil_bbl_2025", "onrr_2025"], ["sum", "off_bbl_2025", "off_2025"], ["sum", "us_kbbl_2025", "us_2025"], ["scale", "us_oil_bbl_2025", "us_kbbl_2025", 1000], ["share", "share_pct_2025", "onrr_oil_bbl_2025", "us_oil_bbl_2025"], ["share", "offshore_share_pct_2025", "off_bbl_2025", "us_oil_bbl_2025"], ["sum", "onrr_oil_bbl_2015", "onrr_2015"], ["sum", "off_bbl_2015", "off_2015"], ["sum", "us_kbbl_2015", "us_2015"], ["scale", "us_oil_bbl_2015", "us_kbbl_2015", 1000], ["share", "share_pct_2015", "onrr_oil_bbl_2015", "us_oil_bbl_2015"], ["share", "offshore_share_pct_2015", "off_bbl_2015", "us_oil_bbl_2015"]]
EXPECTED = {"onrr_oil_bbl_2025": 1426547888.0, "off_bbl_2025": 715820770.0, "us_kbbl_2025": 4986606.0, "us_oil_bbl_2025": 4986606000.0, "share_pct_2025": 28.60759177685183, "offshore_share_pct_2025": 14.354869223676383, "onrr_oil_bbl_2015": 812868846.0, "off_bbl_2015": 565026978.0, "us_kbbl_2015": 3443219.0, "us_oil_bbl_2015": 3443219000.0, "share_pct_2015": 23.607817161789594, "offshore_share_pct_2015": 16.409847238877344}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q485.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
