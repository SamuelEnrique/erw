"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y57's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBG.json. Nothing else is read.
Round Y57 kept two, for the trade, in the form the readers' faults left them (round_y57.md):
- Y50 (q1124): in the hour from 9 am on Sunday 16 August 2026 (Central), Texas's grid batteries drew 10.1 GW net, the most of
  any hour from 1 February to 27 August; the most net charging in one hour rose from 6.1 GW in February; the biggest evening
  hour gave 11.6 GW back (7 pm, Sunday 23 August).
- Y51 (q1125): from 1 February to 27 August 2026 the batteries drew 6.11 TWh to charge and gave back 4.97 TWh in real time;
  a day ahead they had agreed to buy 1.22 TWh (20% of what they drew) and to sell 1.73 TWh (35% of what they gave back).
One grid: no map. Each has two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bg.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bg.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBG.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
MON = {"2026-02": "Feb", "2026-03": "Mar", "2026-04": "Apr", "2026-05": "May", "2026-06": "Jun", "2026-07": "Jul", "2026-08": "Aug"}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def ticks(lo, top, step, unit):
    xs = []
    v = lo
    while v < top + 1e-9:
        xs.append(round(v, 6))
        v += step
    return [{"v": x, "label": f"{x:g}{unit}" if x == xs[-1] else f"{x:g}"} for x in xs]


def clock(c):
    """'2026-08-16 09:00' -> 'Sun 16 Aug, 9 am'"""
    d = datetime.datetime.strptime(c, "%Y-%m-%d %H:%M")
    h = d.hour % 12 or 12
    return f"{d.strftime('%a')} {d.day} Aug, {h} {'am' if d.hour < 12 else 'pm'}"


SRC_RT = ("Source: ERCOT, 60-day SCED disclosure for energy storage resources (NP3-965-ER), each resource's net output in the hour, summed; "
          "Central time, via ERW (ercot_sced_esr_hourly).")


# ---- Y50: the hour of most charging (q1124) -----------------------------------------------------------------------------
def battcharge():
    f = F["q1124"]
    R = rows("q1124")
    mon = {r["label"]: -float(r["value"]) for r in R if r["variable"] == "net_output_mwh, the month's lowest hour"}
    for k, v in mon.items():
        check(f"battcharge: {k} most net charging as route 1", -v, f[f"min_net_mwh_{k}"], tol=1e-9)
    same("battcharge: the months", sorted(mon), sorted(MON))
    same("battcharge: said: 10.1 GW in the hour from 9 am 16 August; 6.1 GW in February; 11.6 GW given back, 7 pm 23 August; drawn 10.1 gross",
         (half(-f["min_net_mwh"] / 1e3, 1), f["min_central"], half(mon["2026-02"] / 1e3, 1), half(f["max_net_mwh"] / 1e3, 1), f["max_central"],
          half(f["min_hour_drawn_mwh"] / 1e3, 1)),
         (10.1, "2026-08-16 09:00", 6.1, 11.6, "2026-08-23 19:00", 10.1))
    same("battcharge: monthly said in candidates.md", [half(mon[k] / 1e3, 1) for k in sorted(mon)], [6.1, 6.6, 5.4, 7.2, 7.2, 10.0, 10.1])
    same("battcharge: August is the most", max(mon, key=mon.get), "2026-08")
    brs = [{"label": MON[k], "value": round(mon[k] / 1e3, 4), "display": f"{mon[k] / 1e3:.1f}", "tone": "cardinal" if k == "2026-08" else "ink", "tick": True,
            "name": f"{MON[k]} 2026" + (" (to the 27th)" if k == "2026-08" else "")} for k in sorted(mon)]
    put({"id": "battcharge_month_bars", "kind": "bars",
         "title": "The most Texas's grid batteries drew from the grid in one hour, each month of 2026",
         "titleLines": 2, "source": "Net charging of the whole fleet in its hour of most charging. " + SRC_RT + " 1 February to 27 August 2026.",
         "rows": brs, "yMax": 12, "yTicks": ticks(0, 12, 2, " GW"),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW drawn in one hour:"},
         "notes": [{"i": 6, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["10.1 GW: 9 am,", "Sunday 16 August"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1124", "most_net_charging_mwh_by_month": mon}})
    wk = sorted((r for r in R if r["variable"] == "net_output_mwh" and r["role"].startswith("the fleet's net output in the hour, 16 to 23")), key=lambda r: r["ts_utc"])
    same("battcharge week: 192 hours, as route 1", len(wk), f["week_hours"])
    for r in wk:
        check(f"battcharge week: {r['ts_utc']} as route 1", float(r["value"]), f[f"week_{r['ts_utc']}"], tol=1e-9)
    vals = [round(float(r["value"]) / 1e3, 4) for r in wk]
    labs = [r["label"] for r in wk]
    lo, hi = labs.index(f["min_central"]), labs.index(f["max_central"])
    same("battcharge week: the record hours fall in the week", (vals[lo], vals[hi]), (round(f["min_net_mwh"] / 1e3, 4), round(f["max_net_mwh"] / 1e3, 4)))
    same("battcharge week: lowest and highest of the week are the records", (min(vals), max(vals)), (vals[lo], vals[hi]))
    days = [i for i, c in enumerate(labs) if c.endswith(" 00:00")]
    same("battcharge week: eight midnights, Central", len(days), 8)
    put({"id": "battcharge_week_run", "kind": "run",
         "title": "Texas's grid batteries each hour of 16 to 23 August 2026: below zero they draw from the grid, above it they give back",
         "titleLines": 3, "source": SRC_RT,
         "x": [clock(c) for c in labs],
         "xTicks": [{"i": i, "label": f"{int(labs[i][8:10])} Aug"} for i in days[::2]],
         "runYMin": -12, "yMax": 12, "yTicks": ticks(-12, 12, 6, " GW"),
         "series": [{"name": "Net output of the fleet", "tone": "cardinal", "values": vals}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW, the fleet's net output\n(below zero: charging)"},
         "notes": [{"i": lo, "dx": 8, "dy": 18, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["10.1 GW drawn,", "9 am Sunday 16 August"]},
                   {"i": hi, "dx": -8, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["11.6 GW given back,", "7 pm Sunday 23 August"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1124", "net_output_gw_by_hour_central": dict(zip(labs, vals))}})


# ---- Y51: a day ahead against real time (q1125, q1124) ------------------------------------------------------------------
def battdam():
    f, g = F["q1125"], F["q1124"]
    R5, R4 = rows("q1125"), rows("q1124")
    one = lambda R, var, lab: [float(r["value"]) for r in R if r["variable"] == var and r["label"] == lab]
    buy, = one(R5, "energy bought a day ahead", "Feb to Aug")
    sell, = one(R5, "energy sold a day ahead", "Feb to Aug")
    drawn, = one(R4, "energy drawn, real time", "drawn")
    given, = one(R4, "energy given, real time", "given")
    for w, v, k, ff in (("bought", buy, "feb_aug_buy_mwh", f), ("sold", sell, "feb_aug_sell_mwh", f), ("drawn", drawn, "rt_drawn_mwh", g), ("given", given, "rt_given_mwh", g)):
        check(f"battdam: {w} as route 1", v, ff[k], tol=1e-6)
    same("battdam: said: drew 6.11 TWh, gave back 4.97; bought 1.22 a day ahead (20%), sold 1.73 (35%)",
         (half(drawn / 1e6, 2), half(given / 1e6, 2), half(buy / 1e6, 2), half(100 * buy / drawn), half(sell / 1e6, 2), half(100 * sell / given)),
         (6.11, 4.97, 1.22, 20.0, 1.73, 35.0))
    same("battdam: said: 6 December to 2 September, 1.51 bought and 2.10 sold", (half(f["buy_mwh"] / 1e6, 2), half(f["sell_mwh"] / 1e6, 2)), (1.51, 2.10))
    brs = [{"label": "Drawn", "value": round(drawn / 1e6, 5), "display": f"{drawn / 1e6:.2f}", "tone": "ink", "tick": True, "name": "Drawn to charge, real time"},
           {"label": "Bought a day ahead", "value": round(buy / 1e6, 5), "display": f"{buy / 1e6:.2f}", "tone": "cardinal", "tick": True, "name": f"Bought a day ahead: {100 * buy / drawn:.0f}% of what they drew"},
           {"label": "Given back", "value": round(given / 1e6, 5), "display": f"{given / 1e6:.2f}", "tone": "ink", "tick": True, "name": "Given back, real time"},
           {"label": "Sold a day ahead", "value": round(sell / 1e6, 5), "display": f"{sell / 1e6:.2f}", "tone": "mark", "tick": True, "name": f"Sold a day ahead: {100 * sell / given:.0f}% of what they gave back"}]
    src = ("A day-ahead award is a commitment settled again in real time; ancillary services not counted. Source: ERCOT, 60-day DAM disclosure for energy storage "
           "resources (NP3-966-ER), energy awards, and 60-day SCED disclosure (NP3-965-ER), net output; 1 February to 27 August 2026, Central days, "
           "via ERW (ercot_dam_esr_awards, ercot_sced_esr_hourly).")
    put({"id": "battdam_share_bars", "kind": "bars",
         "title": "Texas's grid batteries, 1 February to 27 August 2026: energy drawn and given back, and the part agreed a day ahead",
         "titleLines": 3, "source": src,
         "rows": brs, "yMax": 7, "yTicks": ticks(0, 7, 1, " TWh"),
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "TWh:"},
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["20% of", "what they drew"]},
                   {"i": 3, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["35% of what", "they gave back"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1125, q1124", "drawn_mwh": drawn, "given_mwh": given, "bought_day_ahead_mwh": buy, "sold_day_ahead_mwh": sell}})
    mb = {r["label"][:7]: float(r["value"]) for r in R5 if r["variable"] == "energy bought a day ahead" and r["label"].endswith("(Feb-Aug span)")}
    md = {r["label"]: float(r["value"]) for r in R4 if r["variable"] == "energy drawn, real time" and r["role"].endswith("(MWh; August to the 27th)")}
    same("battdam month: the same months", sorted(mb), sorted(md))
    for k in mb:
        check(f"battdam month: {k} bought as route 1", mb[k], f[f"fa_buy_mwh_{k}"], tol=1e-6)
        check(f"battdam month: {k} drawn as route 1", md[k], g[f"rt_drawn_mwh_{k}"], tol=1e-6)
    check("battdam month: months sum to the span (bought)", round(sum(mb.values()), 3), round(buy, 3), tol=1e-3)
    check("battdam month: months sum to the span (drawn)", round(sum(md.values()), 3), round(drawn, 3), tol=1e-3)
    sh = {k: 100 * mb[k] / md[k] for k in sorted(mb)}
    S.CHECKS.append("note battdam month: share bought a day ahead by month: " + ", ".join(f"{MON[k]} {sh[k]:.1f}%" for k in sh))
    same("battdam month: every month under a quarter", all(v < 25 for v in sh.values()), True)
    brs = [{"label": MON[k], "value": round(sh[k], 3), "display": f"{sh[k]:.0f}%", "tone": "cardinal" if k == max(sh, key=sh.get) else "ink", "tick": True,
            "name": f"{MON[k]} 2026: {mb[k] / 1e3:.0f} of {md[k] / 1e3:.0f} GWh" + (" (to the 27th)" if k == "2026-08" else "")} for k in sorted(sh)]
    put({"id": "battdam_month_bars", "kind": "bars",
         "title": "Share of the energy Texas's grid batteries drew to charge that they had bought a day ahead, each month of 2026",
         "titleLines": 3, "source": src,
         "rows": brs, "yMax": 100, "yTicks": ticks(0, 100, 25, "%"),
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "bought a day ahead:"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["the rest bought", "in real time"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1125, q1124", "share_bought_day_ahead_pct": sh}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    battcharge()
    battdam()
    with open(os.path.join(HERE, "specs_check_bg.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF") or c.startswith("note")))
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
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
