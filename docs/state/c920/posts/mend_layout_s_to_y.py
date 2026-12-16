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
    "coopout_map": {}, "coopout_storm_map": {}, "tprice_run": {}, "tprice_map": {}, "tcred_hi_map": {},
    # the second look (06:35): two titles of 99 and 101 characters wrap to four lines in the stills; four run charts' closing words on the x ticks
    "price_run": {"lines": 4}, "nino_bars": {"lines": 4},
    "coopout_run": {"endAt": {"px": 0.97, "py": 0.72}}, "ie_run": {"endAt": {"px": 0.97, "py": 0.75}},
    "tcred_run": {"endAt": {"px": 0.62, "py": 0.2}},
    # the third look (06:40): three more closing words on the x ticks; Blue Mesa's run ticker wrapped
    "oilres_run": {"endAt": {"px": 0.97, "py": 0.75}}, "curtail_run": {"endAt": {"px": 0.97, "py": 0.75}},
    "bluemesa_run": {"endAt": {"px": 0.97, "py": 0.02}, "ticker": {"suffix": "", "words": "thousand acre-feet held\non 22 October"}}, "nino_run": {"endAt": {"px": 0.8, "py": 0.0}},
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
    "reserve_run": {"ticker": {"suffix": "", "words": "a MW an hour,\nresponsive reserve"}, "endAt": {"px": 0.97, "py": 0.35}},
    "reserve_bars": {"ticker": {"suffix": "", "words": "a MW an hour, responsive reserve:"}, "ticks": ["0", "10", "20", "$30"],
                     "labels": {"Jan to Oct 2023": "2023", "Jan to Oct 2025, before the change": "2025, before the change", "Jan to Oct 2026": "2026"}},
}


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
    return d


def main():
    log = []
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
        d.setdefault("facts", {})["layout_mended"] = "mend_layout_s_to_y.py, 16 December 2026: layout only (titleLines, ticker unit and words, tick and bar labels, endAt)"
        assert strip(d) == before, i                       # nothing but layout changed
        assert chr(0x2014) not in json.dumps(d, ensure_ascii=False), i
        if json.dumps(d, ensure_ascii=False) != was:
            open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
            log.append(f"{i}: titleLines {d['titleLines']}, ig {d.get('shapes', {}).get('ig', {}).get('titleLines')}; " + ", ".join(sorted(m)) )
    print("\n".join(log)); print(f"{len(log)} specs mended, layout only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
