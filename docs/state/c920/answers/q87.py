"""Reprint the figures of question q87 of chain 920 from q87.csv alone.

And factories?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q87.py [q87.csv]
"""
import csv, os, sys

SPEC = [["sum", "US_IND_pq25", "US_IND_pq25"], ["sum", "US_IND_q25", "US_IND_q25"], ["ratio", "US_IND_p25", "US_IND_pq25", "US_IND_q25"], ["sum", "US_IND_pq26", "US_IND_pq26"], ["sum", "US_IND_q26", "US_IND_q26"], ["ratio", "US_IND_p26", "US_IND_pq26", "US_IND_q26"], ["pct", "US_IND_pct", "US_IND_p26", "US_IND_p25"], ["sum", "US_COM_pq25", "US_COM_pq25"], ["sum", "US_COM_q25", "US_COM_q25"], ["ratio", "US_COM_p25", "US_COM_pq25", "US_COM_q25"], ["sum", "US_COM_pq26", "US_COM_pq26"], ["sum", "US_COM_q26", "US_COM_q26"], ["ratio", "US_COM_p26", "US_COM_pq26", "US_COM_q26"], ["pct", "US_COM_pct", "US_COM_p26", "US_COM_p25"], ["sum", "US_RES_pq25", "US_RES_pq25"], ["sum", "US_RES_q25", "US_RES_q25"], ["ratio", "US_RES_p25", "US_RES_pq25", "US_RES_q25"], ["sum", "US_RES_pq26", "US_RES_pq26"], ["sum", "US_RES_q26", "US_RES_q26"], ["ratio", "US_RES_p26", "US_RES_pq26", "US_RES_q26"], ["pct", "US_RES_pct", "US_RES_p26", "US_RES_p25"]]
EXPECTED = {"US_IND_pq25": 67610524067.906, "US_IND_q25": 791384457.34, "US_IND_p25": 85.43322204628376, "US_IND_pq26": 72653318638.195, "US_IND_q26": 794629421.12, "US_IND_p26": 91.43044129399703, "US_IND_pct": 7.019774162871051, "US_COM_pq25": 152108233768.013, "US_COM_q25": 1138238511.93, "US_COM_p25": 133.63476299013806, "US_COM_pq26": 166617815851.732, "US_COM_q26": 1184249966.17, "US_COM_p26": 140.69480313399802, "US_COM_pct": 5.283086515730173, "US_RES_pq25": 202180552955.405, "US_RES_q25": 1179674807.15, "US_RES_p25": 171.38668362669966, "US_RES_pq26": 219115898423.23398, "US_RES_q26": 1204880777.0, "US_RES_p26": 181.85691282153635, "US_RES_pct": 6.109126434607992}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q87.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
