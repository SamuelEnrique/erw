"""Chain 910 (session 23000): the read day a Research card gives for a table is the newest read its header records.

The editor's read of 14 December 2026 (docs/reviews/research-editor-read-2026-12-14.md, cards 1 and 4) found two stored
cards saying "read 2026-09-26" of ercot_all_hub_prices_history while using its hours to 11 December 2026: the hub
histories' daily append writes its later reads as "Appended:" and "newest run" header lines, which
research_common.header_retrieved did not read. The rule pinned here is build_coverage.last_run's (chain 840, row FW31).
No table of the warehouse is needed: the headers are written into a temporary folder."""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import research_common as common  # noqa: E402


def write(folder, table, header):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in header:
            f.write("# " + line + "\n")
        f.write("entity,variable,ts_utc,value\n")
        f.write("x,y,2026-12-01T00:00:00Z,1\n")


class TheReadDay(unittest.TestCase):
    def test_a_table_with_one_retrieved_line_gives_that_day(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_plain", ["Energy Research Warehouse (ERW): a table", "Retrieved: 20261205T152804Z (UTC) by a connector"])
            self.assertEqual(common.header_retrieved("t_plain", d), "2026-12-05")

    def test_an_appended_line_later_than_the_retrieval_is_the_read_day(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_app", ["Retrieved: 20261019T225351Z (UTC) by warehouse/connectors/hub_history.py",
                               "Appended: 20261130T040030Z (UTC) by warehouse/connectors/hub_history.py: 96 rows",
                               "Appended: 20261211T151439Z (UTC) by warehouse/connectors/hub_history.py: 96 rows"])
            self.assertEqual(common.header_retrieved("t_app", d), "2026-12-11")

    def test_a_member_s_newest_run_line_is_read_too(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_member", ["Retrieved: 20260926T000958Z (UTC), the newest retrieval of its members",
                                  "Member ercot_rtm_hub_prices_2026: newest appended run 20261210T052221Z (UTC) by warehouse/connectors/hub_history.py",
                                  "Member ercot_dam_hub_prices_2026: newest run 20261206T050011Z (UTC) by warehouse/connectors/hub_history.py"])
            self.assertEqual(common.header_retrieved("t_member", d), "2026-12-10")

    def test_an_appended_line_earlier_than_the_retrieval_does_not_move_it_back(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_back", ["Retrieved: 20261211T151439Z (UTC) by warehouse/connectors/hub_history.py",
                                "Appended: 20261130T040030Z (UTC) by warehouse/connectors/hub_history.py: 96 rows"])
            self.assertEqual(common.header_retrieved("t_back", d), "2026-12-11")

    def test_a_line_that_only_looks_like_one_is_not_read(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_other", ["Retrieved: 20261019T225351Z (UTC) by a connector",
                                 "Rebuilt from the ERW archive by warehouse/restore_tables.py, as of run 20261213T164112Z-github",
                                 "Appended: 20261212T000000Z (UTC) by another script"])
            self.assertEqual(common.header_retrieved("t_other", d), "2026-10-19")

    def test_no_retrieved_line_gives_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "t_none", ["Energy Research Warehouse (ERW): a table with no retrieval line",
                                "Appended: 20261211T151439Z (UTC) by warehouse/connectors/hub_history.py"])
            self.assertEqual(common.header_retrieved("t_none", d), "")

    def test_the_rule_is_the_coverage_builder_s(self):
        with open(os.path.join(ROOT, "warehouse", "metadata", "build_coverage.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn(r"Appended: (\d{8}T\d{6}Z) \(UTC\) by warehouse/connectors/hub_history\.py", src)
        self.assertIn(r"newest (?:appended )?run (\d{8}T\d{6}Z) \(UTC\) by warehouse/connectors/hub_history\.py", src)


if __name__ == "__main__":
    unittest.main()
