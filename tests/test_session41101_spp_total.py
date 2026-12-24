"""Chain 997, session 41101: SPP's "curtailed for energy" is a part of redispatch, so a fuel's total is redispatch plus manual."""
import csv
import os
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import curtailment as cu  # noqa: E402
import iso_prices as ip  # noqa: E402
import spp_curtailment_hourly as sh  # noqa: E402

DIRS = ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")


def read(path):
    with open(path, encoding="utf-8") as f:
        return {(r["entity"], r["variable"], r["ts_utc"]): r for r in csv.DictReader(x for x in f if x[0] != "#")}


class InAFolder(unittest.TestCase):
    def setUp(self):
        self.kept = {k: getattr(ip, k) for k in DIRS}
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(lambda: [setattr(ip, k, v) for k, v in self.kept.items()])
        ip.set_out_dir(self.tmp.name)
        self.log = lambda *a: self.said.append(" ".join(map(str, a)))
        self.said = []


def day(entity, d, red, man, eco, total):
    vals = {"curtailed_wind_redispatch_mwh": red, "curtailed_wind_manual_mwh": man, "curtailed_wind_economic_mwh": eco, "curtailed_wind_mwh": total,
            "curtailed_solar_redispatch_mwh": 0.0, "curtailed_solar_manual_mwh": 0.0, "curtailed_solar_economic_mwh": 0.0, "curtailed_solar_mwh": 0.0}
    return [dict(zip(ip.SERIES_COLS, [entity, v, f"{d}T00:00:00Z", x, "MWh", "P1D", "", "", "", "spp:ver_curtailments", "https://spp/" + d, "2026-09-27T08:42:33Z", ""]))
            for v, x in vals.items()]


class SppTotal(InAFolder):
    def test_the_daily_total_is_redispatch_plus_manual(self):
        v = {f"curtailed_wind_{k}_mwh": x for k, x in (("redispatch", 100.0), ("manual", 7.0), ("economic", 40.0))}
        self.assertEqual(cu.spp_total(v, "wind"), 107.0)

    def test_the_hourly_total_is_the_same(self):
        t = pd.Timestamp("2026-11-05T06:00:00Z")
        r = pd.Series({"WindRedispatchCurtailments": 100.0, "WindManualCurtailments": 7.0, "WindCurtailedForEnergy": 40.0, "SolarRedispatchCurtailments": 3.0,
                       "SolarManualCurtailments": 0.0, "SolarCurtailedForEnergy": 3.0})
        out = sh.rows_of(pd.DataFrame([r], index=pd.MultiIndex.from_tuples([(t, "SPP")], names=["hour", "baa"])), {(t, "SPP"): "u"}, "2026-12-24T00:00:00Z")
        got = out.set_index("variable")["value"]
        self.assertEqual((got["curtailed_wind_mwh"], got["curtailed_solar_mwh"]), (107.0, 3.0))

    def test_retotal_changes_only_the_totals_that_counted_twice(self):
        p = os.path.join(self.tmp.name, "spp_curtailment_daily.csv")
        rows = day("spp:SPP", "2022-10-26", 50.0, 1.0, 0.0, 51.0) + day("spp:SPP", "2024-04-06", 100.0, 7.0, 40.0, 147.0)
        pd.DataFrame(rows, columns=ip.SERIES_COLS).to_csv(p, index=False)
        before = read(p)
        self.assertEqual(cu.spp_retotal(self.log, "R"), 1)
        after = read(p)
        self.assertEqual(before.keys(), after.keys())
        k = ("spp:SPP", "curtailed_wind_mwh", "2024-04-06T00:00:00Z")
        self.assertEqual(float(after[k]["value"]), 107.0)
        self.assertEqual((after[k]["source_url"], after[k]["retrieved_at"]), ("https://spp/2024-04-06", "2026-09-27T08:42:33Z"))
        self.assertEqual([x for x in before if float(before[x]["value"]) != float(after[x]["value"])], [k])
        self.assertEqual(cu.spp_retotal(self.log, "R"), 0)  # a second run changes nothing

    def test_the_hourly_table_is_added_again_the_same_way(self):
        p = os.path.join(self.tmp.name, "spp_curtailment_hourly.csv")
        rows = day("spp:SPP", "2025-01-01", 50.0, 1.0, 0.0, 51.0) + day("spp:SPP", "2026-04-06", 100.0, 7.0, 40.0, 147.0)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("# A table\n# Retrieved: before\n")
            pd.DataFrame(rows, columns=ip.SERIES_COLS).to_csv(f, index=False)
        self.assertEqual(sh.main(["--retotal", "--out-dir", self.tmp.name]), 0)
        got = read(p)
        self.assertEqual(float(got[("spp:SPP", "curtailed_wind_mwh", "2026-04-06T00:00:00Z")]["value"]), 107.0)
        self.assertEqual(float(got[("spp:SPP", "curtailed_wind_mwh", "2025-01-01T00:00:00Z")]["value"]), 51.0)
        self.assertEqual(len(got), len(rows))
        with open(p, encoding="utf-8") as f:
            text = f.read()
        self.assertIn("# A table", text)
        self.assertNotIn("Retrieved: before", text)

    def test_retotal_keeps_the_run_that_retrieved_the_table(self):
        p = os.path.join(self.tmp.name, "spp_curtailment_daily.csv")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("# Retrieved: 20261224T152301Z (UTC) by warehouse/connectors/curtailment.py\n")
            pd.DataFrame(day("spp:SPP", "2024-04-06", 100.0, 7.0, 40.0, 147.0), columns=ip.SERIES_COLS).to_csv(f, index=False)
        self.assertEqual(cu.spp_retotal(self.log, "20261224T210000Z"), 1)
        with open(p, encoding="utf-8") as f:
            said = [x for x in f if x.startswith("# Retrieved:")]
        self.assertEqual(len(said), 1)
        self.assertIn("Retrieved: 20261224T152301Z (UTC)", said[0])
        self.assertIn("run 20261224T210000Z made no request", said[0])

    def test_retotal_stops_where_a_part_is_missing(self):
        rows = [r for r in day("spp:SPP", "2024-04-06", 100.0, 7.0, 40.0, 147.0) if r["variable"] != "curtailed_wind_manual_mwh"]
        p = os.path.join(self.tmp.name, "spp_curtailment_daily.csv")
        pd.DataFrame(rows, columns=ip.SERIES_COLS).to_csv(p, index=False)
        with open(p, encoding="utf-8") as f:
            held = f.read()
        with self.assertRaisesRegex(RuntimeError, "a part of curtailed_wind_mwh is not held"):
            cu.spp_retotal(self.log, "R")
        with open(p, encoding="utf-8") as f:
            self.assertEqual(f.read(), held)

    def test_the_day_s_run_puts_an_old_copy_right(self):
        p = os.path.join(self.tmp.name, "spp_curtailment_daily.csv")
        pd.DataFrame(day("spp:SPP", "2024-04-06", 100.0, 7.0, 40.0, 147.0), columns=ip.SERIES_COLS).to_csv(p, index=False)
        kept = dict(cu.RUNNERS)
        self.addCleanup(lambda: (cu.RUNNERS.clear(), cu.RUNNERS.update(kept)))
        cu.RUNNERS["spp"] = ("spp_curtailment_daily", lambda *a: 0, ["spp:ver_curtailments"])
        self.assertEqual(cu.main(["--iso", "spp", "--out-dir", self.tmp.name]), 0)
        self.assertEqual(float(read(p)[("spp:SPP", "curtailed_wind_mwh", "2024-04-06T00:00:00Z")]["value"]), 107.0)

    def test_the_flags_that_do_not_go_together_are_refused(self):
        for a in (["--retotal", "--iso", "spp"], ["--since", "2026-11-01"], ["--iso", "spp", "--since", "2024-01-01"], ["--iso", "caiso", "--since", "2026-11-01"]):
            with self.assertRaises(SystemExit), open(os.devnull, "w") as null:
                err, sys.stderr = sys.stderr, null
                try:
                    cu.main(a)
                finally:
                    sys.stderr = err


if __name__ == "__main__":
    unittest.main()
