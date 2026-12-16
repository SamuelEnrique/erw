"""Reprint the figures of question q288 of chain 920 from q288.csv alone.

How many American homes buy their electricity from a company other than their utility, and do they pay more or less?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q288.py [q288.csv]
"""
import csv, os, sys

SPEC = [["sum", "rpm_homes", "cus_rpm"], ["sum", "cca_homes", "cus_cca"], ["sum", "oth_homes", "cus_oth"], ["sum", "rep_homes", "cus_rep"], ["sum", "es_CA", "es_CA"], ["sum", "er_CA", "er_CA"], ["sum", "ds_CA", "ds_CA"], ["sum", "dr_CA", "dr_CA"], ["sum", "bs_CA", "bs_CA"], ["sum", "br_CA", "br_CA"], ["ratio", "energy_CA", "er_CA", "es_CA"], ["ratio", "wires_CA", "dr_CA", "ds_CA"], ["ratio", "bundled_CA", "br_CA", "bs_CA"], ["sum", "es_CT", "es_CT"], ["sum", "er_CT", "er_CT"], ["sum", "ds_CT", "ds_CT"], ["sum", "dr_CT", "dr_CT"], ["sum", "bs_CT", "bs_CT"], ["sum", "br_CT", "br_CT"], ["ratio", "energy_CT", "er_CT", "es_CT"], ["ratio", "wires_CT", "dr_CT", "ds_CT"], ["ratio", "bundled_CT", "br_CT", "bs_CT"], ["sum", "es_DC", "es_DC"], ["sum", "er_DC", "er_DC"], ["sum", "ds_DC", "ds_DC"], ["sum", "dr_DC", "dr_DC"], ["sum", "bs_DC", "bs_DC"], ["sum", "br_DC", "br_DC"], ["ratio", "energy_DC", "er_DC", "es_DC"], ["ratio", "wires_DC", "dr_DC", "ds_DC"], ["ratio", "bundled_DC", "br_DC", "bs_DC"], ["sum", "es_DE", "es_DE"], ["sum", "er_DE", "er_DE"], ["sum", "ds_DE", "ds_DE"], ["sum", "dr_DE", "dr_DE"], ["sum", "bs_DE", "bs_DE"], ["sum", "br_DE", "br_DE"], ["ratio", "energy_DE", "er_DE", "es_DE"], ["ratio", "wires_DE", "dr_DE", "ds_DE"], ["ratio", "bundled_DE", "br_DE", "bs_DE"], ["sum", "es_IL", "es_IL"], ["sum", "er_IL", "er_IL"], ["sum", "ds_IL", "ds_IL"], ["sum", "dr_IL", "dr_IL"], ["sum", "bs_IL", "bs_IL"], ["sum", "br_IL", "br_IL"], ["ratio", "energy_IL", "er_IL", "es_IL"], ["ratio", "wires_IL", "dr_IL", "ds_IL"], ["ratio", "bundled_IL", "br_IL", "bs_IL"], ["sum", "es_MA", "es_MA"], ["sum", "er_MA", "er_MA"], ["sum", "ds_MA", "ds_MA"], ["sum", "dr_MA", "dr_MA"], ["sum", "bs_MA", "bs_MA"], ["sum", "br_MA", "br_MA"], ["ratio", "energy_MA", "er_MA", "es_MA"], ["ratio", "wires_MA", "dr_MA", "ds_MA"], ["ratio", "bundled_MA", "br_MA", "bs_MA"], ["sum", "es_MD", "es_MD"], ["sum", "er_MD", "er_MD"], ["sum", "ds_MD", "ds_MD"], ["sum", "dr_MD", "dr_MD"], ["sum", "bs_MD", "bs_MD"], ["sum", "br_MD", "br_MD"], ["ratio", "energy_MD", "er_MD", "es_MD"], ["ratio", "wires_MD", "dr_MD", "ds_MD"], ["ratio", "bundled_MD", "br_MD", "bs_MD"], ["sum", "es_ME", "es_ME"], ["sum", "er_ME", "er_ME"], ["sum", "ds_ME", "ds_ME"], ["sum", "dr_ME", "dr_ME"], ["sum", "bs_ME", "bs_ME"], ["sum", "br_ME", "br_ME"], ["ratio", "energy_ME", "er_ME", "es_ME"], ["ratio", "wires_ME", "dr_ME", "ds_ME"], ["ratio", "bundled_ME", "br_ME", "bs_ME"], ["sum", "es_NH", "es_NH"], ["sum", "er_NH", "er_NH"], ["sum", "ds_NH", "ds_NH"], ["sum", "dr_NH", "dr_NH"], ["sum", "bs_NH", "bs_NH"], ["sum", "br_NH", "br_NH"], ["ratio", "energy_NH", "er_NH", "es_NH"], ["ratio", "wires_NH", "dr_NH", "ds_NH"], ["ratio", "bundled_NH", "br_NH", "bs_NH"], ["sum", "es_NJ", "es_NJ"], ["sum", "er_NJ", "er_NJ"], ["sum", "ds_NJ", "ds_NJ"], ["sum", "dr_NJ", "dr_NJ"], ["sum", "bs_NJ", "bs_NJ"], ["sum", "br_NJ", "br_NJ"], ["ratio", "energy_NJ", "er_NJ", "es_NJ"], ["ratio", "wires_NJ", "dr_NJ", "ds_NJ"], ["ratio", "bundled_NJ", "br_NJ", "bs_NJ"], ["sum", "es_NY", "es_NY"], ["sum", "er_NY", "er_NY"], ["sum", "ds_NY", "ds_NY"], ["sum", "dr_NY", "dr_NY"], ["sum", "bs_NY", "bs_NY"], ["sum", "br_NY", "br_NY"], ["ratio", "energy_NY", "er_NY", "es_NY"], ["ratio", "wires_NY", "dr_NY", "ds_NY"], ["ratio", "bundled_NY", "br_NY", "bs_NY"], ["sum", "es_OH", "es_OH"], ["sum", "er_OH", "er_OH"], ["sum", "ds_OH", "ds_OH"], ["sum", "dr_OH", "dr_OH"], ["sum", "bs_OH", "bs_OH"], ["sum", "br_OH", "br_OH"], ["ratio", "energy_OH", "er_OH", "es_OH"], ["ratio", "wires_OH", "dr_OH", "ds_OH"], ["ratio", "bundled_OH", "br_OH", "bs_OH"], ["sum", "es_PA", "es_PA"], ["sum", "er_PA", "er_PA"], ["sum", "ds_PA", "ds_PA"], ["sum", "dr_PA", "dr_PA"], ["sum", "bs_PA", "bs_PA"], ["sum", "br_PA", "br_PA"], ["ratio", "energy_PA", "er_PA", "es_PA"], ["ratio", "wires_PA", "dr_PA", "ds_PA"], ["ratio", "bundled_PA", "br_PA", "bs_PA"], ["sum", "es_RI", "es_RI"], ["sum", "er_RI", "er_RI"], ["sum", "ds_RI", "ds_RI"], ["sum", "dr_RI", "dr_RI"], ["sum", "bs_RI", "bs_RI"], ["sum", "br_RI", "br_RI"], ["ratio", "energy_RI", "er_RI", "es_RI"], ["ratio", "wires_RI", "dr_RI", "ds_RI"], ["ratio", "bundled_RI", "br_RI", "bs_RI"]]
EXPECTED = {"rpm_homes": 8229058.0, "cca_homes": 5695555.0, "oth_homes": 2403.0, "rep_homes": 7054497.0, "es_CA": 22206.0, "er_CA": 3689200.0, "ds_CA": 26003472.0, "dr_CA": 6094645000.0, "bs_CA": 30180726.0, "br_CA": 10234519100.0, "energy_CA": 166.13527875349004, "wires_CA": 234.37812458274803, "bundled_CA": 339.10778355696283, "es_CT": 2263732.0, "er_CT": 266763900.0, "ds_CT": 2580172.0, "dr_CT": 489119500.0, "bs_CT": 9696504.0, "br_CT": 2905565600.0, "energy_CT": 117.84252729563393, "wires_CT": 189.56856364614453, "bundled_CT": 299.6508432317462, "es_DC": 199312.0, "er_DC": 41439600.0, "ds_DC": 414024.0, "dr_DC": 28448000.0, "bs_DC": 2073701.0, "br_DC": 430671500.0, "energy_DC": 207.91322148189772, "wires_DC": 68.71099259946283, "bundled_DC": 207.68254439767352, "es_DE": 251136.0, "er_DE": 39409100.0, "ds_DE": 268122.0, "dr_DE": 20398000.0, "bs_DE": 2979085.0, "br_DE": 541027900.0, "energy_DE": 156.92334034148828, "wires_DE": 76.07730809109286, "bundled_DE": 181.60874899507735, "es_IL": 9039585.0, "er_IL": 974288000.0, "ds_IL": 11043349.0, "dr_IL": 975595600.0, "bs_IL": 28923565.0, "br_IL": 5009962900.0, "energy_IL": 107.78016911174572, "wires_IL": 88.34236788133745, "bundled_IL": 173.21387940940198, "es_MA": 12432100.0, "er_MA": 1891023600.0, "ds_MA": 12455834.0, "dr_MA": 2427215300.0, "bs_MA": 4344667.0, "br_MA": 1251205300.0, "energy_MA": 152.108139413293, "wires_MA": 194.86573921906796, "bundled_MA": 287.98646708712084, "es_MD": 1413425.0, "er_MD": 187568200.0, "ds_MD": 1290262.0, "dr_MD": 98464200.0, "bs_MD": 22888143.0, "br_MD": 4577555900.0, "energy_MD": 132.70474202734493, "wires_MD": 76.31333791121493, "bundled_MD": 199.99682368289993, "es_ME": 320976.0, "er_ME": 47818800.0, "ds_ME": 318468.0, "dr_ME": 55190300.0, "bs_ME": 4251023.0, "br_ME": 1186521600.0, "energy_ME": 148.97936294302377, "wires_ME": 173.2993581772737, "bundled_ME": 279.1143684708363, "es_NH": 902749.0, "er_NH": 120894800.0, "ds_NH": 2073390.0, "dr_NH": 284399000.0, "bs_NH": 2335381.0, "br_NH": 556978500.0, "energy_NH": 133.9185089100071, "wires_NH": 137.16618677624567, "bundled_NH": 238.49577435116584, "es_NJ": 1745394.0, "er_NJ": 311789700.0, "ds_NJ": 1768498.0, "dr_NJ": 109390200.0, "bs_NJ": 26660518.0, "br_NJ": 6089001100.0, "energy_NJ": 178.63571205126178, "wires_NJ": 61.8548621485577, "bundled_NJ": 228.39020232090013, "es_NY": 3464015.0, "er_NY": 511850600.0, "ds_NY": 3705195.0, "dr_NY": 662646800.0, "bs_NY": 36703164.0, "br_NY": 9890243600.0, "energy_NY": 147.7622354406664, "wires_NY": 178.84262501703688, "bundled_NY": 269.46569511010006, "es_OH": 23394739.0, "er_OH": 2022198900.0, "ds_OH": 30525844.0, "dr_OH": 2549646900.0, "bs_OH": 15281768.0, "br_OH": 2659735900.0, "energy_OH": 86.43819022729853, "wires_OH": 83.52420657066845, "bundled_OH": 174.04634725510817, "es_PA": 12886505.0, "er_PA": 1663852900.0, "ds_PA": 13467373.0, "dr_PA": 1088725700.0, "bs_PA": 39483241.0, "br_PA": 7466194200.0, "energy_PA": 129.1159162239878, "wires_PA": 80.84172763314716, "bundled_PA": 189.09780481293316, "es_RI": 740439.0, "er_RI": 106707400.0, "ds_RI": 744430.0, "dr_RI": 121264700.0, "bs_RI": 2288894.0, "br_RI": 674079500.0, "energy_RI": 144.11369471354155, "wires_RI": 162.89604126647234, "bundled_RI": 294.5000948056135}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q288.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
