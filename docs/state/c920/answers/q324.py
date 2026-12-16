"""Reprint the figures of question q324 of chain 920 from q324.csv alone.

Did Americans burn more oil in 2026 than in any year before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q324.py [q324.csv]
"""
import csv, os, sys

SPEC = [["max", "peak", "yr"], ["argmax", "peak_year", "yr"], ["min", "low", "yr"], ["argmin", "low_year", "yr"], ["val", "last", "last"], ["pct", "last_vs_peak", "last", "peak"], ["sum", "ytd_kbbl_2017", "ytd2017"], ["scale", "ytd_kbd_2017", "ytd_kbbl_2017", 0.0047169811320754715], ["sum", "ytd_kbbl_2018", "ytd2018"], ["scale", "ytd_kbd_2018", "ytd_kbbl_2018", 0.0047169811320754715], ["sum", "ytd_kbbl_2019", "ytd2019"], ["scale", "ytd_kbd_2019", "ytd_kbbl_2019", 0.0047169811320754715], ["sum", "ytd_kbbl_2020", "ytd2020"], ["scale", "ytd_kbd_2020", "ytd_kbbl_2020", 0.004694835680751174], ["sum", "ytd_kbbl_2021", "ytd2021"], ["scale", "ytd_kbd_2021", "ytd_kbbl_2021", 0.0047169811320754715], ["sum", "ytd_kbbl_2022", "ytd2022"], ["scale", "ytd_kbd_2022", "ytd_kbbl_2022", 0.0047169811320754715], ["sum", "ytd_kbbl_2023", "ytd2023"], ["scale", "ytd_kbd_2023", "ytd_kbbl_2023", 0.0047169811320754715], ["sum", "ytd_kbbl_2024", "ytd2024"], ["scale", "ytd_kbd_2024", "ytd_kbbl_2024", 0.004694835680751174], ["sum", "ytd_kbbl_2025", "ytd2025"], ["scale", "ytd_kbd_2025", "ytd_kbbl_2025", 0.0047169811320754715], ["sum", "ytd_kbbl_2026", "ytd2026"], ["scale", "ytd_kbd_2026", "ytd_kbbl_2026", 0.0047169811320754715], ["pct", "ytd_2026_vs_2017", "ytd_kbd_2026", "ytd_kbd_2017"], ["pct", "ytd_2026_vs_2018", "ytd_kbd_2026", "ytd_kbd_2018"], ["pct", "ytd_2026_vs_2019", "ytd_kbd_2026", "ytd_kbd_2019"], ["pct", "ytd_2026_vs_2020", "ytd_kbd_2026", "ytd_kbd_2020"], ["pct", "ytd_2026_vs_2021", "ytd_kbd_2026", "ytd_kbd_2021"], ["pct", "ytd_2026_vs_2022", "ytd_kbd_2026", "ytd_kbd_2022"], ["pct", "ytd_2026_vs_2023", "ytd_kbd_2026", "ytd_kbd_2023"], ["pct", "ytd_2026_vs_2024", "ytd_kbd_2026", "ytd_kbd_2024"], ["pct", "ytd_2026_vs_2025", "ytd_kbd_2026", "ytd_kbd_2025"]]
EXPECTED = {"peak": 20802.16112328767, "peak_year": "2005", "low": 15230.545205479451, "low_year": "1983", "last": 20736.13403835617, "last_vs_peak": -0.3174049299021431, "ytd_kbbl_2017": 4206775.0, "ytd_kbd_2017": 19843.278301886792, "ytd_kbbl_2018": 4324430.0, "ytd_kbd_2018": 20398.25471698113, "ytd_kbbl_2019": 4336844.0, "ytd_kbd_2019": 20456.811320754718, "ytd_kbbl_2020": 3806152.0, "ytd_kbd_2020": 17869.258215962444, "ytd_kbbl_2021": 4128672.0, "ytd_kbd_2021": 19474.867924528302, "ytd_kbbl_2022": 4245862.0, "ytd_kbd_2022": 20027.650943396227, "ytd_kbbl_2023": 4257913.0, "ytd_kbd_2023": 20084.495283018867, "ytd_kbbl_2024": 4319686.0, "ytd_kbd_2024": 20280.215962441314, "ytd_kbbl_2025": 4373131.0, "ytd_kbd_2025": 20627.976415094337, "ytd_kbbl_2026": 4371350.0, "ytd_kbd_2026": 20619.575471698114, "ytd_2026_vs_2017": 3.9121417237670153, "ytd_2026_vs_2018": 1.084998485349531, "ytd_2026_vs_2019": 0.7956477106393578, "ytd_2026_vs_2020": 15.391334226055541, "ytd_2026_vs_2021": 5.87787065671479, "ytd_2026_vs_2022": 2.9555364729235256, "ytd_2026_vs_2023": 2.6641455567551597, "ytd_2026_vs_2024": 1.6733525416360973, "ytd_2026_vs_2025": -0.04072596956276042}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q324.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
