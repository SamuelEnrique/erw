"""Chain 925 (session 24103): runs/c925/sec_fetch.py and textutil.py, with a client that serves fixed bytes. No request.
The fixtures are made-up text written for the test; none is a figure of the dataset."""
import csv
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")


def load(name):
    sys.path.insert(0, C925)
    spec = importlib.util.spec_from_file_location(f"c925_{name}", os.path.join(C925, f"{name}.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


TEN_Q = b"""<html><body><p>Results of operations were as expected.</p>
<p>Potential Large Load Growth In May 2099, we entered into a non-binding memorandum of understanding with a data center
developer. The developer is seeking an initial load demand of 125 MW starting in 2101, with a pathway to expand to 500 MW
by 2104. We paused negotiations.</p><p>Our new gas plant is 300 MW.</p></body></html>"""
EX99 = b"""<html><body><table><tr><td>Data center pipeline</td><td>12.5 GW</td></tr></table>
<p>We have signed electric service agreements for 2,400 MW of data center load.</p></body></html>"""


class FakeResponse:
    def __init__(self, status, content):
        self.status_code, self.content = status, content

    def json(self):
        return json.loads(self.content)


class FakeClient:
    def __init__(self, pages):
        self.pages, self.n, self.asked = pages, 0, []

    def get(self, url):
        self.n += 1
        self.asked.append(url)
        return FakeResponse(200, self.pages[url]) if url in self.pages else FakeResponse(404, b"")


class TestText(unittest.TestCase):
    def setUp(self):
        self.t = load("textutil")

    def test_block_ends_split_sentences(self):
        text = self.t.text_of(EX99)
        self.assertIn("Data center pipeline", text.split("\n")[0])
        self.assertNotIn("<", text)

    def test_context_sentence_carries_the_key(self):
        figs, named = self.t.large_load_sentences(self.t.text_of(TEN_Q))
        s = [f["sentence"] for f in figs]
        self.assertEqual(len(figs), 1, s)  # the gas plant's 300 MW is in a paragraph that names no load
        self.assertIn("125 MW starting in 2101", s[0])
        self.assertIn("data center", figs[0]["context"])
        self.assertGreaterEqual(named, 1)

    def test_figure_forms(self):
        F = self.t.FIG
        self.assertEqual([m.group(1) for m in F.finditer("about 1,100 megawatts, 6+ GW, 0.8 GWs and $5 MW")], ["1,100", "6", "0.8"])

    def test_long_flattened_table_is_cut(self):
        s = self.t.sentences("word " * 600)
        self.assertTrue(all(len(x) <= 1200 for x in s))


class TestFetch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.f = load("sec_fetch")
        self.f.RAW = os.path.join(self.tmp, "raw")
        self.f.EXTRACT = os.path.join(self.tmp, "extract")
        base = "https://www.sec.gov/Archives/edgar/data/1/000000000099000001"
        base8 = "https://www.sec.gov/Archives/edgar/data/1/000000000099000002"
        self.wl = [dict(slug="testco", cik="1", sec_name="TEST CO", form="10-Q", kind="periodic", accession="0000000000-99-000001",
                        filed="2099-08-01", period="2099-06-30", primary_doc="q.htm", items="", url=base + "/q.htm"),
                   dict(slug="testco", cik="1", sec_name="TEST CO", form="8-K", kind="earnings", accession="0000000000-99-000002",
                        filed="2099-08-02", period="2099-08-02", primary_doc="k.htm", items="2.02,9.01", url=base8 + "/k.htm")]
        idx = json.dumps({"directory": {"item": [{"name": "k.htm"}, {"name": "ex991.htm"}, {"name": "R1.htm"}]}}).encode()
        self.fc = FakeClient({base + "/q.htm": TEN_Q, base8 + "/index.json": idx, base8 + "/ex991.htm": EX99})
        self.f.client = lambda: self.fc
        self.f.worklist = lambda slugs: self.wl

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_main(self, *args):
        old = sys.argv
        sys.argv = ["sec_fetch.py", *args]
        try:
            self.f.main()
        finally:
            sys.argv = old

    def test_run_then_resume_then_from_raw(self):
        self.run_main()
        self.assertEqual(self.fc.n, 3)  # the 10-Q, the 8-K's index, its exhibit 99; never the 8-K's own page or R1
        rows = list(csv.DictReader(open(os.path.join(self.f.EXTRACT, "manifest.csv"), encoding="utf-8")))
        self.assertEqual(len(rows), 3)
        lines = [json.loads(x) for x in open(os.path.join(self.f.EXTRACT, "testco.jsonl"), encoding="utf-8")]
        self.assertEqual(len(lines), 3)  # 125 MW (by its context), the 12.5 GW cell, the 2,400 MW sentence
        self.assertTrue(all(len(r["sha256"]) == 64 for r in rows if r["kind"] != "index"))
        self.run_main()  # a second run asks nothing
        self.assertEqual(self.fc.n, 3)
        self.assertEqual(len(open(os.path.join(self.f.EXTRACT, "testco.jsonl"), encoding="utf-8").readlines()), 3)
        self.f.client = lambda: (_ for _ in ()).throw(AssertionError("no client from the kept text"))
        self.run_main("--from-raw")
        self.assertEqual(len(open(os.path.join(self.f.EXTRACT, "testco.jsonl"), encoding="utf-8").readlines()), 3)
        # the reader's rows are found again in the kept text by verify_rows.py
        rows = load("large_load_rows")
        recs = [json.loads(x) for x in open(os.path.join(self.f.EXTRACT, "testco.jsonl"), encoding="utf-8")]
        out = [r for rec in recs for r in rows.rows_of(rec, {}, {}, {})[0]]
        self.assertEqual(sorted(r["x_value_as_written"] for r in out), ["12.5", "125", "2,400", "500"])
        t = os.path.join(self.tmp, "t.csv")
        with open(t, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=rows.COLS, extrasaction="ignore")
            w.writeheader()
            w.writerows(out)
        v = load("verify_rows")
        old = sys.argv
        sys.argv = ["verify_rows.py", t, "--raw", self.f.RAW]
        try:
            with self.assertRaises(SystemExit) as e:
                v.main()
        finally:
            sys.argv = old
        self.assertEqual(e.exception.code, 0)


    def test_item_701_slides_named_as_the_filer_likes(self):
        # session 24117: an Item 7.01 filing's slides may have any name ("a112026november.htm"); all but the cover is read
        base = "https://www.sec.gov/Archives/edgar/data/1/000000000099000003"
        self.wl = [dict(slug="testco", cik="1", sec_name="TEST CO", form="8-K", kind="fd", accession="0000000000-99-000003",
                        filed="2099-11-10", period="2099-11-10", primary_doc="cover.htm", items="7.01,9.01", url=base + "/cover.htm")]
        idx = json.dumps({"directory": {"item": [{"name": "cover.htm"}, {"name": "a11november.htm"}, {"name": "0000000000-99-000003-index.htm"},
                                                 {"name": "R1.htm"}, {"name": "logo.jpg"}]}}).encode()
        self.fc = FakeClient({base + "/index.json": idx, base + "/a11november.htm": EX99})
        self.run_main()
        self.assertEqual(self.fc.asked, [base + "/index.json", base + "/a11november.htm"])
        lines = [json.loads(x) for x in open(os.path.join(self.f.EXTRACT, "testco.jsonl"), encoding="utf-8")]
        self.assertEqual(len(lines), 2)


    def test_five_refusals_stop_the_run(self):
        # session 24118: a run whose every answer is refused stops after five, with what it has written kept
        base = "https://www.sec.gov/Archives/edgar/data/1/0000000000990001"
        self.wl = [dict(slug="testco", cik="1", sec_name="TEST CO", form="10-Q", kind="periodic", accession=f"0000000000-99-0001{i:02d}",
                        filed=f"2099-0{1 + i % 9}-01", period="", primary_doc="q.htm", items="", url=f"{base}{i:02d}/q.htm") for i in range(8)]
        self.fc = FakeClient({})
        with self.assertRaises(SystemExit):
            self.run_main()
        self.assertEqual(self.fc.n, 5)
        rows = list(csv.DictReader(open(os.path.join(self.f.EXTRACT, "manifest.csv"), encoding="utf-8")))
        self.assertEqual(len(rows), 5)

    def test_an_unreadable_pdf_is_listed(self):
        base = "https://www.sec.gov/Archives/edgar/data/1/000000000099000004"
        self.wl = [dict(slug="testco", cik="1", sec_name="TEST CO", form="8-K", kind="earnings", accession="0000000000-99-000004",
                        filed="2099-08-04", period="", primary_doc="k.htm", items="2.02", url=base + "/k.htm")]
        idx = json.dumps({"directory": {"item": [{"name": "k.htm"}, {"name": "ex99-slides.pdf"}]}}).encode()
        self.fc = FakeClient({base + "/index.json": idx, base + "/ex99-slides.pdf": b"not a pdf"})
        self.run_main()
        rows = {r["doc_url"]: r for r in csv.DictReader(open(os.path.join(self.f.EXTRACT, "manifest.csv"), encoding="utf-8"))}
        self.assertEqual(rows[base + "/ex99-slides.pdf"]["status"], "unreadable")


if __name__ == "__main__":
    unittest.main()
