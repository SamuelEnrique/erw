"""Reprint the figures of question q394 of chain 920 from q394.csv alone.

Does Europe have more public chargers for electric cars than America?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q394.py [q394.csv]
"""
import csv, os, sys

SPEC = [["val", "nl_2025", "eu25_NL"], ["val", "fr_2025", "eu25_FR"], ["val", "us_ports_2025", "us2025"], ["val", "us_ports_2024", "us2024"], ["sum", "europe_reporting_2024", "eu2024"], ["count", "n_reporting_2024", "eu2024"], ["share", "nl_over_us_2025", "nl_2025", "us_ports_2025"], ["ratio", "europe_over_us_2024", "europe_reporting_2024", "us_ports_2024"]]
EXPECTED = {"nl_2025": 209513.0, "fr_2025": 185501.0, "us_ports_2025": 271488.0, "us_ports_2024": 229320.0, "europe_reporting_2024": 970474.0, "n_reporting_2024": 30.0, "nl_over_us_2025": 77.17210337105139, "europe_over_us_2024": 4.231964067678353}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q394.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
