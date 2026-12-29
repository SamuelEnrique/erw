"""Chain 795 (29 November 2026): no weather share is printed on an event page where an event day lies outside every
baseline day in temperature (docs/reviews/rulings-decided-2026-11-29.md; finding 2 of
docs/reviews/events-model-audit-2026-11-26.md).

Held here: the rule counted again, in Python, on the replication's public rows for every event with weather and its lead
grid (Uri, CAISO 2020, Elliott in PJM and ERCOT 2023 have days outside; CAISO 2022 has none); the replication's figures
file holds one share, CAISO 2022's; the page's code and the note say the rule.
"""
import csv
import json
import os
import re
import unittest
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REP = os.path.join(ROOT, "replication", "events")
LEAD = {"uri_2021": "ERCO", "caiso_heat_2020": "CISO", "elliott_2022": "PJM", "ercot_heat_2023": "ERCO", "caiso_heat_2022": "CISO"}
WANT = {"uri_2021": (18, 9, 0), "caiso_heat_2020": (14, 1, 8), "elliott_2022": (11, 6, 0), "ercot_heat_2023": (41, 0, 22), "caiso_heat_2022": (10, 0, 0)}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


def windows():
    return {e: (a, b) for e, a, b in re.findall(r'(\w+): \["(\d{4}-\d\d-\d\d)", "(\d{4}-\d\d-\d\d)"\]', src("site", "lib", "eventstudy.ts"))}


class TheRule(unittest.TestCase):
    def test_the_days_outside(self):
        with open(os.path.join(REP, "window_rows.csv"), encoding="utf-8") as fh:
            rows = list(csv.DictReader(l for l in fh if not l.startswith("#")))
        win = windows()
        for ev, g in LEAD.items():
            a, b = win[ev]
            wx, dem = defaultdict(lambda: defaultdict(list)), set()
            for r in rows:
                if r["event"] != ev:
                    continue
                d = r["ts_utc"][:10]
                if r["entity"].startswith("noaa:") and r["ba"] == g.lower() and r["variable"] in ("hdd_65f", "cdd_65f"):
                    wx[d][r["variable"]].append(float(r["value"]))
                elif r["entity"] == f"eia930:{g}" and r["variable"] == "demand_mwh" and r["freq"] in ("", "P1D"):
                    dem.add(d)
            w = {d: tuple(sum(v[k]) / len(v[k]) for k in ("hdd_65f", "cdd_65f")) for d, v in wx.items() if len(v) == 2 and d in dem}
            base = [x for d, x in w.items() if not a <= d <= b]
            evd = [x for d, x in w.items() if a <= d <= b]
            got = (len(evd), sum(x[0] > max(y[0] for y in base) for x in evd), sum(x[1] > max(y[1] for y in base) for x in evd))
            self.assertEqual(got, WANT[ev], ev)

    def test_the_replication_prints_one_share(self):
        with open(os.path.join(REP, "page_figures.json"), encoding="utf-8") as fh:
            fig = json.load(fh)
        shares = {x["check"]: x["shown"] for p in fig["pages"].values() for x in p["figures"] if "|weather_share|" in x["check"]}
        self.assertEqual(shares, {"es|caiso_heat_2022|eia930:CISO|demand_mwh|weather_share|pct": "84.09"})

    def test_the_page_and_the_note_say_it(self):
        s = src("site", "components", "EventStudy.tsx")
        self.assertIn("lead.o.colder.length + lead.o.hotter.length > 0", s)
        # chain 1010 (ECO-06): the reason, with its counts, stood in a hover after these words; it is a line of its own under the estimate now
        self.assertIn("No share of the estimate is put down to weather.</span>", s)
        self.assertIn("data-weather-outside-why={`${lead.o.colder.length},${lead.o.hotter.length}`}>{outsideWords(lead.o)}</p>", s)
        self.assertIn("export function outsideBaseline", src("site", "lib", "eventstudy.ts"))
        n = src("docs", "methods", "event_study.md")
        self.assertIn("### No share outside the baseline's temperatures (chain 795, decided on 29 November 2026)", n)
        self.assertIn("no event day was colder or hotter than every baseline day", src("site", "app", "events", "Decisions.tsx"))


if __name__ == "__main__":
    unittest.main()
