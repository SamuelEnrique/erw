"""Session 11803 (chain 790, part E): /demos, the three demos and their recordings, stays in review and in no menu, and a
recording is reachable only through it; the QR codes' addresses are the pages'."""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Demos(unittest.TestCase):
    def test_in_review_and_in_no_menu(self):
        # a path with no entry is in review (site/lib/release.ts); tests/test_session469.py holds that file as main has it
        self.assertNotIn('"/demos', src("site", "lib", "release.ts"))
        self.assertNotIn('"/demos', src("site", "lib", "pages.ts"))

    def test_a_recording_is_behind_the_curtain(self):
        # no file under public/, which a visitor reads whatever the page's status; the route's address has no extension
        for base, _dirs, files in os.walk(os.path.join(ROOT, "site", "public")):
            self.assertEqual([f for f in files if f.endswith((".mp4", ".webm"))], [], base)
        self.assertTrue(os.path.exists(os.path.join(ROOT, "site", "app", "demos", "media", "[id]", "route.ts")))
        self.assertIn('"./data/demos/*"', src("site", "next.config.ts"))

    def test_three_demos_each_opening_its_tool(self):
        lib = src("site", "lib", "demos.ts")
        self.assertEqual(re.findall(r'\{ id: "([a-z]+)", title: ', lib), ["battery", "network", "datacenter"])
        for href in ("/cost-of-power/battery", "/network", "/cost-of-power"):
            self.assertIn(f'href: "{href}"', lib)
        self.assertIn("autoPlay muted loop playsInline", src("site", "app", "demos", "Film.tsx"))
        self.assertIn("v.muted = true;", src("site", "app", "demos", "Film.tsx"))
        self.assertIn("Not recorded yet.", src("site", "app", "demos", "DemoVideo.tsx"))

    def test_a_recording_held_is_small_enough_to_be_served_and_dated(self):
        d = os.path.join(ROOT, "site", "data", "demos")
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".mp4"):
                self.assertLess(os.path.getsize(os.path.join(d, f)), 4_300_000, f)   # a function's answer is at most 4.5 MB
                held = json.loads(src("site", "data", "demos", "recorded.json"))
                self.assertRegex(held[f[:-4]]["recorded"], r"^\d{1,2} [A-Z][a-z]+ 20\d\d$")

    def test_the_script_records_only_public_grids(self):
        demos = src("motion", "demos", "demos.mjs")
        for url in re.findall(r'(?:url|go): "([^"]+)"', demos):
            self.assertNotRegex(url, r"nyiso|isone|miso|pjm|spp")


if __name__ == "__main__":
    unittest.main()
