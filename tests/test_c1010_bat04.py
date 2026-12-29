"""Chain 1010, item BAT-04 (session 49100; chain 1003's row C1003-24): the storm week's reserve prices and the offer cap.

Energy Research Warehouse (ERW). /cost-of-power/battery said of 2021 that reserve prices "stood near the cap for days".
In the five ERCOT operating days 15 to 19 February 2021 the day-ahead price of Responsive Reserve cleared above the cap
of the time, USD 9,000 per MWh, in 114 of 120 hours, and reached 25,674.30. The row's test: "near the cap" is gone and
5,000 is named.

  1. the words: "near the cap" stands nowhere on the page; the year chart's tip and the stress test's box draw the
     sentence that names both caps, each with its document;
  2. the page file's counts are the table's: counted again here from ercot_as_prices where the table is on the machine
     (warehouse/output, or the folder ERW_TABLES_DIR names), and the builder gives the file as it stands;
  3. the builder writes nothing when a service's window is not whole (a made-up table of three rows, used only to test
     that refusal);
  4. the sentence as drawn (node, without a build; skipped where node or the site's packages are absent).

    python -m unittest tests.test_c1010_bat04 -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
CSV = os.path.join(TABLES, "ercot_as_prices.csv")
EM = chr(0x2014)
FILES = ["site/app/cost-of-power/battery/Storm.tsx", "site/lib/battery/storm.ts", "site/data/battery_storm_reserve.json",
         "warehouse/derived/battery_storm_reserve.py", "tests/test_c1010_bat04.py"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def page_file():
    return json.loads(src("site", "data", "battery_storm_reserve.json"))


class TheWords(unittest.TestCase):
    def test_near_the_cap_is_gone(self):
        for name in ("page.tsx", "Scenarios.tsx", "Storm.tsx"):
            s = src("site", "app", "cost-of-power", "battery", name)
            self.assertNotIn("near the cap", s, name)
        page = src("site", "app", "cost-of-power", "battery", "page.tsx")
        self.assertIn("Winter Storm Uri, when reserve prices cleared far above the offer cap for days. <StormCap />", page)

    def test_the_stress_test_says_it_beside_the_repeats(self):
        sc = src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn("peak.event === STORM_EVENT", sc)
        self.assertIn('data-storm-repeat="1"', sc)
        self.assertIn("A repeat pays the prices of February 2021 as they cleared, with no cap applied. <StormCap />", sc)
        page = src("site", "app", "cost-of-power", "battery", "page.tsx")
        self.assertIn("event: peakEvent.event", page)

    def test_both_caps_are_named_with_their_documents(self):
        d = page_file()
        self.assertEqual((d["cap_2021_usd_per_mwh"], d["cap_since_usd_per_mwh"], d["cap_since_day"]), (9000, 5000, "2022-01-01"))
        self.assertEqual(d["cap_2021_url"], "https://www.eia.gov/todayinenergy/detail.php?id=47876")
        self.assertEqual(d["cap_since_url"], "https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf")
        st = src("site", "app", "cost-of-power", "battery", "Storm.tsx")
        self.assertIn("USD {f.cap2021} per MWh (<a href={f.cap2021Url}>{f.cap2021Source}</a>)", st)
        self.assertIn("The cap was lowered to USD {f.capSince} per MWh from {f.capSinceDay}", st)
        self.assertIn("<a href={f.capSinceUrl}>{f.capSinceSource}</a>", st)

    def test_no_figure_is_typed_in_the_page_code(self):
        # the counts and the caps come from the page file: none of them is written as a number in the component or its library
        for name in ("site/app/cost-of-power/battery/Storm.tsx", "site/lib/battery/storm.ts"):
            code = "\n".join(line for line in src(*name.split("/")).splitlines() if not line.lstrip().startswith("//"))
            for typed in ("114", "120", "25,674", "25674", "9,000", "9000", "5,000", "5000"):
                self.assertNotIn(typed, code, f"{name} types {typed}")

    def test_the_method_note_says_it(self):
        n = src("docs", "methods", "battery_stack.md")
        self.assertIn("## The storm week's reserve prices and the offer cap (chain 1010)", n)
        self.assertNotIn("near the cap", n)

    def test_no_em_dash(self):
        for name in FILES + ["docs/methods/battery_stack.md"]:
            self.assertNotIn(EM, src(*name.split("/")), name)


class TheFile(unittest.TestCase):
    def test_the_file_adds_up(self):
        d = page_file()
        self.assertEqual((d["table"], d["variable"], d["from"], d["to_excluded"], d["hours"]),
                         ("ercot_as_prices", "mcpc_dam", "2021-02-15T06:00:00Z", "2021-02-20T06:00:00Z", 120))
        self.assertEqual(sorted(d["services"]), ["ercot:NSPIN", "ercot:REGDN", "ercot:REGUP", "ercot:RRS"])
        for s in d["services"].values():
            self.assertEqual(s["hours"], 120)
            self.assertTrue(0 <= s["above_cap"] <= s["hours"])
            self.assertTrue(d["from"] <= s["highest_at"] < d["to_excluded"])
            self.assertEqual(s["above_cap"] > 0, s["highest"] > d["cap_2021_usd_per_mwh"])

    def test_a_window_that_is_not_whole_writes_nothing(self):
        import battery_storm_reserve as b
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "site", "data"))
            with open(os.path.join(tmp, "ercot_as_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# made-up rows, used only to test the refusal\nentity,variable,ts_utc,value\n")
                for hour in (6, 7, 8):
                    f.write(f"ercot:RRS,mcpc_dam,2021-02-15T{hour:02d}:00:00Z,10000\n")
            with self.assertRaises(RuntimeError):
                b.build(os.path.join(tmp, "ercot_as_prices.csv"))
            self.assertEqual(os.listdir(os.path.join(tmp, "site", "data")), [])

    def test_a_hash_inside_a_row_drops_nothing(self):
        import battery_storm_reserve as b
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "ercot_as_prices.csv")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write("# Source: made-up rows, used only to test the reader\nentity,variable,ts_utc,value,node\n")
                f.write("ercot:RRS,mcpc_dam,2021-02-15T06:00:00Z,9000.01,unit #2\n")
                f.write("ercot:RRS,mcpc_dam,2021-02-20T06:00:00Z,99999,outside the window\n")
            by, said = b.count(path)
            self.assertEqual(by, {"ercot:RRS": [("2021-02-15T06:00:00Z", 9000.01)]})
            self.assertEqual(said, ["Source: made-up rows, used only to test the reader"])


@unittest.skipUnless(os.path.exists(CSV), "ercot_as_prices is not on this machine")
class OnTheTable(unittest.TestCase):
    def test_the_counts_are_the_tables(self):
        d = page_file()
        seen = {}
        with open(CSV, encoding="utf-8") as f:
            for line in f:
                if not line.startswith("ercot:") or ",mcpc_dam,2021-02-" not in line:
                    continue
                p = line.split(",")
                if d["from"] <= p[2] < d["to_excluded"]:
                    seen.setdefault(p[0], []).append((float(p[3]), p[2]))
        for entity, s in d["services"].items():
            rows = seen[entity]
            top = max(rows)
            got = (len(rows), sum(1 for v, _ in rows if v > d["cap_2021_usd_per_mwh"]), top[0], top[1])
            self.assertEqual(got, (s["hours"], s["above_cap"], s["highest"], s["highest_at"]), entity)
        rrs = d["services"]["ercot:RRS"]
        self.assertEqual((rrs["above_cap"], rrs["hours"], round(rrs["highest"])), (114, 120, 25674))

    def test_the_builder_gives_the_file_as_it_stands(self):
        import battery_storm_reserve as b
        self.assertEqual(json.loads(json.dumps(b.build(CSV))), page_file())


class AsDrawn(unittest.TestCase):
    def test_the_sentence(self):
        site = os.path.join(ROOT, "site")
        if not os.path.isdir(os.path.join(site, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        script = ("import { createElement as h } from 'react'; import { renderToStaticMarkup } from 'react-dom/server';"
                  "const { StormCap } = await import('./app/cost-of-power/battery/Storm.tsx');"
                  "process.stdout.write(renderToStaticMarkup(h(StormCap)));")
        try:
            out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", script],
                                 cwd=site, capture_output=True, text=True, timeout=180, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if out.returncode != 0:
            raise AssertionError(out.stderr[-1200:])
        import re
        words = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", out.stdout)).replace("&#x27;", "'")
        self.assertEqual(words, (
            "In 114 of the 120 hours of 15 to 19 February 2021, the day-ahead price of Responsive Reserve cleared above the "
            "offer cap of the time, USD 9,000 per MWh (EIA, Today in Energy, 7 May 2021), and it reached USD 25,674 per MW an "
            "hour (ERCOT's day-ahead prices, ERW table ercot_as_prices). The cap was lowered to USD 5,000 per MWh from "
            "1 January 2022 (Potomac Economics, 2021 State of the Market Report for the ERCOT Electricity Markets, page 18)."))
        self.assertIn('href="https://www.eia.gov/todayinenergy/detail.php?id=47876"', out.stdout)
        self.assertIn('data-storm-above="114"', out.stdout)


if __name__ == "__main__":
    unittest.main()
