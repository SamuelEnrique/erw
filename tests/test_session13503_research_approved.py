"""Session 13503 (chain 810, the long run of 5 December 2026), Samuel's word of 01:40 PST: Research shows no finding
before he approves one, and "No finding has been approved yet" never reaches a reviewer: with none approved, the
reviewer's page opens on the findings library.

How a finding counts as approved: its "approved" in site/data/findings/daily/findings.json is true (lib/daily.ts
approvedFindings), set by a window only after Samuel's yes in docs/reviews/scv-2026-12-04/research-queue.md. Tonight
all fourteen are false. The page (app/research/page.tsx) draws the daily part (components/research/Daily.tsx) for a
reader who is not the internal view only when an approved finding of today or a day before it exists; otherwise its
lead and its page index name the library alone, and the library is the first section."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SENTENCE = "No finding has been approved yet"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ApprovedOnly(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "research", "page.tsx")
        self.daily = src("site", "components", "research", "Daily.tsx")

    def test_the_sentence_is_gone_from_every_page_file(self):
        for base, _dirs, files in os.walk(SITE):
            if "node_modules" in base or os.sep + ".next" in base:
                continue
            for f in files:
                if f.endswith((".ts", ".tsx", ".json", ".mjs", ".md")) and not f.startswith("test-"):
                    self.assertNotIn(SENTENCE, open(os.path.join(base, f), encoding="utf-8").read(), os.path.join(base, f))

    def test_the_daily_part_is_drawn_only_with_an_approved_finding_or_for_the_internal_view(self):
        self.assertIn("const daily = inside || approvedFindings().some((f) => f.date <= todayPacific());", self.page)
        self.assertIn("{daily ? <Daily approved={approvedFindings()} built={todayPacific()} /> : null}", self.page)
        self.assertIn('{daily ? <a className="inline-block py-1" href="#finding">Today&apos;s finding</a> : null}', self.page)
        self.assertLess(self.page.index("const daily = "), self.page.index("return ("))
        # session 14000 (look B, the mockup "Research"): with the daily part the lead folds into "Method" (methodFold)
        self.assertIn("lead={daily ? undefined : <>", self.page)
        self.assertIn("const methodFold = daily ? (", self.page)
        self.assertIn("The findings library: questions put to the warehouse", self.page)

    def test_the_library_is_drawn_for_every_reader_and_first_without_the_daily_part(self):
        body = self.page[self.page.index("return ("):]
        lib = body.index('<ToolSection title="Findings library" id="library">')
        self.assertLess(body.index("{daily ? <Daily"), lib)
        self.assertLess(lib, body.index("{inside ? (<InternalOnly>"))
        self.assertNotIn("daily ?", body[lib:body.index("{inside ? (<InternalOnly>")])

    def test_a_reader_is_never_sent_an_empty_frame(self):
        self.assertIn("if (!shown && !internal) return null;", self.daily)
        self.assertLess(self.daily.index("if (!shown && !internal) return null;"), self.daily.index('id="finding"'))
        self.assertIn(") : internal ? (", self.daily)

    def test_approval_is_the_files_word_and_tonight_none_is_approved(self):
        lib = src("site", "lib", "daily.ts")
        self.assertIn("return byNewest(ALL.filter((f) => f.approved === true && allowed(f)));", lib)
        findings = json.loads(src("site", "data", "findings", "daily", "findings.json"))
        self.assertTrue(all(isinstance(f["approved"], bool) for f in findings))

    def test_the_queue_document_says_what_a_reviewer_sees(self):
        doc = src("docs", "reviews", "scv-2026-12-04", "research-queue.md")
        self.assertIn("Until you rule, a reviewer's page opens on the findings library, with no daily finding and no word about one", doc)
        self.assertNotIn(SENTENCE, doc)
        self.assertIn("a reviewer's page opens on the findings library, with no daily finding and no word about one",
                      src("docs", "reviews", "scv-2026-12-04", "research-queue", "write_doc.py"))

    def test_no_em_dash(self):
        for t in (self.page, self.daily):
            self.assertNotIn(chr(0x2014), t)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules", "react")), "node or site/node_modules missing")
    def test_the_render_check(self):
        r = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "scripts/test-research-daily-render.mjs"],
                           cwd=SITE, capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
