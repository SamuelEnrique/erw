"""Session 30056 (row C910-F3): a facility outside the US keeps the country its news story states. The US sums do not move:
"US" is still written only where a US state is stated."""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def builder():
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
    spec = importlib.util.spec_from_file_location("dc_facilities_30056", os.path.join(ROOT, "warehouse", "derived", "datacenter_facilities.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class StatedCountry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = builder()

    def member(self, **kw):
        m = dict(kind="news", id="datacenter:abc", name="", operator="Firmus", developer="", state="", county="", city="", lat="", lon="",
                 mw="", mw_span="", status="", project_status="", site_type="", geo_precision="none", geo_note="", source="x", source_url="u",
                 urls=["u"], queue_mw="", **{f: "" for f in self.b.NEWS_ONLY})
        return {**m, **kw}

    def test_a_stated_country_is_kept(self):
        r = self.b.facility([self.member(stated_country="Australia")], "2026-12-22T00:00:00Z")
        self.assertEqual((r["country"], r["geo"]), ("Australia", ""))

    def test_a_us_state_comes_first(self):
        r = self.b.facility([self.member(state="TX", stated_country="Australia")], "2026-12-22T00:00:00Z")
        self.assertEqual((r["country"], r["geo"]), ("US", "US-TX"))

    def test_the_united_states_with_no_state_is_not_counted(self):
        self.assertEqual([self.b.outside_us(c) for c in ("US", "United States", "", "India")], ["", "", "", "India"])
        self.assertEqual(self.b.facility([self.member()], "2026-12-22T00:00:00Z")["country"], "")


class ThePage(unittest.TestCase):
    def test_the_row_names_its_country_and_the_sums_count_us_alone(self):
        t = src("site", "app", "datacenters", "DatacentersTable.tsx")
        self.assertIn('f.country !== "US" ? <div', t)
        self.assertIn('data-other-country="1">{f.country}</div>', t)
        self.assertIn('f.country === "US" && !cancelled(f.status)', src("site", "lib", "dctop.ts"))

    def test_no_page_says_no_source_states_a_country_of_any_row(self):
        for f in ("Body.tsx", "LargeLoad.tsx"):
            self.assertNotIn("No source the ERW reads states a country.", src("site", "app", "datacenters", f))


if __name__ == "__main__":
    unittest.main()
