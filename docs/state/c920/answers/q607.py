"""Reprint the figures of question q607 of chain 920 from q607.csv alone.

Which state's power plant capacity grew the most since 2015?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q607.py [q607.csv]
"""
import csv, os, sys

SPEC = [["argmax", "most_mw_state", "gro"], ["max", "most_mw", "gro"], ["argmax", "most_pct_state", "pct"], ["max", "most_pct", "pct"], ["argmax", "most_pct_state_ex_dc", "pct_s"], ["max", "most_pct_ex_dc", "pct_s"], ["count", "areas", "gro"], ["val", "tx_mw_2015", "TX_2015"], ["val", "tx_mw_2024", "TX_2024"], ["val", "us_mw_2015", "US_2015"], ["val", "us_mw_2024", "US_2024"], ["val", "dc_mw_2015", "DC_2015"], ["val", "dc_mw_2024", "DC_2024"], ["pct", "most_mw_pct", "tx_mw_2024", "tx_mw_2015"], ["diff", "tx_gain", "tx_mw_2024", "tx_mw_2015"], ["diff", "us_gain", "us_mw_2024", "us_mw_2015"], ["share", "tx_share_of_us_growth_pct", "tx_gain", "us_gain"]]
EXPECTED = {"most_mw_state": "TX", "most_mw": 51172.5, "most_pct_state": "DC", "most_pct": 194.28571428571425, "most_pct_state_ex_dc": "SD", "most_pct_ex_dc": 75.12905649402582, "areas": 51.0, "tx_mw_2015": 117144.0, "tx_mw_2024": 168316.5, "us_mw_2015": 1064054.5, "us_mw_2024": 1230416.3, "dc_mw_2015": 21.0, "dc_mw_2024": 61.8, "most_mw_pct": 43.68341528375333, "tx_gain": 51172.5, "us_gain": 166361.80000000005, "tx_share_of_us_growth_pct": 30.759765763534645}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q607.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
