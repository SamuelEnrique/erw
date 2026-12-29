"""Chain 1010, item AIE-13 (session 49101): Ask runs on one named model, not on "the newest".

Energy Research Warehouse (ERW). Both of Ask's loops (warehouse/chat/ask.py and site/lib/chat/ask.ts) asked the API
for its list of models and took the newest whose name holds "sonnet". The day a newer model is listed, every answer is
written by a model no evaluation of Ask was run on, at a price the price table may not hold, and nothing in the
repository changes. Now the model is named once, ASK_MODEL in warehouse/chat/ask.py, exported to the site in
site/lib/chat/spec.json as "model"; the list is read only to see that the named model is still served.

  1. a list with a newer model still returns the named one;
  2. a list without the named model stops the run with words that say what to change;
  3. the spec carries the name, the site's loop reads it from there, and the price table prices it;
  4. neither loop says "newest" any more.

    python -m unittest tests.test_c1010_aie13 -v
"""

import json
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CHAT = os.path.join(ROOT, "warehouse", "chat")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load():
    if CHAT not in sys.path:
        sys.path.insert(0, CHAT)
    import ask
    return ask


class M:
    def __init__(self, i, created):
        self.id, self.created_at = i, created


class Client:
    """a stand-in for the API's client: its models list and nothing else"""

    def __init__(self, ids):
        self.models = self
        self.ids = ids

    def list(self):
        return [M(i, f"2026-{n + 1:02d}-01T00:00:00Z") for n, i in enumerate(self.ids)]


class TheNamedModel(unittest.TestCase):
    def test_a_newer_model_in_the_list_changes_nothing(self):
        ask = load()
        named = ask.ASK_MODEL
        self.assertRegex(named, r"^claude-[a-z0-9-]+$")
        newer = ["claude-sonnet-4-6", named, "claude-sonnet-9-9", "claude-sonnet-10"]
        self.assertEqual(ask.pick_model(Client(newer)), named)
        self.assertEqual(ask.pick_model(Client(list(reversed(newer)))), named)

    def test_a_list_without_the_named_model_stops_the_run(self):
        ask = load()
        with self.assertRaises(RuntimeError) as e:
            ask.pick_model(Client(["claude-sonnet-9-9", "claude-haiku-4-5"]))
        self.assertIn(ask.ASK_MODEL, str(e.exception))
        self.assertIn("ASK_MODEL", str(e.exception))

    def test_the_spec_carries_the_name_and_its_price(self):
        ask = load()
        spec = json.loads(src("site", "lib", "chat", "spec.json"))
        self.assertEqual(spec["model"], ask.ASK_MODEL)
        self.assertIn(ask.ASK_MODEL, spec["prices"])
        self.assertIn(ask.ASK_MODEL, spec["model_prices"])


class TheSitesLoop(unittest.TestCase):
    def test_it_reads_the_name_from_the_spec_and_picks_no_newest(self):
        ts = src("site", "lib", "chat", "ask.ts")
        body = ts[ts.index("async function pickModel("):]
        body = body[:body.index("\n}\n") + 3]
        self.assertIn("spec.model", ts)
        self.assertIn("NAMED_MODEL", body)
        self.assertNotIn("created_at", body)
        self.assertNotIn('includes("sonnet")', body)
        self.assertIn("throw new Error", body)

    def test_neither_loop_says_newest(self):
        for path in (("site", "lib", "chat", "ask.ts"), ("warehouse", "chat", "ask.py")):
            text = src(*path)
            self.assertIsNone(re.search(r"newest Sonnet", text), path[-1])
            self.assertNotIn("never hardcoded", text)
        py = src("warehouse", "chat", "ask.py")
        fn = py[py.index("def pick_model(client):"):]
        fn = fn[:fn.index("\ndef ", 10)]
        self.assertNotIn("max(", fn)
        self.assertNotIn("created_at", fn)


if __name__ == "__main__":
    unittest.main()
