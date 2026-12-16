"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y27's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAC.json. Nothing else is read.
Round Y27 kept two, both for the trade:
- Y8: salt caverns (q523): in 2025 they held 8% to 14% of the working gas in US storage at each month end, and gave 24% of all
  the gas drawn out, up from 19% in 2016. Six readers faulted the batch's July 2026 share set beside 2025's withdrawals:
  the specs use 2025 for both.
- Y9: the cost of power from a solar farm (q531): Berkeley Lab's median estimate before tax credits, $60 a MWh for farms that
  began running in 2024, against $137 for 2014 and $50 for 2021 (the least), in 2024 dollars. Readers asked that a cost
  not be read as a price: the specs say "estimated cost".
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ac.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ac.py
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

J = {}
for nm_ in ("answersAC.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y8: salt caverns (q523) -------------------------------------------------------------------------------------------------------
def salt():
    f = F["q523"]
    WD = collections.defaultdict(lambda: collections.defaultdict(float)); N = collections.Counter(); WG = {}
    for r in rows("q523"):
        ro = r["role"]
        if ro[:8] in ("salt_wd_", "all_wd_2", "all_wd_1") and ro.split("_")[-1].isdigit():
            k, y = ro.split("_")[0], int(ro.split("_")[-1])
            WD[y][k] += float(r["value"]); N[(k, y)] += 1
        elif ro.startswith(("salt_wg_2025-", "all_wg_2025-")):
            WG[(ro.split("_")[0], ro.split("_")[-1])] = float(r["value"])
    ys = sorted(WD)
    same("salt: whole years 1994 to 2025, twelve months each, salt and all", (ys[0], ys[-1], len(ys), all(N[(k, y)] == 12 for y in ys for k in ("salt", "all"))),
         (1994, 2025, 32, True))
    SH = {y: 100 * WD[y]["salt"] / WD[y]["all"] for y in ys}
    for y in ys:
        check(f"salt: share of withdrawals {y} as route 1", SH[y], f[f"salt_wd_share_pct_{y}"], tol=1e-9)
    ms = [f"2025-{k:02d}" for k in range(1, 13)]
    HS = {m: 100 * WG[("salt", m)] / WG[("all", m)] for m in ms}
    for m in ms:
        check(f"salt: share of working gas {m} as route 1", HS[m], f[f"salt_wg_share_pct_{m}"], tol=1e-9)
    mean = sum(HS.values()) / 12
    same("salt: 2025 held 8% to 14% at the month ends (10% on average); gave 24%; 19% in 2016; 2025 the most of 32 years",
         (round(min(HS.values())), round(max(HS.values())), round(mean), round(SH[2025]), round(SH[2016]), max(ys, key=lambda y: SH[y])), (8, 14, 10, 24, 19, 2025))
    same("salt: 2025 drew 2.5 times salt's fullest month end", round(WD[2025]["salt"] / max(WG[("salt", m)] for m in ms), 1), round(f["salt_wd_over_max_2025"], 1))
    src = ("Source: EIA (underground natural gas storage by type: salt caverns and all fields) via ERW (eia_gas_storage_type_monthly). "
           "Gas withdrawn from storage in the US each year, the months summed; salt caverns' share.")
    put({"id": "salt_run", "kind": "run",
         "title": "Share of the natural gas drawn from US storage that came from salt caverns, 1994 to 2025",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (1994, 2002, 2010, 2018, 2025)],
         "yMax": 30, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30%"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(SH[y], 4) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the gas drawn from\nstorage came from salt"},
         "endWords": ["2025: 24%, the most of 32 years;", f"salt held {round(min(HS.values()))}% to {round(max(HS.values()))}% of the gas stored"],
         "endAt": {"px": 0.97, "py": 0.82},
         "notes": [{"i": ys.index(y), "text": [f"{y}: {SH[y]:.0f}%"], "dx": 0, "dy": -60, "anchor": "center", "tone": "ink", "series": 0} for y in (2016,)],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q523", "salt_share_of_withdrawals_pct": {str(y): SH[y] for y in ys}}})
    put({"id": "salt_bars", "kind": "bars",
         "title": "Salt caverns' share of the natural gas in US storage, and of the gas drawn out, 2025",
         "titleLines": 3,
         "source": ("Source: EIA (underground natural gas storage by type: salt caverns and all fields) via ERW (eia_gas_storage_type_monthly). "
                    "Working gas held: the average of salt's share at the twelve month ends of 2025. Drawn out: the year's withdrawals."),
         "rows": [{"label": "Gas held in storage", "value": round(mean, 4), "display": f"{mean:.0f}%", "tone": "ink", "tick": True, "name": "Gas held in storage"},
                  {"label": "Gas drawn out", "value": round(SH[2025], 4), "display": f"{SH[2025]:.0f}%", "tone": "cardinal", "tick": True, "name": "Gas drawn out"}],
         "yMax": 30, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "salt caverns' share,\n2025:"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True)},
         "facts": {"question": "q523", "held_mean_pct_2025": mean, "drawn_pct_2025": SH[2025]}})


# ---- Y9: the cost of power from a solar farm (q531) -----------------------------------------------------------------------------
def pvcost():
    f = F["q531"]
    LC = collections.defaultdict(list)
    for r in rows("q531"):
        if r["role"].startswith("lcoe_") and r["role"][5:].isdigit():
            LC[int(r["role"][5:])].append(float(r["value"]))
    ys = sorted(LC)
    same("pvcost: years 2010 to 2024, at least ten farms each", (ys[0], ys[-1], len(ys), min(len(v) for v in LC.values()) >= 10), (2010, 2024, 15, True))
    M = {y: statistics.median(LC[y]) for y in ys}
    for y in ys:
        check(f"pvcost: median {y} as route 1", M[y], f[f"lcoe_median_{y}"], tol=1e-9)
    low = min(ys, key=lambda y: M[y])
    same("pvcost: $60 in 2024, $137 in 2014, less than half; $50 in 2021 the least; risen every year since",
         (round(M[2024]), round(M[2014]), M[2024] < M[2014] / 2, low, round(M[low]), M[2021] < M[2022] < M[2023] < M[2024]), (60, 137, True, 2021, 50, True))
    src = ("Source: Lawrence Berkeley National Laboratory (Utility-Scale Solar, 2025 Data Update) via ERW (lbnl_solar_projects). "
           "Berkeley Lab's estimate of each photovoltaic project's levelized cost of energy before tax credits, the median of projects by the year they began running, "
           "2024 dollars a MWh. An estimate of cost, not a price paid.")
    put({"id": "pvcost_run", "kind": "run",
         "title": "Estimated cost of power from big US solar farms, by the year they began running, 2010 to 2024",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2010, 2014, 2018, 2021, 2024)],
         "yMax": 350, "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "100"}, {"v": 200, "label": "200"}, {"v": 300, "label": "$300"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(M[y], 4) for y in ys]}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MWh, the median farm,\nbefore tax credits"},
         "endWords": ["2024: $60, up from", "$50 for farms of 2021"],
         "endAt": {"px": 0.97, "py": 0.3},
         "notes": [{"i": ys.index(y), "text": [f"{y}: ${M[y]:.0f}"], "dx": 0, "dy": -60, "anchor": "center", "tone": "ink", "series": 0} for y in (2014, 2021)],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q531", "lcoe_median_2024usd": {str(y): M[y] for y in ys}, "projects": {str(y): len(LC[y]) for y in ys}}})
    put({"id": "pvcost_bars", "kind": "bars",
         "title": "Estimated cost of power from big US solar farms that began running in 2014, 2021 and 2024",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(M[y], 4), "display": f"${M[y]:.0f}", "tone": "cardinal" if y == 2024 else "ink", "tick": True, "name": str(y)}
                  for y in (2014, 2021, 2024)],
         "yMax": 150, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MWh, the median farm\nbegun in"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True)},
         "facts": {"question": "q531", "lcoe_median_2024usd": {str(y): M[y] for y in (2014, 2021, 2024)}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    salt()
    pvcost()
    with open(os.path.join(HERE, "specs_check_ac.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
