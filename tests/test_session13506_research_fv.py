"""Session 13506 (chain 810, the long run of 5 December 2026): the first-visit read of /research
(docs/reviews/scv-2026-12-04/first-visit/research.md), the rows its Challenge kept or changed, held in the source."""
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def card(name):
    return json.loads(src("site", "data", "findings", name + ".json"))


class ResearchFirstVisit(unittest.TestCase):
    def test_fr1_renders_for_the_internal_view_only(self):
        fc = src("site", "components", "analysis", "FindingCard.tsx")
        self.assertNotIn("Renders:", fc)
        self.assertIn("<RenderLinks cardId={card.card_id} />", fc)
        rl = src("site", "components", "analysis", "RenderLinks.tsx")
        self.assertTrue(rl.startswith('"use client";'))
        self.assertIn("if (!internal) return null;", rl)

    def test_fr2_fr5_fr14_fr15_the_page(self):
        p = src("site", "app", "research", "page.tsx")
        self.assertNotIn("data-card-filed", p)                                               # FR5
        self.assertIn("{inside ? earlier(c.id).map((old) => (", p)                          # FR2
        self.assertIn("data-superseded={old.card_id}", p)
        self.assertIn("One finding a day from US energy data, with its chart and its source.", p)   # FR15
        self.assertIn('approvedFindings().filter((f) => f.date <= todayPacific()).length > 1 ? (\n          <nav className="page-index"', p)  # FR14

    def test_fr6_fr12_fr16_fr22_the_card(self):
        fc = src("site", "components", "analysis", "FindingCard.tsx")
        self.assertIn("{folded ? null : inputsLine}", fc)
        self.assertIn("{folded ? inputsLine : null}", fc)
        self.assertIn('toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })', fc)
        self.assertIn("Computed {computedDay}.", fc)
        self.assertNotIn("cursor-help italic", fc)
        self.assertIn('card.effect_table ? "Method and estimates" : "Method"', fc)

    def test_fr7_fr9_fr10_labels(self):
        self.assertNotIn('" (default)"', src("site", "components", "analysis", "FormChart.tsx"))
        self.assertIn('label: "No single grid"', src("site", "lib", "researchrules.ts"))
        self.assertIn("No card matches both. Choose All in one row.", src("site", "components", "research", "Library.tsx"))

    def test_fr26_the_card_page(self):
        p = src("site", "app", "research", "card", "[id]", "page.tsx")
        self.assertIn('<FindingCard card={c} formKey="form" held={filesHeld(c)} />', p)
        self.assertNotIn('data-not-held="page"', p)

    def test_fr3_fr4_fr17_fr18_fr27_card_words(self):
        self.assertNotIn("arbitrage", json.dumps(card("peak_hour_moved")))
        self.assertNotIn("The biggest swing of all", card("who_rescues_whom")["why"])
        g = json.dumps(card("peak_hour_grids"))
        self.assertNotIn("from 17 to 17", g)
        self.assertNotIn("from 6 to 6", g)
        self.assertIn("the median peak hour stayed at 17, the most common peak hour at 6", g)
        # chain 900 (session 21037, Samuel's word of 17 December 2026): SPP's sentence set its one full year (2025)
        # against 2026 to date, whose median peak hour moves as days come in: 16 on 5 December, 15 on 16 December. The
        # sentence followed its numbers; the pin of "from 15 to 16" did not. So every grid's sentence is held to its
        # own numbers by FR17's rule (an hour that did not change has stayed), where only full years stay pinned above.
        pg = card("peak_hour_grids")
        n = pg["numbers"]
        for grid, words in pg["grid_words"].items():
            fy = n.get(f"{grid}_full_years")
            if fy is None:
                continue
            ta, tb = ("full0", "full1") if fy >= 2 else ("full1", "this") if fy == 1 and n.get(f"{grid}_this_year") is not None else ("first", "this")
            m0, m1 = (f"{n[f'{grid}_{t}_median_hour']:,.0f}" for t in (ta, tb))
            c0, c1 = (f"{n[f'{grid}_{t}_modal_hour']:,.0f}" for t in (ta, tb))
            med = f"stayed at {m0}" if m0 == m1 else f"went from {m0} to {m1}"
            if c0 == c1:
                mod = f"at {c0}" if m0 == m1 else f"stayed at {c0}"
            else:
                mod = f"went from {c0} to {c1}" if m0 == m1 else f"from {c0} to {c1}"
            self.assertIn(f"the median peak hour {med}, the most common peak hour {mod},", words["in_words"], grid)
            self.assertIn(f"the median peak hour {med}, the most common peak hour {mod},", g, grid)
        self.assertIn('"axis_note": "One timeline for every grid; a year with fewer than 300 days is drawn as held (hover gives its days). '
                      'Left axis: one shared scale. Right axis (solar MW): one shared scale."', src("site", "data", "findings", "peak_hour_grids.json"))
        # chain 1010 (ECO-11, 29 December 2026): the card is still titled by its event and its grid; since SPP was struck by
        # the same storm it is no control, and the title names both ("... ERCOT AGAINST A CONTROL" until then, and still
        # for a second series the card's test leaves alone: tests/test_c1010_eco11.py)
        self.assertEqual(card("impact_study")["title"], "WINTER STORM URI: ERCOT AND SPP, BOTH STRUCK")
        self.assertIn('TITLE = "IMPACT OF AN EVENT ON A SERIES"', src("warehouse", "analysis", "findings", "impact_study.py"))

    def test_fr19_fr20_fr21_siting_cards(self):
        f, g = card("siting_flexible"), card("siting_gigawatt")
        for c in (f, g):
            # session 14000 (review page question 18): the page is "Datacenters" on the cards, its view "the All grids view"
            self.assertTrue(c["source_line"].startswith('Source: ERW, the All grids view of "Datacenters", from ERCOT'), c["id"])
            self.assertIn('Data: the All grids view of "Datacenters" (', c["footnote"])
            self.assertNotIn("What a datacenter pays", json.dumps(c))
            self.assertNotIn("All grids tab", json.dumps(c))
            self.assertNotIn("/cost-of-power?", c["source_line"])
        self.assertNotIn("(event ", f["why"])
        self.assertIn('hubs and load zones listed on "Datacenters" hold every part', g["why"])
        self.assertNotIn("the tab's", g["why"])

    def test_no_em_dash(self):
        for p in (("site", "components", "analysis", "FindingCard.tsx"), ("site", "components", "analysis", "RenderLinks.tsx"),
                  ("site", "app", "research", "page.tsx"), ("site", "scripts", "siting-card.mjs")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
