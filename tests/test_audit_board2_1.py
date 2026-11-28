"""Second audit of the price board, finding 1 (session 11411, docs/reviews/board-model-audit-2026-11-28.md): the week
table's 7 days, and the 7 its change is measured on, are the latest the grid's trader table (iso_trader_daily) holds
the measure on, not the 7 calendar days the cell's hover said. trader_view.py reads only the operator's current price
tables; the board's own rows read the history tables too. On the file of 28 November 2026 the trader table lacks
ERCOT's real time on 16 November, which the board's rows hold, so the change of "RT minus DA, week" is on 12 to 19
November without 16 November: ERCOT Hub average's -1.69, where the 7 calendar days before give +0.59.

1. The measured gap, from the page's own hourly file. Passes on main (on the file of 28 November; skipped on another).
2. The rule in the code. Passes on main.
3. The fix on this branch, words only: the cells' hovers, the head's hover, the workbench and the note say which days.
   Drawn with the page's own component (no build). Fails on main. No figure moves."""
import collections
import datetime as dt
import json
import os
import subprocess
import unittest
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
BUILT = "2026-11-28T03:44:37Z"
URL = lambda *p: "file:///" + os.path.join(SITE, *p).replace("\\", "/")   # noqa: E731
JS = """
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
const B = await import(process.argv[1]);
const { BoardView } = await import(process.argv[2]);
const raw = JSON.parse(fs.readFileSync(process.argv[3], "utf-8"));
const html = renderToStaticMarkup(h(BoardView, { file: B.holdRows(raw, ["NYISO", "ISO-NE", "MISO", "PJM"]) }));
const cells = [...html.matchAll(/title="(the latest 7 days the grid&#x27;s trader table holds this measure on, to [^"]*)"/g)].map((m) => m[1]);
const old = [...html.matchAll(/title="(the 7 days to [^"]*)"/g)].length;
const head = (html.match(/title="(Real time less day-ahead:[^"]*)" data-week-sign/) ?? [null, null])[1];
console.log(JSON.stringify({ cells: cells.length, first: cells[0] ?? null, old, head }));
"""


def days_of(h, market):
    tz = ZoneInfo(h["tz"])
    by = collections.defaultdict(list)
    for i, v in enumerate(h.get(market) or []):
        loc = dt.datetime.fromtimestamp((h["t0"] + i) * 3600, tz=dt.timezone.utc).astimezone(tz)
        by[loc.date()].append(v)
    out = {}
    for d, vs in by.items():
        nxt = d + dt.timedelta(days=1)
        want = round((dt.datetime(nxt.year, nxt.month, nxt.day, tzinfo=tz) - dt.datetime(d.year, d.month, d.day, tzinfo=tz)).total_seconds() / 3600)
        if len(vs) == want and all(v is not None for v in vs):
            out[d] = sum(vs) / len(vs)
    return out


class WeekDaysAreTheTraderTables(unittest.TestCase):
    def test_ercot_change_is_on_seven_days_without_16_november(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        if b["built"] != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {b['built']}")
        m = next(w for w in b["week"] if w["hub"] == "ercot-hb-hubavg")["means"]["da_rt_spread_mean_usd"]
        with open(os.path.join(SITE, "public", "board", "h", "ercot-hb-hubavg.json"), encoding="utf-8") as f:
            hf = json.load(f)
        da, rt = days_of(hf, "da"), days_of(hf, "rt")
        sp = {d: rt[d] - da[d] for d in rt if d in da}
        nov = lambda d: dt.date(2026, 11, d)   # noqa: E731
        self.assertIn(nov(16), sp)                               # the board's own rows hold 16 November
        self.assertEqual(m["end"], "2026-11-26")
        week = [nov(d) for d in range(20, 27)]
        self.assertAlmostEqual(sum(sp[d] for d in week) / 7, m["v"], delta=0.001)
        prior = m["v"] - m["ch"]
        table = [nov(d) for d in (12, 13, 14, 15, 17, 18, 19)]   # the trader table's 7 days before: no 16 November
        calendar = [nov(d) for d in range(13, 20)]               # the 7 calendar days before
        self.assertAlmostEqual(sum(sp[d] for d in table) / 7, prior, delta=0.001)
        on_calendar = m["v"] - sum(sp[d] for d in calendar) / 7
        self.assertAlmostEqual(m["ch"], -1.6915, delta=0.0001)
        self.assertAlmostEqual(on_calendar, 0.59, delta=0.005)

    def test_the_rule_in_the_code(self):
        with open(os.path.join(ROOT, "warehouse", "derived", "board_page.py"), encoding="utf-8") as f:
            board = f.read()
        self.assertIn('prev_of = lambda v: days_of.get(v, [])[-14:-7]', board)
        self.assertIn('"ercot_all_hub_prices_history"', board.split("PRICE_TABLES = [", 1)[1].split("]", 1)[0])
        with open(os.path.join(ROOT, "warehouse", "derived", "trader_view.py"), encoding="utf-8") as f:
            trader = f.read()
        self.assertTrue('"ercot": ("ercot_dam_hub_prices", "ercot_rtm_hub_prices"' in trader)
        self.assertFalse("ercot_all_hub_prices_history" in trader)

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_hovers_say_which_days(self):
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "board.ts"), URL("components", "board", "BoardView.tsx"), os.path.join(SITE, "data", "board.json")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertGreater(r["cells"], 0)
        self.assertEqual(r["old"], 0)
        self.assertIn("the change is on the 7 such days before, not always the 7 calendar days before", r["first"])
        self.assertIn("only when the two hold the same 7 days", r["head"])
        with open(os.path.join(SITE, "components", "board", "Workbench.tsx"), encoding="utf-8") as f:
            self.assertIn("the latest 7 days the grid's trader table holds this measure on", f.read())
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            self.assertIn("**The week's 7 days, and the 7 before them, are the trader table's (session 11411", f.read())


if __name__ == "__main__":
    unittest.main()
