"""Reprint the figures of question q577 of chain 920 from q577.csv alone.

Did Texas pay more or less in 2026 to keep power in reserve than in 2023?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q577.py [q577.csv]
"""
import csv, os, sys

SPEC = [["mean", "rrs_mean_2026", "RRS2026"], ["count", "rrs_days_2026", "RRS2026"], ["mean", "rrs_mean_2023", "RRS2023"], ["count", "rrs_days_2023", "RRS2023"], ["pct", "rrs_change_pct", "rrs_mean_2026", "rrs_mean_2023"], ["mean", "regup_mean_2026", "REGUP2026"], ["count", "regup_days_2026", "REGUP2026"], ["mean", "regup_mean_2023", "REGUP2023"], ["count", "regup_days_2023", "REGUP2023"], ["pct", "regup_change_pct", "regup_mean_2026", "regup_mean_2023"], ["mean", "regdn_mean_2026", "REGDN2026"], ["count", "regdn_days_2026", "REGDN2026"], ["mean", "regdn_mean_2023", "REGDN2023"], ["count", "regdn_days_2023", "REGDN2023"], ["pct", "regdn_change_pct", "regdn_mean_2026", "regdn_mean_2023"], ["mean", "nspin_mean_2026", "NSPIN2026"], ["count", "nspin_days_2026", "NSPIN2026"], ["mean", "nspin_mean_2023", "NSPIN2023"], ["count", "nspin_days_2023", "NSPIN2023"], ["pct", "nspin_change_pct", "nspin_mean_2026", "nspin_mean_2023"], ["mean", "ecrs_mean_2026", "ECRS2026"], ["count", "ecrs_days_2026", "ECRS2026"], ["mean", "ecrs_mean_2023", "ECRS2023"], ["count", "ecrs_days_2023", "ECRS2023"]]
EXPECTED = {"rrs_mean_2026": 1.5736983498349835, "rrs_days_2026": 303.0, "rrs_mean_2023": 24.516337293729375, "rrs_days_2023": 303.0, "rrs_change_pct": -93.58102178567475, "regup_mean_2026": 2.058222442244224, "regup_days_2026": 303.0, "regup_mean_2023": 31.063529702970296, "regup_days_2023": 303.0, "regup_change_pct": -93.37415141831929, "regdn_mean_2026": 1.3196369636963696, "regdn_days_2026": 303.0, "regdn_mean_2023": 15.867741254125411, "regdn_days_2023": 303.0, "regdn_change_pct": -91.68352355535619, "nspin_mean_2026": 4.166903630363036, "nspin_days_2026": 303.0, "nspin_mean_2023": 21.807913531353137, "nspin_days_2023": 303.0, "nspin_change_pct": -80.89269922878088, "ecrs_mean_2026": 1.942397689768977, "ecrs_days_2026": 303.0, "ecrs_mean_2023": 80.60496643356643, "ecrs_days_2023": 143.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q577.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
