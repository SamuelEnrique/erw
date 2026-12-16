"""Reprint the figures of question q631 of chain 920 from q631.csv alone.

Which part of Britain uses the most electricity for each home?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q631.py [q631.csv]
"""
import csv, os, sys

SPEC = [["val", "c_east_midlands_2024", "c_east_midlands_2024"], ["val", "m_east_midlands_2024", "m_east_midlands_2024"], ["ratio", "mwh_east_midlands_2024", "c_east_midlands_2024", "m_east_midlands_2024"], ["scale", "kwh_east_midlands_2024", "mwh_east_midlands_2024", 1000], ["val", "c_east_of_england_2024", "c_east_of_england_2024"], ["val", "m_east_of_england_2024", "m_east_of_england_2024"], ["ratio", "mwh_east_of_england_2024", "c_east_of_england_2024", "m_east_of_england_2024"], ["scale", "kwh_east_of_england_2024", "mwh_east_of_england_2024", 1000], ["val", "c_london_2024", "c_london_2024"], ["val", "m_london_2024", "m_london_2024"], ["ratio", "mwh_london_2024", "c_london_2024", "m_london_2024"], ["scale", "kwh_london_2024", "mwh_london_2024", 1000], ["val", "c_north_east_2024", "c_north_east_2024"], ["val", "m_north_east_2024", "m_north_east_2024"], ["ratio", "mwh_north_east_2024", "c_north_east_2024", "m_north_east_2024"], ["scale", "kwh_north_east_2024", "mwh_north_east_2024", 1000], ["val", "c_north_west_2024", "c_north_west_2024"], ["val", "m_north_west_2024", "m_north_west_2024"], ["ratio", "mwh_north_west_2024", "c_north_west_2024", "m_north_west_2024"], ["scale", "kwh_north_west_2024", "mwh_north_west_2024", 1000], ["val", "c_south_east_2024", "c_south_east_2024"], ["val", "m_south_east_2024", "m_south_east_2024"], ["ratio", "mwh_south_east_2024", "c_south_east_2024", "m_south_east_2024"], ["scale", "kwh_south_east_2024", "mwh_south_east_2024", 1000], ["val", "c_south_west_2024", "c_south_west_2024"], ["val", "m_south_west_2024", "m_south_west_2024"], ["ratio", "mwh_south_west_2024", "c_south_west_2024", "m_south_west_2024"], ["scale", "kwh_south_west_2024", "mwh_south_west_2024", 1000], ["val", "c_west_midlands_2024", "c_west_midlands_2024"], ["val", "m_west_midlands_2024", "m_west_midlands_2024"], ["ratio", "mwh_west_midlands_2024", "c_west_midlands_2024", "m_west_midlands_2024"], ["scale", "kwh_west_midlands_2024", "mwh_west_midlands_2024", 1000], ["val", "c_yorkshire_humber_2024", "c_yorkshire_humber_2024"], ["val", "m_yorkshire_humber_2024", "m_yorkshire_humber_2024"], ["ratio", "mwh_yorkshire_humber_2024", "c_yorkshire_humber_2024", "m_yorkshire_humber_2024"], ["scale", "kwh_yorkshire_humber_2024", "mwh_yorkshire_humber_2024", 1000], ["val", "c_wales_2024", "c_wales_2024"], ["val", "m_wales_2024", "m_wales_2024"], ["ratio", "mwh_wales_2024", "c_wales_2024", "m_wales_2024"], ["scale", "kwh_wales_2024", "mwh_wales_2024", 1000], ["val", "c_scotland_inc_unallocated_2024", "c_scotland_inc_unallocated_2024"], ["val", "m_scotland_inc_unallocated_2024", "m_scotland_inc_unallocated_2024"], ["ratio", "mwh_scotland_inc_unallocated_2024", "c_scotland_inc_unallocated_2024", "m_scotland_inc_unallocated_2024"], ["scale", "kwh_scotland_inc_unallocated_2024", "mwh_scotland_inc_unallocated_2024", 1000], ["val", "c_great_britain_inc_unallocated_2024", "c_great_britain_inc_unallocated_2024"], ["val", "m_great_britain_inc_unallocated_2024", "m_great_britain_inc_unallocated_2024"], ["ratio", "mwh_great_britain_inc_unallocated_2024", "c_great_britain_inc_unallocated_2024", "m_great_britain_inc_unallocated_2024"], ["scale", "kwh_great_britain_inc_unallocated_2024", "mwh_great_britain_inc_unallocated_2024", 1000], ["val", "c_great_britain_2005", "c_great_britain_2005"], ["val", "m_great_britain_2005", "m_great_britain_2005"], ["ratio", "mwh_great_britain_2005", "c_great_britain_2005", "m_great_britain_2005"], ["scale", "kwh_great_britain_2005", "mwh_great_britain_2005", 1000], ["scale", "gb_kwh_2024", "kwh_great_britain_inc_unallocated_2024", 1], ["scale", "gb_kwh_2005", "kwh_great_britain_2005", 1], ["pct", "gb_pct_2024_on_2005", "gb_kwh_2024", "gb_kwh_2005"], ["scale", "gb_meters_2024", "m_great_britain_inc_unallocated_2024", 1], ["scale", "scotland_kwh", "kwh_scotland_inc_unallocated_2024", 1], ["scale", "london_kwh", "kwh_london_2024", 1]]
EXPECTED = {"c_east_midlands_2024": 7221973.229, "m_east_midlands_2024": 2172086.0, "mwh_east_midlands_2024": 3.3249020660323763, "kwh_east_midlands_2024": 3324.9020660323763, "c_east_of_england_2024": 10141982.685, "m_east_of_england_2024": 2799166.0, "mwh_east_of_england_2024": 3.623215873942453, "kwh_east_of_england_2024": 3623.215873942453, "c_london_2024": 12084705.37, "m_london_2024": 3729075.0, "mwh_london_2024": 3.2406710430870924, "kwh_london_2024": 3240.6710430870926, "c_north_east_2024": 3552926.076, "m_north_east_2024": 1258553.0, "mwh_north_east_2024": 2.8230245972954653, "kwh_north_east_2024": 2823.0245972954654, "c_north_west_2024": 10618209.039, "m_north_west_2024": 3362999.0, "mwh_north_west_2024": 3.1573631270779448, "kwh_north_west_2024": 3157.3631270779447, "c_south_east_2024": 14829042.482, "m_south_east_2024": 4074216.0, "mwh_south_east_2024": 3.6397290870194414, "kwh_south_east_2024": 3639.7290870194415, "c_south_west_2024": 9357420.047, "m_south_west_2024": 2653568.0, "mwh_south_west_2024": 3.526353968317375, "kwh_south_west_2024": 3526.353968317375, "c_west_midlands_2024": 8592949.245, "m_west_midlands_2024": 2559236.0, "mwh_west_midlands_2024": 3.3576228393942564, "kwh_west_midlands_2024": 3357.6228393942565, "c_yorkshire_humber_2024": 7699333.742, "m_yorkshire_humber_2024": 2473868.0, "mwh_yorkshire_humber_2024": 3.112265384410162, "kwh_yorkshire_humber_2024": 3112.2653844101624, "c_wales_2024": 4553868.16, "m_wales_2024": 1443291.0, "mwh_wales_2024": 3.155197503483359, "kwh_wales_2024": 3155.197503483359, "c_scotland_inc_unallocated_2024": 8800067.133, "m_scotland_inc_unallocated_2024": 2802662.0, "mwh_scotland_inc_unallocated_2024": 3.139895974969511, "kwh_scotland_inc_unallocated_2024": 3139.895974969511, "c_great_britain_inc_unallocated_2024": 97503554.566, "m_great_britain_inc_unallocated_2024": 29344362.0, "mwh_great_britain_inc_unallocated_2024": 3.3227355417030364, "kwh_great_britain_inc_unallocated_2024": 3322.7355417030362, "c_great_britain_2005": 119424904.276, "m_great_britain_2005": 25948940.0, "mwh_great_britain_2005": 4.602303765625879, "kwh_great_britain_2005": 4602.303765625879, "gb_kwh_2024": 3322.7355417030362, "gb_kwh_2005": 4602.303765625879, "gb_pct_2024_on_2005": -27.802776372124825, "gb_meters_2024": 29344362.0, "scotland_kwh": 3139.895974969511, "london_kwh": 3240.6710430870926}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q631.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
