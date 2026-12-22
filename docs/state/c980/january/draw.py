#!/usr/bin/env python3
"""The stills of January's posts (chain 980 part H) in the template of the posted videos: the kicker, a plain title, the picture, the legend row with
its unit first, the rule, the source line. No other words. HTML photographed by headless Chrome at scale 2; no bundle, no install.
Usage: draw.py <figures.json> <hours.csv> <states-albers-10m.json> <fontsource folder> <chrome.exe> <out> <temp> [view ...]"""
import csv, datetime as dt, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
fig, hours, atlas, fonts, chrome, out, tmp = [os.path.abspath(p) for p in sys.argv[1:8]]; O = json.load(open(fig, encoding="utf-8"))["figures"]
C = {"fog": "#F7F3EA", "rule": "#E3DED1", "cap": "#6B675F", "ink": "#2E2D29", "card": "#8C1515"}; R4 = ["#EBD9D2", "#D9A9A2", "#B7605C", "#8C1515"]; NONE, GREY = "#D3CDBF", "#A39D8F"
FIPS = dict(zip("01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56".split(), "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()))
T = json.load(open(atlas, encoding="utf-8")); (sx, sy), (tx, ty) = T["transform"]["scale"], T["transform"]["translate"]; ARC = []
for a in T["arcs"]:
    x = y = 0; p = []
    for dx, dy in a: x += dx; y += dy; p.append((x * sx + tx, y * sy + ty))
    ARC.append(p)
def ring(r):
    p = []
    for i in r: q = ARC[i] if i >= 0 else ARC[~i][::-1]; p += q[1:] if p else q
    return p
def area(p): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2
def mid(p): A = area(p); return [sum((a[k] + b[k]) * (a[0] * b[1] - b[0] * a[1]) for a, b in zip(p, p[1:] + p[:1])) / (6 * A) for k in (0, 1)]
SHAPE, MID = {}, {}
for g in T["objects"]["states"]["geometries"]:
    s = FIPS[g["id"]]; polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]; rs = [ring(r) for p in polys for r in p]
    SHAPE[s] = "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in r) + "Z" for r in rs); MID[s] = mid(max((ring(p[0]) for p in polys), key=lambda r: abs(area(r))))
MID.update({"LA": [562, 466], "MI": [690, 196], "CA": [80, 300], "ID": [208, 176], "WV": [764, 290], "VA": [806, 298], "KY": [702, 306], "OK": [456, 372], "MN": [518, 142], "NV": [138, 262], "AK": [112, 530], "NY": [840, 175], "SC": [784, 385], "TN": [676, 352], "NC": [806, 340], "MS": [612, 426], "ME": [922, 90], "WA": [124, 62], "IL": [612, 270], "IN": [665, 262]})
SIDE = {"VT": (838, 92, "end"), "NH": (838, 62, "end"), "MA": (946, 172, "start"), "RI": (946, 198, "start"), "CT": (946, 224, "start"), "NJ": (900, 252, "start"), "DE": (900, 278, "start"), "MD": (900, 304, "start"), "FL": (868, 520, "start"), "HI": (362, 574, "start")}
def usmap(fill, label, size=17, side=17, only=None):
    g = "".join(f'<path d="{d}" fill="{fill.get(s, NONE)}" stroke="{C["fog"]}" stroke-width="1.4" stroke-linejoin="round"/>' for s, d in SHAPE.items() if s != "DC"); t = ""
    for s in SHAPE:
        if s == "DC" or s not in label or (only and s not in only): continue
        if s in SIDE:
            x, y, a = SIDE[s] if s != "HI" or len(label[s]) < 6 else (362, 601, "start"); mx, my = MID[s] if s not in ("FL", "HI") else ({"FL": (800, 520), "HI": (332, 584)}[s]); e = x - 5 if a == "start" else x + 5; t += f'<path d="M{mx:.0f},{my:.0f}L{e},{y - 6}" stroke="{C["ink"]}" stroke-width="1" opacity=".55"/><text x="{x}" y="{y}" text-anchor="{a}" fill="{C["ink"]}" font-size="{side}">{s} {label[s].replace("|", " ")}</text>'
        else:
            x, y = MID[s]; ink = "#fff" if fill.get(s) in (R4[2], R4[3], C["card"]) else C["ink"]; L = label[s].split("|"); n = len(L); z = size * (.82 if max(map(len, L)) > 9 and s != "TX" else 1)
            t += "".join(f'<text x="{x:.0f}" y="{y + 6 + (i - (n - 1) / 2) * size * 1.02:.0f}" text-anchor="middle" fill="{ink}" font-size="{z:.1f}">{w}</text>' for i, w in enumerate(L))
    return g + f'<g font-family="P" font-weight="500">{t}</g>'
def svg(inner, W=930, top=262, vb="-10 0 1010 610"): x = [float(v) for v in vb.split()]; return f'<svg style="position:absolute;left:{(1080 - W) // 2}px;top:{top}px;overflow:visible" width="{W}" height="{W * x[3] / x[2]:.0f}" viewBox="{vb}">{inner}</svg>'
def legend(unit, tiles): return f'<span style="margin-right:4px">{unit}</span>' + "".join(f'<span style="display:inline-flex;align-items:center;margin-left:20px"><i style="width:26px;height:26px;background:{c};margin-right:9px"></i>{w}</span>' for c, w in tiles)
def classes(D, cuts, ramp=R4): e = 1 if max(map(abs, D.values())) < 20 and cuts[-1] == 12.5 else 0; return {s: ramp[sum((round(v, e) if v >= 1 else v) >= c for c in cuts)] for s, v in D.items()}  # the class follows the figure as printed
def axes(ys, y, x0=60, x1=930, fmt=str): return "".join(f'<path d="M{x0},{y(v):.0f}H{x1}" stroke="{C["rule"]}" stroke-width="2"/><text x="{x0 - 12}" y="{y(v) + 8:.0f}" text-anchor="end" font-size="23" fill="{C["cap"]}">{fmt(v)}</text>' for v in ys)
def line(pts, c, w=6): return f'<path d="M{"L".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def two(A, B, na, nb, ys, fmt, ends, unit, ticks, place):
    X = sorted(A); x = lambda v: 60 + (v - X[0]) / (X[-1] - X[0]) * 780; y = lambda v: 520 - v / ys[-1] * 490; P = lambda D: [(x(k), y(D[k])) for k in X]; g = axes(ys, y, fmt=fmt)
    g += line(P(B), GREY) + line(P(A), C["card"], 8) + "".join(f'<text x="{x(v):.0f}" y="560" text-anchor="middle" font-size="23" fill="{C["cap"]}">{v}</text>' for v in ticks)
    near = max(0, 32 - abs(y(A[X[-1]]) - y(B[X[-1]]))) / 2; up = 1 if A[X[-1]] > B[X[-1]] else -1
    for D, c, e, o in ((A, C["card"], ends[0], -near * up), (B, C["cap"], ends[1], near * up)): g += f'<circle cx="{x(X[-1]):.0f}" cy="{y(D[X[-1]]):.0f}" r="9" fill="{c}"/><text x="{x(X[-1]) + 18:.0f}" y="{y(D[X[-1]]) + 9 + o:.0f}" font-size="30" font-weight="500" fill="{c}">{e}</text>'
    for n, c, (a, b) in ((na, C["card"], place[0]), (nb, C["cap"], place[1])): g += f'<text x="{a}" y="{b}" font-size="30" font-weight="500" fill="{c}">{n}</text>'
    return svg(f'<g font-family="P">{g}</g>', 936, 258, "0 0 936 575"), legend(unit, [])
I = lambda D: {int(k): v for k, v in D.items()}
NAMES = dict(TX="France", FL="Spain", PA="South|Africa", CA="Egypt", IL="Malaysia", AL="Argentina", OH="Argentina", GA="Argentina", NC="Philippines", NY="Kazakhstan", MI="Philippines", AZ="Colombia", VA="Bangladesh", WA="Bangladesh")
FAMOUS = set("CHN IND RUS JPN BRA CAN KOR FRA DEU SAU IDN IRN MEX TUR VNM AUS GBR ESP ITA ZAF EGY THA SWE ARE POL NOR PAK IRQ ARG PHL NLD COL UKR DZA CHL VEN FIN ISR CHE CZE BEL AUT PER SGP QAT ROU PRT GRC MAR NZL HUN DNK IRL NGA ISL CUB KEN JAM CRI BOL HRV BGR ECU LBY".split())
def nearest():
    """one country for each state, no country twice: totals within 15% of each other, the closest first, a familiar and short name before another"""
    from scipy.optimize import linear_sum_assignment as pair
    W = {k: v for k, v in O["generation_2024_twh"]["countries"].items() if k in LONG and k != "USA"}; S = O["generation_2024_twh"]["states"]; a, b = list(S), list(W)
    cost = [[(abs(W[c] / S[s] - 1) + (0 if c in FAMOUS else .06) + .004 * max(0, max(map(len, LONG[c].split("|"))) - 7)) + (.3 if max(map(len, LONG[c].split("|"))) > {"MI": 8, "NY": 7, "HI": 5, "OK": 6, "KY": 6, "IN": 7, "WI": 8, "IL": 6, "LA": 6, "MS": 6, "WV": 5}.get(s, 99) else 0) if abs(W[c] / S[s] - 1) <= .15 else 9 for c in b] for s in a]
    r = {a[i]: (LONG[b[j]], round((W[b[j]] / S[a[i]] - 1) * 100, 1)) for i, j in zip(*pair(cost)) if cost[i][j] < 9}; r.update({s: ("", None) for s in S if s not in r}); return r
LONG = dict(CHN="China", IND="India", RUS="Russia", JPN="Japan", BRA="Brazil", CAN="Canada", KOR="South Korea", FRA="France", DEU="Germany", SAU="Saudi|Arabia", IDN="Indonesia", IRN="Iran", MEX="Mexico", TUR="Turkey", VNM="Vietnam", AUS="Australia", GBR="Britain", ESP="Spain", ITA="Italy", ZAF="South|Africa", EGY="Egypt", THA="Thailand", MYS="Malaysia", SWE="Sweden", ARE="Emirates", POL="Poland", NOR="Norway", PAK="Pakistan", IRQ="Iraq", ARG="Argentina", PHL="Philippines", KAZ="Kazakhstan", NLD="Netherlands", COL="Colombia", BGD="Bangladesh", UKR="Ukraine", DZA="Algeria", KWT="Kuwait", CHL="Chile", VEN="Venezuela", FIN="Finland", ISR="Israel", UZB="Uzbekistan", CHE="Switzerland", CZE="Czechia", BEL="Belgium", AUT="Austria", PER="Peru", SGP="Singapore", QAT="Qatar", ROU="Romania", PRY="Paraguay", LAO="Laos", PRT="Portugal", BLR="Belarus", OMN="Oman", GRC="Greece", MAR="Morocco", NZL="New|Zealand", BGR="Bulgaria", HUN="Hungary", DNK="Denmark", IRL="Ireland", SRB="Serbia", AZE="Azerbaijan", ECU="Ecuador", NGA="Nigeria", GHA="Ghana", SVK="Slovakia", ISL="Iceland", JOR="Jordan", LKA="Sri Lanka", CUB="Cuba", CRI="Costa Rica", KEN="Kenya", URY="Uruguay", LBN="Lebanon", SVN="Slovenia", HRV="Croatia", BOL="Bolivia", GTM="Guatemala", HND="Honduras", PAN="Panama", ZMB="Zambia", GEO="Georgia", TUN="Tunisia", EST="Estonia", LVA="Latvia", LTU="Lithuania", LUX="Luxembourg", CYP="Cyprus", NPL="Nepal", MMR="Myanmar", BHR="Bahrain", ALB="Albania", KHM="Cambodia", MNG="Mongolia", ARM="Armenia", CMR="Cameroon", SEN="Senegal", UGA="Uganda", ZWE="Zimbabwe", TZA="Tanzania", ETH="Ethiopia", SDN="Sudan", MOZ="Mozambique", AGO="Angola", NAM="Namibia", BWA="Botswana", MLT="Malta", JAM="Jamaica", HTI="Haiti", NIC="Nicaragua", SLV="El Salvador", DOM="Dominican|Rep.", TTO="Trinidad", BRN="Brunei", MKD="N. Macedonia", MDA="Moldova", BIH="Bosnia", MNE="Montenegro", SYR="Syria", YEM="Yemen", LBY="Libya", PNG="Papua N. G.")
def view(k):
    if k == "coal":
        a, b, top = set(O["coal_top"]["2001"]["states"]), set(O["coal_top"]["2025"]["states"]), O["coal_top"]["2025"]["top"]; assert b <= a and len(b) == 9 and len(a) == 32
        W = {"natural_gas": "Gas", "nuclear": "Nuclear", "wind": "Wind", "hydro": "Hydro", "oil_and_other": "Oil", "coal": "Coal", "solar": "Solar"}
        return svg(usmap({s: R4[3] if s in b else R4[1] if s in a else NONE for s in top}, {s: W[t] for s, t in top.items()}, 15.5)), legend("Top source", [(R4[3], "coal in 2001 and 2025"), (R4[1], "coal in 2001 only"), (NONE, "coal in neither")])
    if k == "newmexico":
        A, B = I(O["oil"]["new_mexico"]), I(O["oil"]["mexico"]); d = lambda D: {k: v / 1e3 for k, v in D.items()}; return two(d(A), d(B), "New Mexico", "Mexico", [0, 1, 2, 3], str, (f"{A[2025] / 1e3:.1f}", f"{B[2025] / 1e3:.1f}"), "Million barrels of oil a day", (2010, 2015, 2020, 2025), ((400, 330), (130, 80)))
    if k == "pennsylvania":
        A, B = I(O["gas"]["pennsylvania"]), I(O["gas"]["canada"]); d = lambda D: {k: v / 1e3 for k, v in D.items()}; return two(d(A), d(B), "Pennsylvania", "Canada", [0, 2, 4, 6, 8], str, (f"{A[2024] / 1e3:.1f}", f"{B[2024] / 1e3:.1f}"), "Trillion cubic feet of natural gas a year", (2010, 2014, 2019, 2024), ((290, 330), (90, 118)))
    if k == "countries":
        n = nearest(); L = {s: v[0] for s, v in n.items() if v[0]}; big = {s: O["generation_2024_twh"]["states"][s] for s in n}; return svg(usmap(classes(big, (50, 100, 200)), L, 14, 15.5)), legend("Billion kWh in 2024", list(zip(R4, ("under 50", "50 to 99", "100 to 199", "200 and up"))))
    if k == "solar": D = {s: v for s, v in O["solar_homes_pct_2025"].items() if s in SHAPE and s != "DC"}; return svg(usmap(classes(D, (1, 3, 10)), {s: f"{v:.0f}%" if v >= 1 else "<1%" for s, v in D.items()})), legend("% of homes with solar", list(zip(R4 + [NONE], ("under 1", "1 to 2", "3 to 9", "10 and up", "not reported"))))
    if k == "turbines": D = {s: O["turbines"].get(s, 0) for s in SHAPE}; return svg(usmap({**classes(D, (1, 1000, 5000)), **{s: NONE for s in D if D[s] == 0}}, {s: f"{v:,}" for s, v in D.items()}, 16)), legend("Wind turbines", [(NONE, "none")] + list(zip(R4[1:], ("1 to 999", "1,000 to 4,999", "5,000 and up"))))
    if k == "homes": D = {s: v / 1e3 for s, v in O["home_kwh_2025"].items()}; return svg(usmap(classes(D, (8, 10, 12.5)), {s: f"{v:.1f}" for s, v in D.items()})), legend("Thousand kWh a year", list(zip(R4, ("under 8", "8 to 9.9", "10 to 12.4", "12.5 and up"))))
    if k == "oneplant": D = {s: v["pct"] for s, v in O["one_plant_2025"].items()}; return svg(usmap(classes(D, (10, 20, 35)), {s: f"{v:.0f}%" for s, v in D.items()})), legend("% from the biggest plant", list(zip(R4, ("under 10", "10 to 19", "20 to 34", "35 and up"))))
    if k == "hydro": D = O["hydro_pct_2025"]; return svg(usmap(classes(D, (5, 20, 40)), {s: f"{v:.0f}%" if v >= 1 else "<1%" if v > 0 else "0" for s, v in D.items()})), legend("% of electricity from dams", list(zip(R4, ("under 5", "5 to 19", "20 to 39", "40 and up"))))
    if k == "growth": D = O["sales_change_2019_2025"]; f = {s: (GREY if v < 0 else R4[sum(v >= c for c in (5, 15, 25))]) for s, v in D.items()}; return svg(usmap(f, {s: f"{v:+.0f}%".replace("-", "−") for s, v in D.items()})), legend("% change", [(GREY, "down"), (R4[0], "0 to 4"), (R4[1], "5 to 14"), (R4[2], "15 to 24"), (R4[3], "25 and up")])
    if k == "gas": D = O["gas_homes_pct_2024"]; D = {s: v for s, v in D.items() if s in SHAPE and s != "DC"}; return svg(usmap(classes(D, (20, 40, 60)), {s: f"{v:.0f}%" for s, v in D.items()})), legend("% of homes with natural gas", list(zip(R4, ("under 20", "20 to 39", "40 to 59", "60 and up"))))
    if k == "iowa":
        D = O["wind_pct_2024"]; dk = O["wind"]["country_pct_2024"]["DNK"]; m = usmap({**classes(D, (10, 25, 50)), **{s: NONE for s in D if D[s] == 0}}, {s: f"{v:.0f}%" if v >= 1 else "<1%" if v > 0 else "0" for s, v in D.items()})
        return svg(m + f'<rect x="886" y="372" width="104" height="82" fill="{R4[3]}"/><g font-family="P" font-weight="500" fill="#fff" text-anchor="middle"><text x="938" y="406" font-size="18">Denmark</text><text x="938" y="436" font-size="25">{dk:.0f}%</text></g>'), legend("% from wind, 2024", [(NONE, "none")] + list(zip(R4, ("under 10", "10 to 24", "25 to 49", "50 and up"))))
    if k == "illinois":
        D = O["nuclear_state_2024_twh"]; ja = O["nuclear_2024_twh"]["countries"]["JPN"]; f = {s: NONE if v < .5 else R4[sum(v >= c for c in (20, 40, 70))] for s, v in D.items()}
        return svg(usmap(f, {s: f"{v:.0f}" for s, v in D.items() if v >= .5}) + f'<rect x="886" y="372" width="104" height="82" fill="{R4[3]}"/><g font-family="P" font-weight="500" fill="#fff" text-anchor="middle"><text x="938" y="406" font-size="18">Japan</text><text x="938" y="436" font-size="25">{ja:.0f}</text></g>'), legend("Nuclear, billion kWh, 2024", [(NONE, "none")] + list(zip(R4, ("under 20", "20 to 39", "40 to 69", "70 and up"))))
    if k == "txsolar": A, B = I(O["solar_farms_twh"]["TX"]), I(O["solar_farms_twh"]["CA"]); return two(A, B, "Texas", "California", [0, 20, 40, 60, 80], str, (f"{A[2025]:.0f}", f"{B[2025]:.0f}"), "Billion kilowatt-hours a year from solar farms", (2018, 2020, 2022, 2025), ((470, 455), (150, 285)))
    if k == "outages": D = {s: v["hours"] for s, v in O["outages_2021_2025"]["states"].items()}; return svg(usmap(classes(D, (3, 6, 12)), {s: f"{v:.0f}" for s, v in D.items()}, 19)), legend("Hours a year, 2021 to 2025 average", list(zip(R4, ("under 3", "3 to 5", "6 to 11", "12 and up"))))
    if k == "co2": D = O["co2_change_2005_2024"]; f = {s: (GREY if v > 0 else R4[sum(-v >= c for c in (20, 40, 60))]) for s, v in D.items() if s in SHAPE}; return svg(usmap(f, {s: f"{v:+.0f}%".replace("-", "−") for s, v in D.items() if s in SHAPE}, 16, 16)), legend("% change", [(R4[3], "−60 or more"), (R4[2], "−40 to −59"), (R4[1], "−20 to −39"), (R4[0], "less"), (GREY, "up")])
    if k == "trade": D = O["bought_in_pct_2024"]; f = {s: (R4[3] if v <= -50 else R4[2] if v <= -20 else R4[1] if v < -2 else NONE if v <= 2 else GREY) for s, v in D.items() if s in SHAPE}; return svg(usmap(f, {s: f"{abs(v):.0f}%" for s, v in D.items() if s in SHAPE and abs(v) > 2})), legend("% of the state's own use", [(R4[3], "sends 50 or more"), (R4[2], "20 to 49"), (R4[1], "3 to 19"), (GREY, "brings in"), (NONE, "even")])
    if k == "evs": D = {s: v for s, v in O["ev"]["count"].items() if s in SHAPE and s != "DC"}; return svg(usmap(classes(D, (25000, 100000, 1000000)), {s: f"{v / 1e6:.2f}M" if v >= 1e6 else f"{v / 1e3:.0f}k" for s, v in D.items()}, 16)), legend("Electric cars, 2025", list(zip(R4, ("under 25,000", "25,000 to 99,999", "100,000 and up", "1 million"))))
    if k == "china":
        P = {a: round(v) for a, v in O["china_power_2024"].items()}; y = lambda v: v / 11000 * 520; big = lambda x, yy, v, c: f'<text x="{x}" y="{yy:.0f}" text-anchor="middle" fill="{c}" font-size="34" font-weight="500">{v:,}</text>'; b = 540
        g = f'<rect x="130" y="{540 - y(P["china"]):.0f}" width="270" height="{y(P["china"]):.0f}" fill="{C["card"]}"/>' + big(265, 540 - y(P["china"]) - 14, P["china"], C["card"])
        for n, k2, c in (("United States", "us", "#A9A395"), ("European Union", "eu", "#C0BAAC"), ("India", "india", "#D3CDBF")): h = y(P[k2]); b -= h; g += f'<rect x="540" y="{b:.1f}" width="270" height="{h - 2:.1f}" fill="{c}"/><text x="675" y="{b + h / 2 + 9:.0f}" text-anchor="middle" font-size="24" fill="{C["ink"]}">{n} {P[k2]:,}</text>'
        s = P["us"] + P["eu"] + P["india"]; assert abs(s - (O["china_power_2024"]["us"] + O["china_power_2024"]["eu"] + O["china_power_2024"]["india"])) < 1; g += big(675, b - 14, s, C["ink"]) + "".join(f'<text x="{x}" y="572" text-anchor="middle" font-size="27" fill="{C["ink"]}">{t}</text>' for x, t in ((265, "China"), (675, "The three together"))); return svg(f'<g font-family="P">{g}</g>', 936, 256, "0 0 936 580"), legend("Billion kilowatt-hours of electricity made in 2024", [])
    if k == "coalworld":
        D = {a: v for a, v in I(O["coal_use"]["china_pct_of_world"]).items() if a >= 2000}; x = lambda v: 60 + (v - 2000) / 24 * 780; y = lambda v: 520 - v / 60 * 490; g = axes([0, 20, 40, 60], y, fmt=lambda v: f"{v}%") + f'<path d="M60,{y(50):.0f}H930" stroke="{C["ink"]}" stroke-width="2" stroke-dasharray="4 8"/><text x="66" y="{y(50) - 12:.0f}" font-size="25" fill="{C["ink"]}">half the world</text>' + line([(x(a), y(v)) for a, v in D.items()], C["card"], 8)
        g += f'<circle cx="{x(2024):.0f}" cy="{y(D[2024]):.0f}" r="9" fill="{C["card"]}"/><text x="{x(2024) + 16:.0f}" y="{y(D[2024]) + 9:.0f}" font-size="30" font-weight="500" fill="{C["card"]}">{D[2024]:.0f}%</text>' + "".join(f'<text x="{x(v):.0f}" y="560" text-anchor="middle" font-size="23" fill="{C["cap"]}">{v}</text>' for v in (2000, 2008, 2016, 2024)); return svg(f'<g font-family="P">{g}</g>', 936, 258, "0 0 936 575"), legend("China's share of the coal the world burns, %", [])
    if k == "hours":
        H = O["hours_2026"]; J, U = H["january"], H["july"]; lo = 400; x = lambda h: 60 + h / 23 * 850; y = lambda v: 520 - (v - lo) / 350 * 490; g = axes([400, 500, 600, 700], y) + line([(x(i), y(v)) for i, v in enumerate(U)], GREY, 7) + line([(x(i), y(v)) for i, v in enumerate(J)], C["card"], 8)
        for V, c, hs in ((J, C["card"], H["january_peaks"]), (U, C["cap"], [H["july_peak"]])): g += "".join(f'<circle cx="{x(h):.0f}" cy="{y(V[h]):.0f}" r="10" fill="{c}"/>' for h in hs)
        g += f'<text x="{x(3):.0f}" y="{y(J[3]) - 26:.0f}" font-size="0"></text><text x="{x(14.2):.0f}" y="{y(J[14]) + 48:.0f}" text-anchor="middle" font-size="30" font-weight="500" fill="{C["card"]}">January</text><text x="{x(11.2):.0f}" y="{y(U[11]) - 40:.0f}" text-anchor="end" font-size="30" font-weight="500" fill="{C["cap"]}">July</text>' + "".join(f'<text x="{x(h):.0f}" y="560" text-anchor="middle" font-size="23" fill="{C["cap"]}">{t}</text>' for h, t in ((0, "midnight"), (6, "6 am"), (12, "noon"), (18, "6 pm"))); return svg(f'<g font-family="P">{g}</g>', 936, 258, "0 0 936 575"), legend("Thousand megawatts, average day of 2026, Eastern time", [])
E1 = "Source: EIA, "; V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "titles.json"), encoding="utf-8"))
face = lambda fam, folder, w: f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file:///{fonts.replace(os.sep, '/')}/{folder}/files/{folder}-latin-{w}-normal.woff2')}}"
FONT = face("S", "source-serif-4", 600) + face("P", "ibm-plex-sans", 400) + face("P", "ibm-plex-sans", 500)
def draw(k):
    pic, leg = view(k); v = V[k]; html = f"""<!doctype html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1080px;background:{C['fog']};color:{C['ink']};font-family:P;position:relative;overflow:hidden}}div{{position:absolute}}</style>
<div style="left:72px;top:64px;line-height:1;display:flex;align-items:baseline;gap:10px"><span style="font:600 34px/1 S;color:{C['card']}">ERW</span><span style="font:400 32.5px/1 P;position:relative;top:-2.5px">Research</span></div>
<div style="left:72px;right:60px;top:122px;font:600 {v.get('size', 58)}px/1.1 S">{v['title']}</div>{pic}
<div style="left:72px;right:60px;top:838px;height:30px;font:400 22px/1 P;display:flex;align-items:center;white-space:nowrap">{leg}</div>
<div style="left:72px;right:72px;top:884px;height:2px;background:{C['rule']}"></div><div style="left:72px;right:72px;top:910px;font:400 21px/1.42 P;color:{C['cap']}">{v['source']}</div>"""
    p = os.path.join(tmp, k + ".html"); open(p, "w", encoding="utf-8").write(html); png = os.path.join(out, k + "_sq.png")
    if os.path.exists(png): os.remove(png)
    for turn in range(3):   # headless Chrome sometimes never exits: a fresh profile and a short wait
        try: subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions", "--disable-background-networking", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1080", f"--user-data-dir={os.path.join(tmp, f'chrome_{k}_{os.getpid()}_{turn}')}", "--virtual-time-budget=3000", f"--screenshot={png}", "file:///" + p.replace(os.sep, "/")], check=True, capture_output=True, timeout=15)
        except subprocess.TimeoutExpired: pass
        if os.path.exists(png) and os.path.getsize(png) > 20000: break
    else: raise SystemExit(f"stopped: {k} was not drawn")
    return k, os.path.getsize(png)
if __name__ == "__main__":
    os.makedirs(out, exist_ok=True); os.makedirs(tmp, exist_ok=True); W = sys.argv[8:] or list(V)
    with ThreadPoolExecutor(4) as ex: print(*ex.map(draw, W))
    if "countries" in W: print({s: v for s, v in nearest().items()})
