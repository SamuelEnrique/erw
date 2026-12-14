"""Session 13501 (chain 805, the long run of 5 December 2026, Samuel's word: report mills and pitchbook.com blocked).

Thesis Builder's web search is told every licensed database and report mill (build.py SEARCH_BLOCKED), a cited address on
the list never becomes a source (build.blocked_host, in Careful.source), the fetcher refuses a report mill as it refuses a
licensed database (pages.never), a mill's release on a newswire is dropped by its path while the wire's other releases
stay, the SEC list of tickers is found beside --in-dir, a niche with no oil or gas word is offered no oil or gas policy
action, and a showcase card's day is read from the run's id. No model, no request."""
import importlib.util
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THESIS = os.path.join(ROOT, "warehouse", "thesis")


def load(name, file):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(THESIS, file))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


B = load("erw_thesis_build", "build.py")
P = load("erw_thesis_pages", "pages.py")

MILL_RELEASE = ("https://www.globenewswire.com/news-release/2026/12/03/3415047/28124/en/electrical-asset-management-software-"
                "market-outlook-report-2026-2035-ai-enabled-grid-modernization-drives-11-5-cagr-and-11-29-billion-opportunity.html")


class Block(unittest.TestCase):
    def test_pitchbook_and_subdomains(self):
        for u in ("https://pitchbook.com/profiles/company/1", "https://my.pitchbook.com/x", "https://www.crunchbase.com/o/a"):
            self.assertTrue(B.blocked_host(u), u)
        self.assertIn("pitchbook.com", B.SEARCH_BLOCKED)

    def test_report_mills(self):
        for h in ("marketsandmarkets.com", "grandviewresearch.com", "precedenceresearch.com", "mordorintelligence.com",
                  "fortunebusinessinsights.com", "alliedmarketresearch.com", "researchandmarkets.com", "imarcgroup.com",
                  "expertmarketresearch.com", "verifiedmarketresearch.com", "marketintelo.com", "gitnux.org"):
            self.assertIn(h, B.SEARCH_BLOCKED)
            self.assertTrue(B.blocked_host(f"https://www.{h}/industry-analysis/x"), h)
            self.assertEqual(P.never(f"https://www.{h}/report"), "not fetched: market-report site", h)

    def test_one_list_for_search_and_fetcher(self):
        self.assertEqual(set(P.REPORT_MILL_HOSTS), set(B.REPORT_MILLS))

    def test_newswire_mill_release_dropped_company_release_kept(self):
        self.assertTrue(B.blocked_host(MILL_RELEASE))
        self.assertEqual(B.blocked_host("https://www.globenewswire.com/news-release/2026/01/12/1/0/en/Piq-Energy-Raises-5-Million-Seed.html"), "")
        self.assertEqual(B.blocked_host("https://www.prnewswire.com/news-releases/gridunity-awarded-grant-302000000.html"), "")
        self.assertTrue(B.blocked_host("https://www.prnewswire.com/news-releases/grid-software-market-size-to-reach-usd-9-billion-302.html"))

    def test_public_pages_not_blocked(self):
        for u in ("https://www.eia.gov/electricity/", "https://www.energy.gov/oe/ai-interconnection-ai4ix",
                  "https://www.canarymedia.com/articles/transmission/x", "https://eta-publications.lbl.gov/sites/default/files/q.pdf"):
            self.assertEqual(B.blocked_host(u), "", u)

    def test_a_blocked_citation_is_no_source(self):
        c = B.Researcher.__new__(B.Researcher)
        c.sources = {}
        self.assertIsNone(c.source("https://www.grandviewresearch.com/industry-analysis/x", "t", cited="USD 9 billion by 2030"))
        self.assertEqual(c.sources, {})
        self.assertEqual(c.source("https://www.eia.gov/x", "t"), "S1")

    def test_search_tool_given_the_list(self):
        src = open(os.path.join(THESIS, "build.py"), encoding="utf-8").read()
        # chain 845: the events stage may give the search a list of allowed hosts instead (the tool takes one list or the
        # other); with none given the blocked list is sent as before, and no blocked host is ever on an allowed list
        self.assertIn('{"blocked_domains": SEARCH_BLOCKED})}]', src)
        self.assertIn('allowed = [d for d in (domains or []) if not blocked_host("https://" + d + "/")]', src)
        self.assertIn("if sid:\n                                tags.append(sid)", src)

    def test_sec_list_beside_in_dir(self):
        old = B.TABLE_DIR
        try:
            B.TABLE_DIR = os.path.join(ROOT, "no", "such", "warehouse", "output")
            self.assertEqual(os.path.normpath(B.sec_dir()), os.path.normpath(os.path.join(ROOT, "warehouse", "raw", "sec_edgar")))
        finally:
            B.TABLE_DIR = old

    def test_oil_and_gas_policy_words(self):
        self.assertTrue(any(B.OIL_GAS.search(w) for w in B.policy_words("Methane leak detection for oil and gas operators")))
        self.assertFalse(any(B.OIL_GAS.search(w) for w in B.policy_words("Transmission and interconnection software")))
        self.assertFalse(any(B.OIL_GAS.search(w) for w in B.policy_words("Nuclear restarts and new reactors")))
        self.assertTrue(re.search(B.OIL_GAS_TITLE, "Natural Gas Transmission and Storage Facilities", re.I))
        self.assertFalse(re.search(B.OIL_GAS_TITLE, "Pacific Gas and Electric Company; Diablo Canyon Nuclear Power Plant", re.I))

    def test_showcase_day_from_run_id(self):
        ts = open(os.path.join(ROOT, "site", "lib", "thesis", "showcase.ts"), encoding="utf-8").read()
        self.assertIn("export function showcaseDay(runId: string): string", ts)
        page = open(os.path.join(ROOT, "site", "app", "thesis", "page.tsx"), encoding="utf-8").read()
        self.assertIn("{c.drawn} charts from published data, {c.sources} sources cited", page)
        self.assertIn("Written on {showcaseDay(c.run_id)} in {c.minutes} minutes, for USD {c.usd.toFixed(2)}", page)
        self.assertNotIn("Run on 4 December 2026", page)


if __name__ == "__main__":
    unittest.main()
