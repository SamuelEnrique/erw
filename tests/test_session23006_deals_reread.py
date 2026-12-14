"""Session 23006 (chain 910): `reread(row, evidence, text)` of warehouse/deals/fields.py, the ready patch of
docs/reviews/extraction-read-2026-12-14/deals_106.md: a stored row marked "upgraded" read again with its evidence
sentences and its stories' words, no model, two fields only (kind and stage).

Every row below is MADE UP for this test (the companies "Northfield Power", "Calder Digital" and "Harrow Basin Energy"
do not exist); no warehouse table is read, no request is made, no environment variable is set. Each stored row is
built as the table holds one: a row of before session 2232 passed through `upgrade()`, which reads the row alone. The
function has no caller: this test pins what it returns, not a table.

    .venv/Scripts/python.exe -m pytest -q tests/test_session23006_deals_reread.py
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
p = os.path.join(ROOT, "warehouse", "deals")
if p not in sys.path:
    sys.path.insert(0, p)

import deal_fields as fields  # noqa: E402  session 3233: by its own name (deal_fields.py)

CREDIT = "Northfield Power to serve as credit backstop for Calder Digital data center in Ohio"
SIGNED_PPA = "Northfield Power signed a 15-year power purchase agreement with Calder Digital for a solar farm"


def stored(after=None, **over):
    """A made-up row as energy_deals holds it after upgrade(): the values of before session 2232 (`over` changes
    them), upgraded, then `after` set on the upgraded row (a stage, another fields_version)."""
    r = {"event_id": "deal:made-up-0001", "deal_type": "other", "buyer": "", "seller": "Northfield Power",
         "other_parties": "", "asset": "Calder Digital data center in Ohio", "technology": "", "mw": "", "mwh": "",
         "dollars": "", "price": "", "term_years": "", "status": "", "ai_power": "False", "country": "", "state": "OH",
         "confidence": "0.8"}
    r.update(over)
    r = fields.upgrade(r)
    r.update(after or {})
    return r


def ppa(after=None, **over):
    return stored(after, deal_type="ppa", buyer="Calder Digital", asset="solar farm", **over)


class TheMadeUpRows(unittest.TestCase):
    def test_upgrade_read_them_from_the_row_alone(self):
        r = stored()
        self.assertEqual((r["fields_version"], r["kind"], r["stage"]), ("upgraded", "other", ""))
        r = ppa()
        self.assertEqual((r["fields_version"], r["kind"], r["kind_basis"]), ("upgraded", "ppa", "deal_type ppa"))


class Kind(unittest.TestCase):
    def test_the_kind_changes_with_the_evidence(self):
        """The stored kind was read from the row alone (asset, technology, deal_type); the evidence sentence names the
        credit support, which other_of calls project finance where the deal names its asset."""
        row = stored(status="announced")
        out, notes = fields.reread(row, [CREDIT], CREDIT)
        self.assertEqual(out["kind"], "project_finance")
        self.assertEqual(out["kind_basis"], "finance for a named asset: credit")
        self.assertEqual(notes, ["kind 'other' to 'project_finance': finance for a named asset: credit"])
        # nothing else of the row moved
        rest = lambda r: {k: v for k, v in r.items() if k not in ("kind", "kind_basis")}   # noqa: E731
        self.assertEqual(rest(out), rest(row))

    def test_without_the_evidence_the_kind_stays(self):
        """The same row with no evidence sentence and no story words is what upgrade() saw: nothing to change."""
        row = stored(status="announced")
        out, notes = fields.reread(row, [], "")
        self.assertEqual(out, row)
        self.assertEqual(notes, [])

    def test_a_restart_in_the_stories_words(self):
        """A nuclear deal whose kind was read from its form: its stories' words say restart (session 2258's rule)."""
        row = stored(deal_type="debt", asset="Harrow Basin nuclear project", status="rumored")
        self.assertEqual((row["kind"], row["kind_basis"]), ("capital", "deal_type debt"))
        text = "Harrow Basin Energy May Restart Abandoned Nuclear Project With New Loan"
        out, notes = fields.reread(row, ["Harrow Basin Energy is weighing a loan for the nuclear project"], text)
        self.assertEqual(out["kind"], "nuclear_restart_uprate")
        self.assertEqual(out["kind_basis"], "a nuclear deal whose stories say: restart")
        self.assertEqual(out["stage"], "")   # the stored status is kept, so no stage is read

    def test_the_row_given_is_not_changed(self):
        row = stored()
        before = dict(row)
        out, _ = fields.reread(row, [CREDIT], CREDIT)
        self.assertEqual(row, before)
        self.assertNotEqual(out, before)


class Stage(unittest.TestCase):
    def test_an_empty_status_gets_a_stage_from_the_words(self):
        row = ppa()
        out, notes = fields.reread(row, [SIGNED_PPA], SIGNED_PPA)
        self.assertEqual(out["stage"], "signed")
        self.assertEqual(out["status"], "")   # the caller writes the status from the stage, as session 2259 does
        self.assertEqual((out["kind"], out["kind_basis"]), ("ppa", "deal_type ppa"))
        self.assertEqual(notes, ["stage 'signed' from the words 'signed'"])
        self.assertEqual({k: v for k, v in out.items() if k != "stage"}, {k: v for k, v in row.items() if k != "stage"})

    def test_the_first_evidence_sentence_that_says_a_stage_wins(self):
        ev = ["Northfield Power and Calder Digital, a 15-year solar contract",
              "Northfield Power is in talks with Calder Digital over a solar farm",
              "Northfield Power signed with Calder Digital"]
        out, notes = fields.reread(ppa(), ev, " ".join(ev))
        self.assertEqual(out["stage"], "rumored")
        self.assertEqual(notes, ["stage 'rumored' from the words 'in talks'"])

    def test_a_stored_status_or_stage_is_never_replaced(self):
        for row in (ppa(status="announced"), ppa(after={"stage": "closed"})):
            out, notes = fields.reread(row, [SIGNED_PPA], SIGNED_PPA)
            self.assertEqual(out, row)
            self.assertEqual(notes, [])

    def test_words_that_say_no_stage_leave_it_empty(self):
        out, notes = fields.reread(ppa(), ["Northfield Power, Calder Digital and a 15-year solar contract"], "")
        self.assertEqual(out["stage"], "")
        self.assertEqual(notes, [])


class OnlyUpgradedRows(unittest.TestCase):
    def test_a_row_of_another_fields_version_is_returned_unchanged(self):
        """A row the mended extractor wrote (2232) or one never upgraded ("") is not this function's: the evidence
        that changes both fields of an upgraded row changes nothing here."""
        ev = ["Northfield Power signed a credit backstop for Calder Digital data center in Ohio"]
        changed, notes = fields.reread(stored(), ev, ev[0])
        self.assertEqual((changed["kind"], changed["stage"]), ("project_finance", "signed"))
        self.assertEqual(len(notes), 2)
        for version in ("2232", "", "2236"):
            row = stored(after={"fields_version": version})
            out, notes = fields.reread(row, ev, ev[0])
            self.assertEqual(out, row, version)
            self.assertEqual(notes, [], version)
            self.assertIsNot(out, row)   # a copy, as for an upgraded row


class SecondPass(unittest.TestCase):
    def test_a_second_pass_changes_nothing(self):
        cases = [
            (stored(), ["Northfield Power signed a credit backstop for Calder Digital data center in Ohio"]),
            (ppa(), ["Northfield Power plans to buy power from a Calder Digital solar farm"]),
            (stored(status="signed"), [CREDIT]),
            (stored(after={"fields_version": "2232"}), ["Northfield Power signed with Calder Digital"]),
        ]
        changed = 0
        for row, ev in cases:
            once, notes1 = fields.reread(row, ev, " ".join(ev))
            twice, notes2 = fields.reread(once, ev, " ".join(ev))
            changed += bool(notes1)
            self.assertEqual(twice, once, ev)
            self.assertEqual(notes2, [], ev)
        self.assertEqual(changed, 3)   # the first pass did change three of the four


class NoCaller(unittest.TestCase):
    def test_nothing_in_the_deals_code_calls_it(self):
        """The patch is a function only: landing it changes no table. A session on the data machine calls it under
        the lock and has its notes read; when that caller is written under warehouse/deals, this is the test to
        change, with the caller's own test beside it."""
        folder = os.path.join(ROOT, "warehouse", "deals")
        callers = []
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".py"):
                continue
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                src = f.read()
            if "reread(" in src.replace("def reread(", ""):
                callers.append(name)
        self.assertEqual(callers, [])


if __name__ == "__main__":
    unittest.main()
