"""Reprint the figures of question q287 of chain 920 from q287.csv alone.

Which electricity company sends bills to the most American homes?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q287.py [q287.csv]
"""
import csv, os, sys

SPEC = [["sum", "homes_6452", "u_6452"], ["sum", "homes_14328", "u_14328"], ["sum", "homes_17609", "u_17609"], ["sum", "homes_4110", "u_4110"], ["sum", "homes_4226", "u_4226"], ["sum", "homes_5416", "u_5416"], ["sum", "homes_19876", "u_19876"], ["sum", "homes_7140", "u_7140"], ["sum", "homes_5109", "u_5109"], ["sum", "homes_15477", "u_15477"], ["mean", "us_homes", "us"], ["ratio", "share_6452", "homes_6452", "us_homes"], ["ratio", "share_14328", "homes_14328", "us_homes"], ["ratio", "share_17609", "homes_17609", "us_homes"], ["ratio", "share_4110", "homes_4110", "us_homes"], ["ratio", "share_4226", "homes_4226", "us_homes"], ["ratio", "share_5416", "homes_5416", "us_homes"], ["ratio", "share_19876", "homes_19876", "us_homes"], ["ratio", "share_7140", "homes_7140", "us_homes"], ["ratio", "share_5109", "homes_5109", "us_homes"], ["ratio", "share_15477", "homes_15477", "us_homes"]]
EXPECTED = {"homes_6452": 5337118.0, "homes_14328": 5055556.0, "homes_17609": 4627247.0, "homes_4110": 3753924.0, "homes_4226": 3088999.0, "homes_5416": 2543170.0, "homes_19876": 2517958.0, "homes_7140": 2480484.0, "homes_5109": 2078328.0, "homes_15477": 2072339.0, "us_homes": 144800862.0, "share_6452": 0.03685833030469114, "share_14328": 0.034913852929963914, "share_17609": 0.0319559354556881, "share_4110": 0.02592473517181134, "share_4226": 0.021332739027478995, "share_5416": 0.017563224174729015, "share_19876": 0.01738910918914281, "share_7140": 0.017130312387228744, "share_5109": 0.014353008478637371, "share_15477": 0.014311648227618977}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q287.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
