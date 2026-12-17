"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y59's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBI.json. Nothing else is read.
Round Y59 kept two, both for the trade, in the form the readers' faults left them (round_y59.md):
- Y55 (q1161): in February 2025 Texas's grid came within 4% of its summer peak (80.2 GW against 83.6 GW, 96%), the closest of
  the five winters held (86%, 87%, 91%, 96%, 83%); no trend is claimed.
- Y56 (q1167): America's utilities could cut 32.0 GW from the peak with their own demand response programs in 2025, 3% less than
  in 2015 (32.9 GW), with 29% more customers enrolled (11.7 million against 9.1 million).
No map: Y55's map waits for the grid areas in the map kit; Y56's for every state's figures in both routes. Each has two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bi.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bi.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBI.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def day(iso):
    """'2025-02-20' -> '20 Feb 2025'"""
    d = datetime.date.fromisoformat(iso[:10])
    return f"{d.day} {d.strftime('%b')} {d.year}"


# ---- Y55: Texas's winter peak against its summer peak (q1161) -----------------------------------------------------------
SRC_WP = ("Each grid's highest hour of demand: winter is December of the year before to February, summer June to September; metered demand, "
          "load shed not counted. Source: EIA, Form EIA-930 (Hourly Electric Grid Monitor), the winters of 2022 to 2026, via ERW (eia930_demand_weather).")
GRID = {"ERCO": "ERCOT (Texas)", "PJM": "PJM (mid-Atlantic)", "SWPP": "SPP (central plains)", "MISO": "MISO (Midwest)", "NYIS": "NYISO (New York)",
        "CISO": "CAISO (California)", "ISNE": "ISO-NE (New England)"}
SHORT = {"ERCO": "ERCOT", "PJM": "PJM", "SWPP": "SPP", "MISO": "MISO", "NYIS": "NYISO", "CISO": "CAISO", "ISNE": "ISO-NE"}


def winterpeak():
    f = F["q1161"]
    R = rows("q1161")
    pk, at = {}, {}
    for r in R:
        ba, y, t = r["label"].split(" ")
        s = r["variable"].split("_")[0]
        pk[(ba, y, s)] = float(r["value"]); at[(ba, y, s)] = t
    pairs = sorted({(ba, y) for ba, y, s in pk if (ba, y, "winter") in pk and (ba, y, "summer") in pk})
    shr = {p: 100 * pk[p + ("winter",)] / pk[p + ("summer",)] for p in pairs}
    for p, v in shr.items():
        check(f"winterpeak: {p[0]} {p[1]} share as route 1", v, f[f"winter_over_summer_pct_{p[0]}_{p[1]}"], tol=1e-9)
    same("winterpeak: 33 grid years; New England 3 (2022 to 2024), the six others 5", (len(pairs), sum(1 for b, _ in pairs if b == "ISNE"), sorted({y for _, y in pairs})),
         (f["pairs"], 3, ["2022", "2023", "2024", "2025", "2026"]))
    same("winterpeak: winter above summer in none", sum(1 for v in shr.values() if v > 100), f["winter_above_summer_count"])
    years = ["2022", "2023", "2024", "2025", "2026"]
    e = {y: shr[("ERCO", y)] for y in years}
    same("winterpeak: said: 80.2 GW at 7 am (13:00 UTC) on 20 February 2025, 83.6 GW on 18 August 2025, 96%; 86, 87, 91, 96, 83",
         (half(pk[("ERCO", "2025", "winter")] / 1e3, 1), at[("ERCO", "2025", "winter")], half(pk[("ERCO", "2025", "summer")] / 1e3, 1), at[("ERCO", "2025", "summer")][:10],
          [half(e[y]) for y in years], max(years, key=e.get)),
         (80.2, "2025-02-20T13:00:00Z", 83.6, "2025-08-18", [86.0, 87.0, 91.0, 96.0, 83.0], "2025"))
    brs = [{"label": y, "value": round(e[y], 3), "display": f"{e[y]:.0f}%", "tone": "cardinal" if y == "2025" else "mark", "tick": True,
            "name": f"winter of {y}: {pk[('ERCO', y, 'winter')] / 1e3:.1f} GW on {day(at[('ERCO', y, 'winter')])}, against {pk[('ERCO', y, 'summer')] / 1e3:.1f} GW in summer"}
           for y in years]
    put({"id": "winterpeak_ercot_bars", "kind": "bars",
         "title": "Texas's highest hour of winter, as a share of its highest hour of summer, 2022 to 2026",
         "titleLines": 3, "source": SRC_WP + " The winter of 2026 is December 2025 to February 2026.",
         "rows": brs, "holdRow": years.index("2025"), "yMax": 110, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100%"}],
         "ref": {"v": 100, "label": "as high as the summer's peak"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the summer's peak, ERCOT's winter peak,"},
         "notes": [{"i": years.index("2025"), "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2025: 80.2 GW,", "96% of 83.6 GW"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1161", "ercot_winter_pct_of_summer": e}})
    g25 = {b: shr[(b, "2025")] for b, y in pairs if y == "2025"}
    order = sorted(g25, key=lambda b: (-g25[b], b))
    same("winterpeak grids: said: 2025, six grids: ERCOT 96, PJM 90, SPP 88, MISO 87, NYISO 74, CAISO 68",
         [(SHORT[b], half(g25[b])) for b in order], [("ERCOT", 96.0), ("PJM", 90.0), ("SPP", 88.0), ("MISO", 87.0), ("NYISO", 74.0), ("CAISO", 68.0)])
    brs = [{"label": SHORT[b], "value": round(g25[b], 3), "display": f"{g25[b]:.0f}%", "tone": "cardinal" if b == "ERCO" else "mark", "tick": True,
            "name": f"{GRID[b]}: {pk[(b, '2025', 'winter')] / 1e3:.1f} GW in winter, {pk[(b, '2025', 'summer')] / 1e3:.1f} GW in summer"} for b in order]
    put({"id": "winterpeak_grids_bars", "kind": "bars",
         "title": "Each grid's highest hour of winter 2025, as a share of its highest hour of summer 2025",
         "titleLines": 3, "source": SRC_WP + " New England's summer of 2025 is not held.",
         "rows": brs, "holdRow": 0, "yMax": 110, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100%"}],
         "ref": {"v": 100, "label": "as high as the summer's peak"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the summer's peak, in winter 2025,"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["ERCOT: 96%"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1161", "winter_pct_of_summer_2025": g25}})


# ---- Y56: the utilities' demand response (q1167) ------------------------------------------------------------------------
SRC_DR = ("The utilities' own programs, every utility summed; demand response sold in the grid operators' markets by others is not counted. "
          "Source: EIA, Form EIA-861, demand response programs, peak savings (MW), 2015 to 2025, via ERW (eia861_demand_response).")
STATE = {"FL": "Florida", "AL": "Alabama", "MN": "Minnesota"}


def demandresponse():
    f = F["q1167"]
    R = rows("q1167")
    us = {}
    for r in R:
        if r["entity"] == "eia861_dr:US":
            us[(r["variable"], r["label"])] = float(r["value"])
    years = [str(y) for y in range(2015, 2026)]
    pot = {y: us[("potential_peak_savings_total", y)] for y in years}
    act = {y: us[("actual_peak_savings_total", y)] for y in years}
    cus = {y: us[("customers_enrolled_total", y)] for y in years}
    for y in years:
        check(f"dr: potential {y} as route 1", pot[y], f[f"potential_mw_{y}"], tol=1e-6)
        check(f"dr: actual {y} as route 1", act[y], f[f"actual_mw_{y}"], tol=1e-6)
        check(f"dr: customers {y} as route 1", cus[y], f[f"customers_{y}"], tol=1e-6)
    shr = [100 * act[y] / pot[y] for y in years]
    same("dr: said: 32.0 GW 2025, -3% on 32.9 (2015); the most 35.9 in 2016; cut 13.4 when called; 33% to 45%; customers 11.7 M against 9.1 M, +29%",
         (half(pot["2025"] / 1e3, 1), half(100 * (pot["2025"] / pot["2015"] - 1)), half(pot["2015"] / 1e3, 1), max(years, key=pot.get), half(pot["2016"] / 1e3, 1),
          half(act["2025"] / 1e3, 1), half(min(shr)), half(max(shr)), half(cus["2025"] / 1e6, 1), half(cus["2015"] / 1e6, 1), half(100 * (cus["2025"] / cus["2015"] - 1))),
         (32.0, -3.0, 32.9, "2016", 35.9, 13.4, 33.0, 45.0, 11.7, 9.1, 29.0))
    same("dr: said: the yearly potentials 32.9 35.9 31.5 30.9 31.0 29.5 29.2 30.4 30.5 31.5 32.0", [half(pot[y] / 1e3, 1) for y in years],
         [32.9, 35.9, 31.5, 30.9, 31.0, 29.5, 29.2, 30.4, 30.5, 31.5, 32.0])
    put({"id": "dr_run", "kind": "run",
         "title": "What America's utilities could cut from the peak with demand response, and what they cut when called, 2015 to 2025",
         "titleLines": 3, "source": SRC_DR,
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years) if int(y) % 2 == 1],
         "yMax": 40, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40 GW"}],
         "series": [{"name": "could cut", "tone": "cardinal", "values": [round(pot[y] / 1e3, 4) for y in years]},
                    {"name": "cut when called", "tone": "mark", "values": [round(act[y] / 1e3, 4) for y in years], "nameI": 5}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW the utilities could cut,"},
         "notes": [{"i": 10, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["32.0 GW in 2025,", "32.9 GW in 2015"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1167", "potential_gw": {y: pot[y] / 1e3 for y in years}, "actual_gw": {y: act[y] / 1e3 for y in years}}})
    st = {r["label"]: float(r["value"]) for r in R if r["entity"] != "eia861_dr:US" and r["variable"] == "potential_peak_savings_total"}
    order = sorted(st, key=lambda k: (-st[k], k))[:10]
    for k in order:
        check(f"dr states: {k} as route 1", st[k], f[f"potential_mw_{k}_2025"], tol=1e-6)
    same("dr states: said: Florida 3.3 GW, Alabama 2.3, Minnesota 2.0", [(k, half(st[k] / 1e3, 1)) for k in order[:3]], [("FL", 3.3), ("AL", 2.3), ("MN", 2.0)])
    brs = [{"label": k, "value": round(st[k] / 1e3, 4), "display": f"{st[k] / 1e3:.1f}", "tone": "cardinal" if i == 0 else "mark", "tick": True,
            "name": f"{STATE.get(k, k)}: {st[k] / 1e3:.2f} GW"} for i, k in enumerate(order)]
    put({"id": "dr_states_bars", "kind": "bars",
         "title": "The ten states whose utilities could cut the most from the peak with demand response, 2025",
         "titleLines": 3, "source": SRC_DR,
         "rows": brs, "holdRow": 0, "yMax": 4, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3"}, {"v": 4, "label": "4 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW the state's utilities could cut,"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Florida: 3.3 GW"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1167", "potential_gw_2025": {k: st[k] / 1e3 for k in order}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    winterpeak()
    demandresponse()
    with open(os.path.join(HERE, "specs_check_bi.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
