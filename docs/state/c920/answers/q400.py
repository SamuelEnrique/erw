"""Reprint the figures of question q400 of chain 920 from q400.csv alone.

Does Scotland get more of its electricity from wind and other renewables than England does?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q400.py [q400.csv]
"""
import csv, os, sys

SPEC = [["sum", "renewable_scotland_2025", "ren_scotland"], ["val", "generated_scotland_2025", "gen_scotland"], ["share", "renewable_share_scotland_2025", "renewable_scotland_2025", "generated_scotland_2025"], ["sum", "wind_scotland_2025", "wind_scotland"], ["val", "consumption_scotland_2025", "con_scotland"], ["sum", "renewable_england_2025", "ren_england"], ["val", "generated_england_2025", "gen_england"], ["share", "renewable_share_england_2025", "renewable_england_2025", "generated_england_2025"], ["sum", "wind_england_2025", "wind_england"], ["val", "consumption_england_2025", "con_england"], ["share", "scotland_wind_over_consumption_2025", "wind_scotland_2025", "consumption_scotland_2025"], ["val", "scotland_transfer_to_england_2025", "tr_sc_en"], ["share", "transfer_share_of_generation", "scotland_transfer_to_england_2025", "generated_scotland_2025"]]
EXPECTED = {"renewable_scotland_2025": 39026910.0, "generated_scotland_2025": 54014912.844, "renewable_share_scotland_2025": 72.25210214207561, "wind_scotland_2025": 30850020.0, "consumption_scotland_2025": 27997217.332, "renewable_england_2025": 101650800.2, "generated_england_2025": 208851006.865, "renewable_share_england_2025": 48.6714436889004, "wind_england_2025": 47710870.2, "consumption_england_2025": 231592092.809, "scotland_wind_over_consumption_2025": 110.18959360914533, "scotland_transfer_to_england_2025": 18518766.0, "transfer_share_of_generation": 34.28454296220729}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q400.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
