"""Reprint the figures of question q22 of chain 920 from q22.csv alone.

Did the grid throw away more wind and solar power this year than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q22.py [q22.csv]
"""
import csv, os, sys

SPEC = [["sum", "ca2024", "ca2024"], ["sum", "ca2025", "ca2025"], ["sum", "ca2026", "ca2026"], ["pct", "ca_pct", "ca2026", "ca2025"], ["sum", "cur25", "share_curtailed_mwh_2025"], ["sum", "out25", "share_output_mwh_2025"], ["sum", "cur26", "share_curtailed_mwh_2026"], ["sum", "out26", "share_output_mwh_2026"], ["share", "ca_share25", "cur25", "out25"], ["share", "ca_share26", "cur26", "out26"], ["sum", "spp2025", "spp2025"], ["sum", "spp2026", "spp2026"], ["pct", "spp_pct", "spp2026", "spp2025"]]
EXPECTED = {"ca2024": 3400979.879, "ca2025": 3736342.195, "ca2026": 5599121.615999999, "ca_pct": 49.85569639453218, "cur25": 3709151.781, "out25": 71104185.558, "cur26": 5288355.035, "out26": 75853907.836, "ca_share25": 5.216502730313152, "ca_share26": 6.9717634672608995, "spp2025": 12377069.378, "spp2026": 12108313.939, "spp_pct": -2.1713980167042513}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q22.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
