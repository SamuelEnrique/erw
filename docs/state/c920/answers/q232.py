"""Reprint the figures of question q232 of chain 920 from q232.csv alone.

Where does the crude oil the US imports come from: does most of it come from the Middle East?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q232.py [q232.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_sum_2001", "total2001"], ["sum", "gulf_sum_2001", "gulf2001"], ["sum", "canada_sum_2001", "canada2001"], ["sum", "mexico_sum_2001", "mexico2001"], ["sum", "opec_sum_2001", "opec2001"], ["sum", "saudi_sum_2001", "saudi2001"], ["sum", "iraq_sum_2001", "iraq2001"], ["sum", "venezuela_sum_2001", "venezuela2001"], ["sum", "brazil_sum_2001", "brazil2001"], ["sum", "colombia_sum_2001", "colombia2001"], ["share", "gulf_pct_2001", "gulf_sum_2001", "total_sum_2001"], ["share", "canada_pct_2001", "canada_sum_2001", "total_sum_2001"], ["share", "mexico_pct_2001", "mexico_sum_2001", "total_sum_2001"], ["share", "opec_pct_2001", "opec_sum_2001", "total_sum_2001"], ["share", "saudi_pct_2001", "saudi_sum_2001", "total_sum_2001"], ["share", "iraq_pct_2001", "iraq_sum_2001", "total_sum_2001"], ["share", "venezuela_pct_2001", "venezuela_sum_2001", "total_sum_2001"], ["share", "brazil_pct_2001", "brazil_sum_2001", "total_sum_2001"], ["share", "colombia_pct_2001", "colombia_sum_2001", "total_sum_2001"], ["sum", "total_sum_2008", "total2008"], ["sum", "gulf_sum_2008", "gulf2008"], ["sum", "canada_sum_2008", "canada2008"], ["sum", "mexico_sum_2008", "mexico2008"], ["sum", "opec_sum_2008", "opec2008"], ["sum", "saudi_sum_2008", "saudi2008"], ["sum", "iraq_sum_2008", "iraq2008"], ["sum", "venezuela_sum_2008", "venezuela2008"], ["sum", "brazil_sum_2008", "brazil2008"], ["sum", "colombia_sum_2008", "colombia2008"], ["share", "gulf_pct_2008", "gulf_sum_2008", "total_sum_2008"], ["share", "canada_pct_2008", "canada_sum_2008", "total_sum_2008"], ["share", "mexico_pct_2008", "mexico_sum_2008", "total_sum_2008"], ["share", "opec_pct_2008", "opec_sum_2008", "total_sum_2008"], ["share", "saudi_pct_2008", "saudi_sum_2008", "total_sum_2008"], ["share", "iraq_pct_2008", "iraq_sum_2008", "total_sum_2008"], ["share", "venezuela_pct_2008", "venezuela_sum_2008", "total_sum_2008"], ["share", "brazil_pct_2008", "brazil_sum_2008", "total_sum_2008"], ["share", "colombia_pct_2008", "colombia_sum_2008", "total_sum_2008"], ["sum", "total_sum_2016", "total2016"], ["sum", "gulf_sum_2016", "gulf2016"], ["sum", "canada_sum_2016", "canada2016"], ["sum", "mexico_sum_2016", "mexico2016"], ["sum", "opec_sum_2016", "opec2016"], ["sum", "saudi_sum_2016", "saudi2016"], ["sum", "iraq_sum_2016", "iraq2016"], ["sum", "venezuela_sum_2016", "venezuela2016"], ["sum", "brazil_sum_2016", "brazil2016"], ["sum", "colombia_sum_2016", "colombia2016"], ["share", "gulf_pct_2016", "gulf_sum_2016", "total_sum_2016"], ["share", "canada_pct_2016", "canada_sum_2016", "total_sum_2016"], ["share", "mexico_pct_2016", "mexico_sum_2016", "total_sum_2016"], ["share", "opec_pct_2016", "opec_sum_2016", "total_sum_2016"], ["share", "saudi_pct_2016", "saudi_sum_2016", "total_sum_2016"], ["share", "iraq_pct_2016", "iraq_sum_2016", "total_sum_2016"], ["share", "venezuela_pct_2016", "venezuela_sum_2016", "total_sum_2016"], ["share", "brazil_pct_2016", "brazil_sum_2016", "total_sum_2016"], ["share", "colombia_pct_2016", "colombia_sum_2016", "total_sum_2016"], ["sum", "total_sum_2026", "total2026"], ["sum", "gulf_sum_2026", "gulf2026"], ["sum", "canada_sum_2026", "canada2026"], ["sum", "mexico_sum_2026", "mexico2026"], ["sum", "opec_sum_2026", "opec2026"], ["sum", "saudi_sum_2026", "saudi2026"], ["sum", "iraq_sum_2026", "iraq2026"], ["sum", "venezuela_sum_2026", "venezuela2026"], ["sum", "brazil_sum_2026", "brazil2026"], ["sum", "colombia_sum_2026", "colombia2026"], ["share", "gulf_pct_2026", "gulf_sum_2026", "total_sum_2026"], ["share", "canada_pct_2026", "canada_sum_2026", "total_sum_2026"], ["share", "mexico_pct_2026", "mexico_sum_2026", "total_sum_2026"], ["share", "opec_pct_2026", "opec_sum_2026", "total_sum_2026"], ["share", "saudi_pct_2026", "saudi_sum_2026", "total_sum_2026"], ["share", "iraq_pct_2026", "iraq_sum_2026", "total_sum_2026"], ["share", "venezuela_pct_2026", "venezuela_sum_2026", "total_sum_2026"], ["share", "brazil_pct_2026", "brazil_sum_2026", "total_sum_2026"], ["share", "colombia_pct_2026", "colombia_sum_2026", "total_sum_2026"]]
EXPECTED = {"total_sum_2001": 84520.0, "gulf_sum_2001": 23926.0, "canada_sum_2001": 12134.0, "mexico_sum_2001": 12029.0, "opec_sum_2001": 44331.0, "saudi_sum_2001": 15085.0, "iraq_sum_2001": 6308.0, "venezuela_sum_2001": 11867.0, "brazil_sum_2001": 120.0, "colombia_sum_2001": 2417.0, "gulf_pct_2001": 28.30809275911027, "canada_pct_2001": 14.356365357311878, "mexico_pct_2001": 14.232134406057737, "opec_pct_2001": 52.450307619498346, "saudi_pct_2001": 17.847846663511596, "iraq_pct_2001": 7.463322290582111, "venezuela_pct_2001": 14.04046379555135, "brazil_pct_2001": 0.14197823000473261, "colombia_pct_2001": 2.859678182678656, "total_sum_2008": 87918.0, "gulf_sum_2008": 21474.0, "canada_sum_2008": 17359.0, "mexico_sum_2008": 10559.0, "opec_sum_2008": 49293.0, "saudi_sum_2008": 13727.0, "iraq_sum_2008": 5953.0, "venezuela_sum_2008": 9331.0, "brazil_sum_2008": 1932.0, "colombia_sum_2008": 1664.0, "gulf_pct_2008": 24.425032416569987, "canada_pct_2008": 19.744534680042765, "mexico_pct_2008": 12.0100548238131, "opec_pct_2008": 56.06701699310721, "saudi_pct_2008": 15.61341249800951, "iraq_pct_2008": 6.771082144725766, "venezuela_pct_2008": 10.61329875565868, "brazil_pct_2008": 2.197502217975841, "colombia_pct_2008": 1.8926727177597307, "total_sum_2016": 70791.0, "gulf_sum_2016": 15625.0, "canada_sum_2016": 28616.0, "mexico_sum_2016": 5292.0, "opec_sum_2016": 28503.0, "saudi_sum_2016": 10143.0, "iraq_sum_2016": 3510.0, "venezuela_sum_2016": 6659.0, "brazil_sum_2016": 1286.0, "colombia_sum_2016": 4295.0, "gulf_pct_2016": 22.07201480414177, "canada_pct_2016": 40.42321764066054, "mexico_pct_2016": 7.475526549985167, "opec_pct_2016": 40.26359282959698, "saudi_pct_2016": 14.32809255413824, "iraq_pct_2016": 4.958257405602407, "venezuela_pct_2016": 9.406562981169923, "brazil_pct_2016": 1.8166151064400842, "colombia_pct_2016": 6.06715542936249, "total_sum_2026": 56885.0, "gulf_sum_2026": 3897.0, "canada_sum_2026": 36097.0, "mexico_sum_2026": 2549.0, "opec_sum_2026": 9443.0, "saudi_sum_2026": 2296.0, "iraq_sum_2026": 940.0, "venezuela_sum_2026": 4373.0, "brazil_sum_2026": 1510.0, "colombia_sum_2026": 1678.0, "gulf_pct_2026": 6.85066361958337, "canada_pct_2026": 63.45609563153731, "mexico_pct_2026": 4.480970378834491, "opec_pct_2026": 16.600158213940404, "saudi_pct_2026": 4.036213413026281, "iraq_pct_2026": 1.6524567109079722, "venezuela_pct_2026": 7.687439571064428, "brazil_pct_2026": 2.654478333479828, "colombia_pct_2026": 2.949811022237848}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q232.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
