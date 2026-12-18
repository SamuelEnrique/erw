"""Chain 940 (session 26011): runs/c925/sec_fetch.py's kind "event" (an 8-K under Item 8.01, Part B's second work list
read with --worklist): the 8-K's own body and its exhibit 99, never the underwriting agreement, indenture or opinion of
a debt offering. A client that serves fixed bytes; no request. The fixtures are made-up text written for the test."""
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
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_sec_fetch_c940", os.path.join(C925, "sec_fetch.py"))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

BODY = b"<html><body><p>Item 8.01 Other Events. On May 1, 2099, the company issued a press release, attached as Exhibit 99.1.</p></body></html>"
EX99 = b"<html><body><p>The company signed an electric service agreement for 900 MW of data center load.</p></body></html>"


class Resp:
    def __init__(self, status, content):
        self.status_code, self.content = status, content

    def json(self):
        return json.loads(self.content)


class Client:
    def __init__(self, pages):
        self.pages, self.n, self.asked = pages, 0, []

    def get(self, url):
        self.n += 1
        self.asked.append(url)
        return Resp(200, self.pages[url]) if url in self.pages else Resp(404, b"")


class TestEvent(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        F.RAW, F.EXTRACT = os.path.join(self.tmp, "raw"), os.path.join(self.tmp, "extract")
        base = "https://www.sec.gov/Archives/edgar/data/1/000000000099000009"
        self.base = base
        wl = os.path.join(self.tmp, "worklist_b.csv")
        with open(wl, "w", newline="", encoding="utf-8") as f:
            f.write("# a second work list\n")
            w = csv.DictWriter(f, fieldnames=["slug", "cik", "sec_name", "form", "kind", "accession", "filed", "period", "primary_doc", "items", "url"])
            w.writeheader()
            w.writerow(dict(slug="testco", cik="1", sec_name="TEST CO", form="8-K", kind="event", accession="0000000000-99-000009",
                            filed="2099-05-01", period="2099-05-01", primary_doc="k801.htm", items="8.01,9.01", url=base + "/k801.htm"))
        self.wl = wl
        idx = json.dumps({"directory": {"item": [{"name": "k801.htm"}, {"name": "ex991.htm"}, {"name": "ex11underwriting.htm"},
                                                 {"name": "ex41indenture.htm"}, {"name": "ex51opinion.htm"}, {"name": "R1.htm"}]}}).encode()
        self.fc = Client({base + "/index.json": idx, base + "/k801.htm": BODY, base + "/ex991.htm": EX99})
        F.client = lambda: self.fc
        F.worklist.__defaults__  # the second list is read through worklist(slugs, path)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_event_reads_body_and_exhibit_99_only(self):
        old = sys.argv
        sys.argv = ["sec_fetch.py", "--worklist", self.wl]
        try:
            F.main()
        finally:
            sys.argv = old
        self.assertEqual(self.fc.asked, [self.base + "/index.json", self.base + "/k801.htm", self.base + "/ex991.htm"])
        lines = [json.loads(x) for x in open(os.path.join(F.EXTRACT, "testco.jsonl"), encoding="utf-8")]
        self.assertEqual([x["doc_url"].rsplit("/", 1)[-1] for x in lines], ["ex991.htm"])


if __name__ == "__main__":
    unittest.main()
