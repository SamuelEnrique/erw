"""Chain 820, session 15005, part D: the laptop's Friday walk rows FW24 to FW29 (docs/state/landing_request_window1.md),
mended on wip/c820g-d2. Each test reads the files a row names; the store test runs the site's library under node."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class FW24FlexibleRecord(unittest.TestCase):
    def setUp(self):
        self.w = read("site", "lib", "decisionworked.ts")
        self.r = json.loads(read("site", "data", "decisions", "worked.json"))["records"][2]

    def test_the_hours_both_held_are_said(self):
        self.assertLess(self.r["hours_both_held"], self.r["hours_window"])
        self.assertIn("hours_both_held: number;", self.w)
        self.assertIn('"Price and CO2, hours counted"', self.w)

    def test_the_dollars_say_what_they_leave_out(self):
        self.assertIn('"Not in the dollars"', self.w)
        self.assertIn("the cost of that capacity is not here", self.w)


class FW25WholesaleOnly(unittest.TestCase):
    def test_record_2(self):
        r = json.loads(read("site", "data", "decisions", "worked.json"))["records"][1]
        self.assertIn("The wholesale cost of energy", r["question"])
        self.assertIn("delivery and demand charges are in neither figure", read("site", "lib", "decisionworked.ts"))
        # the words' claim: the datacenter page holds Texas's delivery charges and none for California
        files = os.listdir(os.path.join(ROOT, "site", "data", "datacenter"))
        self.assertIn("texas_delivery.json", files)
        self.assertEqual([f for f in files if "deliver" in f], ["texas_delivery.json"])


class FW26TheStore(unittest.TestCase):
    def test_the_guard(self):
        d = read("site", "lib", "decisionrecord.ts")
        self.assertIn("export function wellShaped(r: unknown): r is DecisionRecord {", d)
        self.assertIn("return Array.isArray(v) ? v.filter(wellShaped) : [];", d)
        self.assertIn("(o.assumptions ?? [])", read("site", "app", "internal", "decisions", "Decisions.tsx"))

    def test_six_stores_under_node(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(ROOT, "site", "node_modules")):
            self.skipTest("node or the site's packages are not here")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-decision-store.mjs"],
                           cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertIn("all pass", r.stdout)


class FW27TheCitationLine(unittest.TestCase):
    def setUp(self):
        self.d = read("site", "lib", "decisionrecord.ts")
        self.w = read("site", "lib", "decisionworked.ts")

    def test_both_countings(self):
        self.assertIn("tAlt?: { a: number; b: number; words: string };", self.d)
        self.assertIn('words: "if the charge left at a day\'s end is counted"', self.w)

    def test_each_span_once(self):
        # the spans are in usdOver and tOver; no record's words repeat them
        for words in ("over the twelve months at the", "over the period at the", "to equity over the life",
                      "t CO2 avoided over the twelve months", "t CO2 over the twelve months, the hours"):
            self.assertNotIn(words, self.w, words)

    def test_eias_codes_named(self):
        self.assertIn("EIA's code for ERCOT's balancing authority", self.w)
        self.assertIn("EIA's code for CAISO's balancing authority", self.w)


class FW28TheStudy(unittest.TestCase):
    def test_reasons_as_the_files_show(self):
        n = read("docs", "methods", "battery_carbon.md")
        self.assertNotIn("so its round-trip losses weigh more", n)
        self.assertIn("1.169", n)
        d = json.loads(read("site", "data", "battery_carbon.json"))["cases"]["caiso|foresight|4"]["summary"]["86|1"]
        out_in = d["mwh_discharged_per_mw"] / d["mwh_charged_per_mw"]
        ratio = (d["t_discharged_per_mw"] / d["mwh_discharged_per_mw"]) / (d["t_charged_per_mw"] / d["mwh_charged_per_mw"])
        self.assertAlmostEqual(out_in, 0.856, delta=0.0006)
        self.assertAlmostEqual(1 / out_in, 1.169, delta=0.001)
        # Session 49400 (chain 1015): the note's 1.45 is a dated figure and says its span in the same sentence (December
        # 2025 to November 2026). The file is written each night and its twelve months move: this line held the file to
        # 1.45 and refused the data machine's commit of 31 December 2026 (1.482 over January to December 2026, the first
        # night the hourly carbon table was brought level). What the note argues from the file is held instead: the rate
        # at discharge over the rate at charge stays above the break-even of one over the energy ratio, so the sign of
        # the average figure is the one the note explains. A file on the other side of it fails here.
        self.assertGreater(ratio, 1 / out_in)
        self.assertIn("0.856", n)
        self.assertIn("In the ERW's case the ratio is 1.45 (148.4 kg per MWh at discharge, 102.4 at charge: EIA's consumed intensity of the "
                      "CISO balancing authority, imports included, December 2025 to November 2026)", n)


class FW30TheWaitsTable(unittest.TestCase):
    def test_the_stated_figures_table_is_cited(self):
        doc = json.loads(read("site", "data", "decisions", "worked.json"))
        hs = json.loads(read("site", "data", "datacenter", "how_soon.json"))
        self.assertIn("large_load_statements", doc["records"][1]["tables"])
        self.assertIn("large_load_statements", doc["tables"])
        # large_load_waits only where the waits file measures a stage for the record's grids
        measured = any(hs["grids"].get(g, {}).get("stages") for g in ("ercot", "caiso"))
        self.assertEqual("large_load_waits" in doc["records"][1]["tables"], measured)
        w = read("site", "lib", "decisionworked.ts")
        self.assertIn('"large_load_statements", ...(measuredStages("ercot") ? ["large_load_waits"] : [])', w)
        # each figure's document and page beside it
        self.assertIn("${cite(s)}${s.page ? `, page ${s.page}` : \"\"}", w)


class FW29TheSpanBlock(unittest.TestCase):
    def test_block_and_own_span(self):
        t = read("site", "app", "internal", "decisions", "Decisions.tsx")
        self.assertIn('className="block text-xs leading-snug text-muted" data-over', t)
        self.assertIn("<Over w={o.usdOver ?? usdOver} />", t)
        w = read("site", "lib", "decisionworked.ts")
        self.assertIn('usdOver: "over the twelve months; the plant\'s capital not included"', w)


if __name__ == "__main__":
    unittest.main()
