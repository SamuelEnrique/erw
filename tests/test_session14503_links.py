"""Session 14503 (chain 805): a reviewer's link to a method note exists only when the site serves the note's page.

Energy Research Warehouse (ERW). No network, no model, no build. Window 1's reviewer link audit of 6 December 2026
found four reports on /terms linked to /data/methods/forecast and /data/methods/thesis_builder, which answer 404
(faults F6 and F7): site/lib/repolinks.ts sitePageOf mapped any docs/methods/<x>.md to /data/methods/<x> when the
reviewer's list allowed the address, but the build leaves the internal notes out of the content bundle
(site/scripts/build-content.mjs, INTERNAL_METHODS) and the methods page serves the bundle's keys alone. sitePageOf now
asks the bundle's methods, the same list, so every caller draws the words alone for a note without a page.

The node tests of site/scripts/test-repolinks.mjs hold the behaviour (a bundled note maps to its page; forecast and
thesis_builder map to none; every method page a source's report links is one the methods page serves; a note's own link
to an unbuilt note is its words alone). This file runs them where the site's packages are installed, as the other node
tests are run, and holds without them what the rule rests on, read from the sources.

    python -m unittest tests.test_session14503_links -v
"""

import os
import re
import shutil
import subprocess
import unittest

from open_pages import OPEN  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
FILES = [
    ("site", "lib", "repolinks.ts"),
    ("site", "scripts", "test-repolinks.mjs"),
    ("tests", "test_session14503_links.py"),
]
NOT_BUILT = ("forecast", "thesis_builder")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def internal_methods():
    """The notes the build leaves out of the bundle, read from site/scripts/build-content.mjs."""
    m = re.search(r"const INTERNAL_METHODS = new Set\(\[([^\]]*)\]\)", src("site", "scripts", "build-content.mjs"))
    assert m, "INTERNAL_METHODS is not where it was in build-content.mjs"
    return set(re.findall(r'"([\w-]+)"', m.group(1)))


class TheRule(unittest.TestCase):
    def test_no_em_or_en_dash(self):
        for parts in FILES:
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)

    def test_site_page_of_asks_the_bundle(self):
        t = src("site", "lib", "repolinks.ts")
        self.assertIn('import docs from "@/content/docs.json";', t)
        self.assertRegex(t, r"const SERVED_METHODS[^\n]*\(docs as unknown as \{ methods\?: Record<string, unknown> \}\)\.methods")
        self.assertIn("return Object.prototype.hasOwnProperty.call(SERVED_METHODS, slug);", t)
        body = t.split("export function sitePageOf(file: string): string | null {")[1].split("\n}\n")[0]
        # the one place a method note becomes a page: only behind the bundle's list, then the reviewer's
        self.assertEqual(body.count("/data/methods/"), 1, body)
        self.assertIn("if (m && methodServed(m[1])) page = `/data/methods/${m[1]}`;", body)
        self.assertIn("return page && reviewerMay(page) ?", body)

    def test_the_methods_page_serves_the_same_list(self):
        t = src("site", "app", "data", "methods", "[slug]", "page.tsx")
        self.assertIn("export const dynamicParams = false;", t)
        self.assertIn("return Object.keys(DOCS.methods).map((slug) => ({ slug }));", t)
        self.assertIn('import docs from "@/content/docs.json";', src("site", "lib", "markdown.ts"))
        self.assertIn("export const DOCS = docs as unknown as Docs;", src("site", "lib", "markdown.ts"))

    def test_the_build_leaves_the_two_notes_out(self):
        internal = internal_methods()
        for slug in NOT_BUILT:
            self.assertIn(slug, internal)
            self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "methods", slug + ".md")), slug)
        build = src("site", "scripts", "build-content.mjs")
        self.assertIn('if (f.endsWith(".md") && !INTERNAL_METHODS.has(f.replace(/\\.md$/, ""))) methods[', build)

    def test_every_caller_draws_words_for_no_page(self):
        # /terms: reportHref is repoHref for a reviewer, and a report without a page is printed as its words
        terms = src("site", "app", "terms", "page.tsx")
        self.assertIn("const reportHref = (u: string | null | undefined) => (u ? (full ? u : repoHref(u)) : null);", terms)
        self.assertIn("(reportHref(s.report_url) ? <Link gate="plain" prefetch={false} href={reportHref(s.report_url)!}>{s.report}</Link> : s.report)", terms)
        # the regions section: a source without a page is its label
        regions = src("site", "app", "cost-of-power", "RegionsSection.tsx")
        self.assertIn("? repoHref(u) : null);", regions)
        self.assertRegex(regions, r"const u = safeUrl\(url\); return u \? <a href=\{u\}[^\n]*: words\(label\); \};")
        # a method note: a span that keeps the file's path
        lib = src("site", "lib", "repolinks.ts")
        self.assertIn('return `<span data-repo-file="${fileOf(raw).replace(/"/g, "&quot;")}">${inner}</span>`;', lib)
        # no caller maps a repository file to a method page by itself
        for parts in (("site", "app", "terms", "page.tsx"), ("site", "app", "cost-of-power", "RegionsSection.tsx"),
                      ("site", "components", "Codebook.tsx"), ("site", "app", "data", "page.tsx")):
            self.assertNotIn("sitePageOf", src(*parts), parts)

    def test_no_live_line_added(self):
        live = re.findall(r'"(/[^"]*)": "live"', src("site", "lib", "release.ts"))
        self.assertEqual(live, OPEN)


class TheNodeTests(unittest.TestCase):
    def test_node_tests_pass(self):
        n = shutil.which("node")
        if not n:
            raise unittest.SkipTest("node is not on the path")
        if not os.path.isdir(os.path.join(SITE, "node_modules", "next")):
            raise unittest.SkipTest("the site's packages are not installed (the gate's suite runs before npm ci)")
        r = subprocess.run([n, "--no-warnings", "--import", "./scripts/alias-register.mjs", "scripts/test-repolinks.mjs"],
                           cwd=SITE, capture_output=True, text=True, timeout=180)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-4000:])
        self.assertIn("4 tests passed", r.stdout)


if __name__ == "__main__":
    unittest.main()
