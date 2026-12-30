"""Chain 997, session 41201: the page reader keeps a crawl delay that stands above the first user-agent line, asks no host
of the closed list, and looks for a new host's terms of use before it opens a page there. No network: every answer is made here."""
import csv
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import read_page as RP  # noqa: E402

PAGE = "<html><body><p>" + "The plant is rated at forty megawatts and stands in the county. " * 20 + "</p></body></html>"


def terms(words):
    return "<html><body><h1>Terms</h1><p>" + "You may read this site for your own use and nothing else. " * 20 + words + "</p></body></html>"


class Web:
    """A web of made pages: {address: (status, headers, text)}; what is asked is written down with the time waited."""

    def __init__(self, pages):
        self.pages, self.asked = pages, []

    def __call__(self, url, headers=None, timeout=0, max_bytes=0):
        self.asked.append(url)
        status, head, text = self.pages.get(url, (404, {}, ""))
        return status, {"content-type": "text/html", **head}, text.encode(), False


class Reader(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        store, gap = RP.STORE, RP.pg.HOST_GAP
        self.addCleanup(lambda: (setattr(RP, "STORE", store), setattr(RP.pg, "HOST_GAP", gap)))
        RP.STORE, RP.pg.HOST_GAP = tmp.name, 0.0

    def test_a_delay_above_the_first_agent_line_is_kept(self):
        rules, delay = RP.pg.robots_rules("Crawl-delay: 10\nUser-agent: *\nDisallow: /a/\n")
        self.assertEqual((rules, delay), ([[False, "/a/"]], 10.0))
        self.assertEqual(RP.pg.robots_rules("Crawl-delay: 10\nUser-agent: Bing\nDisallow: /\n"), ([], 10.0))
        self.assertEqual(RP.pg.robots_rules("Crawl-delay: 10\nUser-agent: *\nCrawl-delay: 4\n")[1], 10.0)
        self.assertIsNone(RP.pg.robots_rules("User-agent: Bing\nCrawl-delay: 10\n")[1])      # another's delay is not ours
        self.assertEqual(RP.pg.robots_rules("User-agent: *\nCrawl-delay: 4\nDisallow: /x\n"), ([[False, "/x"]], 4.0))

    def test_the_reader_waits_that_delay_and_refuses_one_too_long(self):
        waits, ask = [], RP.ask
        self.addCleanup(lambda: setattr(RP, "ask", ask))
        RP.ask = lambda url, gap=0, get=None: (waits.append((url.rsplit("/", 1)[1], gap)), get(url))[1]
        web = Web({"https://a.example/robots.txt": (200, {}, "Crawl-delay: 7\nUser-agent: *\nDisallow:\n"), "https://a.example/p": (200, {}, PAGE)})
        self.assertTrue(RP.read("https://a.example/p", get=web)["ok"])
        self.assertIn(("p", 7.0), waits)
        slow = Web({"https://b.example/robots.txt": (200, {}, "Crawl-delay: 120\nUser-agent: *\nDisallow:\n"), "https://b.example/p": (200, {}, PAGE)})
        self.assertIn("asks for 120 seconds", RP.read("https://b.example/p", get=slow)["why"])
        self.assertEqual(slow.asked, ["https://b.example/robots.txt"])

    def test_a_closed_host_is_asked_for_nothing(self):
        web = Web({})
        for u in ("https://quaise.com/news", "https://www.quaise.com/news", "https://anyname.substack.com/p/x", "https://www.globenewswire.com/a", "https://news.duke-energy.com/r"):
            rec = RP.read(u, get=web)
            self.assertFalse(rec["ok"], u)
            self.assertIn("closed_hosts.csv", rec["why"] if "need permission" not in rec["why"] else "closed_hosts.csv")
        self.assertEqual(web.asked, [])
        self.assertEqual(RP.never("https://notquaise.com/a"), "")            # a name that only ends alike is another host
        self.assertEqual(RP.never("https://www.sec.gov/Archives/a.htm"), "")
        self.assertEqual(RP.never("https://www.ercot.com/a"), "")            # judged open

    def test_a_page_kept_from_before_is_not_given_once_its_host_is_closed(self):
        import json
        u = "https://www.quaise.com/old"
        with open(os.path.join(RP.STORE, RP.key_of(u) + ".json"), "w") as f:
            json.dump({"url": u, "final_url": u, "day": "2026-12-22", "status": 200, "ok": True, "why": "", "text": "old words", "vendor": "", "sha256": ""}, f)
        rec = RP.read(u, get=Web({}))
        self.assertEqual((rec["ok"], rec["text"]), (False, ""))

    def test_a_redirect_to_a_closed_host_stops_there(self):
        web = Web({"https://a.example/p": (302, {"location": "https://www.quaise.com/p"}, "")})
        self.assertIn("quaise.com is closed", RP.read("https://a.example/p", get=web)["why"])
        self.assertFalse(any("quaise" in u for u in web.asked))

    def test_a_new_host_whose_terms_bar_robots_is_not_opened(self):
        web = Web({"https://a.example/": (200, {}, '<html><body>Home of the plant. <a href="/legal/terms">Terms of use</a></body></html>'),
                   "https://a.example/legal/terms": (200, {}, terms("You may not use any robot, spider or scraper to read this site.")),
                   "https://a.example/p": (200, {}, PAGE)})
        rec = RP.read("https://a.example/p", get=web)
        self.assertFalse(rec["ok"])
        self.assertIn("any robot, spider or scraper", rec["why"])
        self.assertNotIn("https://a.example/p", web.asked)
        n = len(web.asked)
        RP.read("https://a.example/q", get=web)
        self.assertEqual(len(web.asked), n)                                   # the terms are kept: nothing is asked again

    def test_a_new_host_with_plain_terms_or_none_is_read_and_says_which(self):
        plain = Web({"https://a.example/": (200, {}, '<html><body>Home. <a href="/terms">Terms</a></body></html>'), "https://a.example/terms": (200, {}, terms("")), "https://a.example/p": (200, {}, PAGE)})
        rec = RP.read("https://a.example/p", get=plain)
        self.assertEqual((rec["ok"], rec["terms"]), (True, "read, no word on automated readers"))
        none = Web({"https://b.example/": (200, {}, "<html><body>Home.</body></html>"), "https://b.example/p": (200, {}, PAGE)})
        rec = RP.read("https://b.example/p", get=none)
        self.assertEqual((rec["ok"], rec["terms"]), (True, "NO TERMS FOUND"))
        self.assertLessEqual(len(none.asked), 7)                              # robots file, front page, four usual addresses, the page

    def test_a_page_that_leads_to_another_host_has_that_host_s_terms_looked_for(self):
        web = Web({"https://a.example/p": (301, {"location": "https://b.example/p"}, ""), "https://b.example/terms": (200, {}, terms("No scraping.")), "https://b.example/p": (200, {}, PAGE)})
        self.assertIn("leads to b.example", RP.read("https://a.example/p", get=web)["why"])
        self.assertNotIn("https://b.example/p", web.asked)

    def test_a_government_host_is_not_looked_up(self):
        web = Web({"https://www.agency.gov/p": (200, {}, PAGE)})
        self.assertTrue(RP.read("https://www.agency.gov/p", get=web)["ok"])
        self.assertEqual(web.asked, ["https://www.agency.gov/robots.txt", "https://www.agency.gov/p"])

    def test_a_us_name_anyone_can_register_is_looked_up(self):
        self.assertTrue(RP.PUBLIC_RECORDS.search("www.tceq.state.tx.us"))
        for h in ("shop.us", "www.plantnews.us", "notgov.com"):
            self.assertIsNone(RP.PUBLIC_RECORDS.search(h), h)

    def test_the_list_is_whole(self):
        with open(RP.CLOSED_FILE, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        hosts = [r["host"] for r in rows]
        self.assertEqual(hosts, sorted(set(hosts)))
        for r in rows:
            self.assertRegex(r["host"], r"^[a-z0-9-]+(\.[a-z0-9-]+)+$")
            self.assertIn(r["verdict"], ("open", "closed"))
            self.assertIn(r["why"], ("terms", "robots"))
            self.assertTrue(r["words"] and r["found_by"].startswith("chain "), r["host"])
        shut = {r["host"] for r in rows if r["verdict"] == "closed"}
        self.assertLessEqual({"quaise.com", "mazamaenergy.com", "zanskar.com", "businesswire.com", "nvidia.com", "x-energy.com", "techcrunch.com", "substack.com"}, shut)
        for h in ("sec.gov", "eia.gov", "ferc.gov", "ercot.com", "caiso.com"):
            self.assertNotIn(h, shut)

    def test_a_list_that_cannot_be_read_stops_the_reader(self):
        with self.assertRaises(OSError):
            RP.listed("a.example", os.path.join(RP.STORE, "none.csv"))


if __name__ == "__main__":
    unittest.main()
