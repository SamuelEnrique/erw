"""Reprint the figures of question q401 of chain 920 from q401.csv alone.

How full is Lake Powell going into this winter, against a year ago and against its fullest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q401.py [q401.csv]
"""
import csv, os, sys

SPEC = [["val", "af_913_newest", "n913"], ["val", "af_913_year_before", "y913"], ["val", "af_913_max", "m913"], ["pct", "change_913", "af_913_newest", "af_913_year_before"], ["share", "of_max_913", "af_913_newest", "af_913_max"], ["val", "af_914_newest", "n914"], ["val", "af_914_year_before", "y914"], ["val", "af_914_max", "m914"], ["pct", "change_914", "af_914_newest", "af_914_year_before"], ["share", "of_max_914", "af_914_newest", "af_914_max"], ["val", "af_915_newest", "n915"], ["val", "af_915_year_before", "y915"], ["val", "af_915_max", "m915"], ["pct", "change_915", "af_915_newest", "af_915_year_before"], ["share", "of_max_915", "af_915_newest", "af_915_max"], ["val", "af_917_newest", "n917"], ["val", "af_917_year_before", "y917"], ["val", "af_917_max", "m917"], ["pct", "change_917", "af_917_newest", "af_917_year_before"], ["share", "of_max_917", "af_917_newest", "af_917_max"], ["val", "bm_1969", "bm1969"], ["val", "bm_1970", "bm1970"], ["val", "bm_1971", "bm1971"], ["val", "bm_1972", "bm1972"], ["val", "bm_1973", "bm1973"], ["val", "bm_1974", "bm1974"], ["val", "bm_1975", "bm1975"], ["val", "bm_1976", "bm1976"], ["val", "bm_1977", "bm1977"], ["val", "bm_1978", "bm1978"], ["val", "bm_1979", "bm1979"], ["val", "bm_1980", "bm1980"], ["val", "bm_1981", "bm1981"], ["val", "bm_1982", "bm1982"], ["val", "bm_1983", "bm1983"], ["val", "bm_1984", "bm1984"], ["val", "bm_1985", "bm1985"], ["val", "bm_1986", "bm1986"], ["val", "bm_1987", "bm1987"], ["val", "bm_1988", "bm1988"], ["val", "bm_1989", "bm1989"], ["val", "bm_1990", "bm1990"], ["val", "bm_1991", "bm1991"], ["val", "bm_1992", "bm1992"], ["val", "bm_1993", "bm1993"], ["val", "bm_1994", "bm1994"], ["val", "bm_1995", "bm1995"], ["val", "bm_1996", "bm1996"], ["val", "bm_1997", "bm1997"], ["val", "bm_1998", "bm1998"], ["val", "bm_1999", "bm1999"], ["val", "bm_2000", "bm2000"], ["val", "bm_2001", "bm2001"], ["val", "bm_2002", "bm2002"], ["val", "bm_2003", "bm2003"], ["val", "bm_2004", "bm2004"], ["val", "bm_2005", "bm2005"], ["val", "bm_2006", "bm2006"], ["val", "bm_2007", "bm2007"], ["val", "bm_2008", "bm2008"], ["val", "bm_2009", "bm2009"], ["val", "bm_2010", "bm2010"], ["val", "bm_2011", "bm2011"], ["val", "bm_2012", "bm2012"], ["val", "bm_2013", "bm2013"], ["val", "bm_2014", "bm2014"], ["val", "bm_2015", "bm2015"], ["val", "bm_2016", "bm2016"], ["val", "bm_2017", "bm2017"], ["val", "bm_2018", "bm2018"], ["val", "bm_2019", "bm2019"], ["val", "bm_2020", "bm2020"], ["val", "bm_2021", "bm2021"], ["val", "bm_2022", "bm2022"], ["val", "bm_2023", "bm2023"], ["val", "bm_2024", "bm2024"], ["val", "bm_2025", "bm2025"], ["val", "bm_2026", "bm2026"], ["count", "bm_years", "bmall"], ["min", "bm_least", "bmall"], ["argmin", "bm_least_label", "bmall"], ["mean", "bm_release_mean_2026", "rel2026"], ["count", "bm_release_days_2026", "rel2026"], ["mean", "bm_release_mean_2025", "rel2025"], ["count", "bm_release_days_2025", "rel2025"]]
EXPECTED = {"af_913_newest": 139818.46, "af_913_year_before": 396160.01, "af_913_max": 831720.813, "change_913": -64.7065689442001, "of_max_913": 16.81074440059732, "af_914_newest": 109246.04, "af_914_year_before": 112357.8, "af_914_max": 120132.031, "change_914": -2.7695095489587818, "of_max_914": 90.9383110321343, "af_915_newest": 15767.97, "af_915_year_before": 16492.25, "af_915_max": 20097.0, "change_915": -4.391638496869743, "of_max_915": 78.45932228690849, "af_917_newest": 2441796.7, "af_917_year_before": 2994774.87, "af_917_max": 3913631.0, "change_917": -18.464765934141813, "of_max_917": 62.39210339452034, "bm_1969": 738717.5, "bm_1970": 785250.0, "bm_1971": 513885.25, "bm_1972": 533725.3, "bm_1973": 717077.375, "bm_1974": 556174.25, "bm_1975": 670392.94, "bm_1976": 590242.4, "bm_1977": 216814.2, "bm_1978": 698518.0, "bm_1979": 669481.06, "bm_1980": 707420.22, "bm_1981": 361888.09, "bm_1982": 732274.09, "bm_1983": 705557.07, "bm_1984": 781702.12, "bm_1985": 708522.22, "bm_1986": 708776.64, "bm_1987": 663236.82, "bm_1988": 438973.46, "bm_1989": 563350.61, "bm_1990": 622636.16, "bm_1991": 656257.06, "bm_1992": 579168.52, "bm_1993": 704457.16, "bm_1994": 606228.68, "bm_1995": 748886.26, "bm_1996": 672980.93, "bm_1997": 730639.44, "bm_1998": 607179.33, "bm_1999": 683039.28, "bm_2000": 528531.81, "bm_2001": 565268.6, "bm_2002": 262813.07, "bm_2003": 371429.83, "bm_2004": 478611.62, "bm_2005": 578082.33, "bm_2006": 659209.29, "bm_2007": 663648.4, "bm_2008": 609796.9, "bm_2009": 612976.13, "bm_2010": 557996.53, "bm_2011": 656338.99, "bm_2012": 326046.85, "bm_2013": 349921.12, "bm_2014": 590086.2, "bm_2015": 682038.75, "bm_2016": 622876.49, "bm_2017": 685292.9, "bm_2018": 253475.06, "bm_2019": 697116.27, "bm_2020": 397250.55, "bm_2021": 214907.21, "bm_2022": 271226.13, "bm_2023": 607885.85, "bm_2024": 527565.56, "bm_2025": 396160.01, "bm_2026": 139818.46, "bm_years": 58.0, "bm_least": 139818.46, "bm_least_label": "Blue Mesa Reservoir, 2026-10-22", "bm_release_mean_2026": 886.1582099115068, "bm_release_days_2026": 365.0, "bm_release_mean_2025": 1099.502021580822, "bm_release_days_2025": 365.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q401.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
