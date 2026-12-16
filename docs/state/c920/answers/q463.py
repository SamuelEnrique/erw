"""Reprint the figures of question q463 of chain 920 from q463.csv alone.

How many of the country's gas power plants can switch to oil when gas runs short?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q463.py [q463.csv]
"""
import csv, os, sys

SPEC = [["count", "n_gas", "gas"], ["sum", "mw_gas", "gas"], ["count", "n_switch", "switch"], ["sum", "mw_switch", "switch"], ["count", "n_switch_1h", "switch_1h"], ["sum", "mw_switch_1h", "switch_1h"], ["count", "n_gas_ne", "gas_ne"], ["sum", "mw_gas_ne", "gas_ne"], ["count", "n_switch_ne", "switch_ne"], ["sum", "mw_switch_ne", "switch_ne"], ["count", "n_switch_1h_ne", "switch_1h_ne"], ["sum", "mw_switch_1h_ne", "switch_1h_ne"], ["count", "n_switch_air", "switch_air"], ["sum", "mw_switch_air", "switch_air"], ["count", "n_switch_storage", "switch_storage"], ["sum", "mw_switch_storage", "switch_storage"], ["count", "n_switch_neither", "switch_neither"], ["sum", "mw_switch_neither", "switch_neither"], ["share", "switch_share", "mw_switch", "mw_gas"], ["share", "switch_1h_share", "mw_switch_1h", "mw_gas"]]
EXPECTED = {"n_gas": 1820.0, "mw_gas": 162097.9, "n_switch": 1629.0, "mw_switch": 147098.8, "n_switch_1h": 1255.0, "mw_switch_1h": 91653.1, "n_gas_ne": 97.0, "mw_gas_ne": 6625.0, "n_switch_ne": 97.0, "mw_switch_ne": 6625.0, "n_switch_1h_ne": 76.0, "mw_switch_1h_ne": 3824.3, "n_switch_air": 1050.0, "mw_switch_air": 99831.1, "n_switch_storage": 742.0, "mw_switch_storage": 69100.8, "n_switch_neither": 406.0, "mw_switch_neither": 32986.6, "switch_share": 90.74688814599078, "switch_1h_share": 56.54181824687428}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q463.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
