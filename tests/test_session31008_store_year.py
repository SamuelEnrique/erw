"""Session 31006: the year's list and the laws of a niche come from its checked store. No model, no network."""

import datetime as dt
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import events as ev  # noqa: E402
import store_run as SR  # noqa: E402
import store_year as SY  # noqa: E402


def event(day, told, kind=5, rank=1, pages=("S1",), actor="", **state):
    return {"date": day, "what": told, "kind": ev.KINDS[kind], "rank": rank, "ids": list(pages), "actor": actor, "state": state or {"is": "final"}}


SINCE = dt.date(2025, 12, 21)


class TheList(unittest.TestCase):
    def test_each_event_once_with_where_it_stands_and_its_day(self):
        a = event("2026-09-30", "IONNA said it had passed 180 live sites.", 11, **{"is": "followed", "date": "2026-11-18", "what": "IONNA had grown to over 220 locations.", "ids": ["S2"]})
        b = event("2026-07-01", "The loan of USD 5 million was signed and is not closed yet.", 2, pages=("S3",), **{"is": "still open", "date": "2026-07-01", "what": "The loan was signed and is not closed yet.", "ids": ["S3"]})
        got = SY.lines([a, b], {"S1", "S2", "S3"}, SINCE)
        self.assertEqual(got[0]["what"], "IONNA said it had passed 180 live sites. As of 18 November 2026, IONNA had grown to over 220 locations.")
        self.assertEqual(got[0]["sources"], ["S1", "S2"])
        self.assertEqual(got[1]["what"], b["what"])      # told already

    def test_two_orders_of_one_day_stay_two_and_one_told_twice_is_one(self):
        a = event("2026-01-22", "FERC upheld on rehearing its approval of the fast track study of the Midcontinent operator.", pages=("S1",))
        b = event("2026-01-22", "FERC upheld on rehearing its approval of the expedited process of the Southwest Power Pool.", pages=("S2",))
        c = event("2026-01-22", "FERC upheld on rehearing its approval of the fast track study.", pages=("S1",), rank=2)
        self.assertEqual(len(SY.lines([a, b, c], {"S1", "S2"}, SINCE)), 2)

    def test_outside_the_span_unchecked_or_of_the_third_rank_is_not_listed(self):
        self.assertEqual(SY.lines([event("2025-12-17", "Something happened before the span."), event("2026-02-01", "No reader saw this one.", pages=("S9",)),
                                   event("2026-02-01", "A small thing happened then.", rank=3)], {"S1"}, SINCE), [])

    def test_the_words_about_the_reading_leave_a_cell(self):
        self.assertEqual(SY.plain("A joint venture of BMW and Honda (the page gives no shares)"), "A joint venture of BMW and Honda")
        self.assertEqual(SY.plain("USD 92 million for the shares; the page gives no total for the offering"), "USD 92 million for the shares")
        self.assertEqual(SY.plain("The project is suspended; no later page read says it has been taken up again."), "The project is suspended.")
        self.assertEqual(SY.plain("not named on the form"), "")
        self.assertEqual(SY.plain("Its page lists 3 plants."), "Its page lists 3 plants.")


class ThePolicy(unittest.TestCase):
    def run_(self, *events, actions=()):
        by = {i: {"id": i, "url": f"https://x.gov/{i}", "title": "Agency: a page", "checked": True} for i in ("S1", "S2", "S3")}
        changed = [{"date": x["date"], "text": {"text": x["what"], "sources": x["sources"]}, "ev": x["ev"]} for x in SY.lines(events, set(by), SINCE)]
        return SY.policy(changed, list(actions), "", by, lambda *_: None)

    def test_a_law_is_told_once_under_policy_and_leaves_the_list(self):
        law = event("2026-10-01", "The Department of Agriculture made chargers ineligible for its energy grants.", 6, **{"is": "followed", "date": "2026-10-16", "what": "The rule took effect.", "ids": ["S2"]})
        deal = event("2026-08-01", "Alpha bought Beta for USD 5 million.", 4, pages=("S3",))
        acts, rest = self.run_(law, deal, actions=[{"date": "2026-10-03", "agency": "USDA", "title": "Chargers ineligible for Department of Agriculture energy grants", "why": "", "url": "u", "read": ""}])
        self.assertEqual([(a["agency"], a["title"], a["why"], a["sources"]) for a in acts],
                         [("Department of Agriculture", law["what"], "As of 16 October 2026, the rule took effect.", ["S1", "S2"])])
        self.assertEqual([x["ev"]["what"] for x in rest], [deal["what"]])

    def test_the_body_an_act_is_by(self):
        for actor, line, page, want in (
                ("", "The Bureau of Land Management's Utah geothermal lease sale took USD 24,706,280.", "", "Bureau of Land Management"),
                ("AFPM", "The American Fuel & Petrochemical Manufacturers sued in the D.C. Circuit to challenge EPA's volumes.", "AFPM suing EPA over RFS rule", "D.C. Circuit"),
                ("Sierra Club", "Sierra Club and the Natural Resources Defense Council asked for a review.", "", ""),
                ("CARB", "California's Air Resources Board issued guidance on its credit market.", "", "California's Air Resources Board"),
                ("", "Alpha bought a pellet plant.", "Alpha", "")):
            self.assertEqual(SY.agency({"actor": actor}, line, page), want, line)

    def test_a_company_s_own_affair_is_no_policy(self):
        for what in ("Alpha was sued in a securities class action in the federal court.", "The Nuclear Regulatory Commission issued a licence to Alpha.", "Nasdaq told Alpha that its shares closed below the minimum bid price."):
            acts, rest = self.run_(event("2026-10-01", what))
            self.assertEqual((acts, len(rest)), ([], 1), what)


class TheRows(unittest.TestCase):
    def test_a_role_older_than_the_company_s_newest_event_gives_way_to_the_writer(self):
        row = {"name": "Alpha Fuels", "role": "Is before a final investment decision.", "as_of": "2026-09-30", "owner": "", "owner_as": ""}
        keys = lambda n: {n.lower()}      # noqa: E731
        SR.newest([row], [event("2026-11-05", "Alpha Fuels took its final investment decision.")], keys)
        self.assertEqual(row["newer"], "2026-11-05")
        new = "Took the final investment decision on its expansion in November 2026."
        self.assertEqual(SR._value(row, new), new)
        SR.newest([row], [event("2026-08-05", "Alpha Fuels did a thing.")], keys)
        self.assertEqual(SR._value(row, new), row["role"])


if __name__ == "__main__":
    unittest.main()
