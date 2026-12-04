"""Session 12410 (chain 805, window 2): three faults of /terms that window 3's hostile read found.

The rows are in runs/c805/hostile-read.md and runs/c805/lrw2.md.

  HeldGridsNotPublic  P3: a source of a grid whose publisher asks for written permission is not labelled public
  OtherParties        P9: Resend, GitHub and Anthropic are named, each with what it does for the site
  WhatIsAsPublished   P11: the page says which tables are as published, which are computed and which a model wrote
"""
import csv
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DASH = chr(0x2014)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def flat(text):
    """The text with its apostrophe entities read and its white space made single, for a search of a sentence."""
    return " ".join(text.replace("&apos;", "'").split())


def page():
    return src("site", "app", "terms", "page.tsx")


def rows(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


GRIDS = ("miso:", "nyiso:", "isone:")

LABELS = r"""
import fs from "node:fs";
import { sourceLicense } from "@/app/terms/sourceLicense";
const { sources, verdicts } = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const out = Object.fromEntries(sources.map((s) => [s.source, sourceLicense(s, verdicts)]));
fs.writeFileSync(process.argv[3], JSON.stringify(out));
"""


class HeldGridsNotPublic(unittest.TestCase):
    def test_the_verdicts_ask_for_permission(self):
        """The record this fault rests on: MISO, NYISO and ISO-NE each need written permission."""
        verdicts = {r["key"]: r["verdict"] for r in rows("warehouse", "metadata", "license_verdicts.csv")}
        for key in ("MISO", "NYISO", "ISO-NE"):
            self.assertEqual(verdicts.get(key), "needs written permission", key)

    def test_the_cell_is_the_verdict_not_the_registry_column(self):
        """The license cell is drawn by sourceLicense, which reads the verdicts, and no longer prints the registry's column."""
        t = page()
        self.assertIn('import { sourceLicense } from "./sourceLicense";', t)
        self.assertIn("<td className=\"py-1 pr-3\">{sourceLicense(s, verdicts)}</td>", t)
        self.assertNotIn("{s.license}", t)
        self.assertIn("DOCS.license_verdicts ?? []", t)
        lib = src("site", "app", "terms", "sourceLicense.ts")
        for word in ("LICENSE_NEEDED", "gridOfEntity", "licenseNeeded", "licensePublishers", 'v.verdict !== MAY_BE_PUBLIC'):
            self.assertIn(word, lib)

    def test_the_page_says_what_license_needed_means(self):
        """The paragraph above the table says what the third label means and where the verdicts are kept."""
        t = flat(page())
        self.assertIn("A source is marked <strong>license needed</strong> when its publisher's own terms ask for written permission that is not yet recorded", t)
        self.assertIn("warehouse/metadata/license_verdicts.csv", t)

    def test_no_held_grid_row_is_labelled_public(self):
        """Run through node, every public MISO, NYISO and ISO-NE source of the registry is labelled license needed, and ERCOT's stay public."""
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not here")
        registry = [r for r in rows("warehouse", "metadata", "sources.csv") if not r["report"].startswith("news stories")]
        sources = [{k: r[k] for k in ("source", "publisher", "license", "tables")} for r in registry]
        verdicts = [{"key": r["key"], "verdict": r["verdict"]} for r in rows("warehouse", "metadata", "license_verdicts.csv")]
        tmp = tempfile.mkdtemp(prefix="terms_12410_")
        try:
            script, data, out = (os.path.join(tmp, n) for n in ("labels.mjs", "in.json", "out.json"))
            with open(script, "w", encoding="utf-8") as f:
                f.write(LABELS)
            with open(data, "w", encoding="utf-8") as f:
                json.dump({"sources": sources, "verdicts": verdicts}, f)
            r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", script, data, out], cwd=SITE, capture_output=True, text=True, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            with open(out, encoding="utf-8") as f:
                labels = json.load(f)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        held = [s for s in sources if s["source"].startswith(GRIDS) and s["license"] == "public"]
        self.assertGreaterEqual(len(held), 14)   # 4 MISO, 8 NYISO in the registry (5 on the page) and 5 ISO-NE when this was written
        for s in held:
            self.assertEqual(labels[s["source"]], "license needed", s["source"])
        for s in sources:
            if s["source"].startswith(GRIDS):
                self.assertNotEqual(labels[s["source"]], "public", s["source"])
            if s["license"] != "public":
                self.assertEqual(labels[s["source"]], s["license"], s["source"])   # an internal source keeps its own word
        ercot = [s for s in sources if s["source"].startswith("ercot:") and s["license"] == "public"]
        self.assertTrue(ercot)
        for s in ercot:
            self.assertEqual(labels[s["source"]], "public", s["source"])   # ERCOT's verdict is "may be public"


class OtherParties(unittest.TestCase):
    def test_the_three_are_named(self):
        """A section named Other parties names Resend, GitHub and Anthropic, each with what it does for the site."""
        t = page()
        self.assertIn('<Section title="Other parties" id="others">', t)
        f = flat(t)
        self.assertIn("Resend sends the site's emails, the sign-up confirmation, the daily digest and the Energy Roundup", f)
        self.assertIn("GitHub holds the ERW's code and runs scheduled jobs", f)
        self.assertIn("Anthropic's Claude API answers the questions on Ask, writes the Thesis Builder reports and scores the news", f)

    def test_the_code_uses_each(self):
        """Each name is in the code that the sentence describes."""
        self.assertIn("https://api.resend.com/emails", src("site", "app", "api", "subscribe", "route.ts"))
        self.assertIn("https://api.resend.com/emails", src("warehouse", "news", "email_digest.py"))
        self.assertIn("workflow_dispatch", src(".github", "workflows", "thesis.yml"))
        self.assertIn("@anthropic-ai/sdk", src("site", "lib", "chat", "ask.ts"))
        self.assertIn("import anthropic", src("warehouse", "thesis", "build.py"))
        self.assertIn("anthropic", src("warehouse", "news", "score.py"))


class WhatIsAsPublished(unittest.TestCase):
    def test_the_old_sentence_is_gone(self):
        """The page no longer says that all the data are shown as their sources publish them."""
        self.assertNotIn("the data are shown as their sources publish them", flat(page()).lower())

    def test_the_kinds_in_about_words(self):
        """The page says which tables are computed and which a model read, in /about's words, and that Ask and Thesis Builder are a model's."""
        f = flat(page())
        about = flat(src("site", "app", "about", "page.tsx"))
        for words in ("computed by the ERW from other tables", "fields a model read from filings or news"):
            self.assertIn(words, about)
            self.assertIn(words, f)
        self.assertIn("A table taken from a source is shown as its source publishes it", f)
        self.assertIn("The answers on Ask and the reports of Thesis Builder are written by a Claude model.", f)
        self.assertIn("Some tables are shown as their sources publish them, some are computed by the ERW, and some text is written by a model", f)


class TheBrand(unittest.TestCase):
    def test_no_em_dash_and_no_styled_capitals(self):
        """The files of this session hold no em dash, and the summary's heading is not set in capitals by style."""
        for parts in (("site", "app", "terms", "page.tsx"), ("site", "app", "terms", "sourceLicense.ts"), ("tests", "test_session12410_terms.py")):
            self.assertNotIn(DASH, src(*parts), "/".join(parts))
        self.assertIsNone(re.search(r"\buppercase\b|\btracking-", page()))


if __name__ == "__main__":
    unittest.main()
