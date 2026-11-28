"""Second audit of the price board, finding 2 (session 11411, docs/reviews/board-model-audit-2026-11-28.md): the week
table's "On-peak DA" head said its 7 weekdays "can run over 9 calendar days" (the fix of 26 November, finding 3). In a
week with a NERC holiday they run over 10 or more: on the file of 28 November 2026 the 7 run from 18 to 27 November,
Thanksgiving (26 November) off-peak.

1. The measured span, from the page's own hourly file and the rule of trader_view.py. Passes on main (on the file of
   28 November; skipped on another).
2. The fix on this branch, words only: the head and the note say 10 or more with a holiday. Drawn with the page's own
   component (no build). Fails on main. No figure moves."""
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
const head = (html.match(/title="([^"]*)" data-week-peak="da_onpeak_mean_usd"/) ?? [null, null])[1];
console.log(JSON.stringify({ head }));
"""


def holidays(y):
    def nth(m, wd, n):
        d = dt.date(y, m, 1)
        return d + dt.timedelta(days=(wd - d.weekday()) % 7 + 7 * (n - 1))
    last_may = dt.date(y, 5, 31) - dt.timedelta(days=(dt.date(y, 5, 31).weekday()) % 7)
    days = {dt.date(y, 1, 1), last_may, dt.date(y, 7, 4), nth(9, 0, 1), nth(11, 3, 4), dt.date(y, 12, 25)}
    return {d + dt.timedelta(days=1) if d.weekday() == 6 else d for d in days}


class OnPeakWeekSpan(unittest.TestCase):
    def test_the_seven_weekdays_run_over_ten_days_in_thanksgiving_week(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        if b["built"] != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {b['built']}")
        self.assertIn(dt.date(2026, 11, 26), holidays(2026))
        for hub in ("ercot-hb-hubavg", "caiso-th-sp15-gen-apnd", "spp-sppnorth-hub"):
            m = next(w for w in b["week"] if w["hub"] == hub)["means"]["da_onpeak_mean_usd"]
            with open(os.path.join(SITE, "public", "board", "h", f"{hub}.json"), encoding="utf-8") as f:
                hf = json.load(f)
            tz = ZoneInfo(hf["tz"])
            by = collections.defaultdict(list)
            for i, v in enumerate(hf["da"]):
                loc = dt.datetime.fromtimestamp((hf["t0"] + i) * 3600, tz=dt.timezone.utc).astimezone(tz)
                if loc.weekday() < 5 and loc.date() not in holidays(loc.year) and 6 <= loc.hour <= 21 and v is not None:
                    by[loc.date()].append(v)
            end = dt.date.fromisoformat(m["end"])
            days = sorted(d for d in by if d <= end and len(by[d]) == 16)[-7:]
            self.assertEqual((days[0], days[-1]), (dt.date(2026, 11, 18), dt.date(2026, 11, 27)), hub)
            self.assertEqual((days[-1] - days[0]).days + 1, 10)
            self.assertAlmostEqual(sum(sum(by[d]) / 16 for d in days) / 7, m["v"], delta=0.005)

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_head_says_ten_or_more_with_a_holiday(self):
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "board.ts"), URL("components", "board", "BoardView.tsx"), os.path.join(SITE, "data", "board.json")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        head = json.loads(out.stdout.strip().splitlines()[-1])["head"]
        self.assertTrue(head and "or 10 or more when a NERC holiday falls among them" in head, head)
        self.assertFalse("can run over 9 calendar days" in head)
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            self.assertIn("over 10 or more when a NERC holiday falls among them (18 to 27 November", f.read())


if __name__ == "__main__":
    unittest.main()
