"""Chain 910 (session 23202): a state not whole in the year is left out of the ranking when its monthly prices show it cannot be among the
states asked (the seventeenth thirty's sf02, "In which three states did commercial customers pay the least for electricity in 2024, in cents
per kWh?", refused whole because Rhode Island's November 2024 sales are not held).

On session 23169's MADE-UP tables (industrial, 2019: each state at 60 + its place in the answer's order USD per MWh, so Alaska 6.00 cents,
Alabama 6.10, Arkansas 6.20, Colorado 6.50, Wyoming 11.00; New Mexico 5.00 over the year; the US 7.00), with one month's sales row taken out
here. Colorado's November sales gone: its year lies between 6.50 and 6.50, above the third lowest (Alabama 6.10) and below the highest
(Wyoming 11.00), so it is left out and the card says so. Alabama's gone: it could be among the three lowest, so the year stays refused.
No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23169_research_retail_price_states import write  # noqa: E402

SF02 = "In which three states did industrial customers pay the least for electricity in 2019, in cents per kWh?"


def drop_sales(folder, place, month):
    p = os.path.join(folder, "eia_retail_sales_monthly.csv")
    lines = open(p, encoding="utf-8").read().splitlines(True)
    gone = f"eia:retail_sales:{place}:IND,retail_sales,2019-{month:02d}-01T00:00:00Z,"
    keep = [x for x in lines if not x.startswith(gone)]
    assert len(keep) == len(lines) - 1
    open(p, "w", encoding="utf-8", newline="\n").write("".join(keep))


class LeftOut(unittest.TestCase):
    def ask(self, question, place):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d)
            drop_sales(d, place, 11)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_a_state_that_cannot_be_among_them_is_left_out(self):
        card = self.ask(SF02, "CO")
        self.assertEqual(card.get("id"), "retail_price_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "The three states with the lowest average industrial retail electricity price in 2019, in cents per kWh: New "
                                           "Mexico 5.00, Alaska 6.00, Alabama 6.10. The highest was Wyoming, 11.00. The US average was 7.00; Colorado "
                                           "is not ranked (a month's sales are not held)")
        self.assertIn("Colorado is not ranked: its industrial sales of November 2019 are not held", card["why"])
        self.assertIn("its lowest monthly price, 6.50 cents per kWh, is above the third-lowest state's year, 6.10", card["why"])

    def test_the_highest_end_too(self):
        sub = self.ask("Which three states had the highest average industrial electricity price in 2019?", "CO")["subtitle"]
        self.assertTrue(sub.startswith("The three states with the highest average industrial retail electricity price in 2019, in cents per kWh: "
                                       "Wyoming 11.00, West Virginia 10.90, Wisconsin 10.80"), sub)

    def test_a_state_that_could_be_among_them_keeps_the_refusal(self):
        self.assertIn("not whole for Alabama", self.ask(SF02, "AL").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
