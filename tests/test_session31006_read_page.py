"""Chain 975 (session 31003): the page reader reads SEC's list of filings and shows a page's links. No network."""
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import read_page as RP  # noqa: E402


class Reader(unittest.TestCase):
    def test_a_font_with_no_letters_is_read_by_its_glyph_numbers(self):
        said = "the limit of the plant shall stand and " * 20
        coded = "".join(f"(cid:{ord(c) - 29})" for c in said)
        self.assertEqual(RP.glyphs(coded), said)
        self.assertEqual(RP.glyphs("(cid:200)(cid:201)" * 200), "(cid:200)(cid:201)" * 200)
        self.assertEqual(RP.glyphs("plain words"), "plain words")

    def test_a_list_of_filings_is_one_line_a_filing(self):
        d = {"cik": "0000012345", "name": "Alpha Energy", "tickers": [], "formerNames": [{"name": "Beta"}], "sicDescription": "x",
             "filings": {"recent": {"filingDate": ["2026-03-26"], "form": ["D"], "items": [""], "primaryDocDescription": [""],
                                    "accessionNumber": ["0000012345-26-000001"], "primaryDocument": ["primary_doc.xml"]}}}
        got = RP.json_text(json.dumps(d).encode())
        self.assertIn("former names: Beta", got)
        self.assertIn("2026-03-26 | D |  |  | https://www.sec.gov/Archives/edgar/data/12345/000001234526000001/primary_doc.xml", got)

    def test_other_json_is_its_own_text(self):
        self.assertIn("a value", RP.json_text(b'{"k": "a value"}'))

    def test_a_csv_file_reads_as_one_line_a_row(self):
        self.assertEqual(RP.csv_text(b'\xef\xbb\xbfRIN Year,Quantity\r\n2026,"1,290"\r\n,\r\n'), "RIN Year | Quantity\n2026 | 1,290")

    def test_links_are_absolute_and_once(self):
        got = RP.links_of(b'<p><a class="x" href="/a?b=1&amp;c=2">The <b>first</b></a> <a href="/a?b=1&amp;c=2">again</a><a href="mailto:x">m</a></p>', "https://example.com/z")
        self.assertEqual(got, [["The first", "https://example.com/a?b=1&c=2"]])


if __name__ == "__main__":
    unittest.main()
