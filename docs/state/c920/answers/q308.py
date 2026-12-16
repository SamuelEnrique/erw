"""Reprint the figures of question q308 of chain 920 from q308.csv alone.

Do businesses pay less than homes for natural gas, and in how many states?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q308.py [q308.csv]
"""
import csv, os, sys

SPEC = [["mean", "pr_mean_AK", "pr_AK"], ["mean", "pc_mean_AK", "pc_AK"], ["mean", "pr_mean_AL", "pr_AL"], ["mean", "pc_mean_AL", "pc_AL"], ["mean", "pr_mean_AR", "pr_AR"], ["mean", "pc_mean_AR", "pc_AR"], ["mean", "pr_mean_AZ", "pr_AZ"], ["mean", "pc_mean_AZ", "pc_AZ"], ["mean", "pr_mean_CA", "pr_CA"], ["mean", "pc_mean_CA", "pc_CA"], ["mean", "pr_mean_CO", "pr_CO"], ["mean", "pc_mean_CO", "pc_CO"], ["mean", "pr_mean_DC", "pr_DC"], ["mean", "pc_mean_DC", "pc_DC"], ["mean", "pr_mean_DE", "pr_DE"], ["mean", "pc_mean_DE", "pc_DE"], ["mean", "pr_mean_FL", "pr_FL"], ["mean", "pc_mean_FL", "pc_FL"], ["mean", "pr_mean_GA", "pr_GA"], ["mean", "pc_mean_GA", "pc_GA"], ["mean", "pr_mean_HI", "pr_HI"], ["mean", "pc_mean_HI", "pc_HI"], ["mean", "pr_mean_IA", "pr_IA"], ["mean", "pc_mean_IA", "pc_IA"], ["mean", "pr_mean_ID", "pr_ID"], ["mean", "pc_mean_ID", "pc_ID"], ["mean", "pr_mean_IL", "pr_IL"], ["mean", "pc_mean_IL", "pc_IL"], ["mean", "pr_mean_IN", "pr_IN"], ["mean", "pc_mean_IN", "pc_IN"], ["mean", "pr_mean_KS", "pr_KS"], ["mean", "pc_mean_KS", "pc_KS"], ["mean", "pr_mean_KY", "pr_KY"], ["mean", "pc_mean_KY", "pc_KY"], ["mean", "pr_mean_LA", "pr_LA"], ["mean", "pc_mean_LA", "pc_LA"], ["mean", "pr_mean_MA", "pr_MA"], ["mean", "pc_mean_MA", "pc_MA"], ["mean", "pr_mean_MI", "pr_MI"], ["mean", "pc_mean_MI", "pc_MI"], ["mean", "pr_mean_MS", "pr_MS"], ["mean", "pc_mean_MS", "pc_MS"], ["mean", "pr_mean_MT", "pr_MT"], ["mean", "pc_mean_MT", "pc_MT"], ["mean", "pr_mean_ND", "pr_ND"], ["mean", "pc_mean_ND", "pc_ND"], ["mean", "pr_mean_NE", "pr_NE"], ["mean", "pc_mean_NE", "pc_NE"], ["mean", "pr_mean_NH", "pr_NH"], ["mean", "pc_mean_NH", "pc_NH"], ["mean", "pr_mean_NM", "pr_NM"], ["mean", "pc_mean_NM", "pc_NM"], ["mean", "pr_mean_NV", "pr_NV"], ["mean", "pc_mean_NV", "pc_NV"], ["mean", "pr_mean_NY", "pr_NY"], ["mean", "pc_mean_NY", "pc_NY"], ["mean", "pr_mean_OH", "pr_OH"], ["mean", "pc_mean_OH", "pc_OH"], ["mean", "pr_mean_OK", "pr_OK"], ["mean", "pc_mean_OK", "pc_OK"], ["mean", "pr_mean_OR", "pr_OR"], ["mean", "pc_mean_OR", "pc_OR"], ["mean", "pr_mean_PA", "pr_PA"], ["mean", "pc_mean_PA", "pc_PA"], ["mean", "pr_mean_SD", "pr_SD"], ["mean", "pc_mean_SD", "pc_SD"], ["mean", "pr_mean_TN", "pr_TN"], ["mean", "pc_mean_TN", "pc_TN"], ["mean", "pr_mean_TX", "pr_TX"], ["mean", "pc_mean_TX", "pc_TX"], ["mean", "pr_mean_UT", "pr_UT"], ["mean", "pc_mean_UT", "pc_UT"], ["mean", "pr_mean_VA", "pr_VA"], ["mean", "pc_mean_VA", "pc_VA"], ["mean", "pr_mean_VT", "pr_VT"], ["mean", "pc_mean_VT", "pc_VT"], ["mean", "pr_mean_WA", "pr_WA"], ["mean", "pc_mean_WA", "pc_WA"], ["mean", "pr_mean_WI", "pr_WI"], ["mean", "pc_mean_WI", "pc_WI"], ["mean", "pr_mean_WV", "pr_WV"], ["mean", "pc_mean_WV", "pc_WV"], ["mean", "pr_mean_WY", "pr_WY"], ["mean", "pc_mean_WY", "pc_WY"], ["mean", "pr_mean_US", "pr_US"], ["mean", "pc_mean_US", "pc_US"]]
EXPECTED = {"pr_mean_AK": 13.828333333333333, "pc_mean_AK": 12.37, "pr_mean_AL": 20.660833333333333, "pc_mean_AL": 13.699166666666668, "pr_mean_AR": 25.679166666666664, "pc_mean_AR": 11.653333333333334, "pr_mean_AZ": 20.953333333333333, "pc_mean_AZ": 9.393333333333333, "pr_mean_CA": 21.9575, "pc_mean_CA": 16.416666666666668, "pr_mean_CO": 12.938333333333333, "pc_mean_CO": 9.765833333333333, "pr_mean_DC": 20.099999999999998, "pc_mean_DC": 14.553333333333335, "pr_mean_DE": 21.793333333333337, "pc_mean_DE": 13.296666666666667, "pr_mean_FL": 26.97083333333333, "pc_mean_FL": 12.051666666666668, "pr_mean_GA": 26.734166666666667, "pc_mean_GA": 9.920833333333333, "pr_mean_HI": 52.58833333333334, "pc_mean_HI": 39.123333333333335, "pr_mean_IA": 14.859166666666667, "pc_mean_IA": 9.098333333333334, "pr_mean_ID": 9.496666666666666, "pc_mean_ID": 6.915, "pr_mean_IL": 15.146666666666667, "pc_mean_IL": 12.959166666666667, "pr_mean_IN": 15.954166666666666, "pc_mean_IN": 10.099166666666667, "pr_mean_KS": 20.503333333333334, "pc_mean_KS": 13.614166666666668, "pr_mean_KY": 21.435000000000002, "pc_mean_KY": 13.594166666666666, "pr_mean_LA": 21.124166666666667, "pc_mean_LA": 12.863333333333335, "pr_mean_MA": 25.56833333333333, "pc_mean_MA": 16.44333333333333, "pr_mean_MI": 13.1975, "pc_mean_MI": 10.614166666666668, "pr_mean_MS": 22.104166666666668, "pc_mean_MS": 12.825000000000001, "pr_mean_MT": 10.4825, "pc_mean_MT": 9.61, "pr_mean_ND": 14.108333333333334, "pc_mean_ND": 7.145, "pr_mean_NE": 15.9275, "pc_mean_NE": 8.9225, "pr_mean_NH": 21.006666666666668, "pc_mean_NH": 14.745, "pr_mean_NM": 11.495, "pc_mean_NM": 6.266666666666667, "pr_mean_NV": 14.097500000000002, "pc_mean_NV": 7.366666666666666, "pr_mean_NY": 21.096666666666668, "pc_mean_NY": 11.2525, "pr_mean_OH": 23.574166666666667, "pc_mean_OH": 9.075833333333334, "pr_mean_OK": 23.575833333333335, "pc_mean_OK": 13.850833333333334, "pr_mean_OR": 18.62333333333333, "pc_mean_OR": 12.5875, "pr_mean_PA": 19.0925, "pc_mean_PA": 14.408333333333333, "pr_mean_SD": 12.473333333333334, "pc_mean_SD": 8.14, "pr_mean_TN": 15.706666666666665, "pc_mean_TN": 10.75, "pr_mean_TX": 24.814999999999998, "pc_mean_TX": 11.286666666666667, "pr_mean_UT": 10.715000000000002, "pc_mean_UT": 8.272499999999999, "pr_mean_VA": 21.0475, "pc_mean_VA": 11.701666666666666, "pr_mean_VT": 21.919166666666666, "pc_mean_VT": 7.447500000000001, "pr_mean_WA": 19.6275, "pc_mean_WA": 14.780000000000001, "pr_mean_WI": 12.405000000000001, "pc_mean_WI": 8.125833333333334, "pr_mean_WV": 20.253333333333334, "pc_mean_WV": 11.43, "pr_mean_WY": 16.4375, "pc_mean_WY": 8.975833333333332, "pr_mean_US": 18.63083333333333, "pc_mean_US": 11.435}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q308.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
