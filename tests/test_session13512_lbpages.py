"""Session 13512 (chain 805, window 2): rows of the laptop audit on /terms, /privacy and the method notes' Variables.

  TermsRegistry   LB7, LB10: no battery, storage or shoulder-hours source and no seller source in the registry table;
                  no link to a method note the site shuts (lib/reviewer.ts NEVER); a natural gas storage report stays
  TermsCount      LB25: the count says what is counted
  Measure         LB22, LB23, LB24: the paragraphs of /terms, every paragraph and list of /privacy and the row sentence
                  of a note's Variables are held to 68 characters a line
  CodebookSite    LB8, LB26: site/data/codebook_methods.json prints no range for the value of a table whose entities
                  name a held grid, and no en or em dash
"""
import csv
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EM, EN = chr(0x2014), chr(0x2013)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def ts_regex(text, name):
    m = re.search(r"const " + name + r" = /(.+)/([a-z]*);", text)
    return m.group(1), m.group(2)


def held_row(r, words):
    """lib/toolheld.ts heldRegistryRow, read in Python."""
    gas = re.compile(r"natural[- ]gas|\bgas\b", re.I)
    if r["source"] == "erw:merchant_revenue":
        return True
    hit = words.search(r["source"]) or words.search(r["report"])
    return bool(hit) and not gas.search(r["source"]) and not gas.search(r["report"])


class TermsRegistry(unittest.TestCase):
    def setUp(self):
        self.held = src("site", "lib", "toolheld.ts")
        self.terms = src("site", "app", "terms", "page.tsx")

    def test_words_are_note_words(self):
        self.assertEqual(ts_regex(self.held, "HELD_SOURCE_WORDS"), ts_regex(src("site", "lib", "datasources.ts"), "NOTE_WORDS"))

    def test_page_filters_and_links(self):
        # session 13516 (LB35): through lib/toolheld.ts registryListed, which calls heldRegistryRow
        self.assertIn('import { registryListed } from "@/lib/toolheld";', self.terms)
        self.assertIn("DOCS.sources.filter(registryListed)", self.terms)
        self.assertIn("return !toolHeldSource(s.source) && !heldRegistryRow(s);", self.held)
        self.assertIn("s.report_url && !shutNote(s.report_url) ?", self.terms)
        self.assertIn("return !!m && NEVER.test(`/data/methods/${m[1]}`);", self.terms)
        self.assertIn('if (id === "erw:merchant_revenue") return true;', self.held)

    def test_rows_of_the_audit_left_out(self):
        words = re.compile(ts_regex(self.held, "HELD_SOURCE_WORDS")[0], re.I)
        with open(os.path.join(ROOT, "warehouse", "metadata", "sources.csv"), encoding="utf-8", newline="") as f:
            rows = {r["source"]: r for r in csv.DictReader(f)}
        for s in ["erw:storage_buildout", "erw:storage_capacity", "erw:storage_daily_cycle", "erw:storage_owners",
                  "erw:shoulder_hours", "erw:ercot_storage_rt_offers", "erw:node_basis_hourly", "erw:merchant_revenue",
                  "caiso:todays_outlook_storage", "desnz:dukes_5_16_energy_storage", "eia:eia860:energy_storage",
                  "lbnl:hybrid_ppa_prices"]:
            if s in rows:
                self.assertTrue(held_row(rows[s], words), s)
        for s in ["eia:natural-gas/stor/wkly", "eia:natural-gas/stor/cap", "erw:gas_balance_weekly", "erw:eqr_buyers"]:
            if s in rows:
                self.assertFalse(held_row(rows[s], words), s)


class TermsCount(unittest.TestCase):
    def test_count_says_what(self):
        flat = " ".join(src("site", "app", "terms", "page.tsx").replace("&apos;", "'").split())
        self.assertIn("The {data.length} data sources this site lists from the registry", flat)
        self.assertIn("the ERW's own derived tables among them; the news outlets are counted below.", flat)


class Measure(unittest.TestCase):
    def test_terms_paragraphs(self):
        ps = re.findall(r'<p className="([^"]*)"', src("site", "app", "terms", "page.tsx"))
        self.assertEqual(len(ps), 9)  # chain 1010 (LIB-14): 8 until the owner's sentence on the ERW's own code and computed tables, a paragraph of the same measure
        for c in ps:
            self.assertIn("max-w-[68ch]", c)

    def test_privacy(self):
        css = src("site", "app", "tokens.css")
        self.assertIn("[data-privacy] p,\n[data-privacy] ul {\n  max-width: 68ch;\n}", css)
        self.assertIn('<article className="max-w-3xl" data-privacy="1">', src("site", "app", "privacy", "page.tsx"))

    def test_codebook_row(self):
        self.assertIn('<p className="mb-2 max-w-[68ch] text-sm">{e.row}</p>', src("site", "components", "Codebook.tsx"))


class CodebookSite(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(src("site", "data", "codebook_methods.json"))

    def test_no_dash(self):
        text = src("site", "data", "codebook_methods.json")
        self.assertNotIn(EN, text)
        self.assertNotIn(EM, text)

    def test_no_range_over_held_rows(self):
        for k, t in [("automated_analysis_findings", "iso_hub_prices_history"), ("automated_analysis_findings", "iso_rtm_hub_prices"),
                     ("price_board", "price_board_peak_offpeak"), ("price_board", "price_board_spreads"),
                     ("cost_of_power", "cost_of_power_monthly"), ("cost_of_power", "cost_of_power_hourly_profile"),
                     ("cost_of_power", "cost_of_power_carbon"), ("stress_days", "grid_stress_days")]:
            e = next(e for e in self.d[k] if e["table"] == t)
            value = next(c for c in e["columns"] if c[0] == "value")
            self.assertNotRegex(value[4], r"-?\d[\d.]* to -?\d", (k, t))

    def test_generator(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "codebook"))
        try:
            import build_docs
        finally:
            sys.path.pop(0)
        self.assertEqual(build_docs.site_text("LLC " + EN + " Owner"), "LLC - Owner")
        self.assertEqual(build_docs.site_text("a" + EM + "b"), "a - b")
        self.assertEqual(build_docs.values_text({"lowest": 1, "highest": 2, "distinct": 3}, ranges=False), "3 distinct")
        self.assertEqual(build_docs.values_text({"lowest": 1, "highest": 2, "distinct": 3}), "1 to 2; 3 distinct")
        self.assertTrue(build_docs.HELD_ENTITY.match("nyiso:zone_a"))
        self.assertFalse(build_docs.HELD_ENTITY.match("ercot:hb_north"))


if __name__ == "__main__":
    unittest.main()
