"""Reprint the figures of question q297 of chain 920 from q297.csv alone.

In how many states does a business pay more for a kilowatt-hour than a home?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q297.py [q297.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_RES_US", "s_RES_US"], ["mean", "accts_RES_US", "c_RES_US"], ["ratio", "mwh_acct_RES_US", "mwh_RES_US", "accts_RES_US"], ["sum", "mwh_COM_US", "s_COM_US"], ["mean", "accts_COM_US", "c_COM_US"], ["ratio", "mwh_acct_COM_US", "mwh_COM_US", "accts_COM_US"], ["ratio", "use_com_over_res", "mwh_acct_COM_US", "mwh_acct_RES_US"]]
EXPECTED = {"mwh_RES_US": 1519150969.1, "accts_RES_US": 144800862.0, "mwh_acct_RES_US": 10.491311640810535, "mwh_COM_US": 1503309990.85, "accts_COM_US": 19555109.833333332, "mwh_acct_COM_US": 76.87555854518808, "use_com_over_res": 7.327545036994903}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q297.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
