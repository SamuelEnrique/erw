"""Session 31006: the year's list and the laws of a niche come from its checked store. No model, no network."""

import datetime as dt
import json
import os
import sys
from types import SimpleNamespace
import unittest
from unittest import mock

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
        self.assertEqual(got[0]["what"], "IONNA said it had passed 180 live sites. IONNA had grown to over 220 locations (as of 18 November 2026).")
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
                         [("Department of Agriculture", law["what"] + " The rule took effect (as of 16 October 2026).", "", ["S1", "S2"])])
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


class AfterTheReaders(unittest.TestCase):
    """What the eight readers of the second tries named, mended where every niche gains (21 December 2026)."""

    def test_one_announcement_of_one_day_is_one_line(self):
        a = event("2026-04-14", "Alpha and Beta announced a partnership of 350 sites.", 11, actor="Alpha")
        b = event("2026-04-14", "Alpha takes over the running of Beta's old chargers.", 11, actor="Alpha", rank=2)
        got = SY.lines([a, b], {"S1"}, SINCE)
        self.assertEqual([x["what"] for x in got], [a["what"] + " " + b["what"]])

    def test_a_deadline_that_has_passed_says_nothing(self):
        day = dt.date(2026, 12, 21)
        self.assertEqual(SY.still_worth("It is a proposed rule, with comments due by 13 October 2026.", "The agency proposed a rule on wells.", day), "")
        self.assertEqual(SY.still_worth("It is a proposed rule, with comments due by 13 January 2027.", "The agency proposed a rule on wells.", day),
                         "It is a proposed rule, with comments due by 13 January 2027.")
        self.assertEqual(SY.plain("Blackstone, CDPQ and its management, as Invenergy stated it in June 2023"), "Blackstone, CDPQ and its management (June 2023)")

    def test_a_state_that_is_an_event_of_the_list_is_told_once(self):
        feb = event("2026-02-19", "LanzaJet held the first close of its round.", 4, **{"is": "followed", "date": "2026-10-15", "what": "LanzaJet sold USD 20 million of notes.", "ids": ["S2"]})
        octo = event("2026-10-15", "LanzaJet sold USD 20 million of notes to its holders.", 4, pages=("S2",))
        self.assertEqual([x["what"] for x in SY.lines([feb, octo], {"S1", "S2"}, SINCE)], [octo["what"], feb["what"]])

    def test_a_figure_of_millions_written_out_in_full(self):
        import run as R
        self.assertTrue(R.in_full("50", "a payment of USD 50 million", ["a base price of $50,000,000 in cash"]))
        self.assertFalse(R.in_full("60", "a payment of USD 60 million", ["a base price of $50,000,000 in cash"]))
        self.assertFalse(R.in_full("50", "50 plants", ["$50,000,000"]))

    def test_a_listed_company_of_the_same_name_is_not_it(self):
        base = {"ticker": "", "owner": "", "owner_as": "", "round": None, "role": "Makes chargers and runs sites in two states.", "as_of": "2026-12-21", "kind": "", "ids": {"role": ["S1"]}, "read": "2026-12-21"}
        got = [dict(base, name="Gravity", status=""), dict(base, name="Beta", status="Private")]
        rows = [{"name": "Gravity", "status": "Public", "ticker": "GRVY", "value": "x", "sources": []}, {"name": "Beta", "status": "Private", "value": "x", "round": "not disclosed", "sources": []}]
        out = SR.stand(rows, got, lambda n: {n.lower()}, lambda *_: None)
        self.assertEqual([(x["name"], x["round"]) for x in out], [("Beta", SR.NO_ROUND_FOUND)])

    def test_a_trend_says_its_gaps_and_a_title_no_more_than_its_fact(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        s = {"points": [[f"{y}-01-01", 1.0] for y in range(2010, 2026) if y not in (2019, 2020, 2022)], "freq": "P1Y"}
        self.assertTrue(R.says_gaps("It fell.", s, no, "t").endswith("The series drawn has no value for 2019, 2020 or 2022."))
        self.assertEqual(R.says_gaps("It fell.", dict(s, points=[[f"{y}-01-01", 1.0] for y in range(2010, 2026)]), no, "t"), "It fell.")
        self.assertEqual(R.title_past_its_fact("Foreign enrichment bought fell faster than all, lowering its share", "It fell 20% from 2024.", no, "t"), "Foreign enrichment bought fell faster than all")
        self.assertEqual(R.title_past_its_fact("Foreign uranium fell with all purchases, its share little changed", "That was 93% of all the uranium.", no, "t"),
                         "Foreign uranium fell with all purchases, its share little changed")

    def test_a_series_far_below_its_high_says_so_and_a_year_still_open_says_how_much(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        s = {"points": [[f"{2003 + i}-01-01", v] for i, v in enumerate([72, 92.2, 80, 78, 70, 66, 65, 64, 69.9])], "freq": "P1Y", "unit": "percent", "id": "x"}
        self.assertEqual(R.says_high("It was 69.9% in 2011.", s, no, "t"), "It was 69.9% in 2011. The highest value from 2003 on was 92.2%, in 2004.")
        self.assertEqual(R.says_high("It was 69.9% in 2011, below its peak.", s, no, "t"), "It was 69.9% in 2011, below its peak.")
        import pandas as pd
        table = pd.DataFrame([dict(entity="queue:us:all", variable=v, ts_utc="2011-01-01T00:00:00Z", value=x) for v, x in (("cohort_operating_mw_pct", 8.3), ("cohort_withdrawn_mw_pct", 69.9))])
        q = dict(s, id="erw:queue_outcomes_annual|queue:us:all|cohort_operating_mw_pct")
        with mock.patch.object(R.sr, "table_now", return_value=table):
            self.assertEqual(R.says_open("8.3% operated.", q, no, "t"), "8.3% operated. Another 21.8% of the 2011 MW had neither withdrawn nor begun operating by then, so the share can still rise.")

    def test_a_publishers_later_figure_is_told_in_the_trend(self):
        trend = {"n": 1, "title": "Price holds near its level", "series": {"id": "erw:t|e|export_price"}, "fact": {"text": "It was USD 205.71 in May.", "sources": ["E1"]}, "sources": ["E1"]}
        e = event("2026-12-14", "EIA put the September price at USD 203.47, 4.4% below a year before.", 1, pages=("S4",))
        later = [{"series": "|export_price", "date": "2026-12-14", "event": "EIA put the September", "title": "Price fell below its level of a year before"}]
        SR.tell_later([trend], later, [e], {"S9"}, lambda *_: None)
        self.assertEqual(trend["title"], "Price holds near its level")      # no checked page: nothing told
        SR.tell_later([trend], later, [e], {"S4"}, lambda *_: None)
        self.assertEqual((trend["title"], trend["fact"]["sources"]), ("Price fell below its level of a year before", ["E1", "S4"]))
        self.assertTrue(trend["fact"]["text"].endswith("in May. EIA put the September price at USD 203.47, 4.4% below a year before."))
        two = {"n": 3, "title": "x", "series": {"id": "erw:t|e|export_price"}, "fact": {"text": "It was USD 205.71 in May.", "sources": ["E1"]}, "sources": ["E1"], "table": {"rows": [["2025-09-01", "212.82"], ["2026-05-01", "205.71"]]}}
        SR.tell_later([two], [dict(later[0], value=203.47, words="USD 203.47", period="2026-09", publisher="EIA")], [e], {"S4"}, lambda *_: None)
        self.assertTrue(two["fact"]["text"].endswith("in May. EIA's report of 14 December 2026 puts September 2026 at USD 203.47, 4.4% below September 2025."), two["fact"]["text"])

    def test_money_in_one_form_and_no_words_about_the_reading(self):
        self.assertEqual(SY.plain("Sixth Street bought over $1.5bn of shares, and Oxford lent $50m"), "Sixth Street bought over USD 1.5 billion of shares, and Oxford lent USD 50 million")
        self.assertEqual(SR.round_words({"kind": "Strategic investment by Sojitz, the latest its pages tell of", "amount": "$10 million", "date": "2024-03"}), "Strategic investment by Sojitz, USD 10 million, March 2024")

    def test_a_license_since_vacated_says_so_on_its_own_line(self):
        jan = event("2026-01-29", "The port received its federal license.", 1, **{"is": "followed", "date": "2026-08-12", "what": "A federal court vacated the license.", "ids": ["S2"]})
        aug = event("2026-08-12", "A federal court vacated the license of the port.", 1, pages=("S2",))
        got = [x["what"] for x in SY.lines([jan, aug], {"S1", "S2"}, SINCE)]
        self.assertTrue(got[1].startswith("The port received its federal license. A federal court vacated the license"))

    def test_a_month_against_its_year(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        pts = [[f"2025-{m:02d}-01", 4.0] for m in range(1, 11)] + [[f"2026-{m:02d}-01", 9.0] for m in range(1, 10)] + [["2026-10-01", 2.7]]
        title, fact = R.year_so_far("Share curtailed fell from a year before", "It was 2.7% in October 2026.", {"points": pts, "freq": "P1M", "unit": "percent"}, no, "t")
        self.assertEqual(title, "Share curtailed fell from a year before, though higher in 9 of the year's 10 months")
        self.assertTrue(fact.endswith("In 9 of the 10 months from January to October 2026 it stood higher than in the same month of 2025."))
        self.assertEqual(R.year_so_far("Exports fell", "x", {"points": pts[:10], "freq": "P1M", "unit": "x"}, no, "t")[0], "Exports fell")

    def test_a_title_that_says_what_came_after_a_month(self):
        import run as R
        pts = [["2025-12-12", 1861], ["2026-04-17", -100], ["2026-04-24", -688], ["2026-11-27", 900], ["2026-12-04", 1000], ["2026-12-11", 1216]]
        s = {"points": pts, "freq": "P1W", "title": "US net imports of crude oil, weekly (EIA)", "unit": "kbbl/d", "id": "x", "source": "ERW"}
        said = "US crude net imports dipped below zero in April 2026, then rose"
        self.assertEqual(R.title_direction(said, s), said)
        self.assertEqual(R.title_direction("US net imports of crude oil rose", s), "US net imports of crude oil fell from a year before")

    def test_a_reference_is_no_programs_name(self):
        import run as R
        self.assertEqual(R.page_title("", "https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET"), "EIA data page")
        self.assertEqual(R.page_title("~* TEX>~ PUBL~ 4 Filing Receipt", "https://interchange.puc.texas.gov/Documents/58317_18_1666954.PDF"), "interchange.puc.texas.gov: 58317_18_1666954.PDF")
        self.assertEqual(R.page_title("", "https://www.prnewswire.com/news-releases/enbridge-declares-3-dividend-increase-302954676.html"), "prnewswire.com: Enbridge declares 3 dividend increase")
        self.assertEqual(R.page_title("MPLX: MPLX", "https://www.sec.gov/Archives/x.htm"), "MPLX, filing with the SEC")
        self.assertEqual(R.page_title("Queued Up: 2026 Edition", "https://x.gov/a"), "Queued Up: 2026 Edition")

    def test_a_checked_round_of_the_year_has_its_capital_row(self):
        cell = lambda name, day, amount, status="Private": {"name": name, "status": status, "round_date": day, "ids": {"round": ["S7"]}, "cell": {"kind": "Series A", "amount": amount, "investors": "X Ventures (lead)"}}      # noqa: E731
        got = [cell("Alpha", "2026-03", "USD 28 million"), cell("Beta", "2026-05-14", "not disclosed"), cell("Gamma", "2025-01", "USD 5 million"), cell("Delta", "2026-07", "USD 9 million", "Public"), cell("Epsilon", "2026-06", "USD 4 million")]
        held = [{"date": "2026-06-02", "company": "Epsilon", "kind": "Series A", "amount": "4 million USD", "investors": "Y", "sources": ["S1"]}]
        out = SR.capital(held, got, lambda n: {n.lower()}, "2025-12-21", {"missing": "not_disclosed"}, lambda *_: None)
        self.assertEqual([(x["company"], x["amount"]) for x in out], [("Epsilon", "4 million USD"), ("Beta", {"missing": "not_disclosed"}), ("Alpha", "28 million USD")])

    def test_a_high_of_the_whole_series_is_said_against_all_of_it(self):
        import run
        s = {"points": [["2022-05-13", 3000.0], ["2026-04-17", 6438.0], ["2026-12-11", 3900.0]], "record": {"from": "1991-02-08", "high": ["2026-04-17", 6438.0], "low": ["1995-01-06", 0.0]}}
        said = "It was 6,438, the highest of any week from May 2022 to December 2026, and 3,000 was the lowest of any week from May 2022 to December 2026."
        self.assertEqual(run.whole_record(said, s, lambda *_: None, ""), "It was 6,438, the highest of any week since 1991, and 3,000 was the lowest of any week from May 2022 to December 2026.")

    def test_a_state_that_says_it_happened_is_told(self):
        text = "Energy Fuels said it plans to begin a processing campaign at the White Mesa Mill in Utah in December 2026."
        self.assertFalse(SY.told(text, "Energy Fuels said the campaign had begun in December 2026 and was the mill's current one."))
        offer = "LS Power made an offer of USD 2.00 a share, only if a special committee of independent directors recommends it."
        self.assertFalse(SY.told(offer, "EVgo's board had set up a special committee of independent directors to review the offer of USD 2.00 a share, and no decision had been made."))
        self.assertTrue(SY.told("The campaign had begun in December 2026.", "The campaign had begun in December 2026."))

    def test_an_owner_that_is_the_venture_itself_and_an_arranger(self):
        row = {"owner": "a joint venture of eight automakers: BMW and others", "owner_as": "owner"}
        self.assertEqual(SR.owner_words(row), "A joint venture of eight automakers: BMW and others.")
        self.assertIn(", arranged by Founders", SR.round_words({"kind": "facility", "amount": "USD 130 million", "date": "2026-03-12", "investors": "arranged by Founders First Advisory"}))
        import run
        self.assertEqual(run.amount_words("2.00 a share", "USD"), "USD 2.00 a share")

    def test_awards_of_one_size_are_named_together_and_a_reduced_one_leads_nothing(self):
        import run as R
        row = lambda c, k, a, d="2026-01-05": {"company": c, "kind": k, "amount": a, "date": d, "investors": "US Department of Energy", "sources": ["S1"]}      # noqa: E731
        got = R.lead_of_rows([row("A", "federal task order", "900 million USD"), row("B", "federal task order", "900 million USD"), row("C", "loan guarantee, amended and reduced", "950 million USD")], lambda *_: None)
        self.assertEqual(got["text"], "The largest public awards or loans below are of USD 900 million each, in January 2026: A and B.")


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


class TheYearsBefore(unittest.TestCase):
    """The verdicts of try 3 on uranium, EV charging and pellets."""

    def test_a_large_weight_and_sum_are_written_short(self):
        import run as RUN
        t = ("UK customs counted 6,822,397,943 kilograms of wood pellets from the United States in January to October 2026, close to 7 million tonnes, "
             "worth GBP 1,170,860,389. The mill makes 180,000 tonnes.")
        out = RUN.short_figures({"timing": {"evidence": [{"text": t, "sources": ["S1"]}]}, "chart": {"unit": "1,170,860,389 kilograms"}})
        self.assertEqual(out["timing"]["evidence"][0]["text"], "UK customs counted 6.82 million tonnes of wood pellets from the United States in January to October 2026, "
                                                               "worth GBP 1.17 billion. The mill makes 180,000 tonnes.")
        self.assertEqual(out["chart"]["unit"], "1,170,860,389 kilograms")

    def test_a_checked_law_from_before_the_year_is_offered_apart(self):
        class R:
            def __init__(self):
                self.sources = {}

            def source(self, url, title, age, passage):
                self.sources.setdefault(url, {"id": f"S{len(self.sources) + 1}", "url": url, "title": title, "cited": [], "retrieved": ""})["cited"].append(passage)
                return self.sources[url]["id"]
        src = [{"url": "https://www.congress.gov/x", "title": "Act", "passages": ["Became law."], "checked": "2026-12-21"}]
        law = {"date": "2024-05-13", "what": "The Act became law: it bans imports.", "kind": "law, tax guidance or tariff", "rank": 1, "parties": "US Congress", "sources": src,
               "state": {"what": "In force.", "as_of": "2026-12-01", "url": "https://www.congress.gov/x", "passage": "Became law.", "checked": "2026-12-21"}}
        minor = dict(law, date="2024-06-01", rank=2)
        year = dict(law, date="2026-06-01")
        store, day = {"events": [law, minor, year]}, dt.date(2026, 12, 22)
        self.assertEqual([e["date"] for e in ev.register(R(), store, day)], ["2026-06-01"])
        self.assertEqual([e["date"] for e in ev.register(R(), store, day, older=True)], ["2024-05-13"])


class WhatTheWritersOfTryThreeListed(unittest.TestCase):
    def test_a_backers_tail_is_not_said_twice(self):
        self.assertEqual(SY.plain("TSG Consumer Partners, a private equity firm, is its named backer"), "TSG Consumer Partners, a private equity firm")
        self.assertEqual(SY.plain("Titanium Ventures, Google and 2150 Sustainability Fund are the backers it names"), "Titanium Ventures, Google and 2150 Sustainability Fund")
        self.assertEqual(SY.plain("MSD Partners and Davidson Kempner are the backers it names in its latest round, beside its earlier shareholders"),
                         "MSD Partners and Davidson Kempner, beside its earlier shareholders")

    def test_a_paper_is_no_body(self):
        e = {"kind": ev.KINDS[0], "actor": "", "parties": "Maryland General Assembly; Maryland Public Service Commission"}
        self.assertEqual(SY.agency(e, "Maryland passed the Utility RELIEF Act.", "Fiscal and Policy Note, House Bill 1532, Enrolled - Revised"), "Maryland General Assembly")

    def test_a_joint_venture_is_no_venture_round(self):
        import build as tb
        self.assertIsNone(tb.VENTURE.search("joint venture equity for more than 40,000 home systems"))
        self.assertIsNotNone(tb.VENTURE.search("venture round"))

    def test_a_state_with_figures_of_its_own_is_news(self):
        self.assertFalse(SY.told("US plants made 1,151 million gallons of biodiesel in 2025, down from 1,671 million in 2024.",
                                 "US plants made 971 million gallons of biodiesel in the first eight months of 2026, against 775 million a year before."))

    def test_the_owner_opens_small(self):
        row = {"owner": "The Government of Singapore's fund GIC", "owner_as": "owner"}
        self.assertEqual(SR.owner_words(row), "Owned by the Government of Singapore's fund GIC.")
        self.assertEqual(SR.owner_words(dict(row, owner="Wellington Management, Fifth Wall and Amazon's Alexa Fund are backers it names", owner_as="investors")), "Backed by Wellington Management, Fifth Wall and Amazon's Alexa Fund.")
        self.assertEqual(SR.owner_words(dict(row, owner="ARC Energy Fund 9 and ARC Energy Fund 10, with their co-investors, hold the majority; the founder holds a minority")),
                         "ARC Energy Fund 9 and ARC Energy Fund 10, with their co-investors, hold the majority; the founder holds a minority.")
        self.assertEqual(SR.owner_words(dict(row, owner="Founded by Brian Fitzsimons; its shareholders are not published")), "Founded by Brian Fitzsimons; its shareholders are not published.")
        self.assertEqual(SR.owner_words(dict(row, owner="Its members, which hold interests they did not buy; PJM has no parent company")), "Owned by its members, which hold interests they did not buy; PJM has no parent company.")
        self.assertEqual(SR.owner_words(dict(row, owner="A Global Infrastructure Partners vehicle")), "Owned by a Global Infrastructure Partners vehicle.")

    def test_a_holder_points_to_the_rows_that_name_it(self):
        base = {"role": "x", "status": "Private", "owner_as": "", "round": "", "ids": {}}
        got = [dict(base, name="Port Arthur LNG, LLC", owner="Sempra Infrastructure Partners, KKR (42%) and ConocoPhillips"), dict(base, name="KKR", owner="")]
        out = SR.named_as_owner([{"name": "KKR", "value": "Buys a stake in Sempra Infrastructure."}, {"name": "Port Arthur LNG, LLC", "value": "Builds a plant."}], got, None, lambda *_: None)
        self.assertEqual(out[0]["value"], "Buys a stake in Sempra Infrastructure. Also a part owner of Port Arthur LNG, LLC.")
        import run as R
        self.assertEqual(R.cited_ids({"policy": {"fact": "x", "fact_sources": ["S23"], "actions": []}, "sources": [{"id": "S9"}]}), {"S23"})
        self.assertEqual(out[1]["value"], "Builds a plant.")

    def test_a_series_cut_to_its_latest_values_says_so(self):
        import run as R
        s = {"freq": "P1W", "points": [("2025-06-02", 3.451), ("2025-12-15", 3.607), ("2026-09-21", 6.529), ("2026-12-14", 5.015)]}
        e = {"id": "x", "source": "ERW", "span": "1994-03-21 to 2026-12-14"}
        with mock.patch.object(R.sr, "pull", lambda *a, **k: s):
            self.assertIn("of the 4 values read, from 2025-06-02; highest 6.529 in 2026-09-21; lowest 3.451 in 2025-06-02", R.values_of(e, lambda *_: None))
            self.assertNotIn("values read", R.values_of(dict(e, span="2025-06-02 to 2026-12-14"), lambda *_: None))

    def test_a_price_told_in_parts_has_its_whole(self):
        import run as R
        cell = "4.56 billion in cash at closing, 4.14 billion and 1.20 billion in notes USD"
        self.assertEqual(R.whole_price(cell), 9900.0)
        self.assertIsNone(R.whole_price("4.8 billion USD, of which 1.2 billion in cash"))
        self.assertIsNone(R.whole_price("up to 375 million USD"))
        self.assertEqual(R.in_parts({"company": "X", "amount": cell}, lambda *_: None)["amount"], "USD 9.90 billion: 4.56 billion in cash at closing, 4.14 billion and 1.20 billion in notes")
        rows_ = [{"company": "Caturus", "kind": "project financing", "amount": "9.75 billion USD", "date": "2026-05-15", "investors": "banks", "sources": ["S1"]},
                {"company": "Sempra Infrastructure Partners, LP", "kind": "Acquisition of a 45% equity interest from Sempra", "amount": cell, "date": "2026-11-12", "investors": "KKR", "sources": ["S2"]}]
        self.assertIn("the acquisition of a 45% equity interest in Sempra Infrastructure Partners, LP by KKR, USD 9.90 billion in all in November 2026", R.lead_of_rows(rows_, lambda *_: None)["text"])

    def test_the_lead_names_the_largest_of_each_kind(self):
        import run as R
        def x(company, kind, amount, investors, date="2026-06"):
            return {"company": company, "kind": kind, "amount": amount, "investors": investors, "date": date, "sources": ["S1"]}
        text = R.lead_of_rows([x("LanzaJet", "first close of an equity round, counted together with a UK government grant", "47 million USD", "IAG, Shell, UK Department for Transport"),
                               x("LanzaJet", "Series A preferred stock, a later closing", "about 1.0 million USD", "LanzaTech"),
                               x("Montana Renewables", "federal loan, its maximum cut by amendment", "up to 815.8 million USD", "US Department of Energy")], lambda *_: None)["text"]
        self.assertIn("The largest equity round below is LanzaJet's: first close of an equity round, USD 47 million", text)
        self.assertIn("public commitment below, which was cut in the year, is Montana Renewables': federal loan, up to USD 815.8 million", text)
        text = R.lead_of_rows([x("Rio Grande LNG, LLC", "6.72% senior secured notes due December 2047, private placement", "575.0 million USD", "buyers of the notes, none named"),
                               x("Alaska LNG", "announced national investment, terms not settled", "more than 50 billion USD", "South Korea"),
                               x("Commonwealth LNG", "project financing for construction", "9.75 billion USD", "a bank group")], lambda *_: None)["text"]
        self.assertNotIn("private round", text)
        text2 = R.lead_of_rows([x("Glenfarne Alaska Partners LLC", "development capital equity investment, for Alaska LNG", "50 million USD", "Danaos Corporation"),
                                x("Delfin FLNG 1 JVCO LLC", "equity commitments at the final investment decision", "1.41 billion USD", "Global Infrastructure Partners")], lambda *_: None)["text"]
        self.assertIn("The largest equity round below is Delfin FLNG 1 JVCO LLC's: equity commitments", text2)
        self.assertIn("Commonwealth LNG's: project financing for construction, USD 9.75 billion", text)


class WhatTheWritersOfTryFourListed(unittest.TestCase):
    """Chain 975: the faults the writers of uranium 4, EV 4, RNG 3 and crude 2 found in the tool, each with its report."""

    def test_a_company_left_aside_is_out_and_an_event_takes_its_rank(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "aside.json"), "w", encoding="utf-8") as f:
                json.dump({"k": {"companies": [{"name": "A", "why": "w"}], "ranks": [{"date": "2026-04", "event": "CAISO", "rank": 2, "why": "w"}]}}, f)
            lst = {"key": "k", "companies": [{"name": "A"}, {"name": "B"}]}
            ev = {"events": [{"date": "2026-04", "what": "CAISO curtailed", "rank": 1}, {"date": "2026-05", "what": "CAISO curtailed", "rank": 1}]}
            SR.set_aside(lst, ev, lambda *_: None, d)
            self.assertEqual([c["name"] for c in lst["companies"]], ["B"])
            self.assertEqual([e["rank"] for e in ev["events"]], [2, 1])
            self.assertEqual(SR.aside("other", d), {"companies": [], "ranks": [], "neighbors": {}})

    def test_every_entry_left_aside_names_a_company_or_an_event_of_the_store_and_says_why(self):
        base = SR.STORE
        with open(os.path.join(base, "aside.json"), encoding="utf-8") as f:
            got = json.load(f)
        for key, x in got.items():
            if key == "note":
                continue
            with open(os.path.join(base, "companies", key + ".json"), encoding="utf-8") as f:
                names = {c["name"] for c in json.load(f)["companies"]}
            with open(os.path.join(base, "events", key + ".json"), encoding="utf-8") as f:
                events = json.load(f)["events"]
            for c in x["companies"]:
                self.assertIn(c["name"], names)
                self.assertTrue(c["why"])
            for r in x["ranks"]:
                self.assertEqual(sum(e["date"] == r["date"] and e["what"].startswith(r["event"]) for e in events), 1, r)
                self.assertTrue(r["why"])

    def test_the_loader_keeps_every_event_a_second_reader_marked_right_on_its_own_page(self):
        base = os.path.join(SR.STORE, "events")
        for name in sorted(os.listdir(base)):
            with open(os.path.join(base, name), encoding="utf-8") as f:
                held = [e for e in json.load(f)["events"] if e.get("checked") and any(s.get("checked") for s in e["sources"])]
            read = {(e["date"], e["what"]): [s["url"] for s in e["sources"]] for e in ev.load_store(os.path.join(base, name))["events"]}
            for e in held:
                self.assertEqual(read.get((e["date"], ev.tidy_cut(e["what"]))), [s["url"] for s in e["sources"]], (name, e["date"], e["what"][:80]))

    def test_the_whole_of_a_country_s_pellets_and_of_russia_s_enrichment(self):
        import run as R
        base = "erw:census_wood_pellet_exports_monthly|census_wood_pellets:"
        held = {base + "all|export_quantity": {}, "erw:eia_uranium_supply_annual|eia_uranium_supply:us|enrichment_total": {}}
        self.assertEqual(R.whole_of(base + "4120|export_quantity", held), base + "all|export_quantity")
        self.assertIsNone(R.whole_of(base + "all|export_quantity", held))
        self.assertTrue(R.whole_of("erw:eia_uranium_supply_annual|eia_uranium_supply:us|enrichment_from_russia", held).endswith("enrichment_total"))

    def test_a_passage_in_pieces_is_not_quoted_beside_a_series(self):
        import run as R
        s = {"title": "median months from agreement to operation", "unit": "months", "freq": "P1Y", "points": [("2024-01-01", 33.6), ("2025-01-01", 30.8)]}
        sent = "The median duration for projects 20 MW or larger hovers around 28 months in 2025."
        page = lambda text, **more: SimpleNamespace(sources={"u": dict(id="S1", url="https://www.eia.gov/x", title="t", cited=[text], **more)})      # noqa: E731
        self.assertEqual(R.other_figure(page(sent.replace("20 MW or", "20 MW or ..."))  , s, ["S1"], lambda *_: None, "t"), "")
        self.assertEqual(R.other_figure(page(sent, checked=True), s, ["S1"], lambda *_: None, "t"), "")

    def test_a_deal_of_the_capital_table_is_not_told_again_in_the_year_s_list(self):
        import run as R
        line = lambda day, text: {"date": day, "text": {"text": text, "sources": ["S1"]}}      # noqa: E731
        rows = [{"date": "2026-10-08", "company": "Voltus", "amount": "225 million USD", "investors": "Generation (lead)", "sources": ["S1"]},
                {"date": "2026-08-12", "company": "Hydrostor", "amount": {"missing": "not_disclosed"}, "investors": "x", "sources": ["S1"]}]
        kept = R.told_in_capital([line("2026-10-08", "Voltus, which pays homes to cut their use, raised a USD 225 million Series D."),
                                  line("2026-10-20", "Voltus opened an office in 225 cities."),
                                  line("2026-08-12", "Hydrostor raised an amount it did not give.")], rows, lambda *_: None)
        self.assertEqual([x["date"] for x in kept], ["2026-10-20", "2026-08-12"])

    def test_a_month_that_moved_otherwise_than_its_year_gives_the_year_so_far(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        pts = [(f"2025-{k:02d}-01", 100.0) for k in range(2, 13)] + [(f"2026-{k:02d}-01", 105.0) for k in range(2, 9)] + [("2024-%02d-01" % k, 90.0) for k in range(1, 13)]
        s = {"freq": "P1M", "unit": "MW", "points": sorted(pts) + [("2026-09-01", 53.0)]}
        self.assertEqual(R.same_months("It fell 47%.", s, no, "t"), "It fell 47%. Over February to September, 2026 stands 2% below the same months of 2025.")
        self.assertEqual(R.same_months("Down 2% on the same months of 2025.", s, no, "t"), "Down 2% on the same months of 2025.")
        stock = {"freq": "P1M", "unit": "count", "points": [(f"{y}-{k:02d}-01", float(y * 12 + k)) for y in (2024, 2025) for k in range(1, 13)]}
        self.assertEqual(R.same_months("It grew.", stock, no, "t"), "It grew.")

    def test_a_low_month_a_year_before_is_named(self):
        import run as R
        s = {"freq": "P1M", "unit": "MWh", "points": [("2024-11-01", 142.0), ("2025-11-01", 22.7), ("2026-11-01", 192.6)]}
        self.assertEqual(R.low_base("747% more.", s, lambda *_: None, "t"), "747% more. November 2025 was itself a low month: against November 2024, November 2026 was 36% higher.")

    def test_what_the_writers_of_diesel_and_lng_listed(self):
        import run as R
        import money as MN
        s = {"freq": "P1M", "unit": "count", "points": [(f"{y}-{k:02d}-01", 100e6 + y * 1000 + k) for y in (2025, 2026) for k in range(1, 12)]}
        self.assertTrue(R.states_latest("725 million credits", {"points": [("2026-11-01", 724773492.0)]}))
        self.assertFalse(R.states_latest("913 million credits", {"points": [("2026-11-01", 724773492.0)]}))
        self.assertIn("2026-11: 102 million", R.in_millions(s))
        self.assertIn("January to November 2026: 1,122 million", R.in_millions(s))
        self.assertEqual(R.in_millions({"unit": "MW", "points": [("2026-01-01", 5e8)]}), "")
        line = [{"date": "2026-02-19", "text": {"text": "LanzaJet raised USD 47 million. The round values it at USD 650 million.", "sources": ["S1"]}}]
        rows = [{"date": "2026-02-19", "company": "LanzaJet", "amount": "47 million USD", "investors": "Shell", "sources": ["S1"]}]
        self.assertEqual(R.told_in_capital(line, rows, lambda *_: None), line)
        text = ["It issued USD 2.25 billion of notes to redeem its 8.125% notes due 2028; its shipping subsidiary took a USD 1.5 billion term loan."]
        self.assertEqual(MN.class_of({"kind": "term loan due 2032", "amount": "1.5 billion USD"}, text), "debt")
        self.assertEqual(MN.class_of({"kind": "senior notes", "amount": "2.25 billion USD"}, text), "refinancing")

    def test_an_owner_cell_that_opens_with_its_own_verb_stands_alone(self):
        import store_run as ST
        for own in ("Controlled by Michael Dorrell, its co-founder", "Run by a board of managers", "Majority-owned by Shell"):
            self.assertEqual(ST.owner_words({"owner": own, "owner_as": "owner"}), own + ".")

    def test_the_year_is_told_from_its_start_and_holds_what_the_store_names(self):
        import events as EV
        import store_run as ST
        import json
        import tempfile
        days = ["2026-02-28", "2026-03-18", "2026-05-02"] + [f"2026-1{m}-{k:02d}" for m in (0, 1, 2) for k in range(1, 9)]
        lines = [{"date": d, "text": {"text": f"event of {d}", "sources": [f"S{i}"]}} for i, d in enumerate(days)]
        offered = [{"date": d, "rank": 1, "ids": [f"S{i}"]} for i, d in enumerate(days)]
        newest = EV.keep_first_rank(lines, offered, 6)
        self.assertEqual(min(x["date"] for x in newest)[:7], "2026-12")
        spread = [x["date"] for x in EV.keep_first_rank(lines, offered, 6, must={"event of 2026-03-18"})]
        self.assertTrue({"2026-02-28", "2026-03-18", "2026-05-02"} <= set(spread))
        self.assertEqual(spread, sorted(spread, reverse=True))
        with tempfile.TemporaryDirectory() as d:
            with open(d + "/must.json", "w", encoding="utf-8") as f:
                json.dump({"lng": [{"date": "2026-02-28", "event": "The Strait"}]}, f)
            got = ST.musts("lng", [{"date": "2026-02-28", "what": "The Strait of Hormuz closed."}, {"date": "2026-02-28", "what": "Another."}], d)
            self.assertEqual([e["what"] for e in got], ["The Strait of Hormuz closed."])
            self.assertEqual(ST.musts("ev", [], d), [])

    def test_a_price_that_rose_in_a_month_of_a_falling_year_and_a_sum_that_counts_a_grant(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        pts = [(f"{y}-{k:02d}-01", v) for y, v in ((2024, 7.0), (2025, 7.0), (2026, 6.8)) for k in range(1, 9)] + [("2025-09-01", 6.33), ("2026-09-01", 6.95)]
        got = R.same_months("LNG left at USD 6.95 in September 2026.", {"freq": "P1M", "unit": "USD/Mcf", "points": sorted(pts)}, no, "t")
        self.assertIn("Over January to September, the average of 2026 stands 2% below that of the same months of 2025.", got)
        row = {"date": "2026-02-19", "company": "LanzaJet", "kind": "equity round, first close, counted together with an earlier UK government grant",
               "amount": "47 million USD", "investors": "Shell", "sources": ["S1"]}
        text = R.lead_of_rows([row], no)
        self.assertIn("a sum that also counts an earlier UK government grant", str(text))

    def test_a_company_beside_the_niche_does_not_lead_its_capital(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        row = lambda c, amt: {"date": "2026-05-01", "company": c, "kind": "Series C", "amount": amt, "investors": "x", "sources": ["S1"]}      # noqa: E731
        got = R.lead_of_rows([row("Antares", "470 million USD"), row("DISA Uranium", "105 million USD")], no, {"names": ["Antares"], "as": "which build reactors"})["text"]
        self.assertIn("DISA Uranium's: Series C, USD 105 million", got)
        self.assertTrue(got.startswith("Leaving aside the companies that build reactors (Antares), the largest "), got)
        self.assertIn("Antares", R.lead_of_rows([row("Antares", "470 million USD")], no)["text"])

    def test_what_the_writers_of_uranium_five_and_pellets_four_listed(self):
        import run as R
        say = lambda *_: None      # noqa: E731
        self.assertEqual(SR.round_words({"kind": "Series D", "amount": "more than USD 300 million, as announced on 17 December 2025", "date": "2025-12-17", "investors": "led by Alpha"}),
                         "Series D, more than USD 300 million, as announced on 17 December 2025, led by Alpha")
        self.assertEqual(SR.round_words({"kind": "placement", "amount": "USD 105 million closed and USD 45 million was added in December", "date": "2026-12-14", "investors": ""}),
                         "placement, USD 105 million closed and USD 45 million was added in December 2026")
        ps = [{"name": "Uranium Digital", "round": SR.NO_ROUND_FOUND, "sources": ["S1"]}, {"name": "Beta", "round": SR.NO_ROUND_FOUND, "sources": []}]
        SR.rounds_of_table(ps, [{"company": "Uranium Digital", "kind": "venture investment", "date": "2026-11-05", "amount": {"missing": "not_disclosed"}, "investors": "Blockchain Capital", "sources": ["S27"]},
                                {"company": "Beta", "kind": "loan", "date": "2026-11-05", "amount": "5 million USD", "investors": "a bank", "sources": ["S2"]}], R.tb.corp_keys, say)
        self.assertRegex(ps[0]["round"], r"^venture investment, amount not disclosed, .*November 2026, from Blockchain Capital$")
        self.assertEqual((ps[0]["sources"], ps[1]["round"]), (["S1", "S27"], SR.NO_ROUND_FOUND))
        self.assertEqual(SR.owner_words({"owner": "Vision Ridge Partners, an investment firm that backs it", "owner_as": "investors"}), "Backed by Vision Ridge Partners.")
        us = {"title": "wood pellets exported from the US in the month, customs record"}
        self.assertEqual(R.place_of_code("US pellet exports rose on the year", us, None, "trend 1 title"), "US pellet exports rose on the year")
        R._ROWS_GONE[:], R._SCOPE_GONE[:] = ["Fram Renewable Fuels, LLC"], []
        try:
            text = "Albioma bought 80 percent of Archer Forest Products from Fram Renewable Fuels in July 2026. No funding round was found for Enviva and Fram Renewable Fuels. Fram Renewable Fuels raised USD 5 million."
            got = R.gone_named({"text": text, "sources": ["S1"]}, say, rounds=[{"company": "Archer Forest Products", "investors": "Albioma"}])
        finally:
            R._ROWS_GONE[:] = []
        self.assertEqual(got["text"], text.rsplit(" Fram Renewable Fuels raised", 1)[0])
        rows = [{"date": "2026-12-18", "company": "Yellow Cake plc", "kind": "possible acquisition, no firm offer made", "amount": "about 1,461 million GBP", "investors": "Sprott", "sources": ["S2"]},
                {"date": "2026-10-19", "company": "Westerman", "kind": "acquisition", "amount": "116 million USD", "investors": "Centrus", "sources": ["S3"]},
                {"date": "2026-07-27", "company": "Antares", "kind": "Series C", "amount": "470 million USD", "investors": "Paradigm", "sources": ["S4"]}]
        lead = R.lead_of_rows(rows, say, {"names": ["Antares"], "as": "which build or run reactors"})["text"]
        self.assertIn("below with its amount stated in dollars is the acquisition of Westerman", lead)
        self.assertTrue(lead.startswith("Leaving aside the companies that build or run reactors (Antares), the largest "), lead)

    def test_a_price_per_short_ton_is_given_per_metric_ton_and_a_month_beside_its_own_five_years_before(self):
        import series as sr
        pts = [(f"{y}-{m:02d}-01", 100.0 + y - 2016 + m) for y in range(2016, 2027) for m in range(1, 13) if (y, m) <= (2026, 9)]
        s = {"title": "price of exports", "unit": "USD/short_ton", "source": "ERW", "freq": "monthly", "points": pts}
        self.assertAlmostEqual(sr.metric_ton(s), 119 / 0.90718474)
        self.assertIsNone(sr.metric_ton(dict(s, unit="short_ton")))
        said = sr.describe(s, for_writer=True)
        self.assertRegex(said, r"the latest in metric tons: 131\.1[78] \(131\) USD/metric ton")
        self.assertIn("change over five years, the same month, 2021-09-01 to 2026-09-01", said)
        self.assertIn("change over ten years, the same month, 2016-09-01 to 2026-09-01", said)

    def test_a_law_keeps_what_became_of_it_when_the_order_is_its_own_event(self):
        order = "By Order 5 the President put aside the Act's duties and its sanctions on uranium."
        law = event("2026-09-18", "The Alpha Act became law: it orders duties of up to 500% on goods from Russia.", 7, **{"is": "followed", "date": "2026-10-16", "what": order, "ids": ["S2"]})
        law["law"] = True
        got = SY.lines([law, event("2026-10-16", order, 7, pages=("S2",))], {"S1", "S2"}, SINCE)
        self.assertIn(order.rstrip("."), next(x for x in got if x["date"] == "2026-09-18")["what"])

    def test_a_fact_told_from_its_series_cites_no_page_beside_it(self):
        import run as R
        r = SimpleNamespace(sources={"a": {"id": "S1", "cited": ["The plant makes 1,100,000 tons."]}, "b": {"id": "S2", "cited": ["Its cost was USD 555 a ton."]}},
                            erw=[{"id": "E1", "result": "output: 2026-09-01: 827128; 2025-09-01: 740500; change: 12% (11.7%)"}])
        row = lambda text: [{"n": 1, "fact": {"text": text, "sources": ["S1", "S2", "E1"]}, "sources": ["S1", "S2", "E1"]}]      # noqa: E731
        said = lambda text: R.pages_of_the_fact(row(text), {1: "E1"}, r, lambda *_: None)[0]["sources"]      # noqa: E731
        self.assertEqual(said("Output was 827,128 tons in September 2026, 11.7% more than a year before."), ["E1"])
        self.assertEqual(said("Output was 827,128 tons in September 2026, at a cost of USD 555 a ton."), ["S2", "E1"])
        self.assertEqual(said("Output was 827,128 tons in September 2026. New mills opened."), ["S1", "S2", "E1"])
        self.assertEqual(said("Output was 827,128 tons in September 2026. The 30 percent credit ended on 31 December 2025."), ["S1", "S2", "E1"])

    def test_one_week_against_one_is_told_beside_its_quarter(self):
        import run as R
        first = dt.date(2025, 6, 2)
        pts = [((first + dt.timedelta(days=7 * n)).isoformat(), 2.0 if n < 25 else 2.6 if n < 27 else 2.5) for n in range(78)]
        s = {"id": "x", "freq": "weekly", "points": pts}
        title, fact = R.year_so_far("The price is below a year before", "It was 2.5.", s, lambda *_: None, "t")
        self.assertEqual(title, "The price rose over the last thirteen weeks from a year before")      # one way, the longer run (crude try 4)
        self.assertRegex(fact, r"The average of the thirteen weeks to \d{1,2} [A-Z][a-z]+ \d{4} was 2\.50, ")
        self.assertEqual(R.credits_made("The United States generated 5 RINs.", {"id": "erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated"}), "Makers and importers generated 5 RINs.")
        self.assertEqual(R.credits_made("The United States generated 5 MWh.", {"id": "erw:x"}), "The United States generated 5 MWh.")

    def test_what_the_writer_of_home_solar_three_listed(self):
        import run as R
        say = lambda *_: None      # noqa: E731
        s = {"unit": "MW", "title": "capacity added", "points": [("2025-09-01", 305.5), ("2026-09-01", 161.5)]}
        text = "It was 162 MW in September 2026, 47 percent (144 MW) less than in September 2025."
        self.assertEqual(R.series_checked(text, s, say, "t"), text)
        rows = [{"date": "2026-04-28", "company": "Sunrun", "kind": "notes backed by the leases of 38,706 home systems", "amount": "584 million USD", "investors": "buyers of the notes, none named", "sources": ["S1"]},
                {"date": "2026-01-06", "company": "Joint venture of Sunrun and HASI", "kind": "structured equity investment", "amount": "up to 500 million USD", "investors": "HASI", "sources": ["S2"]}]
        lead = R.lead_of_rows(rows, say)["text"]
        self.assertIn("38,706 home systems", lead)
        self.assertIn("is that of the joint venture of Sunrun and HASI: ", R.lead_of_rows(rows[1:], say)["text"])
        texts = {"S1": ["a facility of up to $50 million ... with Breakwall as agent; ARC lent $20 million in September"], "S2": ["Funds managed by ARC lent $20 million"]}
        two = [{"date": "2026-12-21", "company": "Silfab Solar", "amount": "up to 50 million USD", "investors": "lenders, not named; Breakwall Credit is their agent", "sources": ["S1"]},
               {"date": "2026-09", "company": "Silfab Solar", "amount": "20 million USD", "investors": "Funds managed by ARC", "sources": ["S2"]}]
        self.assertEqual(len(R.part_of_larger(two, lambda ids: [t for i in ids for t in texts[i]], say)), 2)
        self.assertIsNone(R.PROJECTION.search("Nasdaq said the market value of its shares was below USD 35.0 million"))
        self.assertIsNotNone(R.PROJECTION.search("the market value is USD 35 billion"))
        run_ = SimpleNamespace(texts_of=lambda ids: ["Breakwall Credit Management is their agent. ARC and certain co-investors committed. Sold to two Fortune 1000 companies. Lenders in December 2026"])
        inv = lambda who: R.tb.capital_checked(run_, {"company": "x", "date": "2026-12", "investors": who, "sources": []}, say)[1]      # noqa: E731
        self.assertEqual(inv("Lenders not named; Breakwall Credit Management is their agent"), "Lenders, not named; Breakwall Credit Management is their agent")
        self.assertEqual(inv("ARC and certain co-investors"), "ARC, with co-investors")
        self.assertEqual(inv("Two Fortune 1000 companies, not named"), "Two Fortune 1000 companies, not named")
        self.assertEqual(inv("Not named"), "not disclosed")

    def test_what_reader_b_of_home_solar_three_named(self):
        import run as R
        say = lambda *_: None      # noqa: E731
        ps = [{"name": "Base Power", "round": SR.NO_ROUND_FOUND, "sources": ["S107"]}, {"name": "Beta", "round": SR.NO_ROUND_FOUND, "sources": ["S1"]}]
        SR.rounds_of_table(ps, [], R.tb.corp_keys, say, lambda ids: ["proud to deepen our partnership for their Series C."] if ids == ["S107"] else ["a company"])
        self.assertEqual([p["round"] for p in ps], ["Series C, named on a page cited here that gives no date", SR.NO_ROUND_FOUND])
        s = {"id": "x", "freq": "monthly", "unit": "MW", "points": [("2025-09-01", 305.5), ("2026-09-01", 161.5)]}
        title, _ = R.year_so_far("Far less was added than a year before", "It was 162. Over February to September, 2026 stands 3% below the same months of 2025.", s, say, "t")
        self.assertEqual(title, "Far less was added than a year before, though February to September was only 3% lower")
        rows = [{"date": "2026-01-06", "company": "Joint venture of Sunrun and HASI", "kind": "structured equity investment", "amount": "up to 500 million USD", "investors": "HASI", "sources": ["S2"]},
                {"date": "2026-02-04", "company": "Lunar Energy", "kind": "Series D", "amount": "102 million USD", "investors": "B Capital", "sources": ["S60"]}]
        self.assertRegex(R.lead_of_rows(rows, say)["text"], r"^The largest equity round below is Lunar Energy's: Series D")

    def test_what_the_six_writers_of_try_five_listed(self):
        import run as R
        import empty_lines as EL
        say = lambda *_: None      # noqa: E731
        row = lambda c, k, a, w="not disclosed", d="2026-07-01": {"date": d, "company": c, "kind": k, "amount": a, "investors": w, "sources": ["S1"]}      # noqa: E731
        lead = lambda *rows: R.lead_of_rows(list(rows), say)["text"]      # noqa: E731
        # LNG: a private raise is no public award, and the largest deal leads whatever its price includes
        got = lead(row("MidOcean Energy", "equity raise of 2026", "more than 4 billion USD", "The Government fund of X, Idemitsu"), row("Chart Industries", "acquisition of the whole company, debt repayment included", "14.8 billion USD", "Baker Hughes Company"),
                   row("Sempra", "sale of a 45% stake", "about 9.99 billion USD", "KKR"))
        self.assertIn("The largest equity round below is MidOcean Energy's", got)
        self.assertNotIn("public", got)
        self.assertIn("acquisition of Chart Industries by Baker Hughes Company, USD 14.8 billion", got)
        # renewable diesel: the second part of a loan is not the size of the commitment
        self.assertIn("The largest public award or loan below is Montana Renewables': the second part of a loan, USD 34.0 million", lead(row("Montana Renewables", "loan, second part, cut from USD 658.0 million and paid out", "34.0 million USD", "U.S. Department of Energy"), row("LanzaJet", "senior secured notes", "10.0 million USD", "FSI")))
        # the leads as leads, an arranger as one, a minimum as one, a whole not yet closed as one
        self.assertIn("in July 2026, led by Centaurus Capital and New System Ventures.", lead(row("LineVision", "Series D", "up to 37.5 million USD", "Centaurus Capital (lead); New System Ventures (lead); National Grid Partners")))
        self.assertIn("at least USD 130 million in July 2026, arranged by Founders First Advisory.", lead(row("WattUp USA", "structured capital facility, a minimum, for fast chargers", "130 million USD", "arranged by Founders First Advisory")))
        self.assertIn("the whole it anticipates and not the part closed", lead(row("Crusoe", "Series F, first closing (the total is anticipated; the part closed is not stated)", "3.9 billion USD", "Atreides Management (lead)")))
        self.assertIn("from the U.S. Department of Energy", lead(row("AEP Texas", "federal loan", "up to 3.26 billion USD", "U.S. Department of Energy")))
        self.assertEqual(R._REMARK.sub("", "Series F (the total is anticipated; the part closed is not stated)"), "Series F (the total is anticipated; the part closed is not stated)")
        # a share is counted by months, never averaged
        s = {"id": "x", "freq": "monthly", "unit": "percent", "points": [(f"{y}-{m:02d}-01", v) for y, vs in ((2025, (90, 91, 92, 40)), (2026, (80, 81, 82, 60))) for m, v in enumerate(vs, 1)]}
        title, fact = R.year_so_far("The local share rose", "It was 60%.", s, say, "t")
        self.assertEqual((title, fact), ("The local share rose, though lower in 3 of the year's 4 months", "It was 60%. In 3 of the 4 months from January to April 2026 it stood lower than in the same month of 2025."))
        # what withdrew is not what entered
        q = {"id": "q", "unit": "MW", "title": "New capacity requested in interconnection queues", "points": [("2024", 700000), ("2025", 549988)]}
        two = "In 2025, 549,988 MW was requested. Over 750 GW of requested capacity withdrew from the queues in 2025."
        self.assertEqual(R.unit_figure_off_series(two, q, say, "t"), two)
        # a dispute whose size its own words give
        self.assertFalse(R.unsized_dispute({"risk": "Customers claim damages in arbitration. BP seeks USD 3.7 billion.", "how": "A loss would drain cash.", "not_known": "The size of the damages."}))
        # two sections of one bill on one page; the eight carmakers once
        self.assertFalse(EL.one_act({"date": "2026-12-03", "title": "Section 2102 frees work in corridors", "url": "u"}, {"date": "2026-12-03", "text": {"text": "Section 2106 lets FERC site lines.", "sources": ["S4"]}}, {"S4": "u"}))
        self.assertTrue(EL.one_act({"date": "2026-12-03", "title": "Section 2106 lets FERC site", "url": "u"}, {"date": "2026-12-03", "text": {"text": "Section 2106 lets FERC site lines.", "sources": ["S4"]}}, {"S4": "u"}))
        ps = [{"name": "Piq", "round": "Seed, USD 5 million, 2026", "sources": ["S1"]}]
        SR.rounds_of_table(ps, [row("Piq", "seed", "5 million USD", "Active Impact Investments (lead); CLAI Ventures", "2026-07-08")], R.tb.corp_keys, say)
        self.assertIn("July 2026", ps[0]["round"])
        self.assertIn("Active Impact Investments (lead)", ps[0]["round"])

    def test_a_title_says_what_is_undecided(self):
        import run as R
        say = lambda *_: None      # noqa: E731
        open_ = "Another 21.8% of the 2018 MW had neither withdrawn nor begun operating by then, so the share can still rise."
        title, fact = R.title_says_open("Most requested capacity still withdraws", f"69.9% withdrew. {open_}", [], say, "t")
        self.assertEqual((title, fact), ("Most requested capacity still withdraws, with about a fifth of the capacity requested in 2018 still undecided", f"69.9% withdrew. {open_}"))
        self.assertEqual(R.title_says_open("Less operates", f"8.3% operated. {open_}", [fact], say, "t")[1], "8.3% operated.")
        s = {"unit": "percent", "freq": "annual", "points": [(str(y), v) for y, v in zip(range(2008, 2019), (92.227, 83, 84, 85, 78, 66, 70, 64, 70, 65, 69.9))]}
        self.assertEqual(R.says_high("In 2018 it was 69.9%, against 92.2% in 2008.", s, say, "t"), "In 2018 it was 69.9%, against 92.2% in 2008.")
        self.assertIn("The highest value from 2008 on was 92.2%, in 2008.", R.says_high("In 2018 it was 69.9%.", s, say, "t"))

    def test_no_round_found_is_not_said_over_an_equity_raise(self):
        import datetime as dt
        import money as MN
        src = open(MN.__file__, encoding="utf-8").read()
        import re as re_
        rule = re_.compile(re_.search(r'shares_ = re\.compile\(r"(.*?)", re\.I\)', src).group(1), re_.I)
        for kind in ("equity raise of 2026, commitments closed and pending", "convertible notes", "purchase of shares by a new investor"):
            self.assertTrue(rule.search(kind), kind)
        for kind in ("senior secured notes", "term loan", "private offering of convertible senior notes"):
            self.assertFalse(rule.search(kind), kind)

    def test_growth_from_a_trough_says_so(self):
        import run as R
        pts = [(f"{y}-{m:02d}-01", v) for y, v in ((2024, 100), (2025, 80), (2026, 90)) for m in range(1, 10)]
        s = {"id": "x", "freq": "monthly", "unit": "thousand barrels", "points": pts}
        self.assertEqual(R.same_months("Output was 90.", s, lambda *_: None, "t"), "Output was 90. Over January to September, 2026 stands 12% above the same months of 2025 and 10% below those of 2024.")
        up = dict(s, points=[(d, v if not d.startswith("2024") else 70) for d, v in pts])
        self.assertEqual(R.same_months("Output was 90.", up, lambda *_: None, "t"), "Output was 90.")

    def test_a_company_no_page_calls_public_or_private(self):
        import run as R
        say = lambda *_: None      # noqa: E731
        got = [{"name": "GridUnity", "role": "Makes software for grid studies.", "status": "", "ticker": "", "owner": "", "owner_as": "", "round": None, "as_of": "2026-12-21", "kind": "", "ids": {"role": ["S1"]}, "read": "2026-12-21"}]
        self.assertEqual(SR.stand([], got, R.tb.corp_keys, say), [])
        out = SR.stand([], got, R.tb.corp_keys, say, listed=lambda n: "S9")
        self.assertEqual((out[0]["status"], out[0]["round"], out[0]["sources"]), ("No US listing", SR.NO_ROUND_FOUND, ["S1", "S9"]))
        sec = {k: "GRVY on Nasdaq, SEC list of tickers 20261220" for k in R.tb.corp_keys("Gravity Co., Ltd.")}
        self.assertIsNone(SR.unlisted(None, "Gravity", sec, R.tb.corp_keys))
        self.assertIsNone(SR.unlisted(None, "GridUnity", {}, R.tb.corp_keys))

    def test_a_title_that_says_since_a_year(self):
        import run as R
        s = {"id": "x", "title": "price paid for uranium", "freq": "annual", "unit": "USD/lb", "points": [(str(y), v) for y, v in ((2018, 38.8), (2019, 35.6), (2020, 33.3), (2021, 33.9), (2022, 39.1), (2023, 43.8), (2024, 52.7), (2025, 58.5))]}
        self.assertIn("each year since 2020", R.title_direction("The average price paid for uranium has risen each year since 2020", s))
        self.assertNotIn("each year", R.title_direction("The average price paid for uranium has risen each year since 2018", s))

    def test_an_offer_priced_by_the_share_is_named(self):
        import run as R
        rows = [{"date": "2026-11-02", "company": "EVgo", "kind": "non-binding offer to take the company private", "amount": "USD 2.00 per share", "investors": "LS Power", "sources": ["S1"]},
                {"date": "2026-03-12", "company": "WattUp USA", "kind": "structured capital facility, a minimum", "amount": "130 million USD", "investors": "arranged by F", "sources": ["S2"]}]
        self.assertIn("The offer for EVgo is priced by the share, so its whole size is not compared here.", R.lead_of_rows(rows, lambda *_: None)["text"])

    def test_the_lead_of_crude_try_4(self):
        import run as R
        row = lambda d, c, k, a, i: {"date": d, "company": c, "kind": k, "amount": a, "investors": i, "sources": ["S1"]}      # noqa: E731
        got = R.lead_of_rows([row("2026-12-01", "Applied Impact Robotics", "Series A", "5 million USD", "Chrysalix (lead)"),
                              row("2026-11-20", "Kpler", "growth equity, purchase of shares", "over 1.5 billion USD", "Sixth Street"),
                              row("2026-08-26", "Salt Creek Midstream", "Acquisition, closed October 2026", "600 million USD", "Enbridge"),
                              row("2026-09-09", "Tallgrass Energy", "acquisition, agreed and not closed", "2.55 billion USD", "Enbridge")], lambda *_: None)["text"]
        self.assertIn("The largest equity round below is Kpler's: growth equity, over USD 1.5 billion", got)
        ipo = R.lead_of_rows([row("2026-08-01", "Alpha", "Series B", "180 million USD", "x"), row("2026-05-13", "Gamma", "initial public offering", "2.2 billion USD", "public investors")], lambda *_: None)["text"]
        self.assertIn("The largest public sale of shares below is Gamma's: initial public offering", ipo)      # not an "other" deal beside a round a tenth of its size
        self.assertIn("The largest other closed deal below is the acquisition of Salt Creek Midstream by Enbridge, USD 600 million", got)
        self.assertIn("The largest deal agreed and not closed below is the acquisition of Tallgrass Energy by Enbridge, USD 2.55 billion in September 2026.", got)

    def test_the_first_year_drawn_is_not_told_twice(self):
        import run as R
        s = {"points": [("2022-05-13", 2.0), ("2024-06-07", 5.0), ("2026-12-11", 1.0)]}
        t = "Imports were 1 against 5 in June 2024, the highest of the weeks from May 2022 on."
        self.assertEqual(R.window_edge(t, s, lambda *_: None, "trend 2"), t)

    def test_an_amount_glued_to_its_currency_is_held(self):
        import run as R
        run_ = SimpleNamespace(texts_of=lambda ids: ["signed a loan agreement amounting to approximately USD104 million with Japan Invest 2 LLC"], sources={"u": {"id": "S51", "title": "JBIC: Japan Invest 2 LLC", "cited": ["signed a loan agreement amounting to approximately USD104 million with Japan Invest 2 LLC"], "url": "u"}})
        s = "The Japan Bank for International Cooperation signed a loan of about USD 104 million toward a crude export terminal."
        self.assertEqual(R.only_confirmed(run_, s, ["S51"], lambda *_: None, "trend 4 fact"), (s, 0))
        # and its page is found where the sentence cites another, when a second reader has opened it
        page = {"id": "S51", "title": "Financing for Crude Oil Transportation, 1 May 2026", "url": "u", "cited": ["The Japan Bank for International Cooperation signed a loan agreement amounting to approximately USD104 million"]}
        for checked, left in ((True, 0), (False, 1)):
            r2 = SimpleNamespace(texts_of=lambda ids: ["exports to Japan"], sources={"u": dict(page, checked=checked)})
            self.assertEqual(R.only_confirmed(r2, s, ["E4"], lambda *_: None, "trend 4 fact")[1], left)

    def test_the_year_so_far_is_told_once(self):
        import run as R
        pts = [(f"{y}-{m:02d}", v) for y, v in ((2024, 130.0), (2025, 100.0), (2026, 120.0)) for m in range(1, 10)]
        pts = [(d, v + (0 if d[5:] != "09" else 0.5 * v * (d[:4] == "2026"))) for d, v in pts]
        s = {"points": pts, "freq": "monthly", "unit": "thousand barrels"}
        now, was, two = (sum(v for d, v in pts if d[:4] == y) for y in ("2026", "2025", "2024"))
        pct = f"{100 * (now / was - 1):.0f}%"
        t = f"US plants made 180 in September 2026, 80% more than in September 2025; from January to September 2026 they made 1,140, {pct} more than a year before."
        self.assertEqual(R.same_months(t, s, lambda *_: None, "trend 1"), t + f" Against the same months of 2024, 2026 stands {100 * (1 - now / two):.0f}% below.")
        self.assertIn("the same months of 2025 and", R.same_months("US plants made 180 in September 2026.", s, lambda *_: None, "trend 1"))

    def test_a_key_figure_a_trend_gives_is_told_once(self):
        fig = lambda t: {"text": t, "sources": ["S1"]}      # noqa: E731
        figs = [fig("The average was USD 108.70 per SWU in 2025, against 97.66 in 2024.")] + [fig(f"Plant {n} can make {n}00,000 pounds a year.") for n in range(1, 5)]
        facts = ["Owners paid an average USD 108.70 per SWU in 2025, 11% more than the 97.66 of 2024."]
        self.assertEqual(SR.told_by_trends(figs, facts), figs[1:])
        self.assertEqual(SR.told_by_trends(figs[:4], facts), figs[:4])      # four stay
        self.assertEqual(SR.told_by_trends(figs, ["In 2025 a plant of 100,000 pounds opened."]), figs)

    def test_a_checked_event_that_names_a_held_grid(self):
        a = "FERC refused to let PJM return approximately USD 44.1 million to two projects. Both had left the queue."
        self.assertEqual(ev.without_held(a, True), a)
        self.assertEqual(ev.without_held(a), "")      # an event no second reader went through goes as before
        b = "Two utilities committed to join Markets+, Southwest Power Pool's market, on 1 October 2028."
        self.assertEqual(ev.without_held(b), b)
        self.assertEqual(ev.without_held("Tapestry published the results of its tool. PJM used it on 811 papers.", True), "Tapestry published the results of its tool.")
        self.assertEqual(ev.without_held("PJM's auction cleared at USD 329 per MW-day.", True), "")

    def test_a_title_says_one_way(self):
        import run as R
        self.assertEqual(R.longer_run("US crude exports slipped below a year earlier after a spring record", "higher", "January to September"),
                         "US crude exports rose over January to September from a year before")
        self.assertEqual(R.longer_run("US net crude imports stand below a year earlier", "lower", "the last thirteen weeks"), "US net crude imports fell over the last thirteen weeks from a year before")
        self.assertIsNone(R.longer_run("Exports fell", "higher", "January to September"))
        self.assertIsNone(R.longer_run("Less in September 2026 was sold", "higher", "January to September"))

    def test_a_ruling_on_one_project_keeps_its_sentence(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        t = "FERC denied RWE's complaint against PJM's removal of five projects. They are batteries of 149 and 200 MW and a wind farm of 100 MW."
        self.assertEqual(R.held_figure_out_of_title(t, "https://www.ferc.gov/x.pdf", no), t)
        self.assertNotIn("800", R.held_figure_out_of_title("Over 800 New Projects Seek to Connect Under PJM's Process", "https://www.pjm.com/x", no))
        r = SimpleNamespace(texts_of=lambda ids: ["complaint against removal of its 750 MW project"], sources={})
        s = "FERC denied Oklo's complaint against the removal of its 750 MW project from PJM's Cycle 01."
        self.assertEqual(R.only_confirmed(r, s, ["S1"], no, "x"), (s, 0))
        q = {"id": "erw:x|requested_mw", "title": "capacity requested", "unit": "MW", "points": [("2024", 800000), ("2025", 720000)]}
        two = "New requests came to 720 GW in 2025. Over 750 GW withdrew in the same year."
        self.assertEqual(R.scaled_twin(two, q, no, "t"), two)
        self.assertEqual(SR.owner_words({"owner": "Founded in 2009 by Kenny Habul; its shareholders are not published", "owner_as": ""}), "Founded in 2009 by Kenny Habul; its shareholders are not published.")

    def test_a_sum_of_held_figures_stands(self):
        import re
        import run as R
        pool = ["7,649,299,403 D4 credits", "requires 9.07 billion RINs", "82,392 ports", "66,700 ports"]
        held = lambda f: any(re.sub(r"[^\d.]", "", f) == re.sub(r"[^\d.]", "", w) or f in t for t in pool for w in t.split())      # noqa: E731
        s = "January to November 2026 brought 7,649,299,403, about 84% of the 9.07 billion the agency requires."
        self.assertEqual(R.summed(s, ["84"], pool, held), ["84"])
        self.assertEqual(R.summed(s.replace("84%", "74%"), ["74"], pool, held), [])
        t = "Its count of public ports was 82,392 on 21 December 2026, 15,692 more than on 21 December 2025."
        self.assertEqual(R.summed(t, ["15,692"], pool, held), ["15,692"])
        self.assertEqual(R.summed(t.replace("15,692", "15,693"), ["15,693"], pool, held), [])

    def test_a_title_keeps_to_its_series_and_a_median_names_its_sample(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        s = {"id": "erw:x|y|z", "title": "share that reaches operation", "unit": "pct", "freq": "P1Y", "points": [(f"{y}-01-01", v) for y, v in ((2013, 30.4), (2014, 24.7), (2015, 25.2), (2016, 20.0), (2017, 12.0), (2018, 8.3))]}
        self.assertIn("the latest year's queue capacity", R.title_direction("A smaller share of each later year's queue capacity reaches operation", s, no, "t"))
        for sid, words in (("erw:interconnection_durations_summary|lbnl_durations:us|median_months", ["another mix of regions"]),
                           ("erw:interconnection_phases_annual|queue:us:all|agreement_to_operation_median_months", ["do not add up"])):
            q = {"id": sid, "points": [("2024-01-01", 62.7), ("2025-01-01", 60.8)]}
            got = R.sample_moved("The median was 60.8 months.", q, no, "t")
            for w in words:
                if got != "The median was 60.8 months.":      # the runner that holds no table keeps the Fact as it is
                    self.assertIn(w, got)
        row = lambda name, role, owner: {"name": name, "role": role, "owner": owner}      # noqa: E731
        self.assertEqual(SR.no_listing(row("Samsung Heavy Industries", "South Korean shipbuilder", "Samsung Electronics (15.2% of the shares)")), "No US listing")
        self.assertEqual(SR.no_listing(row("GridUnity", "Sells software", "Founded by its chief executive; its shareholders are not published")), SR.NO_US_LISTING)
        self.assertEqual(SR.no_listing(row("Fram Renewable Fuels, LLC", "Operates mills", "")), SR.NO_US_LISTING)
        self.assertEqual(SR.no_listing(row("Red E Charge", "Runs chargers", "")), "No US listing")

    def test_the_owner_who_is_named_only_as_a_buyer_is_told(self):
        row = {"role": "Georgia pellet maker, set to feed Albioma's power plants in the French West Indies", "owner": "Albioma, with 80 percent since July 2026", "owner_as": "owner", "newer": ""}
        self.assertTrue(SR._value(row, "").endswith("Owned by Albioma, with 80 percent since July 2026."))
        row = dict(row, role="Georgia pellet maker, a unit of Albioma of France")
        self.assertNotIn("Owned by", SR._value(row, ""))

    def test_what_is_a_row_of_capital(self):
        import run as R
        row = lambda **k: dict({"date": "2026-11-20", "company": "Kpler", "kind": "growth equity investment, completed", "amount": "over 1.5 billion USD", "investors": "Sixth Street", "sources": ["S1"]}, **k)      # noqa: E731
        held = [{"name": "Kpler", "round_date": "2026-11", "cell": {"kind": "Purchase of shares in the company by a new investor"}}]
        got = R.settled_rounds([row(), row(company="Glenfarne", kind="South Korean investment, announced; its terms are not settled")], held, lambda *_: None)
        self.assertEqual([x["kind"] for x in got], ["Purchase of shares in the company by a new investor"])
        self.assertTrue(R.lead_of_rows(got, lambda *_: None)["text"].startswith("The largest private deal below is Kpler's: purchase of shares"), R.lead_of_rows(got, lambda *_: None))
        self.assertEqual(R.pages_read_here({"q": ["nothing published since shows why"], "url": "nothing published shows"}), {"q": ["no page read here shows why"], "url": "nothing published shows"})

    def test_a_month_that_fell_far_more_than_its_quarter(self):
        import run as R
        pts = [[f"2025-{i:02d}-01", 300.0] for i in range(1, 13)] + [[f"2026-{i:02d}-01", 290.0] for i in range(1, 9)] + [["2026-09-01", 150.0]]
        s = {"id": "erw:x", "title": "home solar capacity added in the month in the United States, net (EIA's estimate)", "unit": "MW", "freq": "P1M", "points": pts}
        title, fact = R.last_quarter("Homes added about half as much solar capacity as a year before", "Homes added 150 MW in September 2026.", s, lambda *_: None, "t")
        self.assertEqual(title, "Home solar capacity added in July to September in the United States was 19% below a year before")
        self.assertTrue(fact.endswith("Over July to September together it stood 19% below the same months of 2025."))
        s["points"][-1][1] = 285.0
        self.assertEqual(R.last_quarter("Homes added less", "x", s, lambda *_: None, "t"), ("Homes added less", "x"))

    def test_what_the_writer_of_renewable_gas_try_6_lost(self):
        import run as R
        self.assertEqual(R.in_digits("came to about eighty-eight percent of the year's requirement"), "88 percent")
        self.assertEqual(R.in_digits("nothing spelled, and one thing"), "")
        s = {"points": [["2022-05-16", 3.1], ["2026-11-30", 2.5]], "cut": True}
        t = "The highest of the weeks drawn was in 2022."
        self.assertEqual(R.window_edge(t, s, lambda *_: None, "t"), t)
        self.assertIn("The series begins in 2022.", R.window_edge(t, dict(s, cut=False), lambda *_: None, "t"))
        c = {"kind": "Credit facility for its Owensboro project. The round before it was USD 110 million of bonds", "amount": "USD 36 million", "date": "2025-07", "investors": "Comerica Bank"}
        self.assertEqual(SR.round_words(c), "Credit facility for its Owensboro project, USD 36 million, July 2025, from Comerica Bank. The round before it was USD 110 million of bonds.")
        c = {"kind": "Purchase of a 30% interest", "amount": "USD 400.0 million committed: USD 233.8 million was paid at closing, and the other USD 166.2 million goes in over time", "date": "2026-05-12", "investors": "HASI"}
        self.assertEqual(SR.round_words(c), "Purchase of a 30% interest, USD 400.0 million committed, May 2026, from HASI. USD 233.8 million was paid at closing, and the other USD 166.2 million goes in over time.")

    def test_the_last_read_changes_only_what_it_proves(self):
        import run as R
        lr = R.lr
        src = [{"id": "S1", "title": "DOE", "cited": ["eleven facilities, two of them in Mexico, are exporting; nine are US plants"], "url": "https://energy.gov/x"},
               {"id": "S2", "title": "EIA", "cited": ["Golden Pass is the 9th terminal; 12 more are planned"], "url": "https://eia.gov/x"}]
        rep = lambda: {"niche": "LNG", "trends": [], "timing": {"text": {"text": "Eleven US terminals were exporting. Six more are being built.", "sources": ["S1"]}, "changed": []},      # noqa: E731
                       "capital": {"fact": {"text": "The largest is X.", "sources": ["S2"]}, "rounds": []}, "incumbents": {"players": []}, "risks": [], "open_questions": [], "policy": {}}
        class Run:
            sources = {s["url"]: s for s in src}
            erw = []
            def texts_of(self, ids):
                return [t for s in src if s["id"] in ids for t in s["cited"]]
        f = {"line": "L1", "words": "Eleven US terminals were exporting", "kind": lr.KINDS[0], "where": "S1", "other": "nine are US plants", "replacement": "Nine US terminals were exporting.", "sources": ["S1"]}
        go = lambda **k: lr.mend(rep(), {"faults": [dict(f, **k)]}, Run(), R.only_confirmed, R.sentences, lambda *_: None)      # noqa: E731
        got, n = go()
        self.assertEqual((got["timing"]["text"]["text"], n), ("Nine US terminals were exporting. Six more are being built.", 1))
        got, n = go(words="Six more are being built", replacement="Six more US plants are being built.")
        self.assertEqual(got["timing"]["text"]["text"], "Eleven US terminals were exporting. Six more US plants are being built.")
        self.assertEqual(go(other="ten are US plants")[1], 0)                      # a proof that stands nowhere
        # one sentence of a risk mended, the other stays (geothermal try 4: a risk lost the two sentences that held its figures)
        risk = dict(rep(), risks=[{"risk": "Eleven US terminals compete. Six more are being built.", "how": "Prices fall.", "not_known": "When.", "sources": ["S1"]}])
        got, n = lr.mend(risk, {"faults": [dict(f, words="Eleven US terminals compete.", replacement="Nine US terminals compete.")]}, Run(), R.only_confirmed, R.sentences, lambda *_: None)
        self.assertEqual((got["risks"][0]["risk"], n), ("Nine US terminals compete. Six more are being built.", 1))
        self.assertEqual(go(words="Twelve terminals")[1], 0)                       # words the report does not hold
        self.assertEqual(go(words="The largest is X.")[1], 0)                      # a line the store and the table own
        got, n = go(replacement="About 77 US terminals were exporting.")           # a number no page holds: the sentence goes, not the number stands
        self.assertEqual((got["timing"]["text"]["text"], n), ("Six more are being built.", 1))
        self.assertIn("L1 [timing, stage] Eleven US terminals", lr.message(rep(), src, [{"date": "2026-01", "what": "x", "ids": ["S1"]}]))

    def test_what_the_writer_of_home_solar_try_5_found(self):
        import run as R
        a = {"date": "2026-10-01", "company": "Maxwell Power", "kind": "investment commitment to buy battery storage and solar projects", "amount": "800 million USD", "investors": "Fairtide Partners", "sources": ["S1"]}
        b = {"date": "2026-06-01", "company": "Maxwell Power", "kind": "investment commitment to buy projects", "amount": "750 million USD", "investors": "Fairtide Partners", "sources": ["S2"]}
        c = {"date": "2026-06-05", "company": "Suniva", "kind": "merger with SUNation Energy, paid in SUNation shares", "amount": "700 million USD", "investors": "SUNation Energy", "sources": ["S3"]}
        said = {"S1": "Maxwell Power Secures an additional $800 Million from Fairtide Partners, after $750 million in June", "S2": "$750 million commitment"}
        self.assertEqual(len(R.part_of_larger([a, b], lambda ids: [said[i] for i in ids], lambda *_: None)), 2)
        said["S1"] = "the $800 million facility, of which $750 million closed in June"
        self.assertEqual(len(R.part_of_larger([a, b], lambda ids: [said[i] for i in ids], lambda *_: None)), 1)
        lead = R.lead_of_rows([a, c], lambda *_: None, {})["text"]
        self.assertIn("Maxwell Power", lead)
        self.assertNotIn("Suniva", lead)
        self.assertFalse(SY.told("A bill to extend it, AB 2389, came before the Assembly's tax committee on 27 April 2026.", "The bill to extend it, AB 2389, was held in the Assembly Appropriations Committee on 14 May 2026."))
        self.assertEqual(SR.owner_words({"owner": "Investors named at its round of January 2022, before its bankruptcy: Magnetar Capital and SJF Ventures", "owner_as": "investors"}),
                         "Investors named at its round of January 2022, before its bankruptcy: Magnetar Capital and SJF Ventures.")

    def test_what_the_last_readers_of_renewable_gas_and_home_solar_named(self):
        import run as R
        for said, want in (("about twelve hundred and sixty-nine million, or eighty-eight percent", "about 1,269 million, or 88 percent"), ("twelve thousand six hundred and fifty ports", "12,650 ports"),
                           ("about seven hundred and eight MW", "about 708 MW"), ("eleven sites, twenty years, one in ten", "eleven sites, twenty years, one in ten"), ("one or two hundred", "one or two hundred"),
                           ("Twenty-First Century", "Twenty-First Century"), ("a twenty-year deal", "a twenty-year deal"), ("fifty-six thousand more", "56,000 more")):
            self.assertEqual(R.numerals(said), want)
        self.assertEqual(R.public_link("https://www.federalregister.gov/api/v1/documents/2026-05170.json?fields[]=title"), "https://www.federalregister.gov/d/2026-05170")
        held = [{"name": "Neogenyx Fuels", "round_date": "2026-05-12", "cell": {"kind": "Purchase of a 30% equity interest", "amount": "USD 400.0 million committed: USD 233.8 million was paid to Ameresco at closing, and the rest later"}}]
        rows = [{"date": "2026-05-12", "company": "Neogenyx Fuels", "kind": "Purchase of a 30% equity interest at the forming of the joint venture", "amount": "400 million USD", "investors": "HASI", "sources": ["S1"]},
                {"date": "2026-06-05", "company": "Suniva", "kind": "merger with SUNation Energy, paid in SUNation shares", "amount": "700 million USD", "investors": "SUNation Energy", "sources": ["S2"]}]
        got = R.settled_rounds(rows, held, lambda *_: None)
        self.assertIn("(committed; USD 233.8 million paid at closing)", got[0]["kind"])
        self.assertEqual(got[1]["investors"], "none: paid in shares, no money raised")
        self.assertEqual(R.lead_of_rows(got[:1], lambda *_: None, {})["text"], "The largest deal below is the purchase of a 30% equity interest in Neogenyx Fuels by HASI, USD 400 million committed in May 2026.")
        s = {"points": [["2022-05-09", 128.17], ["2026-12-07", 90.93]], "cut": True, "freq": "weekly"}
        self.assertIn("beginning 9 May 2022, the first week drawn.", R.window_edge("Credits cost USD 90.93, 29% below the week beginning 9 May 2022.", s, lambda *_: None, "t"))

    def test_the_last_read_takes_a_second_telling_out_of_a_checked_line(self):
        import run as R
        rep = lambda: {"niche": "RNG", "trends": [], "timing": {"text": {"text": "Trucks are few.", "sources": []}, "changed": [], "evidence": []}, "capital": {}, "incumbents": {}, "risks": [], "open_questions": [],      # noqa: E731
                       "policy": {"fact": "", "actions": [{"date": "2026-08-31", "agency": "EPA", "title": "EPA decided 34 petitions. EPA proposed to add 770 million RINs back.", "sources": []},
                                                          {"date": "2026-10-16", "agency": "EPA", "title": "EPA's proposal to add 770 million RINs was published.", "sources": []}]}}
        class Run:
            sources, erw = {}, []
            def texts_of(self, ids):
                return []
        f = {"line": "L2", "words": "EPA proposed to add 770 million RINs back.", "kind": "told twice", "where": "L3", "other": "EPA's proposal to add 770 million RINs was published", "replacement": "", "sources": []}
        go = lambda **k: R.lr.mend(rep(), {"faults": [dict(f, **k)]}, Run(), R.only_confirmed, R.sentences, lambda *_: None)      # noqa: E731
        got, n = go()
        self.assertEqual((got["policy"]["actions"][0]["title"], n), ("EPA decided 34 petitions.", 1))
        self.assertEqual(go(kind="left out")[1], 0)
        self.assertEqual(go(words="EPA decided 34 petitions.")[1], 0)      # never the first sentence
        self.assertEqual(go(replacement="EPA did so.")[1], 0)              # never written again

    def test_a_title_that_names_a_turn_its_series_shows_stands(self):
        import run as R
        months = [f"{y}-{m:02d}-01" for y in (2024, 2025, 2026) for m in range(1, 13)][:33]
        s = {"points": [[d, 4000.0] for d in months], "freq": "P1M", "title": "US exports of crude oil"}
        s["points"][28][1], s["points"][32][1] = 5728.0, 3900.0      # May 2026, September 2026
        self.assertTrue(R.title_of_a_moment("Crude exports peaked in May 2026, then fell below a year earlier", s))
        self.assertTrue(R.title_of_a_moment("Crude exports peaked in May 2026, then fell back", s))
        self.assertFalse(R.title_of_a_moment("Crude exports peaked in April 2026, then fell back", s))
        s["points"][20][1] = 3000.0
        self.assertFalse(R.title_of_a_moment("Crude exports peaked in May 2026, then fell below a year earlier", s))
        s["points"][27][1] = -688.0
        self.assertTrue(R.title_of_a_moment("Net crude imports fell below zero for one week in April 2026", s))
        s["points"][3][1] = -1.0
        self.assertFalse(R.title_of_a_moment("Net crude imports fell below zero for one week in April 2026", s))
        self.assertFalse(R.title_of_a_moment("Net crude imports fell", s))

    def test_a_measurement_is_weighed_after_the_acts_of_its_rank(self):
        import events as EV
        self.assertTrue(SY.is_count("UK customs counted 7.23 million tonnes of wood pellets from the United States in 2025, worth GBP 1.32 billion."))
        self.assertTrue(SY.is_count("The D3 RIN index price averaged USD 2.34 in 2025, down from USD 3.12 in 2024."))
        for act in ("Drax closed two of its seven US pellet plants by the end of 2025.", "Centrus reported that its orders had more than doubled; it signed contracts.", "FERC found that CAISO's rules appear to be unjust or unreasonable.",
                    "Enphase Energy said it would cut about 12 percent of its staff, some 320 people."):
            self.assertFalse(SY.is_count(act), act)
        row = lambda d, t, i: {"date": d, "text": {"text": t, "sources": [i]}}      # noqa: E731
        got = [row("2026-03-02", "Customs counted 7 million tonnes.", "S1"), row("2026-03-01", "Drax closed two plants.", "S2")]
        offered = [{"date": "2026-03-02", "rank": 1, "ids": ["S1"]}, {"date": "2026-03-01", "rank": 1, "ids": ["S2"]}]
        self.assertEqual([x["date"] for x in EV.keep_first_rank(got, offered, 1, must=set())], ["2026-03-02"])
        self.assertEqual([x["date"] for x in EV.keep_first_rank(got, offered, 1, must=set(), light=SY.is_count)], ["2026-03-01"])
        self.assertEqual([x["date"] for x in EV.keep_first_rank(got, offered, 1, must={"Customs counted 7 million tonnes."}, light=SY.is_count)], ["2026-03-02"])

    def test_a_rule_no_store_line_tells_stays_and_a_notice_on_one_plant_does_not(self):
        import events as EV
        src = {f"S{i}": {"id": f"S{i}", "checked": True, "url": f"https://x.gov/{i}", "title": "FERC: order"} for i in range(4)}
        acts = ["FERC approved the budget of the reliability body", "EPA adopted limits on mercury from coal plants", "Treasury proposed rules on the credit for clean fuel", "The Department of Energy ended its loans for ships"]
        rows = [{"date": f"2026-0{i + 1}-10", "text": {"text": a + ".", "sources": [f"S{i}"]}, "ev": {"ids": [f"S{i}"], "what": a + ".", "date": f"2026-0{i + 1}-10", "kind": EV.POLICY_KINDS[-1], "law": True, "rank": 1, "actor": a.split()[0]}} for i, a in enumerate(acts)]
        fr = lambda d, t: {"date": d, "agency": "FERC", "title": t, "why": "", "url": "https://www.federalregister.gov/d/1", "read": ""}      # noqa: E731
        logs = []
        got, _ = SY.policy(rows, [fr("2026-09-01", "Five-Year Review of the Oil Pipeline Index"), fr("2026-10-30", "Longboard TerminalCo, LLC; Notice of Scoping Period")], "", src, logs.append)
        self.assertEqual(len([a for a in got if a.get("checked")]), 4, got)
        self.assertEqual([a["title"] for a in got if not a.get("checked")], ["Five-Year Review of the Oil Pipeline Index"])
        self.assertTrue(any("one company's project" in x for x in logs))

    def test_a_part_already_named_in_the_role_is_not_said_again(self):
        got = [{"name": n, "owner": "Enbridge, in part", "owner_as": "owner", "role": "x", "status": "Private"} for n in ("Cactus II Pipeline", "Seaway Crude Pipeline Company", "Gray Oak Pipeline")]
        out = SR.named_as_owner([{"name": "Enbridge", "value": "Owns the Ingleside dock and part of the Seaway and Cactus II pipelines."}], got, set(), lambda *_: None)
        self.assertEqual(out[0]["value"], "Owns the Ingleside dock and part of the Seaway and Cactus II pipelines. Also a part owner of Gray Oak Pipeline.")

    def test_a_finished_law_tells_what_it_sets(self):
        """The writer of geothermal try 3: H.R. 2347 "reforms federal permitting", its terms in the event's own state."""
        law = {"date": "2026-12-03", "what": "The President signed H.R. 2347, which reforms federal permitting.", "law": True,
               "state": {"is": "final", "date": "2026-12-03", "what": "It makes lease sales yearly instead of every 2 years and sets 30-day steps for a permit."}}
        self.assertIn("30-day steps", SY.stands(law))
        self.assertEqual(SY.stands(dict(law, state=dict(law["state"], what="The Act became law on 3 December 2026."))), "")      # nothing the line lacks
        self.assertEqual(SY.stands(dict(law, law=False)), "")

    def test_a_loan_not_closed_leads_over_a_smaller_award(self):
        import run as R
        row = lambda c, k, a: {"company": c, "kind": k, "amount": a, "date": "2026-12-16", "investors": "U.S. Department of Energy", "sources": ["S1"]}      # noqa: E731
        got = R.lead_of_rows([row("Alpha", "conditional commitment for a federal loan, not closed", "up to 4.8 billion USD"),
                              row("Beta", "federal selection for two projects, award still to be negotiated", "up to approximately 35 million USD")], lambda *_: None)["text"]
        self.assertIn("Alpha's: conditional commitment for a federal loan, up to USD 4.8 billion", got)
        self.assertNotIn("Beta", got)
        small = R.lead_of_rows([row("Alpha", "conditional commitment for a federal loan, not closed", "up to 4.8 billion USD"), row("Gamma", "federal research award", "6.3 million USD")], lambda *_: None)["text"]
        self.assertEqual((small.count("Alpha's"), small.count("Gamma")), (1, 0))      # a sum a hundredth of it leads nothing
        self.assertIn("up to approximately USD 35 million", R.lead_of_rows([row("Beta", "federal award", "up to approximately 35 million USD")], lambda *_: None)["text"])

    def test_what_the_writer_of_geothermal_try_4_listed(self):
        import run as R
        log = lambda *_: None      # noqa: E731
        bids = {"title": "bonus bids", "unit": "million USD", "freq": "P1Y", "points": [["2008-01-01", 28.0], ["2020-01-01", 0.11], ["2021-01-01", 1.56], ["2022-01-01", 3.75], ["2023-01-01", 0.21], ["2024-01-01", 0.83], ["2025-01-01", 17.94]]}
        said = "Companies paid USD 17.9 million in 2025, USD 17.1 million more than in 2024 and USD 17.8 million more than in 2020, though 36% less than in 2008, the highest year. More follows."
        self.assertEqual(R.long_span_lead(said, bids, log, "t"), "Companies paid USD 17.9 million in 2025, USD 17.1 million more than in 2024 and USD 17.8 million more than in 2020. More follows.")
        self.assertIn("in 2025, against 0.1 million USD in 2020.", R.long_span_lead("Companies paid USD 17.9 million in 2025, 36% less than in 2008.", bids, log, "t"))
        self.assertTrue(R.latest_is({"points": [["2024", 1], ["2025", 5]]}, "highest"))
        years = {"freq": "P1Y", "points": [["2001-01-01", 3], ["2013-01-01", 1], ["2024-01-01", 2], ["2025-01-01", 5]]}
        self.assertEqual(R.whole_span("5 MW, the highest of any year from 2013 to 2025.", years), "5 MW, the highest of any year from 2001 to 2025.")
        self.assertEqual(R.whole_span("the lowest of any year from 2013 to 2025", years), "the lowest of any year from 2013 to 2025")
        self.assertFalse(R.latest_is({"points": [["2024", 9], ["2025", 5]]}, "highest"))
        self.assertFalse(R.plant_decision("Energy Department Announces $99 Million for 21 Projects to Advance U.S. Geothermal Energy", R.ev.KINDS[5], [{"name": "Energy Department Partners", "status": "Private"}]))
        got = R.st_.kind_said_once({"kind": "Datacenter operator, buyer of geothermal power", "value": "Buyer: it has partnerships with two developers of geothermal power."})
        self.assertEqual(got["value"], "Has partnerships with two developers of geothermal power.")

    def test_a_sum_a_page_writes_out_whole_is_the_same_sum(self):
        import run as R
        f = R.tb.written_whole
        self.assertTrue(f("6.3", "USD 6.3 million", ["an award of $6,300,000 to Blade"]))
        self.assertFalse(f("6.3", "USD 6.3 million", ["an award of $6,300,000,000 to Blade"]))
        self.assertFalse(f("6.3", "6.3 MW", ["an award of $6,300,000 to Blade"]))

    def test_a_role_does_not_say_its_kind_twice(self):
        f = lambda k, v: SR.kind_said_once({"kind": k, "value": v})["value"]      # noqa: E731
        self.assertEqual(f("Buyer", "Buyer: its datacenters in New Mexico take the power."), "Its datacenters in New Mexico take the power.")
        self.assertEqual(f("Oilfield services company", "Oilfield services company that works with Ormat on one pilot."), "Works with Ormat on one pilot.")
        self.assertEqual(f("Developer", "Developer of the plant."), "Developer of the plant.")
        self.assertEqual(f("Grid operator", "Grid operator that every new power plant must go through."), "Grid operator that every new power plant must go through.")

    def test_a_contract_s_size_is_no_second_count_of_the_series(self):
        import run as R
        s = {"title": "capacity that asked for a connection", "unit": "MW", "id": "x", "points": [("2006-01-01", 391.0), ("2025-01-01", 3451.2)]}
        kept_ = "It was 3,451 MW in 2025. One developer holds rights for 300 MW, not enough for the 396 MW contracted by its buyer."
        self.assertEqual(R.scaled_twin(kept_, s, lambda *_: None, "t"), kept_)
        self.assertEqual(R.scaled_twin("It was 3,451 MW in 2025. Another count gives 396 MW.", s, lambda *_: None, "t"), "It was 3,451 MW in 2025.")

    def test_a_sum_of_two_series_of_notes(self):
        import run as R
        t = "closed the sale of $1 billion aggregate principal amount of Senior Notes due 2036 and $750 million aggregate principal amount due 2056"
        self.assertEqual(R.two_parts("1.75 billion", [t]), "1.75 billion USD (computed)")
        self.assertEqual(R.two_parts("1.8 billion", [t]), "")
        self.assertEqual(R.two_parts("1.75 billion", ["$1 billion here", "$750 million there"]), "")

    def test_a_level_has_no_direction_to_turn(self):
        import run as R
        self.assertFalse(R.turns("The United States again brings in more crude than it sends out"))
        self.assertFalse(R.turns("CAISO puts most of its curtailed solar down to local congestion"))
        for t in ("US crude exports have fallen back from their May high", "The D3 credit's price is below its level of a year before", "Biodiesel output climbs back"):
            self.assertTrue(R.turns(t), t)

    def test_an_offer_leads_and_a_long_day_is_not_one_line(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        rounds = [{"date": "2026-11-02", "company": "EVgo", "kind": "offer to take the company private, non-binding", "amount": "USD 2.00 per share", "investors": "LS Power Equity Advisors", "sources": ["S1"]},
                  {"date": "2026-03-12", "company": "WattUp USA", "kind": "structured capital facility", "amount": "at least 130 million USD", "investors": {"missing": "not disclosed"}, "sources": ["S2"]}]
        lead = R.lead_of_rows(rounds, no, {"offers": {"EVgo": {"millions": 270, "note": "; it is not binding"}}})
        self.assertTrue(lead["text"].startswith("The largest deal below is the offer for EVgo, by LS Power Equity Advisors: USD 2.00 per share in November 2026, about USD 270 million"), lead["text"])
        self.assertNotIn("not compared", lead["text"])
        long_ = "EPA projected what a gallon would cost at the plant gate in 2026 by raw material " + "and in many words " * 12
        ev_ = lambda what: {"date": "2026-03-27", "what": what + ".", "rank": 1, "ids": ["S5"], "actor": "EPA", "kind": "x"}      # noqa: E731
        import datetime
        got = SY.lines([ev_("EPA counted the credits left over from 2024 that could still be used"), ev_(long_.strip())], {"S5"}, datetime.date(2025, 12, 22))
        self.assertEqual(len(got), 2)

    def test_nearly_all_holds_in_every_month(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        s = {"unit": "pct", "freq": "P1M", "points": [("2025-12-01", 90.0), ("2026-01-01", 47.7), ("2026-02-01", 83.0), ("2026-11-01", 97.0)]}
        t = "CAISO puts nearly all its curtailed solar down to local congestion"
        self.assertEqual(R.nearly_all(t, s, no, "t"), "CAISO puts most of its curtailed solar down to local congestion")
        self.assertEqual(R.nearly_all(t, dict(s, points=[("2026-01-01", 91.0), ("2026-11-01", 97.0)]), no, "t"), t)

    def test_one_form_for_the_money(self):
        import run as R
        for old, new in (("2,970,672,573 USD", "2.971 billion USD"), ("400.0 million USD", "400 million USD"), ("up to 191,000,000 USD", "up to 191 million USD"), ("499,000 USD", "499,000 USD"),
                         ("3,013,128 USD", "3.013 million USD"), ("1.28 billion USD", "1.28 billion USD"), ("1,461 million GBP", "1,461 million GBP"), ("53.07 million USD", "53.07 million USD"),
                         ("10,000,000 at closing and 50,000,000 within three years USD", "10 million at closing and 50 million within three years USD"), ("USD 2.00 per share", "USD 2.00 per share")):
            self.assertEqual(R.one_amount_form(old), new)
        self.assertEqual(R.one_amount_form({"missing": "not disclosed"}), {"missing": "not disclosed"})

    def test_a_namesake_and_an_owner_told_once(self):
        no = lambda *_: None      # noqa: E731
        row = {"role": "Montana power company", "status": "Subsidiary", "owner": "Berkshire Hathaway Energy Company", "owner_as": "", "ids": {}, "cell": {}, "round": "", "ticker": "", "as_of": ""}
        self.assertEqual(SR._value(dict(row, role="Nevada utility owned by Berkshire Hathaway Energy; it trades in the West."), ""), "Nevada utility owned by Berkshire Hathaway Energy; it trades in the West.")
        got = [dict(row, name="NorthWestern Energy", owner="Bright Horizon Energy Corporation (NYSE: HZN)")]
        out = SR.named_as_owner([{"name": "Bright Horizon Energy Corporation (formerly Black Hills Corporation)", "value": "Two utilities."}], got, None, no)
        self.assertEqual(out[0]["value"], "Two utilities. Also the owner of NorthWestern Energy.")
        import run as R
        s = {"points": [("2021-01-01", 1.0), ("2026-07-01", 7894.0)]}
        t = "the highest month of the count, which begins in January 2021, was July 2026."
        self.assertEqual(R.window_edge(t, s, no, "t"), t)

    def test_one_deal_of_one_day_is_one_row(self):
        import run as R
        no = lambda *_: None      # noqa: E731
        miss = {"missing": "not disclosed"}
        row = {"date": "2026-08-05", "company": "Sagepoint Logistics", "kind": "Senior secured financing", "amount": dict(miss), "investors": "Power Sustainable Infrastructure Credit", "sources": ["S52"]}
        x = {"name": "Sagepoint Energy", "status": "Private", "round_date": "2026-08-05", "ids": {"round": ["S111"]},
             "cell": {"kind": "Senior secured credit facility", "amount": "", "investors": "Power Sustainable Infrastructure Credit, which had earlier lent"}}
        keys = lambda n: {n.lower()}      # noqa: E731
        got = SR.capital([dict(row)], [x], keys, "2025-12-22", miss, no)
        self.assertEqual([(g["company"], g["kind"], g["sources"]) for g in got], [("Sagepoint Energy", "Senior secured credit facility", ["S111", "S52"])])
        other = dict(x, cell=dict(x["cell"], investors="Another Lender of Ohio"))
        self.assertEqual(len(SR.capital([dict(row)], [other], keys, "2025-12-22", miss, no)), 2)
        s = {"points": [("2022-04-25", 3.0), ("2022-06-13", 3.3), ("2026-11-23", 2.28)]}
        t = "It was 31% below the week of 13 June 2022, the highest of any week from 25 April 2022 to 23 November 2026."
        self.assertEqual(R.window_edge(t, s, no, "t"), t)

    def test_the_bound_and_the_day_of_a_round_stay_with_it(self):
        import run as R
        row = R.round_row("Radiant", "Series D, more than USD 300 million, as announced on 17 December 2025, December 2025, led by Draper Associates", ["S1"])
        self.assertEqual((row["amount"], row["date"]), ("more than 300 million USD", "2025-12-17"))
        row = R.round_row("X", "Series A, USD 33 million, February 2026, led by Playground Global", ["S1"])
        self.assertEqual((row["amount"], row["date"]), ("33 million USD", "2026-02"))

    def test_a_round_before_the_twelve_months_begin_writes_no_row(self):
        x = {"name": "Radiant", "status": "Private", "round_date": "2025-12-17", "ids": {"round": ["S1"]},
             "cell": {"kind": "Series D", "amount": "more than USD 300 million, as announced on 17 December 2025", "investors": "Draper Associates"}}
        keys = lambda n: {n.lower()}      # noqa: E731
        self.assertEqual(SR.capital([], [x], keys, "2025-12-21", {}, lambda *_: None), [])
        got = SR.capital([], [x], keys, "2025-12-10", {}, lambda *_: None)
        self.assertEqual(got[0]["amount"], "more than 300 million USD")

    def test_a_copy_of_a_release_on_a_finance_site_is_no_primary_page(self):
        import fill as FL
        for u in ("https://finviz.com/news/424581/x", "https://www.webull.com/news/1", "https://greenstocknews.com/news/nasdaq/frvo/x"):
            self.assertEqual(FL.not_primary(u), "not a primary page")
        self.assertEqual(FL.not_primary("https://www.sec.gov/Archives/x.htm"), "")

    def test_a_decimal_comma_is_read_as_one(self):
        import fill as FL
        self.assertTrue({"79.2", "15.0"} <= FL._numbers("Heimdall Power AS 79,2 15,0 18,9 %"))
        self.assertEqual(FL._numbers("USD 6,300,000 for 1,054 MW at 27.5"), {"6300000", "1054", "27.5"})

    def test_what_the_writer_of_geothermal_try_6_found(self):
        import run as R
        s = {"title": "nameplate capacity of the units that started in the year", "id": "x", "unit": "MW", "points": [["2008-01-01", 64], ["2025-01-01", 23]]}
        f = "Units of 23 MW started in 2025. Plants plan to add 60.0 MW in the next twelve months."
        self.assertEqual(R.scaled_twin(f, s, lambda *_: None, "t"), f)
        self.assertEqual(R.scaled_twin("Units of 23 MW started in 2025. Another count gives 60.0 MW.", s, lambda *_: None, "t"), "Units of 23 MW started in 2025.")
        ipo = {"date": "2026-05-12", "company": "Fervo Energy", "kind": "initial public offering", "amount": "2,173.5 million USD", "investors": "buyers of the public offering, through underwriters", "sources": ["S1"]}
        self.assertNotIn("from buyers", R.lead_of_rows([ipo], lambda *_: None, {})["text"])

    def test_a_filled_cell_that_time_may_have_overtaken_is_named(self):
        import datetime as dt
        import fill as FL
        day = dt.date(2026, 12, 22)
        c = lambda n, **k: dict({"name": n, "status": {"value": "Private", "checked": {}}}, **k)      # noqa: E731
        comp = {"companies": [c("XGS", round={"value": "new financing", "date": "2025-03", "checked": {}}, owner={"value": "Backed by ClearSky", "as": "investors"}),
                              c("Sage", round={"value": "Series B", "date": "2026-01-21", "checked": {}}), c("Bare"),
                              {"name": "Ormat", "status": {"value": "Public"}, "round": {"applies": False, "why": "public"}}]}
        e = lambda **k: dict({"date": "2026-11-10", "what": "Fervo holds 300 MW", "rank": 1, "parties": "Fervo Energy", "state": {"is": "still open", "date": "2026-11-10"}}, **k)      # noqa: E731
        got = FL.look_again(comp, {"events": [e(), e(what="closed", state={"is": "final", "date": "2026-01-01"}), e(what="minor", rank=2), e(what="fresh", state={"is": "still open", "date": "2026-12-16"})]}, day)
        self.assertEqual([x.split(":")[0].split("'")[0].strip() for x in got], ["event 2026-11-10", "XGS", "Sage", "Bare"])
        self.assertIn("ClearSky", got[1])
        self.assertEqual(FL.days_since("2025-12", day), 356)
        self.assertIsNone(FL.days_since("", day))

    def test_what_the_writer_of_geothermal_try_5_found(self):
        import build as B
        import run as R
        s = {"freq": "P1Y", "points": [["2001-01-01", 127], ["2024-01-01", 154], ["2025-01-01", 3451]]}
        self.assertEqual(R.since_first("Projects asked for far more connections than ever before", s), "Projects asked for far more connections than in any year since 2001")
        self.assertEqual(R.since_first("Bids are higher than ever", {"freq": "P1Y", "points": [["2008-01-01", 28], ["2024-01-01", 1], ["2025-01-01", 18]]}), "")
        self.assertEqual(R.since_first("Bids rose", s), "Bids rose")
        self.assertEqual(R.year_before_named("Less new capacity started than in the year before", s), "Less new capacity started in 2025 than in 2024")
        self.assertEqual(R.year_before_named("Less started in 2025 than in the year before", s), "Less started in 2025 than in the year before")
        self.assertEqual(R.last_year_words("Requests reached a high in 2025.", [s["points"]], 2026), "Requests reached a high last year.")
        self.assertEqual(R.last_year_words("Requests reached a high in 2024.", [s["points"]], 2026), "Requests reached a high in 2024.")
        said = "Companies paid USD 17.9 million in 2025, against USD 0.8 million in 2024 and USD 0.1 million in 2020, and 36% less than in 2008, the highest year. More came."
        self.assertEqual(R.without_far_percent(said), "Companies paid USD 17.9 million in 2025, against USD 0.8 million in 2024 and USD 0.1 million in 2020. More came.")
        bids = {"id": "erw:onrr_revenue_monthly|onrr_geothermal_bonus:US|geothermal_bonus_bids"}
        self.assertIn("total receipts, which is more than the bonus bids", R.bids_and_receipts("Bids were 17.9. The Bureau reported USD 42.4 million in geothermal lease sales.", bids))
        self.assertEqual(R.bids_and_receipts("Bids were 17.9.", bids), "Bids were 17.9.")
        self.assertEqual(R.bids_and_receipts("USD 42.4 million in geothermal lease sales.", s), "USD 42.4 million in geothermal lease sales.")
        row = {"kind": "debt financing", "investors": "not disclosed; BBVA is the arranger", "sources": ["S1"]}
        self.assertEqual(R.buyers_words(row)["investors"], "not named; BBVA is the arranger")

        class Run:
            def texts_of(self, ids):
                return ["it has appointed BBVA, a leading global financial group, to arrange the financing, 2026-11-17"]
        x = {"company": "CTR", "date": "2026-11-17", "investors": "not disclosed; BBVA is the arranger", "investors_spans": ["it has appointed BBVA"], "sources": ["S1"]}
        self.assertEqual(B.capital_checked(Run(), x, lambda *_: None)[1], "not disclosed; BBVA is the arranger")
        self.assertEqual(B.capital_checked(Run(), dict(x, investors="not disclosed; HSBC is the arranger"), lambda *_: None)[1], "not disclosed")

    def test_what_the_readers_of_geothermal_try_6_found(self):
        import run as R
        s = {"freq": "P1Y", "unit": "million USD", "points": [["2008-01-01", 28.0], ["2024-01-01", 0.8], ["2025-01-01", 17.9]]}
        fact = "Companies paid USD 17.9 million in 2025, against USD 0.8 million in 2024 and a high of USD 28.0 million in 2008. The bureau reported USD 42.4 million in 2026."
        self.assertEqual(R.still_below("Bids jumped in 2025, still below 2008", fact, s), "Bids jumped in 2025")
        less = fact.replace("42.4", "12.4")
        self.assertEqual(R.still_below("Bids jumped in 2025, still below 2008", less, s), "Bids jumped in 2025, still below 2008")
        self.assertEqual(R.still_below("Bids jumped in 2025", fact, s), "Bids jumped in 2025")
        told = ["2026-12-15: Shares were sold at USD 12.90 each, in a sale of 27,767 shares that an officer of the company made under a trading plan set in September."]
        said = "The price was USD 27.00, an officer of the company sold shares at USD 12.90 in December 2026, and buyers have sued."
        self.assertEqual(R.sale_under_plan(said, told), "The price was USD 27.00, an officer of the company sold shares at USD 12.90 in December 2026 under a trading plan set in September, and buyers have sued.")
        self.assertEqual(R.sale_under_plan(said, ["An officer sold shares at USD 12.90."]), said)
        import empty_lines as EL
        title = "Energy Department Announces $99 Million for 21 Projects to Advance U.S. Geothermal Energy Development"
        self.assertTrue(EL.why_is_title({"title": title, "why": "The Department of Energy makes USD 99 million available to 21 geothermal projects across the country."}))
        self.assertFalse(EL.why_is_title({"title": title, "why": "It pays for wells hotter than 375 degrees, and the awards are still to be negotiated."}))

    def test_a_rewritten_event_takes_the_place_of_the_old_one(self):
        import fill as FL
        old = {"date": "2026-08-19", "what": "Sage Geosystems announced that it had placed its SMECI facility in service, and that this validated key elements of its approach."}
        year = {"events": [{"date": "2026-08-19", "what": "Another thing happened on that day in Texas."}, old]}
        new = "Sage Geosystems announced that it had placed in service its facility at San Miguel Electric Cooperative (SMECI), and that this validated key elements of its approach."
        for gap in ("2026-08-19 Sage Geosystems announced that it had placed its", "Sage Geosystems announced that it had placed its"):
            self.assertIs(FL.pointed_at({"date": "2026-08-19", "what": new, "gap": gap}, year), old)
        self.assertIsNone(FL.pointed_at({"date": "2026-08-19", "what": new, "gap": "2026-08-18 Sage Geosystems announced that it had placed its"}, year))
        self.assertIn("names no event", FL.told_twice({"events": [{"date": "2026-08-19", "what": new, "gap": "2026-08-19 Sage placed"}]}, year)[0])
        self.assertIn("tells it already", FL.told_twice({"events": [{"date": "2026-08-19", "what": new, "gap": ""}]}, year)[0])
        self.assertEqual(FL.told_twice({"events": [{"date": "2026-08-20", "what": "Sage began drilling a new well in Nevada.", "gap": ""}]}, year), [])

    def test_an_owner_is_told_once(self):
        row = {"role": "", "owner": "Its employees: more than 1,400 are shareholders", "owner_as": "owner", "newer": True}
        said = SR._value(row, "Ships US crude to Europe and Asia, and was awarded barrels of the reserve. Owned by more than 1,400 of its employees.")
        self.assertEqual(said.count("Owned by"), 1)


if __name__ == "__main__":
    unittest.main()
