"""Chain 920 (session 25001, 16 December 2026): the post specs of Part O's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersO.json. Nothing else is read.
Round Y13 kept two:
- O1, T7: the years the household price of electricity fell (q245), mended as the price on the bill, same months;
- O2, T4: Hawaii's oil, 2016 against 2026 (q251), mended on one base (rooftop panels counted).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_o.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_o.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersO.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- O1: the years the household price of electricity fell, 2001 to 2025 (q245) -------------------------------------------
def pricefall():
    f = F["q245"]
    by = defaultdict(dict)
    for r in rows("q245"):
        by[r["role"]][r["label"]] = float(r["value"])
    yrs = list(range(2001, 2026))

    def price(pre, y):
        m, p = by[f"{pre}mwh{y}"], by[f"{pre}p{y}"]
        same(f"pricefall: {pre or 'US '}{y} twelve months", len(m) == 12 and sorted(m) == sorted(p), True) if pre in ("", "MI_") else None
        return sum(m[k] * p[k] for k in m) / sum(m.values()) / 10

    us = {y: price("", y) for y in yrs}
    for y in (2001, 2017, 2018, 2025):
        check(f"pricefall: US {y} as route 1", us[y], f[f"price_{y}"], tol=1e-9)
    fell = [y for y in yrs[1:] if us[y] < us[y - 1]]
    same("pricefall: the falls", fell, f["fell_861m"]); same("pricefall: three falls", fell, [2002, 2016, 2018])
    check("pricefall: 2018 by 0.1%", round((us[2018] / us[2017] - 1) * 100, 1), -0.1)
    check("pricefall: 17.2 cents in 2025", round(us[2025], 1), 17.2)
    m26, p26 = by["mwh2026"], by["p2026"]
    c26 = sum(m26[k] * p26[k] for k in m26) / sum(m26.values()) / 10
    m25 = {k: v for k, v in by["mwh2025"].items() if k[5:7] <= max(x[5:7] for x in m26)}
    c25 = sum(m25[k] * by["p2025"][k] for k in m25) / sum(m25.values()) / 10
    same("pricefall: January to September", (len(m26), len(m25)), (9, 9))
    check("pricefall: 2026 January to September as route 1", c26, f["p26_ytd"], tol=1e-9); check("pricefall: 2025 same months as route 1", c25, f["p25_ytd"], tol=1e-9)
    check("pricefall: 18.2 cents", round(c26, 1), 18.2); check("pricefall: 17.1 cents", round(c25, 1), 17.1)
    sts = sorted({k[:2] for k in by if k.endswith("2001") and k[2:6] == "_mwh"})
    check("pricefall: 50 states held (Alaska lacks a month)", len(sts), 50); same("pricefall: Alaska the one missing", sorted(set(GRID) - set(sts)), ["AK"])
    streak, nfell, sp = {}, {}, {}
    for s in sts:
        ps = {y: price(f"{s}_", y) for y in yrs}
        fl = [y for y in yrs[1:] if ps[y] < ps[y - 1]]
        streak[s] = 2025 - fl[-1] if fl else 24; nfell[s] = len(fl); sp[s] = ps[2025]
        same(f"pricefall: {s} falls as route 1", fl, f[f"{s}_fell"])
    od = sorted(sts, key=lambda s: (-streak[s], s))
    same("pricefall map: longest run, Michigan", (od[0], streak[od[0]]), ("MI", 10))
    f25 = sorted(s for s in sts if streak[s] == 0)
    same("pricefall map: fell in 2025", f25, sorted(f["states_fell_2025"])); same("pricefall map: the four", f25, ["CA", "HI", "NC", "NV"])
    same("pricefall: every state fell at least twice", min(nfell.values()), 2)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), residential sector, via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). "
           "Each year's price: the year's spending over its sales. The price on the bill, not adjusted for inflation.")
    xs = [str(y) for y in yrs]
    nup = sum(1 for y in yrs[1:] if us[y] > us[y - 1]); ntie = sum(1 for y in yrs[1:] if us[y] == us[y - 1])
    check("pricefall: up in 21 of the 24 years", nup, 21); check("pricefall: no year unchanged", ntie, 0); check("pricefall: 24 changes", len(yrs) - 1, 24)
    put({"id": "pfall_run", "kind": "run",
         "title": "The price of electricity on American homes' bills, 2001 to 2025: it went down only in 2002, 2016 and 2018",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y in (2001, 2010, 2018, 2025)],
         "runYMin": 6, "yMax": 19, "yTicks": [{"v": 10, "label": "10"}, {"v": 15, "label": "15"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(us[y], 3) for y in yrs]}],
         "notes": [{"i": yrs.index(2002), "series": 0, "text": ["down in 2002"], "anchor": "left", "dx": 12, "dy": 46, "tone": "ink"},
                   {"i": yrs.index(2018), "series": 0, "text": ["down in 2016", "and in 2018,", "the last fall"], "anchor": "left", "dx": 12, "dy": 56, "tone": "ink"},
                   {"i": yrs.index(2008), "series": 0, "text": ["it went up in", f"{nup} of 24 years"], "anchor": "center", "dy": -120, "tone": "ink"},
                   {"i": 0, "series": 0, "at": "plot", "px": 0.02, "py": 0.10, "text": ["the price on the bill,", "not adjusted for inflation"], "anchor": "left", "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kilowatt-hour on US\nhomes' bills, the year's average, in"},
         "endWords": ["January to September 2026:", f"{c26:.1f} cents, against {c25:.1f}"],
         "endAt": {"px": 0.97, "py": 0.70},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2, yMax=18.5)},
         "igInflationLine": True,
         "facts": {"question": "q245", "cents": dict(zip(xs, [round(us[y], 4) for y in yrs])), "fell": fell, "jan_sep": {"2025": round(c25, 4), "2026": round(c26, 4)}}})
    put({"id": "pfall_map", "kind": "tiles",
         "title": f"Years in a row each state's home price of electricity went up, to 2025: Michigan {streak['MI']}, the US {2025 - fell[-1]}",
         "titleLines": 3, "source": src + " Grey: Alaska, a month not reported.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "years in a row a home's price\nof electricity went up, to 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 10.0,
         "tiles": [tile(s, (streak[s] if streak[s] else -1), (f"{streak[s]}" if streak[s] else "down")) for s in od],
         "missing": [{"code": "AK", "col": GRID["AK"][0], "row": GRID["AK"][1]}],
         "summary": {"display": f"{2025 - fell[-1]}", "name": "United States"},
         "legend": {"fall": "down in 2025", "rise": "up: lightest 1 year, darkest 10 years in a row"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q245", "years_up_in_a_row": {s: streak[s] for s in od}, "down_in_2025": f25}})
    oc = sorted(sts, key=lambda s: (-nfell[s], s))
    same("pricefall count map: most falls", (oc[0], nfell[oc[0]]), (oc[0], max(nfell.values())))
    most = [s for s in sts if nfell[s] == max(nfell.values())]
    put({"id": "pfall_count_map", "kind": "tiles",
         "title": f"Years from 2002 to 2025 when each state's home price of electricity went down: 2 to {max(nfell.values())}; the US, 3",
         "titleLines": 3, "source": src + " Grey: Alaska, a month not reported.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "years from 2002 to 2025 a home's\nprice of electricity went down"},
         "cols": 11, "rowsN": 8, "tileMax": float(max(nfell.values())),
         "tiles": [tile(s, nfell[s], f"{nfell[s]}") for s in oc],
         "missing": [{"code": "AK", "col": GRID["AK"][0], "row": GRID["AK"][1]}],
         "summary": {"display": "3", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest 2 years, darkest {max(nfell.values())}"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q245", "years_down": {s: nfell[s] for s in oc}, "most": most}})
    S.CHECKS.append(f"note pricefall: states with the most falls ({max(nfell.values())}): {most}")


# ---- O2: Hawaii's oil, with rooftop panels counted, January to September, 2014 to 2026 (q251) --------------------------------
def hawaii():
    f = F["q251"]
    t = defaultdict(float)
    for r in rows("q251"):
        t[r["role"]] += float(r["value"])
    yrs = list(range(2014, 2027))
    oil, coal, sun = {}, {}, {}
    for y in yrs:
        a = t[f"HI_ALL_{y}"] + t[f"HI_DPV_{y}"]
        oil[y] = t[f"HI_PET_{y}"] / a * 100; coal[y] = t[f"HI_COW_{y}"] / a * 100; sun[y] = (t[f"HI_SUN_{y}"] + t[f"HI_DPV_{y}"]) / a * 100
        check(f"hawaii: oil {y} as route 1", oil[y], f[f"HI_oil_roof_{y}"], tol=1e-9); check(f"hawaii: sun {y} as route 1", sun[y], f[f"HI_sun_roof_{y}"], tol=1e-9)
        check(f"hawaii: coal {y} as route 1", coal[y], f[f"HI_coal_roof_{y}"], tol=1e-9)
    check("hawaii: oil 63.5% (2026)", round(oil[2026], 1), 63.5); check("hawaii: oil 62.4% (2016)", round(oil[2016], 1), 62.4)
    check("hawaii: coal 13.9% (2016)", round(coal[2016], 1), 13.9); check("hawaii: coal none (2026)", coal[2026], 0.0)
    check("hawaii: sun 25% (2026)", round(sun[2026]), 25); check("hawaii: sun 8% (2016)", round(sun[2016]), 8)
    check("hawaii: oil's MWh +6.5%", round((t["HI_PET_2026"] / t["HI_PET_2016"] - 1) * 100, 1), 6.5)
    last = max(y for y in yrs if coal[y] > 0); check("hawaii: coal's last year 2022", last, 2022); check("hawaii: as route 1", last, f["HI_last_coal_year"])
    check("hawaii: 2023 oil 67.0%", round(oil[2023], 1), 67.0)
    src = ("Source: EIA, net generation by state and source (Form EIA-923) with EIA's estimate of small-scale solar, Hawaii, January to September of each year, "
           "via ERW (eia_state_generation_monthly). Shares of all the electricity made, rooftop panels counted. Sun: solar farms and rooftops.")
    xs = [str(y) for y in yrs]
    put({"id": "hioil_run", "kind": "run",
         "title": "Where Hawaii's electricity came from, 2014 to 2026: oil, coal and the sun, rooftop panels counted",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y in (2014, 2018, 2022, 2026)],
         "runYMin": 0, "yMax": 72, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50%"}],
         "series": [{"name": "oil", "tone": "ink", "values": [round(oil[y], 3) for y in yrs]},
                    {"name": " ", "tone": "cardinal", "values": [round(sun[y], 3) for y in yrs]},   # named by a note under its line, which comes with the line (film 82)
                    {"name": "coal", "tone": "mark", "values": [round(coal[y], 3) for y in yrs], "nameV": 27}],   # named above its line at the start, clear of the sun's
         "noBand": True,
         "notes": [{"i": yrs.index(2023), "series": 2, "text": ["no coal", "from 2023"], "anchor": "left", "dx": 12, "dy": -50, "tone": "ink"},
                   {"i": 1, "series": 1, "text": ["the sun"], "anchor": "left", "dy": 40, "tone": "cardinal"},
                   {"i": yrs.index(2016), "series": 0, "at": "plot", "px": 0.03, "py": 0.47, "text": [f"2016: oil {oil[2016]:.0f}%,", f"coal {coal[2016]:.0f}%, the sun {sun[2016]:.0f}%"], "anchor": "left", "tone": "ink"}],
         "endWords": [f"2026: oil {oil[2026]:.0f}%,", f"the sun {sun[2026]:.0f}%, coal none"],
         "endAt": {"px": 0.97, "py": 0.38},
         "igNotes": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of Hawaii's electricity came\nfrom oil, January to September"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q251", "oil": dict(zip(xs, [round(oil[y], 3) for y in yrs])), "sun": dict(zip(xs, [round(sun[y], 3) for y in yrs])),
                   "coal": dict(zip(xs, [round(coal[y], 3) for y in yrs])), "oil_mwh_pct_2016_2026": round((t["HI_PET_2026"] / t["HI_PET_2016"] - 1) * 100, 3)}})
    hr = S.SPECS["hioil_run"]; hr.pop("igNotes")
    roof16, roof26 = t["HI_DPV_2016"] / (t["HI_ALL_2016"] + t["HI_DPV_2016"]) * 100, t["HI_DPV_2026"] / (t["HI_ALL_2026"] + t["HI_DPV_2026"]) * 100
    check("hawaii: rooftops 7% (2016) as route 1", roof16, f["HI_roof_pct_2016"], tol=1e-9); check("hawaii: rooftops 16% (2026) as route 1", roof26, f["HI_roof_pct_2026"], tol=1e-9)
    # Reels: the taller plot leaves a wider gap between oil and the rest; the notes are spread down it (rows measured on the final frame)
    hr["shapes"]["ig"]["notes"] = [hr["notes"][0], hr["notes"][1],
                                   {"i": yrs.index(2023), "series": 0, "anchor": "center", "dy": 200, "tone": "ink",
                                    "text": [f"{oil[2023]:.0f}% in 2023,", "the year after coal's last"]},
                                   dict(hr["notes"][2], py=0.40),
                                   {"i": yrs.index(2019), "series": 0, "at": "plot", "px": 0.03, "py": 0.585, "anchor": "left", "tone": "ink",
                                    "text": ["the power made from oil", f"rose {(t['HI_PET_2026'] / t['HI_PET_2016'] - 1) * 100:.1f}% from 2016"]},
                                   {"i": yrs.index(2021), "series": 0, "at": "plot", "px": 0.03, "py": 0.77, "anchor": "left", "tone": "cardinal",
                                    "text": [f"rooftop panels: {roof16:.0f}% in 2016,", f"{roof26:.0f}% in 2026"]}]
    hr["shapes"]["ig"]["endAt"] = {"px": 0.97, "py": 0.44}
    hr["shapes"]["ig"]["scale"] = 1.3
    pr = S.SPECS["pfall_run"]; pr.pop("igInflationLine")
    pr["shapes"]["ig"]["notes"] = pr["notes"][:3] + [dict(pr["notes"][3], text=["the price on the bill, not adjusted for inflation"])]
    pr["shapes"]["ig"]["yMax"] = 18
    put({"id": "hioil_bars", "kind": "bars",
         "title": "Hawaii's electricity from coal, the sun and oil, January to September of 2016 and of 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": "coal, 2016", "value": round(coal[2016], 3), "display": f"{coal[2016]:.0f}%", "tone": "mark", "tick": True, "name": "from coal in 2016"},
                  {"label": "coal, 2026", "value": 0.0, "display": "0%", "tone": "mark", "tick": True, "name": "from coal in 2026"},
                  {"label": "sun, 2016", "value": round(sun[2016], 3), "display": f"{sun[2016]:.0f}%", "tone": "cardinal", "tick": True, "name": "from the sun in 2016"},
                  {"label": "sun, 2026", "value": round(sun[2026], 3), "display": f"{sun[2026]:.0f}%", "tone": "cardinal", "tick": True, "name": "from the sun in 2026"},
                  {"label": "oil, 2016", "value": round(oil[2016], 3), "display": f"{oil[2016]:.0f}%", "tone": "ink", "tick": True, "name": "from oil in 2016"},
                  {"label": "oil, 2026", "value": round(oil[2026], 3), "display": f"{oil[2026]:.0f}%", "tone": "ink", "tick": True, "name": "from oil in 2026"}],
         "yMax": 70, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of Hawaii's electricity, January\nto September, came"},
         "tickerIn": True,
         "lead": 2,   # the two oil bars rise first, by 2.5 s (film 83), then coal and the sun from the left
         "notes": [{"i": 0, "series": 0, "text": [f"Hawaii's coal power", f"ended in {last}, and", "oil took its place"], "anchor": "left", "dx": -70, "dy": -88, "tone": "ink"},
                   {"i": 1, "series": 0, "text": ["no coal", "in 2026"], "anchor": "center", "dy": -40, "tone": "ink"},
                   {"i": 2, "series": 0, "text": ["the sun,", f"{sun[2016]:.0f}% to {sun[2026]:.0f}%"], "anchor": "center", "dy": -40, "tone": "cardinal"}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.15, tickerScale=1.5)},
         "facts": {"question": "q251", "2016": {"oil": round(oil[2016], 3), "coal": round(coal[2016], 3), "sun": round(sun[2016], 3)},
                   "2026": {"oil": round(oil[2026], 3), "coal": round(coal[2026], 3), "sun": round(sun[2026], 3)}}})
    hb = S.SPECS["hioil_bars"]
    hb["shapes"]["ig"]["notes"] = [dict(hb["notes"][0], dy=-510), dict(hb["notes"][1], dy=-370), hb["notes"][2],
                                   {"i": 3, "series": 0, "text": ["the power made from oil", f"rose {(t['HI_PET_2026'] / t['HI_PET_2016'] - 1) * 100:.1f}% from 2016"],
                                    "anchor": "left", "dx": -460, "dy": -148, "tone": "ink"}]   # on the last bar that is not led (oil leads), placed over coal and the sun


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    pricefall(); hawaii()
    with open(os.path.join(HERE, "specs_check_o.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    import glob
    others = [open(p_, encoding="utf-8").read() for p_ in glob.glob(os.path.join(HERE, "build_specs*.py")) if os.path.basename(p_) != os.path.basename(__file__)]
    taken = [k for k in S.SPECS if any(f'"id": "{k}"' in o for o in others)]
    if taken:
        print("ids made by another builder:", taken)
        return 1
    os.makedirs(S.OUT, exist_ok=True)
    for k, s in S.SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
