"""Reprint the figures of question q209 of chain 920 from q209.csv alone.

How much cheaper was American crude oil than the world's benchmark (Brent) this year, and is that gap unusual?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q209.py [q209.csv]
"""
import csv, os, sys

SPEC = [["mean", "wti_1988", "w1988"], ["mean", "brent_1988", "b1988"], ["diff", "gap_1988", "brent_1988", "wti_1988"], ["count", "days_1988", "w1988"], ["mean", "wti_1989", "w1989"], ["mean", "brent_1989", "b1989"], ["diff", "gap_1989", "brent_1989", "wti_1989"], ["count", "days_1989", "w1989"], ["mean", "wti_1990", "w1990"], ["mean", "brent_1990", "b1990"], ["diff", "gap_1990", "brent_1990", "wti_1990"], ["count", "days_1990", "w1990"], ["mean", "wti_1991", "w1991"], ["mean", "brent_1991", "b1991"], ["diff", "gap_1991", "brent_1991", "wti_1991"], ["count", "days_1991", "w1991"], ["mean", "wti_1992", "w1992"], ["mean", "brent_1992", "b1992"], ["diff", "gap_1992", "brent_1992", "wti_1992"], ["count", "days_1992", "w1992"], ["mean", "wti_1993", "w1993"], ["mean", "brent_1993", "b1993"], ["diff", "gap_1993", "brent_1993", "wti_1993"], ["count", "days_1993", "w1993"], ["mean", "wti_1994", "w1994"], ["mean", "brent_1994", "b1994"], ["diff", "gap_1994", "brent_1994", "wti_1994"], ["count", "days_1994", "w1994"], ["mean", "wti_1995", "w1995"], ["mean", "brent_1995", "b1995"], ["diff", "gap_1995", "brent_1995", "wti_1995"], ["count", "days_1995", "w1995"], ["mean", "wti_1996", "w1996"], ["mean", "brent_1996", "b1996"], ["diff", "gap_1996", "brent_1996", "wti_1996"], ["count", "days_1996", "w1996"], ["mean", "wti_1997", "w1997"], ["mean", "brent_1997", "b1997"], ["diff", "gap_1997", "brent_1997", "wti_1997"], ["count", "days_1997", "w1997"], ["mean", "wti_1998", "w1998"], ["mean", "brent_1998", "b1998"], ["diff", "gap_1998", "brent_1998", "wti_1998"], ["count", "days_1998", "w1998"], ["mean", "wti_1999", "w1999"], ["mean", "brent_1999", "b1999"], ["diff", "gap_1999", "brent_1999", "wti_1999"], ["count", "days_1999", "w1999"], ["mean", "wti_2000", "w2000"], ["mean", "brent_2000", "b2000"], ["diff", "gap_2000", "brent_2000", "wti_2000"], ["count", "days_2000", "w2000"], ["mean", "wti_2001", "w2001"], ["mean", "brent_2001", "b2001"], ["diff", "gap_2001", "brent_2001", "wti_2001"], ["count", "days_2001", "w2001"], ["mean", "wti_2002", "w2002"], ["mean", "brent_2002", "b2002"], ["diff", "gap_2002", "brent_2002", "wti_2002"], ["count", "days_2002", "w2002"], ["mean", "wti_2003", "w2003"], ["mean", "brent_2003", "b2003"], ["diff", "gap_2003", "brent_2003", "wti_2003"], ["count", "days_2003", "w2003"], ["mean", "wti_2004", "w2004"], ["mean", "brent_2004", "b2004"], ["diff", "gap_2004", "brent_2004", "wti_2004"], ["count", "days_2004", "w2004"], ["mean", "wti_2005", "w2005"], ["mean", "brent_2005", "b2005"], ["diff", "gap_2005", "brent_2005", "wti_2005"], ["count", "days_2005", "w2005"], ["mean", "wti_2006", "w2006"], ["mean", "brent_2006", "b2006"], ["diff", "gap_2006", "brent_2006", "wti_2006"], ["count", "days_2006", "w2006"], ["mean", "wti_2007", "w2007"], ["mean", "brent_2007", "b2007"], ["diff", "gap_2007", "brent_2007", "wti_2007"], ["count", "days_2007", "w2007"], ["mean", "wti_2008", "w2008"], ["mean", "brent_2008", "b2008"], ["diff", "gap_2008", "brent_2008", "wti_2008"], ["count", "days_2008", "w2008"], ["mean", "wti_2009", "w2009"], ["mean", "brent_2009", "b2009"], ["diff", "gap_2009", "brent_2009", "wti_2009"], ["count", "days_2009", "w2009"], ["mean", "wti_2010", "w2010"], ["mean", "brent_2010", "b2010"], ["diff", "gap_2010", "brent_2010", "wti_2010"], ["count", "days_2010", "w2010"], ["mean", "wti_2011", "w2011"], ["mean", "brent_2011", "b2011"], ["diff", "gap_2011", "brent_2011", "wti_2011"], ["count", "days_2011", "w2011"], ["mean", "wti_2012", "w2012"], ["mean", "brent_2012", "b2012"], ["diff", "gap_2012", "brent_2012", "wti_2012"], ["count", "days_2012", "w2012"], ["mean", "wti_2013", "w2013"], ["mean", "brent_2013", "b2013"], ["diff", "gap_2013", "brent_2013", "wti_2013"], ["count", "days_2013", "w2013"], ["mean", "wti_2014", "w2014"], ["mean", "brent_2014", "b2014"], ["diff", "gap_2014", "brent_2014", "wti_2014"], ["count", "days_2014", "w2014"], ["mean", "wti_2015", "w2015"], ["mean", "brent_2015", "b2015"], ["diff", "gap_2015", "brent_2015", "wti_2015"], ["count", "days_2015", "w2015"], ["mean", "wti_2016", "w2016"], ["mean", "brent_2016", "b2016"], ["diff", "gap_2016", "brent_2016", "wti_2016"], ["count", "days_2016", "w2016"], ["mean", "wti_2017", "w2017"], ["mean", "brent_2017", "b2017"], ["diff", "gap_2017", "brent_2017", "wti_2017"], ["count", "days_2017", "w2017"], ["mean", "wti_2018", "w2018"], ["mean", "brent_2018", "b2018"], ["diff", "gap_2018", "brent_2018", "wti_2018"], ["count", "days_2018", "w2018"], ["mean", "wti_2019", "w2019"], ["mean", "brent_2019", "b2019"], ["diff", "gap_2019", "brent_2019", "wti_2019"], ["count", "days_2019", "w2019"], ["mean", "wti_2020", "w2020"], ["mean", "brent_2020", "b2020"], ["diff", "gap_2020", "brent_2020", "wti_2020"], ["count", "days_2020", "w2020"], ["mean", "wti_2021", "w2021"], ["mean", "brent_2021", "b2021"], ["diff", "gap_2021", "brent_2021", "wti_2021"], ["count", "days_2021", "w2021"], ["mean", "wti_2022", "w2022"], ["mean", "brent_2022", "b2022"], ["diff", "gap_2022", "brent_2022", "wti_2022"], ["count", "days_2022", "w2022"], ["mean", "wti_2023", "w2023"], ["mean", "brent_2023", "b2023"], ["diff", "gap_2023", "brent_2023", "wti_2023"], ["count", "days_2023", "w2023"], ["mean", "wti_2024", "w2024"], ["mean", "brent_2024", "b2024"], ["diff", "gap_2024", "brent_2024", "wti_2024"], ["count", "days_2024", "w2024"], ["mean", "wti_2025", "w2025"], ["mean", "brent_2025", "b2025"], ["diff", "gap_2025", "brent_2025", "wti_2025"], ["count", "days_2025", "w2025"], ["mean", "wti_2026", "w2026"], ["mean", "brent_2026", "b2026"], ["diff", "gap_2026", "brent_2026", "wti_2026"], ["count", "days_2026", "w2026"]]
EXPECTED = {"wti_1988": 15.95220472440945, "brent_1988": 14.908779527559055, "gap_1988": -1.0434251968503947, "days_1988": 254.0, "wti_1989": 19.618897637795275, "brent_1989": 18.228228346456692, "gap_1989": -1.3906692913385825, "days_1989": 254.0, "wti_1990": 24.552578125, "brent_1990": 23.7614453125, "gap_1990": -0.791132812499999, "days_1990": 256.0, "wti_1991": 21.5413671875, "brent_1991": 20.03875, "gap_1991": -1.5026171875000003, "days_1991": 256.0, "wti_1992": 20.5787109375, "brent_1992": 19.32125, "gap_1992": -1.2574609374999994, "days_1992": 256.0, "wti_1993": 18.44983673469388, "brent_1993": 17.048571428571428, "gap_1993": -1.4012653061224505, "days_1993": 245.0, "wti_1994": 17.21004048582996, "brent_1994": 15.853076923076923, "gap_1994": -1.3569635627530374, "days_1994": 247.0, "wti_1995": 18.42233870967742, "brent_1995": 17.021048387096776, "gap_1995": -1.4012903225806426, "days_1995": 248.0, "wti_1996": 22.1102, "brent_1996": 20.637240000000002, "gap_1996": -1.472959999999997, "days_1996": 250.0, "wti_1997": 20.59967213114754, "brent_1997": 19.107786885245904, "gap_1997": -1.491885245901635, "days_1997": 244.0, "wti_1998": 14.428056680161943, "brent_1998": 12.766963562753036, "gap_1998": -1.6610931174089067, "days_1998": 247.0, "wti_1999": 19.28747967479675, "brent_1999": 17.884552845528457, "gap_1999": -1.4029268292682922, "days_1999": 246.0, "wti_2000": 30.422591093117408, "brent_2000": 28.60744939271255, "gap_2000": -1.8151417004048582, "days_2000": 247.0, "wti_2001": 26.001847389558232, "brent_2001": 24.478112449799198, "gap_2001": -1.5237349397590343, "days_2001": 249.0, "wti_2002": 26.167073170731708, "brent_2002": 25.02369918699187, "gap_2002": -1.1433739837398385, "days_2002": 246.0, "wti_2003": 31.07524, "brent_2003": 28.840880000000002, "gap_2003": -2.234359999999999, "days_2003": 250.0, "wti_2004": 41.506024096385545, "brent_2004": 38.33381526104418, "gap_2004": -3.1722088353413653, "days_2004": 249.0, "wti_2005": 56.68927710843373, "brent_2005": 54.6214859437751, "gap_2005": -2.0677911646586296, "days_2005": 249.0, "wti_2006": 66.05765182186235, "brent_2006": 65.13582995951417, "gap_2006": -0.9218218623481818, "days_2006": 247.0, "wti_2007": 72.28972, "brent_2007": 72.44116, "gap_2007": 0.1514399999999938, "days_2007": 250.0, "wti_2008": 99.67150197628459, "brent_2008": 96.94434782608695, "gap_2008": -2.7271541501976344, "days_2008": 253.0, "wti_2009": 61.95043650793651, "brent_2009": 61.73876984126984, "gap_2009": -0.211666666666666, "days_2009": 252.0, "wti_2010": 79.47571428571429, "brent_2010": 79.60944444444445, "gap_2010": 0.1337301587301596, "days_2010": 252.0, "wti_2011": 94.74334677419354, "brent_2011": 111.26427419354839, "gap_2011": 16.520927419354848, "days_2011": 248.0, "wti_2012": 94.00452, "brent_2012": 111.62704, "gap_2012": 17.622519999999994, "days_2012": 250.0, "wti_2013": 97.98253968253968, "brent_2013": 108.555, "gap_2013": 10.572460317460326, "days_2013": 252.0, "wti_2014": 93.19867469879519, "brent_2014": 98.95473895582329, "gap_2014": 5.7560642570281, "days_2014": 249.0, "wti_2015": 48.583897637795275, "brent_2015": 52.199685039370074, "gap_2015": 3.6157874015747993, "days_2015": 254.0, "wti_2016": 43.2603162055336, "brent_2016": 43.6699604743083, "gap_2016": 0.4096442687746986, "days_2016": 253.0, "wti_2017": 50.76518072289157, "brent_2017": 54.136546184738954, "gap_2017": 3.3713654618473825, "days_2017": 249.0, "wti_2018": 65.30483870967743, "brent_2018": 71.42120967741936, "gap_2018": 6.116370967741929, "days_2018": 248.0, "wti_2019": 56.975546875, "brent_2019": 64.3358203125, "gap_2019": 7.360273437500005, "days_2019": 256.0, "wti_2020": 39.27200803212851, "brent_2020": 41.76646586345382, "gap_2020": 2.494457831325306, "days_2020": 249.0, "wti_2021": 68.12170731707316, "brent_2021": 70.84626016260162, "gap_2021": 2.724552845528464, "days_2021": 246.0, "wti_2022": 94.91748971193415, "brent_2022": 100.95946502057613, "gap_2022": 6.04197530864198, "days_2022": 243.0, "wti_2023": 77.58871900826446, "brent_2023": 82.4746694214876, "gap_2023": 4.885950413223142, "days_2023": 242.0, "wti_2024": 76.55065040650406, "brent_2024": 80.44634146341463, "gap_2024": 3.8956910569105645, "days_2024": 246.0, "wti_2025": 65.46102459016393, "brent_2025": 69.04295081967213, "gap_2025": 3.5819262295081984, "days_2025": 244.0, "wti_2026": 86.91884615384615, "brent_2026": 96.65401709401709, "gap_2026": 9.735170940170946, "days_2026": 234.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q209.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
