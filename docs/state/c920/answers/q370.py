"""Reprint the figures of question q370 of chain 920 from q370.csv alone.

How much did the federal government collect from oil, gas and coal on public land and offshore in 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q370.py [q370.csv]
"""
import csv, os, sys

SPEC = [["sum", "usd_2024", "y2024"], ["sum", "usd_2025", "y2025"], ["sum", "ytd_2025", "ytd2025"], ["sum", "ytd_2026", "ytd2026"], ["sum", "ytd_2025_bonus", "rt2025_bonus"], ["sum", "ytd_2026_bonus", "rt2026_bonus"], ["sum", "ytd_2025_civil", "rt2025_civil"], ["sum", "ytd_2026_civil", "rt2026_civil"], ["sum", "ytd_2025_inspection", "rt2025_inspection"], ["sum", "ytd_2026_inspection", "rt2026_inspection"], ["sum", "ytd_2025_other", "rt2025_other"], ["sum", "ytd_2026_other", "rt2026_other"], ["sum", "ytd_2025_rents", "rt2025_rents"], ["sum", "ytd_2026_rents", "rt2026_rents"], ["sum", "ytd_2025_royalties", "rt2025_royalties"], ["sum", "ytd_2026_royalties", "rt2026_royalties"], ["sum", "usd_2025_carbon", "c2025_carbon"], ["sum", "usd_2025_clay", "c2025_clay"], ["sum", "usd_2025_coal", "c2025_coal"], ["sum", "usd_2025_copper", "c2025_copper"], ["sum", "usd_2025_gas", "c2025_gas"], ["sum", "usd_2025_geothermal", "c2025_geothermal"], ["sum", "usd_2025_gilsonite", "c2025_gilsonite"], ["sum", "usd_2025_gold", "c2025_gold"], ["sum", "usd_2025_hardrock", "c2025_hardrock"], ["sum", "usd_2025_lead", "c2025_lead"], ["sum", "usd_2025_mine", "c2025_mine"], ["sum", "usd_2025_natural", "c2025_natural"], ["sum", "usd_2025_not", "c2025_not"], ["sum", "usd_2025_oil", "c2025_oil"], ["sum", "usd_2025_phosphate", "c2025_phosphate"], ["sum", "usd_2025_potassium", "c2025_potassium"], ["sum", "usd_2025_quartz", "c2025_quartz"], ["sum", "usd_2025_soda", "c2025_soda"], ["sum", "usd_2025_sodium", "c2025_sodium"], ["sum", "usd_2025_sulfur", "c2025_sulfur"], ["sum", "usd_2025_wind", "c2025_wind"], ["sum", "usd_2025_zinc", "c2025_zinc"], ["pct", "usd_2025_vs_2024", "usd_2025", "usd_2024"], ["pct", "ytd_2026_vs_2025", "ytd_2026", "ytd_2025"]]
EXPECTED = {"usd_2024": 14605027217.630001, "usd_2025": 13654047137.41, "ytd_2025": 9061864217.55, "ytd_2026": 16583759572.92, "ytd_2025_bonus": 133640758.23, "ytd_2026_bonus": 4997788405.8, "ytd_2025_civil": 3055675.88, "ytd_2026_civil": 1144168.22, "ytd_2025_inspection": 17391794.68, "ytd_2026_inspection": 15497378.82, "ytd_2025_other": 95429891.38, "ytd_2026_other": 196516594.47, "ytd_2025_rents": 89706711.13, "ytd_2026_rents": 89904058.54, "ytd_2025_royalties": 8722639386.25, "ytd_2026_royalties": 11282908967.07, "usd_2025_carbon": 31154121.95, "usd_2025_clay": 691.39, "usd_2025_coal": 347152055.72, "usd_2025_copper": 1489730.67, "usd_2025_gas": 1024858434.24, "usd_2025_geothermal": 37863687.93, "usd_2025_gilsonite": 1583330.68, "usd_2025_gold": 0.0, "usd_2025_hardrock": 87773.75, "usd_2025_lead": 4335238.27, "usd_2025_mine": 37470.75, "usd_2025_natural": 918887109.09, "usd_2025_not": 33631341.12, "usd_2025_oil": 11157275666.44, "usd_2025_phosphate": 15625874.73, "usd_2025_potassium": 16568142.75, "usd_2025_quartz": 57.6, "usd_2025_soda": 20616449.93, "usd_2025_sodium": 12298918.9, "usd_2025_sulfur": 1011054.9299999999, "usd_2025_wind": 28572570.19, "usd_2025_zinc": 997416.38, "usd_2025_vs_2024": -6.5113201505852425, "ytd_2026_vs_2025": 83.0060479255741}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q370.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
