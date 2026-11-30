"""Session 11805 (chain 790, part H): a utility listed by a preferred share does not print its parent's figures as its own
(the equities audit of 28 November 2026, finding 1). The SEC's facts file of the subsidiary can be named for the parent and
hold the parent's joint filing."""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import sec_edgar as se  # noqa: E402

CMS, CONSUMERS, NEE, AES = "0000811156", "0000201533", "0000753308", "0000874761"


def facts(name, *rows):
    out = {}
    for concept, accn, end, val in rows:
        out.setdefault(concept, {"units": {"USD": []}})["units"]["USD"].append(
            {"start": end[:4] + "-07-01", "end": end, "val": val, "accn": accn, "form": "10-Q", "filed": "2026-10-29"})
    return {"entityName": name, "facts": {"us-gaap": out}}


class Parents(unittest.TestCase):
    listed = {CMS, CONSUMERS, NEE, AES}

    def test_the_parents_joint_filing_in_the_subsidiarys_file_is_the_parents(self):
        f = facts("CMS ENERGY CORPORATION", ("Revenues", CMS + "-26-000032", "2026-09-30", 2183000000))
        self.assertEqual(se.parents_filings(CONSUMERS, "CONSUMERS ENERGY CO", f, self.listed), {CMS + "-26-000032"})

    def test_the_subsidiarys_own_filings_stay(self):
        f = facts("EDISON INTERNATIONAL", ("Revenues", "0000092103-12-000032", "2012-06-30", 1.0), ("Revenues", "0001047469-10-001605", "2010-06-30", 2.0),
                  ("Revenues", "0000827052-26-000059", "2026-06-30", 4357000000))
        self.assertEqual(se.parents_filings("0000092103", "SOUTHERN CALIFORNIA EDISON Co", f, {"0000092103", "0000827052"}), {"0000827052-26-000059"})

    def test_a_joint_filing_under_the_subsidiarys_own_number_that_counts_the_parents_shares(self):
        f = facts("EDISON INTERNATIONAL", ("Revenues", "0000092103-14-000032", "2014-09-30", 3016000000), ("Revenues", "0000092103-12-000032", "2012-09-30", 1.0),
                  ("Revenues", "0000827052-26-000059", "2026-06-30", 4357000000))
        n = lambda a, e, v: {"end": e, "val": v, "accn": a, "form": "10-Q", "filed": "2014-10-29"}  # noqa: E731
        f["facts"]["dei"] = {"EntityCommonStockSharesOutstanding": {"units": {"shares": [n("0000092103-14-000032", "2014-07-29", 434888104), n("0000092103-12-000032", "2012-07-27", 434888104)]}}}
        f["facts"]["us-gaap"]["CommonStockSharesOutstanding"] = {"units": {"shares": [n("0000092103-14-000032", "2014-06-30", 325811206), n("0000092103-12-000032", "2012-06-30", 434888104)]}}
        self.assertEqual(se.parents_filings("0000092103", "SOUTHERN CALIFORNIA EDISON Co", f, {"0000092103", "0000827052"}), {"0000092103-14-000032", "0000827052-26-000059"})

    def test_a_file_that_names_the_company_is_whole(self):
        f = facts("CMS ENERGY CORP", ("Revenues", CMS + "-26-000028", "2026-06-30", 1829000000))
        self.assertEqual(se.parents_filings(CMS, "CMS ENERGY CORP", f, self.listed), set())
        # the parent whose newest filing sits in its subsidiary's file is read there by the joint-filing rule, as before
        f = facts("NEXTERA ENERGY, INC.", ("Revenues", CMS + "-26-000001", "2026-06-30", 1.0))
        self.assertEqual(se.parents_filings(NEE, "NEXTERA ENERGY INC", f, self.listed), set())

    def test_a_name_written_another_way_loses_nothing_of_its_own(self):
        f = facts("THE AES CORPORATION", ("Revenues", AES + "-26-000010", "2026-09-30", 3.0), ("Revenues", "0001193125-10-000010", "2010-06-30", 2.0))
        self.assertEqual(se.parents_filings(AES, "AES CORP", f, self.listed), set())

    def test_the_run_asks_it_and_joins_nothing_more(self):
        with open(os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"), encoding="utf-8") as fh:
            src = fh.read()
        body = src[src.index("def run_fundamentals("):]
        self.assertLess(body.index("theirs = parents_filings("), body.index("frames.append(fundamentals_rows(cik, ticker, facts, retrieved))"))


if __name__ == "__main__":
    unittest.main()
