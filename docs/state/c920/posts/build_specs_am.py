"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y37's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAM.json. Nothing else is read.
Round Y37 kept two, both for the trade (round_y37.md):
- Y25 (q735): batteries that began running in 2021 to 2025 had waited a median 50 months to connect, against 26 for 2016 to 2020.
- Y26 (q738): EIA's 2026 outlook has US electricity sales up 5.4% from 2025 to 2030; the Texas Reliability Entity region adds the most, 41 TWh.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_am.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_am.py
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

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAM.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y25: the wait to connect, batteries against gas (q735) ----------------------------------------------------------------------
def connwait():
    f = F["q735"]
    W = collections.defaultdict(list); G = collections.defaultdict(collections.Counter)
    for r in rows("q735"):
        W[r["role"]].append(float(r["value"])); G[r["role"]][r["entity"].split(":")[1]] += 1
    groups = ["Battery_2016_2020", "Battery_2021_2025", "Gas_2016_2020", "Gas_2021_2025"]
    same("connwait: the four groups, and no other", sorted(W), groups)
    for g in groups:
        check(f"connwait: median months, {g}, as route 1", statistics.median(W[g]), f[f"median_months_{g}"], tol=1e-6)
        same(f"connwait: projects, {g}, as route 1", len(W[g]), f[f"n_{g}"])
    md = {g: statistics.median(W[g]) for g in groups}
    same("connwait: said: batteries 50 against 26 months (88 and 15 projects), about twice; gas 45 against 38 (100 and 216)",
         (round(md["Battery_2021_2025"]), round(md["Battery_2016_2020"]), len(W["Battery_2021_2025"]), len(W["Battery_2016_2020"]),
          round(md["Battery_2021_2025"] / md["Battery_2016_2020"], 1), round(md["Gas_2021_2025"]), round(md["Gas_2016_2020"]),
          len(W["Gas_2021_2025"]), len(W["Gas_2016_2020"])),
         (50, 26, 88, 15, 1.9, 45, 38, 100, 216))
    same("connwait: said: 8 of the 15 early batteries are PJM's; of the 88 later, 37 ERCOT's and 22 CAISO's; none of the 15 waited over 52 months",
         (G["Battery_2016_2020"]["PJM"], G["Battery_2021_2025"]["ERCOT"], G["Battery_2021_2025"]["CAISO"], max(W["Battery_2016_2020"]) <= 52),
         (8, 37, 22, True))
    src = ("Source: Berkeley Lab's Queued Up, 2026 edition, via ERW (interconnection_durations). Completed projects with both dates; "
           "months from the request to connect to the start of operation, by the years they began running. Hybrids left out.")
    lab = {"Battery_2016_2020": "2016 to 2020", "Battery_2021_2025": "2021 to 2025", "Gas_2016_2020": "2016 to 2020", "Gas_2021_2025": "2021 to 2025"}
    tone = {"Battery_2016_2020": "mark", "Battery_2021_2025": "cardinal", "Gas_2016_2020": "mark", "Gas_2021_2025": "ink"}
    put({"id": "connwait_bars", "kind": "bars",
         "title": "Median months from asking to connect to running, US batteries and gas plants",
         "titleLines": 3, "source": src,
         "rows": [{"label": lab[g], "value": round(md[g], 4), "display": f"{md[g]:.0f}", "tone": tone[g], "tick": True,
                   "name": ("batteries" if g.startswith("Battery") else "gas plants") + f" running {lab[g]}, {len(W[g])} projects"} for g in groups],
         "yMax": 60, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}, {"v": 60, "label": "60"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "months, the median wait:"},   # " months" after the figure wrapped it into the title
         "holdRow": 1,
         "notes": [{"i": 0, "dx": -80, "dy": -45, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Batteries:", f"{md['Battery_2016_2020']:.0f} months,", f"then {md['Battery_2021_2025']:.0f}"]},
                   {"i": 2, "dx": -80, "dy": -45, "tone": "ink", "series": 0, "anchor": "left", "text": ["Gas plants:", f"{md['Gas_2016_2020']:.0f} months,", f"then {md['Gas_2021_2025']:.0f}"]}],   # narrow, each over its own short bar: wide notes met the tall bar or the header
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3, tickerIn=True, yMax=80,
                               yTicks=[{"v": v, "label": ""} for v in (0, 20, 40, 60, 80)],   # the bars carry their figures; inside labels met the first bar
                               notes=[{"i": 0, "dx": -90, "dy": -60, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Batteries:", f"{md['Battery_2016_2020']:.0f} months,", f"then {md['Battery_2021_2025']:.0f}"]},
                                      {"i": 2, "dx": -90, "dy": -60, "tone": "ink", "series": 0, "anchor": "left", "text": ["Gas plants:", f"{md['Gas_2016_2020']:.0f} months,", f"then {md['Gas_2021_2025']:.0f}"]}]),
                    "x": SQ},
         "facts": {"question": "q735", "median_months": md, "projects": {g: len(W[g]) for g in groups}}})
    # the run: the share of each group that had waited longer than each number of months
    N = list(range(0, 121, 6))
    share = {g: [100 * sum(1 for v in W[g] if v > n) / len(W[g]) for n in N] for g in groups}
    i48 = N.index(48)
    same("connwait_run: said: more than 48 months, 56% of the later batteries against 20% of the earlier",
         (round(share["Battery_2021_2025"][i48]), round(share["Battery_2016_2020"][i48])), (56, 20))
    i72 = N.index(72)
    same("connwait_run: said (Reel): more than 72 months, 23% of the later batteries against none of the earlier",
         (round(share["Battery_2021_2025"][i72]), share["Battery_2016_2020"][i72]), (23, 0.0))
    S.CHECKS.append("note connwait_run: " + str({g: [round(x) for x in share[g]] for g in ("Battery_2016_2020", "Battery_2021_2025")}))
    put({"id": "connwait_run", "kind": "run",
         "title": "Share of US batteries that waited longer than each number of months to connect",
         "titleLines": 3, "source": src + " Batteries alone.",
         "x": [f"longer than {n} months" for n in N], "xTicks": [{"i": i, "label": f"{n}" if n else "0 months"} for i, n in enumerate(N) if n % 24 == 0],
         "runYMin": 0, "yMax": 100, "yTicks": [{"v": v, "label": f"{v}%" if v == 100 else str(v)} for v in (0, 25, 50, 75, 100)],
         "series": [{"name": f"2021 to 2025, {len(W['Battery_2021_2025'])} projects", "tone": "cardinal", "values": [round(x, 4) for x in share["Battery_2021_2025"]], "nameI": 13},
                    {"name": f"2016 to 2020, {len(W['Battery_2016_2020'])} projects", "tone": "mark", "values": [round(x, 4) for x in share["Battery_2016_2020"]], "nameI": 8}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of batteries running 2021\nto 2025 had waited"},
         "holdI": i48,
         "endWords": [f"Longer than 4 years: {share['Battery_2021_2025'][i48]:.0f}%", f"against {share['Battery_2016_2020'][i48]:.0f}% for 2016 to 2020"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, endAt={"px": 0.98, "py": 0.06}, ref={"v": 50, "label": ""},
                               endWords=[f"Longer than 4 years: {share['Battery_2021_2025'][i48]:.0f}%,", f"against {share['Battery_2016_2020'][i48]:.0f}% for 2016 to 2020.", "", "", "",
                                         f"Longer than 6 years: {share['Battery_2021_2025'][i72]:.0f}%,", "against none for 2016 to 2020"]),
                    "x": SQ},
         "facts": {"question": "q735", "share_waited_longer_pct": {g: dict(zip(N, share[g])) for g in groups}}})


# ---- Y26: the outlook to 2030, by region (q738) ----------------------------------------------------------------------------------
def outlook():
    f = F["q738"]
    v = collections.defaultdict(dict); nm = {}; path = collections.defaultdict(dict)
    for r in rows("q738"):
        code = r["entity"].split(":")[1]
        if r["role"] in ("r2025", "r2030"):
            v[code][r["role"][1:]] = float(r["value"]) / 1e6; nm[code] = r["label"]
        elif r["role"] in ("uspath", "trepath"):
            path[r["role"]][int(r["label"])] = float(r["value"]) / 1e6
    add = {c: v[c]["2030"] - v[c]["2025"] for c in v}
    same("outlook: 25 regions, as route 1", len(add), f["regions"])
    for c in add:
        check(f"outlook: TWh added, {nm[c]}, as route 1", add[c], f[f"added_twh_{c}"], tol=1e-6)
    for y in range(2025, 2051):
        check(f"outlook: US {y} as route 1", path["uspath"][y], f[f"us_twh_{y}"], tol=1e-6)
        check(f"outlook: Texas region {y} as route 1", path["trepath"][y], f[f"tre_twh_{y}"], tol=1e-6)
    od = sorted(add, key=lambda c: -add[c])
    same("outlook: said: the Texas Reliability Entity region adds the most, 41 TWh, three times the next (Florida, 14); two regions fall",
         (nm[od[0]], round(add[od[0]]), nm[od[1]], round(add[od[1]]), round(add[od[0]] / add[od[1]], 1), sum(1 for c in add if add[c] < 0)),
         ("Texas Reliability Entity", 41, "Florida Reliability Coordinating Council", 14, 3.0, 2))
    same("outlook: the two regions that fall, and the next after Texas's", (sorted(nm[c] for c in add if add[c] < 0), nm[od[1]].startswith("Florida")),
         (["Northeast Power Coordinating Council / New England", "Southwest Power Pool / North"], True))
    tre = path["trepath"]
    same("outlook: said: the Texas region 446 TWh in 2025, 478 in 2026 (32 of the 41 added by 2030), 487 in 2030, 622 in 2050",
         (round(tre[2025]), round(tre[2026]), round(tre[2026] - tre[2025]), round(tre[2030]), round(tre[2050])), (446, 478, 32, 487, 622))
    same("outlook: said: the US 4,069 TWh in 2025, 4,290 in 2030 (5.4%), 5,575 in 2050",
         (round(path["uspath"][2025]), round(path["uspath"][2030]), round(100 * (path["uspath"][2030] / path["uspath"][2025] - 1), 1), round(path["uspath"][2050])),
         (4069, 4290, 5.4, 5575))
    ORG = {"Western Electricity Coordinating Council": "WECC", "SERC Reliability Corporation": "SERC", "Northeast Power Coordinating Council": "NPCC",
           "Southwest Power Pool": "SPP", "Florida Reliability Coordinating Council": "Florida"}
    LONG = {"Northwest Power Pool Area": "Northwest", "New York City and Long Island": "New York City"}   # the two longest parts

    def short(n):   # the ticker's line of names: the longest full name ran past the frame's edge
        a, _, b = n.partition(" / ")
        return ORG.get(a, a) + (" / " + LONG.get(b, b) if b else "")
    same("outlook: every short name under 33 characters, and every one distinct", (max(len(short(n)) for n in nm.values()) <= 32, len({short(n) for n in nm.values()})), (True, 25))
    us = path["uspath"]
    us_words = [f"The US: {us[2025]:,.0f} TWh in 2025,", f"{us[2030]:,.0f} in 2030, up {100 * (us[2030] / us[2025] - 1):.1f}%"]
    pc = {c: 100 * add[c] / v[c]["2025"] for c in add}
    fast = max(pc, key=pc.get)
    same("outlook: said: the Texas region up 9.2%; the fastest WECC / Southwest, 10.3%, as route 1",
         (round(pc[od[0]], 1), short(nm[fast]), round(pc[fast], 1), nm[fast] == f["top_pct_region"], round(f["top_pct"], 1)),
         (9.2, "WECC / Southwest", 10.3, True, 10.3))
    pace_words = [f"Growth: the Texas region {pc[od[0]]:.1f}%;", f"the fastest, the {nm[fast].split(' / ')[1]} region, {pc[fast]:.1f}%"]   # "WECC" means nothing to a stranger
    src = ("Source: EIA's Annual Energy Outlook 2026 via ERW (eia_aeo_emm_regions), Table 54, the Counterfactual Baseline case: electricity "
           "sales to customers by Electricity Market Module region. A projection.")
    put({"id": "outlook_bars", "kind": "bars",
         "title": "Electricity sales added from 2025 to 2030 in EIA's 2026 outlook, by region",
         "titleLines": 3, "source": src + " The 25 regions, the most added first.",
         "rows": [{"label": "", "value": round(add[c], 4), "display": f"{add[c]:.0f}" if k < 2 else "", "tone": "cardinal" if k == 0 else "ink",
                   "tick": False, "name": short(nm[c])} for k, c in enumerate(od)],
         "yMax": 44, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40 TWh"}],
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "", "series": 0, "words": "TWh more in 2030 than in 2025:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 40, "dy": 0, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Texas Reliability Entity region"]},
                   {"i": 1, "dx": 30, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["Florida, the next"]},
                   {"i": 2, "dx": 0, "dy": -209, "tone": "ink", "series": 0, "anchor": "left", "text": [us_words[0], us_words[1]]},
                   {"i": 24, "dx": 0, "dy": -282, "tone": "ink", "series": 0, "anchor": "right", "text": pace_words},
                   {"i": 24, "dx": 0, "dy": -138, "tone": "ink", "series": 0, "anchor": "right", "text": ["Two regions fall: New England", "and Southwest Power Pool / North"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3,
                               notes=[{"i": 0, "dx": 40, "dy": 0, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Texas Reliability Entity region"]},
                                      {"i": 1, "dx": 30, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["Florida, the next"]},
                                      {"i": 24, "dx": 0, "dy": -760, "tone": "ink", "series": 0, "anchor": "right", "text": [us_words[0], us_words[1]]},
                                      {"i": 24, "dx": 0, "dy": -590, "tone": "ink", "series": 0, "anchor": "right", "text": pace_words},
                                      {"i": 24, "dx": 0, "dy": -345, "tone": "ink", "series": 0, "anchor": "right", "text": ["Two regions fall: New England", "and Southwest Power", "Pool / North"]}]),
                    "p45": {"notes": [{"i": 0, "dx": 40, "dy": 0, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Texas Reliability Entity region"]},
                                      {"i": 1, "dx": 30, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["Florida, the next"]},
                                      {"i": 2, "dx": 0, "dy": -323, "tone": "ink", "series": 0, "anchor": "left", "text": [us_words[0], us_words[1]]},
                                      {"i": 24, "dx": 0, "dy": -437, "tone": "ink", "series": 0, "anchor": "right", "text": pace_words},
                                      {"i": 24, "dx": 0, "dy": -230, "tone": "ink", "series": 0, "anchor": "right", "text": ["Two regions fall: New England", "and Southwest Power Pool / North"]}]},
                    "x": dict(SQ, notes=[{"i": 0, "dx": 40, "dy": 0, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Texas Reliability Entity region"]},
                                         {"i": 1, "dx": 30, "dy": -10, "tone": "ink", "series": 0, "anchor": "left", "text": ["Florida, the next"]},
                                         {"i": 2, "dx": 0, "dy": -182, "tone": "ink", "series": 0, "anchor": "left", "text": [us_words[0], us_words[1]]},
                                         
                                         {"i": 24, "dx": 0, "dy": -246, "tone": "ink", "series": 0, "anchor": "right", "text": pace_words},
                                         {"i": 24, "dx": 0, "dy": -120, "tone": "ink", "series": 0, "anchor": "right", "text": ["Two regions fall: New England", "and Southwest Power Pool / North"]}])},
         "facts": {"question": "q738", "twh_added": {nm[c]: add[c] for c in od}}})
    ys = list(range(2025, 2051))
    put({"id": "outlook_run", "kind": "run",
         "title": "Electricity sales in the Texas Reliability Entity region, EIA's 2026 outlook",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2025, 2030, 2040, 2050)],
         "runYMin": 0, "yMax": 700, "yTicks": [{"v": t, "label": f"{t} TWh" if t == 600 else str(t)} for t in (0, 200, 400, 600)],   # from 0: a filled area on an axis from 400 tripled the rise to the eye
         "series": [{"name": "Texas Reliability Entity", "tone": "cardinal", "values": [round(tre[y], 4) for y in ys], "nameI": 14}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " TWh", "series": 0, "words": "sold to customers\nin the year"},
         "holdI": 5,
         "endWords": [f"2025: {tre[2025]:.0f} TWh. 2030: {tre[2030]:.0f},", f"{tre[2030] - tre[2025]:.0f} more, {tre[2026] - tre[2025]:.0f} of it in 2026"],
         "endAt": {"px": 0.98, "py": 0.55},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q738", "texas_region_twh": tre, "us_twh": path["uspath"]}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    connwait(); outlook()
    with open(os.path.join(HERE, "specs_check_am.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
