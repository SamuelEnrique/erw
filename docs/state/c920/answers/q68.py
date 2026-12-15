"""Reprint the figures of question q68 of chain 920 from q68.csv alone.

What did a home pay for natural gas this year against last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q68.py [q68.csv]
"""
import csv, os, sys

SPEC = [["sum", "usd26", "usd26"], ["sum", "mmcf26", "mmcf26"], ["sum", "usd25", "usd25"], ["sum", "mmcf25", "mmcf25"], ["ratio", "price26_usd_mcf", "usd26", "mmcf26"], ["ratio", "price25_usd_mcf", "usd25", "mmcf25"], ["pct", "price_pct", "price26_usd_mcf", "price25_usd_mcf"], ["sum", "usd01", "usd01"], ["sum", "mmcf01", "mmcf01"], ["ratio", "price01_usd_mcf", "usd01", "mmcf01"], ["sum", "usd02", "usd02"], ["sum", "mmcf02", "mmcf02"], ["ratio", "price02_usd_mcf", "usd02", "mmcf02"], ["sum", "usd03", "usd03"], ["sum", "mmcf03", "mmcf03"], ["ratio", "price03_usd_mcf", "usd03", "mmcf03"], ["sum", "usd04", "usd04"], ["sum", "mmcf04", "mmcf04"], ["ratio", "price04_usd_mcf", "usd04", "mmcf04"], ["sum", "usd05", "usd05"], ["sum", "mmcf05", "mmcf05"], ["ratio", "price05_usd_mcf", "usd05", "mmcf05"], ["sum", "usd06", "usd06"], ["sum", "mmcf06", "mmcf06"], ["ratio", "price06_usd_mcf", "usd06", "mmcf06"], ["sum", "usd07", "usd07"], ["sum", "mmcf07", "mmcf07"], ["ratio", "price07_usd_mcf", "usd07", "mmcf07"], ["sum", "usd08", "usd08"], ["sum", "mmcf08", "mmcf08"], ["ratio", "price08_usd_mcf", "usd08", "mmcf08"], ["sum", "usd09", "usd09"], ["sum", "mmcf09", "mmcf09"], ["ratio", "price09_usd_mcf", "usd09", "mmcf09"], ["sum", "usd10", "usd10"], ["sum", "mmcf10", "mmcf10"], ["ratio", "price10_usd_mcf", "usd10", "mmcf10"], ["sum", "usd11", "usd11"], ["sum", "mmcf11", "mmcf11"], ["ratio", "price11_usd_mcf", "usd11", "mmcf11"], ["sum", "usd12", "usd12"], ["sum", "mmcf12", "mmcf12"], ["ratio", "price12_usd_mcf", "usd12", "mmcf12"], ["sum", "usd13", "usd13"], ["sum", "mmcf13", "mmcf13"], ["ratio", "price13_usd_mcf", "usd13", "mmcf13"], ["sum", "usd14", "usd14"], ["sum", "mmcf14", "mmcf14"], ["ratio", "price14_usd_mcf", "usd14", "mmcf14"], ["sum", "usd15", "usd15"], ["sum", "mmcf15", "mmcf15"], ["ratio", "price15_usd_mcf", "usd15", "mmcf15"], ["sum", "usd16", "usd16"], ["sum", "mmcf16", "mmcf16"], ["ratio", "price16_usd_mcf", "usd16", "mmcf16"], ["sum", "usd17", "usd17"], ["sum", "mmcf17", "mmcf17"], ["ratio", "price17_usd_mcf", "usd17", "mmcf17"], ["sum", "usd18", "usd18"], ["sum", "mmcf18", "mmcf18"], ["ratio", "price18_usd_mcf", "usd18", "mmcf18"], ["sum", "usd19", "usd19"], ["sum", "mmcf19", "mmcf19"], ["ratio", "price19_usd_mcf", "usd19", "mmcf19"], ["sum", "usd20", "usd20"], ["sum", "mmcf20", "mmcf20"], ["ratio", "price20_usd_mcf", "usd20", "mmcf20"], ["sum", "usd21", "usd21"], ["sum", "mmcf21", "mmcf21"], ["ratio", "price21_usd_mcf", "usd21", "mmcf21"], ["sum", "usd22", "usd22"], ["sum", "mmcf22", "mmcf22"], ["ratio", "price22_usd_mcf", "usd22", "mmcf22"], ["sum", "usd23", "usd23"], ["sum", "mmcf23", "mmcf23"], ["ratio", "price23_usd_mcf", "usd23", "mmcf23"], ["sum", "usd24", "usd24"], ["sum", "mmcf24", "mmcf24"], ["ratio", "price24_usd_mcf", "usd24", "mmcf24"]]
EXPECTED = {"usd26": 46981284.73, "mmcf26": 2886921.0, "usd25": 45668397.25, "mmcf25": 3115009.0, "price26_usd_mcf": 16.27383801981419, "price25_usd_mcf": 14.660759326859088, "price_pct": 11.002695406095908, "usd01": 34100723.62, "mmcf01": 3319712.0, "price01_usd_mcf": 10.272193377015837, "usd02": 24040199.42, "mmcf02": 3143837.0, "price02_usd_mcf": 7.646770306475814, "usd03": 32324170.57, "mmcf03": 3451061.0, "price03_usd_mcf": 9.366444281917937, "usd04": 33799877.550000004, "mmcf04": 3274842.0, "price04_usd_mcf": 10.321071230306686, "usd05": 36958777.339999996, "mmcf05": 3235480.0, "price05_usd_mcf": 11.422965785602136, "usd06": 40303968.56, "mmcf06": 2857654.0, "price06_usd_mcf": 14.103865814405804, "usd07": 41375700.510000005, "mmcf07": 3197284.0, "price07_usd_mcf": 12.940889989753805, "usd08": 44303241.77, "mmcf08": 3239594.0, "price08_usd_mcf": 13.675553717533742, "usd09": 39275542.98, "mmcf09": 3155945.0, "price09_usd_mcf": 12.44493898974792, "usd10": 34846495.46, "mmcf10": 3062656.0, "price10_usd_mcf": 11.37786792248297, "usd11": 33792106.25, "mmcf11": 3125508.0, "price11_usd_mcf": 10.811716447374314, "usd12": 26594963.64, "mmcf12": 2532721.0, "price12_usd_mcf": 10.50055005663869, "usd13": 31090194.11, "mmcf13": 3083445.0, "price13_usd_mcf": 10.082941031865332, "usd14": 36351076.26, "mmcf14": 3388024.0, "price14_usd_mcf": 10.72928534744736, "usd15": 32200147.87, "mmcf15": 3202480.0, "price15_usd_mcf": 10.05475377519922, "usd16": 26179246.38, "mmcf16": 2775055.0, "price16_usd_mcf": 9.433775683725187, "usd17": 28980758.66, "mmcf17": 2700274.0, "price17_usd_mcf": 10.732525165964638, "usd18": 32382849.11, "mmcf18": 3165581.0, "price18_usd_mcf": 10.229670038454236, "usd19": 33292925.73, "mmcf19": 3233400.0, "price19_usd_mcf": 10.29656885321952, "usd20": 30598115.1, "mmcf20": 2957804.0, "price20_usd_mcf": 10.344875826795827, "usd21": 34550214.089999996, "mmcf21": 3147747.0, "price21_usd_mcf": 10.976172510052427, "usd22": 43174567.99, "mmcf22": 3157305.0, "price22_usd_mcf": 13.674500243087063, "usd23": 45316475.4, "mmcf23": 2917569.0, "price23_usd_mcf": 15.532272038810392, "usd24": 39122123.980000004, "mmcf24": 2807868.0, "price24_usd_mcf": 13.933035306503013}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q68.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
