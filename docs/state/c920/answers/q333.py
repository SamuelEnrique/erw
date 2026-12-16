"""Reprint the figures of question q333 of chain 920 from q333.csv alone.

Does the country now burn more natural gas in summer than in winter, and has that changed since 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q333.py [q333.csv]
"""
import csv, os, sys

SPEC = [["sum", "w_2002", "w2002"], ["sum", "s_2002", "s2002"], ["sum", "ep_2002", "ep2002"], ["ratio", "s_over_w_2002", "s_2002", "w_2002"], ["share", "ep_share_s_2002", "ep_2002", "s_2002"], ["sum", "w_2003", "w2003"], ["sum", "s_2003", "s2003"], ["sum", "ep_2003", "ep2003"], ["ratio", "s_over_w_2003", "s_2003", "w_2003"], ["share", "ep_share_s_2003", "ep_2003", "s_2003"], ["sum", "w_2004", "w2004"], ["sum", "s_2004", "s2004"], ["sum", "ep_2004", "ep2004"], ["ratio", "s_over_w_2004", "s_2004", "w_2004"], ["share", "ep_share_s_2004", "ep_2004", "s_2004"], ["sum", "w_2005", "w2005"], ["sum", "s_2005", "s2005"], ["sum", "ep_2005", "ep2005"], ["ratio", "s_over_w_2005", "s_2005", "w_2005"], ["share", "ep_share_s_2005", "ep_2005", "s_2005"], ["sum", "w_2006", "w2006"], ["sum", "s_2006", "s2006"], ["sum", "ep_2006", "ep2006"], ["ratio", "s_over_w_2006", "s_2006", "w_2006"], ["share", "ep_share_s_2006", "ep_2006", "s_2006"], ["sum", "w_2007", "w2007"], ["sum", "s_2007", "s2007"], ["sum", "ep_2007", "ep2007"], ["ratio", "s_over_w_2007", "s_2007", "w_2007"], ["share", "ep_share_s_2007", "ep_2007", "s_2007"], ["sum", "w_2008", "w2008"], ["sum", "s_2008", "s2008"], ["sum", "ep_2008", "ep2008"], ["ratio", "s_over_w_2008", "s_2008", "w_2008"], ["share", "ep_share_s_2008", "ep_2008", "s_2008"], ["sum", "w_2009", "w2009"], ["sum", "s_2009", "s2009"], ["sum", "ep_2009", "ep2009"], ["ratio", "s_over_w_2009", "s_2009", "w_2009"], ["share", "ep_share_s_2009", "ep_2009", "s_2009"], ["sum", "w_2010", "w2010"], ["sum", "s_2010", "s2010"], ["sum", "ep_2010", "ep2010"], ["ratio", "s_over_w_2010", "s_2010", "w_2010"], ["share", "ep_share_s_2010", "ep_2010", "s_2010"], ["sum", "w_2011", "w2011"], ["sum", "s_2011", "s2011"], ["sum", "ep_2011", "ep2011"], ["ratio", "s_over_w_2011", "s_2011", "w_2011"], ["share", "ep_share_s_2011", "ep_2011", "s_2011"], ["sum", "w_2012", "w2012"], ["sum", "s_2012", "s2012"], ["sum", "ep_2012", "ep2012"], ["ratio", "s_over_w_2012", "s_2012", "w_2012"], ["share", "ep_share_s_2012", "ep_2012", "s_2012"], ["sum", "w_2013", "w2013"], ["sum", "s_2013", "s2013"], ["sum", "ep_2013", "ep2013"], ["ratio", "s_over_w_2013", "s_2013", "w_2013"], ["share", "ep_share_s_2013", "ep_2013", "s_2013"], ["sum", "w_2014", "w2014"], ["sum", "s_2014", "s2014"], ["sum", "ep_2014", "ep2014"], ["ratio", "s_over_w_2014", "s_2014", "w_2014"], ["share", "ep_share_s_2014", "ep_2014", "s_2014"], ["sum", "w_2015", "w2015"], ["sum", "s_2015", "s2015"], ["sum", "ep_2015", "ep2015"], ["ratio", "s_over_w_2015", "s_2015", "w_2015"], ["share", "ep_share_s_2015", "ep_2015", "s_2015"], ["sum", "w_2016", "w2016"], ["sum", "s_2016", "s2016"], ["sum", "ep_2016", "ep2016"], ["ratio", "s_over_w_2016", "s_2016", "w_2016"], ["share", "ep_share_s_2016", "ep_2016", "s_2016"], ["sum", "w_2017", "w2017"], ["sum", "s_2017", "s2017"], ["sum", "ep_2017", "ep2017"], ["ratio", "s_over_w_2017", "s_2017", "w_2017"], ["share", "ep_share_s_2017", "ep_2017", "s_2017"], ["sum", "w_2018", "w2018"], ["sum", "s_2018", "s2018"], ["sum", "ep_2018", "ep2018"], ["ratio", "s_over_w_2018", "s_2018", "w_2018"], ["share", "ep_share_s_2018", "ep_2018", "s_2018"], ["sum", "w_2019", "w2019"], ["sum", "s_2019", "s2019"], ["sum", "ep_2019", "ep2019"], ["ratio", "s_over_w_2019", "s_2019", "w_2019"], ["share", "ep_share_s_2019", "ep_2019", "s_2019"], ["sum", "w_2020", "w2020"], ["sum", "s_2020", "s2020"], ["sum", "ep_2020", "ep2020"], ["ratio", "s_over_w_2020", "s_2020", "w_2020"], ["share", "ep_share_s_2020", "ep_2020", "s_2020"], ["sum", "w_2021", "w2021"], ["sum", "s_2021", "s2021"], ["sum", "ep_2021", "ep2021"], ["ratio", "s_over_w_2021", "s_2021", "w_2021"], ["share", "ep_share_s_2021", "ep_2021", "s_2021"], ["sum", "w_2022", "w2022"], ["sum", "s_2022", "s2022"], ["sum", "ep_2022", "ep2022"], ["ratio", "s_over_w_2022", "s_2022", "w_2022"], ["share", "ep_share_s_2022", "ep_2022", "s_2022"], ["sum", "w_2023", "w2023"], ["sum", "s_2023", "s2023"], ["sum", "ep_2023", "ep2023"], ["ratio", "s_over_w_2023", "s_2023", "w_2023"], ["share", "ep_share_s_2023", "ep_2023", "s_2023"], ["sum", "w_2024", "w2024"], ["sum", "s_2024", "s2024"], ["sum", "ep_2024", "ep2024"], ["ratio", "s_over_w_2024", "s_2024", "w_2024"], ["share", "ep_share_s_2024", "ep_2024", "s_2024"], ["sum", "w_2025", "w2025"], ["sum", "s_2025", "s2025"], ["sum", "ep_2025", "ep2025"], ["ratio", "s_over_w_2025", "s_2025", "w_2025"], ["share", "ep_share_s_2025", "ep_2025", "s_2025"]]
EXPECTED = {"w_2002": 6850263.0, "s_2002": 5065520.0, "ep_2002": 2002420.0, "s_over_w_2002": 0.739463579719494, "ep_share_s_2002": 39.53039372068415, "w_2003": 7579755.0, "s_2003": 4620433.0, "ep_2003": 1749381.0, "s_over_w_2003": 0.6095755073877718, "ep_share_s_2003": 37.86184108718815, "w_2004": 7450590.0, "s_2004": 4646579.0, "ep_2004": 1747112.0, "s_over_w_2004": 0.6236524892659507, "ep_share_s_2004": 37.59996332785905, "w_2005": 7132574.0, "s_2005": 4915833.0, "ep_2005": 2162430.0, "s_over_w_2005": 0.6892088326037696, "ep_share_s_2005": 43.989085878222475, "w_2006": 6636006.0, "s_2006": 5061295.0, "ep_2006": 2333388.0, "s_over_w_2006": 0.7627019927347866, "ep_share_s_2006": 46.10258836918219, "w_2007": 7165371.0, "s_2007": 5111245.0, "ep_2007": 2358421.0, "s_over_w_2007": 0.7133259394384464, "ep_share_s_2007": 46.14181085038968, "w_2008": 7636545.0, "s_2008": 4995814.0, "ep_2008": 2210421.0, "s_over_w_2008": 0.654198200887967, "ep_share_s_2008": 44.24546230103843, "w_2009": 7461956.0, "s_2009": 4922292.0, "ep_2009": 2261131.0, "s_over_w_2009": 0.6596517052633385, "ep_share_s_2009": 45.93654744578339, "w_2010": 7782602.0, "s_2010": 5354269.0, "ep_2010": 2545849.0, "s_over_w_2010": 0.6879792902168195, "ep_share_s_2010": 47.548021961541345, "w_2011": 8055097.0, "s_2011": 5439632.0, "ep_2011": 2559438.0, "s_over_w_2011": 0.6753031031159525, "ep_share_s_2011": 47.0516755545228, "w_2012": 7798712.0, "s_2012": 5946944.0, "ep_2012": 2965507.0, "s_over_w_2012": 0.7625546372272755, "ep_share_s_2012": 49.866065663305385, "w_2013": 7949847.0, "s_2013": 5596626.0, "ep_2013": 2548804.0, "s_over_w_2013": 0.70399166172632, "ep_share_s_2013": 45.54179607499233, "w_2014": 8866195.0, "s_2014": 5559429.0, "ep_2014": 2461859.0, "s_over_w_2014": 0.6270366261964687, "ep_share_s_2014": 44.28258729448654, "w_2015": 8719319.0, "s_2015": 6020348.0, "ep_2015": 2958607.0, "s_over_w_2015": 0.6904608031888729, "ep_share_s_2015": 49.143454830185895, "w_2016": 8332123.0, "s_2016": 6395647.0, "ep_2016": 3261512.0, "s_over_w_2016": 0.7675891246444634, "ep_share_s_2016": 50.99581011897624, "w_2017": 8120313.0, "s_2017": 6145809.0, "ep_2017": 2954880.0, "s_over_w_2017": 0.7568438556494066, "ep_share_s_2017": 48.07959375242543, "w_2018": 9137669.0, "s_2018": 6727699.0, "ep_2018": 3361598.0, "s_over_w_2018": 0.736259871089662, "ep_share_s_2018": 49.9665338773331, "w_2019": 9442932.0, "s_2019": 6947169.0, "ep_2019": 3523133.0, "s_over_w_2019": 0.7357004159301369, "ep_share_s_2019": 50.713218578675715, "w_2020": 9560261.0, "s_2020": 7006807.0, "ep_2020": 3662946.0, "s_over_w_2020": 0.7329095931585968, "ep_share_s_2020": 52.2769643862033, "w_2021": 9619088.0, "s_2021": 7095887.0, "ep_2021": 3587859.0, "s_over_w_2021": 0.7376881259429169, "ep_share_s_2021": 50.56251600398936, "w_2022": 9642714.0, "s_2022": 7473398.0, "ep_2022": 3929641.0, "s_over_w_2022": 0.7750305567498943, "ep_share_s_2022": 52.581717178718435, "w_2023": 9653717.0, "s_2023": 7721206.0, "ep_2023": 4123907.0, "s_over_w_2023": 0.799816899542425, "ep_share_s_2023": 53.410140851053576, "w_2024": 9879144.0, "s_2024": 7901239.0, "ep_2024": 4262580.0, "s_over_w_2024": 0.7997898400914087, "ep_share_s_2024": 53.94824786340472, "w_2025": 10515840.0, "s_2025": 7777220.0, "ep_2025": 4114639.0, "s_over_w_2025": 0.7395719219767513, "ep_share_s_2025": 52.906295565767714}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q333.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
