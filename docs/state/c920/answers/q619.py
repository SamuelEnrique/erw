"""Reprint the figures of question q619 of chain 920 from q619.csv alone.

Which of France's island territories leans most on oil for its electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q619.py [q619.csv]
"""
import csv, os, sys

SPEC = [["sum", "oilmwh_corsica_2024", "oil_corsica_2024"], ["val", "totmwh_corsica_2024", "tot_corsica_2024"], ["share", "oil_share_pct_2024_corsica", "oilmwh_corsica_2024", "totmwh_corsica_2024"], ["sum", "oilmwh_french_guiana_2024", "oil_french_guiana_2024"], ["val", "totmwh_french_guiana_2024", "tot_french_guiana_2024"], ["share", "oil_share_pct_2024_french_guiana", "oilmwh_french_guiana_2024", "totmwh_french_guiana_2024"], ["sum", "oilmwh_guadeloupe_2024", "oil_guadeloupe_2024"], ["val", "totmwh_guadeloupe_2024", "tot_guadeloupe_2024"], ["share", "oil_share_pct_2024_guadeloupe", "oilmwh_guadeloupe_2024", "totmwh_guadeloupe_2024"], ["sum", "oilmwh_iles_du_ponant_2024", "oil_iles_du_ponant_2024"], ["val", "totmwh_iles_du_ponant_2024", "tot_iles_du_ponant_2024"], ["share", "oil_share_pct_2024_iles_du_ponant", "oilmwh_iles_du_ponant_2024", "totmwh_iles_du_ponant_2024"], ["sum", "oilmwh_martinique_2024", "oil_martinique_2024"], ["val", "totmwh_martinique_2024", "tot_martinique_2024"], ["share", "oil_share_pct_2024_martinique", "oilmwh_martinique_2024", "totmwh_martinique_2024"], ["sum", "oilmwh_reunion_2018", "oil_reunion_2018"], ["val", "totmwh_reunion_2018", "tot_reunion_2018"], ["share", "oil_share_pct_2018_reunion", "oilmwh_reunion_2018", "totmwh_reunion_2018"], ["sum", "oilmwh_reunion_2024", "oil_reunion_2024"], ["val", "totmwh_reunion_2024", "tot_reunion_2024"], ["share", "oil_share_pct_2024_reunion", "oilmwh_reunion_2024", "totmwh_reunion_2024"], ["sum", "oilmwh_saint_barthelemy_2024", "oil_saint_barthelemy_2024"], ["val", "totmwh_saint_barthelemy_2024", "tot_saint_barthelemy_2024"], ["share", "oil_share_pct_2024_saint_barthelemy", "oilmwh_saint_barthelemy_2024", "totmwh_saint_barthelemy_2024"], ["sum", "oilmwh_saint_martin_2024", "oil_saint_martin_2024"], ["val", "totmwh_saint_martin_2024", "tot_saint_martin_2024"], ["share", "oil_share_pct_2024_saint_martin", "oilmwh_saint_martin_2024", "totmwh_saint_martin_2024"], ["sum", "oilmwh_saint_pierre_miquelon_2024", "oil_saint_pierre_miquelon_2024"], ["val", "totmwh_saint_pierre_miquelon_2024", "tot_saint_pierre_miquelon_2024"], ["share", "oil_share_pct_2024_saint_pierre_miquelon", "oilmwh_saint_pierre_miquelon_2024", "totmwh_saint_pierre_miquelon_2024"], ["val", "re_bio_2018", "re_bioenergy_2018"], ["share", "reunion_bio_share_pct_2018", "re_bio_2018", "totmwh_reunion_2018"], ["val", "reunion_coal_mwh_2018", "re_coal_2018"], ["val", "re_bio_2024", "re_bioenergy_2024"], ["share", "reunion_bio_share_pct_2024", "re_bio_2024", "totmwh_reunion_2024"], ["val", "reunion_coal_mwh_2024", "re_coal_2024"], ["scale", "reunion_oil_share_pct_2018", "oil_share_pct_2018_reunion", 1]]
EXPECTED = {"oilmwh_corsica_2024": 882761.0, "totmwh_corsica_2024": 2255418.0, "oil_share_pct_2024_corsica": 39.13957412772267, "oilmwh_french_guiana_2024": 545428.0, "totmwh_french_guiana_2024": 981332.0, "oil_share_pct_2024_french_guiana": 55.58037442985656, "oilmwh_guadeloupe_2024": 956513.0, "totmwh_guadeloupe_2024": 1691596.0, "oil_share_pct_2024_guadeloupe": 56.54500247103918, "oilmwh_iles_du_ponant_2024": 8081.0, "totmwh_iles_du_ponant_2024": 9648.0, "oil_share_pct_2024_iles_du_ponant": 83.75829187396351, "oilmwh_martinique_2024": 1163667.0, "totmwh_martinique_2024": 1548210.0, "oil_share_pct_2024_martinique": 75.16209041409111, "oilmwh_reunion_2018": 817623.0, "totmwh_reunion_2018": 2959632.0, "oil_share_pct_2018_reunion": 27.625833211696587, "oilmwh_reunion_2024": 189450.0, "totmwh_reunion_2024": 3064242.0, "oil_share_pct_2024_reunion": 6.18260568192721, "oilmwh_saint_barthelemy_2024": 150041.0, "totmwh_saint_barthelemy_2024": 150041.0, "oil_share_pct_2024_saint_barthelemy": 100.0, "oilmwh_saint_martin_2024": 192532.0, "totmwh_saint_martin_2024": 194102.0, "oil_share_pct_2024_saint_martin": 99.19114692275195, "oilmwh_saint_pierre_miquelon_2024": 47834.0, "totmwh_saint_pierre_miquelon_2024": 47834.0, "oil_share_pct_2024_saint_pierre_miquelon": 100.0, "re_bio_2018": 211205.0, "reunion_bio_share_pct_2018": 7.136191256210231, "reunion_coal_mwh_2018": 1063325.0, "re_bio_2024": 2069042.0, "reunion_bio_share_pct_2024": 67.52214740219604, "reunion_coal_mwh_2024": 40607.0, "reunion_oil_share_pct_2018": 27.625833211696587}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q619.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
