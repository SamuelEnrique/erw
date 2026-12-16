"""Reprint the figures of question q463 of chain 920 from q463.csv alone.

How many of the country's gas power plants can switch to oil when gas runs short?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q463.py [q463.csv]
"""
import csv, os, sys

SPEC = [["count", "n_gas", "gas"], ["sum", "mw_gas", "gas"], ["count", "n_switch", "switch"], ["sum", "mw_switch", "switch"], ["count", "n_switch_1h", "switch_1h"], ["sum", "mw_switch_1h", "switch_1h"], ["count", "n_gas_ne", "gas_ne"], ["sum", "mw_gas_ne", "gas_ne"], ["count", "n_switch_ne", "switch_ne"], ["sum", "mw_switch_ne", "switch_ne"], ["count", "n_switch_1h_ne", "switch_1h_ne"], ["sum", "mw_switch_1h_ne", "switch_1h_ne"], ["count", "n_switch_air", "switch_air"], ["sum", "mw_switch_air", "switch_air"], ["count", "n_switch_storage", "switch_storage"], ["sum", "mw_switch_storage", "switch_storage"], ["count", "n_switch_neither", "switch_neither"], ["sum", "mw_switch_neither", "switch_neither"], ["sum", "mw_switch_st_AK", "switch_st_AK"], ["sum", "mw_switch_st_AL", "switch_st_AL"], ["sum", "mw_switch_st_AR", "switch_st_AR"], ["sum", "mw_switch_st_AZ", "switch_st_AZ"], ["sum", "mw_switch_st_CA", "switch_st_CA"], ["sum", "mw_switch_st_CO", "switch_st_CO"], ["sum", "mw_switch_st_CT", "switch_st_CT"], ["sum", "mw_switch_st_DC", "switch_st_DC"], ["sum", "mw_switch_st_DE", "switch_st_DE"], ["sum", "mw_switch_st_FL", "switch_st_FL"], ["sum", "mw_switch_st_GA", "switch_st_GA"], ["sum", "mw_switch_st_IA", "switch_st_IA"], ["sum", "mw_switch_st_ID", "switch_st_ID"], ["sum", "mw_switch_st_IL", "switch_st_IL"], ["sum", "mw_switch_st_IN", "switch_st_IN"], ["sum", "mw_switch_st_KS", "switch_st_KS"], ["sum", "mw_switch_st_KY", "switch_st_KY"], ["sum", "mw_switch_st_LA", "switch_st_LA"], ["sum", "mw_switch_st_MA", "switch_st_MA"], ["sum", "mw_switch_st_MD", "switch_st_MD"], ["sum", "mw_switch_st_ME", "switch_st_ME"], ["sum", "mw_switch_st_MI", "switch_st_MI"], ["sum", "mw_switch_st_MN", "switch_st_MN"], ["sum", "mw_switch_st_MO", "switch_st_MO"], ["sum", "mw_switch_st_MS", "switch_st_MS"], ["sum", "mw_switch_st_MT", "switch_st_MT"], ["sum", "mw_switch_st_NC", "switch_st_NC"], ["sum", "mw_switch_st_NE", "switch_st_NE"], ["sum", "mw_switch_st_NH", "switch_st_NH"], ["sum", "mw_switch_st_NJ", "switch_st_NJ"], ["sum", "mw_switch_st_NM", "switch_st_NM"], ["sum", "mw_switch_st_NV", "switch_st_NV"], ["sum", "mw_switch_st_NY", "switch_st_NY"], ["sum", "mw_switch_st_OH", "switch_st_OH"], ["sum", "mw_switch_st_OK", "switch_st_OK"], ["sum", "mw_switch_st_OR", "switch_st_OR"], ["sum", "mw_switch_st_PA", "switch_st_PA"], ["sum", "mw_switch_st_RI", "switch_st_RI"], ["sum", "mw_switch_st_SC", "switch_st_SC"], ["sum", "mw_switch_st_SD", "switch_st_SD"], ["sum", "mw_switch_st_TN", "switch_st_TN"], ["sum", "mw_switch_st_TX", "switch_st_TX"], ["sum", "mw_switch_st_UT", "switch_st_UT"], ["sum", "mw_switch_st_VA", "switch_st_VA"], ["sum", "mw_switch_st_WA", "switch_st_WA"], ["sum", "mw_switch_st_WI", "switch_st_WI"], ["sum", "mw_switch_st_WV", "switch_st_WV"], ["share", "switch_share", "mw_switch", "mw_gas"], ["share", "switch_1h_share", "mw_switch_1h", "mw_gas"]]
EXPECTED = {"n_gas": 1820.0, "mw_gas": 162097.9, "n_switch": 1629.0, "mw_switch": 147098.8, "n_switch_1h": 1255.0, "mw_switch_1h": 91653.1, "n_gas_ne": 97.0, "mw_gas_ne": 6625.0, "n_switch_ne": 97.0, "mw_switch_ne": 6625.0, "n_switch_1h_ne": 76.0, "mw_switch_1h_ne": 3824.3, "n_switch_air": 1050.0, "mw_switch_air": 99831.1, "n_switch_storage": 742.0, "mw_switch_storage": 69100.8, "n_switch_neither": 406.0, "mw_switch_neither": 32986.6, "mw_switch_st_AK": 321.7, "mw_switch_st_AL": 3363.3, "mw_switch_st_AR": 883.4, "mw_switch_st_AZ": 1269.3, "mw_switch_st_CA": 2488.5, "mw_switch_st_CO": 1583.9, "mw_switch_st_CT": 2580.3, "mw_switch_st_DC": 18.3, "mw_switch_st_DE": 2348.1, "mw_switch_st_FL": 33319.1, "mw_switch_st_GA": 6404.4, "mw_switch_st_IA": 1063.9, "mw_switch_st_ID": 5.6, "mw_switch_st_IL": 1256.3, "mw_switch_st_IN": 875.3, "mw_switch_st_KS": 1143.1, "mw_switch_st_KY": 2594.2, "mw_switch_st_LA": 3105.1, "mw_switch_st_MA": 2588.3, "mw_switch_st_MD": 1432.0, "mw_switch_st_ME": 190.60000000000002, "mw_switch_st_MI": 2558.4, "mw_switch_st_MN": 2933.5, "mw_switch_st_MO": 1666.3, "mw_switch_st_MS": 540.0, "mw_switch_st_MT": 313.7, "mw_switch_st_NC": 11843.0, "mw_switch_st_NE": 1875.0, "mw_switch_st_NH": 371.2, "mw_switch_st_NJ": 6578.3, "mw_switch_st_NM": 336.0, "mw_switch_st_NV": 312.2, "mw_switch_st_NY": 14644.1, "mw_switch_st_OH": 3579.4, "mw_switch_st_OK": 136.0, "mw_switch_st_OR": 417.29999999999995, "mw_switch_st_PA": 6212.5, "mw_switch_st_RI": 894.6, "mw_switch_st_SC": 3997.3, "mw_switch_st_SD": 430.3, "mw_switch_st_TN": 2702.0, "mw_switch_st_TX": 5752.0, "mw_switch_st_UT": 10.2, "mw_switch_st_VA": 6032.1, "mw_switch_st_WA": 1036.0, "mw_switch_st_WI": 2709.9, "mw_switch_st_WV": 382.8, "switch_share": 90.74688814599078, "switch_1h_share": 56.54181824687428}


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
