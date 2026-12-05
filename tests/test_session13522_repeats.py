"""Chain 805, session 13522 (5 December 2026): a publisher's hours that copy the day before. EIA's hourly generation for
SPP and MISO began on 4 December 2026 to repeat each hour of the day before for every fuel (window 1's review question
17). A query result whose newest hours do that carries publisher_repeats in both loops (warehouse/chat/repeats.py and
site/lib/chat/repeats.ts, the same rule and words), and the model's rules tell it to say so."""
import json
import os
import re
import subprocess
import sys
import unittest
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import repeats  # noqa: E402

T0 = datetime(2026, 12, 2, tzinfo=timezone.utc)


def rows(copy_from=55):
    """The node test's case: two fuels over three days; from 4 December 07:00 UTC each hour copies the hour a day earlier."""
    vals, out = {}, []
    for h in range(72):
        for variable, base in (("net_generation_wind_mw", 9000), ("net_generation_coal_mw", 4000)):
            v = vals[(h - 24, variable)] if h >= copy_from else base + ((h * 37 + base) % 997)
            vals[(h, variable)] = v
            out.append((T0 + timedelta(hours=h), v, "eia930:SWPP", variable))
    return out


class Repeats(unittest.TestCase):
    def test_the_newest_repeated_hours_are_named_from_their_first_hour(self):
        r = repeats.publisher_repeats(rows())
        self.assertEqual((r["from"], r["hours"]), ("2026-12-04T07:00:00Z", 17))
        self.assertTrue(r["note"].endswith("likely placeholders, not measurements; say so and do not state them as measured"))

    def test_no_note_without_a_repeat_or_under_the_minimum_or_for_a_flat_series(self):
        self.assertIsNone(repeats.publisher_repeats(rows(1000)))
        self.assertIsNone(repeats.publisher_repeats(rows(72 - (repeats.MIN_HOURS - 1))))
        self.assertIsNotNone(repeats.publisher_repeats(rows(72 - repeats.MIN_HOURS)))
        flat = [(T0 + timedelta(hours=h), 1200, "eia930:X", "net_generation_nuclear_mw") for h in range(48)]
        self.assertIsNone(repeats.publisher_repeats(flat))
        self.assertIsNone(repeats.publisher_repeats([]))

    def test_strings_and_pandas_times_read_alike(self):
        as_text = [(t.strftime("%Y-%m-%dT%H:%M:%SZ"), v, e, var) for t, v, e, var in rows()]
        self.assertEqual(repeats.publisher_repeats(as_text), repeats.publisher_repeats(rows()))
        import pandas as pd
        as_pd = [(pd.Timestamp(t), v, e, var) for t, v, e, var in rows()]
        self.assertEqual(repeats.publisher_repeats(as_pd), repeats.publisher_repeats(rows()))

    def test_the_words_and_minimum_are_the_site_s(self):
        with open(os.path.join(SITE, "lib", "chat", "repeats.ts"), encoding="utf-8") as f:
            ts = f.read()
        self.assertIn(f"export const MIN_HOURS = {repeats.MIN_HOURS};", ts)
        words = repeats.repeats_note("${from}", "${hours}")
        self.assertIn("`" + words + "`", ts)

    def test_both_loops_give_the_same_result_on_the_shared_case(self):
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "scripts/test-ask-repeats.test.mjs", "--case"], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=300)
        if r.returncode != 0 and "Cannot find" in (r.stderr or ""):
            self.skipTest("node could not load the site's alias register here: " + r.stderr[:200])
        self.assertEqual(r.returncode, 0, r.stderr[:400])
        self.assertEqual(json.loads(r.stdout.strip().splitlines()[-1]), repeats.publisher_repeats(rows()))

    def test_both_query_tools_attach_the_note_and_the_rules_name_it(self):
        with open(os.path.join(SITE, "lib", "chat", "tools.ts"), encoding="utf-8") as f:
            self.assertRegex(f.read(), r"out\.publisher_repeats = rep")
        with open(os.path.join(ROOT, "warehouse", "chat", "tools.py"), encoding="utf-8") as f:
            self.assertIn('out["publisher_repeats"] = rep', f.read())
        with open(os.path.join(SITE, "lib", "chat", "spec.json"), encoding="utf-8") as f:
            system = json.load(f)["system"]
        self.assertRegex(system, re.compile(r"\n13\. Repeated hours: when a result carries publisher_repeats"))


if __name__ == "__main__":
    unittest.main()
