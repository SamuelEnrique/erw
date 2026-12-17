"""Chain 925 (session 24115): runs/c925/build_table.py, the one table from the readers, with its coverage sheet.
No request, no write under warehouse/: each test builds into a temporary folder from chain 900's committed CSVs
(runs/c900/sec_pipe/), a made-up extract of two parents, and a made-up file in the layout of chain 900's PG&E table
(the stage labels and two values printed in runs/c900/pge_table.out; the address is not a real one)."""
import csv
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
HERE = os.path.join(ROOT, "runs", "c925")


def load():
    spec = importlib.util.spec_from_file_location("c925_build_table", os.path.join(HERE, "build_table.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def read(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]


class TestTable(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.out = os.path.join(self.tmp, "out")
        self.ext = os.path.join(self.tmp, "extract")
        os.makedirs(self.ext)
        man = [dict(slug="ppl", form="10-Q", kind="periodic", accession="0000000000-99-000001", filed="2099-08-01", period="2099-06-30",
                    doc_url="https://example.invalid/ppl-q.htm", status="200", bytes="1", sha256="x", fetched_utc="", n_named="3", n_with_figure="1"),
               dict(slug="mge", form="10-Q", kind="periodic", accession="0000000000-99-000002", filed="2099-08-02", period="2099-06-30",
                    doc_url="https://example.invalid/mge-q.htm", status="200", bytes="1", sha256="y", fetched_utc="", n_named="0", n_with_figure="0"),
               dict(slug="pge", form="8-K", kind="earnings", accession="0000000000-99-000003", filed="2099-08-03", period="2099-08-03",
                    doc_url="https://example.invalid/pcg-earningspresentation.htm", status="200", bytes="1", sha256="z", fetched_utc="",
                    n_named="1", n_with_figure="1")]
        with open(os.path.join(self.ext, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(man[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(man)
        with open(os.path.join(self.ext, "ppl.jsonl"), "w", encoding="utf-8") as f:
            f.write(json.dumps(dict(slug="ppl", form="10-Q", accession=man[0]["accession"], filed=man[0]["filed"], period=man[0]["period"],
                                    doc_url=man[0]["doc_url"], context="",
                                    sentence="PPL Electric's data center pipeline is approximately 35.3 GW in advanced stages of planning, including "
                                             "11.4 GW under signed electric service agreements and 8.5 GW under construction.")) + "\n")
        with open(os.path.join(self.ext, "pge.jsonl"), "w", encoding="utf-8") as f:
            f.write(json.dumps(dict(slug="pge", form="8-K", accession=man[2]["accession"], filed=man[2]["filed"], period=man[2]["period"],
                                    doc_url=man[2]["doc_url"], context="", sentence="Data center pipeline of 10 GW in applications.")) + "\n")
        self.pge = os.path.join(self.tmp, "pge_data_center_pipeline.csv")
        rows = [dict(stage=st, as_of=d, as_of_label=lab, mw=v, deck_filed="2099-10-22", source_url="https://example.invalid/pcg-earningspresentation.htm",
                     x_note="", x_words=f"{st} {w}")
                for st, v, w in (("Total", "12870", "12,710 12,870"), ("Application & Preliminary Engineering", "8350", "8,200 8,350"),
                                 ("Final Engineering", "3880", "3,880 3,880"), ("Interconnection Construction Agreement", "400", "490 400"),
                                 ("Construction", "240", "140 240"))
                for d, lab in (("2099-09-30", "Sept 2099"),)]
        with open(self.pge, "w", newline="", encoding="utf-8") as f:
            f.write("# a test file in the layout of chain 900's table\n")
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_main(self, *args):
        m = load()
        old = sys.argv
        sys.argv = ["build_table.py", "--dir", self.ext, "--out", self.out] + list(args)
        try:
            m.main()
        finally:
            sys.argv = old
        return (read(os.path.join(self.out, "large_load_utility_filings.csv")), read(os.path.join(self.out, "coverage.csv")),
                read(os.path.join(self.out, "not_taken.csv")))

    def test_readers_together(self):
        t, cov, nt = self.run_main("--pge", self.pge)
        by = lambda s: [r for r in t if r["x_slug"] == s]
        # chain 900's three readers: 179 rows as on 15 December (FirstEnergy's totals and Exelon's percent left out); 176 since
        # session 26023 (mend 133, C940-304): FirstEnergy's three earlier values its decks compare with are left out
        self.assertEqual(len(by("exelon")) + len(by("firstenergy")) + len(by("northwestern")), 176)
        # the generic reader: PPL's three stages, one row each, never a sum
        self.assertEqual(sorted((r["mw"], r["status"]) for r in by("ppl")),
                         [("11400", "under agreement"), ("35300", "asked"), ("8500", "under agreement")])
        # MGE read, nothing named: one row saying so
        self.assertEqual([(r["status"], r["mw"]) for r in by("mge")], [("none named", "")])
        # PG&E: chain 900's table, Total left out; since session 26023 (mend 119) the slide's generic row is kept because
        # the table gives no 10,000 for that deck (a figure the table gives, or one continuing the figure before it, is not)
        self.assertEqual(sorted((r["mw"], r["status"], r["x_stage_words"]) for r in by("pge")),
                         [("10000", "asked", "applications"), ("240", "under agreement", "Construction"), ("3880", "in study", "Final Engineering"),
                          ("400", "under agreement", "Interconnection Construction Agreement"),
                          ("8350", "asked", "Application & Preliminary Engineering")])
        self.assertTrue(all(r["x_found_again"] == "yes" for r in by("pge")))
        self.assertIn("12870 MW (Total)", {r["figure"] for r in nt})
        c = {r["slug"]: r for r in cov}
        self.assertEqual((c["ppl"]["state"], c["mge"]["state"], c["pge"]["state"], c["duke"]["state"]), ("rows", "none named", "rows", "not read"))
        self.assertEqual(int(c["ppl"]["rows"]), 3)
        # no column of the table is a sum: every mw is a figure some filing printed
        self.assertTrue(all(r["x_value_as_written"] for r in t if r["status"] != "none named"))
        self.assertEqual(len({r["event_id"] for r in t}), len(t))
        # session 24119: FirstEnergy's company-wide column ("FE") is not a state
        self.assertEqual({r["x_state"] for r in by("firstenergy")} - {""}, {"OH", "PA", "MD", "WV", "NJ"})
        self.assertIn("FirstEnergy Corp", {r["parties"] for r in by("firstenergy")})

    def test_index_not_answered_is_failed(self):
        # session 26023 (mend 134, C940-314): Tampa Electric's 8-K of 1 February 2024, whose index answered 502, was counted
        # as no failed document; an index not answered is a filing none of whose documents was read
        man = os.path.join(self.ext, "manifest.csv")
        with open(man, "a", newline="", encoding="utf-8") as f:
            f.write("mge,8-K,index,0000000000-99-000004,2099-08-04,2099-08-04,https://example.invalid/mge/index.json,502,232,,,,\n")
        t, cov, nt = self.run_main("--pge", self.pge)
        c = {r["slug"]: r for r in cov}
        self.assertEqual((c["mge"]["documents_read"], c["mge"]["documents_failed"]), ("1", "1"))
        self.assertEqual(c["ppl"]["documents_failed"], "0")

    def test_without_pge_table(self):
        t, cov, nt = self.run_main("--pge", os.path.join(self.tmp, "absent.csv"))
        pg = [r for r in t if r["x_slug"] == "pge"]
        self.assertEqual([(r["mw"], r["status"]) for r in pg], [("10000", "asked")])  # the generic reader's, when the table is absent
        c = {r["slug"]: r for r in cov}
        self.assertIn("not on this machine", c["pge"]["chain900_reader"])


class TestPartD(unittest.TestCase):
    def test_states_ranked_by_one_figure_never_a_sum(self):
        spec = importlib.util.spec_from_file_location("c925_part_d", os.path.join(HERE, "part_d_states.py"))
        d = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(d)
        row = lambda st, mw, **k: dict(dict(status="asked", mw=mw, x_state=st, x_whose="the company's", x_load_kind="data centers"), **k)
        ranked = d.rank([row("OH", "600"), row("OH", "600"), row("PA", "1000"), row("TX", "5000", x_load_kind="not data centers (x)"),
                         row("VA", "9000", x_whose="another body's, by the sentence: PJM forecasts"), row("GA", "", status="none named"),
                         row("", "7000"), row("FE", "19070")])  # "FE": FirstEnergy's deck's company-wide column, not a state
        self.assertEqual([(st, r["mw"]) for st, r in ranked], [("PA", "1000"), ("OH", "600")])  # 600 twice is not 1,200


if __name__ == "__main__":
    unittest.main()
