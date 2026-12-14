"""Chain 910: append this chain's section to docs/methods/research_typed_questions.md (once; nothing above it is changed).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_append.py

The six builders' lines are read from runs/c910/method_lines.txt (runs/c910/method_lines.py gathers them from the
builders' reports); the four lines of the main session and the section's head and foot are written here.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = os.path.join(HERE, "..", "..", "docs", "methods", "research_typed_questions.md")
HEAD = "## Answers for decision questions: the thirty (chain 910, 14 December 2026)"
with open(NOTE, encoding="utf-8", newline="") as f:
    s = f.read()
if HEAD in s:
    sys.exit("the section is already in the note; nothing written")
nl = "\r\n" if "\r\n" in s else "\n"
with open(os.path.join(HERE, "method_lines.txt"), encoding="utf-8") as f:
    built = f.read().strip()

MINE = """- **A flat load on each grid, dollars and tons** (`q_flat_load_dollars_tons`): a load of a stated MW in every hour (1 MW when none is named, said) on ERCOT, CAISO and SPP. The dollars: the day-ahead hourly price at each grid's main hubs as the flat-load card reads them (`ercot_all_hub_prices_history`, `iso_hub_prices_history` and `iso_dam_hub_prices`, CAISO's, ERCOT's and SPP's rows only; ERCOT's hub average, the plain mean of CAISO's SP15 and NP15 and of SPP's North and South hubs). The tons: each hour's energy at the balancing authority's average rate (`carbon_intensity_hourly`, `intensity_demand`, EIA-930's CO2 of the electricity consumed over demand; ERCO, CISO, SWPP), the rate the decision record uses. It gives what the question asks: the dollars, the tons, or both. A calendar year named, or the twelve whole months to the latest whole month every series asked for holds, on the UTC clock. A grid is kept only when it holds what is asked in at least 95 percent of the period's hours (a grid under that is named with its count and left out; the rule is 95 and not 99 because the hourly rate is held for 98.9 percent of 2025's hours in ERCOT and 98.4 in CAISO); the grids kept are compared over the same hours, the count and its share are in the card's first sentence, the months under 99 percent are named, and no hour is filled. Energy only: no transmission, capacity, delivery or ancillary charge. An average rate is not the marginal plant's: the tons are what the grid's average MWh carried, not what adding the load would add.
- **The daily price gap at ERCOT's hubs** (`q_battery_spread_hubs`): `ercot_all_hub_prices_history`, real-time, the four trading hubs (North, Houston, South, West; the hub average and the bus average are not ranked). An hour's price is the plain mean of its 15-minute intervals, on Central prevailing time; a day's gap is the mean of its N dearest hours less the mean of its N cheapest (N one to eight, four when none is named, said); the hub's figure is the plain mean of the daily gaps over a year named or the twelve whole months to the latest whole month held, every hub at 99 percent of its intervals, a day counted when every hub holds 23 of its hours. A spread of prices, not what a battery earned: no round-trip loss, cycle limit, ancillary service or node.
- **Years the Texas evening premium was above or below a level** (`q_premium_years_count`): `ercot_peak_premium_annual`, HB_BUSAVG, `peak_minus_midday_median`, the last two to twelve whole years (five when none is named) or the years since one named, each with every 15-minute interval held; "above" and "below" are strict, "at least" and "at most" take the level itself; a span it does not read ("the last twenty years") is refused, not answered with five.
- **From interconnection request to operation, grid against grid** (`q_interconnection_time_grids`): the one-grid answer's table and figure (`interconnection_durations`, Berkeley Lab), for two or three grids named, the same fuel and the same years of operation, each with at least five projects; the medians and quartiles side by side and the medians' difference. The one-grid answer keeps every question naming one grid."""

FOOT = """**Also on this chain.** A card's read day is the newest read its table's header records: the `Retrieved:` line, or the later `Appended:` and newest-run lines the hub histories' daily append writes (`research_common.header_retrieved`; `build_coverage.last_run`'s rule since chain 840). Two stored cards said "read 2026-09-26" of `ercot_all_hub_prices_history` while using its hours to December (`docs/reviews/research-editor-read-2026-12-14.md`). Three refusals that named nothing now say why (`engine_places.NOT_HELD`): Northern Virginia, Loudoun, Ashburn and Dominion's zone are in PJM, whose prices are not held; the deal tracker and the data center tracker rest on news outlets' text and are "license needed".

**The thirty** (`warehouse/analysis/research/thirty_c910.json`, written and committed at 11:28 UTC on 14 December 2026 before any table was opened for them or the engine run on them; outcomes in `thirty_c910_results.json`; read one by one in `docs/reviews/research-thirty-2026-12-14.md`). Asked with no model (`RESEARCH_GENERAL=off`). Six the warehouse must refuse (advice, PJM twice, New York, the two trackers): all six refused by name. Of the 24 it can answer: 17 answered, every number reprinted by the card's Python file and the headline figures recomputed by hand with the `csv` module from the table's own file (`runs/c910/handcheck_*.py`); 7 refused, each because it sets one place, hub, fuel or grid against another and the written answer reads one at a time. Before these answers the engine gave 9 answers to the thirty, 6 to the question asked and 3 to a neighbouring one. The tables were this machine's copies, restored on the day from the archive and Redivis; the stored figures for the page are the data machine's to compute. Stata is on no machine of the ERW: each do-file is written and not run."""

text = nl + nl + HEAD + nl + nl + ("Thirty decision questions in the words of a developer, a lender, a large-load buyer and a venture investor called for these written answers. "
                                   "Each keeps the rules of the earlier ones: it reads the place, the period and the measure from the question, says on the card what it answered, "
                                   "and refuses, naming what is not held, when a row it needs is missing; none fills a gap or estimates.") + nl + nl
text += (built + "\n" + MINE + "\n\n" + FOOT + "\n").replace("\n\n- **", "\n- **").replace("\n", nl)
with open(NOTE, "a", encoding="utf-8", newline="") as f:
    f.write(text)
print("appended", len(text), "characters; em dashes:", text.count(chr(0x2014)))
