"""Reprint the figures of question q376 of chain 920 from q376.csv alone.

How many American homes have a smart meter, state by state?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q376.py [q376.csv]
"""
import csv, os, sys

SPEC = [["sum", "ami_2013", "ami2013"], ["sum", "all_2013", "all2013"], ["share", "share_2013", "ami_2013", "all_2013"], ["sum", "ami_2019", "ami2019"], ["sum", "all_2019", "all2019"], ["share", "share_2019", "ami_2019", "all_2019"], ["sum", "ami_AK", "ami_AK"], ["sum", "all_AK", "all_AK"], ["share", "sh_AK", "ami_AK", "all_AK"], ["sum", "ami_AL", "ami_AL"], ["sum", "all_AL", "all_AL"], ["share", "sh_AL", "ami_AL", "all_AL"], ["sum", "ami_AR", "ami_AR"], ["sum", "all_AR", "all_AR"], ["share", "sh_AR", "ami_AR", "all_AR"], ["sum", "ami_AZ", "ami_AZ"], ["sum", "all_AZ", "all_AZ"], ["share", "sh_AZ", "ami_AZ", "all_AZ"], ["sum", "ami_CA", "ami_CA"], ["sum", "all_CA", "all_CA"], ["share", "sh_CA", "ami_CA", "all_CA"], ["sum", "ami_CO", "ami_CO"], ["sum", "all_CO", "all_CO"], ["share", "sh_CO", "ami_CO", "all_CO"], ["sum", "ami_CT", "ami_CT"], ["sum", "all_CT", "all_CT"], ["share", "sh_CT", "ami_CT", "all_CT"], ["sum", "ami_DC", "ami_DC"], ["sum", "all_DC", "all_DC"], ["share", "sh_DC", "ami_DC", "all_DC"], ["sum", "ami_DE", "ami_DE"], ["sum", "all_DE", "all_DE"], ["share", "sh_DE", "ami_DE", "all_DE"], ["sum", "ami_FL", "ami_FL"], ["sum", "all_FL", "all_FL"], ["share", "sh_FL", "ami_FL", "all_FL"], ["sum", "ami_GA", "ami_GA"], ["sum", "all_GA", "all_GA"], ["share", "sh_GA", "ami_GA", "all_GA"], ["sum", "ami_HI", "ami_HI"], ["sum", "all_HI", "all_HI"], ["share", "sh_HI", "ami_HI", "all_HI"], ["sum", "ami_IA", "ami_IA"], ["sum", "all_IA", "all_IA"], ["share", "sh_IA", "ami_IA", "all_IA"], ["sum", "ami_ID", "ami_ID"], ["sum", "all_ID", "all_ID"], ["share", "sh_ID", "ami_ID", "all_ID"], ["sum", "ami_IL", "ami_IL"], ["sum", "all_IL", "all_IL"], ["share", "sh_IL", "ami_IL", "all_IL"], ["sum", "ami_IN", "ami_IN"], ["sum", "all_IN", "all_IN"], ["share", "sh_IN", "ami_IN", "all_IN"], ["sum", "ami_KS", "ami_KS"], ["sum", "all_KS", "all_KS"], ["share", "sh_KS", "ami_KS", "all_KS"], ["sum", "ami_KY", "ami_KY"], ["sum", "all_KY", "all_KY"], ["share", "sh_KY", "ami_KY", "all_KY"], ["sum", "ami_LA", "ami_LA"], ["sum", "all_LA", "all_LA"], ["share", "sh_LA", "ami_LA", "all_LA"], ["sum", "ami_MA", "ami_MA"], ["sum", "all_MA", "all_MA"], ["share", "sh_MA", "ami_MA", "all_MA"], ["sum", "ami_MD", "ami_MD"], ["sum", "all_MD", "all_MD"], ["share", "sh_MD", "ami_MD", "all_MD"], ["sum", "ami_ME", "ami_ME"], ["sum", "all_ME", "all_ME"], ["share", "sh_ME", "ami_ME", "all_ME"], ["sum", "ami_MI", "ami_MI"], ["sum", "all_MI", "all_MI"], ["share", "sh_MI", "ami_MI", "all_MI"], ["sum", "ami_MN", "ami_MN"], ["sum", "all_MN", "all_MN"], ["share", "sh_MN", "ami_MN", "all_MN"], ["sum", "ami_MO", "ami_MO"], ["sum", "all_MO", "all_MO"], ["share", "sh_MO", "ami_MO", "all_MO"], ["sum", "ami_MS", "ami_MS"], ["sum", "all_MS", "all_MS"], ["share", "sh_MS", "ami_MS", "all_MS"], ["sum", "ami_MT", "ami_MT"], ["sum", "all_MT", "all_MT"], ["share", "sh_MT", "ami_MT", "all_MT"], ["sum", "ami_NC", "ami_NC"], ["sum", "all_NC", "all_NC"], ["share", "sh_NC", "ami_NC", "all_NC"], ["sum", "ami_ND", "ami_ND"], ["sum", "all_ND", "all_ND"], ["share", "sh_ND", "ami_ND", "all_ND"], ["sum", "ami_NE", "ami_NE"], ["sum", "all_NE", "all_NE"], ["share", "sh_NE", "ami_NE", "all_NE"], ["sum", "ami_NH", "ami_NH"], ["sum", "all_NH", "all_NH"], ["share", "sh_NH", "ami_NH", "all_NH"], ["sum", "ami_NJ", "ami_NJ"], ["sum", "all_NJ", "all_NJ"], ["share", "sh_NJ", "ami_NJ", "all_NJ"], ["sum", "ami_NM", "ami_NM"], ["sum", "all_NM", "all_NM"], ["share", "sh_NM", "ami_NM", "all_NM"], ["sum", "ami_NV", "ami_NV"], ["sum", "all_NV", "all_NV"], ["share", "sh_NV", "ami_NV", "all_NV"], ["sum", "ami_NY", "ami_NY"], ["sum", "all_NY", "all_NY"], ["share", "sh_NY", "ami_NY", "all_NY"], ["sum", "ami_OH", "ami_OH"], ["sum", "all_OH", "all_OH"], ["share", "sh_OH", "ami_OH", "all_OH"], ["sum", "ami_OK", "ami_OK"], ["sum", "all_OK", "all_OK"], ["share", "sh_OK", "ami_OK", "all_OK"], ["sum", "ami_OR", "ami_OR"], ["sum", "all_OR", "all_OR"], ["share", "sh_OR", "ami_OR", "all_OR"], ["sum", "ami_PA", "ami_PA"], ["sum", "all_PA", "all_PA"], ["share", "sh_PA", "ami_PA", "all_PA"], ["sum", "ami_RI", "ami_RI"], ["sum", "all_RI", "all_RI"], ["share", "sh_RI", "ami_RI", "all_RI"], ["sum", "ami_SC", "ami_SC"], ["sum", "all_SC", "all_SC"], ["share", "sh_SC", "ami_SC", "all_SC"], ["sum", "ami_SD", "ami_SD"], ["sum", "all_SD", "all_SD"], ["share", "sh_SD", "ami_SD", "all_SD"], ["sum", "ami_TN", "ami_TN"], ["sum", "all_TN", "all_TN"], ["share", "sh_TN", "ami_TN", "all_TN"], ["sum", "ami_TX", "ami_TX"], ["sum", "all_TX", "all_TX"], ["share", "sh_TX", "ami_TX", "all_TX"], ["sum", "ami_UT", "ami_UT"], ["sum", "all_UT", "all_UT"], ["share", "sh_UT", "ami_UT", "all_UT"], ["sum", "ami_VA", "ami_VA"], ["sum", "all_VA", "all_VA"], ["share", "sh_VA", "ami_VA", "all_VA"], ["sum", "ami_VT", "ami_VT"], ["sum", "all_VT", "all_VT"], ["share", "sh_VT", "ami_VT", "all_VT"], ["sum", "ami_WA", "ami_WA"], ["sum", "all_WA", "all_WA"], ["share", "sh_WA", "ami_WA", "all_WA"], ["sum", "ami_WI", "ami_WI"], ["sum", "all_WI", "all_WI"], ["share", "sh_WI", "ami_WI", "all_WI"], ["sum", "ami_WV", "ami_WV"], ["sum", "all_WV", "all_WV"], ["share", "sh_WV", "ami_WV", "all_WV"], ["sum", "ami_WY", "ami_WY"], ["sum", "all_WY", "all_WY"], ["share", "sh_WY", "ami_WY", "all_WY"]]
EXPECTED = {"ami_2013": 47321995.0, "all_2013": 121872759.0, "share_2013": 38.8290175657712, "ami_2019": 83539594.0, "all_2019": 137069095.0, "share_2019": 60.94706760849336, "ami_AK": 197206.0, "all_AK": 287026.0, "sh_AK": 68.70666768864145, "ami_AL": 1782479.0, "all_AL": 2249848.0, "sh_AL": 79.22664108864244, "ami_AR": 645497.0, "all_AR": 1429122.0, "sh_AR": 45.16738249078805, "ami_AZ": 2453258.0, "all_AZ": 2938084.0, "sh_AZ": 83.4985657319532, "ami_CA": 11615373.0, "all_CA": 13784218.0, "sh_CA": 84.265737816973, "ami_CO": 730278.0, "all_CO": 2519633.0, "sh_CO": 28.98350672498733, "ami_CT": 271418.0, "all_CT": 1533830.0, "sh_CT": 17.695442128527933, "ami_DC": 288218.0, "all_DC": 289415.0, "sh_DC": 99.58640706252268, "ami_DE": 343168.0, "all_DE": 444233.0, "sh_DE": 77.24955147411382, "ami_FL": 7176534.0, "all_FL": 9677371.0, "sh_FL": 74.15788854224975, "ami_GA": 3944074.0, "all_GA": 4421032.0, "sh_GA": 89.21161393991267, "ami_HI": 27676.0, "all_HI": 439019.0, "sh_HI": 6.3040551775663465, "ami_IA": 618055.0, "all_IA": 1403979.0, "sh_IA": 44.02166983979105, "ami_ID": 543246.0, "all_ID": 766074.0, "sh_ID": 70.91299273960479, "ami_IL": 4971193.0, "all_IL": 5355307.0, "sh_IL": 92.82741400259593, "ami_IN": 1587745.0, "all_IN": 2923629.0, "sh_IN": 54.30733516461904, "ami_KS": 1111103.0, "all_KS": 1286223.0, "sh_KS": 86.38494257994142, "ami_KY": 869026.0, "all_KY": 2009073.0, "sh_KY": 43.25507335970371, "ami_LA": 744878.0, "all_LA": 2109989.0, "sh_LA": 35.302458922771635, "ami_MA": 153289.0, "all_MA": 3002152.0, "sh_MA": 5.10597065038679, "ami_MD": 2077050.0, "all_MD": 2386875.0, "sh_MD": 87.01963864886095, "ami_ME": 668929.0, "all_ME": 722349.0, "sh_ME": 92.60468277799235, "ami_MI": 4336436.0, "all_MI": 4764134.0, "sh_MI": 91.02254470592138, "ami_MN": 835209.0, "all_MN": 2577784.0, "sh_MN": 32.400270930380515, "ami_MO": 1164668.0, "all_MO": 2837416.0, "sh_MO": 41.04678341138557, "ami_MS": 654202.0, "all_MS": 1295514.0, "sh_MS": 50.49748593994353, "ami_MT": 131060.0, "all_MT": 516890.0, "sh_MT": 25.35549149722378, "ami_NC": 2843840.0, "all_NC": 4660748.0, "sh_NC": 61.01681532663855, "ami_ND": 109720.0, "all_ND": 417083.0, "sh_ND": 26.306514530680943, "ami_NE": 215892.0, "all_NE": 865542.0, "sh_NE": 24.94298370269727, "ami_NH": 140676.0, "all_NH": 638016.0, "sh_NH": 22.04897682816732, "ami_NJ": 87369.0, "all_NJ": 3109693.0, "sh_NJ": 2.8095699479016094, "ami_NM": 108834.0, "all_NM": 921854.0, "sh_NM": 11.80599097037058, "ami_NV": 1176552.0, "all_NV": 1223221.0, "sh_NV": 96.1847450297207, "ami_NY": 564270.0, "all_NY": 7246970.0, "sh_NY": 7.786288614414024, "ami_OH": 1912945.0, "all_OH": 5029346.0, "sh_OH": 38.0356610978843, "ami_OK": 1554176.0, "all_OK": 1796414.0, "sh_OK": 86.51546915132036, "ami_OR": 1594364.0, "all_OR": 1787064.0, "sh_OR": 89.21695026031524, "ami_PA": 5369299.0, "all_PA": 5493944.0, "sh_PA": 97.73122914976928, "ami_RI": 1278.0, "all_RI": 502187.0, "sh_RI": 0.25448687441132484, "ami_SC": 1117886.0, "all_SC": 2344282.0, "sh_SC": 47.68564532765256, "ami_SD": 214398.0, "all_SD": 418029.0, "sh_SD": 51.287829313277314, "ami_TN": 2530536.0, "all_TN": 2929154.0, "sh_TN": 86.39136078198688, "ami_TX": 9713074.0, "all_TX": 11487657.0, "sh_TX": 84.5522633553561, "ami_UT": 118274.0, "all_UT": 1124046.0, "sh_UT": 10.522167242265885, "ami_VA": 1161913.0, "all_VA": 3482622.0, "sh_VA": 33.3631671769144, "ami_VT": 258355.0, "all_VT": 332796.0, "sh_VT": 77.63164220723807, "ami_WA": 1190537.0, "all_WA": 3184689.0, "sh_WA": 37.383147930614264, "ami_WI": 1507432.0, "all_WI": 2962926.0, "sh_WI": 50.87646468389693, "ami_WV": 15862.0, "all_WV": 864398.0, "sh_WV": 1.8350343244662761, "ami_WY": 90844.0, "all_WY": 276195.0, "sh_WY": 32.891254367385365}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q376.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
