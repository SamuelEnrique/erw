"""Reprint the figures of question q176 of chain 920 from q176.csv alone.

Did wind and sun together make more electricity than nuclear this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q176.py [q176.csv]
"""
import csv, os, sys

SPEC = [["sum", "NUC25", "NUC25"], ["sum", "WND25", "WND25"], ["sum", "SUN25", "SUN25"], ["sum", "DPV25", "DPV25"], ["sum", "NUC26", "NUC26"], ["sum", "WND26", "WND26"], ["sum", "SUN26", "SUN26"], ["sum", "DPV26", "DPV26"], ["sum", "WS25", "WS25"], ["sum", "WS26", "WS26"], ["sum", "WSD25", "WSD25"], ["sum", "WSD26", "WSD26"], ["pct", "ws_over_nuc25", "WS25", "NUC25"], ["pct", "wsd_over_nuc25", "WSD25", "NUC25"], ["pct", "ws_over_nuc26", "WS26", "NUC26"], ["pct", "wsd_over_nuc26", "WSD26", "NUC26"], ["sum", "ws_2001", "ws_2001"], ["sum", "n_2001", "n_2001"], ["ratio", "r_2001", "ws_2001", "n_2001"], ["sum", "ws_2002", "ws_2002"], ["sum", "n_2002", "n_2002"], ["ratio", "r_2002", "ws_2002", "n_2002"], ["sum", "ws_2003", "ws_2003"], ["sum", "n_2003", "n_2003"], ["ratio", "r_2003", "ws_2003", "n_2003"], ["sum", "ws_2004", "ws_2004"], ["sum", "n_2004", "n_2004"], ["ratio", "r_2004", "ws_2004", "n_2004"], ["sum", "ws_2005", "ws_2005"], ["sum", "n_2005", "n_2005"], ["ratio", "r_2005", "ws_2005", "n_2005"], ["sum", "ws_2006", "ws_2006"], ["sum", "n_2006", "n_2006"], ["ratio", "r_2006", "ws_2006", "n_2006"], ["sum", "ws_2007", "ws_2007"], ["sum", "n_2007", "n_2007"], ["ratio", "r_2007", "ws_2007", "n_2007"], ["sum", "ws_2008", "ws_2008"], ["sum", "n_2008", "n_2008"], ["ratio", "r_2008", "ws_2008", "n_2008"], ["sum", "ws_2009", "ws_2009"], ["sum", "n_2009", "n_2009"], ["ratio", "r_2009", "ws_2009", "n_2009"], ["sum", "ws_2010", "ws_2010"], ["sum", "n_2010", "n_2010"], ["ratio", "r_2010", "ws_2010", "n_2010"], ["sum", "ws_2011", "ws_2011"], ["sum", "n_2011", "n_2011"], ["ratio", "r_2011", "ws_2011", "n_2011"], ["sum", "ws_2012", "ws_2012"], ["sum", "n_2012", "n_2012"], ["ratio", "r_2012", "ws_2012", "n_2012"], ["sum", "ws_2013", "ws_2013"], ["sum", "n_2013", "n_2013"], ["ratio", "r_2013", "ws_2013", "n_2013"], ["sum", "ws_2014", "ws_2014"], ["sum", "n_2014", "n_2014"], ["ratio", "r_2014", "ws_2014", "n_2014"], ["sum", "ws_2015", "ws_2015"], ["sum", "n_2015", "n_2015"], ["ratio", "r_2015", "ws_2015", "n_2015"], ["sum", "ws_2016", "ws_2016"], ["sum", "n_2016", "n_2016"], ["ratio", "r_2016", "ws_2016", "n_2016"], ["sum", "ws_2017", "ws_2017"], ["sum", "n_2017", "n_2017"], ["ratio", "r_2017", "ws_2017", "n_2017"], ["sum", "ws_2018", "ws_2018"], ["sum", "n_2018", "n_2018"], ["ratio", "r_2018", "ws_2018", "n_2018"], ["sum", "ws_2019", "ws_2019"], ["sum", "n_2019", "n_2019"], ["ratio", "r_2019", "ws_2019", "n_2019"], ["sum", "ws_2020", "ws_2020"], ["sum", "n_2020", "n_2020"], ["ratio", "r_2020", "ws_2020", "n_2020"], ["sum", "ws_2021", "ws_2021"], ["sum", "n_2021", "n_2021"], ["ratio", "r_2021", "ws_2021", "n_2021"], ["sum", "ws_2022", "ws_2022"], ["sum", "n_2022", "n_2022"], ["ratio", "r_2022", "ws_2022", "n_2022"], ["sum", "ws_2023", "ws_2023"], ["sum", "n_2023", "n_2023"], ["ratio", "r_2023", "ws_2023", "n_2023"], ["sum", "ws_2024", "ws_2024"], ["sum", "n_2024", "n_2024"], ["ratio", "r_2024", "ws_2024", "n_2024"], ["sum", "ws_2025", "ws_2025"], ["sum", "n_2025", "n_2025"], ["ratio", "r_2025", "ws_2025", "n_2025"], ["sum", "ws_2026", "ws_2026"], ["sum", "n_2026", "n_2026"], ["ratio", "r_2026", "ws_2026", "n_2026"]]
EXPECTED = {"NUC25": 589437167.0, "WND25": 335423644.5, "SUN25": 241315773.67, "DPV25": 74002943.62, "NUC26": 595750466.0, "WND26": 367014437.03, "SUN26": 288377155.65999997, "DPV26": 83051073.52, "WS25": 576739418.17, "WS26": 655391592.69, "WSD25": 650742361.79, "WSD26": 738442666.21, "ws_over_nuc25": -2.1542158419745605, "wsd_over_nuc25": 10.400632708999158, "ws_over_nuc26": 10.011091907396018, "wsd_over_nuc26": 23.951672445691386, "ws_2001": 5548014.0, "n_2001": 578592752.0, "r_2001": 0.00958880660157319, "ws_2002": 8700176.0, "n_2002": 589145239.0, "r_2002": 0.014767455330314568, "ws_2003": 8704274.37, "n_2003": 575504769.0, "r_2003": 0.015124591209078234, "ws_2004": 11529190.96, "n_2004": 598440545.0, "r_2004": 0.01926539078330664, "ws_2005": 13423934.41, "n_2005": 586102992.0, "r_2005": 0.022903712475844176, "ws_2006": 19591851.69, "n_2006": 597827328.0, "r_2006": 0.032771756613307584, "ws_2007": 25020975.86, "n_2007": 607853207.0, "r_2007": 0.041162859012439164, "ws_2008": 39753691.2, "n_2008": 607048609.0, "r_2008": 0.06548683352637416, "ws_2009": 54052731.41, "n_2009": 611054232.0, "r_2009": 0.08845815736040921, "ws_2010": 68917071.15, "n_2010": 607878957.56, "r_2010": 0.11337301660618451, "ws_2011": 87987654.07, "n_2011": 590556145.0, "r_2011": 0.14899117520824373, "ws_2012": 105212999.41, "n_2012": 584291605.0, "r_2012": 0.18006933269219227, "ws_2013": 130808122.33, "n_2013": 589563906.0, "r_2013": 0.22187267741251446, "ws_2014": 147131896.24, "n_2014": 596272261.0, "r_2014": 0.246752877608707, "ws_2015": 154242188.29, "n_2015": 606709351.0, "r_2015": 0.25422747817513036, "ws_2016": 191778234.55, "n_2016": 608119400.0, "r_2016": 0.3153627964343845, "ws_2017": 227511883.03, "n_2017": 598637425.0, "r_2017": 0.38004954840569816, "ws_2018": 257154757.01, "n_2018": 612075914.0, "r_2018": 0.42013539681615375, "ws_2019": 274456053.08, "n_2019": 610177640.0, "r_2019": 0.4497969690924761, "ws_2020": 315230924.39, "n_2020": 598885443.0, "r_2020": 0.5263626425964072, "ws_2021": 362485788.68, "n_2021": 587774328.0, "r_2021": 0.6167091201710327, "ws_2022": 438345083.45, "n_2022": 581456359.49, "r_2022": 0.7538744332153765, "ws_2023": 442488749.3, "n_2023": 582325547.0, "r_2023": 0.7598649098937781, "ws_2024": 506216219.48, "n_2024": 589987812.0, "r_2024": 0.8580113168168295, "ws_2025": 576739418.17, "n_2025": 589437167.0, "r_2025": 0.9784578415802544, "ws_2026": 655391592.69, "n_2026": 595750466.0, "r_2026": 1.1001109190739602}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q176.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
