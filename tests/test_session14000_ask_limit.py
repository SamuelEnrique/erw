"""Session 14000 (chain 800, review page question 13, its default): /start's limits line says what the server counts.

Energy Research Warehouse (ERW). The line under the start page's doors (site/lib/start.ts REVIEW_LIMITS) said "Ask
answers up to 20 questions a day", the reviewer link's own count (lib/reviewercap.ts), while app/api/ask/route.ts also
counts each address a day (lib/chat/limits.ts, per_visitor_per_day: 15) and stops a reviewer at the smaller. The line
now reads the binding count from the constants the server uses. No network, no model, no build.

    python -m unittest tests.test_session14000_ask_limit -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def run_js(code):
    n = shutil.which("node")
    if not n:
        raise unittest.SkipTest("node is not on the path")
    r = subprocess.run([n, "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code],
                       cwd=SITE, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


class TheAskCount(unittest.TestCase):
    def test_the_route_counts_both_and_the_line_reads_the_smaller(self):
        route = src("site", "app", "api", "ask", "route.ts")
        # the address's daily count (readLimits, admit) and the link's (reviewerCap) both hold in the route
        self.assertIn("const limits = readLimits();", route)
        self.assertIn("p_per_visitor: limits.per_visitor_per_day", src("site", "lib", "chat", "limits.ts"))
        self.assertIn('const rc = await reviewerCap(req, "ask");', route)
        lib = src("site", "lib", "start.ts")
        self.assertIn('import { readLimits } from "@/lib/chat/limits";', lib)
        line = re.search(r"export const REVIEW_LIMITS = `(.*?)`;", lib).group(1)
        self.assertIn("Ask answers up to ${askReviewDay()} questions a day", line)

    def test_the_count_is_the_binding_one(self):
        conf = json.loads(src("site", "lib", "chat", "limits.json"))
        rv = src("site", "lib", "reviewer.ts")
        token = int(re.search(r"export const ASK_QUESTIONS_PER_TOKEN_DAY = (\d+);", rv).group(1))
        out = run_js('const s = await import("./lib/start.ts");'
                     "console.log(JSON.stringify({ line: s.REVIEW_LIMITS, file: s.askReviewDay({}),"
                     ' more: s.askReviewDay({ ASK_PER_VISITOR_PER_DAY: "40" }), fewer: s.askReviewDay({ ASK_PER_VISITOR_PER_DAY: "5" }) }));')
        self.assertEqual(out["file"], min(conf["per_visitor_per_day"], token))
        self.assertEqual(out["more"], token)    # an address allowed more: the link's count binds
        self.assertEqual(out["fewer"], 5)       # the server's environment value wins over the file, as readLimits reads it
        self.assertIn(f"Ask answers up to {out['file']} questions a day", out["line"])


if __name__ == "__main__":
    unittest.main()
