"""Reprint the figures of question q484 of chain 920 from q484.csv alone.

How much of America's oil comes from one basin in Texas and New Mexico, the Permian?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q484.py [q484.csv]
"""
import csv, os, sys

SPEC = [["count", "months_2026", "us_2026"], ["mean", "permian_kbd_2026", "permian_2026"], ["mean", "us_kbd_2026", "us_2026"], ["share", "share_pct_2026", "permian_kbd_2026", "us_kbd_2026"], ["count", "months_2016", "us_2016"], ["mean", "permian_kbd_2016", "permian_2016"], ["mean", "us_kbd_2016", "us_2016"], ["share", "share_pct_2016", "permian_kbd_2016", "us_kbd_2016"], ["mean", "yr_permian_kbd_2015", "yrp_2015"], ["sum", "yrp_sum_2015", "yrp_2015"], ["sum", "yru_sum_2015", "yru_2015"], ["share", "yr_share_pct_2015", "yrp_sum_2015", "yru_sum_2015"], ["mean", "yr_permian_kbd_2016", "yrp_2016"], ["sum", "yrp_sum_2016", "yrp_2016"], ["sum", "yru_sum_2016", "yru_2016"], ["share", "yr_share_pct_2016", "yrp_sum_2016", "yru_sum_2016"], ["mean", "yr_permian_kbd_2017", "yrp_2017"], ["sum", "yrp_sum_2017", "yrp_2017"], ["sum", "yru_sum_2017", "yru_2017"], ["share", "yr_share_pct_2017", "yrp_sum_2017", "yru_sum_2017"], ["mean", "yr_permian_kbd_2018", "yrp_2018"], ["sum", "yrp_sum_2018", "yrp_2018"], ["sum", "yru_sum_2018", "yru_2018"], ["share", "yr_share_pct_2018", "yrp_sum_2018", "yru_sum_2018"], ["mean", "yr_permian_kbd_2019", "yrp_2019"], ["sum", "yrp_sum_2019", "yrp_2019"], ["sum", "yru_sum_2019", "yru_2019"], ["share", "yr_share_pct_2019", "yrp_sum_2019", "yru_sum_2019"], ["mean", "yr_permian_kbd_2020", "yrp_2020"], ["sum", "yrp_sum_2020", "yrp_2020"], ["sum", "yru_sum_2020", "yru_2020"], ["share", "yr_share_pct_2020", "yrp_sum_2020", "yru_sum_2020"], ["mean", "yr_permian_kbd_2021", "yrp_2021"], ["sum", "yrp_sum_2021", "yrp_2021"], ["sum", "yru_sum_2021", "yru_2021"], ["share", "yr_share_pct_2021", "yrp_sum_2021", "yru_sum_2021"], ["mean", "yr_permian_kbd_2022", "yrp_2022"], ["sum", "yrp_sum_2022", "yrp_2022"], ["sum", "yru_sum_2022", "yru_2022"], ["share", "yr_share_pct_2022", "yrp_sum_2022", "yru_sum_2022"], ["mean", "yr_permian_kbd_2023", "yrp_2023"], ["sum", "yrp_sum_2023", "yrp_2023"], ["sum", "yru_sum_2023", "yru_2023"], ["share", "yr_share_pct_2023", "yrp_sum_2023", "yru_sum_2023"], ["mean", "yr_permian_kbd_2024", "yrp_2024"], ["sum", "yrp_sum_2024", "yrp_2024"], ["sum", "yru_sum_2024", "yru_2024"], ["share", "yr_share_pct_2024", "yrp_sum_2024", "yru_sum_2024"], ["mean", "yr_permian_kbd_2025", "yrp_2025"], ["sum", "yrp_sum_2025", "yrp_2025"], ["sum", "yru_sum_2025", "yru_2025"], ["share", "yr_share_pct_2025", "yrp_sum_2025", "yru_sum_2025"], ["mean", "yr_permian_kbd_2026", "yrp_2026"], ["sum", "yrp_sum_2026", "yrp_2026"], ["sum", "yru_sum_2026", "yru_2026"], ["share", "yr_share_pct_2026", "yrp_sum_2026", "yru_sum_2026"], ["mean", "st_kbd_2016_AK", "st16_AK"], ["mean", "st_kbd_2026_AK", "st26_AK"], ["mean", "st_kbd_2016_AL", "st16_AL"], ["mean", "st_kbd_2026_AL", "st26_AL"], ["mean", "st_kbd_2016_AR", "st16_AR"], ["mean", "st_kbd_2026_AR", "st26_AR"], ["mean", "st_kbd_2016_AZ", "st16_AZ"], ["mean", "st_kbd_2026_AZ", "st26_AZ"], ["mean", "st_kbd_2016_CA", "st16_CA"], ["mean", "st_kbd_2026_CA", "st26_CA"], ["mean", "st_kbd_2016_CO", "st16_CO"], ["mean", "st_kbd_2026_CO", "st26_CO"], ["mean", "st_kbd_2016_FL", "st16_FL"], ["mean", "st_kbd_2026_FL", "st26_FL"], ["mean", "st_kbd_2016_ID", "st16_ID"], ["mean", "st_kbd_2026_ID", "st26_ID"], ["mean", "st_kbd_2016_IL", "st16_IL"], ["mean", "st_kbd_2026_IL", "st26_IL"], ["mean", "st_kbd_2016_IN", "st16_IN"], ["mean", "st_kbd_2026_IN", "st26_IN"], ["mean", "st_kbd_2016_KS", "st16_KS"], ["mean", "st_kbd_2026_KS", "st26_KS"], ["mean", "st_kbd_2016_KY", "st16_KY"], ["mean", "st_kbd_2026_KY", "st26_KY"], ["mean", "st_kbd_2016_LA", "st16_LA"], ["mean", "st_kbd_2026_LA", "st26_LA"], ["mean", "st_kbd_2016_MI", "st16_MI"], ["mean", "st_kbd_2026_MI", "st26_MI"], ["mean", "st_kbd_2016_MO", "st16_MO"], ["mean", "st_kbd_2026_MO", "st26_MO"], ["mean", "st_kbd_2016_MS", "st16_MS"], ["mean", "st_kbd_2026_MS", "st26_MS"], ["mean", "st_kbd_2016_MT", "st16_MT"], ["mean", "st_kbd_2026_MT", "st26_MT"], ["mean", "st_kbd_2016_ND", "st16_ND"], ["mean", "st_kbd_2026_ND", "st26_ND"], ["mean", "st_kbd_2016_NE", "st16_NE"], ["mean", "st_kbd_2026_NE", "st26_NE"], ["mean", "st_kbd_2016_NM", "st16_NM"], ["mean", "st_kbd_2026_NM", "st26_NM"], ["mean", "st_kbd_2016_NV", "st16_NV"], ["mean", "st_kbd_2026_NV", "st26_NV"], ["mean", "st_kbd_2016_NY", "st16_NY"], ["mean", "st_kbd_2026_NY", "st26_NY"], ["mean", "st_kbd_2016_OH", "st16_OH"], ["mean", "st_kbd_2026_OH", "st26_OH"], ["mean", "st_kbd_2016_OK", "st16_OK"], ["mean", "st_kbd_2026_OK", "st26_OK"], ["mean", "st_kbd_2016_PA", "st16_PA"], ["mean", "st_kbd_2026_PA", "st26_PA"], ["mean", "st_kbd_2016_SD", "st16_SD"], ["mean", "st_kbd_2026_SD", "st26_SD"], ["mean", "st_kbd_2016_TN", "st16_TN"], ["mean", "st_kbd_2026_TN", "st26_TN"], ["mean", "st_kbd_2016_TX", "st16_TX"], ["mean", "st_kbd_2026_TX", "st26_TX"], ["mean", "st_kbd_2016_UT", "st16_UT"], ["mean", "st_kbd_2026_UT", "st26_UT"], ["mean", "st_kbd_2016_VA", "st16_VA"], ["mean", "st_kbd_2026_VA", "st26_VA"], ["mean", "st_kbd_2016_WV", "st16_WV"], ["mean", "st_kbd_2026_WV", "st26_WV"], ["mean", "st_kbd_2016_WY", "st16_WY"], ["mean", "st_kbd_2026_WY", "st26_WY"]]
EXPECTED = {"months_2026": 7.0, "permian_kbd_2026": 6747.586744428571, "us_kbd_2026": 13760.857142857143, "share_pct_2026": 49.0346398801985, "months_2016": 7.0, "permian_kbd_2016": 2007.5441034285716, "us_kbd_2016": 8927.857142857143, "share_pct_2016": 22.486292861828947, "yr_permian_kbd_2015": 1884.9439545714285, "yrp_sum_2015": 13194.607682, "yru_sum_2015": 66346.0, "yr_share_pct_2015": 19.887570738250986, "yr_permian_kbd_2016": 2007.5441034285716, "yrp_sum_2016": 14052.808724, "yru_sum_2016": 62495.0, "yr_share_pct_2016": 22.486292861828947, "yr_permian_kbd_2017": 2339.3829688571427, "yrp_sum_2017": 16375.680782, "yru_sum_2017": 63890.0, "yr_share_pct_2017": 25.63105459696353, "yr_permian_kbd_2018": 3248.041494, "yrp_sum_2018": 22736.290458, "yru_sum_2018": 73333.0, "yr_share_pct_2018": 31.004173370788045, "yr_permian_kbd_2019": 4182.593612714286, "yrp_sum_2019": 29278.155289000002, "yru_sum_2019": 84012.0, "yr_share_pct_2019": 34.849968205732516, "yr_permian_kbd_2020": 4552.171040142857, "yrp_sum_2020": 31865.197281, "yru_sum_2020": 81735.0, "yr_share_pct_2020": 38.98598798678657, "yr_permian_kbd_2021": 4517.188868428571, "yrp_sum_2021": 31620.322079, "yru_sum_2021": 78151.0, "yr_share_pct_2021": 40.46054699108137, "yr_permian_kbd_2022": 5221.991960857143, "yrp_sum_2022": 36553.943726, "yru_sum_2022": 82494.0, "yr_share_pct_2022": 44.31103319756588, "yr_permian_kbd_2023": 5838.788701857143, "yrp_sum_2023": 40871.520913, "yru_sum_2023": 89488.0, "yr_share_pct_2023": 45.672627517656004, "yr_permian_kbd_2024": 6216.825067, "yrp_sum_2024": 43517.775469, "yru_sum_2024": 91955.0, "yr_share_pct_2024": 47.32507799358382, "yr_permian_kbd_2025": 6471.813495285714, "yrp_sum_2025": 45302.694467, "yru_sum_2025": 94436.0, "yr_share_pct_2025": 47.971848095006145, "yr_permian_kbd_2026": 6747.586744428571, "yrp_sum_2026": 47233.107211, "yru_sum_2026": 96326.0, "yr_share_pct_2026": 49.0346398801985, "st_kbd_2016_AK": 490.85714285714283, "st_kbd_2026_AK": 419.14285714285717, "st_kbd_2016_AL": 22.428571428571427, "st_kbd_2026_AL": 8.142857142857142, "st_kbd_2016_AR": 15.428571428571429, "st_kbd_2026_AR": 10.0, "st_kbd_2016_AZ": 0.0, "st_kbd_2026_AZ": 0.0, "st_kbd_2016_CA": 515.5714285714286, "st_kbd_2026_CA": 245.42857142857142, "st_kbd_2016_CO": 318.14285714285717, "st_kbd_2026_CO": 451.14285714285717, "st_kbd_2016_FL": 5.428571428571429, "st_kbd_2026_FL": 2.4285714285714284, "st_kbd_2016_ID": 0.7142857142857143, "st_kbd_2026_ID": 0.0, "st_kbd_2016_IL": 23.571428571428573, "st_kbd_2026_IL": 17.285714285714285, "st_kbd_2016_IN": 5.0, "st_kbd_2026_IN": 3.5714285714285716, "st_kbd_2016_KS": 106.85714285714286, "st_kbd_2026_KS": 68.0, "st_kbd_2016_KY": 6.857142857142857, "st_kbd_2026_KY": 4.571428571428571, "st_kbd_2016_LA": 160.14285714285714, "st_kbd_2026_LA": 66.28571428571429, "st_kbd_2016_MI": 15.428571428571429, "st_kbd_2026_MI": 9.571428571428571, "st_kbd_2016_MO": 0.0, "st_kbd_2026_MO": 0.0, "st_kbd_2016_MS": 57.285714285714285, "st_kbd_2026_MS": 24.571428571428573, "st_kbd_2016_MT": 65.57142857142857, "st_kbd_2026_MT": 76.0, "st_kbd_2016_ND": 1071.4285714285713, "st_kbd_2026_ND": 1135.5714285714287, "st_kbd_2016_NE": 5.428571428571429, "st_kbd_2026_NE": 3.857142857142857, "st_kbd_2016_NM": 395.85714285714283, "st_kbd_2026_NM": 2324.714285714286, "st_kbd_2016_NV": 1.0, "st_kbd_2026_NV": 0.0, "st_kbd_2016_NY": 1.0, "st_kbd_2026_NY": 0.0, "st_kbd_2016_OH": 64.85714285714286, "st_kbd_2026_OH": 142.42857142857142, "st_kbd_2016_OK": 426.0, "st_kbd_2026_OK": 389.0, "st_kbd_2016_PA": 17.428571428571427, "st_kbd_2026_PA": 15.571428571428571, "st_kbd_2016_SD": 4.0, "st_kbd_2026_SD": 2.142857142857143, "st_kbd_2016_TN": 1.0, "st_kbd_2026_TN": 0.0, "st_kbd_2016_TX": 3228.714285714286, "st_kbd_2026_TX": 5760.0, "st_kbd_2016_UT": 82.71428571428571, "st_kbd_2026_UT": 190.85714285714286, "st_kbd_2016_VA": 0.0, "st_kbd_2026_VA": 0.0, "st_kbd_2016_WV": 21.142857142857142, "st_kbd_2026_WV": 39.57142857142857, "st_kbd_2016_WY": 204.28571428571428, "st_kbd_2026_WY": 291.85714285714283}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q484.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
