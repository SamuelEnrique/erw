"""Reprint the figures of question q468 of chain 920 from q468.csv alone.

What did a megawatt of battery earn in Texas's real-time market this year, against two years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q468.py [q468.csv]
"""
import csv, os, sys

SPEC = [["val", "days_held_02", "days_held_02"], ["val", "days_held_03", "days_held_03"], ["val", "days_held_04", "days_held_04"], ["val", "days_held_05", "days_held_05"], ["val", "days_held_06", "days_held_06"], ["val", "days_held_07", "days_held_07"], ["val", "days_held_08", "days_held_08"], ["val", "mw_02", "mw_02"], ["val", "mw_03", "mw_03"], ["val", "mw_04", "mw_04"], ["val", "mw_05", "mw_05"], ["val", "mw_06", "mw_06"], ["val", "mw_07", "mw_07"], ["val", "mw_08", "mw_08"], ["val", "revenue_da_usd_per_mw_02", "revenue_da_usd_per_mw_02"], ["val", "revenue_da_usd_per_mw_03", "revenue_da_usd_per_mw_03"], ["val", "revenue_da_usd_per_mw_04", "revenue_da_usd_per_mw_04"], ["val", "revenue_da_usd_per_mw_05", "revenue_da_usd_per_mw_05"], ["val", "revenue_da_usd_per_mw_06", "revenue_da_usd_per_mw_06"], ["val", "revenue_da_usd_per_mw_07", "revenue_da_usd_per_mw_07"], ["val", "revenue_da_usd_per_mw_08", "revenue_da_usd_per_mw_08"], ["val", "revenue_market_hub_usd_per_mw_02", "revenue_market_hub_usd_per_mw_02"], ["val", "revenue_market_hub_usd_per_mw_03", "revenue_market_hub_usd_per_mw_03"], ["val", "revenue_market_hub_usd_per_mw_04", "revenue_market_hub_usd_per_mw_04"], ["val", "revenue_market_hub_usd_per_mw_05", "revenue_market_hub_usd_per_mw_05"], ["val", "revenue_market_hub_usd_per_mw_06", "revenue_market_hub_usd_per_mw_06"], ["val", "revenue_market_hub_usd_per_mw_07", "revenue_market_hub_usd_per_mw_07"], ["val", "revenue_market_hub_usd_per_mw_08", "revenue_market_hub_usd_per_mw_08"], ["sum", "market_hub_per_mw_sum", "all_revenue_market_hub_usd_per_mw"], ["sum", "da_per_mw_sum", "all_revenue_da_usd_per_mw"], ["count", "months", "all_mw"], ["max", "market_hub_month_max", "all_revenue_market_hub_usd_per_mw"], ["argmax", "market_hub_month_max_label", "all_revenue_market_hub_usd_per_mw"]]
EXPECTED = {"days_held_02": 28.0, "days_held_03": 31.0, "days_held_04": 30.0, "days_held_05": 31.0, "days_held_06": 30.0, "days_held_07": 31.0, "days_held_08": 27.0, "mw_02": 17722.1, "mw_03": 18970.2, "mw_04": 19954.5, "mw_05": 19708.6, "mw_06": 20556.9, "mw_07": 21365.1, "mw_08": 21416.5, "revenue_da_usd_per_mw_02": 446.3753, "revenue_da_usd_per_mw_03": 704.218, "revenue_da_usd_per_mw_04": 1130.9943, "revenue_da_usd_per_mw_05": 724.4702, "revenue_da_usd_per_mw_06": 483.7236, "revenue_da_usd_per_mw_07": 681.5317, "revenue_da_usd_per_mw_08": 900.7974, "revenue_market_hub_usd_per_mw_02": 857.3676, "revenue_market_hub_usd_per_mw_03": 1326.8501, "revenue_market_hub_usd_per_mw_04": 2124.6116, "revenue_market_hub_usd_per_mw_05": 1069.7042, "revenue_market_hub_usd_per_mw_06": 666.5357, "revenue_market_hub_usd_per_mw_07": 1123.6897, "revenue_market_hub_usd_per_mw_08": 1893.8501, "market_hub_per_mw_sum": 9062.609, "da_per_mw_sum": 5072.1105, "months": 7.0, "market_hub_month_max": 2124.6116, "market_hub_month_max_label": "2026-04"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q468.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
