"""Session 14100 (chain 800, part E; Samuel's word of 6 December 2026): the reviewer pages' freeze.

Energy Research Warehouse (ERW). From 6 December 2026 21:00 PST until the end of 20 December 2026 (UTC) this test refuses
any landing that changes a reviewer page's markup or behaviour: a code file the reviewer pages are made of
(scripts/scv_freeze.py: their own files, every file they import, and the API routes they call) that differs from
docs/reviews/scv-freeze-manifest.json. Data refreshes are excepted: data files are not in the manifest, and the scheduled
data commits touch no code file. A change Samuel allows in words is a row of docs/reviews/scv-freeze-waivers.md (the
file's path, his words in quotes, the date). The manifest is pinned by its digest below, so a branch cannot rewrite it
quietly: rewriting it, or this test, is Samuel's word too. After 20 December the test passes by itself.

The freeze ended early, on Samuel's word of 18 December 2026, 02:42 PST (chain 900, session 21037): "We were not selected to SCV. We do not need the freeze anymore. We can land everything we've built. The links that we sent to the review committee should become obsolete (stop working)."
Its last day is now 17 December, so the two checks that refused a landing (the manifest's digest and the reviewer pages'
files) skip from 18 December and no landing stops on them; the manifest and the waivers stay as the record.
"""

import datetime
import hashlib
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "docs", "reviews", "scv-freeze-manifest.json")
# The manifest's digest as written when the freeze began (LF line ends). Changed only on Samuel's word.
MANIFEST_SHA256 = "d80169570296ad9c677f2cf31f6e3cd11eed3667f82e14f5d4a623825e2c92ca"
LAST_DAY = datetime.date(2026, 12, 17)   # ended on Samuel's word of 18 December 2026 (was 20 December)


def load():
    spec = importlib.util.spec_from_file_location("scv_freeze", os.path.join(ROOT, "scripts", "scv_freeze.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def in_force(today=None):
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    return today <= LAST_DAY


class Freeze(unittest.TestCase):
    def test_the_manifest_is_the_one_written_when_the_freeze_began(self):
        if not in_force():
            self.skipTest("the freeze ended on Samuel's word of 18 December 2026")
        with open(MANIFEST, "rb") as f:
            got = hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()
        self.assertEqual(got, MANIFEST_SHA256, "docs/reviews/scv-freeze-manifest.json changed during the freeze: only "
                                               "on Samuel's word (write his words in docs/reviews/scv-freeze-waivers.md)")

    def test_no_reviewer_page_changes_without_samuels_word(self):
        if not in_force():
            self.skipTest("the freeze ended on Samuel's word of 18 December 2026")
        bad, _ = load().differences()
        self.assertEqual(bad, [], "the reviewer pages are frozen until 20 December 2026 (Samuel's word of 6 December): "
                                  "these files differ from docs/reviews/scv-freeze-manifest.json. Leave them, or add a row "
                                  "with Samuel's words to docs/reviews/scv-freeze-waivers.md")

    def test_the_freeze_covers_the_reviewer_pages_and_not_the_battery_tabs(self):
        files = load().covered()
        for f in ("site/app/start/page.tsx", "site/app/grid/page.tsx", "site/app/cost-of-power/page.tsx",
                  "site/app/ask/page.tsx", "site/app/research/page.tsx", "site/app/thesis/page.tsx",
                  "site/app/about/page.tsx", "site/app/data/page.tsx", "site/app/terms/page.tsx",
                  "site/app/privacy/page.tsx", "site/app/layout.tsx", "site/proxy.ts", "site/lib/reviewer.ts"):
            self.assertIn(f, files)
        self.assertFalse(any(f.startswith("site/app/cost-of-power/battery/page") for f in files))
        self.assertFalse(any(f.endswith((".json", ".csv", ".md")) for f in files))

    def test_the_last_day_is_the_reviewer_links_last_day(self):
        # Chain 900 (session 21037), Samuel's word of 18 December 2026, 02:42 PST: "The links that we sent to the review
        # committee should become obsolete (stop working)." The links end at a moment already past (the end of 17
        # December); docs/reviews/scv-freeze-waivers.md holds his words for site/lib/reviewer.ts.
        with open(os.path.join(ROOT, "site", "lib", "reviewer.ts"), encoding="utf-8") as f:
            self.assertIn('export const EXPIRES = "2026-12-17T23:59:59Z";', f.read())
        self.assertTrue(in_force(datetime.date(2026, 12, 17)))
        self.assertFalse(in_force(datetime.date(2026, 12, 18)))

    def test_the_freeze_has_ended(self):
        # Samuel's word of 18 December 2026, 02:42 PST: "We do not need the freeze anymore." From 18 December on the two
        # checks above skip, so no landing stops on them
        self.assertFalse(in_force(datetime.date(2026, 12, 18)))
        self.assertFalse(in_force(datetime.datetime.now(datetime.timezone.utc).date()))


if __name__ == "__main__":
    unittest.main()
