"""Reprint the figures of question q103 of chain 920 from q103.csv alone.

Are more of the country's nuclear reactors switched off in the weeks around Christmas than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q103.py [q103.csv]
"""
import csv, os, sys

SPEC = [["mean", "out_hol24_mw", "out_hol24"], ["mean", "cap_hol24_mw", "cap_hol24"], ["share", "out_hol24_pct", "out_hol24_mw", "cap_hol24_mw"], ["count", "days_hol24", "out_hol24"], ["mean", "out_hol25_mw", "out_hol25"], ["mean", "cap_hol25_mw", "cap_hol25"], ["share", "out_hol25_pct", "out_hol25_mw", "cap_hol25_mw"], ["count", "days_hol25", "out_hol25"], ["mean", "out_sum25_mw", "out_sum25"], ["mean", "cap_sum25_mw", "cap_sum25"], ["share", "out_sum25_pct", "out_sum25_mw", "cap_sum25_mw"], ["count", "days_sum25", "out_sum25"], ["mean", "out_sum26_mw", "out_sum26"], ["mean", "cap_sum26_mw", "cap_sum26"], ["share", "out_sum26_pct", "out_sum26_mw", "cap_sum26_mw"], ["count", "days_sum26", "out_sum26"], ["mean", "out_spr26_mw", "out_spr26"], ["mean", "cap_spr26_mw", "cap_spr26"], ["share", "out_spr26_pct", "out_spr26_mw", "cap_spr26_mw"], ["count", "days_spr26", "out_spr26"]]
EXPECTED = {"out_hol24_mw": 2275.169, "cap_hol24_mw": 99141.65294117648, "out_hol24_pct": 2.2948669227352116, "days_hol24": 17.0, "out_hol25_mw": 2322.3962352941176, "cap_hol25_mw": 100056.7, "out_hol25_pct": 2.321080182830453, "days_hol25": 17.0, "out_sum25_mw": 1606.557870967742, "cap_sum25_mw": 96852.0, "out_sum25_pct": 1.65877614398024, "days_sum25": 62.0, "out_sum26_mw": 2008.2970806451613, "cap_sum26_mw": 97620.5, "out_sum26_pct": 2.057249328414791, "days_sum26": 62.0, "out_spr26_mw": 17669.663147540985, "cap_spr26_mw": 98858.56885245902, "out_spr26_pct": 17.87367888555213, "days_spr26": 61.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q103.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
