"""Chain 820, session 15005 (part D): the portable laptop's row FW7, the validator.

A series file whose header row names `value` twice passed with one warning (pandas renamed the second to value.1 before
duplicate_columns read the names), and a file that began with a byte order mark failed on causes that were not the
cause. Both are named now.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import erw_validate as ev  # noqa: E402

HEAD = ("# Source report: a test\n# Source URL: https://example.org/x\n# Retrieved: 2026-12-10T10:00:00Z (UTC)\n")
COLS = "entity,variable,ts_utc,value,unit,freq,source,source_url,retrieved_at"
ROW = "a,price,2026-12-01T00:00:00Z,1.5,USD/MWh,PT1H,test,https://example.org/x,2026-12-10T10:00:00Z"


def checks(text, enc="utf-8"):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "test_market_prices.csv")
        with open(p, "w", encoding=enc, newline="\n") as f:
            f.write(text)
        r = ev.validate(p)
    return [e["check"] for e in r["errors"]], r


class FW7(unittest.TestCase):
    def test_plain_file_has_neither(self):
        got, _ = checks(HEAD + COLS + "\n" + ROW + "\n")
        self.assertNotIn("duplicate_columns", got)
        self.assertNotIn("byte_order_mark", got)

    def test_value_twice_is_blocked(self):
        got, r = checks(HEAD + COLS + ",value\n" + ROW + ",2.0\n")
        self.assertIn("duplicate_columns", got)
        self.assertTrue(any("value" in e["detail"] for e in r["errors"] if e["check"] == "duplicate_columns"))

    def test_byte_order_mark_named_and_nothing_else(self):
        got, _ = checks("﻿" + HEAD + COLS + "\n" + ROW + "\n")
        self.assertIn("byte_order_mark", got)
        for wrong in ("required_columns", "unit_present", "source_present"):
            self.assertNotIn(wrong, got)


if __name__ == "__main__":
    unittest.main()
