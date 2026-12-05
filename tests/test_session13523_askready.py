"""Session 13523 (chain 805): why site/scripts/test-ask-ready.mjs failed 11 of its 20 cases from 14 November 2026, and
its fix.

Since session 6192 (18619e95f) the site's query tool (site/lib/chat/tools.ts) reads a table by its time column in the
order of the time and then of the rows' own ids (series: entity, variable; entities: entity_id), so that a read of
more than one page holds each row once. The recording of 8 October (tests/fixtures/session156/form_reads.json) keyed
those reads by the time alone; the tool's requests were not in the fixture and cases 1, 2, 3, 4, 6, 8, 9, 10, 12, 14
and 17 failed (all 20 pass at 18619e95f's parent, the same 11 fail at 18619e95f). The node test is skipped wherever the
site's packages are not installed (GitHub, the gate), so nothing showed it. The 15 keys are now the ones the tool sends;
every recorded row is as it was. This file checks the keys without node.

No test here calls a model or reaches the network.
"""

import json
import os
import re
import unittest
from urllib.parse import parse_qs, urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DASH = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFixtureReadsInTheToolsOrder(unittest.TestCase):
    def setUp(self):
        self.fix = json.loads(src("tests", "fixtures", "session156", "form_reads.json"))
        self.tools = src("site", "lib", "chat", "tools.ts")

    def test_the_tool_orders_by_the_time_then_the_ids(self):
        self.assertIn('const ids = { series: "entity.asc,variable.asc", entities: "entity_id.asc", events: "event_id.asc" }[shape];', self.tools)
        self.assertIn("`${tcol}.asc.nullslast,${ids}`", self.tools)

    def test_every_ascending_read_by_time_carries_the_ids(self):
        ids = {"series": "entity.asc,variable.asc", "entities": "entity_id.asc", "events": "event_id.asc"}
        n = 0
        for k in self.fix["reads"]:
            u = urlparse(k)
            shape = u.path.rsplit("/", 1)[-1]
            if shape not in ids:
                continue
            order = parse_qs(u.query).get("order", [""])[0]
            if re.fullmatch(r"[a-z_]+\.asc\.nullslast(,.*)?", order):
                n += 1
                self.assertTrue(order.endswith("," + ids[shape]), k)
        self.assertEqual(n, 15)

    def test_the_count_of_reads_is_the_recordings(self):
        self.assertEqual(len(self.fix["reads"]), 34)
        self.assertEqual(len(self.fix["calls"]), 17)

    def test_the_node_test_names_the_cause(self):
        t = src("site", "scripts", "test-ask-ready.mjs")
        self.assertIn("18619e95f", t)
        self.assertNotIn(DASH, t + src("tests", "test_session13523_askready.py"))


if __name__ == "__main__":
    unittest.main()
