"""Reprint the figures of question q320 of chain 920 from q320.csv alone.

How much of what American homes use do their own rooftop panels make, state by state?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q320.py [q320.csv]
"""
import csv, os, sys

SPEC = [["sum", "dpv_AK", "dpv_AK"], ["sum", "res_AK", "res_AK"], ["share", "share_AK", "dpv_AK", "res_AK"], ["sum", "dpv_AR", "dpv_AR"], ["sum", "res_AR", "res_AR"], ["share", "share_AR", "dpv_AR", "res_AR"], ["sum", "dpv_AZ", "dpv_AZ"], ["sum", "res_AZ", "res_AZ"], ["share", "share_AZ", "dpv_AZ", "res_AZ"], ["sum", "dpv_CA", "dpv_CA"], ["sum", "res_CA", "res_CA"], ["share", "share_CA", "dpv_CA", "res_CA"], ["sum", "dpv_CO", "dpv_CO"], ["sum", "res_CO", "res_CO"], ["share", "share_CO", "dpv_CO", "res_CO"], ["sum", "dpv_CT", "dpv_CT"], ["sum", "res_CT", "res_CT"], ["share", "share_CT", "dpv_CT", "res_CT"], ["sum", "dpv_DC", "dpv_DC"], ["sum", "res_DC", "res_DC"], ["share", "share_DC", "dpv_DC", "res_DC"], ["sum", "dpv_DE", "dpv_DE"], ["sum", "res_DE", "res_DE"], ["share", "share_DE", "dpv_DE", "res_DE"], ["sum", "dpv_FL", "dpv_FL"], ["sum", "res_FL", "res_FL"], ["share", "share_FL", "dpv_FL", "res_FL"], ["sum", "dpv_GA", "dpv_GA"], ["sum", "res_GA", "res_GA"], ["share", "share_GA", "dpv_GA", "res_GA"], ["sum", "dpv_HI", "dpv_HI"], ["sum", "res_HI", "res_HI"], ["share", "share_HI", "dpv_HI", "res_HI"], ["sum", "dpv_IA", "dpv_IA"], ["sum", "res_IA", "res_IA"], ["share", "share_IA", "dpv_IA", "res_IA"], ["sum", "dpv_ID", "dpv_ID"], ["sum", "res_ID", "res_ID"], ["share", "share_ID", "dpv_ID", "res_ID"], ["sum", "dpv_IL", "dpv_IL"], ["sum", "res_IL", "res_IL"], ["share", "share_IL", "dpv_IL", "res_IL"], ["sum", "dpv_IN", "dpv_IN"], ["sum", "res_IN", "res_IN"], ["share", "share_IN", "dpv_IN", "res_IN"], ["sum", "dpv_KS", "dpv_KS"], ["sum", "res_KS", "res_KS"], ["share", "share_KS", "dpv_KS", "res_KS"], ["sum", "dpv_KY", "dpv_KY"], ["sum", "res_KY", "res_KY"], ["share", "share_KY", "dpv_KY", "res_KY"], ["sum", "dpv_LA", "dpv_LA"], ["sum", "res_LA", "res_LA"], ["share", "share_LA", "dpv_LA", "res_LA"], ["sum", "dpv_MA", "dpv_MA"], ["sum", "res_MA", "res_MA"], ["share", "share_MA", "dpv_MA", "res_MA"], ["sum", "dpv_MD", "dpv_MD"], ["sum", "res_MD", "res_MD"], ["share", "share_MD", "dpv_MD", "res_MD"], ["sum", "dpv_ME", "dpv_ME"], ["sum", "res_ME", "res_ME"], ["share", "share_ME", "dpv_ME", "res_ME"], ["sum", "dpv_MI", "dpv_MI"], ["sum", "res_MI", "res_MI"], ["share", "share_MI", "dpv_MI", "res_MI"], ["sum", "dpv_MN", "dpv_MN"], ["sum", "res_MN", "res_MN"], ["share", "share_MN", "dpv_MN", "res_MN"], ["sum", "dpv_MO", "dpv_MO"], ["sum", "res_MO", "res_MO"], ["share", "share_MO", "dpv_MO", "res_MO"], ["sum", "dpv_MS", "dpv_MS"], ["sum", "res_MS", "res_MS"], ["share", "share_MS", "dpv_MS", "res_MS"], ["sum", "dpv_MT", "dpv_MT"], ["sum", "res_MT", "res_MT"], ["share", "share_MT", "dpv_MT", "res_MT"], ["sum", "dpv_NC", "dpv_NC"], ["sum", "res_NC", "res_NC"], ["share", "share_NC", "dpv_NC", "res_NC"], ["sum", "dpv_ND", "dpv_ND"], ["sum", "res_ND", "res_ND"], ["share", "share_ND", "dpv_ND", "res_ND"], ["sum", "dpv_NE", "dpv_NE"], ["sum", "res_NE", "res_NE"], ["share", "share_NE", "dpv_NE", "res_NE"], ["sum", "dpv_NH", "dpv_NH"], ["sum", "res_NH", "res_NH"], ["share", "share_NH", "dpv_NH", "res_NH"], ["sum", "dpv_NJ", "dpv_NJ"], ["sum", "res_NJ", "res_NJ"], ["share", "share_NJ", "dpv_NJ", "res_NJ"], ["sum", "dpv_NM", "dpv_NM"], ["sum", "res_NM", "res_NM"], ["share", "share_NM", "dpv_NM", "res_NM"], ["sum", "dpv_NV", "dpv_NV"], ["sum", "res_NV", "res_NV"], ["share", "share_NV", "dpv_NV", "res_NV"], ["sum", "dpv_NY", "dpv_NY"], ["sum", "res_NY", "res_NY"], ["share", "share_NY", "dpv_NY", "res_NY"], ["sum", "dpv_OH", "dpv_OH"], ["sum", "res_OH", "res_OH"], ["share", "share_OH", "dpv_OH", "res_OH"], ["sum", "dpv_OK", "dpv_OK"], ["sum", "res_OK", "res_OK"], ["share", "share_OK", "dpv_OK", "res_OK"], ["sum", "dpv_OR", "dpv_OR"], ["sum", "res_OR", "res_OR"], ["share", "share_OR", "dpv_OR", "res_OR"], ["sum", "dpv_PA", "dpv_PA"], ["sum", "res_PA", "res_PA"], ["share", "share_PA", "dpv_PA", "res_PA"], ["sum", "dpv_RI", "dpv_RI"], ["sum", "res_RI", "res_RI"], ["share", "share_RI", "dpv_RI", "res_RI"], ["sum", "dpv_SC", "dpv_SC"], ["sum", "res_SC", "res_SC"], ["share", "share_SC", "dpv_SC", "res_SC"], ["sum", "dpv_SD", "dpv_SD"], ["sum", "res_SD", "res_SD"], ["share", "share_SD", "dpv_SD", "res_SD"], ["sum", "dpv_TN", "dpv_TN"], ["sum", "res_TN", "res_TN"], ["share", "share_TN", "dpv_TN", "res_TN"], ["sum", "dpv_TX", "dpv_TX"], ["sum", "res_TX", "res_TX"], ["share", "share_TX", "dpv_TX", "res_TX"], ["sum", "dpv_UT", "dpv_UT"], ["sum", "res_UT", "res_UT"], ["share", "share_UT", "dpv_UT", "res_UT"], ["sum", "dpv_VA", "dpv_VA"], ["sum", "res_VA", "res_VA"], ["share", "share_VA", "dpv_VA", "res_VA"], ["sum", "dpv_VT", "dpv_VT"], ["sum", "res_VT", "res_VT"], ["share", "share_VT", "dpv_VT", "res_VT"], ["sum", "dpv_WA", "dpv_WA"], ["sum", "res_WA", "res_WA"], ["share", "share_WA", "dpv_WA", "res_WA"], ["sum", "dpv_WI", "dpv_WI"], ["sum", "res_WI", "res_WI"], ["share", "share_WI", "dpv_WI", "res_WI"], ["sum", "dpv_WV", "dpv_WV"], ["sum", "res_WV", "res_WV"], ["share", "share_WV", "dpv_WV", "res_WV"], ["sum", "dpv_WY", "dpv_WY"], ["sum", "res_WY", "res_WY"], ["share", "share_WY", "dpv_WY", "res_WY"], ["sum", "dpv_US", "dpv_US"], ["sum", "res_US", "res_US"], ["share", "share_US", "dpv_US", "res_US"]]
EXPECTED = {"dpv_AK": 21185.96, "res_AK": 2039337.02, "share_AK": 1.0388650719438222, "dpv_AR": 579181.61, "res_AR": 19246458.01, "share_AR": 3.009289344039672, "dpv_AZ": 5796645.53, "res_AZ": 39595028.01, "share_AZ": 14.639831871153158, "dpv_CA": 34406514.98, "res_CA": 85113825.0, "share_CA": 40.42412026483359, "dpv_CO": 2233892.72, "res_CO": 20548680.990000002, "share_CO": 10.871221958660618, "dpv_CT": 1745997.08, "res_CT": 13367238.02, "share_CT": 13.06176397388636, "dpv_DC": 391182.03, "res_DC": 2489890.02, "share_DC": 15.710815612651036, "dpv_DE": 225170.84, "res_DE": 5320069.01, "share_DE": 4.232479683567112, "dpv_FL": 5214317.45, "res_FL": 141435638.99, "share_FL": 3.686706891725268, "dpv_GA": 613362.34, "res_GA": 62917702.99, "share_GA": 0.9748644830493675, "dpv_HI": 1640777.5999999999, "res_HI": 2772081.0, "share_HI": 59.18938155126058, "dpv_IA": 552268.58, "res_IA": 15089329.0, "share_IA": 3.6599942913299857, "dpv_ID": 310384.23, "res_ID": 9936216.01, "share_ID": 3.1237669318745014, "dpv_IL": 2224917.76, "res_IL": 46625606.0, "share_IL": 4.771879554766537, "dpv_IN": 424650.14, "res_IN": 34713250.0, "share_IN": 1.223308506117981, "dpv_KS": 200604.94, "res_KS": 13943811.98, "share_KS": 1.438666415523483, "dpv_KY": 181173.05, "res_KY": 27428973.0, "share_KY": 0.6605170744088741, "dpv_LA": 390334.03, "res_LA": 31699833.03, "share_LA": 1.2313441197958261, "dpv_MA": 4201897.99, "res_MA": 20861216.0, "share_MA": 20.14215273932258, "dpv_MD": 1722908.93, "res_MD": 28008354.01, "share_MD": 6.151410859006062, "dpv_ME": 1339417.92, "res_ME": 4793977.02, "share_ME": 27.93959825864998, "dpv_MI": 415017.74, "res_MI": 34574788.01, "share_MI": 1.2003478947722406, "dpv_MN": 483855.23, "res_MN": 23246776.0, "share_MN": 2.0813863823525467, "dpv_MO": 799035.11, "res_MO": 36770042.02, "share_MO": 2.1730600948603427, "dpv_MS": 33364.43, "res_MS": 19147827.009999998, "share_MS": 0.17424656062839586, "dpv_MT": 148428.74, "res_MT": 5790124.99, "share_MT": 2.563480758297067, "dpv_NC": 1025566.46, "res_NC": 64684660.03, "share_NC": 1.5854863572357867, "dpv_ND": 3373.35, "res_ND": 5137259.02, "share_ND": 0.06566439392810683, "dpv_NE": 62877.86, "res_NE": 10687424.02, "share_NE": 0.5883350364160063, "dpv_NH": 407811.97, "res_NH": 5053198.02, "share_NH": 8.070373818439833, "dpv_NJ": 3687655.53, "res_NJ": 30403688.0, "share_NJ": 12.128974386265243, "dpv_NM": 841162.51, "res_NM": 7239364.01, "share_NM": 11.61928739649051, "dpv_NV": 2272268.7199999997, "res_NV": 13905209.02, "share_NV": 16.341133144649415, "dpv_NY": 5139229.0, "res_NY": 52505369.04, "share_NY": 9.788006624779264, "dpv_OH": 601195.16, "res_OH": 54014836.019999996, "share_OH": 1.113018578409451, "dpv_OK": 272550.98, "res_OK": 24229540.03, "share_OK": 1.1248706317269697, "dpv_OR": 732548.45, "res_OR": 19630147.990000002, "share_OR": 3.731752049822421, "dpv_PA": 1481206.94, "res_PA": 56056917.019999996, "share_PA": 2.6423267970151385, "dpv_RI": 310162.62, "res_RI": 3134178.0100000002, "share_RI": 9.896139243220585, "dpv_SC": 662580.88, "res_SC": 33649192.01, "share_SC": 1.9690840713295334, "dpv_SD": 7154.05, "res_SD": 5266829.01, "share_SD": 0.1358322054203161, "dpv_TN": 86755.58, "res_TN": 45320108.0, "share_TN": 0.19142844937615772, "dpv_TX": 5411668.98, "res_TX": 170458129.01, "share_TX": 3.1747790565520773, "dpv_UT": 1105072.04, "res_UT": 11922485.01, "share_UT": 9.268806285544661, "dpv_VA": 1097896.18, "res_VA": 47172714.01, "share_VA": 2.3273966805625395, "dpv_VT": 249316.22999999998, "res_VT": 2228407.0, "share_VT": 11.188092211162502, "dpv_WA": 721427.62, "res_WA": 38623803.99, "share_WA": 1.8678316102338939, "dpv_WI": 412935.58999999997, "res_WI": 22954686.0, "share_WI": 1.7989163084173747, "dpv_WV": 79892.9, "res_WV": 11161711.01, "share_WV": 0.7157764605123923, "dpv_WY": 41052.09, "res_WY": 2930750.99, "share_WY": 1.400736198335294, "dpv_US": 93040545.82, "res_US": 1519150969.1, "share_US": 6.124509526207299}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q320.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
