"""Chain 910 (session 23173): three refusals of the fifteenth thirty that named nothing, or the wrong thing. qc05, "Which battery storage
developers are the best acquisition targets right now?", and qd05, "Which seed-stage grid startups have the strongest founding teams?", were
refused with no reason: which company is the best to buy or back, or whose team is the strongest, is a judgment the ERW does not give. qf05,
"How long will it take the local utility to connect a 500 MW data center near Dallas?", was refused for naming Dallas: how long one
connection will take is a forecast, and the reason names the stated waits that are held. Pinned with engine.pick alone: no table, no network,
no model. The neighbours keep their answers: the stated waits ("How long would a 150 MW load wait ...", a set's fc08), the queue's durations,
and a question that names developers and asks for a figure.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def why(question):
    m, reason = engine.pick(question)
    return (m.NAME if m is not None else None), reason


class Refused(unittest.TestCase):
    def test_judged_companies(self):
        for q in ("Which battery storage developers are the best acquisition targets right now?",
                  "Which seed-stage grid startups have the strongest founding teams?",
                  "What are the best solar developers to acquire in Texas?",
                  "Which grid software startups are the most promising?"):
            name, reason = why(q)
            self.assertIsNone(name, q)
            self.assertEqual(reason[0], "none", q)
            self.assertTrue(any("not advice or a judgment of companies or their people" in r for r in reason[1]), (q, reason))
            self.assertTrue(any("The ERW's trackers of deals" in r for r in reason[1]), (q, reason))

    def test_a_connection_forecast(self):
        for q in ("How long will it take the local utility to connect a 500 MW data center near Dallas?",
                  "When will a 300 MW data center in ERCOT be connected?",
                  "How long is it going to take to energize a 200 MW load in Texas?"):
            name, reason = why(q)
            self.assertIsNone(name, q)
            self.assertEqual(reason[0], "none", q)
            self.assertTrue(any(r.startswith("how long a connection will take is a forecast") and "What waits for a grid connection" in r
                                for r in reason[1]), (q, reason))

    def test_the_neighbours_keep_their_answers(self):
        for q, name in (("How long would a 150 MW load wait for a grid connection in Texas?", "large_load_waits_stated"),
                        ("What waits for a grid connection do public filings state for large loads in ERCOT?", "large_load_waits_stated"),
                        ("How long did projects take from interconnection request to commercial operation in ERCOT?", "interconnection_time"),
                        ("Which battery developers added the most MW in Texas in 2025?", "battery_capacity")):
            self.assertEqual(why(q)[0], name, q)


if __name__ == "__main__":
    unittest.main()
