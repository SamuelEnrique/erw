"""Reprint the figures of question q48 of chain 920 from q48.csv alone.

What does a household's electricity bill come to in a month, in dollars, against a year ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q48.py [q48.csv]
"""
import csv, os, sys

SPEC = [["sum", "usd26", "usd26"], ["sum", "cust26", "cust26"], ["sum", "mwh26", "mwh26"], ["sum", "usd25", "usd25"], ["sum", "cust25", "cust25"], ["sum", "mwh25", "mwh25"], ["ratio", "bill26_usd_month", "usd26", "cust26"], ["ratio", "bill25_usd_month", "usd25", "cust25"], ["pct", "bill_pct", "bill26_usd_month", "bill25_usd_month"], ["ratio", "mwh_per_home26", "mwh26", "cust26"], ["ratio", "mwh_per_home25", "mwh25", "cust25"], ["pct", "use_pct", "mwh_per_home26", "mwh_per_home25"], ["diff", "bill_usd_more", "bill26_usd_month", "bill25_usd_month"], ["ratio", "price26_usd_mwh", "usd26", "mwh26"], ["ratio", "price25_usd_mwh", "usd25", "mwh25"], ["pct", "price_pct", "price26_usd_mwh", "price25_usd_mwh"], ["sum", "oh_usd26", "oh_usd26"], ["sum", "oh_cust26", "oh_cust26"], ["sum", "oh_usd25", "oh_usd25"], ["sum", "oh_cust25", "oh_cust25"], ["ratio", "oh_bill26_usd_month", "oh_usd26", "oh_cust26"], ["ratio", "oh_bill25_usd_month", "oh_usd25", "oh_cust25"], ["pct", "oh_bill_pct", "oh_bill26_usd_month", "oh_bill25_usd_month"]]
EXPECTED = {"usd26": 219115898423.23398, "cust26": 1307286852.0, "mwh26": 1204880777.0, "usd25": 202180552955.405, "cust25": 1300429086.0, "mwh25": 1179674807.15, "bill26_usd_month": 167.61118501881327, "bill25_usd_month": 155.4721861668703, "bill_pct": 7.807826693138553, "mwh_per_home26": 0.9216651840081385, "mwh_per_home25": 0.9071427422302365, "use_pct": 1.600899296421443, "bill_usd_more": 12.138998851942972, "price26_usd_mwh": 181.85691282153635, "price25_usd_mwh": 171.38668362669966, "price_pct": 6.109126434607992, "oh_usd26": 7829786096.889, "oh_cust26": 46138657.0, "oh_usd25": 6958307082.916, "oh_cust25": 46313592.0, "oh_bill26_usd_month": 169.70121381922755, "oh_bill25_usd_month": 150.24330401571962, "oh_bill_pct": 12.950933108787389}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q48.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
