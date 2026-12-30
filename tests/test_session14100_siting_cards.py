"""Session 14100 (chain 800, Samuel's instruction of 6 December 2026): Research's two siting cards, redrawn on the day.

Energy Research Warehouse (ERW). "Research's two siting cards redrawn with today's figures and the name Datacenters, or
kept from a reviewer." The two cards (site/data/findings/siting_gigawatt.json and siting_flexible.json) were computed
again by their own generator (site/scripts/siting-card.mjs) on 6 December 2026 from the files of the page they describe
(/cost-of-power, "Datacenters", its All grids view): every figure came out as before, since the warehouse's ERCOT load
zone table (ercot_zone_prices_history) still ends on 29 November 2026 and the last twelve whole months are 2025-11 to
2026-10. The callouts' energy part was read a second time from that table's rows (LZ_SOUTH 34.86725, LZ_AEN 39.0095...,
the day-ahead mean of 8,760 hours; HB_HUBAVG 34.5886... from ercot_all_hub_prices_history). This test holds the result:
the name "Datacenters", no older name, the day they were computed, and the page they name open to a reviewer. Since session
30080 the cards are kept from a reviewer and a visitor (both match lib/reviewer.ts NEVER): their figures hold the Texas
commission's transmission charge. No network, no model, no build.

    python -m unittest tests.test_session14100_siting_cards -v
"""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CARDS = ("siting_gigawatt", "siting_flexible")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def card(cid):
    return json.loads(src("site", "data", "findings", f"{cid}.json"))


def never():
    """lib/reviewer.ts NEVER, the one list of what a reviewer never sees, as a Python pattern."""
    m = re.search(r"export const NEVER = /(.+)/i;", src("site", "lib", "reviewer.ts"))
    return re.compile(m.group(1), re.I)


class TheTwoCards(unittest.TestCase):
    def test_the_name_is_datacenters(self):
        for cid in CARDS:
            c = card(cid)
            self.assertIn('the All grids view of "Datacenters"', c["source_line"], cid)
            self.assertIn('the All grids view of "Datacenters" (/cost-of-power?view=allgrids', c["footnote"], cid)
            words = json.dumps(c, ensure_ascii=False).lower()
            for old in ("what a datacenter pays", "cost of power", "all grids tab"):
                self.assertNotIn(old, words, f"{cid}: {old}")

    def test_computed_on_or_after_the_review_day(self):
        # redrawn on 6 December 2026; the data machine's daily run may compute them again later, never earlier
        for cid in CARDS:
            self.assertGreaterEqual(card(cid)["computed_at"][:10], "2026-12-06", cid)

    def test_the_callouts_are_the_cards_own_numbers(self):
        g, f = card("siting_gigawatt"), card("siting_flexible")
        two = lambda v: f"{v:,.2f}"
        self.assertEqual(g["callouts"][0]["before"]["text"], two(g["numbers"]["least_allin"]))
        self.assertEqual(g["callouts"][0]["after"]["text"], two(g["numbers"]["most_allin"]))
        self.assertAlmostEqual(g["numbers"]["least_allin"], g["numbers"]["least_energy"] + g["numbers"]["least_tx"], places=9)
        self.assertEqual(f["callouts"][0]["before"]["text"], two(f["numbers"]["saved_least"]))
        self.assertEqual(f["callouts"][0]["after"]["text"], two(f["numbers"]["saved_most"]))
        self.assertEqual(f["callouts"][2]["before"]["text"], two(f["numbers"]["hub_flat"]))
        self.assertEqual(f["callouts"][2]["after"]["text"], two(f["numbers"]["hub_flex"]))
        # no held grid's figure: every row the cards name is ERCOT's
        for k in ("least_row", "most_row"):
            self.assertTrue(g["numbers"][k].startswith("ercot:"), k)
        for k in ("saved_least_row", "saved_most_row", "lost_fewest_row", "lost_most_row", "hub_row"):
            self.assertTrue(f["numbers"][k].startswith("ercot:"), k)

    def test_kept_from_a_reviewer(self):
        # lib/researchhide.ts cardShown: a card is left out when its ids, title or tables match NEVER; these two are, by id (session 30080)
        pat = never()
        for cid in CARDS:
            c = card(cid)
            self.assertTrue(pat.search(c["card_id"]), cid)
            for part in (c["title"], " ".join(c["tables"])):
                self.assertIsNone(pat.search(part), f"{cid}: {part}")
            self.assertIsNone(re.search(r"batter|storage", f"{c['card_id']} {c['title']}", re.I), cid)
        # the page the cards name is open to a reviewer, under the name Datacenters
        rv = src("site", "lib", "reviewer.ts")
        self.assertIn('{ path: "/cost-of-power", under: false },', rv)
        self.assertIn('{ label: "Datacenters", href: "/cost-of-power" },', rv)

    def test_the_csv_heads_agree(self):
        for cid in CARDS:
            c = card(cid)
            csv = src("site", "public", "findings", f"{cid}.csv").splitlines()
            self.assertEqual(csv[:len(c["csv_header"])], [f"# {h}" for h in c["csv_header"]], cid)


if __name__ == "__main__":
    unittest.main()
