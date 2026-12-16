"""Reprint the figures of question q251 of chain 920 from q251.csv alone.

How much of Hawaii's electricity is still made by burning oil, and how much less than ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q251.py [q251.csv]
"""
import csv, os, sys

SPEC = [["sum", "HI_ALL_2014", "HI_ALL_2014"], ["sum", "HI_PET_2014", "HI_PET_2014"], ["sum", "HI_COW_2014", "HI_COW_2014"], ["sum", "HI_SUN_2014", "HI_SUN_2014"], ["sum", "HI_DPV_2014", "HI_DPV_2014"], ["sum", "HI_WND_2014", "HI_WND_2014"], ["sum", "HI_ALL_2015", "HI_ALL_2015"], ["sum", "HI_PET_2015", "HI_PET_2015"], ["sum", "HI_COW_2015", "HI_COW_2015"], ["sum", "HI_SUN_2015", "HI_SUN_2015"], ["sum", "HI_DPV_2015", "HI_DPV_2015"], ["sum", "HI_WND_2015", "HI_WND_2015"], ["sum", "HI_ALL_2017", "HI_ALL_2017"], ["sum", "HI_PET_2017", "HI_PET_2017"], ["sum", "HI_COW_2017", "HI_COW_2017"], ["sum", "HI_SUN_2017", "HI_SUN_2017"], ["sum", "HI_DPV_2017", "HI_DPV_2017"], ["sum", "HI_WND_2017", "HI_WND_2017"], ["sum", "HI_ALL_2018", "HI_ALL_2018"], ["sum", "HI_PET_2018", "HI_PET_2018"], ["sum", "HI_COW_2018", "HI_COW_2018"], ["sum", "HI_SUN_2018", "HI_SUN_2018"], ["sum", "HI_DPV_2018", "HI_DPV_2018"], ["sum", "HI_WND_2018", "HI_WND_2018"], ["sum", "HI_ALL_2019", "HI_ALL_2019"], ["sum", "HI_PET_2019", "HI_PET_2019"], ["sum", "HI_COW_2019", "HI_COW_2019"], ["sum", "HI_SUN_2019", "HI_SUN_2019"], ["sum", "HI_DPV_2019", "HI_DPV_2019"], ["sum", "HI_WND_2019", "HI_WND_2019"], ["sum", "HI_ALL_2020", "HI_ALL_2020"], ["sum", "HI_PET_2020", "HI_PET_2020"], ["sum", "HI_COW_2020", "HI_COW_2020"], ["sum", "HI_SUN_2020", "HI_SUN_2020"], ["sum", "HI_DPV_2020", "HI_DPV_2020"], ["sum", "HI_WND_2020", "HI_WND_2020"], ["sum", "HI_ALL_2021", "HI_ALL_2021"], ["sum", "HI_PET_2021", "HI_PET_2021"], ["sum", "HI_COW_2021", "HI_COW_2021"], ["sum", "HI_SUN_2021", "HI_SUN_2021"], ["sum", "HI_DPV_2021", "HI_DPV_2021"], ["sum", "HI_WND_2021", "HI_WND_2021"], ["sum", "HI_ALL_2022", "HI_ALL_2022"], ["sum", "HI_PET_2022", "HI_PET_2022"], ["sum", "HI_COW_2022", "HI_COW_2022"], ["sum", "HI_SUN_2022", "HI_SUN_2022"], ["sum", "HI_DPV_2022", "HI_DPV_2022"], ["sum", "HI_WND_2022", "HI_WND_2022"], ["sum", "HI_ALL_2023", "HI_ALL_2023"], ["sum", "HI_PET_2023", "HI_PET_2023"], ["sum", "HI_SUN_2023", "HI_SUN_2023"], ["sum", "HI_DPV_2023", "HI_DPV_2023"], ["sum", "HI_WND_2023", "HI_WND_2023"], ["sum", "HI_ALL_2024", "HI_ALL_2024"], ["sum", "HI_PET_2024", "HI_PET_2024"], ["sum", "HI_SUN_2024", "HI_SUN_2024"], ["sum", "HI_DPV_2024", "HI_DPV_2024"], ["sum", "HI_WND_2024", "HI_WND_2024"], ["sum", "HI_ALL_2025", "HI_ALL_2025"], ["sum", "HI_PET_2025", "HI_PET_2025"], ["sum", "HI_SUN_2025", "HI_SUN_2025"], ["sum", "HI_DPV_2025", "HI_DPV_2025"], ["sum", "HI_WND_2025", "HI_WND_2025"], ["sum", "HI_ALL_2016", "HI_ALL_2016"], ["sum", "HI_PET_2016", "HI_PET_2016"], ["sum", "HI_COW_2016", "HI_COW_2016"], ["sum", "HI_SUN_2016", "HI_SUN_2016"], ["sum", "HI_DPV_2016", "HI_DPV_2016"], ["sum", "HI_WND_2016", "HI_WND_2016"], ["sum", "US_ALL_2016", "US_ALL_2016"], ["sum", "US_PET_2016", "US_PET_2016"], ["share", "US_PET_pct_2016", "US_PET_2016", "US_ALL_2016"], ["share", "HI_PET_pct_2016", "HI_PET_2016", "HI_ALL_2016"], ["sum", "HI_ALL_2026", "HI_ALL_2026"], ["sum", "HI_PET_2026", "HI_PET_2026"], ["sum", "HI_SUN_2026", "HI_SUN_2026"], ["sum", "HI_DPV_2026", "HI_DPV_2026"], ["sum", "HI_WND_2026", "HI_WND_2026"], ["sum", "US_ALL_2026", "US_ALL_2026"], ["sum", "US_PET_2026", "US_PET_2026"], ["share", "US_PET_pct_2026", "US_PET_2026", "US_ALL_2026"], ["share", "HI_PET_pct_2026", "HI_PET_2026", "HI_ALL_2026"]]
EXPECTED = {"HI_ALL_2014": 7620120.24, "HI_PET_2014": 5187392.67, "HI_COW_2014": 1117774.53, "HI_SUN_2014": 27270.68, "HI_DPV_2014": 422730.58999999997, "HI_WND_2014": 430314.24, "HI_ALL_2015": 7488792.32, "HI_PET_2015": 5231281.08, "HI_COW_2015": 960894.52, "HI_SUN_2015": 41186.43, "HI_DPV_2015": 485922.67, "HI_WND_2015": 439294.27, "HI_ALL_2017": 7357169.83, "HI_PET_2017": 4987145.03, "HI_COW_2017": 1021143.89, "HI_SUN_2017": 135888.0, "HI_DPV_2017": 756003.3200000001, "HI_WND_2017": 389868.87, "HI_ALL_2018": 7276816.88, "HI_PET_2018": 4971101.78, "HI_COW_2018": 999179.73, "HI_SUN_2018": 143559.87, "HI_DPV_2018": 798913.56, "HI_WND_2018": 455338.91, "HI_ALL_2019": 7192704.58, "HI_PET_2019": 5065276.3, "HI_COW_2019": 959275.87, "HI_SUN_2019": 184515.88, "HI_DPV_2019": 861115.66, "HI_WND_2019": 389263.95, "HI_ALL_2020": 6686982.17, "HI_PET_2020": 4499793.18, "HI_COW_2020": 848867.0700000001, "HI_SUN_2020": 373308.44, "HI_DPV_2020": 940837.29, "HI_WND_2020": 455160.62, "HI_ALL_2021": 6818533.35, "HI_PET_2021": 4555885.14, "HI_COW_2021": 809544.5, "HI_SUN_2021": 393265.84, "HI_DPV_2021": 978581.14, "HI_WND_2021": 488300.36, "HI_ALL_2022": 6917053.99, "HI_PET_2022": 4722413.33, "HI_COW_2022": 647757.91, "HI_SUN_2022": 416908.58, "HI_DPV_2022": 1034839.31, "HI_WND_2022": 474017.23, "HI_ALL_2023": 6820367.52, "HI_PET_2023": 5288772.49, "HI_SUN_2023": 504176.0, "HI_DPV_2023": 1076276.42, "HI_WND_2023": 505537.26999999996, "HI_ALL_2024": 6754677.54, "HI_PET_2024": 5157270.46, "HI_SUN_2024": 521378.55, "HI_DPV_2024": 1227872.56, "HI_WND_2024": 524109.36, "HI_ALL_2025": 6882002.65, "HI_PET_2025": 5079778.13, "HI_SUN_2025": 746373.79, "HI_DPV_2025": 1273666.3399999999, "HI_WND_2025": 444331.79, "HI_ALL_2016": 7442891.72, "HI_PET_2016": 5013511.08, "HI_COW_2016": 1118133.83, "HI_SUN_2016": 67544.06, "HI_DPV_2016": 588105.92, "HI_WND_2016": 459501.3, "US_ALL_2016": 3122179468.35, "US_PET_2016": 18728950.16, "US_PET_pct_2016": 0.5998678279022128, "HI_PET_pct_2016": 67.35972077261391, "HI_ALL_2026": 7042865.79, "HI_PET_2026": 5339048.15, "HI_SUN_2026": 706004.3, "HI_DPV_2026": 1362926.49, "HI_WND_2026": 400292.12, "US_ALL_2026": 3468022969.23, "US_PET_2026": 19328239.330000002, "US_PET_pct_2026": 0.5573273159229225, "HI_PET_pct_2026": 75.80789282653646}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q251.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
