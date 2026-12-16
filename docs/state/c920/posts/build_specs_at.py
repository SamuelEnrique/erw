"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y44's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAT.json. Nothing else is read.
Round Y44 kept two, both for the trade, in the form the readers' faults left them (round_y44.md):
- Y37 (q872): in the ERW's battery model at ERCOT's hub average (a four-hour battery, day-ahead energy and reserve prices), October's
  earnings fell to $5,831 a MW in 2026, the least of nine Octobers and under half of every October from 2018 to 2023; almost all of the
  fall is in reserve services ($27,547 in 2021, $1,843 in 2026), while energy trading earned about twice 2021's. A model, not a battery's books.
- Y38 (q878): gas pipeline capacity due in service in 2027 is 28.8 billion cubic feet a day, against 16.8 billion due in 2026, the most
  since 2008 (44.6); 18.5 billion of 2027's is already under construction. Capacity, not flow; EIA's tracker of August 2026.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_at.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_at.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAT.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y37: a Texas battery's October earnings, and their parts (q872) -----------------------------------------------------------------
def battery():
    f = F["q872"]
    tot = {}; part = {}
    for r in rows("q872"):
        if r["role"] == "dayahead" and r["label"].startswith("ercot "):
            tot[r["label"][6:]] = float(r["value"])
        elif r["role"] in ("part_energy", "part_ancillary"):
            k, y = r["label"].split(" "); part[(k, y)] = float(r["value"])
    ys = [str(y) for y in range(2018, 2027)]
    same("battery: nine Octobers, 2018 to 2026, totals and both parts", (sorted(tot) == ys, sorted({y for _, y in part}) == ys, len(part)), (True, True, 18))
    for y in ys:
        check(f"battery: October {y} total as route 1", tot[y], f[f"ercot_dayahead_{y}"], tol=1e-9)
        check(f"battery: October {y} energy as route 1", part[("energy", y)], f[f"ercot_dayahead_energy_{y}"], tol=1e-9)
        check(f"battery: October {y} ancillary as route 1", part[("ancillary", y)], f[f"ercot_dayahead_ancillary_{y}"], tol=1e-9)
        check(f"battery: October {y} energy and ancillary add to the total", part[("energy", y)] + part[("ancillary", y)], tot[y], tol=1e-3)
    same("battery: said: $5,831 in 2026, the least of nine; under half of each October 2018 to 2023; 30 days held in October 2026",
         (round(tot["2026"]), min(tot, key=tot.get), all(tot["2026"] < tot[y] / 2 for y in ys if y <= "2023"), f["ercot_dayahead_days_held_2026"]), (5831, "2026", True, 30.0))
    same("battery: said: reserves $27,547 in 2021 and $1,843 in 2026; energy $1,939 and $3,988 (about twice)",
         (round(part[("ancillary", "2021")]), round(part[("ancillary", "2026")]), round(part[("energy", "2021")]), round(part[("energy", "2026")]),
          round(part[("energy", "2026")] / part[("energy", "2021")], 1)), (27547, 1843, 1939, 3988, 2.1))
    src = ("Source: ERW battery revenue model (battery_stack_monthly) on ERCOT's day-ahead energy and reserve (ancillary service) prices at the hub average; "
           "a four-hour battery, per MW, each October; October 2026 holds 30 days. A model on public prices, not a battery's books.")
    put({"id": "battery_bars", "kind": "bars",
         "title": "What a four-hour battery could have earned in Texas's day-ahead market each October (ERW model)",
         "titleLines": 2, "source": src,
         "rows": [{"label": y if y in ("2018", "2026") else y[2:], "value": round(tot[y] / 1e3, 4), "display": f"{tot[y] / 1e3:.1f}",
                   "tone": "cardinal" if y == "2026" else "mark" if y == "2021" else "ink", "tick": True, "name": f"October {y}"} for y in ys],
         "yMax": 32, "yTicks": [{"v": x, "label": f"${x}k per MW" if x == 30 else f"${x}k" if x else "0"} for x in (0, 10, 20, 30)],
         "ticker": {"prefix": "$", "decimals": 1, "suffix": "k", "series": 0, "words": "per MW, October:"},
         "holdRow": 8,
         "notes": [{"i": 3, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["2021: $29.5k"]},
                   {"i": 8, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: the least"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q872", "october_total_usd_per_mw": tot}})
    put({"id": "battery_run", "kind": "run",
         "title": "What a four-hour battery in Texas could have earned each October, from reserves and from trading energy (ERW model)",
         "titleLines": 2, "source": src,
         "x": ys, "xTicks": [{"i": i, "label": ys[i]} for i in (0, 3, 6, 8)],
         "runYMin": -2, "yMax": 30, "yTicks": [{"v": x, "label": f"${x}k per MW" if x == 30 else f"${x}k" if x else "0"} for x in (0, 10, 20, 30)],
         "series": [{"name": "Reserves", "tone": "cardinal", "values": [round(part[("ancillary", y)] / 1e3, 4) for y in ys], "nameI": 2},
                    {"name": "Trading energy", "tone": "ink", "values": [round(part[("energy", y)] / 1e3, 4) for y in ys], "nameI": 6}],
         "ticker": {"prefix": "$", "decimals": 1, "suffix": "k", "series": 0, "words": "from reserves,\nper MW, October"},
         "holdI": 8,
         "endWords": [f"October 2026: reserves ${part[('ancillary', '2026')]:,.0f},", f"trading energy ${part[('energy', '2026')]:,.0f} per MW"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q872", "october_parts_usd_per_mw": {f"{k} {y}": x for (k, y), x in part.items()}}})


# ---- Y38: gas pipeline capacity due in 2027 (q878) -------------------------------------------------------------------------------------
def pipes():
    f = F["q878"]
    yr = {}; st = {}
    for r in rows("q878"):
        if r["role"] == "year":
            yr[r["label"]] = float(r["value"])
        elif r["role"] == "status":
            k, y = r["label"].rsplit(" ", 1); st[(k, y)] = float(r["value"])
    ys = [str(y) for y in range(2005, 2032)]
    same("pipes: every year 2005 to 2031", sorted(yr) == ys, True)
    for y in ys:
        check(f"pipes: {y} as route 1", yr[y], f[f"year_mmcfd_{y}"], tol=1e-9)
    for y in ("2026", "2027"):
        check(f"pipes: {y}'s stages add up to the year", sum(x for (k, yy), x in st.items() if yy == y), yr[y], tol=1e-6)
        check(f"pipes: {y} as the answer's total", yr[y], f[f"capacity_mmcfd_{y}"], tol=1e-9)
    same("pipes: said: 28.8 against 16.8 billion cubic feet a day; the most since 2008 (44.6); 18.5 billion under construction; LNG 20.8",
         (round(yr["2027"] / 1e3, 1), round(yr["2026"] / 1e3, 1), f["most_before_2027_at_least_2027"], round(yr["2008"] / 1e3, 1),
          round(st[("construction", "2027")] / 1e3, 1), round(f["lng_mmcfd_2027"] / 1e3, 1), st[("construction", "2027")] > yr["2026"]),
         (28.8, 16.8, 2008, 44.6, 18.5, 20.8, True))
    src = ("Source: EIA, natural gas pipeline projects (the tracker of August 2026), via ERW (eia_gas_pipeline_projects). Capacity in billion cubic feet a day, "
           "by year in service; cancelled and denied projects left out. Capacity, not flow; years from 2026 on are due, not built.")
    order = ["construction", "approved", "on hold", "applied", "announced"]
    NM = {"construction": "Under construction", "approved": "Approved", "on hold": "On hold", "applied": "Applied for", "announced": "Announced"}
    same("pipes: 2027's stages are these five", sorted(k for k, y in st if y == "2027") == sorted(order), True)
    put({"id": "pipes27_bars", "kind": "bars",
         "title": "Gas pipeline capacity due to enter service in 2027, by stage, against all of 2026's",
         "titleLines": 2, "source": src,
         "rows": [{"label": "", "value": round(st[(k, "2027")] / 1e3, 4), "display": f"{st[(k, '2027')] / 1e3:.1f}",
                   "tone": "cardinal" if k == "construction" else "ink", "tick": False, "name": NM[k]} for k in order],
         "yMax": 20, "yTicks": [{"v": x, "label": f"{x} billion cubic feet a day" if x == 15 else str(x)} for x in (0, 5, 10, 15)],
         "ref": {"v": round(yr["2026"] / 1e3, 4), "label": f"all of 2026's: {yr['2026'] / 1e3:.1f}"},
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "billion cubic feet a day:"},
         "holdRow": 0,
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q878", "stage_2027_bcfd": {k: st[(k, "2027")] / 1e3 for k in order}, "all_2026_bcfd": yr["2026"] / 1e3}})
    put({"id": "pipes27_run", "kind": "run",
         "title": "New gas pipeline capacity by the year it enters service, built to 2025 and due from 2026",
         "titleLines": 2, "source": src,
         "x": ys, "xTicks": [{"i": ys.index(y), "label": y} for y in ("2005", "2008", "2018", "2027", "2031")],
         "runYMin": 0, "yMax": 50, "yTicks": [{"v": x, "label": f"{x} billion cubic feet a day" if x == 40 else str(x)} for x in (0, 20, 40)],
         "series": [{"name": "Capacity", "tone": "cardinal", "values": [round(yr[y] / 1e3, 4) for y in ys], "nameI": 12}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "billion cubic feet\na day, added"},
         "holdI": ys.index("2027"),
         "notes": [{"i": ys.index("2008"), "series": 0, "text": ["2008: 44.6"], "anchor": "left", "dx": 12, "dy": 0, "tone": "ink"},
                   {"i": ys.index("2026"), "series": 0, "text": ["due from 2026"], "anchor": "right", "dx": -10, "dy": -50, "tone": "ink"}],
         "endWords": [f"2027: {yr['2027'] / 1e3:.1f}, the most since 2008;", f"{st[('construction', '2027')] / 1e3:.1f} of it under construction"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q878", "bcfd_by_year": {y: yr[y] / 1e3 for y in ys}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    battery(); pipes()
    with open(os.path.join(HERE, "specs_check_at.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
