"""Chain 910: put new bullets into the review page before three anchor lines (each anchor must be found exactly once).

    <python> runs\\c910\\review_insert_0015.py

Line endings are kept as the file has them. Refuses if a block is already there or holds an em dash.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "..", "docs", "reviews", "review-2026-12-14-oldlaptop.md")

BLOCKS = [
    ("- **A sixth thirty, with nothing built for it (23:18 UTC)", [
        "- **Since midnight UTC, in the order done** (each pushed; `wip/c910-research` is at `77490784a`):",
        "  - **A flat load by month** (builder, `2bc1b3871`). For your read: on ERCOT a flat 100 MW load cost the most in August 2025, USD 3.03 million over 744 hours, and the least in February 2025, USD 2.21 million over 672 hours. The year: USD 29.3 million.",
        "  - **A load in a daily window of hours** (same commit). A 100 MW load running 10 a.m. to 4 p.m. Pacific standard time in CAISO in 2025 carried 37,049 t of CO2 over 2,152 of the window's 2,190 hours. **CAISO's rate: see C910-F9, the first bullets.**",
        "  - **A 200 MW load, ERCOT against CAISO, 2025** (the sixth thirty's hc01): USD 56.8 million and 537,008 t on ERCOT; USD 59.8 million and 322,911 t on CAISO, over the same 8,518 hours. The card gives no advice. **CAISO's rate: see C910-F9.**",
        "  - **CO2 per MWh by hour of the day** (builder, same commit). ERCOT 2025: cleanest hour from 10:00 Central standard time at 248.3 kg, dirtiest from 20:00 at 360.1 kg. CAISO 2025: cleanest from 15:00 Pacific standard time at 158.9 kg, dirtiest from 02:00 at 226.8 kg. **The CAISO shape is what led to find C910-F9; do not quote it.**",
        "  - **The summer of a year at an ERCOT hub** (`1ec5f12a9`). North hub day-ahead: USD 35.40 per MWh over the summer of 2025, USD 28.62 over the summer of 2024, each over all 2,208 hours. Counted again by hand, equal.",
        "  - **A battery's earnings from energy arbitrage alone are refused by name** (`839426948`): the model co-optimizes energy and ancillary services and no table holds arbitrage apart.",
        "  - **Every card with a CAISO figure at the average CO2 rate now says the caution** (`2bc1b3871`): in the paragraph, with the side of 16 December 2025 its hours lie on, and at the end of the first sentence. Four answers. No figure changed.",
        "  - **The landing branch failed its own gate at 00:03 UTC and was mended before it was pushed.** Two of the builders' tests needed a list the landing branch does not hold (row C910-8's): there \"a load that ran only in solar hours\" was given the whole year. The two answers now name those words themselves (`77490784a`). Pushed at `e7de4367f`: 697 passed, 6 skipped, none failed. Row C910-18.",
        "  - **One thing a builder left for your eye:** \"a 300 MW load running only from 9 am to 5 pm\" was written on 14 December as a question to refuse. It is now answered as a daily window (USD 22.6 million over 2,920 hours). I did not change the stored expectation.",
        "  - **Still not done:** the thirties are not asked again on the new head; EPA's marginal table is still in no archive (tried 23:43 UTC); no Stata file was run.",
    ]),
    ("- **C910-3, not requested:**", [
        "- **C910-18, requested after C910-17 (00:12 UTC 15 December):** `wip/c910-research-land-no8` at `e7de4367f`, six commits further: the flat load by month and in a window, the CO2 rate by hour of the day, the caution on CAISO's rate, the ERCOT summer, two refusals, the answers' own list of part-of-day words, and the one-file mend of C910-F10 (`ddd464098`, which can be taken alone and first). 697 passed, 6 skipped; the freeze check 0; a trial merge of main: no conflict.",
        "- **A ninth find, C910-F9 (for chain 900 and you):** CAISO's hourly CO2 rate changes on 16 December 2025; the cause is not known. The first bullets of this page.",
        "- **A tenth find, C910-F10 (for chain 900, before its next landing):** a test fails on main by the calendar since 00:00 UTC 15 December. The first bullet of this page.",
    ]),
    ("- **The flat-load answer keeps a grid at 95 percent of the period's hours, not 99.**", [
        "- **A caution is said on every card that gives a CAISO figure at the average CO2 rate** (session 23047), before anyone ruled on find C910-F9. It changes no figure. Taken out by removing one call in each of four answers.",
        "- **The route test stops asking for a dated Digest page while no Digest is within 33 days** (session 23048, on the branch only). The other answer is a new Digest; that is yours and chain 900's.",
        "- **\"The summer\" at an ERCOT hub is June, July and August in Central prevailing time** (session 23046), as at a CAISO hub in Pacific time.",
        "- **A battery's earnings from arbitrage alone are refused,** not given as the co-optimized total (session 23045).",
        "- **An hour of the day is on the grid's standard time all year** (Central UTC-6, Pacific UTC-8), for the load's window and for the CO2 rate by hour (the builders, sessions 23040 and 23041).",
        "- **A month under 99 percent of its hours is named and not ranked** (session 23040).",
    ]),
]

with open(PAGE, "rb") as f:
    raw = f.read()
nl = b"\r\n" if b"\r\n" in raw else b"\n"
lines = [x.decode("utf-8") for x in raw.split(nl)]
for anchor, block in BLOCKS:
    if any(chr(0x2014) in b for b in block):
        sys.exit("a block holds an em dash")
    at = [i for i, line in enumerate(lines) if line.startswith(anchor)]
    if len(at) != 1:
        sys.exit(f"anchor found {len(at)} times: {anchor[:50]}")
    if block[0] in lines:
        sys.exit(f"already there: {block[0][:50]}")
    lines[at[0]:at[0]] = block
with open(PAGE, "wb") as f:
    f.write(nl.join(x.encode("utf-8") for x in lines))
print("inserted", sum(len(b) for _, b in BLOCKS), "lines")
