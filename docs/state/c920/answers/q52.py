"""Reprint the figures of question q52 of chain 920 from q52.csv alone.

Are there more public places to charge an electric car than a year ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q52.py [q52.csv]
"""
import csv, os, sys

SPEC = [["sum", "ev_ports_2024", "ev_ports_2024"], ["sum", "ev_ports_2025", "ev_ports_2025"], ["pct", "ev_ports_pct", "ev_ports_2025", "ev_ports_2024"], ["sum", "ev_ports_dc_fast_2024", "ev_ports_dc_fast_2024"], ["sum", "ev_ports_dc_fast_2025", "ev_ports_dc_fast_2025"], ["pct", "ev_ports_dc_fast_pct", "ev_ports_dc_fast_2025", "ev_ports_dc_fast_2024"], ["sum", "ev_locations_2024", "ev_locations_2024"], ["sum", "ev_locations_2025", "ev_locations_2025"], ["pct", "ev_locations_pct", "ev_locations_2025", "ev_locations_2024"]]
EXPECTED = {"ev_ports_2024": 458640.0, "ev_ports_2025": 542976.0, "ev_ports_pct": 18.38827838827839, "ev_ports_dc_fast_2024": 102786.0, "ev_ports_dc_fast_2025": 137198.0, "ev_ports_dc_fast_pct": 33.47926760453759, "ev_locations_2024": 159526.0, "ev_locations_2025": 171384.0, "ev_locations_pct": 7.433271065531644}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q52.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
