"""Session 30068 (row C990-56 of the launch audit): the network picture of the Lower 48 opens with a sentence computed from the hour
it draws, and one line says what a ball, its color and a line are."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEVEN = {"CISO", "SWPP", "MISO", "ISNE", "NYIS", "PJM", "ERCO"}


def src(*p):
    with open(os.path.join(ROOT, "site", *p), encoding="utf-8") as f:
        return f.read()


class NetworkSentence(unittest.TestCase):
    def test_the_seven_are_all_in_the_snapshot_and_one_takes_power_in(self):
        s = json.loads(src("data", "grid_network.json"))
        self.assertEqual(set(re.findall(r'\{ id: "([A-Z]+)", label', src("lib", "networkGravity.ts"))), SEVEN)
        for i in range(len(s["hours"])):
            net = dict.fromkeys(SEVEN, 0.0)
            for l in s["links"]:
                v = l["mw"][i]
                if v is not None:
                    if l["a"] in net:
                        net[l["a"]] += v
                    if l["b"] in net:
                        net[l["b"]] -= v
            if i % 24 == 0 and sum(l["mw"][i] is not None for l in s["links"]) > len(s["links"]) / 2:
                self.assertLess(min(net.values()), 0)          # the sentence's own condition

    def test_the_sentence_and_the_key(self):
        v = src("components", "grid", "NetworkView.tsx")
        self.assertIn('grid?.slug === "us48" && seven.length === GRAVITY_GRIDS.length && taker.net < 0', v)
        self.assertIn("check={`net|import|${taker.id}|${at}`}", v)
        self.assertIn("check={`net|export|${sender.id}|${at}`}", v)
        n = src("app", "network", "Network.tsx")
        self.assertLess(n.index('data-network-key="1"'), n.index("<NetworkMap nodes="))          # before the picture
        self.assertIn("linkDirectionalParticles", n)          # the dots the key names


if __name__ == "__main__":
    unittest.main()
