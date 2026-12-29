"""Chain 1010, item AIE-06 (session 49101): the connector's method note says what a reader needs before the first call.

Energy Research Warehouse (ERW). connector/METHOD.md, "Start it", gave the command and named two settings, and did
not say that without them nothing works, or how much the connector reaches with them alone. A lab that copied the
repository and ran the command got six tools that refuse.

The note now says: "You need two values, the address and the read key of our live set." Without them every tool
refuses, with the table files or without; with them alone the connector reaches the part of its tables the live set
holds; and there is a gap for the address to ask at, which the owner fills.

The counts in the note are of 29 December 2026 and are dated there: with the two values and the table files the
connector opens 566 tables; with the two values alone the live set lists 125 of them and holds rows of 85. The
owner's list gave 96 for the last; it was not reproduced, and is not printed. No count is held here: the daily run
moves them.

Held here, with no request to anything:
  1. the note's words, in "Start it", before "Where it reads";
  2. with no address or key every tool refuses and says which two settings to give, with table files and without;
  3. the note prints no contact address.

    python -m unittest tests.test_c1010_aie06 -v
"""

import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "connector"))


def start_it():
    with open(os.path.join(ROOT, "connector", "METHOD.md"), encoding="utf-8") as f:
        note = f.read()
    return note.split("## Start it")[1].split("## Where it reads")[0]


class TheNote(unittest.TestCase):
    def test_the_two_values(self):
        part = start_it()
        self.assertIn("You need two values, the address and the read key of our live set.", part)
        self.assertIn("Without them every tool refuses, with the table files or without.", part)

    def test_what_they_reach_dated(self):
        part = start_it()
        self.assertRegex(part, r"With them alone the connector reaches \d+ of the \d+ tables it answers from")
        self.assertIn("counted on 29 December 2026", part)
        self.assertIn("the rest need the table files", part)
        self.assertNotIn("96 of the 566", part)                    # the list's count, not reproduced

    def test_a_gap_for_the_contact_address(self):
        part = start_it()
        self.assertIn("To ask for the two values, write to: [contact address, to be filled in by the owner]", part)
        self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", part))

    def test_what_it_had_is_kept(self):
        part = start_it()
        self.assertIn("claude mcp add erw -- python C:/path/to/erw/connector/erw_mcp.py", part)
        self.assertIn("It reads the live set's address and the public (anon) key from `ERW_LIVE_URL` and `ERW_LIVE_KEY`", part)
        self.assertNotIn(chr(0x2014), part)


class NoKey(unittest.TestCase):
    def tools(self, w, M):
        return {
            "find_tables": lambda: M.find_tables(w, "gas storage"),
            "describe_table": lambda: M.describe_table(w, "eia_gas_storage_weekly"),
            "get_figure": lambda: M.get_figure(w, "eia_gas_storage_weekly", "eia:gas:storage:lower48", "working_gas", "2026-01-02"),
            "list_values": lambda: M.list_values(w, "eia_gas_storage_weekly", "entity"),
            "read_table": lambda: M.read_table(w),
            "count_rows": lambda: M.count_rows(w, "eia860m_retired_generators"),
        }

    def test_every_tool_refuses_and_names_the_two_settings(self):
        import erw_mcp as M

        def no_key(path, params):          # what fetch() raises when neither setting is there
            raise M.Refusal("The connector has no address or key for the live set: set ERW_LIVE_URL and ERW_LIVE_KEY.")

        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia_gas_storage_weekly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# a made-up table for a test\nentity,variable,ts_utc,value,unit,freq\n"
                        "eia:gas:storage:lower48,working_gas,2026-01-02T00:00:00Z,1,Bcf,P1W\n")
            for files in (None, d):
                w = M.Warehouse(get=no_key, files=files)
                for name, call in self.tools(w, M).items():
                    with self.assertRaises(M.Refusal, msg=f"{name}, files={bool(files)}") as got:
                        call()
                    self.assertIn("ERW_LIVE_URL and ERW_LIVE_KEY", str(got.exception), name)

    def test_the_real_reader_says_the_same_when_the_settings_are_missing(self):
        import erw_mcp as M
        self.assertIn('raise Refusal("The connector has no address or key for the live set: set ERW_LIVE_URL and ERW_LIVE_KEY.")',
                      open(os.path.join(ROOT, "connector", "erw_mcp.py"), encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
