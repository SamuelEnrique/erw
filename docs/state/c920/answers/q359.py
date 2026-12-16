"""Reprint the figures of question q359 of chain 920 from q359.csv alone.

In which state does each person buy the most gasoline in a year, and the least?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q359.py [q359.csv]
"""
import csv, os, sys

SPEC = [["sum", "gal_AK", "g_AK"], ["sum", "pop_AK", "p_AK"], ["ratio", "gal_person_AK", "gal_AK", "pop_AK"], ["sum", "gal_AL", "g_AL"], ["sum", "pop_AL", "p_AL"], ["ratio", "gal_person_AL", "gal_AL", "pop_AL"], ["sum", "gal_AR", "g_AR"], ["sum", "pop_AR", "p_AR"], ["ratio", "gal_person_AR", "gal_AR", "pop_AR"], ["sum", "gal_AZ", "g_AZ"], ["sum", "pop_AZ", "p_AZ"], ["ratio", "gal_person_AZ", "gal_AZ", "pop_AZ"], ["sum", "gal_CA", "g_CA"], ["sum", "pop_CA", "p_CA"], ["ratio", "gal_person_CA", "gal_CA", "pop_CA"], ["sum", "gal_CO", "g_CO"], ["sum", "pop_CO", "p_CO"], ["ratio", "gal_person_CO", "gal_CO", "pop_CO"], ["sum", "gal_CT", "g_CT"], ["sum", "pop_CT", "p_CT"], ["ratio", "gal_person_CT", "gal_CT", "pop_CT"], ["sum", "gal_DC", "g_DC"], ["sum", "pop_DC", "p_DC"], ["ratio", "gal_person_DC", "gal_DC", "pop_DC"], ["sum", "gal_DE", "g_DE"], ["sum", "pop_DE", "p_DE"], ["ratio", "gal_person_DE", "gal_DE", "pop_DE"], ["sum", "gal_FL", "g_FL"], ["sum", "pop_FL", "p_FL"], ["ratio", "gal_person_FL", "gal_FL", "pop_FL"], ["sum", "gal_GA", "g_GA"], ["sum", "pop_GA", "p_GA"], ["ratio", "gal_person_GA", "gal_GA", "pop_GA"], ["sum", "gal_HI", "g_HI"], ["sum", "pop_HI", "p_HI"], ["ratio", "gal_person_HI", "gal_HI", "pop_HI"], ["sum", "gal_IA", "g_IA"], ["sum", "pop_IA", "p_IA"], ["ratio", "gal_person_IA", "gal_IA", "pop_IA"], ["sum", "gal_ID", "g_ID"], ["sum", "pop_ID", "p_ID"], ["ratio", "gal_person_ID", "gal_ID", "pop_ID"], ["sum", "gal_IL", "g_IL"], ["sum", "pop_IL", "p_IL"], ["ratio", "gal_person_IL", "gal_IL", "pop_IL"], ["sum", "gal_IN", "g_IN"], ["sum", "pop_IN", "p_IN"], ["ratio", "gal_person_IN", "gal_IN", "pop_IN"], ["sum", "gal_KS", "g_KS"], ["sum", "pop_KS", "p_KS"], ["ratio", "gal_person_KS", "gal_KS", "pop_KS"], ["sum", "gal_KY", "g_KY"], ["sum", "pop_KY", "p_KY"], ["ratio", "gal_person_KY", "gal_KY", "pop_KY"], ["sum", "gal_LA", "g_LA"], ["sum", "pop_LA", "p_LA"], ["ratio", "gal_person_LA", "gal_LA", "pop_LA"], ["sum", "gal_MA", "g_MA"], ["sum", "pop_MA", "p_MA"], ["ratio", "gal_person_MA", "gal_MA", "pop_MA"], ["sum", "gal_MD", "g_MD"], ["sum", "pop_MD", "p_MD"], ["ratio", "gal_person_MD", "gal_MD", "pop_MD"], ["sum", "gal_ME", "g_ME"], ["sum", "pop_ME", "p_ME"], ["ratio", "gal_person_ME", "gal_ME", "pop_ME"], ["sum", "gal_MI", "g_MI"], ["sum", "pop_MI", "p_MI"], ["ratio", "gal_person_MI", "gal_MI", "pop_MI"], ["sum", "gal_MN", "g_MN"], ["sum", "pop_MN", "p_MN"], ["ratio", "gal_person_MN", "gal_MN", "pop_MN"], ["sum", "gal_MO", "g_MO"], ["sum", "pop_MO", "p_MO"], ["ratio", "gal_person_MO", "gal_MO", "pop_MO"], ["sum", "gal_MS", "g_MS"], ["sum", "pop_MS", "p_MS"], ["ratio", "gal_person_MS", "gal_MS", "pop_MS"], ["sum", "gal_MT", "g_MT"], ["sum", "pop_MT", "p_MT"], ["ratio", "gal_person_MT", "gal_MT", "pop_MT"], ["sum", "gal_NC", "g_NC"], ["sum", "pop_NC", "p_NC"], ["ratio", "gal_person_NC", "gal_NC", "pop_NC"], ["sum", "gal_ND", "g_ND"], ["sum", "pop_ND", "p_ND"], ["ratio", "gal_person_ND", "gal_ND", "pop_ND"], ["sum", "gal_NE", "g_NE"], ["sum", "pop_NE", "p_NE"], ["ratio", "gal_person_NE", "gal_NE", "pop_NE"], ["sum", "gal_NH", "g_NH"], ["sum", "pop_NH", "p_NH"], ["ratio", "gal_person_NH", "gal_NH", "pop_NH"], ["sum", "gal_NJ", "g_NJ"], ["sum", "pop_NJ", "p_NJ"], ["ratio", "gal_person_NJ", "gal_NJ", "pop_NJ"], ["sum", "gal_NM", "g_NM"], ["sum", "pop_NM", "p_NM"], ["ratio", "gal_person_NM", "gal_NM", "pop_NM"], ["sum", "gal_NV", "g_NV"], ["sum", "pop_NV", "p_NV"], ["ratio", "gal_person_NV", "gal_NV", "pop_NV"], ["sum", "gal_NY", "g_NY"], ["sum", "pop_NY", "p_NY"], ["ratio", "gal_person_NY", "gal_NY", "pop_NY"], ["sum", "gal_OH", "g_OH"], ["sum", "pop_OH", "p_OH"], ["ratio", "gal_person_OH", "gal_OH", "pop_OH"], ["sum", "gal_OK", "g_OK"], ["sum", "pop_OK", "p_OK"], ["ratio", "gal_person_OK", "gal_OK", "pop_OK"], ["sum", "gal_OR", "g_OR"], ["sum", "pop_OR", "p_OR"], ["ratio", "gal_person_OR", "gal_OR", "pop_OR"], ["sum", "gal_PA", "g_PA"], ["sum", "pop_PA", "p_PA"], ["ratio", "gal_person_PA", "gal_PA", "pop_PA"], ["sum", "gal_RI", "g_RI"], ["sum", "pop_RI", "p_RI"], ["ratio", "gal_person_RI", "gal_RI", "pop_RI"], ["sum", "gal_SC", "g_SC"], ["sum", "pop_SC", "p_SC"], ["ratio", "gal_person_SC", "gal_SC", "pop_SC"], ["sum", "gal_SD", "g_SD"], ["sum", "pop_SD", "p_SD"], ["ratio", "gal_person_SD", "gal_SD", "pop_SD"], ["sum", "gal_TN", "g_TN"], ["sum", "pop_TN", "p_TN"], ["ratio", "gal_person_TN", "gal_TN", "pop_TN"], ["sum", "gal_TX", "g_TX"], ["sum", "pop_TX", "p_TX"], ["ratio", "gal_person_TX", "gal_TX", "pop_TX"], ["sum", "gal_UT", "g_UT"], ["sum", "pop_UT", "p_UT"], ["ratio", "gal_person_UT", "gal_UT", "pop_UT"], ["sum", "gal_VA", "g_VA"], ["sum", "pop_VA", "p_VA"], ["ratio", "gal_person_VA", "gal_VA", "pop_VA"], ["sum", "gal_VT", "g_VT"], ["sum", "pop_VT", "p_VT"], ["ratio", "gal_person_VT", "gal_VT", "pop_VT"], ["sum", "gal_WA", "g_WA"], ["sum", "pop_WA", "p_WA"], ["ratio", "gal_person_WA", "gal_WA", "pop_WA"], ["sum", "gal_WI", "g_WI"], ["sum", "pop_WI", "p_WI"], ["ratio", "gal_person_WI", "gal_WI", "pop_WI"], ["sum", "gal_WV", "g_WV"], ["sum", "pop_WV", "p_WV"], ["ratio", "gal_person_WV", "gal_WV", "pop_WV"], ["sum", "gal_WY", "g_WY"], ["sum", "pop_WY", "p_WY"], ["ratio", "gal_person_WY", "gal_WY", "pop_WY"], ["sum", "gal_us", "g_us"], ["sum", "pop_us", "p_us"], ["ratio", "gal_person_us", "gal_us", "pop_us"]]
EXPECTED = {"gal_AK": 274895746.0, "pop_AK": 737270.0, "gal_person_AK": 372.85627517734343, "gal_AL": 3486123917.0, "pop_AL": 5193088.0, "gal_person_AL": 671.3007592014617, "gal_AR": 1545681906.0, "pop_AR": 3114791.0, "gal_person_AR": 496.23936437468836, "gal_AZ": 3036173524.0, "pop_AZ": 7623818.0, "gal_person_AZ": 398.24842670693346, "gal_CA": 13183744712.0, "pop_CA": 39355309.0, "gal_person_CA": 334.9927886984701, "gal_CO": 2349684982.0, "pop_CO": 6012561.0, "gal_person_CO": 390.79603217331186, "gal_CT": 1581628574.0, "pop_CT": 3688496.0, "gal_person_CT": 428.8004037417961, "gal_DC": 102487511.0, "pop_DC": 693645.0, "gal_person_DC": 147.7521080668065, "gal_DE": 493784197.0, "pop_DE": 1059952.0, "gal_person_DE": 465.8552434449862, "gal_FL": 9627686915.0, "pop_FL": 23462518.0, "gal_person_FL": 410.34329371638626, "gal_GA": 5243239268.0, "pop_GA": 11302748.0, "gal_person_GA": 463.8906634032715, "gal_HI": 434866495.0, "pop_HI": 1432820.0, "gal_person_HI": 303.5039258245977, "gal_IA": 1668796024.0, "pop_IA": 3238387.0, "gal_person_IA": 515.3170464184793, "gal_ID": 841687401.0, "pop_ID": 2029733.0, "gal_person_ID": 414.67887697544455, "gal_IL": 4304696891.0, "pop_IL": 12719141.0, "gal_person_IL": 338.4424224088718, "gal_IN": 3144598167.0, "pop_IN": 6973333.0, "gal_person_IN": 450.9462214123433, "gal_KS": 1347215981.0, "pop_KS": 2977220.0, "gal_person_KS": 452.50803803548274, "gal_KY": 2226552642.0, "pop_KY": 4606864.0, "gal_person_KY": 483.31199748896427, "gal_LA": 2215616375.0, "pop_LA": 4618189.0, "gal_person_LA": 479.75870519807654, "gal_MA": 2583905906.0, "pop_MA": 7154084.0, "gal_person_MA": 361.17913991504713, "gal_MD": 2398767119.0, "pop_MD": 6265347.0, "gal_person_MD": 382.86261223839637, "gal_ME": 682800919.0, "pop_ME": 1414874.0, "gal_person_ME": 482.58779156306497, "gal_MI": 4490788485.0, "pop_MI": 10127884.0, "gal_person_MI": 443.4083649654755, "gal_MN": 2567043518.0, "pop_MN": 5830405.0, "gal_person_MN": 440.2856264702023, "gal_MO": 3426249994.0, "pop_MO": 6270541.0, "gal_person_MO": 546.4042088234492, "gal_MS": 1709624336.0, "pop_MS": 2954160.0, "gal_person_MS": 578.7175833401035, "gal_MT": 575486518.0, "pop_MT": 1144694.0, "gal_person_MT": 502.7426700934922, "gal_NC": 5388746690.0, "pop_NC": 11197968.0, "gal_person_NC": 481.22540535925805, "gal_ND": 441002696.0, "pop_ND": 799358.0, "gal_person_ND": 551.6961061251654, "gal_NE": 933504606.0, "pop_NE": 2018006.0, "gal_person_NE": 462.58762659774055, "gal_NH": 717611800.0, "pop_NH": 1415342.0, "gal_person_NH": 507.0236027758662, "gal_NJ": 3873488654.0, "pop_NJ": 9548215.0, "gal_person_NJ": 405.6767316194702, "gal_NM": 983026806.0, "pop_NM": 2125498.0, "gal_person_NM": 462.49246341328006, "gal_NV": 1199356294.0, "pop_NV": 3282188.0, "gal_person_NV": 365.4136490658061, "gal_NY": 5358330606.0, "pop_NY": 20002427.0, "gal_person_NY": 267.88402257386065, "gal_OH": 4916867549.0, "pop_OH": 11900510.0, "gal_person_OH": 413.16443992736447, "gal_OK": 1984871928.0, "pop_OK": 4123288.0, "gal_person_OK": 481.38086109920044, "gal_OR": 1490198983.0, "pop_OR": 4273586.0, "gal_person_OR": 348.699893485237, "gal_PA": 4575695292.0, "pop_PA": 13059432.0, "gal_person_PA": 350.37475534923726, "gal_RI": 370983579.0, "pop_RI": 1114521.0, "gal_person_RI": 332.8636957042532, "gal_SC": 2876297345.0, "pop_SC": 5570274.0, "gal_person_SC": 516.3655046412439, "gal_SD": 504049892.0, "pop_SD": 935094.0, "gal_person_SD": 539.0366016678537, "gal_TN": 3514608469.0, "pop_TN": 7315076.0, "gal_person_TN": 480.46096431534, "gal_TX": 15121194159.0, "pop_TX": 31709821.0, "gal_person_TX": 476.8615426432082, "gal_UT": 1360733594.0, "pop_UT": 3538904.0, "gal_person_UT": 384.5070660294826, "gal_VA": 3730344191.0, "pop_VA": 8880107.0, "gal_person_VA": 420.0787435331579, "gal_VT": 287141359.0, "pop_VT": 644663.0, "gal_person_VT": 445.41312127421617, "gal_WA": 2166706017.0, "pop_WA": 8001020.0, "gal_person_WA": 270.8037246501071, "gal_WI": 2818428081.0, "pop_WI": 5972787.0, "gal_person_WI": 471.8782171539015, "gal_WV": 824430093.0, "pop_WV": 1766147.0, "gal_person_WV": 466.79585164768275, "gal_WY": 370518251.0, "pop_WY": 588753.0, "gal_person_WY": 629.3271558701188, "gal_us": 141351964957.0, "pop_us": 341784857.0, "gal_person_us": 413.57000482031305}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q359.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
