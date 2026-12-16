"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y41's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAQ.json. Nothing else is read.
Round Y41 kept two, both for the trade, both in the form the readers' faults left them (round_y41.md):
- Y30 (q807): Texas's evening price spikes have nearly gone (236 intervals at or above 1,000 USD/MWh in 2023, 4 in 2026), but its
  typical evening premium has not (by the median, 8.95 USD/MWh in 2026 against 7.05 in 2023).
- Y31 (q819): ERCOT's December 2025 report counts its operating batteries at 98% of nameplate for the winter peak of 2026/27,
  against 93% for its operating gas units.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_aq.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_aq.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAQ.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y30: Texas's evening spikes and its typical evening premium (q807) -------------------------------------------------------------
def spikes():
    f = F["q807"]
    mean = {}; med = {}; nsc = {}
    for r in rows("q807"):
        y = int(r["label"])
        if r["role"] == "ytd_extra":
            mean[y] = float(r["value"])
        elif r["role"] == "ytd_median_extra":
            med[y] = float(r["value"])
        elif r["role"] == "ytd_n_scarcity":
            nsc[y] = int(float(r["value"]))
    ys = sorted(mean)
    same("spikes: years 2015 to 2026, the three measures each year", (ys[0], ys[-1], sorted(med) == ys, sorted(nsc) == ys), (2015, 2026, True, True))
    for y in ys:
        check(f"spikes: mean premium {y} as route 1", mean[y], f[f"ytd_extra_{y}"], tol=1e-9)
        check(f"spikes: median premium {y} as route 1", med[y], f[f"ytd_median_extra_{y}"], tol=1e-9)
        check(f"spikes: intervals at or above 1,000 {y} as route 1", nsc[y], f[f"ytd_n_scarcity_{y}"], tol=0)
    same("spikes: said: by the mean $82.69 in 2023, the most, and $13.36 in 2026; by the median $7.05 in 2023 and $8.95 in 2026",
         (round(mean[2023], 2), max(ys, key=lambda y: mean[y]), round(mean[2026], 2), round(med[2023], 2), round(med[2026], 2)),
         (82.69, 2023, 13.36, 7.05, 8.95))
    same("spikes: said: 236 intervals at or above $1,000 in 2023, 4 in 2026; 2021 the most (Uri), 645",
         (nsc[2023], nsc[2026], max(ys, key=lambda y: nsc[y]), nsc[2021]), (236, 4, 2021, 645))
    same("spikes: said: the median premium in 2026 above 2023's and 2024's, below 2025's", (med[2026] > med[2023], med[2026] > med[2024], med[2026] < med[2025]),
         (True, True, True))
    src = ("Source: ERCOT real-time settlement point prices, hub average, via ERW (ercot_peak_premium_annual, peak premium method). "
           "4 to 9 pm (local) against all hours, 1 January to 14 December of each year.")
    put({"id": "spikes_run", "kind": "run",
         "title": "Extra price of Texas's evening power over the average hour, January to mid-December",
         "titleLines": 2, "source": src + " Mean and median of the 15-minute prices.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y % 2 == 1 or y == 2026],
         "runYMin": 0, "yMax": 90, "yTicks": [{"v": v, "label": ("$" + str(v) + " per MWh") if v == 80 else "$" + str(v)} for v in (0, 20, 40, 60, 80)],
         "series": [{"name": "by the mean", "tone": "cardinal", "values": [round(mean[y], 2) for y in ys], "nameI": ys.index(2022)},
                    {"name": "by the median hour", "tone": "ink", "values": [round(med[y], 2) for y in ys], "nameI": ys.index(2019)}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "evening extra,\nby the mean"},
         "holdI": ys.index(2023),
         "notes": [{"i": ys.index(2023), "text": ["2023: spikes"], "dx": 0, "dy": -24, "anchor": "center", "tone": "cardinal", "series": 0}],
         "endWords": [f"2026: mean ${mean[2026]:.2f},", f"median ${med[2026]:.2f}"],
         "endAt": {"px": 0.98, "py": 0.70},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q807", "mean_extra": {str(y): mean[y] for y in ys}, "median_extra": {str(y): med[y] for y in ys}}})
    yb = [y for y in ys if y >= 2018]
    put({"id": "spikes_bars", "kind": "bars",
         "title": "Fifteen-minute prices of $1,000 per MWh or more in Texas, January to mid-December",
         "titleLines": 2, "source": src.replace(" 4 to 9 pm (local) against all hours,", "") + " Every interval of the year, ERCOT's hub average.",
         "rows": [{"label": str(y), "value": nsc[y], "display": str(nsc[y]), "tone": "cardinal" if y in (2023, 2026) else "ink", "tick": True, "name": str(y)} for y in yb],
         "yMax": 700, "yTicks": [{"v": v, "label": f"{v} intervals" if v == 600 else str(v)} for v in (0, 200, 400, 600)],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "intervals at $1,000 or more:"},
         "holdRow": yb.index(2026),
         "notes": [{"i": yb.index(2021), "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["Winter Storm Uri"]},
                   {"i": yb.index(2026), "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2026: 4"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q807", "intervals_at_or_above_1000": {str(y): nsc[y] for y in yb}}})


# ---- Y31: what ERCOT counts of its batteries and gas for the winter peak (q819) -----------------------------------------------------
def accredit():
    f = F["q819"]
    inst = {}; wint = {}; sea = {}
    for r in rows("q819"):
        if r["role"] == "installed":
            inst[tuple(r["label"].split(" "))] = float(r["value"])
        elif r["role"] == "winter_counted":
            wint[tuple(r["label"].split(" "))] = float(r["value"])
        elif r["role"] == "winter_by_season":
            fu, y = r["label"].split(" "); sea[(fu, int(y.split("/")[0]))] = float(r["value"])
    keys = [("STORAGE", "operating"), ("GAS", "operating"), ("STORAGE", "planned"), ("GAS", "planned")]
    pct = {}
    for k in keys:
        check(f"accredit: {k} installed as route 1", inst[k], f[f"{k[0].lower()}_{k[1]}_installed_mw"], tol=1e-6)
        check(f"accredit: {k} counted as route 1", wint[k], f[f"{k[0].lower()}_{k[1]}_winter_mw"], tol=1e-6)
        pct[k] = 100 * wint[k] / inst[k]
    same("accredit: said: operating batteries 98% (15,333 of 15,593 MW), operating gas 93% (53,663 of 57,828); planned 38% and 34%",
         (round(pct[keys[0]]), round(wint[keys[0]]), round(inst[keys[0]]), round(pct[keys[1]]), round(wint[keys[1]]), round(inst[keys[1]]),
          round(pct[keys[2]]), round(pct[keys[3]])), (98, 15333, 15593, 93, 53663, 57828, 38, 34))
    ys = list(range(2026, 2031))
    for y in ys:
        for fu in ("STORAGE", "GAS"):
            check(f"accredit: {fu} winter {y}/{y + 1} as route 1", sea[(fu, y)], f[f"{fu.lower()}_winter_{y}_{y + 1}_mw"], tol=1e-6)
    same("accredit: said: batteries 24.2 GW for 2026/27, 38.3 GW by 2029/30; gas 54.8 GW to 56.9 GW",
         (round(sea[("STORAGE", 2026)] / 1e3, 1), round(sea[("STORAGE", 2029)] / 1e3, 1), round(sea[("GAS", 2026)] / 1e3, 1), round(max(sea[("GAS", y)] for y in ys) / 1e3, 1)),
         (24.2, 38.3, 54.8, 56.9))
    src = ("Source: ERCOT, Capacity, Demand and Reserves report of December 2025 (the newest the ERW holds), unit details, via ERW "
           "(ercot_cdr_units). The capability ERCOT counts for each winter's peak, against each unit's installed MW.")
    nm = {("STORAGE", "operating"): "Batteries in operation", ("GAS", "operating"): "Gas plants in operation",
          ("STORAGE", "planned"): "Batteries planned", ("GAS", "planned"): "Gas plants planned"}
    put({"id": "accredit_bars", "kind": "bars",
         "title": "Share of installed capacity ERCOT counts for the winter peak of 2026/27",
         "titleLines": 2, "source": src + " Planned units count only where ERCOT expects them in service by then.",
         "rows": [{"label": "", "value": round(pct[k], 2), "display": f"{pct[k]:.0f}%", "tone": "cardinal" if k == keys[0] else "ink" if k[1] == "operating" else "mark",
                   "tick": False, "name": nm[k]} for k in keys],
         "yMax": 110, "yTicks": [{"v": v, "label": f"{v}%" if v == 100 else str(v)} for v in (0, 25, 50, 75, 100)],
         "ref": {"v": 100, "label": "the full nameplate"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "counted for the winter peak:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 30, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["batteries in operation"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q819", "counted_pct": {nm[k]: pct[k] for k in keys}}})
    put({"id": "accredit_run", "kind": "run",
         "title": "Batteries and gas ERCOT counts for each winter's peak, in its December 2025 report",
         "titleLines": 2, "source": src,
         "x": [f"{y}/{str(y + 1)[2:]}" for y in ys], "xTicks": [{"i": i, "label": f"{y}/{str(y + 1)[2:]}"} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 60, "yTicks": [{"v": v, "label": f"{v} GW" if v == 60 else str(v)} for v in (0, 20, 40, 60)],
         "series": [{"name": "Gas", "tone": "ink", "values": [round(sea[("GAS", y)] / 1e3, 2) for y in ys], "nameI": 1},
                    {"name": "Batteries", "tone": "cardinal", "values": [round(sea[("STORAGE", y)] / 1e3, 2) for y in ys], "nameI": 1}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 1, "words": "batteries counted"},
         "holdI": 0,
         "endWords": [f"Operating batteries counted at {pct[keys[0]]:.0f}%,", f"operating gas at {pct[keys[1]]:.0f}%"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q819", "gw_counted": {fu: {str(y): sea[(fu, y)] / 1e3 for y in ys} for fu in ("STORAGE", "GAS")}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    spikes(); accredit()
    with open(os.path.join(HERE, "specs_check_aq.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
