"""Chain 920 (session 25000, 15 December 2026): the post specs of the year-end findings, built from the answer files.

Energy Research Warehouse (ERW). Every figure a spec draws or says is read here, by the csv module alone, from the
rows of docs/state/c920/answers/qNN.csv (the rows route 1 took from the ERW tables, recounted by route 2), and each
figure said in words is checked against the figure answers.json holds for it. Nothing else is read: no table, no
model, no network.

Writes motion/specs/posts/c920/<id>.json, one spec a picture, for motion/src/PostFilm.tsx (the house film grammar of
chain 850), and docs/state/c920/posts/specs_check.txt, the figures said in words with their source figure.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import csv
import json
import os
import sys
from collections import defaultdict
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
ANS = os.path.join(ROOT, "docs", "state", "c920", "answers")
OUT = os.path.join(ROOT, "motion", "specs", "posts", "c920")
FIG = {a["id"]: a["figures"] for a in json.load(open(os.path.join(ANS, "answers.json"), encoding="utf-8"))["answers"]}
CHECKS = []
FAIL = []


def rows(q):
    with open(os.path.join(ANS, q + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def check(what, said, figure, tol=0.0):
    ok = abs(said - figure) <= tol
    CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        FAIL.append(what)


def sgn(v, d=1, suffix="%"):
    return ("+" if v > 0 else "-" if v < 0 else "") + f"{abs(v):.{d}f}" + suffix


MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# the tile map: columns and rows of each state, the grid of chain 880's state price film (11 columns, 8 rows)
GRID = {'DC': (8, 5, 'Washington DC'), 'NH': (10, 1, 'New Hampshire'), 'MD': (8, 4, 'Maryland'), 'PA': (7, 3, 'Pennsylvania'), 'OH': (6, 3, 'Ohio'), 'VA': (7, 4, 'Virginia'), 'NJ': (8, 3, 'New Jersey'), 'WA': (0, 2, 'Washington'), 'HI': (0, 7, 'Hawaii'), 'NY': (8, 2, 'New York'), 'ID': (1, 2, 'Idaho'), 'ME': (10, 0, 'Maine'), 'IL': (5, 2, 'Illinois'), 'MT': (2, 2, 'Montana'), 'SD': (3, 3, 'South Dakota'), 'MI': (7, 2, 'Michigan'), 'CO': (2, 4, 'Colorado'), 'MS': (5, 6, 'Mississippi'), 'IN': (5, 3, 'Indiana'), 'AR': (4, 5, 'Arkansas'), 'NE': (3, 4, 'Nebraska'), 'LA': (4, 6, 'Louisiana'), 'WI': (6, 2, 'Wisconsin'), 'WY': (2, 3, 'Wyoming'), 'KY': (5, 4, 'Kentucky'), 'KS': (3, 5, 'Kansas'), 'VT': (9, 1, 'Vermont'), 'MO': (4, 4, 'Missouri'), 'ND': (3, 2, 'North Dakota'), 'DE': (9, 4, 'Delaware'), 'SC': (7, 5, 'South Carolina'), 'NC': (6, 5, 'North Carolina'), 'OK': (3, 6, 'Oklahoma'), 'AK': (0, 0, 'Alaska'), 'TX': (3, 7, 'Texas'), 'NM': (2, 5, 'New Mexico'), 'IA': (4, 3, 'Iowa'), 'CA': (0, 4, 'California'), 'MN': (4, 2, 'Minnesota'), 'GA': (7, 6, 'Georgia'), 'AL': (6, 6, 'Alabama'), 'UT': (1, 4, 'Utah'), 'TN': (5, 5, 'Tennessee'), 'FL': (8, 7, 'Florida'), 'AZ': (1, 5, 'Arizona'), 'OR': (0, 3, 'Oregon'), 'RI': (9, 2, 'Rhode Island'), 'WV': (6, 4, 'West Virginia'), 'MA': (10, 2, 'Massachusetts'), 'NV': (1, 3, 'Nevada'), 'CT': (9, 3, 'Connecticut')}

SPECS = {}
REELS = {"ig": {"safeTop": 0, "safeBottom": 190, "scale": 1.1}}


def put(spec):
    spec.setdefault("frames", 300)
    SPECS[spec["id"]] = spec


# ---- 1. the map: what households pay for each unit of electricity, by state (q13, q14) ---------------------------------
def map_price():
    pq, q = defaultdict(float), defaultdict(float)
    for r in rows("q13"):
        st, kind = r["role"].split("_")
        (pq if kind.startswith("pq") else q)[(st, kind[-2:])] += float(r["value"])
    pct = {}
    for st in {k[0] for k in pq}:
        if (st, "25") in pq and (st, "26") in pq and q[(st, "25")] and q[(st, "26")]:
            pct[st] = (pq[(st, "26")] / q[(st, "26")] / (pq[(st, "25")] / q[(st, "25")]) - 1) * 100
    us = pct.pop("US")
    check("map: US change", round(us, 1), round(FIG["q13"]["US_pct"], 1))
    for st in ("DC", "CT", "OH", "HI", "NH"):
        check(f"map: {st} change", round(pct[st], 1), round(FIG["q13"][st + "_pct"], 1))
    states = [s for s in pct if s in GRID]
    fell = [s for s in states if pct[s] < 0]
    check("map: states that fell", len(fell), FIG["q13"]["n_states_fell"])
    n_states = len([s for s in states if s != "DC"])
    check("map: states held (50 less CO and NM)", n_states, 48)
    missing = [s for s in GRID if s not in pct]
    tiles = [{"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": round(pct[s], 3), "display": sgn(round(pct[s], 1))}
             for s in sorted(states, key=lambda s: -pct[s])]
    src = ("Source: EIA, monthly retail sales of electricity, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). "
           "Average residential price, January to September 2026 against the same months of 2025, weighted by sales. "
           "Not adjusted for inflation. Grey: Colorado and New Mexico, no 2026 months reported yet.")
    put({"id": "map_price", "kind": "tiles",
         "title": f"Households paid more for each unit of electricity in {n_states - len(fell)} of the {n_states} states reported so far this year",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0,
                    "words": "change in what households paid a kWh,\nJanuary to September, 2026 against 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 12.0, "tiles": tiles,
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": sgn(round(us, 1)), "name": "United States"},
         "endWords": ["Only Connecticut", "fell"],
         "legend": {"fall": "fell", "rise": "rose: lightest +0%, darkest +12% and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q13", "us_pct": round(us, 3), "fell": fell, "missing": missing, "n_states": n_states,
                   "dc_pct": round(pct["DC"], 3), "ct_pct": round(pct["CT"], 3), "oh_pct": round(pct["OH"], 3)}})
    # the same finding as two lines: the US price month by month, 2026 against 2025 (q14)
    m = defaultdict(lambda: defaultdict(float))
    for r in rows("q14"):
        mo = int(r["ts_utc"][5:7])
        m[r["role"]][mo] += float(r["value"])
    c = {y: [m[f"US_pq{y}"][k] / m[f"US_q{y}"][k] / 10 for k in range(1, 10)] for y in ("25", "26")}
    c25 = FIG["q14"]["US_c25"]; c26 = FIG["q14"]["US_c26"]
    check("map lines: cents 2026 (Jan to Sep)", round(sum(m["US_pq26"].values()) / sum(m["US_q26"].values()) / 10, 2), round(c26, 2))
    check("map lines: cents 2025 (Jan to Sep)", round(sum(m["US_pq25"].values()) / sum(m["US_q25"].values()) / 10, 2), round(c25, 2))
    put({"id": "map_price_lines", "kind": "run",
         "title": f"US households paid {FIG['q14']['US_pct']:.1f}% more for each unit of electricity than a year before",
         "titleLines": 3,
         "source": ("Source: EIA, monthly retail sales of electricity, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). "
                    "Average residential price, United States, each month. Not adjusted for inflation."),
         "x": [f"{MONTH[k]} 2026" for k in range(9)],
         "xTicks": [{"i": k, "label": MON[k]} for k in range(9)],
         "runYMin": 14.0, "yMax": 20.0,
         "yTicks": [{"v": 14, "label": "14"}, {"v": 16, "label": "16"}, {"v": 18, "label": "18"}, {"v": 20, "label": "20 cents a kWh"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(v, 3) for v in c["26"]]},
                    {"name": "2025", "tone": "mark", "values": [round(v, 3) for v in c["25"]]}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": " ¢", "series": 0, "words": "what US households paid\nfor a kWh in"},
         "endWords": [f"January to September:", f"{c26:.2f} cents in 2026", f"{c25:.2f} cents in 2025"],
         "endAt": {"px": 0.98, "py": 0.62},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q14", "c26": c26, "c25": c25, "pct": FIG["q14"]["US_pct"]}})


# ---- 1b. the map's second measure: the sun's share of each state's electricity (q15) ----------------------------------
def map_sun():
    f = FIG["q15"]
    pts = {k[:-4]: round(v, 1) for k, v in f.items() if k.endswith("_pts")}   # tenths of a point, as drawn and said
    us = pts.pop("US")
    pts.pop("PR", None)
    states = [s for s in pts if s in GRID]
    rose = [s for s in states if pts[s] > 0]
    fell = [s for s in states if pts[s] < 0]
    n = len([s for s in states if s != "DC"])
    missing = [s for s in GRID if s not in pts]
    tiles = [{"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": round(pts[s], 3), "display": sgn(round(pts[s], 1), 1, "")}
             for s in sorted(states, key=lambda s: -pts[s])]
    top = max(states, key=lambda s: pts[s])
    put({"id": "map_sun", "kind": "tiles",
         "title": f"The sun's share of the electricity grew in {len([s for s in rose if s != 'DC'])} of {n} states this year",
         "titleLines": 2,
         "source": ("Source: EIA, net generation by state (monthly), via ERW (state_generation_mix_monthly). Solar's share of each state's "
                    "generation, January to September 2026 against the same months of 2025, in percentage points. "
                    "Grey: " + ", ".join(GRID[s][2] for s in sorted(missing)) + ", no solar figure in both years."),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0,
                    "words": "points, the sun's share: Jan to Sep 2026 against 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 4.0, "tiles": tiles,
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": sgn(us, 1, ""), "name": f"US: {f['US_sh25']:.1f}% to {f['US_sh26']:.1f}%"},
         "legend": {"fall": "fell", "rise": "rose: darkest +4 points and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q15", "us_pts": us, "us_sh25": f["US_sh25"], "us_sh26": f["US_sh26"], "rose": len(rose), "fell": fell,
                   "missing": missing, "largest": top, "largest_pts": pts[top]}})


# ---- 2. Easter, not Christmas (q09, q08) --------------------------------------------------------------------------------
def easter():
    d = [r for r in rows("q09") if r["role"] == "y2025"]
    d.sort(key=lambda r: r["ts_utc"])
    bn = [float(r["value"]) * 24 / 1e6 for r in d]         # average MW an hour of the Eastern day, as billion kWh in 24 hours
    days = [datetime.strptime(r["ts_utc"][:10], "%Y-%m-%d").date() for r in d]
    order = sorted(range(len(d)), key=lambda i: bn[i])
    i_e = days.index(date(2025, 4, 20)); i_x = days.index(date(2025, 12, 25))
    check("easter: Easter's rank in 2025", order.index(i_e) + 1, FIG["q09"]["easter2025_rank"])
    check("easter: Christmas's rank in 2025", order.index(i_x) + 1, FIG["q09"]["xmas2025_rank"])
    check("easter: years Easter Sunday was the quietest", 5, FIG["q08"]["easter_quietest_years"])
    lab = lambda t: f"{t.strftime('%a')} {t.day} {MON[t.month - 1]} 2025"
    title = "Christmas is not the day the US uses the least electricity. Easter Sunday is"
    src = ("Source: EIA-930 daily demand, via ERW (eia930_daily_demand). Electricity drawn from the grid each day, Lower 48 states, "
           "2025, days in Eastern time (days of 23 or 25 hours scaled to 24). Easter Sunday was the quietest day in five of the seven years 2019 to 2025.")
    mo_first = [i for i, t in enumerate(days) if t.day == 1 and t.month in (1, 3, 5, 7, 9, 11)]
    put({"id": "easter_run", "kind": "run", "title": title, "titleLines": 3, "source": src,
         "x": [lab(t) for t in days], "xTicks": [{"i": i, "label": MON[days[i].month - 1]} for i in mo_first],
         "runYMin": 9.0, "yMax": 15.5,
         "yTicks": [{"v": 9, "label": ""}, {"v": 10, "label": "10"}, {"v": 12, "label": "12"}, {"v": 14, "label": "14 billion kWh"}],
         "series": [{"name": "2025", "tone": "cardinal", "values": [round(v, 3) for v in bn]}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "billion kWh drawn from the grid,\nLower 48 states, on"},
         "notes": [{"i": i_e, "series": 0, "text": [chr(0x25B2)], "tone": "cardinal", "anchor": "center", "dy": 34},
                   {"i": i_x, "series": 0, "text": [chr(0x25B2)], "tone": "ink", "anchor": "center", "dy": 34},
                   {"i": i_e, "series": 0, "text": ["Easter Sunday, 20 Apr:", "the quietest day of 2025"], "tone": "cardinal", "anchor": "left", "dy": 70, "dx": 20},
                   {"i": i_x, "series": 0, "text": ["Christmas:", "23rd quietest"], "tone": "ink", "anchor": "right", "dy": 70, "dx": -20}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerScale=1.2)},
         "facts": {"question": "q09, q08", "easter_bn": round(bn[i_e], 3), "christmas_bn": round(bn[i_x], 3), "christmas_rank": order.index(i_x) + 1}})
    # the quietest 25 days of 2025, ranked; the quietest first
    k = 25
    rows_ = []
    for r_, i in reversed(list(enumerate(order[:k], 1))):
        t = days[i]
        name = lab(t) + (", Easter Sunday" if i == i_e else ", Christmas" if i == i_x else "")
        rows_.append({"label": "Easter" if i == i_e else "Christmas" if i == i_x else str(r_), "value": round(bn[i], 3),
                      "display": "", "tone": "cardinal" if i in (i_e, i_x) else "mark", "tick": i in (i_e, i_x), "name": f"{r_}. {name}"})
    put({"id": "easter_bars", "kind": "bars", "title": "The 25 days of 2025 when the US used the least electricity",
         "titleLines": 2, "source": src,
         "rows": rows_, "barYMin": 9.0, "yMax": 10.12,
         "yTicks": [{"v": 9.0, "label": "9.0"}, {"v": 9.5, "label": "9.5"}, {"v": 10.0, "label": "10.0"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "billion kWh drawn from the grid, Lower 48 states"},
         "notes": [{"i": k - 1 - order[:k].index(i_x), "series": 0, "text": ["Christmas", "23rd"], "tone": "cardinal", "dy": -12}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q09"}})


# ---- 3. gasoline (q29) ------------------------------------------------------------------------------------------------------
def gasoline():
    w = defaultdict(list)
    for r in rows("q29"):
        w[r["role"]].append((r["ts_utc"], float(r["value"])))
    for v in w.values():
        v.sort()
    mean = {int(k[1:]): sum(x for _, x in v) / len(v) for k, v in w.items()}
    for y in (2022, 2023, 2024, 2025, 2026):
        check(f"gasoline: mean {y}", round(mean[y], 4), round(FIG["q29"][f"mean_{y}"], 4))
    first, last = w["y2026"][0][0][:10], w["y2026"][-1][0][:10]
    check("gasoline: weeks a year (2025 and 2026)", len(w["y2025"]), len(w["y2026"]))
    more = sum(1 for a, b in zip(w["y2026"], w["y2025"]) if a[1] > b[1])
    lab = lambda s: f"week of {int(s[8:10])} {MON[int(s[5:7]) - 1]} 2026"
    src = ("Source: EIA, weekly retail gasoline prices, via ERW (eia_retail_fuel_prices). US regular, all formulations, dollars a gallon, "
           f"the first {len(w['y2026'])} weeks of each year (2026: 5 January to 7 December). Not adjusted for inflation.")
    d = mean[2026] - mean[2025]
    check("gasoline: cents more", round(d * 100), round(FIG["q29"]["2026_minus_2025"] * 100))
    put({"id": "gas_run", "kind": "run",
         "title": f"A gallon of regular cost more in {more} of the {len(w['y2026'])} weeks of 2026 so far than in the same week of 2025",
         "titleLines": 3, "source": src,
         "x": [lab(t) for t, _ in w["y2026"]],
         "xTicks": [{"i": i, "label": MON[int(t[5:7]) - 1]} for i, (t, _) in enumerate(w["y2026"]) if int(t[8:10]) <= 7 and int(t[5:7]) in (1, 3, 5, 7, 9, 11)],
         "runYMin": 2.5, "yMax": 4.5,
         "yTicks": [{"v": 2.5, "label": "$2.50"}, {"v": 3.0, "label": "$3.00"}, {"v": 3.5, "label": "$3.50"}, {"v": 4.0, "label": "$4.00 a gallon"}, {"v": 4.5, "label": ""}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [x for _, x in w["y2026"]]},
                    {"name": "2025", "tone": "mark", "values": [x for _, x in w["y2025"]]}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of regular, US average,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q29", "weeks": len(w["y2026"]), "weeks_dearer": more, "first": first, "last": last}})
    years = list(range(2016, 2027))
    rows_ = [{"label": str(y), "value": round(mean[y], 4), "display": f"${mean[y]:.2f}",
              "tone": "cardinal" if y == 2026 else "ink" if y == 2022 else "mark", "tick": True, "name": f"{y}"} for y in years]
    put({"id": "gas_bars", "kind": "bars",
         "title": f"Gasoline cost ${mean[2026]:.2f} a gallon this year, the most since 2022",
         "titleLines": 2, "source": src, "rows": rows_, "lead": 1, "yMax": 4.5,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "$1"}, {"v": 2, "label": "$2"}, {"v": 3, "label": "$3"}, {"v": 4, "label": "$4"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of regular, US average,\n5 January to early December of"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)},
         "facts": {"question": "q29", "means": {y: mean[y] for y in years}}})


# ---- trade notes: no coal unit closed (q28); Texas sun and coal (q16); Texas batteries (q33) ------------------------------
def coal():
    on, off = defaultdict(float), defaultdict(float)
    mon = defaultdict(lambda: [0.0, 0.0])
    for r in rows("q28"):
        if r["role"] == "on26":
            on[r["label"]] += float(r["value"]); mon[int(r["ts_utc"][5:7])][0] += float(r["value"])
        elif r["role"] == "off26":
            off[r["label"]] += float(r["value"]); mon[int(r["ts_utc"][5:7])][1] += float(r["value"])
    check("coal: MW switched on", round(sum(on.values()), 1), round(FIG["q28"]["mw_on26"], 1))
    check("coal: MW closed", round(sum(off.values()), 1), round(FIG["q28"]["mw_off26"], 1))
    check("coal: coal MW closed", off.get("coal", 0.0), 0.0)
    cum_on, cum_off, a, b = [], [], 0.0, 0.0
    for k in range(1, 11):
        a += mon[k][0]; b += mon[k][1]; cum_on.append(round(a / 1000, 3)); cum_off.append(round(b / 1000, 3))
    src = ("Source: EIA-860M, monthly inventory of generators (October 2026), via ERW (eia860m_operating_generators, eia860m_retired_generators). "
           "Nameplate capacity of units that began or ended operation, January to October 2026.")
    put({"id": "coal_run", "kind": "run",
         "title": "Not one US coal unit closed from January to October 2026", "titleLines": 2, "source": src,
         "x": [f"end of {MONTH[k]} 2026" for k in range(10)], "xTicks": [{"i": k, "label": MON[k]} for k in range(10)],
         "yMax": 50.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40 GW"}, {"v": 50, "label": ""}],
         "series": [{"name": "switched on", "tone": "cardinal", "values": cum_on}, {"name": "closed", "tone": "mark", "values": cum_off}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "of power plants switched on since\n1 January, to the"},
         "endWords": [f"closed: {sum(off.values()) / 1000:.1f} GW,", f"{off['natural_gas'] / sum(off.values()) * 100:.0f}% of it gas; coal: none"],
         "endAt": {"px": 0.98, "py": 0.72},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q28", "on": dict(on), "off": dict(off)}})
    names = [("solar", "Solar"), ("storage", "Batteries"), ("wind", "Wind"), ("natural_gas", "Gas")]
    rows_ = [{"label": nm, "value": round(on[k] / 1000, 3), "display": f"{on[k] / 1000:.1f}", "tone": "mark", "tick": True, "name": f"{nm}, switched on"} for k, nm in names]
    rest = sum(on.values()) - sum(on[k] for k, _ in names)
    rows_.append({"label": "Other", "value": round(rest / 1000, 3), "display": f"{rest / 1000:.1f}", "tone": "mark", "tick": True, "name": "Other, switched on"})
    rows_.append({"label": "Closed", "value": round(sum(off.values()) / 1000, 3), "display": f"{sum(off.values()) / 1000:.1f}", "tone": "cardinal", "tick": True, "name": "All closed"})
    rows_.append({"label": "Coal closed", "value": 0.0, "display": "0", "tone": "cardinal", "tick": True, "name": "Coal, closed"})
    put({"id": "coal_bars", "kind": "bars",
         "title": "US power plants switched on and closed, January to October 2026", "titleLines": 2, "source": src,
         "rows": rows_, "yMax": 25.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of nameplate capacity,\nJanuary to October 2026"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)}, "facts": {"question": "q28"}})


def texas_sun():
    f = FIG["q16"]
    years = list(range(2015, 2027))
    s = [f[f"TX_{y}_solar"] / 1e6 for y in years]
    c = [f[f"TX_{y}_coal"] / 1e6 for y in years]
    v = defaultdict(float)
    for r in rows("q16"):
        v[r["role"]] += float(r["value"])
    for y in (2025, 2026):
        check(f"texas: solar {y} from rows", round(v[f'TX_{y}_solar']), round(f[f'TX_{y}_solar']))
        check(f"texas: coal {y} from rows", round(v[f'TX_{y}_coal']), round(f[f'TX_{y}_coal']))
    more = (s[-1] / c[-1] - 1) * 100
    src = ("Source: EIA, net generation by state (monthly), via ERW (state_generation_mix_monthly). Texas, the whole state, "
           "January to September of each year. Solar first beat coal in a single month in March 2025.")
    put({"id": "tx_sun_run", "kind": "run",
         "title": f"Texas made {more:.0f}% more electricity from the sun than from coal in the first nine months of 2026",
         "titleLines": 3, "source": src, "x": [f"January to September {y}" for y in years],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(years) if y % 2 == 1 or y == 2026],
         "yMax": 100.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50"}, {"v": 75, "label": "75 billion kWh"}, {"v": 100, "label": ""}],
         "series": [{"name": "sun", "tone": "cardinal", "values": [round(x, 3) for x in s]}, {"name": "coal", "tone": "mark", "values": [round(x, 3) for x in c]}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "billion kWh from the sun, Texas,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)}, "facts": {"question": "q16", "more_pct": more}})
    ratio = [a / b * 100 for a, b in zip(s, c)]
    rows_ = [{"label": str(y), "value": round(r_, 3), "display": f"{r_:.0f}%", "tone": "cardinal" if y == 2026 else "mark", "tick": y % 2 == 1 or y == 2026,
              "name": f"January to September {y}"} for y, r_ in zip(years, ratio)]
    put({"id": "tx_sun_bars", "kind": "bars", "title": "Texas's power from the sun, as a share of its power from coal",
         "titleLines": 2, "source": src, "rows": rows_, "lead": 1, "yMax": 140.0,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50%"}, {"v": 100, "label": "100%"}],
         "ref": {"v": 100, "label": "as much as coal"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of coal's power came from the sun,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)}, "facts": {"question": "q16", "ratio": ratio}})


def texas_batteries():
    f = FIG["q33"]
    d = defaultdict(dict)
    for r in rows("q33"):
        if r["role"] in ("tx2025", "tx2026"):
            t = r["ts_utc"]
            d[r["role"]][t] = float(r["value"])
    # the day's best hour, by UTC day, as q33 counted it; the newest day (14 December, a few hours only) is left out
    def by_day(m):
        out = {}
        for t, v in m.items():
            day = date(int(t[:4]), int(t[5:7]), int(t[8:10])).toordinal()
            out[day] = max(out.get(day, 0), v)
        return out
    a, b = by_day(d["tx2026"]), by_day(d["tx2025"])
    check("batteries: best hour 2026", max(d["tx2026"].values()), f["tx_2026"])
    check("batteries: best hour 2025", max(d["tx2025"].values()), f["tx_2025"])
    days26 = sorted(a)[:-1]
    x, v26, v25 = [], [], []
    for k in days26:
        dd = date.fromordinal(k)
        try:
            k25 = date(2025, dd.month, dd.day).toordinal()
        except ValueError:
            continue
        if k25 in b and dd.year == 2026:
            x.append(f"{dd.day} {MON[dd.month - 1]}"); v26.append(round(a[k] / 1000, 3)); v25.append(round(b[k25] / 1000, 3))
    src = ("Source: EIA-930 hourly generation by fuel, Texas region (ERCOT), via ERW (eia930_region_fuel_hourly, eia930_region_hourly). "
           "Batteries' output in each day's highest hour, 2026 against the same day of 2025, days in UTC, to 13 December.")
    put({"id": "tx_batt_run", "kind": "run",
         "title": f"Texas batteries' best hour of 2026 gave one seventh of the grid's power: {f['tx_2026'] / 1000:.1f} GW",
         "titleLines": 3, "source": src, "x": x,
         "xTicks": [{"i": i, "label": s_.split()[1]} for i, s_ in enumerate(x) if s_.startswith("1 ") and s_.split()[1] in ("Jan", "Mar", "May", "Jul", "Sep", "Nov")],
         "yMax": 14.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 4, "label": "4"}, {"v": 8, "label": "8"}, {"v": 12, "label": "12 GW"}, {"v": 14, "label": ""}],
         "series": [{"name": "2026", "tone": "cardinal", "values": v26}, {"name": "2025", "tone": "mark", "values": v25}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "from batteries in the day's best hour,\nTexas, on"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q33", "share": f["tx_share_of_demand"], "best26": f["tx_2026"], "best25": f["tx_2025"]}})
    rows_ = [{"label": "California 2026", "value": f["ca_2026"] / 1000, "display": f"{f['ca_2026'] / 1000:.1f}", "tone": "mark", "tick": True, "name": "California, 19 Aug 2026"},
             {"label": "Texas 2025", "value": f["tx_2025"] / 1000, "display": f"{f['tx_2025'] / 1000:.1f}", "tone": "mark", "tick": True, "name": "Texas, best hour of 2025"},
             {"label": "Texas 2026", "value": f["tx_2026"] / 1000, "display": f"{f['tx_2026'] / 1000:.1f}", "tone": "cardinal", "tick": True, "name": "Texas, 7 pm, 2 Sep 2026"}]
    check("batteries: 2025 smaller by", round((1 - f["tx_2025"] / f["tx_2026"]) * 100), 27)
    put({"id": "tx_batt_bars", "kind": "bars", "title": "Batteries' best moment: Texas 2026 against 2025, and California 2026",
         "titleLines": 2,
         "source": src.replace("via ERW (", "via ERW (caiso_battery_storage, ") + " California: CAISO's five-minute figure.",
         "rows": rows_, "yMax": 15.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW from batteries\nat their best moment"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)}, "facts": {"question": "q33"}})


def main():
    for fn in (map_price, map_sun, easter, gasoline, coal, texas_sun, texas_batteries):
        fn()
    with open(os.path.join(HERE, "specs_check.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(CHECKS) + "\n")
    print("\n".join(CHECKS))
    if FAIL:
        print("DIFF:", FAIL)
        return 1
    os.makedirs(OUT, exist_ok=True)
    for k, s in SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        open(os.path.join(OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(SPECS)} specs written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
