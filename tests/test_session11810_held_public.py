"""Session 11810 (chain 790, Samuel's order of 29 November 2026): held data stays out of public files. Proved by trying: a held
table's figures are put into each path a visitor can reach or download, and the check refuses every one. Then the check runs on
this checkout (the names, the rows' ids and the live set always; the figures where the warehouse's tables are on the machine:
ERW_HELD_TABLES, which scripts/land_check.py sets to the main checkout's tables)."""

import contextlib
import io
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
import held_public as hp  # noqa: E402

HEAD = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage\n"


def quiet(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


class Trying(unittest.TestCase):
    """A small warehouse: one mixed table held for its NYISO and MISO rows, one internal, one public."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="erw_held_")
        self.addCleanup(shutil.rmtree, self.root, True)
        rnd = random.Random(11810)
        self.ny = [round(rnd.uniform(20, 90), 2) for _ in range(24)]
        self.tx = [round(rnd.uniform(20, 90), 2) for _ in range(24)]
        self.mi = [round(rnd.uniform(20, 90), 4) for _ in range(24)]
        self.inn = [round(rnd.uniform(100, 900), 1) for _ in range(24)]
        w = self.write
        w("warehouse/metadata/coverage.csv", "table,license\niso_hub_prices_history,public\nours_internal,internal\nercot_public,public\ndeals,public\n")
        w("warehouse/metadata/license_status.csv", "table,status,from,publishers,verdict,permission,permission_ref,note\n"
          "iso_hub_prices_history,license needed,2026-10-21,MISO; NYISO,needs written permission,,,\n"
          "deals,license needed,2026-10-21,Reuters; Bloomberg,needs written permission,,,\n")
        rows = lambda e, m, xs: "".join(f"{e},lmp,2026-11-01T{i:02d}:00:00Z,{x},USD/MWh,PT1H,,{m},,s,u,r,\n" for i, x in enumerate(xs))  # noqa: E731
        w("warehouse/output/iso_hub_prices_history.csv", "# a header\n" + HEAD + rows("nyiso:N.Y.C.", "nyiso_dam", self.ny) + rows("miso:TEXAS.HUB", "miso_dam", self.mi) + rows("ercot:HB_NORTH", "ercot_dam", self.tx))
        w("warehouse/output/ours_internal.csv", "# a header\n" + HEAD + rows("x:a", "", self.inn))
        w("warehouse/output/deals.csv", "event_id,event_date,event_type,source\ndeal:0123456789abcdef,2026-11-01,ppa,Reuters\n")
        w("warehouse/supabase/live_set.yaml", "full:\n  - '^ercot_public$'\ncatalogue_hold:\n  - ours_internal\n")
        for d in ("site/public", "site/data", "docs", "package/src/erw/data", "exports"):
            os.makedirs(os.path.join(self.root, *d.split("/")), exist_ok=True)

    def write(self, rel, text):
        p = os.path.join(self.root, *rel.split("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb" if isinstance(text, bytes) else "w", **({} if isinstance(text, bytes) else {"encoding": "utf-8", "newline": "\n"})) as f:
            f.write(text)

    def finds(self):
        return quiet(hp.check, self.root, os.path.join(self.root, "warehouse", "output"))

    def refused(self, rel, table):
        got = [f for f in self.finds() if f["where"] == rel]
        self.assertTrue(got, f"{rel} was not refused")
        self.assertEqual({f["table"] for f in got}, {table})
        self.assertEqual(hp.new_finds(got, self.root), got)     # nothing of it is in the known list, so a run stops

    def test_nothing_held_nothing_found(self):
        self.write("site/public/a.json", json.dumps({"hub": "HB_NORTH", "prices": self.tx}))
        self.assertEqual(self.finds(), [])

    def test_site_public_a_list(self):
        self.write("site/public/network/d.json", json.dumps({"hub_prices": {"NYIS": self.ny}}))
        self.refused("site/public/network/d.json", "iso_hub_prices_history")

    def test_site_public_a_csv(self):
        self.write("site/public/findings/f.csv", "# Source: somewhere\nhour,price\n" + "".join(f"{i},{x}\n" for i, x in enumerate(self.ny)))
        self.refused("site/public/findings/f.csv", "iso_hub_prices_history")

    def test_site_data_objects_newest_first(self):
        self.write("site/data/p.json", json.dumps({"rows": [{"t": i, "usd_mwh": x} for i, x in enumerate(reversed(self.ny))]}))
        self.refused("site/data/p.json", "iso_hub_prices_history")

    def test_site_data_rows_of_lists_and_by_day(self):
        self.write("site/data/q.json", json.dumps({"rows": [[i, "x", x] for i, x in enumerate(self.ny)]}))
        self.refused("site/data/q.json", "iso_hub_prices_history")
        self.write("site/data/r.json", json.dumps({"days": {f"2026-11-{i + 1:02d}": {"v": x} for i, x in enumerate(self.ny)}}))
        self.refused("site/data/r.json", "iso_hub_prices_history")

    def test_rounded_to_one_decimal(self):
        self.write("site/data/s.json", json.dumps({"p": [round(x, 1) for x in self.ny]}))
        self.refused("site/data/s.json", "iso_hub_prices_history")

    def test_a_paused_publishers_rows(self):
        self.write("site/data/t.json", json.dumps({"p": [round(x, 2) for x in self.mi]}))
        self.refused("site/data/t.json", "iso_hub_prices_history")

    def test_docs_download_and_a_zip(self):
        self.write("docs/findings/x/rows.csv", "a,b\n" + "".join(f"{i},{x}\n" for i, x in enumerate(self.inn)))
        self.refused("docs/findings/x/rows.csv", "ours_internal")
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w") as z:
            z.writestr("rows.csv", "a,b\n" + "".join(f"{i},{x}\n" for i, x in enumerate(self.ny)))
        self.write("docs/export.zip", b.getvalue())
        self.refused("docs/export.zip", "iso_hub_prices_history")

    def test_the_package_and_the_exports(self):
        self.write("package/src/erw/data/codebook.json", json.dumps({"sample": self.inn}))
        self.refused("package/src/erw/data/codebook.json", "ours_internal")
        self.write("exports/redivis-starter/t.csv", "v\n" + "".join(f"{x}\n" for x in self.ny))
        self.refused("exports/redivis-starter/t.csv", "iso_hub_prices_history")

    def test_a_held_row_by_its_own_name(self):
        self.write("site/data/deal_pairs.json", json.dumps({"pairs": [["deal:0123456789abcdef", "deal:1"]]}))
        self.refused("site/data/deal_pairs.json", "deals")

    def test_a_row_of_an_internal_analysis_table(self):      # session 30008: in no coverage file, so never looked for until then
        self.write("warehouse/output/analysis_internal/pipeline.csv", "# a header\nevent_id,event_date,event_type,source\nc970:0123456789abcdef,2026-11-01,filing,SEC\n")
        self.write("docs/rows.csv", "id\nc970:0123456789abcdef\n")
        self.refused("docs/rows.csv", "analysis_internal/pipeline")

    def test_runs_is_read_as_git_holds_it_when_it_is_named(self):      # session 30008
        for d in ("runs/a/told.csv", "runs/a/untold.csv"):
            self.write(d, "v\n" + "\n".join(str(x) for x in self.inn) + "\n")
        subprocess.run(["git", "init", "-q", "."], cwd=self.root, check=True)
        subprocess.run(["git", "add", "-f", "runs/a/told.csv"], cwd=self.root, check=True, capture_output=True)
        self.assertEqual(list(hp.public_files(self.root, ["runs/"])), ["runs/a/told.csv"])
        got = quiet(hp.check, self.root, os.path.join(self.root, "warehouse", "output"), ["runs/"])
        self.assertEqual({(f["where"], f["table"]) for f in got if f["how"] != "loaded"}, {("runs/a/told.csv", "ours_internal")})
        self.assertNotIn("runs/a/told.csv", list(hp.public_files(self.root)))

    def test_a_folder_that_names_no_public_file_is_no_pass(self):      # session 30008: "0 public files read" ended in exit 0
        self.assertEqual(quiet(hp.main, ["--only", "no/such/folder/"]), 2)

    def test_a_download_that_says_it_is_a_held_table(self):
        self.write("site/public/a.csv", "# Energy Research Warehouse (ERW): ours_internal, the first rows\na,b\n1,2\n")
        self.refused("site/public/a.csv", "ours_internal")

    def test_the_live_set(self):
        self.write("warehouse/supabase/live_set.yaml", "full:\n  - '^(ercot_public|ours_internal)$'\nrecent:\n  '^iso_hub_prices_history$': 30\ncatalogue_hold: []\n")
        got = {f["table"]: f["held"] for f in self.finds() if f["where"] == "the live set"}
        self.assertEqual(got, {"ours_internal": "internal", "iso_hub_prices_history": "license needed"})

    def test_the_known_list_lets_what_was_read_stand_and_no_more(self):
        self.write("site/data/p.json", json.dumps({"p": self.ny[:12]}))
        n = [f for f in self.finds()][0]["figures"]
        self.write(hp.KNOWN, f"where,table,held,how,figures,note\nsite/data/p.json,iso_hub_prices_history,license needed,figures,{n},left\n")
        self.assertEqual(hp.new_finds(self.finds(), self.root), [])
        self.write("site/data/p.json", json.dumps({"p": self.ny}))
        self.assertEqual(len(hp.new_finds(self.finds(), self.root)), 1)
        self.write(hp.KNOWN, "where,table,held,how,figures,note\nsite/data/*.json,iso_hub_prices_history,license needed,figures,any,a daily file\n")
        self.assertEqual(hp.new_finds(self.finds(), self.root), [])
        self.write("site/public/p.json", json.dumps({"p": self.ny}))
        self.assertEqual([f["where"] for f in hp.new_finds(self.finds(), self.root)], ["site/public/p.json"])

    def test_a_permission_recorded_opens_the_table(self):
        self.write("warehouse/metadata/license_status.csv", "table,status,from,publishers,verdict,permission,permission_ref,note\n"
                   "iso_hub_prices_history,license needed,2026-10-21,NYISO,needs written permission,granted,letter,\n")
        self.write("site/data/p.json", json.dumps({"p": self.ny}))
        self.assertEqual(self.finds(), [])


class ThisCheckout(unittest.TestCase):
    def test_nothing_new_is_published(self):
        tables = os.environ.get("ERW_HELD_TABLES") or os.path.join(ROOT, "warehouse", "output")
        have = os.path.isdir(tables) and os.path.exists(os.path.join(tables, "iso_hub_prices_history.csv"))
        bad = hp.new_finds(quiet(hp.check, ROOT, tables if have else None), ROOT)
        self.assertEqual([f"{f['where']}: {f['table']} ({f['held']}), {f['how']} {f['figures']}: {f['example'][:120]}" for f in bad], [])

    def test_the_gate_and_the_two_daily_runs_ask_it(self):
        def src(*p):
            with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
                return f.read()
        self.assertIn("ERW_HELD_TABLES", src("scripts", "land_check.py"))
        for s in ("run_daily.sh", "run_data_machine.sh"):
            self.assertIn("warehouse/held_public.py", src("warehouse", s), s)


if __name__ == "__main__":
    unittest.main()
