"""Reprint the figures of question q18 of chain 920 from q18.csv alone.

Which state added the most grid batteries this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q18.py [q18.csv]
"""
import csv, os, sys

SPEC = [["sum", "add26_AZ", "add26_AZ"], ["sum", "add26_CA", "add26_CA"], ["sum", "add26_CO", "add26_CO"], ["sum", "add26_FL", "add26_FL"], ["sum", "add26_GA", "add26_GA"], ["sum", "add26_IA", "add26_IA"], ["sum", "add26_ID", "add26_ID"], ["sum", "add26_IL", "add26_IL"], ["sum", "add26_IN", "add26_IN"], ["sum", "add26_MA", "add26_MA"], ["sum", "add26_MS", "add26_MS"], ["sum", "add26_NC", "add26_NC"], ["sum", "add26_NE", "add26_NE"], ["sum", "add26_NJ", "add26_NJ"], ["sum", "add26_NM", "add26_NM"], ["sum", "add26_NV", "add26_NV"], ["sum", "add26_NY", "add26_NY"], ["sum", "add26_OH", "add26_OH"], ["sum", "add26_TX", "add26_TX"], ["sum", "add26_UT", "add26_UT"], ["sum", "add26_VA", "add26_VA"], ["sum", "add26_WI", "add26_WI"], ["sum", "fleet_TX", "fleet_TX"], ["sum", "fleet_CA", "fleet_CA"], ["sum", "fleet25_TX", "fleet25_TX"], ["sum", "fleet25_CA", "fleet25_CA"], ["ratio", "tx_over_ca_added", "add26_TX", "add26_CA"]]
EXPECTED = {"add26_AZ": 1937.0, "add26_CA": 1565.8, "add26_CO": 200.0, "add26_FL": 20.0, "add26_GA": 775.0, "add26_IA": 99.0, "add26_ID": 200.0, "add26_IL": 2.0, "add26_IN": 250.0, "add26_MA": 250.0, "add26_MS": 50.0, "add26_NC": 82.3, "add26_NE": 3.0, "add26_NJ": 23.2, "add26_NM": 476.0, "add26_NV": 400.0, "add26_NY": 13.5, "add26_OH": 15.6, "add26_TX": 5695.6, "add26_UT": 870.0, "add26_VA": 150.0, "add26_WI": 21.0, "fleet_TX": 19809.9, "fleet_CA": 20211.2, "fleet25_TX": 14114.3, "fleet25_CA": 18645.4, "tx_over_ca_added": 3.637501596627922}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q18.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
