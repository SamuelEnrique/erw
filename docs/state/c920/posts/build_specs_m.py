"""Chain 920 (session 25001, 15 December 2026): the post specs of Part M's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersM.json. Nothing else is read.
Round Y11 kept two:
- M1, T12: household price rises against business growth, by state (q219), mended to three groups and the starting prices;
- M2, T3: what homes pay for natural gas against power plants (q205), mended to prices weighted by each month's volume.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_m.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_m.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersM.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- M1: household price rises against business growth, 2021 to 2026, January to September (q219) ------------------------------
def bizprice():
    f = F["q219"]
    t, n = defaultdict(float), defaultdict(int)
    for r in rows("q219"):
        t[r["role"]] += float(r["value"]); n[r["role"]] += 1
    sts = sorted({k.split("_")[0] for k in t if k.split("_")[0] != "US"})
    check("bizprice: 51 held (50 states and DC)", len(sts), 51)
    check("bizprice: nine months a year", len({n[k] for k in n}), 1); check("bizprice: nine", n["US_p26"], 9)
    cg = {s: (t[f"{s}_c26"] / t[f"{s}_c21"] - 1) * 100 for s in sts}
    pg = {s: (t[f"{s}_p26"] / t[f"{s}_p21"] - 1) * 100 for s in sts}      # the mean of the months, nine each: the ratio of the sums
    p21 = {s: t[f"{s}_p21"] / 9 for s in sts}
    for s in ("NE", "VA", "DC", "IA", "OH"):
        check(f"bizprice: {s} business growth as route 1", cg[s], f[f"{s}_cpct"], tol=1e-9); check(f"bizprice: {s} price rise as route 1", pg[s], f[f"{s}_ppct"], tol=1e-9)
    usp = (t["US_p26"] / t["US_p21"] - 1) * 100; usc = (t["US_c26"] / t["US_c21"] - 1) * 100
    check("bizprice: US price +34%", round(usp), 34); check("bizprice: US business +18%", round(usc), 18)
    oc = sorted(sts, key=lambda s: -cg[s])
    same("bizprice: the order as route 1", oc, f["order_business_growth"])
    top, mid, bot = oc[:10], oc[10:-10], oc[-10:]
    g = [sum(pg[s] for s in grp) / len(grp) for grp in (top, mid, bot)]
    check("bizprice: top ten as route 1", g[0], f["top10_mean_price_pct"], tol=1e-9); check("bizprice: the 31 as route 1", g[1], f["mid_mean_price_pct"], tol=1e-9)
    check("bizprice: bottom ten as route 1", g[2], f["bottom10_mean_price_pct"], tol=1e-9)
    check("bizprice: +29%", round(g[0]), 29); check("bizprice: +30%", round(g[1]), 30); check("bizprice: +49%", round(g[2]), 49)
    check("bizprice: 31 in between", len(mid), 31); same("bizprice: DC among the ten slowest", "DC" in bot, True)
    c0, c2 = sum(p21[s] for s in top) / 10 / 10, sum(p21[s] for s in bot) / 10 / 10     # USD per MWh to cents per kWh
    check("bizprice: top ten 2021 price as route 1", c0 * 10, f["top10_mean_p21"], tol=1e-9); check("bizprice: bottom ten 2021 price as route 1", c2 * 10, f["bottom10_mean_p21"], tol=1e-9)
    check("bizprice: 11.8 cents", round(c0, 1), 11.8); check("bizprice: 18.5 cents", round(c2, 1), 18.5)
    check("bizprice: VA business +54%", round(cg["VA"]), 54); check("bizprice: VA price +42%", round(pg["VA"]), 42)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), by state, January to September of 2021 and 2026, via ERW (eia_retail_sales_monthly, "
           "eia_retail_electricity_prices). Business use: commercial-sector sales. Household price: the residential average price, the mean of the months, before inflation.")
    rows_ = [{"label": "most", "value": round(g[0], 3), "display": f"+{g[0]:.0f}%", "tone": "ink", "tick": True, "name": "10 states where business use grew most"},
             {"label": "in between", "value": round(g[1], 3), "display": f"+{g[1]:.0f}%", "tone": "ink", "tick": True, "name": "31 states in between"},
             {"label": "least", "value": round(g[2], 3), "display": f"+{g[2]:.0f}%", "tone": "cardinal", "tick": True, "name": "9 states and DC where it grew least"}]
    put({"id": "bizprice_bars", "kind": "bars",
         "title": f"From 2021 to 2026 household electricity prices rose {g[0]:.0f}% where businesses' use grew most, and {g[2]:.0f}% where it grew least",
         # first still: the title took four lines and ran into the figure; the note over the tall bar touched the figure's words (yMax 60)
         "titleLines": 4, "source": src, "rows": rows_, "yMax": 58,   # first film: 28% empty at 75
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "rise in the household price, 2021 to 2026,\nJanuary to September, in the"},
         "notes": [{"i": 0, "text": ["2021 price:", f"{c0:.1f} cents a kWh"], "dy": -70, "tone": "ink"},
                   {"i": 2, "text": ["2021 price:", f"{c2:.1f} cents a kWh"], "anchor": "right", "dx": -215, "dy": 95, "tone": "cardinal"}],   # at dy 170 it lay on the +30% label; at dx -300 it touched the 11.8 note in the square film
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True)},
         "facts": {"question": "q219", "groups": {"most": top, "between": mid, "least": bot}, "price_rise": [round(x, 3) for x in g], "price_2021_cents": [round(c0, 3), round(c2, 3)]}})
    od = sorted(sts, key=lambda s: pg[s])
    same("bizprice map: lowest", od[0], "IA"); same("bizprice map: highest", od[-1], "DC")
    check("bizprice map: IA +13%", round(pg["IA"]), 13); check("bizprice map: DC +93%", round(pg["DC"]), 93)
    put({"id": "bizprice_map", "kind": "tiles",
         "title": f"From 2021 to 2026 household electricity prices rose {usp:.0f}% across the US: {pg['IA']:.0f}% in Iowa, {pg['DC']:.0f}% in Washington DC",
         "titleLines": 4, "source": src,   # first still: four lines, into the figure
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "%", "series": 0, "words": "rise in the household price of electricity,\n2021 to 2026, January to September"},
         "cols": 11, "rowsN": 8, "tileMax": 60.0, "tiles": [tile(s, round(pg[s], 3), f"+{pg[s]:.0f}%") for s in od], "missing": [],
         "summary": {"display": f"+{usp:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "rise: lightest 0, darkest 60% and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q219", "price_rise": {s: round(pg[s], 3) for s in od}}})


# ---- M2: what homes pay for natural gas against power plants, January to July 2026 (q205) --------------------------------------
def homegas():
    f = F["q205"]
    pr, vo = {}, {}
    for r in rows("q205"):
        ro = r["role"]
        if ro.startswith(("res_", "pow_")) and ro[4:].isdigit():
            pr[(ro[:3], ro[4:])] = float(r["value"])
        elif ro.startswith(("resv_", "powv_")):
            vo[(ro[:3], ro[5:])] = float(r["value"])
    gate = [float(r["value"]) for r in rows("q205") if r["role"] == "gate26"]
    ms = sorted({m for _, m in pr})
    same("homegas: January to July", ms, ["01", "02", "03", "04", "05", "06", "07"]); same("homegas: volumes for the same months", sorted({m for _, m in vo}), ms)
    w = {k: sum(pr[(k, m)] * vo[(k, m)] for m in ms) / sum(vo[(k, m)] for m in ms) for k in ("res", "pow")}
    check("homegas: homes weighted as route 1", w["res"], f["res_w_2026"], tol=1e-9); check("homegas: power plants weighted as route 1", w["pow"], f["pow_w_2026"], tol=1e-9)
    check("homegas: $16.27", round(w["res"], 2), 16.27); check("homegas: $4.66", round(w["pow"], 2), 4.66); check("homegas: 3.5 times", round(w["res"] / w["pow"], 1), 3.5)
    gm = sum(gate) / len(gate)
    check("homegas: city gate as route 1", gm, f["gate_2026"], tol=1e-9); check("homegas: city gate $5.37", round(gm, 2), 5.37); check("homegas: seven city-gate months", len(gate), 7)
    gmo = sorted((r["label"], float(r["value"])) for r in rows("q205") if r["role"] == "gate26")
    same("homegas: city-gate months as the volumes'", [m[5:] for m, _ in gmo], ms)
    gw = sum(v * vo[("res", m[5:])] for m, v in gmo) / sum(vo[("res", m)] for m in ms)      # the city-gate price, weighted like homes' purchases
    check("homegas: city gate weighted as route 1", gw, f["gate_w_res_2026"], tol=1e-9); check("homegas: city gate weighted $5.87", round(gw, 2), 5.87)
    jan = vo[("res", "01")] / sum(vo[("res", m)] for m in ms) * 100; jul = vo[("res", "07")] / sum(vo[("res", m)] for m in ms) * 100
    check("homegas: January's share of homes' gas", round(jan), 34); check("homegas: July's", round(jul), 4)
    src = ("Source: EIA, natural gas prices and consumption by sector, US, January to July 2026, via ERW (eia_gas_prices_state_monthly, "
           "eia_gas_consumption_state_monthly). Dollars per thousand cubic feet; months weighted by homes' purchases (power plants: their own).")   # the longer line ran to four lines
    # first films: two bars left a quarter of the Reels frame empty; the city-gate price, weighted like homes' purchases ($5.87; the plain mean of the months is $5.37), is the third bar
    # then 27% and 33% empty above the short bars: low to high, the tall homes bar on the right and the figure in the free top-left corner (as bizprice_bars)
    rows_ = [{"label": "power plants", "value": round(w["pow"], 4), "display": f"${w['pow']:.2f}", "tone": "ink", "tick": True, "name": "paid by power plants"},
             {"label": "city gate", "value": round(gw, 4), "display": f"${gw:.2f}", "tone": "mark", "tick": True, "name": "at the city gate, before the local pipes"},
             {"label": "homes", "value": round(w["res"], 4), "display": f"${w['res']:.2f}", "tone": "cardinal", "tick": True, "name": "paid by homes"}]
    put({"id": "homegas_bars", "kind": "bars",
         "title": f"From January to July 2026 American homes paid ${w['res']:.2f} for a thousand cubic feet of natural gas, {w['res'] / w['pow']:.1f} times what power plants paid",
         "titleLines": 4, "source": src, "rows": rows_, "yMax": 19.5, "tickerIn": True,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "for a thousand cubic feet of gas,\nJanuary to July 2026,"},
         "notes": [{"i": 1, "text": ["the gas itself,", "delivered to", "the town's pipes"], "dy": -40, "tone": "ink"}],   # at -60 and yMax 17.5 it met the figure's words at 3.6 s
         # Reels at 26% empty between the figure and the short bars: the note higher, the scale larger
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, scale=1.3,   # and the figure's words narrower: "of gas," ran into the homes bar
                               ticker={"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "for a thousand cubic\nfeet of gas, January\nto July 2026,"}, notes=[{"i": 1, "text": ["the gas itself,", "delivered to", "the town's pipes"], "dy": -170, "tone": "ink"}])},
         "facts": {"question": "q205", "weighted": {k: round(v, 4) for k, v in w.items()}, "city_gate_weighted_like_homes": round(gw, 4), "city_gate_mean": round(gm, 4)}})
    MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
    hv = [pr[("res", m)] for m in ms]; pv = [pr[("pow", m)] for m in ms]
    check("homegas run: homes January $13.96", round(hv[0], 2), 13.96); check("homegas run: homes July $26.45", round(hv[-1], 2), 26.45)
    check("homegas run: power plants January $10.50", round(pv[0], 2), 10.5); check("homegas run: power plants July $3.48", round(pv[-1], 2), 3.48)
    put({"id": "homegas_run", "kind": "run",
         "title": f"In July 2026 American homes paid ${hv[-1]:.2f} for a thousand cubic feet of natural gas; power plants paid ${pv[-1]:.2f}",
         "titleLines": 3, "source": src.split("; months weighted")[0] + ", each month's average price.",
         "x": [f"{m} 2026" for m in MON], "xTicks": [{"i": i, "label": m} for i, m in enumerate(MON)],
         "runYMin": 0, "yMax": 30,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "$20"}],   # first still: the power plants' line began on the $10 label
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 3) for x in hv]}, {"name": "", "tone": "mark", "values": [round(x, 3) for x in pv]}],
         # film 71's reader took the summer price for a trend: homes buy little gas in summer, so the note at July says how little (a checked figure)
         "notes": [{"i": 1, "series": 0, "text": ["homes"], "dy": -40, "tone": "cardinal"}, {"i": 2, "series": 1, "text": ["power plants"], "dy": -40, "tone": "ink"},
                   {"i": 6, "series": 0, "text": ["in July homes bought", f"{jul:.0f}% of their gas of", "January to July"], "anchor": "right", "dx": -20, "dy": 330, "tone": "ink"}],   # at dy 150 the line crossed it
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "paid by homes for a thousand\ncubic feet of natural gas"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q205", "homes": hv, "power_plants": pv}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    bizprice(); homegas()
    with open(os.path.join(HERE, "specs_check_m.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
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
