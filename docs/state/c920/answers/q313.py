"""Reprint the figures of question q313 of chain 920 from q313.csv alone.

How much electricity do the country's trains, subways and trams buy, and in which states?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q313.py [q313.csv]
"""
import csv, os, sys

SPEC = [["sum", "tra_AK", "tra_AK"], ["sum", "tra_AL", "tra_AL"], ["sum", "tra_AR", "tra_AR"], ["sum", "tra_AZ", "tra_AZ"], ["sum", "tra_CA", "tra_CA"], ["sum", "tra_CO", "tra_CO"], ["sum", "tra_CT", "tra_CT"], ["sum", "tra_DC", "tra_DC"], ["sum", "tra_DE", "tra_DE"], ["sum", "tra_FL", "tra_FL"], ["sum", "tra_GA", "tra_GA"], ["sum", "tra_HI", "tra_HI"], ["sum", "tra_IA", "tra_IA"], ["sum", "tra_ID", "tra_ID"], ["sum", "tra_IL", "tra_IL"], ["sum", "tra_IN", "tra_IN"], ["sum", "tra_KS", "tra_KS"], ["sum", "tra_KY", "tra_KY"], ["sum", "tra_LA", "tra_LA"], ["sum", "tra_MA", "tra_MA"], ["sum", "tra_MD", "tra_MD"], ["sum", "tra_ME", "tra_ME"], ["sum", "tra_MI", "tra_MI"], ["sum", "tra_MN", "tra_MN"], ["sum", "tra_MO", "tra_MO"], ["sum", "tra_MS", "tra_MS"], ["sum", "tra_MT", "tra_MT"], ["sum", "tra_NC", "tra_NC"], ["sum", "tra_ND", "tra_ND"], ["sum", "tra_NE", "tra_NE"], ["sum", "tra_NH", "tra_NH"], ["sum", "tra_NJ", "tra_NJ"], ["sum", "tra_NM", "tra_NM"], ["sum", "tra_NV", "tra_NV"], ["sum", "tra_NY", "tra_NY"], ["sum", "tra_OH", "tra_OH"], ["sum", "tra_OK", "tra_OK"], ["sum", "tra_OR", "tra_OR"], ["sum", "tra_PA", "tra_PA"], ["sum", "tra_RI", "tra_RI"], ["sum", "tra_SC", "tra_SC"], ["sum", "tra_SD", "tra_SD"], ["sum", "tra_TN", "tra_TN"], ["sum", "tra_TX", "tra_TX"], ["sum", "tra_UT", "tra_UT"], ["sum", "tra_VA", "tra_VA"], ["sum", "tra_VT", "tra_VT"], ["sum", "tra_WA", "tra_WA"], ["sum", "tra_WI", "tra_WI"], ["sum", "tra_WV", "tra_WV"], ["sum", "tra_WY", "tra_WY"], ["sum", "tra_US", "tra_US"], ["sum", "us_ALL", "us_ALL"], ["sum", "us_RES", "us_RES"], ["share", "tra_share_us", "tra_US", "us_ALL"], ["share", "tra_vs_res", "tra_US", "us_RES"]]
EXPECTED = {"tra_AK": 0.0, "tra_AL": 0.0, "tra_AR": 287.0, "tra_AZ": 10969.0, "tra_CA": 706354.01, "tra_CO": 87773.0, "tra_CT": 171876.01, "tra_DC": 334336.0, "tra_DE": 0.0, "tra_FL": 67780.01, "tra_GA": 164100.02, "tra_HI": 0.0, "tra_IA": 0.0, "tra_ID": 0.0, "tra_IL": 542668.0, "tra_IN": 21776.010000000002, "tra_KS": 0.0, "tra_KY": 0.0, "tra_LA": 9358.0, "tra_MA": 300519.99, "tra_MD": 409453.02, "tra_ME": 0.0, "tra_MI": 6139.02, "tra_MN": 14806.01, "tra_MO": 26512.0, "tra_MS": 0.0, "tra_MT": 0.0, "tra_NC": 12494.0, "tra_ND": 0.0, "tra_NE": 0.0, "tra_NH": 0.0, "tra_NJ": 408209.99, "tra_NM": 0.0, "tra_NV": 7407.02, "tra_NY": 2929664.0, "tra_OH": 33821.01, "tra_OK": 0.0, "tra_OR": 22715.02, "tra_PA": 537701.0, "tra_RI": 24571.01, "tra_SC": 0.0, "tra_SD": 0.0, "tra_TN": 0.0, "tra_TX": 11454.01, "tra_UT": 52050.01, "tra_VA": 295623.01, "tra_VT": 0.0, "tra_WA": 102624.01000000001, "tra_WI": 1319.01, "tra_WV": 0.0, "tra_WY": 0.0, "tra_US": 7314360.01, "us_ALL": 4079909353.79, "us_RES": 1519150969.1, "tra_share_us": 0.17927751270271194, "tra_vs_res": 0.4814768353360753}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q313.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
