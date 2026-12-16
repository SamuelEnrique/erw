"""Reprint the figures of question q348 of chain 920 from q348.csv alone.

How many American homes pay a different price for electricity at different hours of the day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q348.py [q348.csv]
"""
import csv, os, sys

SPEC = [["sum", "enrolled_2015", "e2015"], ["sum", "enrolled_2020", "e2020"], ["sum", "enrolled_2025", "e2025"], ["mean", "homes_2015", "h2015"], ["share", "share_2015", "enrolled_2015", "homes_2015"], ["mean", "homes_2025", "h2025"], ["share", "share_2025", "enrolled_2025", "homes_2025"], ["sum", "en_AK", "st2025_AK"], ["mean", "hm_AK", "sh_AK"], ["share", "sh_AK", "en_AK", "hm_AK"], ["sum", "en_AL", "st2025_AL"], ["mean", "hm_AL", "sh_AL"], ["share", "sh_AL", "en_AL", "hm_AL"], ["sum", "en_AR", "st2025_AR"], ["mean", "hm_AR", "sh_AR"], ["share", "sh_AR", "en_AR", "hm_AR"], ["sum", "en_AZ", "st2025_AZ"], ["mean", "hm_AZ", "sh_AZ"], ["share", "sh_AZ", "en_AZ", "hm_AZ"], ["sum", "en_CA", "st2025_CA"], ["mean", "hm_CA", "sh_CA"], ["share", "sh_CA", "en_CA", "hm_CA"], ["sum", "en_CO", "st2025_CO"], ["mean", "hm_CO", "sh_CO"], ["share", "sh_CO", "en_CO", "hm_CO"], ["sum", "en_CT", "st2025_CT"], ["mean", "hm_CT", "sh_CT"], ["share", "sh_CT", "en_CT", "hm_CT"], ["sum", "en_DC", "st2025_DC"], ["mean", "hm_DC", "sh_DC"], ["share", "sh_DC", "en_DC", "hm_DC"], ["sum", "en_DE", "st2025_DE"], ["mean", "hm_DE", "sh_DE"], ["share", "sh_DE", "en_DE", "hm_DE"], ["sum", "en_FL", "st2025_FL"], ["mean", "hm_FL", "sh_FL"], ["share", "sh_FL", "en_FL", "hm_FL"], ["sum", "en_GA", "st2025_GA"], ["mean", "hm_GA", "sh_GA"], ["share", "sh_GA", "en_GA", "hm_GA"], ["sum", "en_HI", "st2025_HI"], ["mean", "hm_HI", "sh_HI"], ["share", "sh_HI", "en_HI", "hm_HI"], ["sum", "en_IA", "st2025_IA"], ["mean", "hm_IA", "sh_IA"], ["share", "sh_IA", "en_IA", "hm_IA"], ["sum", "en_ID", "st2025_ID"], ["mean", "hm_ID", "sh_ID"], ["share", "sh_ID", "en_ID", "hm_ID"], ["sum", "en_IL", "st2025_IL"], ["mean", "hm_IL", "sh_IL"], ["share", "sh_IL", "en_IL", "hm_IL"], ["sum", "en_IN", "st2025_IN"], ["mean", "hm_IN", "sh_IN"], ["share", "sh_IN", "en_IN", "hm_IN"], ["sum", "en_KS", "st2025_KS"], ["mean", "hm_KS", "sh_KS"], ["share", "sh_KS", "en_KS", "hm_KS"], ["sum", "en_KY", "st2025_KY"], ["mean", "hm_KY", "sh_KY"], ["share", "sh_KY", "en_KY", "hm_KY"], ["sum", "en_LA", "st2025_LA"], ["mean", "hm_LA", "sh_LA"], ["share", "sh_LA", "en_LA", "hm_LA"], ["sum", "en_MA", "st2025_MA"], ["mean", "hm_MA", "sh_MA"], ["share", "sh_MA", "en_MA", "hm_MA"], ["sum", "en_MD", "st2025_MD"], ["mean", "hm_MD", "sh_MD"], ["share", "sh_MD", "en_MD", "hm_MD"], ["sum", "en_ME", "st2025_ME"], ["mean", "hm_ME", "sh_ME"], ["share", "sh_ME", "en_ME", "hm_ME"], ["sum", "en_MI", "st2025_MI"], ["mean", "hm_MI", "sh_MI"], ["share", "sh_MI", "en_MI", "hm_MI"], ["sum", "en_MN", "st2025_MN"], ["mean", "hm_MN", "sh_MN"], ["share", "sh_MN", "en_MN", "hm_MN"], ["sum", "en_MO", "st2025_MO"], ["mean", "hm_MO", "sh_MO"], ["share", "sh_MO", "en_MO", "hm_MO"], ["sum", "en_MS", "st2025_MS"], ["mean", "hm_MS", "sh_MS"], ["share", "sh_MS", "en_MS", "hm_MS"], ["sum", "en_MT", "st2025_MT"], ["mean", "hm_MT", "sh_MT"], ["share", "sh_MT", "en_MT", "hm_MT"], ["sum", "en_NC", "st2025_NC"], ["mean", "hm_NC", "sh_NC"], ["share", "sh_NC", "en_NC", "hm_NC"], ["sum", "en_ND", "st2025_ND"], ["mean", "hm_ND", "sh_ND"], ["share", "sh_ND", "en_ND", "hm_ND"], ["sum", "en_NE", "st2025_NE"], ["mean", "hm_NE", "sh_NE"], ["share", "sh_NE", "en_NE", "hm_NE"], ["sum", "en_NH", "st2025_NH"], ["mean", "hm_NH", "sh_NH"], ["share", "sh_NH", "en_NH", "hm_NH"], ["sum", "en_NJ", "st2025_NJ"], ["mean", "hm_NJ", "sh_NJ"], ["share", "sh_NJ", "en_NJ", "hm_NJ"], ["sum", "en_NM", "st2025_NM"], ["mean", "hm_NM", "sh_NM"], ["share", "sh_NM", "en_NM", "hm_NM"], ["sum", "en_NV", "st2025_NV"], ["mean", "hm_NV", "sh_NV"], ["share", "sh_NV", "en_NV", "hm_NV"], ["sum", "en_NY", "st2025_NY"], ["mean", "hm_NY", "sh_NY"], ["share", "sh_NY", "en_NY", "hm_NY"], ["sum", "en_OH", "st2025_OH"], ["mean", "hm_OH", "sh_OH"], ["share", "sh_OH", "en_OH", "hm_OH"], ["sum", "en_OK", "st2025_OK"], ["mean", "hm_OK", "sh_OK"], ["share", "sh_OK", "en_OK", "hm_OK"], ["sum", "en_OR", "st2025_OR"], ["mean", "hm_OR", "sh_OR"], ["share", "sh_OR", "en_OR", "hm_OR"], ["sum", "en_PA", "st2025_PA"], ["mean", "hm_PA", "sh_PA"], ["share", "sh_PA", "en_PA", "hm_PA"], ["sum", "en_RI", "st2025_RI"], ["mean", "hm_RI", "sh_RI"], ["share", "sh_RI", "en_RI", "hm_RI"], ["sum", "en_SC", "st2025_SC"], ["mean", "hm_SC", "sh_SC"], ["share", "sh_SC", "en_SC", "hm_SC"], ["sum", "en_SD", "st2025_SD"], ["mean", "hm_SD", "sh_SD"], ["share", "sh_SD", "en_SD", "hm_SD"], ["sum", "en_TN", "st2025_TN"], ["mean", "hm_TN", "sh_TN"], ["share", "sh_TN", "en_TN", "hm_TN"], ["sum", "en_TX", "st2025_TX"], ["mean", "hm_TX", "sh_TX"], ["share", "sh_TX", "en_TX", "hm_TX"], ["sum", "en_UT", "st2025_UT"], ["mean", "hm_UT", "sh_UT"], ["share", "sh_UT", "en_UT", "hm_UT"], ["sum", "en_VA", "st2025_VA"], ["mean", "hm_VA", "sh_VA"], ["share", "sh_VA", "en_VA", "hm_VA"], ["sum", "en_VT", "st2025_VT"], ["mean", "hm_VT", "sh_VT"], ["share", "sh_VT", "en_VT", "hm_VT"], ["sum", "en_WA", "st2025_WA"], ["mean", "hm_WA", "sh_WA"], ["share", "sh_WA", "en_WA", "hm_WA"], ["sum", "en_WI", "st2025_WI"], ["mean", "hm_WI", "sh_WI"], ["share", "sh_WI", "en_WI", "hm_WI"], ["sum", "en_WV", "st2025_WV"], ["mean", "hm_WV", "sh_WV"], ["share", "sh_WV", "en_WV", "hm_WV"], ["sum", "en_WY", "st2025_WY"], ["mean", "hm_WY", "sh_WY"], ["share", "sh_WY", "en_WY", "hm_WY"]]
EXPECTED = {"enrolled_2015": 5866858.0, "enrolled_2020": 9978213.0, "enrolled_2025": 18422966.0, "homes_2015": 129811667.41666667, "share_2015": 4.519515168978368, "homes_2025": 144800862.0, "share_2025": 12.722967077364498, "en_AK": 411.0, "hm_AK": 301472.5833333333, "sh_AK": 0.1363308050953224, "en_AL": 6180.0, "hm_AL": 2422978.9166666665, "sh_AL": 0.2550579353988739, "en_AR": 116534.0, "hm_AR": 1491029.0833333333, "sh_AR": 7.815675851169682, "en_AZ": 1208178.0, "hm_AZ": 3203579.75, "sh_AZ": 37.71337360963154, "en_CA": 7000315.0, "hm_CA": 14371584.333333334, "sh_CA": 48.70941740058212, "en_CO": 1515338.0, "hm_CO": 2601457.3333333335, "sh_CO": 58.249581132216655, "en_CT": 71671.0, "hm_CT": 1581524.1666666667, "sh_CT": 4.531767614468953, "en_DC": 0.0, "hm_DC": 324762.25, "sh_DC": 0.0, "en_DE": 262644.0, "hm_DE": 481800.8333333333, "sh_DE": 54.51298167811388, "en_FL": 9562.0, "hm_FL": 10682968.5, "sh_FL": 0.08950695679763541, "en_GA": 81864.0, "hm_GA": 4870225.583333333, "sh_GA": 1.6809077649329283, "en_HI": 19155.0, "hm_HI": 448868.9166666667, "sh_HI": 4.267392837589742, "en_IA": 87149.0, "hm_IA": 1460587.1666666667, "sh_IA": 5.966709963561458, "en_ID": 10514.0, "hm_ID": 887744.6666666666, "sh_ID": 1.1843495539633395, "en_IL": 551197.0, "hm_IL": 5423182.416666667, "sh_IL": 10.163718600098107, "en_IN": 120570.0, "hm_IN": 3084068.5, "sh_IN": 3.909446239602006, "en_KS": 28923.0, "hm_KS": 1326775.5, "sh_KS": 2.1799467958219005, "en_KY": 7130.0, "hm_KY": 2088932.3333333333, "sh_KY": 0.34132268844834135, "en_LA": 210727.0, "hm_LA": 2156710.75, "sh_LA": 9.770758549796257, "en_MA": 5782.0, "hm_MA": 2919186.5833333335, "sh_MA": 0.1980688741518435, "en_MD": 1706752.0, "hm_MD": 2471218.5, "sh_MD": 69.06520002177064, "en_ME": 9990.0, "hm_ME": 749230.1666666666, "sh_ME": 1.3333686288214504, "en_MI": 1771633.0, "hm_MI": 4538578.916666667, "sh_MI": 39.03497179467721, "en_MN": 82871.0, "hm_MN": 2605550.75, "sh_MN": 3.1805559726671992, "en_MO": 1572054.0, "hm_MO": 2953505.1666666665, "sh_MO": 53.226722530985924, "en_MS": 29076.0, "hm_MS": 1347949.25, "sh_MS": 2.157054503350182, "en_MT": 96040.0, "hm_MT": 565902.6666666666, "sh_MT": 16.971116352164213, "en_NC": 253278.0, "hm_NC": 5162891.416666667, "sh_NC": 4.905739430861876, "en_ND": 34948.0, "hm_ND": 400160.3333333333, "sh_ND": 8.733499322354957, "en_NE": 2506.0, "hm_NE": 915753.6666666666, "sh_NE": 0.27365437794224867, "en_NH": 819.0, "hm_NH": 658104.0833333334, "sh_NH": 0.12444839968956277, "en_NJ": 14445.0, "hm_NJ": 3782912.25, "sh_NJ": 0.3818486669893017, "en_NM": 10849.0, "hm_NM": 946306.25, "sh_NM": 1.146457608200305, "en_NV": 21696.0, "hm_NV": 1335578.1666666667, "sh_NV": 1.6244650100973745, "en_NY": 142896.0, "hm_NY": 7462706.916666667, "sh_NY": 1.9148011786563193, "en_OH": 36905.0, "hm_OH": 5149875.583333333, "sh_OH": 0.7166192542483267, "en_OK": 627903.0, "hm_OK": 1897460.3333333333, "sh_OK": 33.09175896694195, "en_OR": 26497.0, "hm_OR": 1889289.0833333333, "sh_OR": 1.402485211699339, "en_PA": 8577.0, "hm_PA": 5565990.0, "sh_PA": 0.1540965758113112, "en_RI": 34.0, "hm_RI": 464880.0, "sh_RI": 0.007313715367406642, "en_SC": 201275.0, "hm_SC": 2629290.0, "sh_SC": 7.655108413297887, "en_SD": 13667.0, "hm_SD": 446015.0, "sh_SD": 3.064246718159703, "en_TN": 10152.0, "hm_TN": 3199487.6666666665, "sh_TN": 0.31730080118035564, "en_TX": 341818.0, "hm_TX": 12794150.333333334, "sh_TX": 2.6716740939759163, "en_UT": 5292.0, "hm_UT": 1305509.9166666667, "sh_UT": 0.40535885116154163, "en_VA": 21896.0, "hm_VA": 3684498.5, "sh_VA": 0.5942735490325209, "en_VT": 9282.0, "hm_VT": 313954.25, "sh_VT": 2.956481716683243, "en_WA": 344.0, "hm_WA": 3407720.5833333335, "sh_WA": 0.010094724364504943, "en_WI": 51137.0, "hm_WI": 2867569.25, "sh_WI": 1.7832873608893665, "en_WV": 2670.0, "hm_WV": 866816.6666666666, "sh_WV": 0.30802361129804456, "en_WY": 1820.0, "hm_WY": 292566.1666666667, "sh_WY": 0.6220815006519892}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q348.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
