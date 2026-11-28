"""Session 11416 (chain 770, part C): the ready branch of equities audit finding 1 (wip/ready-equities-subsidiary-out),
for Samuel's ruling, not for landing until he gives it.

The page builder (warehouse/derived/equity_page_files.py parents_rows) leaves out of the rows of a company listed only
by a preferred share every filing submitted under another listed company's SEC number (the accession's first ten
digits): a joint filing's facts without the legal-entity axis are the submitting parent's consolidated statements (the
data machine's answer to request 65). On the page files held today: Consumers Energy (CMS-PB) loses its one filing,
CMS Energy's of 30 September 2026; Pacific Gas and Electric (PCG-PE) its one, PG&E Corp's; Southern California Edison
(SCE-PG) its two of 2026, Edison International's, and its newest period becomes 30 June 2014. The site files are
rebuilt at landing by the desk (the warehouse tables are the data machine's). No request, no table read: the page
files and made-up rows."""
import importlib.util
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
D = os.path.join(ROOT, "site", "data", "equities")
PAIRS = [("CMS", "CMS-PB"), ("EIX", "SCE-PG"), ("PCG", "PCG-PE")]


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *rel.split("/")))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


EP = load("warehouse/derived/equity_page_files.py", "equity_pages_ready_sub")


def page_rows():
    idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
    qs = {}
    for c in idx["companies"]:
        s = json.load(open(os.path.join(D, c["file"]), encoding="utf-8"))
        assert s["quarterly_columns"] == EP.QCOLS
        qs[c["ticker"].upper()] = s["quarterly"]
    return idx, qs


def after(idx, qs):
    """The accessions left out, and {ticker: newest_filed} of the three subsidiaries once they are."""
    ciks = {c["ticker"].upper(): c["cik"] for c in idx["companies"]}
    out = EP.parents_rows(qs, {t: t for t in qs}, ciks)
    i = EP.QCOLS.index("accession")
    return out, {t: EP.newest_filed([r for r in qs[t] if r[i] not in out.get(t, set())]) for _, t in PAIRS}


class TheParentsFiguresLeftOut(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.idx, cls.qs = page_rows()
        cls.out, cls.new = after(cls.idx, cls.qs)

    def test_four_filings_of_three_subsidiaries_only(self):
        self.assertEqual({k: len(v) for k, v in self.out.items()}, {"CMS-PB": 1, "PCG-PE": 1, "SCE-PG": 2})

    def test_the_parent_keeps_its_figures(self):
        for parent, _ in PAIRS:
            self.assertNotIn(parent, self.out)

    def test_no_parents_figures_remain(self):
        # the audit's finding 1 test, turned: no subsidiary row now shares a filing or a 2026 share count with its parent
        i_acc, i_sh = EP.QCOLS.index("accession"), EP.QCOLS.index("shares_outstanding")
        for parent, child in PAIRS:
            kept = [r for r in self.qs[child] if r[i_acc] not in self.out[child]]
            p_acc = {r[i_acc] for r in self.qs[parent]}
            p_sh = {r[i_sh] for r in self.qs[parent] if r[i_sh]}
            self.assertFalse({r[i_acc] for r in kept} & p_acc, child)
            self.assertFalse({r[i_sh] for r in kept if r[0] and r[1] >= "2026"} & p_sh, child)

    def test_the_newest_own_period(self):
        self.assertIsNone(self.new["CMS-PB"])
        self.assertIsNone(self.new["PCG-PE"])
        self.assertEqual(self.new["SCE-PG"]["period_end"], "2014-06-30")

    def test_made_up_rows(self):
        row = ["2026-07-01", "2026-09-30", 3, 2026, "Q3", "10-Q", "2026-11-01", 5, 1, None, None, 9, "0000000001-26-000001", "u"]
        agent = list(row)
        agent[EP.QCOLS.index("accession")] = "0001193125-26-000002"
        t = {"AAA": "AAA", "AAA-PB": "AAA-PB", "BBB": "BBB"}
        c = {"AAA": "1", "AAA-PB": "2", "BBB": "3"}
        out = EP.parents_rows({"AAA": [row], "AAA-PB": [list(row), agent], "BBB": [list(row)]}, t, c)
        self.assertEqual(out, {"AAA-PB": {"0000000001-26-000001"}})   # the common listing BBB and the agent's filing kept

    def test_company_files_leave_it_out_and_say_why(self):
        u = pd.DataFrame([{"entity_id": f"sec:{c}", "ticker": t, "cik": c, "name": t, "exchange": "NYSE", "sic": "4911",
                           "sic_label": "x", "segments": "regulated_utilities", "segments_note": "", "directory_id": ""}
                          for c, t in (("0000000001", "AAA"), ("0000000002", "AAA-PB"))])
        rows = []
        for ent in ("sec:0000000001", "sec:0000000002"):
            for var, v, m in (("revenue_3m_usd", "50", "3"), ("net_income_3m_usd", "7", "3"), ("shares_outstanding", "9", "")):
                rows.append({"entity": ent, "variable": var, "ts_utc": "2026-09-30T00:00:00Z", "value": v, "vintage": "2026-11-01T00:00:00Z",
                             "x_period_start": "2026-07-01" if m else "", "x_months": m, "x_fy": "2026", "x_fp": "Q3", "x_form": "10-Q",
                             "x_accession": "0000000001-26-000032", "x_concept": "us-gaap:X", "source_url": "u"})
            rows.append({"entity": ent, "variable": "revenue_3m_usd", "ts_utc": "2026-06-30T00:00:00Z", "value": "20" if ent.endswith("2") else "40",
                         "vintage": "2026-08-01T00:00:00Z", "x_period_start": "2026-04-01", "x_months": "3", "x_fy": "2026", "x_fp": "Q2",
                         "x_form": "10-Q", "x_accession": f"{ent[4:]}-26-000020", "x_concept": "us-gaap:X", "source_url": "u"})
        companies, files = EP.company_files("2026-11-28T00:00:00Z", u, pd.DataFrame(rows))
        c = {x["ticker"]: x for x in companies}
        self.assertEqual(c["AAA"]["newest_filed"]["period_end"], "2026-09-30")
        self.assertEqual(c["AAA-PB"]["newest_filed"]["period_end"], "2026-06-30")
        self.assertEqual(c["AAA-PB"]["newest_filed"]["revenue"]["v"], 20)
        self.assertIn("parent's consolidated figures", c["AAA-PB"]["fundamentals_why"])
        self.assertNotIn("0000000001-26-000032", [r[EP.QCOLS.index("accession")] for r in files["series/AAA-PB.json"]["quarterly"]])


if __name__ == "__main__":
    idx, qs = page_rows()
    out, new = after(idx, qs)
    for parent, child in PAIRS:
        before = next(c for c in idx["companies"] if c["ticker"] == child)["newest_filed"]
        print(child, "before:", json.dumps(before), "\n   after:", json.dumps(new[child]), "\n   left out:", sorted(out.get(child, [])))
