"""Reprint the figures of question q327 of chain 920 from q327.csv alone.

How many times a year does the average customer's power go out, state by state?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q327.py [q327.csv]
"""
import csv, os, sys

SPEC = [["count", "n_AK", "cust_AK"], ["count", "n_AL", "cust_AL"], ["count", "n_AR", "cust_AR"], ["count", "n_AZ", "cust_AZ"], ["count", "n_CA", "cust_CA"], ["count", "n_CO", "cust_CO"], ["count", "n_CT", "cust_CT"], ["count", "n_DC", "cust_DC"], ["count", "n_DE", "cust_DE"], ["count", "n_FL", "cust_FL"], ["count", "n_GA", "cust_GA"], ["count", "n_HI", "cust_HI"], ["count", "n_IA", "cust_IA"], ["count", "n_ID", "cust_ID"], ["count", "n_IL", "cust_IL"], ["count", "n_IN", "cust_IN"], ["count", "n_KS", "cust_KS"], ["count", "n_KY", "cust_KY"], ["count", "n_LA", "cust_LA"], ["count", "n_MA", "cust_MA"], ["count", "n_MD", "cust_MD"], ["count", "n_ME", "cust_ME"], ["count", "n_MI", "cust_MI"], ["count", "n_MN", "cust_MN"], ["count", "n_MO", "cust_MO"], ["count", "n_MS", "cust_MS"], ["count", "n_MT", "cust_MT"], ["count", "n_NC", "cust_NC"], ["count", "n_ND", "cust_ND"], ["count", "n_NE", "cust_NE"], ["count", "n_NH", "cust_NH"], ["count", "n_NJ", "cust_NJ"], ["count", "n_NM", "cust_NM"], ["count", "n_NV", "cust_NV"], ["count", "n_NY", "cust_NY"], ["count", "n_OH", "cust_OH"], ["count", "n_OK", "cust_OK"], ["count", "n_OR", "cust_OR"], ["count", "n_PA", "cust_PA"], ["count", "n_RI", "cust_RI"], ["count", "n_SC", "cust_SC"], ["count", "n_SD", "cust_SD"], ["count", "n_TN", "cust_TN"], ["count", "n_TX", "cust_TX"], ["count", "n_UT", "cust_UT"], ["count", "n_VA", "cust_VA"], ["count", "n_VT", "cust_VT"], ["count", "n_WA", "cust_WA"], ["count", "n_WI", "cust_WI"], ["count", "n_WV", "cust_WV"], ["count", "n_WY", "cust_WY"]]
EXPECTED = {"n_AK": 5.0, "n_AL": 11.0, "n_AR": 15.0, "n_AZ": 10.0, "n_CA": 22.0, "n_CO": 18.0, "n_CT": 5.0, "n_DC": 1.0, "n_DE": 3.0, "n_FL": 20.0, "n_GA": 29.0, "n_HI": 1.0, "n_IA": 13.0, "n_ID": 9.0, "n_IL": 16.0, "n_IN": 28.0, "n_KS": 11.0, "n_KY": 31.0, "n_LA": 8.0, "n_MA": 14.0, "n_MD": 7.0, "n_ME": 3.0, "n_MI": 20.0, "n_MN": 37.0, "n_MO": 26.0, "n_MS": 10.0, "n_MT": 6.0, "n_NC": 35.0, "n_ND": 10.0, "n_NE": 9.0, "n_NH": 3.0, "n_NJ": 3.0, "n_NM": 10.0, "n_NV": 5.0, "n_NY": 4.0, "n_OH": 28.0, "n_OK": 20.0, "n_OR": 12.0, "n_PA": 5.0, "n_RI": 1.0, "n_SC": 19.0, "n_SD": 13.0, "n_TN": 41.0, "n_TX": 45.0, "n_UT": 7.0, "n_VA": 12.0, "n_VT": 1.0, "n_WA": 20.0, "n_WI": 25.0, "n_WV": 4.0, "n_WY": 6.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q327.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
