"""Reprint the figures of question q252 of chain 920 from q252.csv alone.

In which state does nuclear power make the largest share of the electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q252.py [q252.csv]
"""
import csv, os, sys

SPEC = [["sum", "US_ALL", "US_ALL"], ["sum", "US_NUC", "US_NUC"], ["share", "US_NUC_pct", "US_NUC", "US_ALL"], ["sum", "AK_ALL", "AK_ALL"], ["sum", "AL_ALL", "AL_ALL"], ["sum", "AL_NUC", "AL_NUC"], ["share", "AL_NUC_pct", "AL_NUC", "AL_ALL"], ["sum", "AR_ALL", "AR_ALL"], ["sum", "AR_NUC", "AR_NUC"], ["share", "AR_NUC_pct", "AR_NUC", "AR_ALL"], ["sum", "AZ_ALL", "AZ_ALL"], ["sum", "AZ_NUC", "AZ_NUC"], ["share", "AZ_NUC_pct", "AZ_NUC", "AZ_ALL"], ["sum", "CA_ALL", "CA_ALL"], ["sum", "CA_NUC", "CA_NUC"], ["share", "CA_NUC_pct", "CA_NUC", "CA_ALL"], ["sum", "CO_ALL", "CO_ALL"], ["sum", "CT_ALL", "CT_ALL"], ["sum", "CT_NUC", "CT_NUC"], ["share", "CT_NUC_pct", "CT_NUC", "CT_ALL"], ["sum", "DC_ALL", "DC_ALL"], ["sum", "DE_ALL", "DE_ALL"], ["sum", "FL_ALL", "FL_ALL"], ["sum", "FL_NUC", "FL_NUC"], ["share", "FL_NUC_pct", "FL_NUC", "FL_ALL"], ["sum", "GA_ALL", "GA_ALL"], ["sum", "GA_NUC", "GA_NUC"], ["share", "GA_NUC_pct", "GA_NUC", "GA_ALL"], ["sum", "HI_ALL", "HI_ALL"], ["sum", "IA_ALL", "IA_ALL"], ["sum", "ID_ALL", "ID_ALL"], ["sum", "IL_ALL", "IL_ALL"], ["sum", "IL_NUC", "IL_NUC"], ["share", "IL_NUC_pct", "IL_NUC", "IL_ALL"], ["sum", "IN_ALL", "IN_ALL"], ["sum", "KS_ALL", "KS_ALL"], ["sum", "KS_NUC", "KS_NUC"], ["share", "KS_NUC_pct", "KS_NUC", "KS_ALL"], ["sum", "KY_ALL", "KY_ALL"], ["sum", "LA_ALL", "LA_ALL"], ["sum", "LA_NUC", "LA_NUC"], ["share", "LA_NUC_pct", "LA_NUC", "LA_ALL"], ["sum", "MA_ALL", "MA_ALL"], ["sum", "MD_ALL", "MD_ALL"], ["sum", "MD_NUC", "MD_NUC"], ["share", "MD_NUC_pct", "MD_NUC", "MD_ALL"], ["sum", "ME_ALL", "ME_ALL"], ["sum", "MI_ALL", "MI_ALL"], ["sum", "MI_NUC", "MI_NUC"], ["share", "MI_NUC_pct", "MI_NUC", "MI_ALL"], ["sum", "MN_ALL", "MN_ALL"], ["sum", "MN_NUC", "MN_NUC"], ["share", "MN_NUC_pct", "MN_NUC", "MN_ALL"], ["sum", "MO_ALL", "MO_ALL"], ["sum", "MO_NUC", "MO_NUC"], ["share", "MO_NUC_pct", "MO_NUC", "MO_ALL"], ["sum", "MS_ALL", "MS_ALL"], ["sum", "MS_NUC", "MS_NUC"], ["share", "MS_NUC_pct", "MS_NUC", "MS_ALL"], ["sum", "MT_ALL", "MT_ALL"], ["sum", "NC_ALL", "NC_ALL"], ["sum", "NC_NUC", "NC_NUC"], ["share", "NC_NUC_pct", "NC_NUC", "NC_ALL"], ["sum", "ND_ALL", "ND_ALL"], ["sum", "NE_ALL", "NE_ALL"], ["sum", "NE_NUC", "NE_NUC"], ["share", "NE_NUC_pct", "NE_NUC", "NE_ALL"], ["sum", "NH_ALL", "NH_ALL"], ["sum", "NH_NUC", "NH_NUC"], ["share", "NH_NUC_pct", "NH_NUC", "NH_ALL"], ["sum", "NJ_ALL", "NJ_ALL"], ["sum", "NJ_NUC", "NJ_NUC"], ["share", "NJ_NUC_pct", "NJ_NUC", "NJ_ALL"], ["sum", "NM_ALL", "NM_ALL"], ["sum", "NV_ALL", "NV_ALL"], ["sum", "NY_ALL", "NY_ALL"], ["sum", "NY_NUC", "NY_NUC"], ["share", "NY_NUC_pct", "NY_NUC", "NY_ALL"], ["sum", "OH_ALL", "OH_ALL"], ["sum", "OH_NUC", "OH_NUC"], ["share", "OH_NUC_pct", "OH_NUC", "OH_ALL"], ["sum", "OK_ALL", "OK_ALL"], ["sum", "OR_ALL", "OR_ALL"], ["sum", "PA_ALL", "PA_ALL"], ["sum", "PA_NUC", "PA_NUC"], ["share", "PA_NUC_pct", "PA_NUC", "PA_ALL"], ["sum", "RI_ALL", "RI_ALL"], ["sum", "SC_ALL", "SC_ALL"], ["sum", "SC_NUC", "SC_NUC"], ["share", "SC_NUC_pct", "SC_NUC", "SC_ALL"], ["sum", "SD_ALL", "SD_ALL"], ["sum", "TN_ALL", "TN_ALL"], ["sum", "TN_NUC", "TN_NUC"], ["share", "TN_NUC_pct", "TN_NUC", "TN_ALL"], ["sum", "TX_ALL", "TX_ALL"], ["sum", "TX_NUC", "TX_NUC"], ["share", "TX_NUC_pct", "TX_NUC", "TX_ALL"], ["sum", "UT_ALL", "UT_ALL"], ["sum", "VA_ALL", "VA_ALL"], ["sum", "VA_NUC", "VA_NUC"], ["share", "VA_NUC_pct", "VA_NUC", "VA_ALL"], ["sum", "VT_ALL", "VT_ALL"], ["sum", "WA_ALL", "WA_ALL"], ["sum", "WA_NUC", "WA_NUC"], ["share", "WA_NUC_pct", "WA_NUC", "WA_ALL"], ["sum", "WI_ALL", "WI_ALL"], ["sum", "WI_NUC", "WI_NUC"], ["share", "WI_NUC_pct", "WI_NUC", "WI_ALL"], ["sum", "WV_ALL", "WV_ALL"], ["sum", "WY_ALL", "WY_ALL"]]
EXPECTED = {"US_ALL": 3468022969.23, "US_NUC": 595750466.0, "US_NUC_pct": 17.178388704048107, "AK_ALL": 5527910.5, "AL_ALL": 109826269.48, "AL_NUC": 33846521.0, "AL_NUC_pct": 30.818237895409574, "AR_ALL": 52315169.08, "AR_NUC": 10869067.0, "AR_NUC_pct": 20.776128972036958, "AZ_ALL": 92655686.89, "AZ_NUC": 24334077.0, "AZ_NUC_pct": 26.26290713152793, "CA_ALL": 153208657.44, "CA_NUC": 14478782.0, "CA_NUC_pct": 9.450368041812665, "CO_ALL": 41972749.37, "CT_ALL": 34914069.58, "CT_NUC": 12707613.0, "CT_NUC_pct": 36.396825557337394, "DC_ALL": 163042.64, "DE_ALL": 3709308.85, "FL_ALL": 211884270.85999998, "FL_NUC": 20765452.0, "FL_NUC_pct": 9.800374475989548, "GA_ALL": 115056619.31, "GA_NUC": 37332381.0, "GA_NUC_pct": 32.446965001999935, "HI_ALL": 7042865.79, "IA_ALL": 55723603.23, "ID_ALL": 16370183.27, "IL_ALL": 149960167.13, "IL_NUC": 73204807.0, "IL_NUC_pct": 48.816167920471166, "IN_ALL": 83463779.19, "KS_ALL": 50216569.61, "KS_NUC": 7947680.0, "KS_NUC_pct": 15.82680788776404, "KY_ALL": 56350660.86, "LA_ALL": 83324686.27, "LA_NUC": 13510935.0, "LA_NUC_pct": 16.214804525300018, "MA_ALL": 14400477.97, "MD_ALL": 31174244.740000002, "MD_NUC": 10984184.0, "MD_NUC_pct": 35.23480389536455, "ME_ALL": 10962091.34, "MI_ALL": 93343501.56, "MI_NUC": 19290540.0, "MI_NUC_pct": 20.66618423094005, "MN_ALL": 43227552.1, "MN_NUC": 10026604.0, "MN_NUC_pct": 23.19493821164118, "MO_ALL": 55366572.79, "MO_NUC": 7811006.0, "MO_NUC_pct": 14.107801163034567, "MS_ALL": 61388748.49, "MS_NUC": 7555716.0, "MS_NUC_pct": 12.307981814014008, "MT_ALL": 19851062.05, "NC_ALL": 108362706.45, "NC_NUC": 30926209.0, "NC_NUC_pct": 28.539531738504305, "ND_ALL": 33731045.2, "NE_ALL": 29672655.88, "NE_NUC": 4901111.0, "NE_NUC_pct": 16.517264311697332, "NH_ALL": 13762149.22, "NH_NUC": 7127360.0, "NH_NUC_pct": 51.78958523165904, "NJ_ALL": 46608662.58, "NJ_NUC": 21472221.0, "NJ_NUC_pct": 46.06916356620332, "NM_ALL": 36456452.58, "NV_ALL": 37322779.95, "NY_ALL": 102733129.75, "NY_NUC": 19889491.0, "NY_NUC_pct": 19.360347580571982, "OH_ALL": 119964672.53, "OH_NUC": 13001381.0, "OH_NUC_pct": 10.837674730240852, "OK_ALL": 76562785.67, "OR_ALL": 50071812.449999996, "PA_ALL": 188522250.97, "PA_NUC": 57132537.0, "PA_NUC_pct": 30.305460870553492, "RI_ALL": 6740001.05, "SC_ALL": 78927031.22, "SC_NUC": 40173165.0, "SC_NUC_pct": 50.89912084495099, "SD_ALL": 15877403.05, "TN_ALL": 66675166.66, "TN_NUC": 29356683.0, "TN_NUC_pct": 44.02941075453174, "TX_ALL": 483955885.33, "TX_NUC": 30539642.0, "TX_NUC_pct": 6.31041855791786, "UT_ALL": 29818647.44, "VA_ALL": 81236153.46, "VA_NUC": 21935001.0, "VA_NUC_pct": 27.001525879484937, "VT_ALL": 1520586.32, "WA_ALL": 82547299.96, "WA_NUC": 7255163.0, "WA_NUC_pct": 8.789097891167415, "WI_ALL": 48727700.93, "WI_NUC": 7375137.0, "WI_NUC_pct": 15.135409344665751, "WV_ALL": 42772849.93, "WY_ALL": 32052620.45}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q252.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
