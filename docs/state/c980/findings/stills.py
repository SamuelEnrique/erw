#!/usr/bin/env python3
"""The stills of the Research page's candidates (chain 980 part J), in the template of the posted videos: January's draw.py gives the page, the map and
the two-line chart; the other pictures are here. Usage: stills.py <figures.json> <states-albers-10m.json> <fontsource folder> <chrome.exe> <out> <temp> [view ...]"""
import json, os, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; sys.argv = ["draw.py", A[0], "x", *A[1:6]]; sys.path.insert(0, os.path.join(H, "..", "january")); import draw as J
O, C, GREY, NONE, R4, svg, line, axes, legend = J.O, J.C, J.GREY, J.NONE, J.R4, J.svg, J.line, J.axes, J.legend; I = J.I
CT = {c["id"]: c for c in json.load(open(os.path.join(H, "candidates.json"), encoding="utf-8"))["candidates"]}; J.V = {k: {"title": c["title"], "source": c["source"], "size": c.get("size", 56)} for k, c in CT.items()}
W = lambda g, u: (svg(f'<g font-family="P">{g}</g>', 936, 258, "0 0 936 575"), legend(u, []))
def tick(x, t): return f'<text x="{x:.0f}" y="560" text-anchor="middle" font-size="23" fill="{C["cap"]}">{t}</text>'
def bars(D, hot, unit, fmt="{:.1f}", left=250):
    n = len(D); step = min(500 / n, 170 if n < 4 else 96); h = step * .66; top = 25 + (500 - step * n) / 2; mx = max(D.values()); g = ""
    for i, (k, v) in enumerate(D.items()):
        y = top + i * step; w = v / mx * (820 - left); c = C["card"] if k in hot else GREY; tc = C["card"] if k in hot else C["ink"]
        g += f'<text x="{left - 18}" y="{y + h / 2 + 10:.0f}" text-anchor="end" font-size="29" fill="{tc}">{k}</text><rect x="{left}" y="{y:.1f}" width="{max(w, 2):.1f}" height="{h:.1f}" fill="{c}"/><text x="{left + w + 14:.0f}" y="{y + h / 2 + 11:.0f}" font-size="31" font-weight="500" fill="{tc}">{fmt.format(v)}</text>'
    return W(g, unit)
def cols(D, hot, unit, top, ys, ticks, marks, fmt=str):
    X = sorted(D); y = lambda v: 520 - v / top * 480; bw = 870 / len(X); g = axes(ys, y, fmt=fmt)
    for i, k in enumerate(X): g += f'<rect x="{60 + i * bw + bw * .12:.1f}" y="{y(D[k]):.1f}" width="{bw * .76:.1f}" height="{520 - y(D[k]):.1f}" fill="{C["card"] if k in hot else GREY}"/>'
    at = lambda k: 60 + (X.index(k) + .5) * bw
    for k, t in marks.items(): g += f'<text x="{at(k):.0f}" y="{y(D[k]) - 12:.0f}" text-anchor="middle" font-size="30" font-weight="500" fill="{C["card"] if k in hot else C["cap"]}">{t}</text>'
    return W(g + "".join(tick(at(k), k) for k in ticks), unit), at, y
def one(D, unit, lo, hi, ys, ticks, marks, fmt=str):
    X = sorted(D); x = lambda v: 60 + (v - X[0]) / (X[-1] - X[0]) * 790; y = lambda v: 520 - (v - lo) / (hi - lo) * 490; g = axes(ys, y, fmt=fmt) + line([(x(k), y(D[k])) for k in X], C["card"], 7)
    for k, (t, dx, dy, a) in marks.items(): g += f'<circle cx="{x(k):.0f}" cy="{y(D[k]):.0f}" r="9" fill="{C["card"]}"/><text x="{x(k) + dx:.0f}" y="{y(D[k]) + dy:.0f}" text-anchor="{a}" font-size="31" font-weight="500" fill="{C["card"]}">{t}</text>'
    return W(g + "".join(tick(x(k), k) for k in ticks), unit)
def pair(X0, A, B, na, nb, ys, ends, unit, ticks, place, fmt=str): return J.two({k: A[k] for k in X0}, {k: B[k] for k in X0}, na, nb, ys, fmt, ends, unit, ticks, place)
def view(k):
    if k == "russia": D = dict(O[k]["countries_2025_pct"]); D["Others"] = round(100 - sum(D.values()), 1); return bars(D, {"Russia"}, "% of the enriching for US reactors, 2025", "{:.0f}")
    if k == "offices": q = O[k]["jan_aug"]; a = I(q["data_centers"]); b = {y: v + I(q["financial"])[y] for y, v in I(q["general"]).items()}; return pair(range(2014, 2027), a, b, "Data centers", "Offices", [0, 10, 20, 30, 40, 50], (f"{a[2026]:.0f}", f"{b[2026]:.0f}"), "Billion dollars, January to August of each year", (2014, 2018, 2022, 2026), ((330, 420), (330, 215)))
    if k == "gas2002":
        D = I(O[k]["gw"]); r, at, y = cols(D, {2002}, "Gigawatts of gas power switched on, by year", 75, [0, 20, 40, 60], (1995, 2002, 2010, 2019, 2025), {2002: "68"}); x0, x1 = at(2019) - 12, at(2025) + 12
        return (r[0].replace("</g></svg>", f'<path d="M{x0:.0f},{y(17):.0f}V{y(20):.0f}H{x1:.0f}V{y(17):.0f}" fill="none" stroke="{C["cap"]}" stroke-width="2.5"/><text x="{(x0 + x1) / 2:.0f}" y="{y(22.5):.0f}" text-anchor="middle" font-size="30" font-weight="500" fill="{C["cap"]}">48 together</text></g></svg>'), r[1])
    if k == "chinasolar": c, u = I(O[k]["china"]), I(O[k]["us"]); return bars({"Added in China in 2024": c[2024] - c[2023], "All of America's": u[2024]}, {"Added in China in 2024"}, "Gigawatts of solar power, end of 2024", "{:.0f}", 350)
    if k == "prompt": return svg("".join(f'<rect x="{18 + i % 15 * 60.5:.1f}" y="{20 + i // 15 * 62:.0f}" width="50" height="50" fill="{C["card"]}"/>' for i in range(round(O[k]["prompts"] / 1000))), 936, 270, "0 0 936 575"), legend("One square is 1,000 text prompts. Together, one home in one day", [])
    if k == "microsoft": n = {"NZL": "New Zealand", "MAR": "Morocco", "DNK": "Denmark", "BGR": "Bulgaria", "IRL": "Ireland"}; D = {v: O["countries_use_2024_twh"][a] for a, v in n.items()}; D["Microsoft"] = O[k]["twh_fy2020_to_fy2025"][-1]; return bars(dict(sorted(D.items(), key=lambda t: -t[1])), {"Microsoft"}, "Billion kilowatt-hours of electricity a year")
    if k == "bill": D = I(O[k]["jan_sep_2026_dollars"]); f = lambda y: f"${D[y]:.0f}"; return one(D, "Dollars of 2026 a month, January to September", 0, 200, [0, 50, 100, 150, 200], (2008, 2014, 2020, 2026), {2010: (f(2010), 0, -22, "middle"), 2021: (f(2021), 0, 46, "middle"), 2026: (f(2026), 14, 10, "start")})
    if k == "energy": D = I(O[k]); return one(D, "Quadrillion Btu of energy used a year", 0, 110, [0, 25, 50, 75, 100], (1973, 1986, 2000, 2012, 2025), {2000: (f"{D[2000]:.1f}", 0, 46, "middle"), 2025: (f"{D[2025]:.1f}", 14, 10, "start")})
    if k == "newpower": q = O[k]["gw_2026"]; m = {"Solar": q["solar"], "Batteries": q["storage"], "Wind": q["wind"], "Gas": q["natural_gas"]}; m["Other"] = O[k]["total"] - sum(m.values()); return bars(m, {"Solar", "Batteries", "Wind"}, "Gigawatts switched on, January to October 2026")
    if k == "netoil": D = I(O[k]["net"]); return one(D, "Million barrels a day bought, less barrels sold", -5, 15, [-5, 0, 5, 10, 15], (1991, 2005, 2015, 2026), {2005: (f"{D[2005]:.1f}", 0, -22, "middle"), 2026: (f"−{abs(D[2026]):.1f}", 14, 10, "start")}, lambda v: str(v).replace("-", "−"))
    if k == "eugas": a, b = I(O[k]["US"]), I(O[k]["RU"]); return pair(range(2021, 2026), a, b, "From America", "From Russia", [0, 250, 500, 750, 1000], (f"{a[2025]:.0f}", f"{b[2025]:.0f}"), "Terawatt-hours of gas a year into the EU", (2021, 2022, 2023, 2024, 2025), ((80, 470), (150, 90)))
    if k == "fossil": D = I(O[k]); return one(D, "% of all energy used", 0, 100, [0, 25, 50, 75, 100], (1973, 1986, 2000, 2012, 2025), {2000: (f"{D[2000]:.0f}%", 0, -22, "middle"), 2025: (f"{D[2025]:.0f}%", 12, 10, "start")}, lambda v: f"{v}%")
    if k == "worldcoal": a, b = I(O[k]["world"]), I(O[k]["us"]); a, b = {y: v / a[1980] * 100 for y, v in a.items()}, {y: v / b[1980] * 100 for y, v in b.items()}; return pair(sorted(a), a, b, "The world", "America", [0, 50, 100, 150, 200, 250], (f"{a[2024]:.0f}", f"{b[2024]:.0f}"), "Coal burned by weight, 1980 = 100", (1980, 1991, 2002, 2013, 2024), ((330, 180), (560, 410)))
    if k == "rigs": a, b = I(O[k]["oil"]), I(O[k]["rigs"]); a, b = {y: v / a[2014] * 100 for y, v in a.items()}, {y: v / b[2014] * 100 for y, v in b.items()}; return pair(sorted(a), a, b, "Oil pumped", "Oil rigs", [0, 50, 100, 150, 200], (f"{a[2025]:.0f}", f"{b[2025]:.0f}"), "2014 = 100", (2009, 2014, 2020, 2025), ((590, 148), (640, 392)))
    if k == "refineries":
        c, n = [I(next(v for q, v in O[k].items() if t in q and not q.startswith("U.S. Virgin"))) for t in ("Capacity", "Number of Operable")]; a, b = {y: v / c[1982] * 100 for y, v in c.items()}, {y: v / n[1982] * 100 for y, v in n.items()}; return pair(sorted(a), a, b, "Oil they can refine", "Refineries", [0, 25, 50, 75, 100, 125], (f"{a[2026]:.0f}", f"{b[2026]:.0f}"), "1982 = 100", (1982, 1993, 2004, 2015, 2026), ((400, 105), (400, 390)))
    if k == "windy":
        w = O[k]; D = w["rise_all_pct"]; top = set(w["share_pct"]); f = {s: R4[sum(v >= c for c in (20, 30, 40))] for s, v in D.items()}; m = J.usmap(f, {s: f"{v:.0f}%" for s, v in D.items()}, 17, 16); edge = "".join(f'<path d="{J.SHAPE[s]}" fill="none" stroke="{C["ink"]}" stroke-width="4" stroke-linejoin="round"/>' for s in top); i = m.index('<g font-family="P"')
        return svg(m[:i] + edge + m[i:]), legend("% rise", list(zip(R4, ("under 20", "20 to 29", "30 to 39", "40 and up")))) + f'<span style="display:inline-flex;align-items:center;margin-left:20px"><i style="width:26px;height:26px;border:4px solid {C["ink"]};margin-right:9px"></i>most wind and sun</span>'
    if k == "texas": n = {"TX": "Texas", "CA": "California", "IA": "Iowa", "OK": "Oklahoma", "IL": "Illinois", "KS": "Kansas", "FL": "Florida"}; return bars({n[s]: v for s, v in O[k]["with_roofs"].items()}, {"Texas"}, "Billion kWh from wind and sun in 2025, rooftops included", "{:.0f}")
    if k == "evs":
        g = ""
        for i in range(100):
            x, y, c = 50 + (i % 10) * 86, 8 + (i // 10) * 50, C["card"] if i < 2 else NONE; g += f'<g transform="translate({x},{y}) scale(1.35)" fill="{c}"><path d="M2,20 h32 a3,3 0 0 1 3,3 v7 h-38 v-7 a3,3 0 0 1 3,-3z M7,20 l5,-10 h13 l6,10z"/><circle cx="8" cy="31" r="5"/><circle cx="28" cy="31" r="5"/></g>'
        return svg(g, 936, 268, "0 0 936 575"), legend("Of every 100 cars and light trucks in 2025", [(C["card"], "electric"), (NONE, "all others")])
    if k == "coalplant": q = O[k]; return bars({"Nuclear": q["eia_epa_cf:nuclear:all"], "Main gas plants": q["eia_epa_cf:natural_gas:combined_cycle"], "Coal": q["eia_epa_cf:coal:all"], "Dams": q["eia_epa_cf:hydroelectric:all"], "Wind": q["eia_epa_cf:wind:all"], "Solar": q["eia_epa_cf:solar:photovoltaic"]}, {"Coal"}, "% of the power they could make in 2025", "{:.0f}%")
    if k == "reactors":
        D = I(O[k]["running_by_year"]); x = lambda y: 75 + (y - 1969) / 56 * 800; g = f'<path d="M50,522H900" stroke="{C["rule"]}" stroke-width="2"/>'
        for y, n in D.items(): g += "".join(f'<circle cx="{x(y):.0f}" cy="{505 - i * 27:.0f}" r="11" fill="{C["card"] if y > 2000 else GREY}"/>' for i in range(int(n)))
        return W(g + "".join(tick(x(y), y) for y in (1969, 1980, 1990, 2000, 2010, 2025)), "One dot is one reactor, at the year it started up")
    if k == "gasprice": a, b = I(O[k]["europe"]), I(O[k]["us"]); return pair(range(2000, 2026), a, b, "Europe", "America", [0, 10, 20, 30, 40], (f"${a[2025]:.0f}", f"${b[2025]:.2f}"), "Dollars per million Btu of natural gas", (2000, 2008, 2016, 2025), ((420, 330), (560, 514)), lambda v: f"${v}")
    if k == "venezuela":
        q = O[k]; n = len(q["months"]); x = lambda i: 60 + i / (n - 1) * 780; y = lambda v: 520 - v / 800 * 490; g = axes([0, 200, 400, 600, 800], y)
        for D, c, wd in ((q["saudi"], GREY, 6), (q["venezuela"], C["card"], 8)):
            run = []
            for i, v in enumerate(D + [None]):
                if v is None: g += (line(run, c, wd) if len(run) > 1 else ""); run = []
                else: run.append((x(i), y(v)))
        for D, c, t, yy in ((q["venezuela"], C["card"], "Venezuela", 175), (q["saudi"], C["cap"], "Saudi Arabia", 230)): g += f'<circle cx="{x(n - 1):.0f}" cy="{y(D[-1]):.0f}" r="9" fill="{c}"/><text x="{x(n - 1) + 18:.0f}" y="{y(D[-1]) + 10:.0f}" font-size="30" font-weight="500" fill="{c}">{D[-1]:.0f}</text>'
        g += f'<text x="{x(14.4):.0f}" y="{y(610):.0f}" text-anchor="middle" font-size="30" font-weight="500" fill="{C["card"]}">Venezuela</text><text x="{x(4.5):.0f}" y="{y(365):.0f}" text-anchor="middle" font-size="30" font-weight="500" fill="{C["cap"]}">Saudi Arabia</text>' + "".join(tick(x(i), t) for i, t in ((0, "Jan 2025"), (6, "Jul"), (12, "Jan 2026"), (18, "Jul"))); return W(g, "Thousand barrels of oil a day into the US")
    if k == "uranium": D = {y: v for y, v in I(O[k]["mined_million_lb"]).items() if y >= 1949}; return one(D, "Million pounds of uranium mined a year", 0, 50, [0, 10, 20, 30, 40, 50], (1949, 1960, 1980, 2000, 2025), {1980: (f"{D[1980]:.0f}", 0, -20, "middle"), 2025: (f"{D[2025]:.0f}", 14, 8, "start")})
    if k == "california": D = I(O[k]["days"]); return cols(D, {2001}, "Days with a grid emergency, to 8 October 2026", 75, [0, 20, 40, 60], (1998, 2005, 2012, 2019, 2026), {2000: str(D[2000]), 2001: str(D[2001]), 2020: str(D[2020]), 2022: str(D[2022]), 2023: str(D[2023]), 2026: "0"})[0]
    if k == "britain": D = I(O[k]["coal"]); return one(D, "% of Britain's electricity from coal", 0, 50, [0, 10, 20, 30, 40, 50], (1998, 2005, 2012, 2019, 2025), {2012: (f"{D[2012]:.0f}%", 0, -20, "middle"), 2025: ("0", 14, 4, "start")}, lambda v: f"{v}%")
    if k == "germany": a, b = I(O[k]["germany"]), I(O[k]["us"]); return pair(range(2015, 2026), a, b, "Germany", "America", [0, 10, 20, 30, 40, 50], (f"{a[2025]:.0f}%", f"{b[2025]:.0f}%"), "% of electricity from coal", (2015, 2020, 2025), ((310, 112), (250, 350)), lambda v: f"{v}%")
    if k == "offshore": return bars({"Britain": O[k]["uk_gw"], "America": O[k]["us_gw"]}, {"Britain"}, "Gigawatts of wind power at sea, 2026")
    if k == "flare": D = {s[-2:]: v for s, v in O[k]["bcf_2024"].items() if s != "US" and v >= 1}; return svg(J.usmap(J.classes(D, (5, 25, 100)), {s: f"{v:.0f}" for s, v in D.items()}, 21)), legend("Billion cubic feet, 2024", list(zip(R4 + [NONE], ("under 5", "5 to 24", "25 to 99", "100 and up", "under 1"))))
    if k == "chips": D = I(O[k]["jan_aug"]); return cols(D, {2026}, "Billion dollars, January to August of each year", 90, [0, 20, 40, 60, 80], (2014, 2018, 2022, 2026), {y: f"{D[y]:.0f}" for y in (2019, 2024, 2025, 2026)})[0]
    if k == "texasoil": a, b = I(O[k]["texas"]), I(O[k]["venezuela"]); return pair(range(2010, 2026), a, b, "Texas", "Venezuela", [0, 1, 2, 3, 4, 5, 6], (f"{a[2025]:.1f}", f"{b[2025]:.1f}"), "Million barrels of oil a day", (2010, 2015, 2020, 2025), ((390, 125), (64, 294)))
J.view = view
class Quick:
    """January's script starts a new Chrome for each still and waits on it; this hands each page to one Chrome (shoot.mjs) instead."""
    TimeoutExpired = subprocess.TimeoutExpired; lock, node = threading.Lock(), None
    @classmethod
    def run(cls, cmd, **_):
        png = next(a.split("=", 1)[1] for a in cmd if a.startswith("--screenshot=")); page = cmd[-1].replace("file:///", "")
        with cls.lock:
            if cls.node is None: cls.node = subprocess.Popen(["node", os.path.join(H, "shoot.mjs"), cmd[0], os.path.join(os.path.abspath(A[5]), "one_chrome")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8")
            cls.node.stdin.write(f"{page}\t{png}\n"); cls.node.stdin.flush()
            if not cls.node.stdout.readline().startswith("done"): raise SystemExit("stopped: the Chrome that draws has ended")
J.subprocess = Quick
if __name__ == "__main__":
    out, tmp = os.path.abspath(A[4]), os.path.abspath(A[5]); os.makedirs(out, exist_ok=True); os.makedirs(tmp, exist_ok=True)
    with ThreadPoolExecutor(4) as ex: print(*ex.map(J.draw, A[6:] or list(CT)))
    if Quick.node: Quick.node.stdin.close(); Quick.node.wait(20)
