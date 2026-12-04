"""Session 12210 (chain 800, hostile read M1, M2, M7 and L1, Samuel's word of 4 December 2026): what a reviewer may not open.

Energy Research Warehouse (ERW). No network, no model, no build. Read from the source files: site/lib/reviewer.ts's
NEVER now shuts, for a reviewer, every method note whose name names a held grid (M1), the notes that carry a held
grid's price (M2: datacenter_pays_algorithm, events), the seller's method (M7: generator_earns_algorithm) and every
Research week page (L1: /research/<week>), whatever query, hash, closing slash, escape or letter case the address
carries; and /data lists none of those notes, on the server (site/lib/datasources.ts NOTE_NOT_LISTED reads NEVER).
cost_of_power stays open: it is the Datacenters page's own method. The node tests of site/scripts/test-reviewer.mjs run
the same addresses through the proxy (tests/test_session12201_reviewer.py runs them when the site's packages are in).

    python -m unittest tests.test_session12210_never -v
"""

import os
import re
import unittest
from urllib.parse import unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# the NEVER of session 12206, kept byte for byte at the head of the new one (window 2 adds its ask notes at the end)
OLD_NEVER = r"batter|storage|shoulder|\/play(\/|$)|game|seller|\/demos(\/|$)|^\/grid\/(pjm|miso|nyiso|isone)(\/|$)"
HELD = re.compile(r"pjm|miso|nyiso|isone", re.I)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def never_source():
    return re.search(r"export const NEVER = /(.*)/i;", src("site", "lib", "reviewer.ts")).group(1)


NEVER = re.compile(never_source().replace("\\/", "/"), re.I)


def plain(path):
    """site/lib/reviewer.ts plainPath: no query, no hash, no closing slash, escapes decoded."""
    p = re.split(r"[?#]", path)[0].rstrip("/") or "/"
    return unquote(p)


def listed():
    block = src("site", "lib", "reviewer.ts").split("export const REVIEWER_PAGES")[1].split("];")[0]
    return [(m.group(1), m.group(2) == "true") for m in re.finditer(r'\{ path: "([^"]+)", under: (true|false) \}', block)]


def may(path):
    """site/lib/reviewer.ts reviewerMay, less the query's grids (tests/test_session12201_reviewer.py holds those)."""
    p = plain(path)
    if NEVER.search(p):
        return False
    return any(p == e or (u and p.startswith(e + "/")) for e, u in listed())


def variants(path):
    """The same page by other spellings: a query, a hash, a closing slash, other letter case, an escape."""
    head, last = path.rsplit("/", 1)
    return [path, path + "?x=1", path + "#a", path + "/", path + "/?x=1#a", path.upper(), head + "/" + last.title(),
            head + "/%" + format(ord(last[0]), "02x") + last[1:]]


def slugs():
    return sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, "docs", "methods")) if f.endswith(".md"))


def weeks():
    return sorted(f for f in os.listdir(os.path.join(ROOT, "docs", "analysis")) if re.fullmatch(r"\d{4}-W\d{2}", f))


def not_listed(slug):
    """site/lib/datasources.ts NOTE_NOT_LISTED: its words, or a note NEVER shuts."""
    words = re.search(r"const NOTE_WORDS = /(.*)/i;", src("site", "lib", "datasources.ts")).group(1)
    return bool(re.search(words, slug, re.I)) or bool(NEVER.search(f"/data/methods/{slug}"))


class M1HeldGridNotes(unittest.TestCase):
    def test_every_note_naming_a_held_grid_is_shut_in_every_spelling(self):
        held = [s for s in slugs() if HELD.search(s)]
        self.assertGreaterEqual(len(held), 21, held)
        for s in ("pjm_rpm_capacity_prices", "nyiso_dam_zone_prices", "isone_rtm_zone_prices", "miso_as_prices", "reserve_quantities_nyiso_spp"):
            self.assertIn(s, held)
        for s in held:
            for v in variants(f"/data/methods/{s}"):
                self.assertFalse(may(v), v)

    def test_the_list_on_data_names_none_of_them_on_the_server(self):
        ds = src("site", "lib", "datasources.ts")
        self.assertIn("NEVER.test(`/data/methods/${slug}`)", ds)
        # joined with window 2's branch (4 December): the list filters with noteListed, NOTE_NOT_LISTED's opposite
        self.assertIn("return !NOTE_NOT_LISTED.test(slug);", ds)
        self.assertIn("methods: t.methods.filter(noteListed)", ds)
        page = src("site", "app", "data", "page.tsx")
        self.assertNotIn('"use client"', page)
        # joined with window 2's /data (4 December): its only note links are each tool's t.methods, which notesByTool
        # filters with noteListed above; an unfiltered list of every note would be a fault
        self.assertIn("{t.methods.map((m) => <dd key={m}", page)
        self.assertNotIn("Object.entries(DOCS.methods).map", page)
        for s in slugs():
            if HELD.search(s):
                self.assertTrue(not_listed(s), s)

    def test_the_old_alternatives_stand_unchanged_first(self):
        self.assertTrue(never_source().startswith(OLD_NEVER + "|"), never_source())

    def test_other_notes_stay_open(self):
        for s in ("cost_of_power", "grid_network", "eia860m_operating_generators", "noaa_ncei_storm_events", "doe_oe417_events", "caiso_as_prices"):
            self.assertIn(s, slugs())
            self.assertTrue(may(f"/data/methods/{s}"), s)
            self.assertFalse(not_listed(s), s)
        # a table's name is not a path: lib/about.ts tests table names against NEVER
        for t in ("pjm_rpm_capacity_prices", "events", "nyiso_dam_zone_prices"):
            self.assertIsNone(NEVER.search(t), t)


class M2HeldPricesInNotes(unittest.TestCase):
    def test_datacenter_pays_algorithm_and_events_are_shut(self):
        # window 2's read of 4 December: five more open notes print a held grid's own figures
        for s in ("datacenter_pays_algorithm", "events", "iso_zone_prices_history", "iso_dam_hub_prices", "iso_trader_daily",
                  "capacity_and_ancillary", "event_study"):
            self.assertIn(s, slugs())
            for v in variants(f"/data/methods/{s}"):
                self.assertFalse(may(v), v)
            self.assertTrue(not_listed(s), s)


class M7TheSellersMethod(unittest.TestCase):
    def test_generator_earns_algorithm_is_shut(self):
        self.assertIn("generator_earns_algorithm", slugs())
        for v in variants("/data/methods/generator_earns_algorithm"):
            self.assertFalse(may(v), v)

    def test_cost_of_power_stays_the_datacenters_method(self):
        self.assertTrue(may("/data/methods/cost_of_power"))
        self.assertIn("/data/methods/cost_of_power", src("site", "scripts", "test-reviewer.mjs"))


class L1ResearchWeeks(unittest.TestCase):
    def test_every_week_page_is_shut_in_every_spelling(self):
        self.assertIn("2026-W45", weeks())
        for w in weeks():
            for v in variants(f"/research/{w}") + [f"/research/{w.lower()}"]:
                self.assertFalse(may(v), v)

    def test_research_and_its_cards_stay_open(self):
        self.assertTrue(may("/research"))
        self.assertTrue(may("/research/"))
        self.assertTrue(may("/research?grid=ercot"))
        self.assertTrue(may("/research/card/negative_prices_west"))
        self.assertFalse(may("/research/card/battery_revenue"))
        self.assertIn(("/research", True), listed())


class TheFiles(unittest.TestCase):
    def test_no_em_or_en_dash(self):
        for parts in (("site", "lib", "reviewer.ts"), ("site", "lib", "datasources.ts"), ("site", "scripts", "test-reviewer.mjs"),
                      ("tests", "test_session12210_never.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


if __name__ == "__main__":
    unittest.main()
