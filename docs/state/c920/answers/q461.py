"""Reprint the figures of question q461 of chain 920 from q461.csv alone.

How much more electricity does the country use for each degree colder on a winter day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q461.py [q461.csv]
"""
import csv, os, sys

SPEC = [["val", "ciso_base_mw_2025", "ciso_base_mw_2025"], ["val", "ciso_base_mw_2026", "ciso_base_mw_2026"], ["val", "ciso_expected_mw_2025", "ciso_expected_mw_2025"], ["val", "ciso_expected_mw_2026", "ciso_expected_mw_2026"], ["val", "ciso_growth_pct_2025", "ciso_growth_pct_2025"], ["val", "ciso_growth_pct_2026", "ciso_growth_pct_2026"], ["val", "ciso_mw_2025", "ciso_mw_2025"], ["val", "ciso_mw_2026", "ciso_mw_2026"], ["val", "ciso_uncertainty_pct_2025", "ciso_uncertainty_pct_2025"], ["val", "ciso_uncertainty_pct_2026", "ciso_uncertainty_pct_2026"], ["val", "ciso_unexplained_pct_2025", "ciso_unexplained_pct_2025"], ["val", "ciso_unexplained_pct_2026", "ciso_unexplained_pct_2026"], ["val", "ciso_weather_pct_2025", "ciso_weather_pct_2025"], ["val", "ciso_weather_pct_2026", "ciso_weather_pct_2026"], ["val", "erco_base_mw_2025", "erco_base_mw_2025"], ["val", "erco_base_mw_2026", "erco_base_mw_2026"], ["val", "erco_expected_mw_2025", "erco_expected_mw_2025"], ["val", "erco_expected_mw_2026", "erco_expected_mw_2026"], ["val", "erco_growth_pct_2025", "erco_growth_pct_2025"], ["val", "erco_growth_pct_2026", "erco_growth_pct_2026"], ["val", "erco_mw_2025", "erco_mw_2025"], ["val", "erco_mw_2026", "erco_mw_2026"], ["val", "erco_uncertainty_pct_2025", "erco_uncertainty_pct_2025"], ["val", "erco_uncertainty_pct_2026", "erco_uncertainty_pct_2026"], ["val", "erco_unexplained_pct_2025", "erco_unexplained_pct_2025"], ["val", "erco_unexplained_pct_2026", "erco_unexplained_pct_2026"], ["val", "erco_weather_pct_2025", "erco_weather_pct_2025"], ["val", "erco_weather_pct_2026", "erco_weather_pct_2026"], ["val", "isne_base_mw_2025", "isne_base_mw_2025"], ["val", "isne_expected_mw_2025", "isne_expected_mw_2025"], ["val", "isne_growth_pct_2025", "isne_growth_pct_2025"], ["val", "isne_mw_2025", "isne_mw_2025"], ["val", "isne_uncertainty_pct_2025", "isne_uncertainty_pct_2025"], ["val", "isne_unexplained_pct_2025", "isne_unexplained_pct_2025"], ["val", "isne_weather_pct_2025", "isne_weather_pct_2025"], ["val", "miso_base_mw_2025", "miso_base_mw_2025"], ["val", "miso_base_mw_2026", "miso_base_mw_2026"], ["val", "miso_expected_mw_2025", "miso_expected_mw_2025"], ["val", "miso_expected_mw_2026", "miso_expected_mw_2026"], ["val", "miso_growth_pct_2025", "miso_growth_pct_2025"], ["val", "miso_growth_pct_2026", "miso_growth_pct_2026"], ["val", "miso_mw_2025", "miso_mw_2025"], ["val", "miso_mw_2026", "miso_mw_2026"], ["val", "miso_uncertainty_pct_2025", "miso_uncertainty_pct_2025"], ["val", "miso_uncertainty_pct_2026", "miso_uncertainty_pct_2026"], ["val", "miso_unexplained_pct_2025", "miso_unexplained_pct_2025"], ["val", "miso_unexplained_pct_2026", "miso_unexplained_pct_2026"], ["val", "miso_weather_pct_2025", "miso_weather_pct_2025"], ["val", "miso_weather_pct_2026", "miso_weather_pct_2026"], ["val", "nyis_base_mw_2025", "nyis_base_mw_2025"], ["val", "nyis_base_mw_2026", "nyis_base_mw_2026"], ["val", "nyis_expected_mw_2025", "nyis_expected_mw_2025"], ["val", "nyis_expected_mw_2026", "nyis_expected_mw_2026"], ["val", "nyis_growth_pct_2025", "nyis_growth_pct_2025"], ["val", "nyis_growth_pct_2026", "nyis_growth_pct_2026"], ["val", "nyis_mw_2025", "nyis_mw_2025"], ["val", "nyis_mw_2026", "nyis_mw_2026"], ["val", "nyis_uncertainty_pct_2025", "nyis_uncertainty_pct_2025"], ["val", "nyis_uncertainty_pct_2026", "nyis_uncertainty_pct_2026"], ["val", "nyis_unexplained_pct_2025", "nyis_unexplained_pct_2025"], ["val", "nyis_unexplained_pct_2026", "nyis_unexplained_pct_2026"], ["val", "nyis_weather_pct_2025", "nyis_weather_pct_2025"], ["val", "nyis_weather_pct_2026", "nyis_weather_pct_2026"], ["val", "pjm_base_mw_2025", "pjm_base_mw_2025"], ["val", "pjm_base_mw_2026", "pjm_base_mw_2026"], ["val", "pjm_expected_mw_2025", "pjm_expected_mw_2025"], ["val", "pjm_expected_mw_2026", "pjm_expected_mw_2026"], ["val", "pjm_growth_pct_2025", "pjm_growth_pct_2025"], ["val", "pjm_growth_pct_2026", "pjm_growth_pct_2026"], ["val", "pjm_mw_2025", "pjm_mw_2025"], ["val", "pjm_mw_2026", "pjm_mw_2026"], ["val", "pjm_uncertainty_pct_2025", "pjm_uncertainty_pct_2025"], ["val", "pjm_uncertainty_pct_2026", "pjm_uncertainty_pct_2026"], ["val", "pjm_unexplained_pct_2025", "pjm_unexplained_pct_2025"], ["val", "pjm_unexplained_pct_2026", "pjm_unexplained_pct_2026"], ["val", "pjm_weather_pct_2025", "pjm_weather_pct_2025"], ["val", "pjm_weather_pct_2026", "pjm_weather_pct_2026"], ["val", "swpp_base_mw_2025", "swpp_base_mw_2025"], ["val", "swpp_base_mw_2026", "swpp_base_mw_2026"], ["val", "swpp_expected_mw_2025", "swpp_expected_mw_2025"], ["val", "swpp_expected_mw_2026", "swpp_expected_mw_2026"], ["val", "swpp_growth_pct_2025", "swpp_growth_pct_2025"], ["val", "swpp_growth_pct_2026", "swpp_growth_pct_2026"], ["val", "swpp_mw_2025", "swpp_mw_2025"], ["val", "swpp_mw_2026", "swpp_mw_2026"], ["val", "swpp_uncertainty_pct_2025", "swpp_uncertainty_pct_2025"], ["val", "swpp_uncertainty_pct_2026", "swpp_uncertainty_pct_2026"], ["val", "swpp_unexplained_pct_2025", "swpp_unexplained_pct_2025"], ["val", "swpp_unexplained_pct_2026", "swpp_unexplained_pct_2026"], ["val", "swpp_weather_pct_2025", "swpp_weather_pct_2025"], ["val", "swpp_weather_pct_2026", "swpp_weather_pct_2026"]]
EXPECTED = {"ciso_base_mw_2025": 29960.0, "ciso_base_mw_2026": 29960.0, "ciso_expected_mw_2025": 32661.5, "ciso_expected_mw_2026": 34754.2, "ciso_growth_pct_2025": 0.003, "ciso_growth_pct_2026": 2.777, "ciso_mw_2025": 29961.0, "ciso_mw_2026": 30792.0, "ciso_uncertainty_pct_2025": 6.971, "ciso_uncertainty_pct_2026": 6.971, "ciso_unexplained_pct_2025": 4.477, "ciso_unexplained_pct_2026": 1.13, "ciso_weather_pct_2025": -4.474, "ciso_weather_pct_2026": 1.647, "erco_base_mw_2025": 62687.5, "erco_base_mw_2026": 62687.5, "erco_expected_mw_2025": 71724.1, "erco_expected_mw_2026": 71890.2, "erco_growth_pct_2025": 27.856, "erco_growth_pct_2026": 20.597, "erco_mw_2025": 80150.0, "erco_mw_2026": 75599.0, "erco_uncertainty_pct_2025": 37.843, "erco_uncertainty_pct_2026": 37.843, "erco_unexplained_pct_2025": 29.479, "erco_unexplained_pct_2026": 21.991, "erco_weather_pct_2025": -1.623, "erco_weather_pct_2026": -1.395, "isne_base_mw_2025": 18812.0, "isne_expected_mw_2025": 19479.3, "isne_growth_pct_2025": 4.093, "isne_mw_2025": 19582.0, "isne_uncertainty_pct_2025": 5.097, "isne_unexplained_pct_2025": 2.93, "isne_weather_pct_2025": 1.163, "miso_base_mw_2025": 95585.5, "miso_base_mw_2026": 95585.5, "miso_expected_mw_2025": 98716.8, "miso_expected_mw_2026": 101856.5, "miso_growth_pct_2025": 9.257, "miso_growth_pct_2026": 5.678, "miso_mw_2025": 104434.0, "miso_mw_2026": 101013.0, "miso_uncertainty_pct_2025": 5.438, "miso_uncertainty_pct_2026": 5.438, "miso_unexplained_pct_2025": 5.682, "miso_unexplained_pct_2026": -1.192, "miso_weather_pct_2025": 3.576, "miso_weather_pct_2026": 6.87, "nyis_base_mw_2025": 22897.0, "nyis_base_mw_2026": 22897.0, "nyis_expected_mw_2025": 24002.9, "nyis_expected_mw_2026": 24642.4, "nyis_growth_pct_2025": 2.725, "nyis_growth_pct_2026": 6.202, "nyis_mw_2025": 23521.0, "nyis_mw_2026": 24317.0, "nyis_uncertainty_pct_2025": 3.936, "nyis_uncertainty_pct_2026": 3.936, "nyis_unexplained_pct_2025": -2.203, "nyis_unexplained_pct_2026": -1.523, "nyis_weather_pct_2025": 4.929, "nyis_weather_pct_2026": 7.724, "pjm_base_mw_2025": 119706.5, "pjm_base_mw_2026": 119706.5, "pjm_expected_mw_2025": 136769.5, "pjm_expected_mw_2026": 131905.1, "pjm_growth_pct_2025": 20.645, "pjm_growth_pct_2026": 16.46, "pjm_mw_2025": 144420.0, "pjm_mw_2026": 139410.0, "pjm_uncertainty_pct_2025": 7.525, "pjm_uncertainty_pct_2026": 7.525, "pjm_unexplained_pct_2025": 7.256, "pjm_unexplained_pct_2026": 7.103, "pjm_weather_pct_2025": 13.389, "pjm_weather_pct_2026": 9.357, "swpp_base_mw_2025": 41245.5, "swpp_base_mw_2026": 41245.5, "swpp_expected_mw_2025": 42787.4, "swpp_expected_mw_2026": 41484.1, "swpp_growth_pct_2025": 16.245, "swpp_growth_pct_2026": 21.041, "swpp_mw_2025": 47946.0, "swpp_mw_2026": 49924.0, "swpp_uncertainty_pct_2025": 8.432, "swpp_uncertainty_pct_2026": 8.432, "swpp_unexplained_pct_2025": 14.648, "swpp_unexplained_pct_2026": 22.539, "swpp_weather_pct_2025": 1.597, "swpp_weather_pct_2026": -1.497}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q461.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
