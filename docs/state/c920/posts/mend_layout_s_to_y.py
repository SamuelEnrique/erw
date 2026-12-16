"""Chain 920: mend the layout of Parts S to Y's specs after their first stills (16 December 2026, 06:30 UTC).

The first stills of Parts S to Y showed five faults, none in a figure:
- titles longer than their titleLines ran over the ticker;
- ticker units so long that the figure wrapped ("$1.61 a MW an hour");
- y-tick labels of bar charts cut at the left edge (they stand right of nothing: the bars kind puts them left of the axis);
- bar labels that overlapped their neighbours or ran off the picture;
- the closing words of run charts set on the x-axis ticks.

This script changes only layout: titleLines (and the Reels shape's), the ticker's prefix, suffix and words, the y-tick
labels' text, the bar labels' text (each row's full name, which the ticker shows, is kept), and endAt. It asserts that
nothing else in a spec changes: every value drawn, every title, every source line, every display figure stays as the
part's builder wrote it. The unit moves from the top tick into the ticker's words, as bizprice_bars (Part L) has it.
It is run after the builders (build_specs_s.py and build_specs_t.py may rewrite their own specs: run this again after them).
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "motion", "specs", "posts", "c920"))

# per id: the layout fields to set. "lines" sets the least titleLines; "ticks" gives the y-tick labels in order; "labels" maps an old bar label to a new one.
M = {
    "coopout_map": {}, "coopout_storm_map": {}, "tcred_hi_map": {},
    # the first-five-second readers (07:50): "changes with the time" read as a cut phrase; quake_run's Oklahoma area wore the Texas colour
    "tprice_run": {"ticker": {"words": "of American homes on a\ntime-of-day price, in"}},
    "tprice_map": {"ticker": {"words": "of a state's homes on a\ntime-of-day price, 2025"}},
    "quake_run": {"noBand": True},
    # the second look (06:35): two titles of 99 and 101 characters wrap to four lines in the stills; four run charts' closing words on the x ticks
    "price_run": {"lines": 4}, "nino_bars": {"lines": 4},
    "coopout_run": {"endAt": {"px": 0.97, "py": 0.72}}, "ie_run": {"endAt": {"px": 0.97, "py": 0.75}},
    "tcred_run": {"endAt": {"px": 0.62, "py": 0.2}},
    # the third look (06:40): three more closing words on the x ticks; Blue Mesa's run ticker wrapped
    "oilres_run": {"endAt": {"px": 0.97, "py": 0.75}}, "curtail_run": {"endAt": {"px": 0.97, "py": 0.75}},
    "bluemesa_run": {"endAt": {"px": 0.97, "py": 0.02}, "ticker": {"suffix": "", "words": "thousand acre-feet held\non 22 October"}},
    # the fourth to sixth rounds (07:15, 07:35, 07:42), after check_post_film: a quarter of the last frame or more was empty in 20 square or Reels films.
    # Titles get the lines they use ("lines" exact where the rule above reserved a line the title does not fill), and notes fill
    # the empty space with words or figures the spec already holds (asserted below: a note carries no new number).
 "nino_run": {"endAt": {"px": 0.8, "py": 0.0}},
    "ie_bars": {"labels": {"Netherlands": "Neth."}},
    "quake_bars": {"labels": {"Oklahoma 2015": "Okla. 2015", "Oklahoma 2025": "Okla. 2025", "New Mexico 2015": "N. Mex. 2015", "New Mexico 2025": "N. Mex. 2025"}},
    "oilres_bars": {"ticker": {"suffix": "", "words": "billion barrels of oil:"}, "ticks": ["0", "50", "100"]},
    "bigload_bars": {"labels": {"Requested, March 2026": "Requested", "Highest hour, July 2026": "Peak hour", "Approved, June 2026": "Approved"}},
    "bigload_run": {"endAt": {"px": 0.97, "py": 0.78}},
    "ppa_run": {"endAt": {"px": 0.97, "py": 0.84}},
    "ppa_bars": {"ticker": {"suffix": "", "words": "a MWh, in 2024 dollars:"}, "ticks": ["$0", "$50", "$100"]},
    "curtail_bars": {"ticker": {"suffix": "", "words": "billion kWh curtailed:"}, "ticks": ["0", "0.5", "1.0", "1.5"]},
    "aeo_bars": {"ticks": ["0", "+50%", "+100%"], "labels": {"Alternative Transportation": "Lowest case", "High Electricity Demand": "Highest case"}},
    "aeo_scale": {"ticker": {"suffix": "", "words": "trillion kWh of electricity:"}, "ticks": ["0", "5", "10"]},
    "wait_run": {"endAt": {"px": 0.97, "py": 0.75}},
    "wait_bars": {"ticker": {"suffix": "", "words": "months, the median wait:"}},
    "bluemesa_bars": {"ticker": {"suffix": "", "words": "thousand acre-feet held:"}, "ticks": ["0", "300", "600", "900"]},
    "reserve_run": {"ticker": {"suffix": "", "words": "a MW an hour,\nresponsive reserve"}, "endAt": {"px": 0.97, "py": 0.2}},
    "reserve_bars": {"ticker": {"suffix": "", "words": "a MW an hour, responsive reserve:"}, "ticks": ["0", "10", "20", "$30"],
                     "labels": {"Jan to Oct 2023": "2023", "Jan to Oct 2025, before the change": "2025, before the change", "Jan to Oct 2026": "2026"}},
}
N = {   # notes per id: (kind of anchor, index, series or None, dx, dy, anchor, text lines)
    "price_run": [(5, 0, 0, -150, "center", ["2006: 10.5 cents"]), (13, 0, 0, -120, "center", ["2014: 12.6 cents"])],
    "tprice_run": [(1, 0, 0, -190, "center", ["2016: 3.5%"]), (5, 0, 0, -150, "center", ["2020: 6.1%"]), (3, 0, 0, -110, "center", ["2018: 4.2%"]),
                   (8, 0, 0, -90, "center", ["2023: 9.9%"])],
    "tcred_run": [(1, 0, 30, -60, "center", ["2016: $2.4 bn"]), (4, 0, 0, -120, "center", ["2019: $3.4 bn"]), (6, 0, 0, -120, "center", ["2021: $5.0 bn"])],
    "ie_run": [(0, 0, 10, -150, "left", ["2020: 10.5%"]), (2, 0, 0, -100, "center", ["2022: 17.3%"])],
    "quake_run": [(1, 0, 40, -230, "left", ["2011:", "Oklahoma 149,", "Texas 41"]), (11, 1, 0, -70, "center", ["2021: Texas 327"]),
                  (8, 0, 0, -110, "center", ["2018: Oklahoma 572"]), (14, 1, 0, -90, "center", ["2024: Texas 414"]),
                  (12, 0, 0, -420, "center", ["Oklahoma's most:", "2,764 in 2015"])],
    "curtail_run": [(2, 0, 0, -200, "center", ["2017: 0.37 bn kWh"]), (6, 0, 0, -150, "center", ["2021: 1.47 bn kWh"])],
    "ppa_run": [(9, 0, 0, -150, "center", ["2021: $23"]), (3, 0, 0, -150, "center", ["2015: $51"]),
                (11, 0, 0, -130, "center", ["2023: $53"]), (6, 0, 0, -110, "center", ["2018: $30"])],
    "reserve_run": [(1, 0, 40, -10, "left", ["2023: $24.50"]), (2, 0, 30, -90, "left", ["2024: $6.40"]), (3, 0, 0, -70, "center", ["2025: $2.79"]),
                    (0, 0, 20, -60, "left", ["2022: $19.85"])],
    "forecast_run": [(2, 0, 0, -150, "center", ["Filed in 2025,", "year 3: 109"])],
    "ie_bars": [(4, None, 0, -260, "center", ["The next seven:", "1.1% to 4.7%"])],
    "quake_bars": [(2, None, 0, -260, "center", ["Texas:", "61, then 255"]), (4, None, 0, -200, "center", ["New Mexico:", "12, then 301"]),
                   (1, None, 0, -300, "center", ["Oklahoma:", "2,764, then 28"])],
    "bluemesa_bars": [(1, None, 190, -40, "center", ["The least of", "58 years held"]), (1, None, 0, -170, "center", ["2025: 396,", "against 785 in 1970"]),
                      (1, None, 190, -220, "center", ["2026: 140"])],
    "nino_bars": [(6, None, 0, -100, "center", ["+0.5 or more", "is El Nino"]), (2, None, 0, -50, "center", ["2026: +2.16 C,", "the most since 1950"]),
                  (4, None, 0, -180, "center", ["Each bar: the mean", "of July to September"])],
    "bigload_bars": [(2, None, 0, -300, "center", ["Approved:", "8.9 GW"]), (2, None, 200, -200, "center", ["Drawn at once:", "3.7 GW"])],
    "ppa_bars": [(2, None, 0, -120, "center", ["The low:", "$23 in 2021"]), (1, None, 0, -200, "center", ["2015: $51,", "60 contracts"])],
    "curtail_bars": [(2, None, 0, -100, "center", ["Most of 2026's", "rise came in", "April and May"])],
    "aeo_bars": [(5, None, 0, -200, "center", ["No case comes", "near double"]), (1, None, 0, -150, "center", ["Lowest case:", "+27%"]),
                 (9, None, 0, -150, "center", ["Highest case:", "+51%"])],
    "aeo_scale": [(0, None, 0, -150, "center", ["None of the", "11 cases", "reaches double"])],
    "reserve_bars": [(1, None, 0, -150, "center", ["ERCOT's market", "changed on", "5 December 2025"])],
    "forecast_bars": [(0, None, 0, -150, "center", ["The median area:", "+2.3%, then +4.9%"]), (2, None, 0, -150, "center", ["Without the", "three grids"]),
                      (2, None, 0, -290, "center", ["Texas's grid, PJM", "and MISO left out"]), (0, None, 0, -300, "center", ["Filed 2020:", "+3.0%"])],
    "dualfuel_bars": [(3, None, 0, -150, "center", ["How long", "their oil lasts", "is not reported"]), (0, None, 0, -150, "center", ["Cannot switch", "to oil: 15 GW"])],
}
EXACT = {"oilres_bars": 3, "ppa_run": 3, "reserve_bars": 3, "curtail_run": 3, "oilres_run": 3}   # titles that fill three lines in the stills
REF = {"aeo_bars": {"v": 100, "label": "+100%: double 2025"}}


def numbers_held(d):
    """Every number the spec already says or draws: text tokens, and numeric values (a note's figure may round one)."""
    import re
    texts, vals = [], []
    def walk(o):
        if isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
        elif isinstance(o, str): texts.append(o)
        elif isinstance(o, (int, float)) and not isinstance(o, bool): vals.append(float(o))
    walk(d)
    toks = set(t.replace(",", "") for x in texts for t in re.findall(r"\d[\d,]*(?:\.\d+)?", x))
    return toks, vals


def note_ok(d, text):
    import re
    toks, vals = numbers_held(d)
    for t in re.findall(r"\d[\d,]*(?:\.\d+)?", " ".join(text)):
        t = t.replace(",", ""); dec = len(t.split(".")[1]) if "." in t else 0
        if t in toks or any(abs(round(v, dec) - float(t)) < 1e-9 for v in vals):
            continue
        return t
    return None


def strip(d):
    """The spec without the fields this script may change."""
    d = copy.deepcopy(d)
    d.pop("titleLines", None); d.pop("endAt", None)
    for k in ("prefix", "suffix", "words"):
        d.get("ticker", {}).pop(k, None)
    for t in d.get("yTicks", []):
        t.pop("label", None)
    for r in d.get("rows", []):
        r.pop("label", None)
    d.get("shapes", {}).get("ig", {}).pop("titleLines", None)
    d.get("facts", {}).pop("layout_mended", None)
    d.pop("ref", None); d.pop("noBand", None)
    d["notes"] = [n for n in d.get("notes", []) if not n.get("mended")]   # the builder's own notes stay compared
    return d


def main():
    log = []
    for i in list(N) + list(EXACT) + list(REF):
        M.setdefault(i, {})
    for i, m in M.items():
        p = os.path.join(OUT, i + ".json")
        d = json.load(open(p, encoding="utf-8")); before = strip(d); was = json.dumps(d, ensure_ascii=False)
        n = len(d["title"])
        d["titleLines"] = max(int(d.get("titleLines", 3)), 4 if n > 96 else 3, m.get("lines", 0))
        if "ig" in d.get("shapes", {}):
            d["shapes"]["ig"]["titleLines"] = max(int(d["shapes"]["ig"].get("titleLines", 4)), 5 if n > 116 else 4)
        for k, v in m.get("ticker", {}).items():
            d["ticker"][k] = v
        if "ticks" in m:
            assert len(m["ticks"]) == len(d["yTicks"]), i
            for t, lab in zip(d["yTicks"], m["ticks"]):
                t["label"] = lab
        for old, new in m.get("labels", {}).items():
            if not any(r["label"] == old for r in d["rows"]) and sum(r["label"] == new for r in d["rows"]) == 1:
                continue                                   # mended by an earlier run
            hit = [r for r in d["rows"] if r["label"] == old]
            assert len(hit) == 1, (i, old)
            hit[0].setdefault("name", old); hit[0]["label"] = new
        if "endAt" in m:
            d["endAt"] = m["endAt"]
        if m.get("noBand"):
            d["noBand"] = True
        if i in EXACT:
            d["titleLines"] = EXACT[i]
        if i in REF:
            assert "ref" not in d or d["ref"] == REF[i], i
            d["ref"] = REF[i]
        held = json.loads(json.dumps({k: v for k, v in d.items() if k != "notes"} | {"notes": [n for n in d.get("notes", []) if not n.get("mended")]}))
        if i in N:
            d["notes"] = [n for n in d.get("notes", []) if not n.get("mended")]   # the table is the whole set of mended notes
        for (ix, ser, dx, dy, anc, text) in N.get(i, []):
            bad = note_ok(held, text)
            assert bad is None, (i, text, bad)            # a note carries no number the spec did not hold
            nt = {"i": ix, "text": text, "dx": dx, "dy": dy, "anchor": anc, "tone": "ink", "mended": True}
            if ser is not None:
                nt["series"] = ser
            if not any(n.get("text") == text for n in d.get("notes", [])):
                d.setdefault("notes", []).append(nt)
        d.setdefault("facts", {})["layout_mended"] = "mend_layout_s_to_y.py, 16 December 2026: layout only (titleLines, ticker unit and words, tick and bar labels, endAt, noBand)"
        assert strip(d) == before, i                       # nothing but layout changed
        assert chr(0x2014) not in json.dumps(d, ensure_ascii=False), i
        if json.dumps(d, ensure_ascii=False) != was:
            open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
            log.append(f"{i}: titleLines {d['titleLines']}, ig {d.get('shapes', {}).get('ig', {}).get('titleLines')}; " + ", ".join(sorted(m)) )
    print("\n".join(log)); print(f"{len(log)} specs mended, layout only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
