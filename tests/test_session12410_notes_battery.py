"""Session 12410 (chain 805), window 3's hostile read, row M6: open method notes named battery and seller pages.

Energy Research Warehouse (ERW). Samuel's ruling of 4 December 2026: no battery tool, page or finding is linked or named
to a reviewer. A reviewer may open a method note at /data/methods/<slug> unless site/lib/reviewer.ts NEVER matches its
address or site/lib/datasources.ts marks it (NOTE_NOT_LISTED). The notes below stay open, so each is held
here to naming no battery page, no seller page and no battery tool by its title. The notes that stay shut (ask_ercot by
NEVER; datacenter_pays_algorithm by window 1's NEVER, on its own branch) are not reworded.

No network, no model, no build: the notes and the two site files are read.
"""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Words that name a battery or seller page or tool. The battery as a technology (EIA's battery series, CAISO's
# batteries) is data and is not on this list.
NAMES = (
    "/cost-of-power/battery",
    "/cost-of-power/seller",
    "/battery/customer",
    "`/shoulder`",
    "/play/",
    "`/storage`",
    "What a battery earns",
    "What a generator earns",
    "battery page",
    "battery pages",
    "generator page",
    "seller tab",
    "battery_earns_algorithm",
    "battery_stack.md",
    "battery_stress_days.md",
    "replication/battery/",
    "battery pack",
)

# The open notes row M6 named, and the others found naming a battery page in passing.
OPEN_NOTES = (
    "packages",
    "datacenter_cost",
    "grid_network",
    "ercot_as_prices_rollup",
    "policy_monitor",
    "ercot_peak_premium",
    "usage_counts",
    "eia930_caiso_break",
)
# chain 800, session 13000: shut to a reviewer since the laptop's audit rows LB11, LB15 and LB16 (5 December 2026,
# agreed with window 2): they still describe a battery table or switch or print a held grid's rows; NEVER now names them
SHUT_SINCE_LB = ("demand_growth", "node_basis", "stress_days", "ercot_disclosure_scoping")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def ts_regex(text, name):
    m = re.search(r"export const " + name + r" = /(.+)/([a-z]*);", text)
    return re.compile(m.group(1).replace("\\/", "/"), re.I if "i" in m.group(2) else 0)


class TheOpenNotesNameNoBatteryPage(unittest.TestCase):
    def test_each_open_note_names_no_battery_or_seller_page(self):
        for slug in OPEN_NOTES:
            note = src("docs", "methods", slug + ".md")
            for words in NAMES:
                self.assertNotIn(words, note, f"{slug}.md names {words!r}")

    def test_these_notes_are_open_to_a_reviewer(self):
        never = ts_regex(src("site", "lib", "reviewer.ts"), "NEVER")
        data = src("site", "lib", "datasources.ts")
        # chain 800 (4 December): NOTE_NOT_LISTED is NOTE_WORDS on the slug or NEVER on the note's path; NEVER is tested above
        w = re.search(r"const NOTE_WORDS = /(.+)/([a-z]*);", data)
        not_listed = re.compile(w.group(1), re.I if "i" in w.group(2) else 0) if w else ts_regex(data, "NOTE_NOT_LISTED")
        for slug in OPEN_NOTES:
            self.assertFalse(never.search("/data/methods/" + slug), slug)
            self.assertFalse(not_listed.search(slug), slug)

    def test_the_package_note_counts_the_battery_figures_in_words(self):
        note = src("docs", "methods", "packages.md")
        self.assertIn("Eight of ten are reproduced exactly", note)
        self.assertIn("The table lists eight of the ten. The other two are figures of a page in review", note)

    def test_the_datacenter_note_still_says_what_its_contract_is(self):
        note = " ".join(src("docs", "methods", "datacenter_cost.md").split())
        self.assertIn("This is a seller's contract arithmetic with the sign of a buyer (`site/lib/datacenter.ts`, `contractResult`)", note)
        self.assertIn("the first tab of the cost of power tools.", note)

    def test_the_notes_row_m6_names_that_stay_shut(self):
        never = ts_regex(src("site", "lib", "reviewer.ts"), "NEVER")
        self.assertTrue(never.search("/data/methods/ask_ercot"))
        # datacenter_pays_algorithm is shut by window 1's NEVER (wip/c800-h-never, 56bffc9bb), not on this branch yet

    def test_no_em_dash(self):
        for slug in OPEN_NOTES:
            self.assertNotIn(chr(0x2014), src("docs", "methods", slug + ".md"), slug)
        self.assertNotIn(chr(0x2014), src("tests", "test_session12410_notes_battery.py"))


if __name__ == "__main__":
    unittest.main()
