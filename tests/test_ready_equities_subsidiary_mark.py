"""Session 11416 (chain 770, part C): the ready branch of equities audit finding 1, the choice that marks
(wip/ready-equities-subsidiary-mark), for Samuel's ruling, not for landing until he gives it. Only one of this branch
and wip/ready-equities-subsidiary-out lands.

A company listed only by a preferred share keeps every row; its note (the page's "(note)" beside it and the paragraph
over its filed figures) names the periods of each filing submitted under another listed company's SEC number, whose
figures are the parent's consolidated statements. On the page files held today: Consumers Energy (CMS-PB) and Pacific
Gas and Electric (PCG-PE) marked at 30 September 2026, Southern California Edison (SCE-PG) at 30 September and 30 June
2026; no figure moves, 3 notes are added. The site files are rebuilt at landing by the desk. No request, no table read."""
import importlib.util
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
D = os.path.join(ROOT, "site", "data", "equities")


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *rel.split("/")))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


EP = load("warehouse/derived/equity_page_files.py", "equity_pages_ready_mark")


class TheParentsFiguresMarked(unittest.TestCase):
    def test_on_the_page_files(self):
        idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
        qs = {c["ticker"].upper(): json.load(open(os.path.join(D, c["file"]), encoding="utf-8"))["quarterly"] for c in idx["companies"]}
        out = EP.parents_rows(qs, {t: t for t in qs}, {c["ticker"].upper(): c["cik"] for c in idx["companies"]})
        self.assertEqual({k: len(v) for k, v in out.items()}, {"CMS-PB": 1, "PCG-PE": 1, "SCE-PG": 2})

    def test_rows_kept_and_the_note_names_the_period(self):
        u = pd.DataFrame([{"entity_id": f"sec:{c}", "ticker": t, "cik": c, "name": t, "exchange": "NYSE", "sic": "4911",
                           "sic_label": "x", "segments": "regulated_utilities", "segments_note": "", "directory_id": ""}
                          for c, t in (("0000000001", "AAA"), ("0000000002", "AAA-PB"))])
        rows = []
        for ent in ("sec:0000000001", "sec:0000000002"):
            rows.append({"entity": ent, "variable": "revenue_3m_usd", "ts_utc": "2026-09-30T00:00:00Z", "value": "50",
                         "vintage": "2026-11-01T00:00:00Z", "x_period_start": "2026-07-01", "x_months": "3", "x_fy": "2026",
                         "x_fp": "Q3", "x_form": "10-Q", "x_accession": "0000000001-26-000032", "x_concept": "us-gaap:X",
                         "source_url": "u"})
        companies, files = EP.company_files("2026-11-28T00:00:00Z", u, pd.DataFrame(rows))
        c = {x["ticker"]: x for x in companies}
        self.assertEqual(c["AAA-PB"]["newest_filed"]["revenue"]["v"], 50)   # no figure moves
        self.assertIn("the periods to 2026-09-30", c["AAA-PB"]["fundamentals_why"])
        self.assertIn("parent's consolidated statements", files["series/AAA-PB.json"]["fundamentals_why"])


if __name__ == "__main__":
    unittest.main()
