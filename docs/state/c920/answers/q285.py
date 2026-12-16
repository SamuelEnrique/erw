"""Reprint the figures of question q285 of chain 920 from q285.csv alone.

Which state has the most grid batteries for each person who lives there?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q285.py [q285.csv]
"""
import csv, os, sys

SPEC = [["sum", "mw_AK", "b_AK"], ["sum", "pop_AK", "pop_AK"], ["ratio", "mw_per_m_AK", "mw_AK", "pop_AK"], ["sum", "mw_AL", "b_AL"], ["sum", "pop_AL", "pop_AL"], ["ratio", "mw_per_m_AL", "mw_AL", "pop_AL"], ["sum", "mw_AR", "b_AR"], ["sum", "pop_AR", "pop_AR"], ["ratio", "mw_per_m_AR", "mw_AR", "pop_AR"], ["sum", "mw_AZ", "b_AZ"], ["sum", "pop_AZ", "pop_AZ"], ["ratio", "mw_per_m_AZ", "mw_AZ", "pop_AZ"], ["sum", "mw_CA", "b_CA"], ["sum", "pop_CA", "pop_CA"], ["ratio", "mw_per_m_CA", "mw_CA", "pop_CA"], ["sum", "mw_CO", "b_CO"], ["sum", "pop_CO", "pop_CO"], ["ratio", "mw_per_m_CO", "mw_CO", "pop_CO"], ["sum", "mw_CT", "b_CT"], ["sum", "pop_CT", "pop_CT"], ["ratio", "mw_per_m_CT", "mw_CT", "pop_CT"], ["sum", "mw_FL", "b_FL"], ["sum", "pop_FL", "pop_FL"], ["ratio", "mw_per_m_FL", "mw_FL", "pop_FL"], ["sum", "mw_GA", "b_GA"], ["sum", "pop_GA", "pop_GA"], ["ratio", "mw_per_m_GA", "mw_GA", "pop_GA"], ["sum", "mw_HI", "b_HI"], ["sum", "pop_HI", "pop_HI"], ["ratio", "mw_per_m_HI", "mw_HI", "pop_HI"], ["sum", "mw_IA", "b_IA"], ["sum", "pop_IA", "pop_IA"], ["ratio", "mw_per_m_IA", "mw_IA", "pop_IA"], ["sum", "mw_ID", "b_ID"], ["sum", "pop_ID", "pop_ID"], ["ratio", "mw_per_m_ID", "mw_ID", "pop_ID"], ["sum", "mw_IL", "b_IL"], ["sum", "pop_IL", "pop_IL"], ["ratio", "mw_per_m_IL", "mw_IL", "pop_IL"], ["sum", "mw_IN", "b_IN"], ["sum", "pop_IN", "pop_IN"], ["ratio", "mw_per_m_IN", "mw_IN", "pop_IN"], ["sum", "mw_MA", "b_MA"], ["sum", "pop_MA", "pop_MA"], ["ratio", "mw_per_m_MA", "mw_MA", "pop_MA"], ["sum", "mw_MD", "b_MD"], ["sum", "pop_MD", "pop_MD"], ["ratio", "mw_per_m_MD", "mw_MD", "pop_MD"], ["sum", "mw_ME", "b_ME"], ["sum", "pop_ME", "pop_ME"], ["ratio", "mw_per_m_ME", "mw_ME", "pop_ME"], ["sum", "mw_MI", "b_MI"], ["sum", "pop_MI", "pop_MI"], ["ratio", "mw_per_m_MI", "mw_MI", "pop_MI"], ["sum", "mw_MN", "b_MN"], ["sum", "pop_MN", "pop_MN"], ["ratio", "mw_per_m_MN", "mw_MN", "pop_MN"], ["sum", "mw_MO", "b_MO"], ["sum", "pop_MO", "pop_MO"], ["ratio", "mw_per_m_MO", "mw_MO", "pop_MO"], ["sum", "mw_MS", "b_MS"], ["sum", "pop_MS", "pop_MS"], ["ratio", "mw_per_m_MS", "mw_MS", "pop_MS"], ["sum", "mw_NC", "b_NC"], ["sum", "pop_NC", "pop_NC"], ["ratio", "mw_per_m_NC", "mw_NC", "pop_NC"], ["sum", "mw_NE", "b_NE"], ["sum", "pop_NE", "pop_NE"], ["ratio", "mw_per_m_NE", "mw_NE", "pop_NE"], ["sum", "mw_NH", "b_NH"], ["sum", "pop_NH", "pop_NH"], ["ratio", "mw_per_m_NH", "mw_NH", "pop_NH"], ["sum", "mw_NJ", "b_NJ"], ["sum", "pop_NJ", "pop_NJ"], ["ratio", "mw_per_m_NJ", "mw_NJ", "pop_NJ"], ["sum", "mw_NM", "b_NM"], ["sum", "pop_NM", "pop_NM"], ["ratio", "mw_per_m_NM", "mw_NM", "pop_NM"], ["sum", "mw_NV", "b_NV"], ["sum", "pop_NV", "pop_NV"], ["ratio", "mw_per_m_NV", "mw_NV", "pop_NV"], ["sum", "mw_NY", "b_NY"], ["sum", "pop_NY", "pop_NY"], ["ratio", "mw_per_m_NY", "mw_NY", "pop_NY"], ["sum", "mw_OH", "b_OH"], ["sum", "pop_OH", "pop_OH"], ["ratio", "mw_per_m_OH", "mw_OH", "pop_OH"], ["sum", "mw_OK", "b_OK"], ["sum", "pop_OK", "pop_OK"], ["ratio", "mw_per_m_OK", "mw_OK", "pop_OK"], ["sum", "mw_OR", "b_OR"], ["sum", "pop_OR", "pop_OR"], ["ratio", "mw_per_m_OR", "mw_OR", "pop_OR"], ["sum", "mw_PA", "b_PA"], ["sum", "pop_PA", "pop_PA"], ["ratio", "mw_per_m_PA", "mw_PA", "pop_PA"], ["sum", "mw_RI", "b_RI"], ["sum", "pop_RI", "pop_RI"], ["ratio", "mw_per_m_RI", "mw_RI", "pop_RI"], ["sum", "mw_SC", "b_SC"], ["sum", "pop_SC", "pop_SC"], ["ratio", "mw_per_m_SC", "mw_SC", "pop_SC"], ["sum", "mw_SD", "b_SD"], ["sum", "pop_SD", "pop_SD"], ["ratio", "mw_per_m_SD", "mw_SD", "pop_SD"], ["sum", "mw_TX", "b_TX"], ["sum", "pop_TX", "pop_TX"], ["ratio", "mw_per_m_TX", "mw_TX", "pop_TX"], ["sum", "mw_UT", "b_UT"], ["sum", "pop_UT", "pop_UT"], ["ratio", "mw_per_m_UT", "mw_UT", "pop_UT"], ["sum", "mw_VA", "b_VA"], ["sum", "pop_VA", "pop_VA"], ["ratio", "mw_per_m_VA", "mw_VA", "pop_VA"], ["sum", "mw_VT", "b_VT"], ["sum", "pop_VT", "pop_VT"], ["ratio", "mw_per_m_VT", "mw_VT", "pop_VT"], ["sum", "mw_WA", "b_WA"], ["sum", "pop_WA", "pop_WA"], ["ratio", "mw_per_m_WA", "mw_WA", "pop_WA"], ["sum", "mw_WI", "b_WI"], ["sum", "pop_WI", "pop_WI"], ["ratio", "mw_per_m_WI", "mw_WI", "pop_WI"], ["sum", "mw_WV", "b_WV"], ["sum", "pop_WV", "pop_WV"], ["ratio", "mw_per_m_WV", "mw_WV", "pop_WV"]]
EXPECTED = {"mw_AK": 131.7, "pop_AK": 737270.0, "mw_per_m_AK": 0.00017863198014295983, "mw_AL": 1.0, "pop_AL": 5193088.0, "mw_per_m_AL": 1.9256365384141382e-07, "mw_AR": 28.2, "pop_AR": 3114791.0, "mw_per_m_AR": 9.053576949464667e-06, "mw_AZ": 6887.8, "pop_AZ": 7623818.0, "mw_per_m_AZ": 0.0009034580836006316, "mw_CA": 16507.6, "pop_CA": 39355309.0, "mw_per_m_CA": 0.00041945039740381654, "mw_CO": 670.4, "pop_CO": 6012561.0, "mw_per_m_CO": 0.00011149990827535887, "mw_CT": 1.6, "pop_CT": 3688496.0, "mw_per_m_CT": 4.3378114006359234e-07, "mw_FL": 1202.2, "pop_FL": 23462518.0, "mw_per_m_FL": 5.123917219797125e-05, "mw_GA": 921.2, "pop_GA": 11302748.0, "mw_per_m_GA": 8.150230368756341e-05, "mw_HI": 516.9, "pop_HI": 1432820.0, "mw_per_m_HI": 0.00036075710835973814, "mw_IA": 109.7, "pop_IA": 3238387.0, "mw_per_m_IA": 3.3874888949344224e-05, "mw_ID": 659.0, "pop_ID": 2029733.0, "mw_per_m_ID": 0.00032467324520023077, "mw_IL": 102.3, "pop_IL": 12719141.0, "mw_per_m_IL": 8.042995985342091e-06, "mw_IN": 587.3, "pop_IN": 6973333.0, "mw_per_m_IN": 8.422084532604422e-05, "mw_MA": 747.1, "pop_MA": 7154084.0, "mw_per_m_MA": 0.00010442986132116984, "mw_MD": 12.3, "pop_MD": 6265347.0, "mw_per_m_MD": 1.963179373784086e-06, "mw_ME": 239.0, "pop_ME": 1414874.0, "mw_per_m_ME": 0.00016891963524667215, "mw_MI": 120.30000000000001, "pop_MI": 10127884.0, "mw_per_m_MI": 1.1878098129875896e-05, "mw_MN": 23.0, "pop_MN": 5830405.0, "mw_per_m_MN": 3.9448374512576745e-06, "mw_MO": 1.0, "pop_MO": 6270541.0, "mw_per_m_MO": 1.5947587297491555e-07, "mw_MS": 151.5, "pop_MS": 2954160.0, "mw_per_m_MS": 5.12836136160533e-05, "mw_NC": 372.1, "pop_NC": 11197968.0, "mw_per_m_NC": 3.322924301980502e-05, "mw_NE": 9.0, "pop_NE": 2018006.0, "mw_per_m_NE": 4.459847988559004e-06, "mw_NH": 14.0, "pop_NH": 1415342.0, "mw_per_m_NH": 9.891602171065369e-06, "mw_NJ": 143.3, "pop_NJ": 9548215.0, "mw_per_m_NJ": 1.5008040769924013e-05, "mw_NM": 1510.2, "pop_NM": 2125498.0, "mw_per_m_NM": 0.0007105158414639769, "mw_NV": 2104.0, "pop_NV": 3282188.0, "mw_per_m_NV": 0.0006410357968525874, "mw_NY": 270.7, "pop_NY": 20002427.0, "mw_per_m_NY": 1.3533357727039823e-05, "mw_OH": 51.4, "pop_OH": 11900510.0, "mw_per_m_OH": 4.319142624979938e-06, "mw_OK": 432.0, "pop_OK": 4123288.0, "mw_per_m_OK": 0.00010477075576578691, "mw_OR": 523.0, "pop_OR": 4273586.0, "mw_per_m_OR": 0.00012237965961138959, "mw_PA": 34.6, "pop_PA": 13059432.0, "mw_per_m_PA": 2.6494261006144832e-06, "mw_RI": 3.0, "pop_RI": 1114521.0, "mw_per_m_RI": 2.691739321197178e-06, "mw_SC": 88.0, "pop_SC": 5570274.0, "mw_per_m_SC": 1.5798145656748663e-05, "mw_SD": 0.8, "pop_SD": 935094.0, "mw_per_m_SD": 8.555289628636266e-07, "mw_TX": 19804.9, "pop_TX": 31709821.0, "mw_per_m_TX": 0.0006245667548864436, "mw_UT": 1071.0, "pop_UT": 3538904.0, "mw_per_m_UT": 0.00030263607037659117, "mw_VA": 230.6, "pop_VA": 8880107.0, "mw_per_m_VA": 2.596815556389129e-05, "mw_VT": 20.9, "pop_VT": 644663.0, "mw_per_m_VT": 3.242003961759865e-05, "mw_WA": 4.0, "pop_WA": 8001020.0, "mw_per_m_WA": 4.999362581270888e-07, "mw_WI": 314.9, "pop_WI": 5972787.0, "mw_per_m_WI": 5.27224560326695e-05, "mw_WV": 110.5, "pop_WV": 1766147.0, "mw_per_m_WV": 6.256557353379985e-05}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q285.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
