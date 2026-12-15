"""Reprint the figures of question q170 of chain 920 from q170.csv alone.

On a December evening, how much more of the country's power comes from gas and coal than at noon?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q170.py [q170.csv]
"""
import csv, os, sys

SPEC = [["sum", "F00", "f00"], ["sum", "A00", "a00"], ["share", "s00", "F00", "A00"], ["sum", "F01", "f01"], ["sum", "A01", "a01"], ["share", "s01", "F01", "A01"], ["sum", "F02", "f02"], ["sum", "A02", "a02"], ["share", "s02", "F02", "A02"], ["sum", "F03", "f03"], ["sum", "A03", "a03"], ["share", "s03", "F03", "A03"], ["sum", "F04", "f04"], ["sum", "A04", "a04"], ["share", "s04", "F04", "A04"], ["sum", "F05", "f05"], ["sum", "A05", "a05"], ["share", "s05", "F05", "A05"], ["sum", "F06", "f06"], ["sum", "A06", "a06"], ["share", "s06", "F06", "A06"], ["sum", "F07", "f07"], ["sum", "A07", "a07"], ["share", "s07", "F07", "A07"], ["sum", "F08", "f08"], ["sum", "A08", "a08"], ["share", "s08", "F08", "A08"], ["sum", "F09", "f09"], ["sum", "A09", "a09"], ["share", "s09", "F09", "A09"], ["sum", "F10", "f10"], ["sum", "A10", "a10"], ["share", "s10", "F10", "A10"], ["sum", "F11", "f11"], ["sum", "A11", "a11"], ["share", "s11", "F11", "A11"], ["sum", "F12", "f12"], ["sum", "A12", "a12"], ["share", "s12", "F12", "A12"], ["sum", "F13", "f13"], ["sum", "A13", "a13"], ["share", "s13", "F13", "A13"], ["sum", "F14", "f14"], ["sum", "A14", "a14"], ["share", "s14", "F14", "A14"], ["sum", "F15", "f15"], ["sum", "A15", "a15"], ["share", "s15", "F15", "A15"], ["sum", "F16", "f16"], ["sum", "A16", "a16"], ["share", "s16", "F16", "A16"], ["sum", "F17", "f17"], ["sum", "A17", "a17"], ["share", "s17", "F17", "A17"], ["sum", "F18", "f18"], ["sum", "A18", "a18"], ["share", "s18", "F18", "A18"], ["sum", "F19", "f19"], ["sum", "A19", "a19"], ["share", "s19", "F19", "A19"], ["sum", "F20", "f20"], ["sum", "A20", "a20"], ["share", "s20", "F20", "A20"], ["sum", "F21", "f21"], ["sum", "A21", "a21"], ["share", "s21", "F21", "A21"], ["sum", "F22", "f22"], ["sum", "A22", "a22"], ["share", "s22", "F22", "A22"], ["sum", "F23", "f23"], ["sum", "A23", "a23"], ["share", "s23", "F23", "A23"], ["diff", "gap_19_12", "s19", "s12"], ["count", "days12", "f12"]]
EXPECTED = {"F00": 6999579.0, "A00": 12413074.0, "s00": 56.388763975788756, "F01": 7477070.0, "A01": 13157871.0, "s01": 56.82583451380546, "F02": 7409905.0, "A02": 13043111.0, "s02": 56.81087127143209, "F03": 7446174.0, "A03": 13066316.0, "s03": 56.98755487009498, "F04": 7622933.0, "A04": 13306378.0, "s04": 57.28781340797624, "F05": 7968150.0, "A05": 13839100.0, "s05": 57.577082324717644, "F06": 7334070.0, "A06": 12802503.0, "s06": 57.2862197337505, "F07": 6580801.0, "A07": 11613347.0, "s07": 56.6658431888757, "F08": 7271821.0, "A08": 13245507.0, "s08": 54.90028430017817, "F09": 7624592.0, "A09": 14315087.0, "s09": 53.262631236540855, "F10": 7173241.0, "A10": 13727237.0, "s10": 52.25553401605873, "F11": 6716205.0, "A11": 13032659.0, "s11": 51.53365096102031, "F12": 7007777.0, "A12": 13495394.0, "s12": 51.927176042433445, "F13": 6932881.0, "A13": 13377418.0, "s13": 51.82525506790623, "F14": 6488452.0, "A14": 12358840.0, "s14": 52.50049357383055, "F15": 7108714.0, "A15": 13051792.0, "s15": 54.465425130893905, "F16": 8514618.0, "A16": 14990916.0, "s16": 56.798517182005426, "F17": 6272643.0, "A17": 10918975.0, "s17": 57.44717796313299, "F18": 6960779.0, "A18": 12086996.0, "s18": 57.588990680562816, "F19": 8465018.0, "A19": 14716533.0, "s19": 57.52046354939713, "F20": 8656543.0, "A20": 15061083.0, "s20": 57.47623195489992, "F21": 8415314.0, "A21": 14679506.0, "s21": 57.32695637033017, "F22": 8100364.0, "A22": 14224265.0, "s22": 56.94750484471429, "F23": 7486222.0, "A23": 13286993.0, "s23": 56.34248471418627, "gap_19_12": 5.593287506963684, "days12": 27.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q170.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
