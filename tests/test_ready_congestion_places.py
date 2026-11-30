"""Chain 795 (the congestion audit's finding 1, decided on 29 November 2026): each operator's places in a table of their own.

Each operator splits its day-ahead price against its own reference (the energy part is the same at every place of one
operator in every month the page file holds), so a congestion part compares places of one operator only. /congestion
ranked SPP's and CAISO's places in one table; it now draws the chosen operator's places as one ranked table and the
other operator's as a second under it, each headed by its operator, and drops no place. On the file built 2026-11-28,
2026: the SPP view is SPP's 2 rows and then CAISO's 7, the CAISO view CAISO's 7 and then SPP's 2 (the one table ranked
all 9: SPP North first of 9 becomes first of 2, PG&E third of 9 second of 7). Carried from session 11407's test, whose
form drew the chosen operator's places only.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FILE = os.path.join(ROOT, "site", "data", "conditions", "congestion.json")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def lists(f, op, py):
    """The places section as page.tsx builds it: the chosen operator first, each operator's places by their mean congestion part."""
    order = [op] + [o for o in f["places"] if o != op]
    return [(o, sorted((p for p in f["places"][o] if py in p["by_year"]),
                       key=lambda p: -(p["by_year"][py]["congestion_mean"] or 0))) for o in order]


@unittest.skipUnless(os.path.exists(FILE), "the congestion file is not on this machine")
class EachOperatorsPlacesApart(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FILE, encoding="utf-8") as f:
            cls.f = json.load(f)

    def test_the_energy_part_is_the_same_at_every_place_of_an_operator(self):
        for op, places in self.f["places"].items():
            months = {}
            for p in places:
                for m in p["monthly"]:
                    if m[3] is not None:
                        months.setdefault(m[0], set()).add(m[3])
            self.assertTrue(months, op)
            for mon, e in months.items():
                self.assertEqual(len(e), 1, f"{op} {mon}: {e}")

    def test_two_tables_the_chosen_operator_first_and_no_place_dropped(self):
        y = "2026"
        every = sorted(p["id"] for ps in self.f["places"].values() for p in ps if y in p["by_year"])
        for op, other in (("spp", "caiso"), ("caiso", "spp")):
            two = lists(self.f, op, y)
            self.assertEqual([o for o, _ in two], [op, other])
            for o, rows in two:
                self.assertEqual({p["id"].split(":")[0] for p in rows}, {o})
            self.assertEqual(sorted(p["id"] for _, rows in two for p in rows), every)
        self.assertEqual([len(rows) for _, rows in lists(self.f, "spp", y)], [2, 7])
        if self.f["built"].startswith("2026-11-28"):
            spp, caiso = [rows for _, rows in lists(self.f, "spp", y)]
            self.assertEqual(spp[0]["id"], "spp:SPPNORTH_HUB")
            self.assertEqual([p["id"] for p in caiso][:2], ["caiso:DLAP_SDGE-APND", "caiso:DLAP_PGAE-APND"])

    def test_a_year_the_other_operator_does_not_hold_is_said(self):
        # CAISO's places start on 10 August 2023: with SPP's 2019 chosen the second table is a sentence, not an empty table
        two = dict(lists(self.f, "spp", "2019"))
        self.assertEqual(len(two["spp"]), 2)
        self.assertEqual(two["caiso"], [])


class ThePageDoesIt(unittest.TestCase):
    def test_one_table_an_operator_headed_by_it(self):
        s = src("site", "app", "congestion", "page.tsx")
        self.assertIn("const placeLists = [op, ...Object.keys(F.places).filter((o) => o !== op)]", s)
        self.assertIn("const ranked = F.places[o].filter((p) => p.by_year[py])", s)
        self.assertIn("data-places-heading={o}>{name}&apos;s hubs and zones</h3>", s)
        self.assertIn("caption={`${name}: hubs and zones by their mean congestion part", s)
        self.assertIn("data-places-none={o}", s)
        self.assertIn("each operator's places are ranked in a table of their own, the chosen operator's first: a rank across the two operators means nothing", s)
        self.assertNotIn("const ranked = PLACES.filter", s)
        self.assertNotIn("SPP's and CAISO's places are ranked in one table here", s)
        self.assertNotRegex(s, r"export const REFERENCE_WORDS")

    def test_the_decision_and_the_note_say_it(self):
        self.assertIn("Each operator's places are ranked in a table of their own, the chosen operator's first", src("site", "app", "congestion", "Decisions.tsx"))
        note = src("docs", "methods", "grid_congestion.md")
        self.assertIn("the page ranks each operator's places in a table of their own, the chosen operator's first, and drops none", note)

    def test_no_em_dash(self):
        for p in (("site", "app", "congestion", "page.tsx"), ("site", "app", "congestion", "Decisions.tsx"),
                  ("docs", "methods", "grid_congestion.md")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
