"""Chain 920 (session 25001, 16 December 2026): the post specs of Part T's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersT.json. Nothing else is read.
Round Y18 kept three, each stopping all nine readers:
- T1: in 2024 Ireland's data centres used 21% of its electricity, 83% as much as all its homes (q356), mended: "in 2024",
  the 27 countries that report it.
- T12: one American home in nine is on a price that changes with the time of day (q348), mended: peak-time rebates left out
  (Maryland and Delaware), "with the time of day", not "by the hour".
- T4: Oklahoma's earthquakes almost stopped; Texas's rose, and rose again in 2026 (q343), mended: where, not why; 2026 to
  22 October against the same days of 2025.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_t.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_t.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersT.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
COUNTRY = {"IE": "Ireland", "NL": "Netherlands", "DE": "Germany", "FI": "Finland", "SE": "Sweden", "BE": "Belgium", "NO": "Norway", "FR": "France",
           "CZ": "Czechia", "AT": "Austria", "ES": "Spain", "PL": "Poland"}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- T1: Ireland's data centres (q356) ---------------------------------------------------------------------------------------
def ireland():
    f = F["q356"]
    v = defaultdict(dict)
    oth = defaultdict(dict)
    for r in rows("q356"):
        p = r["role"]
        if p.startswith("odc_"):
            oth[p[4:]]["dc"] = float(r["value"])
        elif p.startswith("ofc_"):
            oth[p[4:]]["fc"] = float(r["value"])
        else:
            v[p[:2]][int(p[2:])] = float(r["value"])
    yrs = sorted(v["dc"])
    same("ireland: 2020 to 2024", (yrs[0], yrs[-1]), (2020, 2024))
    sh = {y: v["dc"][y] / v["fi"][y] * 100 for y in yrs}
    vh = {y: v["dc"][y] / v["ho"][y] * 100 for y in yrs}
    for y in yrs:
        check(f"ireland: share {y} as route 1", sh[y], f[f"dc_share_{y}"], tol=1e-9)
        check(f"ireland: against homes {y} as route 1", vh[y], f[f"dc_vs_homes_{y}"], tol=1e-9)
    same("ireland: 21.2% in 2024, 10.5% in 2020", (round(sh[2024], 1), round(sh[2020], 1)), (21.2, 10.5))
    same("ireland: 83% of homes", round(vh[2024]), 83)
    osh = {c: oth[c]["dc"] / oth[c]["fc"] * 100 for c in oth}
    for c in osh:
        check(f"ireland: {c} share as route 1", osh[c], f["other_countries_share"][c], tol=1e-9)
    rk = sorted(osh, key=lambda c: -osh[c])
    same("ireland: next the Netherlands at 4.7%", (rk[0], round(osh[rk[0]], 1)), ("NL", 4.7))
    same("ireland: 27 report for 2024", len(osh) + 1, f["n_reporting_2024"]); same("ireland: 27", f["n_reporting_2024"], 27)
    S.CHECKS.append(f"note ireland: of the 26 others, {sum(1 for x in osh.values() if x > 0)} above zero; the eight largest {[(c, round(osh[c], 2)) for c in rk[:7]]}")
    src = ("Source: Eurostat (isoc_env_ict_nrg; nrg_cb_e) via ERW (eurostat_data_centre_electricity_annual, eurostat_electricity_consumption_annual). "
           "Data centres' electricity over the country's final consumption of electricity.")
    xs = [str(y) for y in yrs]
    put({"id": "ie_run", "kind": "run",
         "title": "The share of Ireland's electricity used by data centres, each year from 2020 to 2024",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs)],
         "runYMin": 0, "yMax": 25, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20%"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(sh[y], 3) for y in yrs]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of Ireland's electricity,\nused by data centres, in"},
         "endWords": [f"2024: {vh[2024]:.0f}% as much as all", "of Ireland's homes together"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q356", "share_pct": {str(y): round(sh[y], 4) for y in yrs}, "vs_homes_pct": {str(y): round(vh[y], 4) for y in yrs}}})
    top = ["IE"] + rk[:7]
    val = dict(osh, IE=sh[2024])
    put({"id": "ie_bars", "kind": "bars",
         "title": f"The share of each country's electricity used by data centres in 2024: Ireland {sh[2024]:.0f}%, the next 5%",
         "titleLines": 3, "source": src + f" The eight largest of the {f['n_reporting_2024']} European countries that report it for 2024.",
         "rows": [{"label": COUNTRY[c], "value": round(val[c], 3), "display": f"{val[c]:.1f}%", "tone": "cardinal" if c == "IE" else "ink", "tick": True, "name": COUNTRY[c]} for c in top],
         "yMax": 25, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of the country's electricity,\nused by data centres, 2024:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q356", "share_pct_2024": {c: round(val[c], 4) for c in top}}})


# ---- T12: homes on a price that changes with the time of day (q348) ---------------------------------------------------------
def timeprice():
    f = F["q348"]
    pc = defaultdict(float); rb = defaultdict(float); hy = defaultdict(list); pcs = defaultdict(float); hm = defaultdict(list); en = defaultdict(float)
    for r in rows("q348"):
        p = r["role"]; x = float(r["value"])
        if p.startswith("pcs_"):
            pcs[p[4:]] += x
        elif p.startswith("pc") and p[2:].isdigit():
            pc[int(p[2:])] += x
        elif p.startswith("rb") and p[2:].isdigit():
            rb[int(p[2:])] += x
        elif p.startswith("hy"):
            hy[int(p[2:])].append(x)
        elif p.startswith("sh_"):
            hm[p[3:]].append(x)
        elif p.startswith("st2025_"):
            en[p[7:]] += x
    yrs = sorted(pc)
    same("timeprice: 2015 to 2025", (yrs[0], yrs[-1], len(yrs)), (2015, 2025, 11))
    share = {y: pc[y] / (sum(hy[y]) / len(hy[y])) * 100 for y in yrs}
    for y in yrs:
        check(f"timeprice: {y} share as route 1", share[y], f["pc_share_by_year"][str(y)], tol=1e-9)
    same("timeprice: 16.4 million, 11.3%, 4.4 million in 2015", (round(pc[2025] / 1e6, 1), round(share[2025], 1), round(pc[2015] / 1e6, 1)), (16.4, 11.3, 4.4))
    same("timeprice: rebates only 2.0 million in 2025", round(rb[2025] / 1e6, 1), 2.0)
    sts = sorted(hm)
    ssh = {s: pcs.get(s, 0.0) / (sum(hm[s]) / len(hm[s])) * 100 for s in sts}
    sall = {s: en.get(s, 0.0) / (sum(hm[s]) / len(hm[s])) * 100 for s in sts}
    for s in sts:
        check(f"timeprice: {s} as route 1", ssh[s], f["pc_state_share_2025"][s], tol=1e-9)
    rk = sorted(sts, key=lambda s: (-ssh[s], s))
    same("timeprice: Colorado 58, Missouri 53, California 49", [(s, round(ssh[s])) for s in rk[:3]], [("CO", 58), ("MO", 53), ("CA", 49)])
    same("timeprice: Maryland 0.2%, rebates included 69%", (round(ssh["MD"], 1), round(sall["MD"])), (0.2, 69))
    miss = sorted(set(GRID) - set(sts))
    S.CHECKS.append(f"note timeprice: states held {len(sts)}; not held {miss}; over 25% {sum(1 for s in sts if ssh[s] > 25)}; under 1% {sum(1 for s in sts if ssh[s] < 1)}")
    S.CHECKS.append("note timeprice map: three measures proposed: (1) each state's share of homes at utilities whose programs include a price that changes, 2025; "
                    "(2) the same with peak-time rebates counted; (3) the change in (1) from 2015, in points. Drawn: (1) and (2); (2) shows what the rebates add (Maryland, Delaware); "
                    "(3) is the run film's measure for the country, and a state's change says less than its level where the programs began after 2015")
    src = ("Source: EIA (Form EIA-861, dynamic pricing; Form EIA-861M) via ERW (eia861_dynamic_pricing, eia_retail_sales_monthly). Homes enrolled at utilities whose programs "
           "include time-of-use, real-time, variable or critical peak pricing, over the year's home accounts. Peak-time rebates alone left out.")
    xs = [str(y) for y in yrs]
    put({"id": "tprice_run", "kind": "run",
         "title": "The share of American homes on an electricity price that changes with the time of day, each year from 2015 to 2025",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2015", "2017", "2019", "2021", "2023", "2025")],
         "runYMin": 0, "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10%"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(share[y], 3) for y in yrs]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of American homes, on a price\nthat changes with the time, in"},
         "endWords": [f"2025: {pc[2025] / 1e6:.1f} million homes,", f"about one in {100 / share[2025]:.0f}"],
         "endAt": {"px": 0.97, "py": 0.78},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q348", "share_pct": {str(y): round(share[y], 4) for y in yrs}, "homes": {str(y): pc[y] for y in yrs}}})
    put({"id": "tprice_map", "kind": "tiles",
         "title": f"The share of each state's homes on an electricity price that changes with the time of day, 2025: {GRID[rk[0]][2]} the most",
         "titleLines": 3, "source": src + " Grey: not held.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of a state's homes on a price\nthat changes with the time, 2025"},
         "cols": 11, "rowsN": 8, "tileMax": round(ssh[rk[0]], 1),
         "tiles": [tile(s, round(ssh[s], 3), f"{ssh[s]:.0f}%") for s in rk],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{share[2025]:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest 0%, darkest {ssh[rk[0]]:.0f}% ({GRID[rk[0]][2]})"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q348", "share_pct_2025": {s: round(ssh[s], 4) for s in rk}}})
    ra = sorted(sts, key=lambda s: (-sall[s], s))
    put({"id": "tprice_rebate_map", "kind": "tiles",
         "title": "The share of each state's homes enrolled in any time-based program in 2025, peak-time rebates counted",
         "titleLines": 3, "source": src.replace(" Peak-time rebates alone left out.", " Here peak-time rebates, which pay a credit and leave the price as it is, are counted.") + " Grey: not held.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of a state's homes in a\ntime-based program, 2025"},
         "cols": 11, "rowsN": 8, "tileMax": round(sall[ra[0]], 1),
         "tiles": [tile(s, round(sall[s], 3), f"{sall[s]:.0f}%") for s in ra],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{(pc[2025] + rb[2025]) / (sum(hy[2025]) / 12) * 100:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest 0%, darkest {sall[ra[0]]:.0f}% ({GRID[ra[0]][2]})"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q348", "share_any_pct_2025": {s: round(sall[s], 4) for s in ra}}})


# ---- T4: earthquakes in Oklahoma, Texas and New Mexico (q343) ----------------------------------------------------------------
def quakes():
    f = F["q343"]
    n = defaultdict(int)
    for r in rows("q343"):
        n[r["role"]] += 1
    yrs = list(range(2010, 2026))
    for c in ("ok", "te", "nm"):
        for y in yrs:
            check(f"quakes: {c} {y} as route 1", n[f"{c}{y}"], f[f"{c}_{y}"] if f"{c}_{y}" in f else 0, tol=0)
    same("quakes: Oklahoma 2,764 in 2015, 28 in 2025", (n["ok2015"], n["ok2025"]), (2764, 28))
    same("quakes: Texas 17, 456, 255", (n["te2010"], n["te2022"], n["te2025"]), (17, 456, 255))
    same("quakes: to 22 October, Texas 232 against 206", (n["teytd2026"], n["teytd2025"]), (232, 206))
    same("quakes: New Mexico 12 in 2015, 301 in 2025", (n["nm2015"], n["nm2025"]), (12, 301))
    src = ("Source: USGS (ComCat) via ERW (usgs_comcat_earthquakes_south_central). Earthquakes of magnitude 2.5 or more, by the state "
           "the catalog's place names. The catalog does not say why.")
    xs = [str(y) for y in yrs]
    put({"id": "quake_run", "kind": "run",
         "title": "Earthquakes of magnitude 2.5 or more in Oklahoma and in Texas, each year from 2010 to 2025",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2010", "2013", "2016", "2019", "2022", "2025")],
         "runYMin": 0, "yMax": 3000, "yTicks": [{"v": 0, "label": "0"}, {"v": 1000, "label": "1,000"}, {"v": 2000, "label": "2,000"}, {"v": 3000, "label": "3,000"}],
         "series": [{"name": "Oklahoma", "tone": "ink", "values": [n[f"ok{y}"] for y in yrs], "nameI": 5},
                    {"name": "Texas", "tone": "cardinal", "values": [n[f"te{y}"] for y in yrs], "nameI": 12}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "earthquakes in Texas,\nmagnitude 2.5 or more, in"},
         "endWords": [f"2026 to 22 October: Texas {n['teytd2026']},", f"{n['teytd2025']} by the same day of 2025"],
         "endAt": {"px": 0.97, "py": 0.30},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q343", "ok": {str(y): n[f"ok{y}"] for y in yrs}, "te": {str(y): n[f"te{y}"] for y in yrs}, "nm": {str(y): n[f"nm{y}"] for y in yrs}}})
    rw = [("Oklahoma 2015", n["ok2015"], "ink"), ("Oklahoma 2025", n["ok2025"], "cardinal"), ("Texas 2015", n["te2015"], "ink"), ("Texas 2025", n["te2025"], "cardinal"),
          ("New Mexico 2015", n["nm2015"], "ink"), ("New Mexico 2025", n["nm2025"], "cardinal")]
    put({"id": "quake_bars", "kind": "bars",
         "title": "Earthquakes of magnitude 2.5 or more in 2015 and in 2025: Oklahoma's almost gone, Texas's and New Mexico's up",
         "titleLines": 3, "source": src,
         "rows": [{"label": a, "value": b, "display": f"{b:,}", "tone": tn, "tick": True, "name": a} for a, b, tn in rw],
         "yMax": 3000, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "earthquakes, magnitude\n2.5 or more, in a year:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q343", "counts": {a: b for a, b, _ in rw}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    ireland(); timeprice(); quakes()
    with open(os.path.join(HERE, "specs_check_t.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert not os.path.exists(os.path.join(S.OUT, k + ".json")) or '"question": "q3' in open(os.path.join(S.OUT, k + ".json"), encoding="utf-8").read(), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
