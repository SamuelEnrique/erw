"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y43's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAS.json. Nothing else is read.
Round Y43 kept two, both for the trade, in the form the readers' faults left them (round_y43.md):
- Y35 (q852): ERCOT's wholesale real-time price in its West, North and South load zones was about half on 1 to 12 December 2026
  what it was on the same days of 2025, the medians down about 40%, December 2025's spikes above $100 nearly gone; Houston down a
  fifth. A wholesale price, not a bill.
- Y36 (q853): gas is the largest kind among the requests to connect to ERCOT made from 1 January to 14 December 2026 and still in
  its queue, 46.3 GW, against 23.4 GW of 2025's (survivors to date); batteries and solar fell. A request is not a plant.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_as.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_as.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAS.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ZN = {"LZ_WEST": "West", "LZ_NORTH": "North", "LZ_SOUTH": "South", "LZ_HOUSTON": "Houston"}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y35: Texas's wholesale real-time prices, 1 to 12 December (q852) --------------------------------------------------------------
def texprice():
    f = F["q852"]
    mean = {}; med = {}; day = {}
    for r in rows("q852"):
        if r["role"] == "mean":
            z, y = r["label"].split(" "); mean[(z, y)] = float(r["value"])
        elif r["role"] == "median":
            z, y = r["label"].split(" "); med[(z, y)] = float(r["value"])
        elif r["role"] == "day":
            z, d = r["label"].split(" "); day[(z, d)] = float(r["value"])
    zs = ["LZ_WEST", "LZ_NORTH", "LZ_SOUTH", "LZ_HOUSTON"]
    same("texprice: four zones, two years, means and medians", (sorted({z for z, _ in mean}) == sorted(zs), len(mean), len(med)), (True, 8, 8))
    for (z, y), x in mean.items():
        check(f"texprice: {z} {y} mean as route 1", x, f[f"{z}_mean_{y}"], tol=1e-9)
        check(f"texprice: {z} {y} median as route 1", med[(z, y)], f[f"{z}_median_{y}"], tol=1e-9)
    for (z, d), x in day.items():
        check(f"texprice: {z} {d} as route 1", x, f[f"{z}_day_{d}"], tol=1e-9)
    same("texprice: each zone holds 1 to 12 December, both years", all(sorted(d[8:] for zz, d in day if zz == z and d[:4] == y) == [f"{i:02d}" for i in range(1, 13)] for z in zs for y in ("2025", "2026")), True)
    same("texprice: said: West $26.37 against $55.32 (52% less); North and South about half; Houston a fifth less, $30.60",
         (round(mean[("LZ_WEST", "2026")], 2), round(mean[("LZ_WEST", "2025")], 2), round(100 * (1 - mean[("LZ_WEST", "2026")] / mean[("LZ_WEST", "2025")])),
          round(100 * (1 - mean[("LZ_NORTH", "2026")] / mean[("LZ_NORTH", "2025")])), round(100 * (1 - mean[("LZ_SOUTH", "2026")] / mean[("LZ_SOUTH", "2025")])),
          round(100 * (1 - mean[("LZ_HOUSTON", "2026")] / mean[("LZ_HOUSTON", "2025")])), round(mean[("LZ_HOUSTON", "2026")], 2)),
         (26.37, 55.32, 52, 50, 52, 20, 30.6))
    same("texprice: said: the medians fell about 40% in West, North and South (42, 42, 48)",
         tuple(round(100 * (1 - med[(z, "2026")] / med[(z, "2025")])) for z in ("LZ_WEST", "LZ_NORTH", "LZ_SOUTH")), (42, 42, 48))
    same("texprice: said: quarter-hours above $100 in the West, 100 in 2025 and 7 in 2026", (f["LZ_WEST_above100_2025"], f["LZ_WEST_above100_2026"]), (100, 7))
    src = ("Source: ERCOT, real-time settlement point prices by load zone, via ERW (ercot_zone_prices_history). Wholesale prices, not bills; "
           "every 15 minutes, 1 to 12 December (Central time), 2025 and 2026.")
    put({"id": "texprice_bars", "kind": "bars",
         "title": "Average wholesale price of power in real time in four Texas load zones, 1 to 12 December",
         "titleLines": 2, "source": src,
         "rows": [{"label": "", "value": round(mean[(z, y)], 3), "display": f"${mean[(z, y)]:.0f}", "tone": "cardinal" if y == "2026" else "mark", "tick": False,
                   "name": f"{ZN[z]}, {y}"} for z in zs for y in ("2025", "2026")],
         "yMax": 60, "yTicks": [{"v": x, "label": ("$" + str(x) + " per MWh") if x == 60 else "$" + str(x)} for x in (0, 20, 40, 60)],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "per MWh, average:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["West: about half"]},
                   {"i": 7, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["Houston: a fifth less"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q852", "mean": {f"{z} {y}": mean[(z, y)] for z in zs for y in ("2025", "2026")},
                   "median": {f"{z} {y}": med[(z, y)] for z in zs for y in ("2025", "2026")}}})
    w = {y: [round(day[("LZ_WEST", f"{y}-12-{i:02d}")], 3) for i in range(1, 13)] for y in ("2025", "2026")}
    put({"id": "texprice_run", "kind": "run",
         "title": "Average wholesale price of power in real time in Texas's West load zone, each day of 1 to 12 December",
         "titleLines": 2, "source": src.replace("by load zone", "by load zone (West)"),
         "x": [str(i) for i in range(1, 13)], "xTicks": [{"i": i - 1, "label": f"{i} Dec"} for i in (1, 4, 8, 12)],
         "runYMin": 0, "yMax": max(130, 10 * (int(max(w["2025"] + w["2026"]) / 10) + 2)),
         "yTicks": [{"v": x, "label": ("$" + str(x) + " per MWh") if x == 100 else "$" + str(x)} for x in (0, 50, 100)],
         "series": [{"name": "2026", "tone": "cardinal", "values": w["2026"], "nameI": 9},
                    {"name": "2025", "tone": "ink", "values": w["2025"], "nameI": 3}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "West zone,\nper MWh, 2026"},
         "holdI": 11,
         "endWords": [f"1 to 12 Dec: ${mean[('LZ_WEST', '2026')]:.2f} on average,", f"against ${mean[('LZ_WEST', '2025')]:.2f} in 2025"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q852", "west_day_mean": w}})


# ---- Y36: what asked to connect to ERCOT in 2026 (q853) ------------------------------------------------------------------------------
def ercotq():
    f = F["q853"]
    yr = {}; mo = {}
    for r in rows("q853"):
        if r["role"] == "kind_mw":
            k, y = r["label"].split(" "); yr[(k, y)] = float(r["value"])
        elif r["role"] == "kind_month":
            k, m = r["label"].split(" "); mo[(k, m)] = float(r["value"])
    ks = ["gas", "battery", "solar", "wind"]
    for k in ks:
        for y in ("2025", "2026"):
            check(f"ercotq: {k} {y} as route 1", yr[(k, y)], f[f"{k}_mw_{y}"], tol=1e-6)
            check(f"ercotq: {k} {y} months add up to the year", sum(mo[(k, f'{y}-{m:02d}')] for m in range(1, 13)), yr[(k, y)], tol=1e-6)
    same("ercotq: said: gas 46.3 GW against 23.4; batteries 31.8 to 16.7; solar 28.4 to 22.7; wind 12.6 to 7.9; gas the largest of 2026",
         tuple(round(yr[(k, y)] / 1e3, 1) for k in ks for y in ("2025", "2026")) + (max(ks + ["other"], key=lambda k: yr[(k, "2026")]),),
         (23.4, 46.3, 31.8, 16.7, 28.4, 22.7, 12.6, 7.9, "gas"))
    src = ("Source: ERCOT, generation interconnection queue as read on 14 December 2026, via ERW (ercot_interconnection_queue). Requests dated "
           "1 January to 14 December of each year and still in the queue (active or completed); withdrawn requests are not in the list. A request is not a plant.")
    NM = {"gas": "Gas", "battery": "Batteries", "solar": "Solar", "wind": "Wind"}
    put({"id": "ercotq_bars", "kind": "bars",
         "title": "Power plants asking to connect to Texas's grid (ERCOT), by kind, requests of 2025 and of 2026",
         "titleLines": 2, "source": src,
         "rows": [{"label": "", "value": round(yr[(k, y)] / 1e3, 3), "display": f"{yr[(k, y)] / 1e3:.1f}", "tone": "cardinal" if y == "2026" else "mark", "tick": False,
                   "name": f"{NM[k]}, {y}"} for k in ks for y in ("2025", "2026")],
         "yMax": 50, "yTicks": [{"v": x, "label": f"{x} GW" if x == 40 else str(x)} for x in (0, 20, 40)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "requested:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["Gas: twice 2025's"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q853", "gw": {f"{k} {y}": yr[(k, y)] / 1e3 for k in ks for y in ("2025", "2026")}}})
    cum = {}
    for y in ("2025", "2026"):
        t = 0.0; cum[y] = []
        for m in range(1, 13):
            t += mo[("gas", f"{y}-{m:02d}")]; cum[y].append(round(t / 1e3, 3))
    same("ercotq: the running totals end at the years' totals", (round(cum["2025"][-1], 1), round(cum["2026"][-1], 1)), (23.4, 46.3))
    put({"id": "ercotq_run", "kind": "run",
         "title": "Gas power plants asking to connect to Texas's grid (ERCOT), added up month by month, requests of 2026 against 2025",
         "titleLines": 2, "source": src,
         "x": MON, "xTicks": [{"i": i, "label": MON[i]} for i in (0, 3, 6, 9, 11)],
         "runYMin": 0, "yMax": 50, "yTicks": [{"v": x, "label": f"{x} GW" if x == 40 else str(x)} for x in (0, 20, 40)],
         "series": [{"name": "2026", "tone": "cardinal", "values": cum["2026"], "nameI": 7},
                    {"name": "2025", "tone": "ink", "values": cum["2025"], "nameI": 9}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "gas requested,\n2026 so far"},
         "holdI": 11,
         "endWords": [f"To 14 Dec: {cum['2026'][-1]:.1f} GW of gas,", f"against {cum['2025'][-1]:.1f} GW in 2025"],
         "endAt": {"px": 0.02, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q853", "gas_cumulative_gw": cum}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    texprice(); ercotq()
    with open(os.path.join(HERE, "specs_check_as.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
