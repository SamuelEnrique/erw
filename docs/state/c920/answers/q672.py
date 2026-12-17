"""Reprint the figures of question q672 of chain 920 from q672.csv alone.

Which American grid's prices were pulled apart the most by crowded lines in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q672.py [q672.csv]
"""
import csv, os, sys

SPEC = [["mean", "share_DLAP_PGAE-APND", "share_DLAP_PGAE-APND"], ["mean", "share_DLAP_SCE-APND", "share_DLAP_SCE-APND"], ["mean", "share_DLAP_SDGE-APND", "share_DLAP_SDGE-APND"], ["mean", "share_DLAP_VEA-APND", "share_DLAP_VEA-APND"], ["mean", "share_TH_NP15_GEN-APND", "share_TH_NP15_GEN-APND"], ["mean", "share_TH_SP15_GEN-APND", "share_TH_SP15_GEN-APND"], ["mean", "share_TH_ZP26_GEN-APND", "share_TH_ZP26_GEN-APND"], ["mean", "share_SPPNORTH_HUB", "share_SPPNORTH_HUB"], ["mean", "share_SPPSOUTH_HUB", "share_SPPSOUTH_HUB"]]
EXPECTED = {"share_DLAP_PGAE-APND": 6.405308333333333, "share_DLAP_SCE-APND": -9.087208333333333, "share_DLAP_SDGE-APND": 5.178058333333333, "share_DLAP_VEA-APND": -13.289516666666666, "share_TH_NP15_GEN-APND": 2.5116, "share_TH_SP15_GEN-APND": -17.69465, "share_TH_ZP26_GEN-APND": -13.905183333333333, "share_SPPNORTH_HUB": 4.209583333333334, "share_SPPSOUTH_HUB": -22.059725}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q672.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
