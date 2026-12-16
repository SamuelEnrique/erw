"""Reprint the figures of question q294 of chain 920 from q294.csv alone.

Which state pumped the most natural gas in 2026, and how much of the country's?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q294.py [q294.csv]
"""
import csv, os, sys

SPEC = [["sum", "mmcf_R3FM", "q_R3FM"], ["sum", "mmcf_R98", "q_R98"], ["sum", "mmcf_SAK", "q_SAK"], ["sum", "mmcf_SAR", "q_SAR"], ["sum", "mmcf_SCA", "q_SCA"], ["sum", "mmcf_SCO", "q_SCO"], ["sum", "mmcf_SKS", "q_SKS"], ["sum", "mmcf_SLA", "q_SLA"], ["sum", "mmcf_SMT", "q_SMT"], ["sum", "mmcf_SND", "q_SND"], ["sum", "mmcf_SNM", "q_SNM"], ["sum", "mmcf_SOH", "q_SOH"], ["sum", "mmcf_SOK", "q_SOK"], ["sum", "mmcf_SPA", "q_SPA"], ["sum", "mmcf_STX", "q_STX"], ["sum", "mmcf_SUT", "q_SUT"], ["sum", "mmcf_SWV", "q_SWV"], ["sum", "mmcf_SWY", "q_SWY"], ["sum", "mmcf_NUS", "q_NUS"], ["ratio", "sh_R3FM", "mmcf_R3FM", "mmcf_NUS"], ["ratio", "sh_R98", "mmcf_R98", "mmcf_NUS"], ["ratio", "sh_SAK", "mmcf_SAK", "mmcf_NUS"], ["ratio", "sh_SAR", "mmcf_SAR", "mmcf_NUS"], ["ratio", "sh_SCA", "mmcf_SCA", "mmcf_NUS"], ["ratio", "sh_SCO", "mmcf_SCO", "mmcf_NUS"], ["ratio", "sh_SKS", "mmcf_SKS", "mmcf_NUS"], ["ratio", "sh_SLA", "mmcf_SLA", "mmcf_NUS"], ["ratio", "sh_SMT", "mmcf_SMT", "mmcf_NUS"], ["ratio", "sh_SND", "mmcf_SND", "mmcf_NUS"], ["ratio", "sh_SNM", "mmcf_SNM", "mmcf_NUS"], ["ratio", "sh_SOH", "mmcf_SOH", "mmcf_NUS"], ["ratio", "sh_SOK", "mmcf_SOK", "mmcf_NUS"], ["ratio", "sh_SPA", "mmcf_SPA", "mmcf_NUS"], ["ratio", "sh_STX", "mmcf_STX", "mmcf_NUS"], ["ratio", "sh_SUT", "mmcf_SUT", "mmcf_NUS"], ["ratio", "sh_SWV", "mmcf_SWV", "mmcf_NUS"], ["ratio", "sh_SWY", "mmcf_SWY", "mmcf_NUS"]]
EXPECTED = {"mmcf_R3FM": 434618.0, "mmcf_R98": 196822.0, "mmcf_SAK": 221785.0, "mmcf_SAR": 182119.0, "mmcf_SCA": 61199.0, "mmcf_SCO": 1093844.0, "mmcf_SKS": 68662.0, "mmcf_SLA": 2416090.0, "mmcf_SMT": 26307.0, "mmcf_SND": 706764.0, "mmcf_SNM": 2578158.0, "mmcf_SOH": 1241771.0, "mmcf_SOK": 1715161.0, "mmcf_SPA": 4488743.0, "mmcf_STX": 7640279.0, "mmcf_SUT": 199768.0, "mmcf_SWV": 2123920.0, "mmcf_SWY": 531023.0, "mmcf_NUS": 25927037.0, "sh_R3FM": 0.016763118747429567, "sh_R98": 0.007591380380257104, "sh_SAK": 0.008554197689462162, "sh_SAR": 0.007024288969078881, "sh_SCA": 0.002360431699156367, "sh_SCO": 0.042189317660942124, "sh_SKS": 0.0026482779347289085, "sh_SLA": 0.09318804921673078, "sh_SMT": 0.001014655087660036, "sh_SND": 0.02725972890770357, "sh_SNM": 0.09943897561452934, "sh_SOH": 0.04789482886146998, "sh_SOK": 0.06615337494986412, "sh_SPA": 0.17312981039831124, "sh_STX": 0.29468384682754145, "sh_SUT": 0.007705006939281184, "sh_SWV": 0.08191911786911864, "sh_SWY": 0.020481437967632014}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q294.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
