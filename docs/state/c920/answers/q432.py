"""Reprint the figures of question q432 of chain 920 from q432.csv alone.

Where does America's liquefied natural gas go: how much to Europe, and how much to Asia?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q432.py [q432.csv]
"""
import csv, os, sys

SPEC = [["sum", "mmcf_eu_2025", "eu2025"], ["sum", "mmcf_asia_2025", "asia2025"], ["sum", "mmcf_other_2025", "other2025"], ["sum", "mmcf_all_2025", "all2025"], ["share", "share_eu_2025", "mmcf_eu_2025", "mmcf_all_2025"], ["share", "share_asia_2025", "mmcf_asia_2025", "mmcf_all_2025"], ["sum", "mmcf_total_series_2025", "tot2025"], ["sum", "mmcf_eu_2025_jul", "eu2025_jul"], ["sum", "mmcf_asia_2025_jul", "asia2025_jul"], ["sum", "mmcf_other_2025_jul", "other2025_jul"], ["sum", "mmcf_all_2025_jul", "all2025_jul"], ["share", "share_eu_2025_jul", "mmcf_eu_2025_jul", "mmcf_all_2025_jul"], ["share", "share_asia_2025_jul", "mmcf_asia_2025_jul", "mmcf_all_2025_jul"], ["sum", "mmcf_total_series_2025_jul", "tot2025_jul"], ["sum", "mmcf_eu_2026_jul", "eu2026_jul"], ["sum", "mmcf_asia_2026_jul", "asia2026_jul"], ["sum", "mmcf_other_2026_jul", "other2026_jul"], ["sum", "mmcf_all_2026_jul", "all2026_jul"], ["share", "share_eu_2026_jul", "mmcf_eu_2026_jul", "mmcf_all_2026_jul"], ["share", "share_asia_2026_jul", "mmcf_asia_2026_jul", "mmcf_all_2026_jul"], ["sum", "mmcf_total_series_2026_jul", "tot2026_jul"], ["sum", "mmcf_top_country_2025", "topc"]]
EXPECTED = {"mmcf_eu_2025": 3767490.0, "mmcf_asia_2025": 964581.0, "mmcf_other_2025": 776740.0, "mmcf_all_2025": 5508811.0, "share_eu_2025": 68.39025699012001, "share_asia_2025": 17.509785686965845, "mmcf_total_series_2025": 5508820.0, "mmcf_eu_2025_jul": 2084940.0, "mmcf_asia_2025_jul": 543662.0, "mmcf_other_2025_jul": 379546.0, "mmcf_all_2025_jul": 3008148.0, "share_eu_2025_jul": 69.3097547062179, "share_asia_2025_jul": 18.072980451759687, "mmcf_total_series_2025_jul": 3008156.0, "mmcf_eu_2026_jul": 2062934.0, "mmcf_asia_2026_jul": 1027666.0, "mmcf_other_2026_jul": 592320.0, "mmcf_all_2026_jul": 3682920.0, "share_eu_2026_jul": 56.01354360127291, "share_asia_2026_jul": 27.903565648995905, "mmcf_total_series_2026_jul": 3686398.0, "mmcf_top_country_2025": 645839.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q432.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
