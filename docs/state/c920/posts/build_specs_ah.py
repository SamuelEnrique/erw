"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y32's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAH.json. Nothing else is read.
Round Y32 kept two:
- Y13 (survives R0): California's turned-away solar (q627). The hour with the most was noon to 1 pm in 2019 and 2 pm to 3 pm in
  2026 (January to November). Readers asked why it is turned away (98.7% CAISO's economic category, 82.7% local congestion:
  round_y32.md) and whether the clock makes the shift (Pacific clock hours, named by the hour they begin; the shift holds in the
  months of standard time and of daylight time apart). The run sets each hour's share of its year, 2019 against 2026, so the
  shift shows with the growth taken out; the bars give 2026's amount in each hour.
- Y14 (for the trade): Texas's connection agreements (q629): 54.6 GW signed in 2025, nearly twice 2024's 29.0 GW. 177 GW of the
  country's agreements carry no year (PJM, SPP, the Southeast, most of the West), so no share of the US is said, and the grids'
  bars draw only the agreements with a year, as the source line says.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ah.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ah.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {}
for nm_ in ("answersAH.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def hl(h):
    h %= 24
    return "midnight" if h == 0 else "noon" if h == 12 else f"{h % 12} {'am' if h < 12 else 'pm'}"


# ---- Y13: the hour California turns away the most solar (q627) -------------------------------------------------------------------
def curtail_hour():
    f = F["q627"]
    H = {y: collections.defaultdict(float) for y in (2019, 2026)}
    M = {y: set() for y in (2019, 2026)}
    for r in rows("q627"):
        if r["role"] in ("h2019", "h2026"):
            y = int(r["role"][1:])
            H[y][int(r["label"][1:])] += float(r["value"]); M[y].add(r["ts_utc"][:7])
    hrs = list(range(24))
    T = {y: sum(H[y].values()) for y in H}
    SH = {y: {h: 100 * H[y][h] / T[y] for h in hrs} for y in H}
    same("curtailhr: months held, 2019 the whole year, 2026 January to November", (len(M[2019]), len(M[2026]), max(M[2026])), (12, 11, "2026-11"))
    check("curtailhr: 2026 January to November as route 1", T[2026], f["h2026_all"], tol=1e-3)
    top = {y: max(hrs, key=lambda h: H[y][h]) for y in H}
    same("curtailhr: the top hour, 2019 noon and 2026 2 pm, as route 1", (f"h{top[2019]:02d}", f"h{top[2026]:02d}"), (f["top_hour_2019"], f["top_hour_2026"]))
    check("curtailhr: 2019 top hour's share as route 1", SH[2019][top[2019]], f["top_hour_share_pct_2019"], tol=1e-9)
    check("curtailhr: 2026 top hour's share as route 1", SH[2026][top[2026]], f["top_hour_share_pct_2026"], tol=1e-9)
    check("curtailhr: 2 pm to 4 pm share 2026 as route 1", SH[2026][14] + SH[2026][15], f["h14_h15_share_pct_2026"], tol=1e-9)
    same("curtailhr: said: 14.1% (2019, noon), 12.3% (2026, 2 pm), 24% from 2 pm to 4 pm, 5.1 TWh, 49% more than January to November 2025",
         (round(SH[2019][12], 1), round(SH[2026][14], 1), round(SH[2026][14] + SH[2026][15]), round(T[2026] / 1e6, 1), round(f["pct_2026_on_2025_jan_nov"])),
         (14.1, 12.3, 24, 5.1, 49))
    same("curtailhr: 2026's share at noon is below 2 pm's; 2019's at 2 pm below noon's", (SH[2026][12] < SH[2026][14], SH[2019][14] < SH[2019][12]), (True, True))
    S.CHECKS.append("note curtailhr: share by hour 2019 " + str({h: round(SH[2019][h], 1) for h in hrs if SH[2019][h] >= 0.05}))
    S.CHECKS.append("note curtailhr: share by hour 2026 " + str({h: round(SH[2026][h], 1) for h in hrs if SH[2026][h] >= 0.05}))
    S.CHECKS.append("note curtailhr: GWh by hour 2026 " + str({h: round(H[2026][h] / 1e3) for h in hrs if H[2026][h] >= 50}))
    src = ("Source: California ISO (production and curtailments data to 2025; daily renewable reports in 2026) via ERW (caiso_curtailment_profile). "
           "Solar power turned away (curtailed), by Pacific clock hour; 2019 the whole year, 2026 January to November.")
    xt = [{"i": h, "label": hl(h)} for h in (0, 6, 12, 18)] + [{"i": 23, "label": "11 pm"}]
    # Reels (13:46): still 35% empty over the night hours. The Reels draw only the hours either year holds any of, said in the source line
    nz = [h for h in hrs if SH[2019][h] > 0 or SH[2026][h] > 0]
    hr_ig = list(range(min(nz), max(nz) + 1))
    same("curtailhr: the hours outside those drawn in the Reels hold nothing in either year",
         sum(SH[y][h] for y in (2019, 2026) for h in hrs if h not in hr_ig), 0.0)
    h0 = hr_ig[0]
    sh19 = SH[2019][14] + SH[2019][15]
    S.CHECKS.append(f"note curtailhr: Reels hours {hl(hr_ig[0])} to {hl(hr_ig[-1] + 1)}; 2 pm to 4 pm share 2019 {sh19:.1f}")
    ig_share = dict(REELS["ig"], titleLines=3, scale=1.3,
                    source=src + f" Each year's hours add to 100%; none before {hl(hr_ig[0])} or from {hl(hr_ig[-1] + 1)} in either year.",
                    x=[f"from {hl(h)} to {hl(h + 1)}" for h in hr_ig],
                    xTicks=[{"i": h - h0, "label": hl(h)} for h in (6, 9, 12, 15, 18) if h in hr_ig],
                    yMax=15, yTicks=[{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15%"}],
                    series=[{"name": "", "tone": "cardinal", "values": [round(SH[2026][h], 4) for h in hr_ig]},
                            {"name": "", "tone": "mark", "values": [round(SH[2019][h], 4) for h in hr_ig]}],
                    holdI=top[2026] - h0,
                    notes=[{"i": 16 - h0, "text": ["2026"], "dx": 24, "dy": -6, "anchor": "left", "tone": "cardinal", "series": 0},
                           {"i": 9 - h0, "text": ["2019"], "dx": -24, "dy": -6, "anchor": "right", "tone": "ink", "series": 1},
                           # 13:48: in short lines after 6 pm, where both years are under 0.6%
                           {"i": 15 - h0, "at": "plot", "px": 1.0, "py": 0.94, "text": ["2 pm to", "4 pm:", "24% of", "2026's,", f"{sh19:.0f}% of", "2019's"],
                            "anchor": "right", "tone": "cardinal", "series": 0}],
                    endWords=["Most in 2026:", "2 pm to 3 pm", "Most in 2019:", "noon to 1 pm"], endAt={"px": 0.98, "py": 0.06})
    put({"id": "curtailhr_share", "kind": "run",
         "title": "When in the day California turns away the most solar power, 2019 against 2026",
         "titleLines": 3, "source": src + " Each year's hours add to 100%.",
         "x": [f"from {hl(h)} to {hl(h + 1)}" for h in hrs], "xTicks": xt,
         "runYMin": 0, "yMax": 16, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15%"}],
         "noBand": True,
         "series": [{"name": "", "tone": "cardinal", "values": [round(SH[2026][h], 4) for h in hrs]},
                    {"name": "", "tone": "mark", "values": [round(SH[2019][h], 4) for h in hrs]}],
         # first stills (12:10): "2026" met the closing words, and the figure ended on 11 pm (0.0%): holdI names 2 pm at the end
         "notes": [{"i": 16, "text": ["2026"], "dx": 24, "dy": -6, "anchor": "left", "tone": "cardinal", "series": 0},
                   {"i": 9, "text": ["2019"], "dx": -24, "dy": -6, "anchor": "right", "tone": "ink", "series": 1},
                   # first films (12:20): 28% empty (Reels 37%); the evening space holds the 2 pm to 4 pm share, checked above (24)
                   {"i": 15, "at": "plot", "px": 0.8, "py": 0.62, "text": ["2 pm to 4 pm:", "24% of 2026's"], "anchor": "left", "tone": "cardinal", "series": 0}],
         "holdI": top[2026],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of 2026's turned-away solar\nwas in the hour"},
         "endWords": ["Most in 2026: 2 pm to 3 pm", "Most in 2019: noon to 1 pm"],
         "endAt": {"px": 0.37, "py": 0.11},
         "frames": 300,
         # first Reels film (12:22): the closing words ran off the left edge at px 0.37
         # Reels (13:43): the closing words sat on the top gridline and 35% of the frame was empty: ig_share above
         "shapes": {"ig": ig_share, "x": {"scale": 1.08}},
         "facts": {"question": "q627", "share_2019": SH[2019], "share_2026": SH[2026]}})
    # first films (12:20 and 12:24): the night hours left a third of the frame empty, and in Reels the figure ran into the tall bars.
    # The bars run from 5 am to 9 pm: every hour outside them is exactly zero in 2026 (checked here), as the source line says.
    hb = list(range(5, 21))
    same("curtailhr: 2026's hours before 5 am and from 9 pm hold nothing", sum(H[2026][h] for h in hrs if h not in hb), 0.0)
    put({"id": "curtailhr_bars", "kind": "bars",
         "title": "Solar power California turned away in each hour of the day, January to November 2026",
         "titleLines": 3, "source": src.replace("; 2019 the whole year, 2026 January to November.", ", January to November 2026; none before 5 am or from 9 pm."),
         "rows": [{"label": hl(h), "value": round(H[2026][h] / 1e3, 4), "display": f"{H[2026][h] / 1e3:.0f}" if h == top[2026] else "",
                   "tone": "cardinal" if h == top[2026] else "ink", "tick": h in (6, 12, 18), "name": f"from {hl(h)} to {hl(h + 1)}"} for h in hb],
         "holdRow": hb.index(top[2026]),
         # first films (12:20): 33% empty (Reels 38%) over the night hours; they hold 2019's hour and the total, both checked above
         "notes": [{"i": 0, "dx": -24, "dy": -300, "anchor": "left", "tone": "ink", "series": 0, "text": ["In 2019 the most", "was from noon", "to 1 pm"]},
                   {"i": len(hb) - 1, "dx": 24, "dy": -300, "anchor": "right", "tone": "ink", "series": 0, "text": ["5.1 TWh in all,", "49% more than", "Jan. to Nov. 2025"]}],
         "yMax": 700, "yTicks": [{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400"}, {"v": 600, "label": "600 GWh"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " GWh", "series": 0, "words": "of solar turned away in 2026,\nJanuary to November,"},
         "frames": 300,
         # Reels (13:43): the four-line title ran into the figure and the notes sat on bars. The figure goes inside the plot, over bars
         # drawn to 960 GWh (it is 312 px tall and spans the bars from 6 am to 4 pm); the same two notes, in short lines, over the evening hours
         # Reels (13:46): 27% empty: each bar's GWh written over it in the Reels (the figures drawn, from the same table)
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True, yMax=880,
                               # 13:50: 26% empty at 960; at 880 the figure's words still clear every bar (they end left of 2 pm's), and the axis words stop at 400
                               yTicks=[{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400 GWh"}],
                               rows=[{"label": hl(h), "value": round(H[2026][h] / 1e3, 4), "display": f"{H[2026][h] / 1e3:.0f}",
                                      "tone": "cardinal" if h == top[2026] else "ink", "tick": h in (6, 8, 10, 12, 14, 16, 18, 20), "name": f"from {hl(h)} to {hl(h + 1)}"} for h in hb],
                               # 13:52: 26% empty (59 of 228 squares); the space over 5 to 7 am says what the hours before hold (checked above: nothing)
                               notes=[{"i": 0, "dx": -20, "dy": -575, "anchor": "left", "tone": "ink", "series": 0, "text": ["None before", "5 am"]},
                                      {"i": len(hb) - 1, "dx": 24, "dy": -68, "anchor": "right", "tone": "ink", "series": 0, "text": ["In 2019", "the most:", "noon to", "1 pm"]},
                                      {"i": len(hb) - 1, "dx": 24, "dy": -340, "anchor": "right", "tone": "ink", "series": 0,
                                       "text": ["5.1 TWh", "in all,", "49% more", "than Jan.", "to Nov.", "2025"]}]), "x": {"scale": 1.08}},
         "facts": {"question": "q627", "gwh_2026": {str(h): H[2026][h] / 1e3 for h in hrs}}})


# ---- Y14: Texas's connection agreements (q629) ---------------------------------------------------------------------------------
def agreements():
    f = F["q629"]
    E = {}; G = {}; US = None
    for r in rows("q629"):
        if r["role"] == "d_ercot":
            E[int(r["label"])] = float(r["value"])
        elif r["role"] == "g25":
            G[r["label"]] = float(r["value"])
        elif r["role"] == "us25":
            US = float(r["value"])
    ys = list(range(2015, 2026))
    same("ercotia: ERCOT's years held, 2015 to 2025", sorted(E), ys)
    check("ercotia: 2025 as route 1", E[2025], f["top_mw_2025"], tol=1e-6)
    check("ercotia: 2024 as route 1", E[2024], f["top_mw_2024"], tol=1e-6)
    check("ercotia: CAISO 2025 as route 1", G["caiso"], f["caiso_mw_2025"], tol=1e-6)
    check("ercotia: MISO 2025 as route 1", G["miso"], f["miso_mw_2025"], tol=1e-6)
    same("ercotia: said: 54.6 GW, 29.0 GW, nearly twice (1.9), the most of ERCOT's years; CAISO 31.0 next among the dated; the top grid",
         (round(E[2025] / 1e3, 1), round(E[2024] / 1e3, 1), round(E[2025] / E[2024], 1), max(ys, key=lambda y: E[y]),
          round(G["caiso"] / 1e3, 1), sorted(G, key=lambda k: -G[k])[:2], f["top_grid"]),
         (54.6, 29.0, 1.9, 2025, 31.0, ["ercot", "caiso"], "ercot"))
    check("ercotia: the dated grids' 2025 add to the US's dated 2025", sum(G.values()), US, tol=0.02)
    same("ercotia: said (a note): 2015 to 2019 each under 2 GW", max(E[y] for y in range(2015, 2020)) < 2000, True)
    src = ("Source: Lawrence Berkeley National Laboratory, Queued Up (2026 edition, through 2025) via ERW (interconnection_agreements_by_grid). "
           "Power plants and batteries with a grid connection agreement signed in each year, GW; an agreement is not a built plant.")
    put({"id": "ercotia_bars", "kind": "bars",
         "title": "New power plants and batteries signing to connect to Texas's grid each year, 2015 to 2025",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(E[y] / 1e3, 4), "display": f"{E[y] / 1e3:.1f}" if y >= 2020 else "",
                   "tone": "cardinal" if y == 2025 else "ink", "tick": y in (2015, 2018, 2021, 2023, 2025), "name": str(y)} for y in ys],
         "yMax": 57, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40 GW"}],   # 57 (was 60): 26% empty
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "signed to connect\nto Texas's grid in"},
         # first film (12:20): 40% empty over the short early bars; they hold two checked comparisons
         "notes": [{"i": 2, "dy": -60, "tone": "ink", "series": 0, "text": ["2015 to 2019:", "under 2 GW a year"]},
                   {"i": 6, "dy": -330, "tone": "cardinal", "series": 0, "text": ["2025: nearly twice", "2024's 29.0 GW"]}],
         # second film (12:24): 31% empty; 2024's level drawn across, checked above
         "ref": {"v": round(E[2024] / 1e3, 4), "label": "2024: 29.0 GW"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3, tickerIn=True), "x": {"scale": 1.14}},
         "facts": {"question": "q629", "ercot_mw": {str(y): E[y] for y in ys}}})
    names = {"iso_ne": "New England", "miso": "Midwest (MISO)", "caiso": "California", "ercot": "Texas"}
    order = ["iso_ne", "miso", "caiso", "ercot"]     # the figure ends on the last bar: Texas last
    same("ercotia: the West's dated 2025 (0.4 GW) and New York's (none) are left out and said", (round(G["west"] / 1e3, 1), "nyiso" in G), (0.4, False))
    put({"id": "ercotia_grids", "kind": "bars",
         "title": "New power plants and batteries that signed to connect in 2025, by American grid",
         "titleLines": 3,
         # first stills (12:16): the source ran off the frame; said shorter
         "source": ("Source: Lawrence Berkeley National Laboratory, Queued Up (2026 edition) via ERW (interconnection_agreements_by_grid). GW with a "
                    "connection agreement signed in 2025, only those that carry a year: PJM, SPP and the Southeast give none. Not built plants."),
         "rows": [{"label": names[k], "value": round(G[k] / 1e3, 4), "display": f"{G[k] / 1e3:.1f}", "tone": "cardinal" if k == "ercot" else "ink", "tick": True,
                   "name": names[k]} for k in order],
         "yMax": 57, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "signed to connect in 2025,"},
         # first film (12:20): 37% empty over New England; it holds what is not drawn (the source line says it too)
         "notes": [{"i": 0, "dy": -150, "tone": "ink", "series": 0, "text": ["Not drawn: PJM,", "SPP and the", "Southeast, whose", "agreements", "carry no year"]},
                   # second film (12:24): 33% empty over the Midwest and California; Texas's 2024, checked above
                   {"i": 1, "dx": 110, "dy": -150, "tone": "cardinal", "series": 0, "text": ["Texas in 2024:", "29.0 GW"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": {"scale": 1.12}},
         "facts": {"question": "q629", "mw_2025_dated": {k: G[k] for k in order}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    curtail_hour()
    agreements()
    with open(os.path.join(HERE, "specs_check_ah.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
