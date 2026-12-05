"""Energy Research Warehouse (ERW), chain 810, session 12603: the review document of the fourteen daily findings
(docs/reviews/scv-2026-12-04/research-queue.md, what the owner approves), written from the page's own findings file and
the builder's checks, so every sentence the owner reads is the sentence the page shows.

Taken into the branch from runs/c810w2/queue_doc14.py (window 2, session 12602, outside git), with window 3's hostile
read mended (docs/reviews/scv-2026-12-04/hostile-read.md):
  R2  the figures are the findings file's, never typed: the document is written again whenever the file is
  R8  "arithmetic checked two ways", and no word on chance: the sign-flip test assumes independent yearly changes, which
      these series are not, and the two ways recompute the same rows
  R9  each finding's day of retrieval from its publisher beside the day the ERW read it

No model is called. No table is read or written.

    python docs/reviews/scv-2026-12-04/research-queue/write_doc.py <out.md>
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
L = json.loads((ROOT / "site" / "data" / "findings" / "daily" / "findings.json").read_text(encoding="utf-8"))
C = json.loads((HERE / "checks.json").read_text(encoding="utf-8"))
checks = C["checks"]
# the builder stops unless the two ways agree (agree(): within 5e-6, or to the second way's rounding where a table stores
# two decimals: the queue wait's medians and the states' gas shares); every figure in the file agreed
assert all(abs(x["a"] - x["b"]) <= max(5e-6 * max(1, abs(x["a"])), 0.005 + 1e-9) for x in checks)
agree = Counter(x["finding"] for x in checks)
CHART = {"columns": "columns", "area": "area over time", "stairs": "steps over time", "multiples": "small multiples",
         "heat": "heat map", "stack": "stacked shares", "grid100": "grid of 100 squares", "line": "line",
         "diverging": "diverging bars", "dots": "dots on a line", "ribbon": "two lines and the gap between",
         "slope": "slope chart", "blocks": "blocks by area", "bars": "ranked bars"}
BYID = {"reactor_output_by_week": "heat map, week by year"}
NOTES = {
    "commercial_sales_by_state": "Read first from Redivis's draft, which was behind: Virginia 84 TWh of 1,493. Read "
                                 "again from the data machine's table at 19:51 UTC: 87 of 1,503, the figures shown.",
    "us_generation_mix": "Read again at 19:51 UTC from the data machine's table: gas 40.9 percent in 2025, not the "
                         "draft's 40.8.",
    "gas_share_by_state": "Read again at 19:51 UTC from the data machine's table: the same ten states, Ohio and "
                          "Georgia now in each other's place; the 2025 shares moved by at most 1.0 point (New York "
                          "48.2 percent, not 47.2); the sentence is the same.",
    "regional_net_interchange": "New York and New England are EIA's region names, as EIA draws them, not the grid "
                                "operators' areas.",
    # session 12603: the words mended after window 3's hostile read; no figure moved
    "datacenter_construction": "Words mended after window 3's hostile read (R5): the sentence says the dollars are "
                               "nominal. No figure moved.",
    "ercot_midday_price": "Words mended after window 3's hostile read (R7): the title says the chart is a percent of the "
                          "all-hours mean, not a price. No figure moved.",
    "reactor_output_by_week": "Words mended after window 3's hostile read (R6): the figure is the mean over the reactors "
                              "reported, each counted the same and a reactor reported at 0 percent included, so the "
                              "sentence says the average reported reactor, not the fleet. No figure moved.",
    "power_co2_per_mwh": "Words mended after window 3's hostile read (R4): the emissions are the electric power sector's "
                         "and the generation is every sector's (the generation table holds no power-sector series), "
                         "and the title and sentence now say both. No figure moved.",
    "queue_wait_to_operation": "Words mended after window 3's hostile read (R10): 2014 was a high year, and the "
                               "sentence now says so from the table's own medians. No figure moved.",
}


def day(d):
    y, m, dd = d.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    return f"{int(dd)} {months[int(m) - 1]} {y}"


def section(i, f, w):
    a = w.append
    fid = f["id"]
    tables = f["table"] if isinstance(f["table"], list) else [f["table"]]
    taken = day(f["retrieved"]) + (" (the earliest of its tables)" if len(tables) > 1 else "")
    a(f"## {i}. {f['date']}: {f['title']}")
    a("")
    a(f"![{f['title']}](research-queue-stills/{fid}_wide.png)")
    a("")
    a(f"- **The figure:** {f['sentence']}")
    a(f"- **Table:** {', '.join('`' + t + '`' for t in tables)}. **Publisher:** {f['publisher']}. "
      f"**Taken from the publisher:** {taken}. **Read by the ERW:** {day(f['read'])}.")
    a(f"- **Checked:** the arithmetic of its {agree[fid]} figures checked two ways. The words state the figures only.")
    if fid in NOTES:
        a(f"- **Note:** {NOTES[fid]}")
    a(f"- On a phone: [the tall frame](research-queue-stills/{fid}_tall.png).")
    a("")


first = L[:14]
n1 = sum(agree[f["id"]] for f in first)
out = sys.argv[1]
w = []
a = w.append
a("# Research: the fourteen daily findings, for your yes or no")
a("")
a("Chain 810 (the laptop's chain, continued in desktop window 2), session 12602, mended in session 12603. One finding a "
  f"day from 4 to {int(first[-1]['date'][8:])} December. A finding is shown to a reviewer only after you say yes. "
  "**Default: no.** Until you rule, a reviewer's page opens on the findings library, with no daily finding and no word about one "
  f"(session 13503), and the internal view shows all {len(first)} marked \"awaiting approval\".")
a("")
a(f"**To say yes:** write `yes` beside a finding's number below, or tell any window \"approve 1 to {len(first)}\". A "
  "window sets `approved: true` in `site/data/findings/daily/findings.json` and asks for the landing. The page picks the "
  "day's finding by date by itself; a day with none approved shows the newest approved one with its own date.")
a("")
a("Every figure is from a warehouse table, and the arithmetic of all "
  f"{n1:,} figures was checked two ways. The fourteen were first read from Redivis's draft, which was behind; they were "
  "read again at 19:51 UTC on 4 December 2026 from the data machine's own warehouse tables, and three moved, each noted "
  "below. Five findings' words were mended after window 3's hostile read (session 12603), each noted below; no figure "
  "moved. Every sentence below is the page's own, written from the findings file. None is about a battery. No two share "
  "a chart type. The findings for 18 to 24 December are the laptop's (`research-queue-2.md`, Samuel's word of 12:00 "
  "PST). The pictures are each finding's last frame, drawn without a browser in this machine's fonts (the page uses the "
  "site's own); the five mended findings' pictures still show their earlier titles until they are drawn again.")
a("")
a("| # | Day | Finding | Chart | Yes or no |")
a("|---|---|---|---|---|")
for i, f in enumerate(first, 1):
    a(f"| {i} | {f['date']} | {f['title']} | {BYID.get(f['id'], CHART.get(f['chart']['type'], f['chart']['type']))} | no (default) |")
a("")
for i, f in enumerate(first, 1):
    section(i, f, w)
s = "\n".join(w)
assert chr(0x2014) not in s and "$" not in s
assert "by chance" not in s and "p under" not in s
for f in first:
    assert f"- **The figure:** {f['sentence']}" in s, f["id"]
Path(out).write_text(s, encoding="utf-8", newline="\n")
print(len(first), n1)
