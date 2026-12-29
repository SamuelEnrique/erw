"""Chain 1010, Part 2, item ECO-11: a second series the event struck too is not called a control.

Energy Research Warehouse (ERW). The impact study's default card set ERCOT's North Hub price over Winter Storm Uri
against SPP's South Hub price and was titled "WINTER STORM URI: ERCOT AGAINST A CONTROL", while its own words said the
control had moved too: the storm struck SPP as well. A control is a series the event left alone. Now, when the card's
own test says the second series moved (control_moved: its change is more than 1.96 of its standard errors from zero,
or its mean from the date lies outside every daily value it held before), the card is titled

    "WINTER STORM URI: ERCOT AND SPP, BOTH STRUCK"

and no sentence, label or chart of it says "control": the second series is called by its name, or "the second series".
A second series the test leaves alone is still "the control", and the title still "... AGAINST A CONTROL".

The site's card is re-worded from the rows it keeps (warehouse/analysis/findings/impact_reword.py reads repository
files only; no number moves). The download's column names (control_value) and the names of its files are identifiers
and stay.

    python -m unittest tests.test_c1010_eco11 -v
"""

import copy
import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "findings"))
import impact_study as m  # noqa: E402

EM = chr(0x2014)
TITLE = "WINTER STORM URI: ERCOT AND SPP, BOTH STRUCK"
OLD = "WINTER STORM URI: ERCOT AGAINST A CONTROL"
# what a reader of the card reads: every field but the numbers, the rows, and the download (its file names and its code)
READ = ("title", "subtitle", "inputs_words", "chart", "more_charts", "callouts", "why", "effect_table", "footnote", "source_line")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def site_card():
    return json.loads(src("site", "data", "findings", "impact_study.json"))


def read_by_a_reader(card):
    c = {k: copy.deepcopy(card[k]) for k in READ if k in card}
    for spec in [c["chart"]] + [x["spec"] for x in c.get("more_charts", [])]:
        for s in spec.get("series", []):
            s.pop("values", None)
    return json.dumps(c)


def left_alone(rows):
    """The card's rows with the second series made still: each day from the date takes the value it held 14 days before."""
    out = copy.deepcopy(rows)
    before = [r["control_value"] for r in out if r["in_window"] == 1 and r["after"] == 0]
    after = [r for r in out if r["in_window"] == 1 and r["after"] == 1]
    for r, v in zip(after, before):
        r["control_value"] = v
        r["diff"] = r["series_value"] - v
    return out


class TheCardWhenBothWereStruck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        c = site_card()
        cls.card = m.card(c["rows"], c["params"], c["meta"])
        cls.kept = c

    def test_the_title(self):
        self.assertEqual(self.card["title"], TITLE)
        self.assertTrue(m.control_moved({**self.card["numbers"], "_unit": "USD/MWh"}))

    def test_no_word_control_is_read(self):
        self.assertNotRegex(read_by_a_reader(self.card), r"(?i)control")

    def test_the_second_series_is_called_by_its_name(self):
        c = self.card
        self.assertEqual(list(c["inputs_words"]), ["series", "second_series", "date", "window"])
        self.assertEqual(c["inputs_words"]["second_series"], "SPP South Hub day-ahead price")
        self.assertEqual(c["subtitle"], "ERCOT North Hub real-time price: a rise of USD 3,025.91 per MWh around 7 February 2021; "
                                        "SPP South Hub day-ahead price: a rise of USD 1,006.23 per MWh")
        self.assertEqual([s["name"] for s in c["chart"]["series"]], ["ERCOT North Hub real-time price", "SPP South Hub day-ahead price"])
        self.assertEqual([x["label"] for x in c["callouts"]], ["ERCOT North Hub real-time price, USD/MWh", "SPP South Hub day-ahead price, USD/MWh",
                                                               "Difference between the two changes, USD/MWh"])
        for words in ("The second series, SPP South Hub day-ahead price, went from USD 20.85 per MWh to USD 1,027.08 per MWh, a rise of USD 1,006.23 per MWh.",
                      "The second series moved too: its mean from the date, USD 1,027.08 per MWh, is above every daily value it held in the 42 days before "
                      "(at most USD 30.98 per MWh), so whatever struck the first in these days may have struck the second as well, and the card draws no "
                      "conclusion from the difference.",
                      "The first series is a real-time price and the second a day-ahead price: the two markets settle differently"):
            self.assertIn(words, c["why"])
        self.assertEqual(c["why"], c["effect_table"]["in_words"])
        self.assertIn("(first minus second) = a + b * after + e", c["footnote"])

    def test_no_number_moves(self):
        self.assertEqual(self.card["numbers"], self.kept["numbers"])
        self.assertEqual(self.card["rows"], self.kept["rows"])
        self.assertEqual(self.card["csv_name"], "erw_2026_impact_event_control.csv")  # the download keeps its name and its columns


class AControlTheEventLeftAlone(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        c = site_card()
        cls.card = m.card(left_alone(c["rows"]), c["params"], c["meta"])

    def test_it_is_still_a_control(self):
        c = self.card
        self.assertFalse(m.control_moved({**c["numbers"], "_unit": "USD/MWh"}))
        self.assertEqual(c["title"], OLD)
        self.assertEqual(list(c["inputs_words"]), ["series", "control", "date", "window"])
        self.assertIn("The control, SPP South Hub day-ahead price, went from", c["why"])
        self.assertIn("; the control: no change", c["subtitle"])
        self.assertEqual(c["callouts"][1]["label"], "Control: SPP South Hub day-ahead price, USD/MWh")
        self.assertEqual(c["chart"]["series"][1]["name"], "control: SPP South Hub day-ahead price")
        self.assertIn("(series minus control) = a + b * after + e", c["footnote"])

    def test_the_titles_of_other_cards(self):
        self.assertEqual(m.card_title({"event": "date"}, True), m.TITLE)                     # a date picked by hand keeps the analysis's name
        self.assertEqual(m.card_title({"event": "uri_2021"}), OLD)
        self.assertEqual(m.card_title({"event": "uri_2021"}, True), TITLE)
        self.assertEqual(m.card_title({"event": "elliott_2022", "series": "ercot_north_rt", "control": "ercot_west_rt"}, True),
                         "WINTER STORM ELLIOTT: ERCOT, BOTH SERIES STRUCK")
        self.assertEqual(m.card_title({"event": "cold_2025", "series": "demand_pjm", "control": "demand_miso"}, True), "JANUARY 2025 COLD: PJM AND MISO, BOTH STRUCK")


class TheSitesCard(unittest.TestCase):
    def test_its_words_are_what_the_module_makes_of_its_own_rows(self):
        c = site_card()
        again = m.card(c["rows"], c["params"], c["meta"])
        for k in again:
            if k not in ("computed_at", "csv_header"):
                self.assertEqual(c[k], again[k], k)
        self.assertEqual(c["title"], TITLE)
        self.assertNotRegex(read_by_a_reader(c), r"(?i)control")

    def test_the_public_copy_of_the_code_is_the_code(self):
        self.assertEqual(src("site", "public", "findings", "impact_study.py"), src("warehouse", "analysis", "findings", "impact_study.py"))

    def test_the_card_is_drawn_with_its_title_in_the_open(self):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            self.skipTest("the site's packages are not installed here")
        with tempfile.TemporaryDirectory() as d:
            spec, out = os.path.join(d, "spec.json"), os.path.join(d, "out.json")
            with open(spec, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "card", "component": "../components/analysis/FindingCard.tsx", "name": "FindingCard", "props": {"card": site_card(), "fold": True}}]}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", spec, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=600, encoding="utf-8")
            except (OSError, subprocess.TimeoutExpired) as exc:
                self.skipTest(f"node did not answer: {exc}")
            self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                h = json.load(f)["card"]
        self.assertIsInstance(h, str, h)
        at = h.index(TITLE)
        self.assertEqual(h[:at].count("<details"), h[:at].count("</details>"))
        words = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h)))
        self.assertIn("second series: SPP South Hub day-ahead price", words)
        self.assertIn("The second series moved too:", words)
        # what is left of the word is the download's own file name, an identifier
        self.assertEqual(re.findall(r"(?i)\S*control\S*", words.replace("erw_2026_impact_event_control.csv", "")), [])


class TheNote(unittest.TestCase):
    def test_the_method_note_says_the_rule(self):
        note = " ".join(src("docs", "methods", "automated_analysis_findings.md").split())
        self.assertIn('"WINTER STORM URI: ERCOT AND SPP, BOTH STRUCK"', note)
        self.assertIn("(chain 1010, 29 December 2026)", note)
        self.assertNotIn(EM, src("warehouse", "analysis", "findings", "impact_study.py"))


if __name__ == "__main__":
    unittest.main()
