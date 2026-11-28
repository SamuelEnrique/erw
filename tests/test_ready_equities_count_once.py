"""Session 11416 (chain 770, part C): the ready branch of equities audit finding 2 (wip/ready-equities-count-once), for
Samuel's ruling, not for landing until he gives it.

A business listed twice in one segment is counted once: the consolidating company (Plains GP Holdings, SunocoCorp, CMS
Energy, Edison International, PG&E Corp) stays in the count; the listing it consolidates (Plains All American, Sunoco
LP, Consumers Energy, Southern California Edison, Pacific Gas and Electric) stays in the list, marked `counted_in`, and
out of the segment's count. The audit's finding 2 test is turned: each pair still files one revenue (the reason for the
mark), and the second count in each segment's 3-month revenue to 30 September 2026 is 0 once the marked listings are
left out of the sum. The site files are rebuilt at landing by the desk. No request, no table read."""
import importlib.util
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
D = os.path.join(ROOT, "site", "data", "equities")
TWICE = [("PAGP", "PAA"), ("SUNC", "SUN")]
WITH_ONE = [("CMS", "CMS-PB"), ("EIX", "SCE-PG"), ("PCG", "PCG-PE")]
SEGS = ("midstream_pipelines", "integrated_oil_gas", "refining", "regulated_utilities", "independent_power")


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *rel.split("/")))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


EP = load("warehouse/derived/equity_page_files.py", "equity_pages_ready_once")


def index():
    return json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))


def counts(idx, once):
    by = {c["ticker"]: c for c in idx["companies"]}
    out = {}
    for sid in SEGS:
        out[sid] = sum(1 for c in idx["companies"] if sid in c["segments"]
                       and not (once.get(c["ticker"]) and sid in by[once[c["ticker"]]]["segments"]))
    return out


def second_count(idx, once):
    """{segment: percent of its 3-month revenue to 30 September 2026 that is a second count of a pair}."""
    out = {}
    for sid in SEGS:
        q = {c["ticker"]: c["newest_filed"]["revenue"]["v"] for c in idx["companies"] if sid in c["segments"]
             and c.get("newest_filed") and c["newest_filed"]["period_end"] == "2026-09-30" and c["newest_filed"]["revenue"]
             and c["newest_filed"]["revenue"]["months"] == 3 and c["ticker"] not in once}
        twice = sum(q[b] for a, b in TWICE + WITH_ONE if a in q and b in q)
        out[sid] = round(twice / sum(q.values()) * 100, 1)
    return out


class CountedOnce(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.idx = index()
        cls.once = EP.counted_in(cls.idx["companies"])

    def test_the_five_listings_marked(self):
        self.assertEqual(self.once, {b: a for a, b in TWICE + WITH_ONE})

    def test_each_pair_files_one_revenue(self):
        # the audit's finding 2 test, kept: the reason for the mark
        def rev(tk):
            s = json.load(open(os.path.join(D, "series", f"{tk}.json"), encoding="utf-8"))
            i = {c: n for n, c in enumerate(s["quarterly_columns"])}
            return {(r[i["period_end"]], r[i["months"]]): r[i["revenue"]] for r in s["quarterly"] if r[i["revenue"]] is not None}
        for a, b in TWICE:
            ra, rb = rev(a), rev(b)
            both = set(ra) & set(rb)
            self.assertGreaterEqual(len(both), 6)
            self.assertTrue(all(ra[k] == rb[k] for k in both))

    def test_the_counts_before_and_after(self):
        self.assertEqual(counts(self.idx, {}), {"midstream_pipelines": 49, "integrated_oil_gas": 18, "refining": 18,
                                                "regulated_utilities": 112, "independent_power": 64})
        self.assertEqual(counts(self.idx, self.once), {"midstream_pipelines": 48, "integrated_oil_gas": 17, "refining": 17,
                                                       "regulated_utilities": 109, "independent_power": 63})

    def test_no_second_count_left(self):
        self.assertEqual(second_count(self.idx, {}), {"midstream_pipelines": 10.4, "integrated_oil_gas": 4.4, "refining": 4.4,
                                                      "regulated_utilities": 8.4, "independent_power": 6.3})
        self.assertEqual(set(second_count(self.idx, self.once).values()), {0.0})

    def test_the_builder_marks_and_counts(self):
        cs = [{"ticker": t, "segments": s} for t, s in (("PAGP", ["midstream_pipelines"]), ("PAA", ["midstream_pipelines"]),
                                                         ("SUN", ["refining"]))]
        self.assertEqual(EP.counted_in(cs), {"PAA": "PAGP"})   # SunocoCorp not listed: Sunoco LP counted


if __name__ == "__main__":
    idx = index()
    once = EP.counted_in(idx["companies"])
    print("counts before", counts(idx, {}), "\n       after", counts(idx, once))
    print("second count before", second_count(idx, {}), "\n             after", second_count(idx, once))
