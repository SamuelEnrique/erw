"""Reprint the figures of question q176 of chain 920 from q176.csv alone.

Did wind and sun together make more electricity than nuclear this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q176.py [q176.csv]
"""
import csv, os, sys

SPEC = [["sum", "NUC25", "NUC25"], ["sum", "WND25", "WND25"], ["sum", "SUN25", "SUN25"], ["sum", "DPV25", "DPV25"], ["sum", "NUC26", "NUC26"], ["sum", "WND26", "WND26"], ["sum", "SUN26", "SUN26"], ["sum", "DPV26", "DPV26"], ["sum", "WS25", "WS25"], ["sum", "WS26", "WS26"], ["sum", "WSD25", "WSD25"], ["sum", "WSD26", "WSD26"], ["pct", "ws_over_nuc25", "WS25", "NUC25"], ["pct", "wsd_over_nuc25", "WSD25", "NUC25"], ["pct", "ws_over_nuc26", "WS26", "NUC26"], ["pct", "wsd_over_nuc26", "WSD26", "NUC26"]]
EXPECTED = {"NUC25": 589437167.0, "WND25": 335423644.5, "SUN25": 241315773.67, "DPV25": 74002943.62, "NUC26": 595750466.0, "WND26": 367014437.03, "SUN26": 288377155.65999997, "DPV26": 83051073.52, "WS25": 576739418.17, "WS26": 655391592.69, "WSD25": 650742361.79, "WSD26": 738442666.21, "ws_over_nuc25": -2.1542158419745605, "wsd_over_nuc25": 10.400632708999158, "ws_over_nuc26": 10.011091907396018, "wsd_over_nuc26": 23.951672445691386}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q176.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
