"""Reprint the figures of question q678 of chain 920 from q678.csv alone.

On a December day, at what hour does solar make the most of America's power, and how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q678.py [q678.csv]
"""
import csv, os, sys

SPEC = [["argmax", "isone_top_label", "isone_h"], ["max", "isone_top_mw", "isone_h"], ["val", "isone_share_pct", "isone_sh"], ["argmax", "miso_top_label", "miso_h"], ["max", "miso_top_mw", "miso_h"], ["val", "miso_share_pct", "miso_sh"], ["argmax", "nyiso_top_label", "nyiso_h"], ["max", "nyiso_top_mw", "nyiso_h"], ["val", "nyiso_share_pct", "nyiso_sh"], ["argmax", "pjm_top_label", "pjm_h"], ["max", "pjm_top_mw", "pjm_h"], ["val", "pjm_share_pct", "pjm_sh"], ["argmax", "spp_top_label", "spp_h"], ["max", "spp_top_mw", "spp_h"], ["val", "spp_share_pct", "spp_sh"]]
EXPECTED = {"isone_top_label": "12", "isone_top_mw": 339.5, "isone_share_pct": 0.6, "miso_top_label": "12", "miso_top_mw": 6558.6, "miso_share_pct": 2.25, "nyiso_top_label": "00", "nyiso_top_mw": 0.0, "nyiso_share_pct": 0.0, "pjm_top_label": "12", "pjm_top_mw": 4881.4, "pjm_share_pct": 1.24, "spp_top_label": "14", "spp_top_mw": 661.3, "spp_share_pct": 0.86}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q678.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
