"""Reprint the figures of question q506 of chain 920 from q506.csv alone.

Does Sweden make more electricity than it uses, and how much does it sell abroad?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q506.py [q506.csv]
"""
import csv, os, sys

SPEC = [["val", "exports_mwh_2024", "exports_2024"], ["val", "imports_mwh_2024", "imports_2024"], ["diff", "net_exports_mwh_2024", "exports_mwh_2024", "imports_mwh_2024"], ["sum", "supply_2024", "scb_sum_of_supply_2024"], ["sum", "scb_import_2024", "scb_import_2024"], ["diff", "generation_mwh_2024", "supply_2024", "scb_import_2024"], ["share", "net_exports_share_pct_2024", "net_exports_mwh_2024", "generation_mwh_2024"], ["val", "exports_mwh_2014", "exports_2014"], ["val", "imports_mwh_2014", "imports_2014"], ["diff", "net_exports_mwh_2014", "exports_mwh_2014", "imports_mwh_2014"], ["sum", "supply_2014", "scb_sum_of_supply_2014"], ["sum", "scb_import_2014", "scb_import_2014"], ["diff", "generation_mwh_2014", "supply_2014", "scb_import_2014"], ["share", "net_exports_share_pct_2014", "net_exports_mwh_2014", "generation_mwh_2014"]]
EXPECTED = {"exports_mwh_2024": 42156540.0, "imports_mwh_2024": 8718170.0, "net_exports_mwh_2024": 33438370.0, "supply_2024": 175416000.0, "scb_import_2024": 5704000.0, "generation_mwh_2024": 169712000.0, "net_exports_share_pct_2024": 19.703008626378807, "exports_mwh_2014": 29475000.0, "imports_mwh_2014": 13852000.0, "net_exports_mwh_2014": 15623000.0, "supply_2014": 165043000.0, "scb_import_2014": 13851000.0, "generation_mwh_2014": 151192000.0, "net_exports_share_pct_2014": 10.333218688819516}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q506.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
