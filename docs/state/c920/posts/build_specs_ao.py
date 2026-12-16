"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y39's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAO.json. Nothing else is read.
Round Y39 kept three, all for the trade (round_y39.md):
- Y27 (q763): in Elliott, MISO sent TVA 0.92 million MWh net, more than in the same days of any other year held (mean 0.43).
- Y28 (q768): summed over 2025, EIA-930 counts 10.5% less generation in ERCOT than EIA-923 does.
- Y29 (q777): Waterford 3 has reported no day at full power since 16 March 2024; below full power on all 365 days of 2025.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ao.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ao.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAO.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y27: Elliott, MISO to TVA (q763) ----------------------------------------------------------------------------------------------
def ties():
    f = F["q763"]
    year = {}; rank = {}; other = {}; uri = {}
    for r in rows("q763"):
        if r["variable"] == "interchange_mwh_window_by_year":
            ev, y = r["label"].rsplit(" ", 1)
            (year if ev == "elliott_2022" else uri)[int(y)] = float(r["value"]) / 1e6
            assert r["entity"] == ("eia930:MISO-TVA" if ev == "elliott_2022" else "eia930:MISO-PJM"), r
        elif r["role"] == "elliott_2022_rank":
            rank[int(r["label"].rsplit(" ", 1)[1])] = (r["entity"].split(":")[1], float(r["value"]) / 1e6)
        elif r["role"] == "elliott_2022_rank_other":
            other[int(r["label"].rsplit(" ", 1)[1])] = float(r["value"]) / 1e6
    ys = sorted(year)
    same("ties: Elliott's top pair held 2018 to 2025, eight years", (ys[0], ys[-1], len(ys)), (2018, 2025, 8))
    for y in ys:
        check(f"ties: MISO to TVA {y} as route 1", year[y] * 1e6, f[f"top_year_{y}_mwh_elliott_2022"], tol=1e-6)
    for i in range(1, 6):
        same(f"ties: rank {i} pair as route 1", rank[i][0], f[f"rank{i}_elliott_2022"])
        check(f"ties: rank {i} MWh as route 1", rank[i][1] * 1e6, f[f"rank{i}_mwh_elliott_2022"], tol=1e-6)
        check(f"ties: rank {i} other years' mean as route 1", other[i] * 1e6, f[f"rank{i}_other_mean_mwh_elliott_2022"], tol=1e-6)
    rest = [year[y] for y in ys if y != 2022]
    same("ties: said: 0.92 million in 2022, the most of the eight years; the others 0.22 to 0.58, a mean of 0.43; 60% above the next",
         (round(year[2022], 2), max(ys, key=lambda y: year[y]), round(min(rest), 2), round(max(rest), 2), round(statistics.mean(rest), 2),
          round(100 * (year[2022] / max(rest) - 1))),
         (0.92, 2022, 0.22, 0.58, 0.43, 60))
    same("ties: said: the top pair is MISO-TVA, and of the five only MISO-PJM carried less than its usual",
         (rank[1][0], [rank[i][0] for i in range(1, 6) if rank[i][1] < other[i]]), ("MISO-TVA", ["MISO-PJM"]))
    same("ties: the Uri check holds (2023 within 15% of 2021): why the post drops Uri",
         (round(uri[2021], 2), round(uri[2023], 2), uri[2023] / uri[2021] > 0.85), (2.92, 2.57, True))
    src = ("Source: EIA's Hourly Electric Grid Monitor (Form EIA-930) via ERW (interchange_event_pairs). Net interchange between the two "
           "balancing authorities summed over the event's window, 19 to 30 December, the same calendar hours each year.")
    put({"id": "ties_run", "kind": "run",
         "title": "Power MISO sent TVA from 19 to 30 December, each year",
         "titleLines": 2, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 1.0, "yTicks": [{"v": v, "label": (f"{v:.2f}".rstrip("0").rstrip(".") + (" million MWh" if v == 1.0 else ""))} for v in (0, 0.25, 0.5, 0.75, 1.0)],
         "series": [{"name": "MISO to TVA", "tone": "cardinal", "values": [round(year[y], 4) for y in ys], "nameI": 1}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": " million MWh", "series": 0, "words": "MISO to TVA, net"},
         "holdI": ys.index(2022),
         "notes": [{"i": ys.index(2022), "text": ["2022: Winter Storm Elliott"], "dx": 0, "dy": -24, "anchor": "center", "tone": "cardinal", "series": 0}],
         "endWords": [f"Other years: {min(rest):.2f} to {max(rest):.2f},", f"a mean of {statistics.mean(rest):.2f}"],
         "endAt": {"px": 0.98, "py": 0.86},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q763", "miso_to_tva_million_mwh": {str(y): year[y] for y in ys}}})
    lab = {p: p.replace("-", " and ") for p, _ in rank.values()}
    bars = []
    for i in range(1, 6):
        p, v = rank[i]
        bars.append({"label": "", "value": round(v, 4), "display": f"{v:.2f}", "tone": "cardinal" if i == 1 else "ink", "tick": False, "name": f"{lab[p]}, Elliott 2022"})
        bars.append({"label": "", "value": round(other[i], 4), "display": f"{other[i]:.2f}", "tone": "mark", "tick": False, "name": f"{lab[p]}, other years' mean"})
    put({"id": "ties_bars", "kind": "bars",
         "title": "Power between neighbouring grids in Winter Storm Elliott, the five pairs that carried the most",
         "titleLines": 3, "source": src.replace("19 to 30 December, the same", "19 to 30 December 2022, against the mean of the same") + " Pairs of balancing authorities.",
         "rows": bars,
         "yMax": 1.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.5, "label": "0.5"}, {"v": 1.0, "label": "1 million MWh"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million MWh, net:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 30, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["MISO to TVA in the storm"]},
                   {"i": 1, "dx": 30, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["other years' mean"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q763", "pairs": {rank[i][0]: {"elliott": rank[i][1], "other_years_mean": other[i]} for i in range(1, 6)}}})


# ---- Y28: EIA's hourly count against its annual count (q768) -----------------------------------------------------------------------
def crosscheck():
    f = F["q768"]
    g = {}
    for r in rows("q768"):
        if r["variable"] == "gap_pct":
            g[(r["entity"].split(":")[1], int(r["label"]))] = float(r["value"])
    bas = sorted({b for b, _ in g})
    same("crosscheck: the eight areas, 2023 to 2025", (bas, sorted({y for _, y in g})),
         (["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP", "US48"], [2023, 2024, 2025]))
    for (b, y), v in g.items():
        check(f"crosscheck: {b} {y} as route 1", v, f[f"gap_pct_{b}_{y}"], tol=1e-9)
    iso = [b for b in bas if b != "US48"]
    same("crosscheck: said: ERCOT the furthest below in 2025, 10.5%; California 8.7%; the lower 48 4.8%; SPP the one above, 3.1%",
         (min(iso, key=lambda b: g[(b, 2025)]), round(-g[("ERCO", 2025)], 1), round(-g[("CISO", 2025)], 1), round(-g[("US48", 2025)], 1),
          [b for b in iso if g[(b, 2025)] > 0], round(g[("SWPP", 2025)], 1)),
         ("ERCO", 10.5, 8.7, 4.8, ["SWPP"], 3.1))
    same("crosscheck: said: ERCOT 7.5% and 7.6% below in 2023 and 2024", (round(-g[("ERCO", 2023)], 1), round(-g[("ERCO", 2024)], 1)), (7.5, 7.6))
    NM = {"ERCO": "ERCOT", "CISO": "California ISO", "MISO": "MISO", "US48": "Lower 48", "ISNE": "ISO New England", "NYIS": "New York ISO", "PJM": "PJM", "SWPP": "SPP"}
    src = ("Source: EIA's Hourly Electric Grid Monitor (Form EIA-930) and Form EIA-923 via ERW (eia_annual_crosscheck_ba). EIA-930's hourly "
           "net generation summed over the year, less EIA-923's net generation of plants coded to the grid, as a percent of EIA-923's.")
    below = sorted([b for b in bas if g[(b, 2025)] < 0], key=lambda b: g[(b, 2025)])
    put({"id": "crosscheck_bars", "kind": "bars",
         "title": "How much less generation EIA's hourly data counts than its annual plant survey, 2025",
         "titleLines": 3, "source": src + " SPP, the one grid above: 3.1% more.",
         "rows": [{"label": "", "value": round(-g[(b, 2025)], 4), "display": f"{-g[(b, 2025)]:.1f}%",
                   "tone": "cardinal" if b == "ERCO" else "mark" if b == "US48" else "ink", "tick": False, "name": NM[b]} for b in below],
         "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 4, "label": "4"}, {"v": 8, "label": "8"}, {"v": 12, "label": "12% less"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "less in the hourly data:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 30, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["ERCOT"]},
                   {"i": below.index("US48"), "dx": 0, "dy": -40, "tone": "ink", "series": 0, "anchor": "center", "text": ["Lower 48"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q768", "gap_pct_2025": {NM[b]: g[(b, 2025)] for b in bas}}})
    ys = [2023, 2024, 2025]
    ser = [("ERCO", "cardinal"), ("CISO", "ink"), ("US48", "mark"), ("SWPP", "ink")]
    put({"id": "crosscheck_run", "kind": "run",
         "title": "EIA's hourly count of generation against its annual count, percent, 2023 to 2025",
         "titleLines": 3, "source": src + " Below zero: the hourly data counts less.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys)],
         "runYMin": -12, "yMax": 6, "yTicks": [{"v": v, "label": f"{v:+d}%" if v else "0"} for v in (-12, -8, -4, 0, 4)],
         "series": [{"name": NM[b], "tone": t, "values": [round(g[(b, y)], 4) for y in ys], "nameI": 1} for b, t in ser],
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "%", "series": 0, "words": "ERCOT, hourly\nagainst annual"},
         "endWords": [f"2025: ERCOT {g[('ERCO', 2025)]:.1f}%,", f"SPP {g[('SWPP', 2025)]:+.1f}%"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q768", "gap_pct": {NM[b]: {str(y): g[(b, y)] for y in ys} for b, _ in ser}}})


# ---- Y29: Waterford 3 (q777) ------------------------------------------------------------------------------------------------------
def reactor():
    f = F["q777"]
    full = {}; b25 = {}
    for r in rows("q777"):
        if r["variable"] == "days_at_full_power_year":
            full[int(r["ts_utc"][:4])] = int(float(r["value"]))
        elif r["variable"] == "days_below_full_power_2025":
            b25[r["label"]] = int(float(r["value"]))
    ys = sorted(full)
    same("reactor: Waterford 3 held 2020 to 2026", (ys[0], ys[-1]), (2020, 2026))
    for y in ys:
        same(f"reactor: Waterford 3 days at 100% {y} as route 1", full[y], f[f"w3_at100_{y}"])
    same("reactor: 95 reactors in 2025's count, as route 1", len(b25), f["reactors_on_last_day"])
    od = sorted(b25, key=lambda n: (-b25[n], n))
    for i in range(1, 6):
        same(f"reactor: 2025 rank {i} as route 1", (od[i - 1], b25[od[i - 1]]), (f[f"below100_2025_rank{i}"], f[f"below100_2025_rank{i}_days"]))
    med = statistics.median(b25.values())
    same("reactor: said: Waterford 3 below full power on all 365 days of 2025; Clinton next, 198; the median reactor 47",
         (od[0], b25[od[0]], od[1], b25[od[1]], med), ("Waterford 3", 365, "Clinton", 198, 47))
    same("reactor: said: no day at full power since 16 March 2024; 282, 330, 273, 276, 36, 0, 0 days at full power",
         (f["w3_last_day_at_100"], [full[y] for y in ys]), ("2024-03-16", [282, 330, 273, 276, 36, 0, 0]))
    same("reactor: said: a median 94% on the days it ran in 2025 and 2026; the one reactor in 2025 with a running median below 100%",
         (f["w3_running_median_2025_2026"], f["reactors_running_median_below_100_2025"]), (94.0, 1))
    src = ("Source: U.S. Nuclear Regulatory Commission, Power Reactor Status Reports, via ERW (nrc_reactor_status). Each reactor's power "
           "on the morning of each report, percent of licensed power.")
    put({"id": "reactor_run", "kind": "run",
         "title": "Days the Waterford 3 reactor reported full power, each year",
         "titleLines": 2, "source": src + " 2026 to 15 December.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 366, "yTicks": [{"v": v, "label": f"{v} days" if v == 300 else str(v)} for v in (0, 100, 200, 300)],
         "series": [{"name": "Waterford 3", "tone": "cardinal", "values": [full[y] for y in ys], "nameI": 1}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " days", "series": 0, "words": "at full power\nin the year"},
         "holdI": ys.index(2025),
         "endWords": ["None since 16 March 2024;", "94% on a median running day"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q777", "waterford3_days_at_full_power": {str(y): full[y] for y in ys}}})
    put({"id": "reactor_bars", "kind": "bars",
         "title": "Days US nuclear reactors reported below full power in 2025",
         "titleLines": 2, "source": src + " The five reactors with the most days, and the median of the 95 reporting on 15 December 2026.",
         "rows": [{"label": "", "value": b25[n], "display": str(b25[n]), "tone": "cardinal" if k == 0 else "ink", "tick": False, "name": n} for k, n in enumerate(od[:5])]
                 + [{"label": "", "value": med, "display": f"{med:.0f}", "tone": "mark", "tick": False, "name": "the median reactor"}],
         "yMax": 400, "yTicks": [{"v": v, "label": f"{v} days" if v == 300 else str(v)} for v in (0, 100, 200, 300)],
         "ref": {"v": 365, "label": "every day of the year"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "days below full power:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 30, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Waterford 3"]},
                   {"i": 5, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["the median reactor"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q777", "days_below_full_power_2025": {n: b25[n] for n in od[:5]}, "median": med}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    ties(); crosscheck(); reactor()
    with open(os.path.join(HERE, "specs_check_ao.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        # --remake rewrites only this builder's own ids (the check above refuses an id another builder made)
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
