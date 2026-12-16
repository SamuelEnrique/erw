"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y42's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAR.json. Nothing else is read.
Round Y42 kept three, all for the trade, in the form the readers' faults left them (round_y42.md):
- Y32 (q827): gas in Europe and LNG in Asia cost 2.7 and 2.6 times their November 2025 price in November 2026, below 2022's peak.
- Y33 (q833): SPP curtailed 2.1 times as much wind on 1 to 15 December 2026 as on the same days of 2025, the most for those
  days in 13 years (its wind and solar output over the year rose 11%: not more turbines alone).
- Y34 (q830): ERCOT's West weather zone used 31% more electricity, January to November, than in 2025, 47% more by October and
  November, while its Far West zone grew 2%; North Central added the most energy.
The ids gas_run and gas_bars belong to build_specs.py: these are lngprice_run and lngprice_bars.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ar.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ar.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAR.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y32: gas in Europe and LNG in Asia (q827) -------------------------------------------------------------------------------------
def lngprice():
    f = F["q827"]
    v = {}
    for r in rows("q827"):
        v[(r["role"], r["label"])] = float(r["value"])
    ms = sorted({m for _, m in v})
    same("lngprice: months January 2019 to November 2026, both series every month", (ms[0], ms[-1], len(ms), all((e, m) in v for e in ("PNGASEU", "PNGASJP") for m in ms)),
         ("2019-01", "2026-11", 95, True))
    for e in ("PNGASEU", "PNGASJP"):
        for m in ("2025-11", "2026-11"):
            check(f"lngprice: {e} {m} as route 1", v[(e, m)], f[f"{e}_{m}"], tol=1e-9)
    eu = [v[("PNGASEU", m)] for m in ms]; asia = [v[("PNGASJP", m)] for m in ms]
    top = max(ms, key=lambda m: (v[("PNGASEU", m)], m))
    same("lngprice: said: Europe $28.43 against $10.36 (2.7 times), Asia $29.16 against $11.07 (2.6 times); Europe's top August 2022, $69.98",
         (round(v[("PNGASEU", "2026-11")], 2), round(v[("PNGASEU", "2025-11")], 2), round(v[("PNGASEU", "2026-11")] / v[("PNGASEU", "2025-11")], 1),
          round(v[("PNGASJP", "2026-11")], 2), round(v[("PNGASJP", "2025-11")], 2), round(v[("PNGASJP", "2026-11")] / v[("PNGASJP", "2025-11")], 1), top, round(v[("PNGASEU", top)], 2)),
         (28.43, 10.36, 2.7, 29.16, 11.07, 2.6, "2022-08", 69.98))
    src = ("Source: IMF Primary Commodity Prices via ERW (imf_commodity_prices). Natural gas, EU, and LNG, Asia, monthly averages, "
           "US dollars per million Btu.")
    put({"id": "lngprice_run", "kind": "run",
         "title": "Price of gas in Europe and of LNG in Asia, each month",
         "titleLines": 2, "source": src,
         "x": ms, "xTicks": [{"i": i, "label": m[:4]} for i, m in enumerate(ms) if m[5:] == "01"],
         "runYMin": 0, "yMax": 72, "yTicks": [{"v": x, "label": ("$" + str(x) + " per million Btu") if x == 60 else "$" + str(x)} for x in (0, 20, 40, 60)],
         "series": [{"name": "Europe", "tone": "cardinal", "values": [round(x, 3) for x in eu], "nameI": ms.index("2023-06")},
                    {"name": "Asia (LNG)", "tone": "ink", "values": [round(x, 3) for x in asia], "nameI": ms.index("2020-06")}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "Europe, per\nmillion Btu"},
         "holdI": len(ms) - 1,
         "notes": [{"i": ms.index("2022-08"), "text": ["Aug 2022: $69.98"], "dx": 0, "dy": -24, "anchor": "center", "tone": "cardinal", "series": 0}],
         "endWords": [f"Nov 2026: Europe ${eu[-1]:.2f},", f"a year before ${v[('PNGASEU', '2025-11')]:.2f}"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q827", "eu": dict(zip(ms, eu)), "asia": dict(zip(ms, asia))}})
    put({"id": "lngprice_bars", "kind": "bars",
         "title": "Price of gas in Europe and of LNG in Asia, November 2025 and November 2026",
         "titleLines": 2, "source": src,
         "rows": [{"label": "", "value": round(v[(e, m)], 3), "display": f"${v[(e, m)]:.2f}", "tone": "cardinal" if m == "2026-11" else "mark", "tick": False,
                   "name": f"{'Europe' if e == 'PNGASEU' else 'Asia (LNG)'}, {'Nov 2026' if m == '2026-11' else 'Nov 2025'}"}
                  for e in ("PNGASEU", "PNGASJP") for m in ("2025-11", "2026-11")],
         "yMax": 32, "yTicks": [{"v": x, "label": ("$" + str(x) + " per million Btu") if x == 30 else "$" + str(x)} for x in (0, 10, 20, 30)],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "per million Btu:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.7 times"]},
                   {"i": 3, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.6 times"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q827", "prices": {f"{e} {m}": v[(e, m)] for e in ("PNGASEU", "PNGASJP") for m in ("2025-11", "2026-11")}}})


# ---- Y33: wind SPP curtailed in the first half of December (q833) -------------------------------------------------------------------
def sppwind():
    f = F["q833"]
    yr = {}; day = {}
    for r in rows("q833"):
        if r["role"] == "wind_curtailed":
            yr[int(r["label"])] = float(r["value"])
        elif r["role"] == "day":
            day[r["label"]] = float(r["value"])
    ys = sorted(yr)
    same("sppwind: years 2014 to 2026, 13", (ys[0], ys[-1], len(ys)), (2014, 2026, 13))
    for y in ys:
        check(f"sppwind: {y} as route 1", yr[y], f[f"SPP_wind_1_to_15_dec_{y}_mwh"], tol=1e-6)
    for d in day:
        check(f"sppwind: day {d} as route 1", day[d], f[f"SPP_wind_day_{d}"], tol=1e-9)
    same("sppwind: said: 641 thousand MWh in 2026, 311 thousand in 2025, 2.1 times; the most of 13",
         (round(yr[2026] / 1e3), round(yr[2025] / 1e3), round(yr[2026] / yr[2025], 1), max(ys, key=lambda y: yr[y])), (641, 311, 2.1, 2026))
    same("sppwind: the days 1 to 15 December held in both years", (sorted(d[8:] for d in day if d[:4] == "2025") == [f"{i:02d}" for i in range(1, 16)],
                                                               sorted(d[8:] for d in day if d[:4] == "2026") == [f"{i:02d}" for i in range(1, 16)]), (True, True))
    src = ("Source: Southwest Power Pool, wind and solar curtailments (daily), via ERW (spp_curtailment_daily). SPP's own footprint, "
           "every kind of curtailment, 1 to 15 December of each year.")
    put({"id": "sppwind_bars", "kind": "bars",
         "title": "Wind power the central plains grid (SPP) held back, 1 to 15 December",
         "titleLines": 2, "source": src + " Its wind and solar output, January to November, rose 11% from 2025 to 2026.",
         "rows": [{"label": str(y)[2:] if y not in (2014, 2026) else str(y), "value": round(yr[y] / 1e3, 3), "display": f"{yr[y] / 1e3:,.0f}",
                   "tone": "cardinal" if y == 2026 else "mark" if y == 2025 else "ink", "tick": True, "name": str(y)} for y in ys],
         "yMax": 700, "yTicks": [{"v": x, "label": f"{x} thousand MWh" if x == 600 else str(x)} for x in (0, 200, 400, 600)],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "thousand MWh held back:"},
         "holdRow": len(ys) - 1,
         "notes": [{"i": len(ys) - 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: 2.1 times 2025"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q833", "wind_curtailed_mwh": {str(y): yr[y] for y in ys}}})
    cum = {}
    for y in ("2025", "2026"):
        t = 0.0; cum[y] = []
        for i in range(1, 16):
            t += day[f"{y}-12-{i:02d}"]; cum[y].append(round(t / 1e3, 3))
    put({"id": "sppwind_run", "kind": "run",
         "title": "Wind power SPP held back so far this December, day by day, against last December",
         "titleLines": 2, "source": src.replace("1 to 15 December of each year", "1 to 15 December 2025 and 2026, added up day by day"),
         "x": [str(i) for i in range(1, 16)], "xTicks": [{"i": i - 1, "label": f"{i} Dec"} for i in (1, 5, 10, 15)],
         "runYMin": 0, "yMax": 700, "yTicks": [{"v": x, "label": f"{x} thousand MWh" if x == 600 else str(x)} for x in (0, 200, 400, 600)],
         "series": [{"name": "2026", "tone": "cardinal", "values": cum["2026"], "nameI": 9},
                    {"name": "2025", "tone": "ink", "values": cum["2025"], "nameI": 11}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " thousand MWh", "series": 0, "words": "held back, 2026"},
         "holdI": 14,
         "endWords": [f"15 Dec: {cum['2026'][-1]:,.0f} thousand MWh,", f"against {cum['2025'][-1]:,.0f} in 2025"],
         "endAt": {"px": 0.98, "py": 0.86},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q833", "cumulative_thousand_mwh": cum}})


# ---- Y34: ERCOT's West weather zone (q830) -------------------------------------------------------------------------------------------
def westzone():
    f = F["q830"]
    mo = {}; tw = {}
    for r in rows("q830"):
        if r["role"] == "month_change_pct":
            z, m = r["label"].split(" "); mo[(z, int(m))] = float(r["value"])
        elif r["role"] == "twh":
            z, y = r["label"].split(" "); tw[(z, int(y))] = float(r["value"])
    zs = sorted({z for z, _ in tw if z != "system"})
    same("westzone: eight zones and the system, eleven months each", (len(zs), sorted({m for _, m in mo}) == list(range(1, 12))), (8, True))
    for (z, m), x in mo.items():
        check(f"westzone: {z} month {m} as route 1", x, f[f"{z}_m{m:02d}_change_pct"], tol=1e-9)
    ch = {z: 100 * (tw[(z, 2026)] / tw[(z, 2025)] - 1) for z in zs + ["system"]}
    for z in zs + ["system"]:
        check(f"westzone: {z} change as route 1", ch[z], f[f"{z}_change_pct"], tol=1e-9)
    same("westzone: said: West 31% (14.5 against 11.1 TWh), 47% in October and November; Far West 2%; North Central 9.3 TWh the most; ERCOT 4.9%",
         (round(ch["WEST"]), round(tw[("WEST", 2026)], 1), round(tw[("WEST", 2025)], 1), round(mo[("WEST", 10)]), round(mo[("WEST", 11)]), round(ch["FWEST"]),
          max(zs, key=lambda z: tw[(z, 2026)] - tw[(z, 2025)]), round(tw[("NCENT", 2026)] - tw[("NCENT", 2025)], 1), round(ch["system"], 1)),
         (31, 14.5, 11.1, 47, 47, 2, "NCENT", 9.3, 4.9))
    same("westzone: said: the West zone the fastest of the eight", max(zs, key=lambda z: ch[z]), "WEST")
    src = ("Source: ERCOT, hourly native load by weather zone, via ERW (ercot_zone_load_hourly). Electricity used, January to November "
           "(Central time), 2026 against 2025; no weather adjustment.")
    put({"id": "westzone_run", "kind": "run",
         "title": "Electricity used in ERCOT's West and Far West weather zones, each month of 2026 against 2025",
         "titleLines": 2, "source": src,
         "x": MON[:11], "xTicks": [{"i": i, "label": MON[i]} for i in (0, 2, 4, 6, 8, 10)],
         "runYMin": -10, "yMax": 60, "yTicks": [{"v": x, "label": (f"+{x}%" if x > 0 else f"{x}%" if x < 0 else "0") + (" on 2025" if x == 50 else "")} for x in (-10, 0, 25, 50)],
         "series": [{"name": "West", "tone": "cardinal", "values": [round(mo[("WEST", m)], 3) for m in range(1, 12)], "nameI": 6},
                    {"name": "Far West", "tone": "ink", "values": [round(mo[("FWEST", m)], 3) for m in range(1, 12)], "nameI": 5}],
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "%", "series": 0, "words": "West zone,\non 2025"},
         "holdI": 10,
         "endWords": ["January to November: West +31%,", "Far West +2%, all ERCOT +4.9%"],
         "endAt": {"px": 0.62, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q830", "month_change_pct": {z: {str(m): mo[(z, m)] for m in range(1, 12)} for z in ("WEST", "FWEST")}}})
    NM = {"COAST": "Coast", "EAST": "East", "FWEST": "Far West", "NCENT": "North Central", "NORTH": "North", "SCENT": "South Central", "SOUTH": "South", "WEST": "West"}
    od = sorted(zs, key=lambda z: -ch[z])
    put({"id": "westzone_bars", "kind": "bars",
         "title": "Electricity used in ERCOT's eight weather zones, January to November 2026 against 2025",
         "titleLines": 2, "source": src + " North Central (Dallas and Fort Worth) added the most energy, 9.3 TWh.",
         "rows": [{"label": "", "value": round(ch[z], 3), "display": f"{ch[z]:+.0f}%", "tone": "cardinal" if z == "WEST" else "mark" if z == "FWEST" else "ink",
                   "tick": False, "name": NM[z]} for z in od],
         "barYMin": -5, "yMax": 35, "yTicks": [{"v": x, "label": (f"+{x}%" if x > 0 else f"{x}%" if x < 0 else "0") + (" on 2025" if x == 30 else "")} for x in (-5, 0, 10, 20, 30)],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "change on 2025:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 30, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["West"]},
                   {"i": od.index("FWEST"), "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["Far West"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q830", "change_pct": {z: ch[z] for z in od}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    lngprice(); sppwind(); westzone()
    with open(os.path.join(HERE, "specs_check_ar.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
