"""Session 7630: storage in the queue on /queues (entry 114, decided by chain 795 on 29 November 2026). The page gives Berkeley
Lab's own US summary ("approximately 749 GW"), with a link to it, beside the sum of the file's parts, and names the 1,507
requests whose battery part has no MW.

What is held to:
  the file's parts for the US (site/data/queues.json, built 17 November 2026: active MW of the battery parts and the other
    storage parts, hybrids' storage parts included) sum to 552.7 GW; the summary's 749 GW is +196.3 GW, +35.5 percent;
  the page draws the summary's figure for the US view of the 2026 edition only, beside the parts' sum, with the document
    as a link, and says the two are not reconciled; the method note gives the same address, 749, 552.7, 1,507 and 326.2.

No request, no model call."""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class StorageReconciled(unittest.TestCase):
    def test_the_figures(self):
        with open(os.path.join(ROOT, "site", "data", "queues.json"), encoding="utf-8") as f:
            w = json.load(f)["views"]["us|all"]["whole"]
        parts = (w["active_mw_parts_battery"] + w["active_mw_parts_other_storage"]) / 1000
        self.assertEqual(f"{parts:.1f}", "552.7")
        self.assertEqual((f"{749 - parts:.1f}", f"{100 * (749 / parts - 1):.1f}"), ("196.3", "35.5"))

    def test_the_page(self):
        with open(os.path.join(ROOT, "site", "app", "queues", "page.tsx"), encoding="utf-8") as f:
            s = f.read()
        url = "https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics"
        self.assertIn('const STORAGE_SUMMARY = { gw: 749, edition: "2026", url: "' + url + '"', s)
        self.assertIn("unsized: { requests: 1507, gw: 326.2 }", s)
        self.assertIn('{grid.slug === "us" && file.vintage.startsWith(STORAGE_SUMMARY.edition) && viewOf(file, "us", "all") ? (() => {', s)
        self.assertIn("data-storage-summary={STORAGE_SUMMARY.gw}", s)
        self.assertIn('<a href={STORAGE_SUMMARY.url} className="underline" rel="noopener">', s)
        with open(os.path.join(ROOT, "docs", "methods", "interconnection_queue_summary.md"), encoding="utf-8") as f:
            note = f.read()
        for words in (url, "approximately 749 GW of storage", "552.7 GW", "1,507 active requests have a battery part that carries no MW", "326.2 GW"):
            self.assertIn(words, note)
        self.assertNotIn(chr(0x2014), s)


if __name__ == "__main__":
    unittest.main()
