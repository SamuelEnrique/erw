"""Reprint the figures of question q372 of chain 920 from q372.csv alone.

How many wind turbines stand in the US, and which state has the most?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q372.py [q372.csv]
"""
import csv, os, sys

SPEC = [["count", "n", "all"], ["sum", "mw", "all"], ["count", "n_AK", "s_AK"], ["count", "n_AR", "s_AR"], ["count", "n_AZ", "s_AZ"], ["count", "n_CA", "s_CA"], ["count", "n_CO", "s_CO"], ["count", "n_CT", "s_CT"], ["count", "n_DE", "s_DE"], ["count", "n_GU", "s_GU"], ["count", "n_HI", "s_HI"], ["count", "n_IA", "s_IA"], ["count", "n_ID", "s_ID"], ["count", "n_IL", "s_IL"], ["count", "n_IN", "s_IN"], ["count", "n_KS", "s_KS"], ["count", "n_KY", "s_KY"], ["count", "n_MA", "s_MA"], ["count", "n_MD", "s_MD"], ["count", "n_ME", "s_ME"], ["count", "n_MI", "s_MI"], ["count", "n_MN", "s_MN"], ["count", "n_MO", "s_MO"], ["count", "n_MS", "s_MS"], ["count", "n_MT", "s_MT"], ["count", "n_NC", "s_NC"], ["count", "n_ND", "s_ND"], ["count", "n_NE", "s_NE"], ["count", "n_NH", "s_NH"], ["count", "n_NJ", "s_NJ"], ["count", "n_NM", "s_NM"], ["count", "n_NV", "s_NV"], ["count", "n_NY", "s_NY"], ["count", "n_OH", "s_OH"], ["count", "n_OK", "s_OK"], ["count", "n_OR", "s_OR"], ["count", "n_PA", "s_PA"], ["count", "n_PR", "s_PR"], ["count", "n_RI", "s_RI"], ["count", "n_SD", "s_SD"], ["count", "n_TN", "s_TN"], ["count", "n_TX", "s_TX"], ["count", "n_UT", "s_UT"], ["count", "n_VA", "s_VA"], ["count", "n_VT", "s_VT"], ["count", "n_WA", "s_WA"], ["count", "n_WI", "s_WI"], ["count", "n_WV", "s_WV"], ["count", "n_WY", "s_WY"], ["sum", "mw_AK", "s_AK"], ["sum", "mw_AR", "s_AR"], ["sum", "mw_AZ", "s_AZ"], ["sum", "mw_CA", "s_CA"], ["sum", "mw_CO", "s_CO"], ["sum", "mw_CT", "s_CT"], ["sum", "mw_DE", "s_DE"], ["sum", "mw_GU", "s_GU"], ["sum", "mw_HI", "s_HI"], ["sum", "mw_IA", "s_IA"], ["sum", "mw_ID", "s_ID"], ["sum", "mw_IL", "s_IL"], ["sum", "mw_IN", "s_IN"], ["sum", "mw_KS", "s_KS"], ["sum", "mw_KY", "s_KY"], ["sum", "mw_MA", "s_MA"], ["sum", "mw_MD", "s_MD"], ["sum", "mw_ME", "s_ME"], ["sum", "mw_MI", "s_MI"], ["sum", "mw_MN", "s_MN"], ["sum", "mw_MO", "s_MO"], ["sum", "mw_MS", "s_MS"], ["sum", "mw_MT", "s_MT"], ["sum", "mw_NC", "s_NC"], ["sum", "mw_ND", "s_ND"], ["sum", "mw_NE", "s_NE"], ["sum", "mw_NH", "s_NH"], ["sum", "mw_NJ", "s_NJ"], ["sum", "mw_NM", "s_NM"], ["sum", "mw_NV", "s_NV"], ["sum", "mw_NY", "s_NY"], ["sum", "mw_OH", "s_OH"], ["sum", "mw_OK", "s_OK"], ["sum", "mw_OR", "s_OR"], ["sum", "mw_PA", "s_PA"], ["sum", "mw_PR", "s_PR"], ["sum", "mw_RI", "s_RI"], ["sum", "mw_SD", "s_SD"], ["sum", "mw_TN", "s_TN"], ["sum", "mw_TX", "s_TX"], ["sum", "mw_UT", "s_UT"], ["sum", "mw_VA", "s_VA"], ["sum", "mw_VT", "s_VT"], ["sum", "mw_WA", "s_WA"], ["sum", "mw_WI", "s_WI"], ["sum", "mw_WV", "s_WV"], ["sum", "mw_WY", "s_WY"]]
EXPECTED = {"n": 77839.0, "mw": 159586.768, "n_AK": 144.0, "n_AR": 63.0, "n_AZ": 537.0, "n_CA": 4947.0, "n_CO": 3320.0, "n_CT": 3.0, "n_DE": 1.0, "n_GU": 1.0, "n_HI": 128.0, "n_IA": 6514.0, "n_ID": 588.0, "n_IL": 3951.0, "n_IN": 1762.0, "n_KS": 4415.0, "n_KY": 1.0, "n_MA": 91.0, "n_MD": 90.0, "n_ME": 466.0, "n_MI": 1713.0, "n_MN": 2726.0, "n_MO": 1107.0, "n_MS": 41.0, "n_MT": 1031.0, "n_NC": 152.0, "n_ND": 2334.0, "n_NE": 1505.0, "n_NH": 84.0, "n_NJ": 6.0, "n_NM": 2866.0, "n_NV": 68.0, "n_NY": 1461.0, "n_OH": 525.0, "n_OK": 5849.0, "n_OR": 2187.0, "n_PA": 814.0, "n_PR": 63.0, "n_RI": 35.0, "n_SD": 1502.0, "n_TN": 15.0, "n_TX": 19943.0, "n_UT": 208.0, "n_VA": 15.0, "n_VT": 73.0, "n_WA": 1825.0, "n_WI": 480.0, "n_WV": 367.0, "n_WY": 1698.0, "mw_AK": 67.95, "mw_AR": 144.1, "mw_AZ": 1234.86, "mw_CA": 6022.631, "mw_CO": 5385.02, "mw_CT": 5.8, "mw_DE": 2.0, "mw_GU": 0.275, "mw_HI": 236.46, "mw_IA": 13654.495, "mw_ID": 1132.3, "mw_IL": 8478.853, "mw_IN": 3622.48, "mw_KS": 9696.635, "mw_KY": 0.0, "mw_MA": 122.87, "mw_MD": 240.35, "mw_ME": 1216.0, "mw_MI": 3731.87, "mw_MN": 4824.13, "mw_MO": 2433.21, "mw_MS": 184.5, "mw_MT": 2138.38, "mw_NC": 397.0, "mw_ND": 4942.02, "mw_NE": 3442.83, "mw_NH": 214.15, "mw_NJ": 9.0, "mw_NM": 4322.2699999999995, "mw_NV": 151.79999999999998, "mw_NY": 2854.26, "mw_OH": 1108.38, "mw_OK": 12941.975, "mw_OR": 4299.38, "mw_PA": 1546.8, "mw_PR": 128.525, "mw_RI": 79.385, "mw_SD": 3614.274, "mw_TN": 27.0, "mw_TX": 43928.365, "mw_UT": 390.675, "mw_VA": 0.0, "mw_VT": 149.6, "mw_WA": 3395.45, "mw_WI": 827.77, "mw_WV": 602.0, "mw_WY": 4630.69}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q372.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
