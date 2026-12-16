"""Reprint the figures of question q349 of chain 920 from q349.csv alone.

How much do utilities spend helping homes use less electricity, for each home, and in which states most?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q349.py [q349.csv]
"""
import csv, os, sys

SPEC = [["sum", "usd", "us"], ["mean", "homes", "hus"], ["ratio", "usd_home", "usd", "homes"], ["sum", "usd_AL", "s_AL"], ["mean", "homes_AL", "h_AL"], ["ratio", "usd_home_AL", "usd_AL", "homes_AL"], ["sum", "usd_AR", "s_AR"], ["mean", "homes_AR", "h_AR"], ["ratio", "usd_home_AR", "usd_AR", "homes_AR"], ["sum", "usd_AZ", "s_AZ"], ["mean", "homes_AZ", "h_AZ"], ["ratio", "usd_home_AZ", "usd_AZ", "homes_AZ"], ["sum", "usd_CA", "s_CA"], ["mean", "homes_CA", "h_CA"], ["ratio", "usd_home_CA", "usd_CA", "homes_CA"], ["sum", "usd_CO", "s_CO"], ["mean", "homes_CO", "h_CO"], ["ratio", "usd_home_CO", "usd_CO", "homes_CO"], ["sum", "usd_CT", "s_CT"], ["mean", "homes_CT", "h_CT"], ["ratio", "usd_home_CT", "usd_CT", "homes_CT"], ["sum", "usd_DC", "s_DC"], ["mean", "homes_DC", "h_DC"], ["ratio", "usd_home_DC", "usd_DC", "homes_DC"], ["sum", "usd_DE", "s_DE"], ["mean", "homes_DE", "h_DE"], ["ratio", "usd_home_DE", "usd_DE", "homes_DE"], ["sum", "usd_FL", "s_FL"], ["mean", "homes_FL", "h_FL"], ["ratio", "usd_home_FL", "usd_FL", "homes_FL"], ["sum", "usd_GA", "s_GA"], ["mean", "homes_GA", "h_GA"], ["ratio", "usd_home_GA", "usd_GA", "homes_GA"], ["sum", "usd_HI", "s_HI"], ["mean", "homes_HI", "h_HI"], ["ratio", "usd_home_HI", "usd_HI", "homes_HI"], ["sum", "usd_IA", "s_IA"], ["mean", "homes_IA", "h_IA"], ["ratio", "usd_home_IA", "usd_IA", "homes_IA"], ["sum", "usd_ID", "s_ID"], ["mean", "homes_ID", "h_ID"], ["ratio", "usd_home_ID", "usd_ID", "homes_ID"], ["sum", "usd_IL", "s_IL"], ["mean", "homes_IL", "h_IL"], ["ratio", "usd_home_IL", "usd_IL", "homes_IL"], ["sum", "usd_IN", "s_IN"], ["mean", "homes_IN", "h_IN"], ["ratio", "usd_home_IN", "usd_IN", "homes_IN"], ["sum", "usd_KS", "s_KS"], ["mean", "homes_KS", "h_KS"], ["ratio", "usd_home_KS", "usd_KS", "homes_KS"], ["sum", "usd_KY", "s_KY"], ["mean", "homes_KY", "h_KY"], ["ratio", "usd_home_KY", "usd_KY", "homes_KY"], ["sum", "usd_LA", "s_LA"], ["mean", "homes_LA", "h_LA"], ["ratio", "usd_home_LA", "usd_LA", "homes_LA"], ["sum", "usd_MA", "s_MA"], ["mean", "homes_MA", "h_MA"], ["ratio", "usd_home_MA", "usd_MA", "homes_MA"], ["sum", "usd_MD", "s_MD"], ["mean", "homes_MD", "h_MD"], ["ratio", "usd_home_MD", "usd_MD", "homes_MD"], ["sum", "usd_ME", "s_ME"], ["mean", "homes_ME", "h_ME"], ["ratio", "usd_home_ME", "usd_ME", "homes_ME"], ["sum", "usd_MI", "s_MI"], ["mean", "homes_MI", "h_MI"], ["ratio", "usd_home_MI", "usd_MI", "homes_MI"], ["sum", "usd_MN", "s_MN"], ["mean", "homes_MN", "h_MN"], ["ratio", "usd_home_MN", "usd_MN", "homes_MN"], ["sum", "usd_MO", "s_MO"], ["mean", "homes_MO", "h_MO"], ["ratio", "usd_home_MO", "usd_MO", "homes_MO"], ["sum", "usd_MS", "s_MS"], ["mean", "homes_MS", "h_MS"], ["ratio", "usd_home_MS", "usd_MS", "homes_MS"], ["sum", "usd_MT", "s_MT"], ["mean", "homes_MT", "h_MT"], ["ratio", "usd_home_MT", "usd_MT", "homes_MT"], ["sum", "usd_NC", "s_NC"], ["mean", "homes_NC", "h_NC"], ["ratio", "usd_home_NC", "usd_NC", "homes_NC"], ["sum", "usd_ND", "s_ND"], ["mean", "homes_ND", "h_ND"], ["ratio", "usd_home_ND", "usd_ND", "homes_ND"], ["sum", "usd_NE", "s_NE"], ["mean", "homes_NE", "h_NE"], ["ratio", "usd_home_NE", "usd_NE", "homes_NE"], ["sum", "usd_NH", "s_NH"], ["mean", "homes_NH", "h_NH"], ["ratio", "usd_home_NH", "usd_NH", "homes_NH"], ["sum", "usd_NJ", "s_NJ"], ["mean", "homes_NJ", "h_NJ"], ["ratio", "usd_home_NJ", "usd_NJ", "homes_NJ"], ["sum", "usd_NM", "s_NM"], ["mean", "homes_NM", "h_NM"], ["ratio", "usd_home_NM", "usd_NM", "homes_NM"], ["sum", "usd_NV", "s_NV"], ["mean", "homes_NV", "h_NV"], ["ratio", "usd_home_NV", "usd_NV", "homes_NV"], ["sum", "usd_NY", "s_NY"], ["mean", "homes_NY", "h_NY"], ["ratio", "usd_home_NY", "usd_NY", "homes_NY"], ["sum", "usd_OH", "s_OH"], ["mean", "homes_OH", "h_OH"], ["ratio", "usd_home_OH", "usd_OH", "homes_OH"], ["sum", "usd_OK", "s_OK"], ["mean", "homes_OK", "h_OK"], ["ratio", "usd_home_OK", "usd_OK", "homes_OK"], ["sum", "usd_OR", "s_OR"], ["mean", "homes_OR", "h_OR"], ["ratio", "usd_home_OR", "usd_OR", "homes_OR"], ["sum", "usd_PA", "s_PA"], ["mean", "homes_PA", "h_PA"], ["ratio", "usd_home_PA", "usd_PA", "homes_PA"], ["sum", "usd_RI", "s_RI"], ["mean", "homes_RI", "h_RI"], ["ratio", "usd_home_RI", "usd_RI", "homes_RI"], ["sum", "usd_SC", "s_SC"], ["mean", "homes_SC", "h_SC"], ["ratio", "usd_home_SC", "usd_SC", "homes_SC"], ["sum", "usd_SD", "s_SD"], ["mean", "homes_SD", "h_SD"], ["ratio", "usd_home_SD", "usd_SD", "homes_SD"], ["sum", "usd_TN", "s_TN"], ["mean", "homes_TN", "h_TN"], ["ratio", "usd_home_TN", "usd_TN", "homes_TN"], ["sum", "usd_TX", "s_TX"], ["mean", "homes_TX", "h_TX"], ["ratio", "usd_home_TX", "usd_TX", "homes_TX"], ["sum", "usd_UT", "s_UT"], ["mean", "homes_UT", "h_UT"], ["ratio", "usd_home_UT", "usd_UT", "homes_UT"], ["sum", "usd_VA", "s_VA"], ["mean", "homes_VA", "h_VA"], ["ratio", "usd_home_VA", "usd_VA", "homes_VA"], ["sum", "usd_VT", "s_VT"], ["mean", "homes_VT", "h_VT"], ["ratio", "usd_home_VT", "usd_VT", "homes_VT"], ["sum", "usd_WA", "s_WA"], ["mean", "homes_WA", "h_WA"], ["ratio", "usd_home_WA", "usd_WA", "homes_WA"], ["sum", "usd_WI", "s_WI"], ["mean", "homes_WI", "h_WI"], ["ratio", "usd_home_WI", "usd_WI", "homes_WI"], ["sum", "usd_WV", "s_WV"], ["mean", "homes_WV", "h_WV"], ["ratio", "usd_home_WV", "usd_WV", "homes_WV"], ["sum", "usd_WY", "s_WY"], ["mean", "homes_WY", "h_WY"], ["ratio", "usd_home_WY", "usd_WY", "homes_WY"]]
EXPECTED = {"usd": 3464449629.0, "homes": 144800862.0, "usd_home": 23.925614676244123, "usd_AL": 11625600.0, "homes_AL": 2422978.9166666665, "usd_home_AL": 4.7980607342607575, "usd_AR": 40365666.0, "homes_AR": 1491029.0833333333, "usd_home_AR": 27.072353216450228, "usd_AZ": 70526349.0, "homes_AZ": 3203579.75, "usd_home_AZ": 22.0148566615206, "usd_CA": 324091605.0, "homes_CA": 14371584.333333334, "usd_home_CA": 22.550861302626505, "usd_CO": 89533726.0, "homes_CO": 2601457.3333333335, "usd_home_CO": 34.41675742775972, "usd_CT": 87749455.0, "homes_CT": 1581524.1666666667, "usd_home_CT": 55.4841063130556, "usd_DC": 8707300.0, "homes_DC": 324762.25, "usd_home_DC": 26.81130580909573, "usd_DE": 12913315.0, "homes_DE": 481800.8333333333, "usd_home_DE": 26.802184858542862, "usd_FL": 56229015.0, "homes_FL": 10682968.5, "usd_home_FL": 5.263426078622248, "usd_GA": 35813719.0, "homes_GA": 4870225.583333333, "usd_home_GA": 7.35360578010187, "usd_HI": 16798185.0, "homes_HI": 448868.9166666667, "usd_home_HI": 37.42336431924168, "usd_IA": 15619563.0, "homes_IA": 1460587.1666666667, "usd_home_IA": 10.694030015097809, "usd_ID": 10888484.0, "homes_ID": 887744.6666666666, "usd_home_ID": 12.265333049968573, "usd_IL": 235372766.0, "homes_IL": 5423182.416666667, "usd_home_IL": 43.401226054400496, "usd_IN": 44297514.0, "homes_IN": 3084068.5, "usd_home_IN": 14.36333661201105, "usd_KS": 7903285.0, "homes_KS": 1326775.5, "usd_home_KS": 5.956761336036127, "usd_KY": 23334843.0, "homes_KY": 2088932.3333333333, "usd_home_KY": 11.170703151865299, "usd_LA": 32273963.0, "homes_LA": 2156710.75, "usd_home_LA": 14.96443739615987, "usd_MA": 246280646.0, "homes_MA": 2919186.5833333335, "usd_home_MA": 84.3661886520386, "usd_MD": 175670421.0, "homes_MD": 2471218.5, "usd_home_MD": 71.0865595251897, "usd_ME": 18968423.0, "homes_ME": 749230.1666666666, "usd_home_ME": 25.31721738379906, "usd_MI": 158009075.0, "homes_MI": 4538578.916666667, "usd_home_MI": 34.81465848698932, "usd_MN": 64113123.0, "homes_MN": 2605550.75, "usd_home_MN": 24.60636124627394, "usd_MO": 25166158.0, "homes_MO": 2953505.1666666665, "usd_home_MO": 8.52077669747319, "usd_MS": 12122560.0, "homes_MS": 1347949.25, "usd_home_MS": 8.99333561704938, "usd_MT": 6713327.0, "homes_MT": 565902.6666666666, "usd_home_MT": 11.863041818734436, "usd_NC": 129669108.0, "homes_NC": 5162891.416666667, "usd_home_NC": 25.115598515476556, "usd_ND": 39071.0, "homes_ND": 400160.3333333333, "usd_home_ND": 0.09763836328938151, "usd_NE": 5056185.0, "homes_NE": 915753.6666666666, "usd_home_NE": 5.521337433902349, "usd_NH": 36850491.0, "homes_NH": 658104.0833333334, "usd_home_NH": 55.99492836049617, "usd_NJ": 399734622.0, "homes_NJ": 3782912.25, "usd_home_NJ": 105.66848913822942, "usd_NM": 26955337.0, "homes_NM": 946306.25, "usd_home_NM": 28.48479231749764, "usd_NV": 13699008.0, "homes_NV": 1335578.1666666667, "usd_home_NV": 10.256987080127221, "usd_NY": 283457476.0, "homes_NY": 7462706.916666667, "usd_home_NY": 37.98319821014901, "usd_OH": 14772168.0, "homes_OH": 5149875.583333333, "usd_home_OH": 2.86845143362444, "usd_OK": 41192251.0, "homes_OK": 1897460.3333333333, "usd_home_OK": 21.709150002433077, "usd_OR": 45026950.0, "homes_OR": 1889289.0833333333, "usd_home_OR": 23.832747670651603, "usd_PA": 83787598.0, "homes_PA": 5565990.0, "usd_home_PA": 15.053494167255062, "usd_RI": 29296785.0, "homes_RI": 464880.0, "usd_home_RI": 63.02010196179659, "usd_SC": 49941511.0, "homes_SC": 2629290.0, "usd_home_SC": 18.99429541815471, "usd_SD": 929096.0, "homes_SD": 446015.0, "usd_home_SD": 2.083104828312949, "usd_TN": 38582000.0, "homes_TN": 3199487.6666666665, "usd_home_TN": 12.058805665031995, "usd_TX": 141975174.0, "homes_TX": 12794150.333333334, "usd_home_TX": 11.096881801529557, "usd_UT": 33066042.0, "homes_UT": 1305509.9166666667, "usd_home_UT": 25.328066510920795, "usd_VA": 57938170.0, "homes_VA": 3684498.5, "usd_home_VA": 15.724845592961973, "usd_VT": 23538959.0, "homes_VT": 313954.25, "usd_home_VT": 74.97576159583761, "usd_WA": 132566577.0, "homes_WA": 3407720.5833333335, "usd_home_WA": 38.90183298723606, "usd_WI": 40459965.0, "homes_WI": 2867569.25, "usd_home_WI": 14.109498837735131, "usd_WV": 800500.0, "homes_WV": 866816.6666666666, "usd_home_WV": 0.9234940106520025, "usd_WY": 1713176.0, "homes_WY": 292566.1666666667, "usd_home_WY": 5.855687345939408}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q349.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
