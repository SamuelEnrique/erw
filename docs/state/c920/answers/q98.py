"""Reprint the figures of question q98 of chain 920 from q98.csv alone.

Which grid area's demand grew most from 2025 to 2026, of the large ones?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q98.py [q98.csv]
"""
import csv, os, sys

SPEC = [["sum", "BPAT_26_mwh", "BPAT_26"], ["sum", "BPAT_25_mwh", "BPAT_25"], ["pct", "BPAT_pct", "BPAT_26_mwh", "BPAT_25_mwh"], ["sum", "CISO_26_mwh", "CISO_26"], ["sum", "CISO_25_mwh", "CISO_25"], ["pct", "CISO_pct", "CISO_26_mwh", "CISO_25_mwh"], ["sum", "CPLE_26_mwh", "CPLE_26"], ["sum", "CPLE_25_mwh", "CPLE_25"], ["pct", "CPLE_pct", "CPLE_26_mwh", "CPLE_25_mwh"], ["sum", "DUK_26_mwh", "DUK_26"], ["sum", "DUK_25_mwh", "DUK_25"], ["pct", "DUK_pct", "DUK_26_mwh", "DUK_25_mwh"], ["sum", "ERCO_26_mwh", "ERCO_26"], ["sum", "ERCO_25_mwh", "ERCO_25"], ["pct", "ERCO_pct", "ERCO_26_mwh", "ERCO_25_mwh"], ["sum", "FPC_26_mwh", "FPC_26"], ["sum", "FPC_25_mwh", "FPC_25"], ["pct", "FPC_pct", "FPC_26_mwh", "FPC_25_mwh"], ["sum", "FPL_26_mwh", "FPL_26"], ["sum", "FPL_25_mwh", "FPL_25"], ["pct", "FPL_pct", "FPL_26_mwh", "FPL_25_mwh"], ["sum", "ISNE_26_mwh", "ISNE_26"], ["sum", "ISNE_25_mwh", "ISNE_25"], ["pct", "ISNE_pct", "ISNE_26_mwh", "ISNE_25_mwh"], ["sum", "MISO_26_mwh", "MISO_26"], ["sum", "MISO_25_mwh", "MISO_25"], ["pct", "MISO_pct", "MISO_26_mwh", "MISO_25_mwh"], ["sum", "NYIS_26_mwh", "NYIS_26"], ["sum", "NYIS_25_mwh", "NYIS_25"], ["pct", "NYIS_pct", "NYIS_26_mwh", "NYIS_25_mwh"], ["sum", "PACE_26_mwh", "PACE_26"], ["sum", "PACE_25_mwh", "PACE_25"], ["pct", "PACE_pct", "PACE_26_mwh", "PACE_25_mwh"], ["sum", "PJM_26_mwh", "PJM_26"], ["sum", "PJM_25_mwh", "PJM_25"], ["pct", "PJM_pct", "PJM_26_mwh", "PJM_25_mwh"], ["sum", "SOCO_26_mwh", "SOCO_26"], ["sum", "SOCO_25_mwh", "SOCO_25"], ["pct", "SOCO_pct", "SOCO_26_mwh", "SOCO_25_mwh"], ["sum", "SWPP_26_mwh", "SWPP_26"], ["sum", "SWPP_25_mwh", "SWPP_25"], ["pct", "SWPP_pct", "SWPP_26_mwh", "SWPP_25_mwh"], ["sum", "TVA_26_mwh", "TVA_26"], ["sum", "TVA_25_mwh", "TVA_25"], ["pct", "TVA_pct", "TVA_26_mwh", "TVA_25_mwh"], ["sum", "US48_26_mwh", "US48_26"], ["sum", "US48_25_mwh", "US48_25"], ["pct", "US48_pct", "US48_26_mwh", "US48_25_mwh"]]
EXPECTED = {"BPAT_26_mwh": 60031349.0, "BPAT_25_mwh": 57213012.0, "BPAT_pct": 4.926041998977437, "CISO_26_mwh": 223736080.0, "CISO_25_mwh": 211656446.0, "CISO_pct": 5.707189281634251, "CPLE_26_mwh": 60497138.0, "CPLE_25_mwh": 59590935.0, "CPLE_pct": 1.5207061275343214, "DUK_26_mwh": 105844384.0, "DUK_25_mwh": 103621670.0, "DUK_pct": 2.145028158685336, "ERCO_26_mwh": 484624848.0, "ERCO_25_mwh": 463522529.0, "ERCO_pct": 4.55259834846129, "FPC_26_mwh": 56714508.0, "FPC_25_mwh": 55339604.0, "FPC_pct": 2.4844847100821355, "FPL_26_mwh": 143191241.0, "FPL_25_mwh": 139458995.0, "FPL_pct": 2.6762318199697432, "ISNE_26_mwh": 109116601.0, "ISNE_25_mwh": 107858816.0, "ISNE_pct": 1.1661401882994804, "MISO_26_mwh": 640577804.0, "MISO_25_mwh": 628227993.0, "MISO_pct": 1.9658167317609498, "NYIS_26_mwh": 140757918.0, "NYIS_25_mwh": 142294249.0, "NYIS_pct": -1.0796859400832193, "PACE_26_mwh": 50723442.0, "PACE_25_mwh": 50507201.0, "PACE_pct": 0.4281389499291466, "PJM_26_mwh": 813741848.0, "PJM_25_mwh": 792161042.0, "PJM_pct": 2.724295295501289, "SOCO_26_mwh": 231101808.0, "SOCO_25_mwh": 226126434.0, "SOCO_pct": 2.2002620003285456, "SWPP_26_mwh": 294025802.0, "SWPP_25_mwh": 283044293.0, "SWPP_pct": 3.8797846385123957, "TVA_26_mwh": 163907999.0, "TVA_25_mwh": 161105199.0, "TVA_pct": 1.7397328065123396, "US48_26_mwh": 4161358861.0, "US48_25_mwh": 4056845698.0, "US48_pct": 2.576217356541921}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q98.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
