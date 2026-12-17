"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y74's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/q1463.csv, q1476.csv and q1469.csv, and each figure said in words is checked against answersBX.json.
Nothing else is read. Round Y74 kept three for the trade (round_y74.md), after their faults were checked:
- Y83 (q1463): from 1 to 14 December 2026 SPP curtailed 11.7% of the wind power its turbines could have made (630 GWh curtailed,
  4,753 GWh made), the highest share of any year from 2018, level with 2022's 11.6% and twice 2025's 5.7%; in 2018 it was 1.7%.
- Y84 (q1476): in solar-plus-battery contracts signed from 2022 the battery's adder was a median $8,998 per MW of battery a month,
  44% above the $6,267 of those signed before; the batteries were also larger against their solar plants (0.64 against 0.50).
- Y85 (q1469): average demand grew 10% or more from 2019 to 2025 in 10 of the 71 EIA sub-regions held, and fell in 35; the Grand
  River Dam Authority's area grew 42%, the Omaha Public Power District's 39% and the Dominion Virginia Power zone 32%.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bx.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bx.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBX.json"), encoding="utf-8"))["answers"]}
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


# ---------------- Y83: SPP's December wind curtailment, as a share
SRC_W = ("1 to 14 December, Central days. Curtailed: wind turned down in SPP's own balancing area, from SPP's curtailment reports. Made: "
         "SPP's wind output from EIA's hourly grid data (EIA-930), held from July 2018. The share is curtailed over curtailed and made "
         "summed, the ERW's sum of the two. Source: Southwest Power Pool, VER curtailments, and U.S. EIA, EIA-930, via ERW "
         "(spp_curtailment_daily, eia930_ba_wind_solar_hourly).")


def spp_wind():
    f = F["q1463"]
    cur = collections.defaultdict(float); day = {}; made = {}
    for r in rows("q1463"):
        if r["table"] == "spp_curtailment_daily" and r["entity"] == "spp:SPP":
            cur[r["label"][:4]] += float(r["value"]); day[r["label"]] = float(r["value"])
        elif r["table"] == "eia930_ba_wind_solar_hourly":
            made[r["label"].split()[1]] = float(r["value"])
    ys = [str(y) for y in range(2018, 2027)]
    sh = {}
    for y in ys:
        check(f"spp wind: {y} curtailed from the day rows as route 1", cur[y], f[f"wind_mwh_{y}"], tol=1e-3)
        check(f"spp wind: {y} made from the rows as route 1", made[y], f[f"wind_made_mwh_{y}"], tol=1e-3)
        sh[y] = 100 * cur[y] / (cur[y] + made[y])
        check(f"spp wind: {y} share as route 1", sh[y], f[f"share_pct_{y}"], tol=1e-9)
    same("spp wind: said: 11.7% in 2026, the highest of 2018 to 2026; 2022 11.6%; 2025 5.7%, twice; 2018 1.7%; 630 GWh curtailed, 4,753 GWh made",
         (half(sh["2026"], 1), max(ys, key=sh.get), half(sh["2022"], 1), half(sh["2025"], 1), sh["2026"] >= 2 * sh["2025"], half(sh["2018"], 1),
          half(cur["2026"] / 1000), half(made["2026"] / 1000)),
         (11.7, "2026", 11.6, 5.7, True, 1.7, 630.0, 4753.0))
    brs = [{"label": y, "value": sh[y], "display": f"{half(sh[y], 1):.1f}%", "tone": "cardinal" if y == "2026" else "mark", "tick": True,
            "name": f"1 to 14 December {y}: {cur[y] / 1000:,.0f} GWh curtailed, {made[y] / 1000:,.0f} GWh made"} for y in ys]
    same("spp wind: said: the bars' years and their rounded shares", [(b["label"], b["display"]) for b in brs],
         [("2018", "1.7%"), ("2019", "1.2%"), ("2020", "2.0%"), ("2021", "10.0%"), ("2022", "11.6%"), ("2023", "9.3%"), ("2024", "9.9%"),
          ("2025", "5.7%"), ("2026", "11.7%")])
    put({"id": "spp_wind_curtail_share_bars", "kind": "bars",
         "title": "Share of SPP's wind power that was curtailed, 1 to 14 December, each year from 2018 to 2026",
         "titleLines": 3, "source": SRC_W,
         "rows": brs, "yMax": 15,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15%"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of the wind curtailed,"},
         "notes": [{"i": 8, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["630 GWh curtailed"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1463", "share_pct": sh, "curtailed_mwh": dict(cur), "made_mwh": made}})
    yr3 = ("2022", "2025", "2026")
    run = {y: [] for y in yr3}
    for y in yr3:
        s_ = 0.0
        for d in range(1, 15):
            s_ += day[f"{y}-12-{d:02d}"]; run[y].append(s_ / 1000)
        check(f"spp wind: {y} day by day sums to route 1's total", run[y][-1] * 1000, f[f"wind_mwh_{y}"], tol=1e-3)
    same("spp wind: said: by 14 December 630 GWh in 2026, 534 in 2022, 270 in 2025; 2026 passed 2022's total on the 12th",
         (half(run["2026"][-1]), half(run["2022"][-1]), half(run["2025"][-1]), 1 + min(i for i, v in enumerate(run["2026"]) if v > run["2022"][-1])),
         (630.0, 534.0, 270.0, 12))
    xs = [str(d) for d in range(1, 15)]
    put({"id": "spp_wind_curtail_days_run", "kind": "run",
         "title": "Wind power curtailed by SPP, added up day by day from 1 to 14 December, 2022, 2025 and 2026",
         "titleLines": 3, "source": SRC_W,
         "x": xs, "xTicks": [{"i": i, "label": f"{d} Dec"} for i, d in enumerate(xs) if int(d) in (1, 7, 14)],
         "runYMin": 0, "yMax": 700,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400"}, {"v": 600, "label": "600 GWh"}],
         "series": [{"name": "2025", "tone": "mark", "values": run["2025"], "nameI": 13},
                    {"name": "2022", "tone": "ink", "values": run["2022"], "nameI": 13},
                    {"name": "2026", "tone": "cardinal", "values": run["2026"], "nameI": 13}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": " GWh", "series": 2, "words": "curtailed in 2026,"},
         "notes": [{"i": 13, "dx": -8, "dy": -10, "tone": "cardinal", "series": 2, "anchor": "right", "text": ["11.7% of the wind"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1463", "cumulative_gwh": run}})


# ---------------- Y84: the battery's adder in solar-plus-battery contracts
SRC_B = ("The battery's adder to the contract price, levelized, in 2024 dollars, the median of the contracts signed each year; the count "
         "of contracts is in each bar's name. Source: Lawrence Berkeley National Laboratory, Utility-Scale Solar, 2025 Data Update, "
         "PV+Battery Hybrid PPA Price sheet, via ERW (lbnl_hybrid_ppa_prices).")


def hybrid():
    f = F["q1476"]
    mm = collections.defaultdict(list); ra = collections.defaultdict(list); pv = collections.defaultdict(list)
    for r in rows("q1476"):
        y = r["ts_utc"][:4]
        if r["variable"] == "bess_adder_usd_mw_month":
            mm[y].append(float(r["value"]))
        elif r["variable"] == "bess_pv_ratio":
            ra[y].append(float(r["value"]))
        elif r["variable"] == "bess_adder_usd_mwh_pv":
            pv[y].append(float(r["value"]))
    ys = [str(y) for y in range(2019, 2026)]
    for y in ys:
        check(f"hybrid: {y} median per MW a month as route 1", statistics.median(mm[y]), f[f"median_mw_month_y{y}"], tol=1e-6)
        check(f"hybrid: {y} median per MWh of solar as route 1", statistics.median(pv[y]), f[f"median_y{y}"], tol=1e-6)
        check(f"hybrid: {y} contracts as route 1", len(pv[y]), f[f"n_y{y}"])
    bef = [v for y, vs in mm.items() if y < "2022" for v in vs]; aft = [v for y, vs in mm.items() if y >= "2022" for v in vs]
    rb = [v for y, vs in ra.items() if y < "2022" for v in vs]; rf = [v for y, vs in ra.items() if y >= "2022" for v in vs]
    same("hybrid: said: $8,998 from 2022 against $6,267 before, 44% above; 22 and 53 contracts; ratio 0.64 against 0.50; per MWh of solar $31.82 against $14.78",
         (half(statistics.median(aft)), half(statistics.median(bef)), half(100 * (statistics.median(aft) / statistics.median(bef) - 1)), len(aft), len(bef),
          half(statistics.median(rf), 2), half(statistics.median(rb), 2), half(f["median_from2022"], 2), half(f["median_before2022"], 2)),
         (8998.0, 6267.0, 44.0, 22, 53, 0.64, 0.5, 31.82, 14.78))
    brs = [{"label": y, "value": statistics.median(mm[y]), "display": f"${half(statistics.median(mm[y])):,.0f}", "tone": "cardinal" if y >= "2022" else "mark",
            "tick": True, "name": f"Signed in {y}: {len(mm[y])} contracts, median battery-to-solar ratio {statistics.median(ra[y]):.2f}"} for y in ys]
    same("hybrid: said: the bars' years, medians and counts", [(b["label"], b["display"], len(mm[b["label"]])) for b in brs],
         [("2019", "$5,659", 11), ("2020", "$6,493", 18), ("2021", "$6,411", 18), ("2022", "$7,704", 9), ("2023", "$9,042", 5), ("2024", "$10,397", 4),
          ("2025", "$11,226", 4)])
    put({"id": "hybrid_adder_mw_month_bars", "kind": "bars",
         "title": "What the battery adds to solar-plus-battery contracts, per MW of battery a month, by the year signed, 2019 to 2025",
         "titleLines": 3, "source": SRC_B,
         "rows": brs, "yMax": 12000,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 4000, "label": "4,000"}, {"v": 8000, "label": "8,000"}, {"v": 12000, "label": "$12,000"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "per MW of battery a month,"},
         "notes": [{"i": 6, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["4 contracts"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1476", "median_usd_mw_month": {y: statistics.median(mm[y]) for y in ys}, "contracts": {y: len(mm[y]) for y in ys}}})
    i_pv = [100 * statistics.median(pv[y]) / statistics.median(pv["2019"]) for y in ys]
    i_mm = [100 * statistics.median(mm[y]) / statistics.median(mm["2019"]) for y in ys]
    same("hybrid: said: by 2025 the adder per MWh of solar at 343 and per MW of battery a month at 198 (2019 = 100)",
         (half(i_pv[-1]), half(i_mm[-1])), (343.0, 198.0))
    put({"id": "hybrid_adder_index_run", "kind": "run",
         "title": "The battery's adder in solar-plus-battery contracts per MWh of solar and per MW of battery, by the year signed, 2019 = 100",
         "titleLines": 3, "source": "Each line is the median of the contracts signed that year over 2019's median, times 100. " + SRC_B,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 400,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "100"}, {"v": 200, "label": "200"}, {"v": 300, "label": "300"}, {"v": 400, "label": "400, 2019 = 100"}],
         "series": [{"name": "Per MW of battery a month", "tone": "ink", "values": i_mm, "nameI": 3},
                    {"name": "Per MWh of solar", "tone": "cardinal", "values": i_pv, "nameI": 5}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "per MWh of solar, 2019 = 100,"},
         "notes": [{"i": 6, "dx": -8, "dy": -10, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["bigger batteries"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1476", "index_pv": dict(zip(ys, i_pv)), "index_mw_month": dict(zip(ys, i_mm))}})


# ---------------- Y85: where demand grew
SRC_D = ("Average demand over the hours EIA gives in each year, MW; weather is not removed. Sub-regions are EIA's, with EIA's names; "
         "71 hold both 2019 and 2025. Source: U.S. EIA, Hourly Electric Grid Monitor (EIA-930), demand by subregion, via ERW "
         "(subregion_demand_growth).")


def subregions():
    f = F["q1469"]
    av = {}; nm = {}
    for r in rows("q1469"):
        av[(r["entity"], r["ts_utc"][:4])] = float(r["value"]); nm[r["entity"]] = r["role"].split(": average demand")[0]
    ents = sorted({e for (e, y) in av if (e, "2019") in av and (e, "2025") in av})
    gr = {e: 100 * (av[(e, "2025")] / av[(e, "2019")] - 1) for e in ents}
    od = sorted(gr, key=lambda k: (-gr[k], k))
    for i in range(10):
        same(f"subregions: rank {i + 1} as route 1", od[i], f[f"rank{i + 1}"])
        check(f"subregions: rank {i + 1} growth as route 1", gr[od[i]], f[f"rank{i + 1}_pct"], tol=1e-9)
    same("subregions: said: 71 held, 10 grew 10% or more, 35 fell; GRDA 42% (673 to 958 MW), OPPD 39% (1,360 to 1,894), DOM 32% (11.7 to 15.4 GW)",
         (len(ents), len([e for e in ents if gr[e] >= 10]), len([e for e in ents if gr[e] < 0]), half(gr[od[0]]), half(av[(od[0], "2019")]), half(av[(od[0], "2025")]),
          half(gr[od[1]]), half(av[(od[1], "2019")]), half(av[(od[1], "2025")]), half(gr[od[2]]), half(av[(od[2], "2019")] / 1000, 1), half(av[(od[2], "2025")] / 1000, 1)),
         (71, 10, 35, 42.0, 673.0, 958.0, 39.0, 1360.0, 1894.0, 32.0, 11.7, 15.4))
    brs = [{"label": e.split(":")[2], "value": gr[e], "display": f"{half(gr[e]):.0f}%", "tone": "cardinal" if i < 3 else "mark", "tick": True,
            "name": f"{nm[e]}: {av[(e, '2019')]:,.0f} MW in 2019, {av[(e, '2025')]:,.0f} MW in 2025"} for i, e in enumerate(od[:10])]
    same("subregions: said: the bars' codes and rounded growth", [(b["label"], b["display"]) for b in brs],
         [("GRDA", "42%"), ("OPPD", "39%"), ("DOM", "32%"), ("OKGE", "20%"), ("NPPD", "17%"), ("WAUE", "16%"), ("RECO", "14%"), ("PNM", "13%"), ("SPS", "11%"),
          ("EKPC", "11%")])
    put({"id": "subregion_growth_bars", "kind": "bars",
         "title": "The ten EIA grid sub-regions where average demand grew the most from 2019 to 2025",
         "titleLines": 3, "source": "Bars are labelled with EIA's codes; each bar's name gives EIA's name. " + SRC_D,
         "rows": brs, "yMax": 45,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 15, "label": "15"}, {"v": 30, "label": "30"}, {"v": 45, "label": "45%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "growth in average demand,"},
         "notes": [{"i": 2, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["Dominion: 15.4 GW"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1469", "growth_pct": {e: gr[e] for e in od[:10]}, "names": {e: nm[e] for e in od[:10]}}})
    ys = [str(y) for y in range(2019, 2026)]
    top = od[:3]
    idx = {e: [100 * av[(e, y)] / av[(e, "2019")] for y in ys] for e in top}
    for e in top:
        for y in ys[1:-1]:
            check(f"subregions: {e} {y} as route 1", av[(e, y)], f[f"top{top.index(e) + 1}_mw_{y}"], tol=1e-6)
    short = {"eia930_subba:SWPP:GRDA": "Grand River Dam Authority", "eia930_subba:SWPP:OPPD": "Omaha Public Power District", "eia930_subba:PJM:DOM": "Dominion zone"}
    same("subregions: said: the run's three names are EIA's, shortened", [nm[e].startswith(short[e].split(" zone")[0]) for e in top], [True, True, True])
    put({"id": "subregion_growth_run", "kind": "run",
         "title": "Average demand in the three EIA grid sub-regions that grew the most, each year from 2019 to 2025, 2019 = 100",
         "titleLines": 3, "source": "Each line is the year's average demand over 2019's, times 100. " + SRC_D,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 80, "yMax": 150,
         "yTicks": [{"v": 80, "label": "80"}, {"v": 100, "label": "100"}, {"v": 125, "label": "125"}, {"v": 150, "label": "150, 2019 = 100"}],
         "series": [{"name": short[top[2]], "tone": "ink", "values": idx[top[2]], "nameI": 3},
                    {"name": short[top[1]], "tone": "mark", "values": idx[top[1]], "nameI": 4},
                    {"name": short[top[0]], "tone": "cardinal", "values": idx[top[0]], "nameI": 5}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 2, "words": "Grand River Dam Authority, 2019 = 100,"},
         "notes": [{"i": 6, "dx": -8, "dy": -10, "tone": "cardinal", "series": 2, "anchor": "right", "text": ["+42%"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1469", "index": {e: dict(zip(ys, idx[e])) for e in top}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    spp_wind(); hybrid(); subregions()
    with open(os.path.join(HERE, "specs_check_bx.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
