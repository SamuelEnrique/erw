"""Chain 915 (session 24001), part A: the private workspace and the typing of a reader's own files (erw/private/).

What these hold: that a workspace is refused inside a repository and inside a synced folder; that bills, meter
intervals and a contract's terms are typed as series by the stated rules, and an entities and an events file are
typed as what they are; that every typed row carries its source, its read time and the license private; that nothing
identifying is copied (the file's name, a utility export's account lines, a column the kind does not name); that
each misfit is refused in words with nothing left behind; and that in a clone the typed tables pass the warehouse's
own validator and the two hold the same lists.

Every file read here is a FIXTURE under package/tests/fixtures/private, or made up by the test in a temporary
folder: invented numbers, not data.

    python -m pytest package/tests/test_private_intake.py -v
"""

import importlib.util
import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, ROOT, every_text, filled  # noqa: E402

from erw import ownfile  # noqa: E402
from erw.private import (LICENSE, PrivateFileRefused, PrivateWorkspaceRefused, Workspace, add, check,  # noqa: E402
                         intake, shapes)
from erw.private import workspace as workspace_module  # noqa: E402

VALIDATOR = ROOT / "warehouse" / "validate" / "erw_validate.py"
MADE_UP = "# MADE UP by package/tests/test_private_intake.py to be checked for its form: invented numbers, not data.\n"


def write(path, text):
    path.write_text(MADE_UP + text, encoding="utf-8", newline="\n")
    return path


def typed(ws, table):
    comments, _names, df, _bom = ownfile._read(str(ws.path_of(table)))
    return comments, df


# ------------------------------------------------------------------------------------------------ the workspace

def test_a_workspace_is_made_with_its_marker_and_its_three_folders(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    assert sorted(p.name for p in ws.root.iterdir()) == [".gitignore", "ERW_PRIVATE_WORKSPACE.txt", "private",
                                                         "public", "runs"]
    assert (ws.root / ".gitignore").read_text(encoding="utf-8").splitlines()[-1] == "*"
    assert "License: private" in (ws.root / "ERW_PRIVATE_WORKSPACE.txt").read_text(encoding="utf-8")
    assert Workspace.open(tmp_path / "ws").root == ws.root
    assert Workspace.create(tmp_path / "ws").root == ws.root  # made twice is opened


def test_a_workspace_is_refused_inside_a_repository(tmp_path):
    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    with pytest.raises(PrivateWorkspaceRefused, match="inside a repository"):
        Workspace.create(repo / "data" / "mine")
    assert not (repo / "data").exists()
    if (ROOT / ".git").exists():  # in a clone (or a worktree of one): the repository itself refuses
        with pytest.raises(PrivateWorkspaceRefused, match="inside a repository"):
            Workspace.create(ROOT / "private_workspace_never_made")
        assert not (ROOT / "private_workspace_never_made").exists()


def test_a_repository_made_around_a_workspace_later_closes_it(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    (tmp_path / ".git").mkdir()
    with pytest.raises(PrivateWorkspaceRefused, match="inside a repository"):
        Workspace.open(ws.root)


@pytest.mark.parametrize("part", ["OneDrive", "OneDrive - Fixture Company", "Dropbox", "Google Drive", "iCloud Drive"])
def test_a_workspace_is_refused_inside_a_synced_folder(tmp_path, part):
    with pytest.raises(PrivateWorkspaceRefused, match="sync program"):
        Workspace.create(tmp_path / part / "erw-private")
    assert not (tmp_path / part).exists()


def test_a_synced_folder_named_by_the_system_is_refused(tmp_path, monkeypatch):
    monkeypatch.setenv("OneDrive", str(tmp_path / "cloud"))
    with pytest.raises(PrivateWorkspaceRefused, match="sync program"):
        Workspace.create(tmp_path / "cloud" / "erw-private")


def test_a_folder_that_holds_other_files_or_is_no_workspace_is_refused(tmp_path):
    (tmp_path / "other").mkdir()
    (tmp_path / "other" / "notes.txt").write_text("x", encoding="utf-8")
    with pytest.raises(PrivateWorkspaceRefused, match="already holds other files"):
        Workspace.create(tmp_path / "other")
    with pytest.raises(PrivateWorkspaceRefused, match="not a private workspace"):
        Workspace.open(tmp_path / "other")


def test_the_default_folder_is_the_home_folder_or_the_one_named(tmp_path, monkeypatch):
    monkeypatch.delenv("ERW_PRIVATE_DIR", raising=False)
    assert workspace_module.default_folder() == Path.home() / "erw-private"
    monkeypatch.setenv("ERW_PRIVATE_DIR", str(tmp_path / "named"))
    assert workspace_module.default_folder() == tmp_path / "named"


# ------------------------------------------------------------------------------------------------- the four kinds

def test_bills_are_typed_as_series_by_the_stated_rule(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    r = add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
    assert (r["table"], r["shape"], r["rows"]) == ("private_home_bills", "series", 12)
    assert r["report"]["fits"] and not r["report"]["warnings"]
    comments, df = typed(ws, "private_home_bills")
    assert list(df.columns) == ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "source",
                                "retrieved_at", "x_license", "x_period_end"]
    first = df[df["ts_utc"] == "2026-01-15T00:00:00Z"].set_index("variable")
    assert first.loc["billed_energy", "value"] == "0.9" and first.loc["billed_energy", "unit"] == "MWh"   # 900 kWh
    assert first.loc["billed_amount", "value"] == "135" and first.loc["billed_amount", "unit"] == "USD"
    assert first.loc["billed_energy", "freq"] == "P30D" and first.loc["billed_energy", "x_period_end"] == "2026-02-13"
    assert set(df["geo"]) == {"US-TX"} and set(df["entity"]) == {"private:home"}
    assert df[df["ts_utc"] == "2026-06-14T00:00:00Z"]["freq"].iloc[0] == "P31D"
    assert comments[0].startswith("# PRIVATE.") and "License: private" in comments[1]


def test_meter_intervals_are_typed_in_utc_with_daylight_saving_handled(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    r = add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago")
    assert (r["table"], r["shape"], r["rows"]) == ("private_home_meter", "series", 72)
    _comments, df = typed(ws, "private_home_meter")
    # 1 July 2026, 00:00 in Chicago is 05:00 UTC (summer time); 0.6 kWh is 0.0006 MWh
    assert df.iloc[0][["ts_utc", "value", "unit", "freq", "variable"]].tolist() == [
        "2026-07-01T05:00:00Z", "0.0006", "MWh", "PT1H", "energy_use"]
    assert "geo" not in df.columns  # no state was given, so no empty column is written
    # the hour that happens twice when daylight saving ends: two rows in the file, two different UTC hours
    fall = write(tmp_path / "fall.csv", "start,kwh\n2026-11-01 00:00,1\n2026-11-01 01:00,2\n2026-11-01 01:00,3\n"
                                        "2026-11-01 02:00,4\n")
    add(ws, fall, label="fall", kind="meter", tz="America/Chicago")
    _c, df = typed(ws, "private_fall_meter")
    assert df["ts_utc"].tolist() == ["2026-11-01T05:00:00Z", "2026-11-01T06:00:00Z", "2026-11-01T07:00:00Z",
                                     "2026-11-01T08:00:00Z"]
    assert df["value"].tolist() == ["0.001", "0.002", "0.003", "0.004"]


def test_a_meter_file_in_kw_or_already_in_utc_is_typed(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    f = write(tmp_path / "kw.csv", "start,kw\n2026-07-01T05:00:00Z,2.5\n2026-07-01T05:15:00Z,3\n"
                                   "2026-07-01T05:30:00Z,2\n")
    r = add(ws, f, label="shop", kind="meter")  # UTC as written: no zone is needed
    _c, df = typed(ws, r["table"])
    assert df[["variable", "value", "unit", "freq"]].iloc[1].tolist() == ["load", "0.003", "MW", "PT15M"]


def test_a_utilitys_export_is_typed_and_its_account_lines_are_left_behind(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    r = add(ws, FIX / "fixture_meter_export.csv", label="home", kind="meter", tz="America/Chicago")
    assert r["rows"] == 24  # the 24 electricity rows; the gas row is passed over
    comments, df = typed(ws, r["table"])
    assert df["ts_utc"].iloc[0] == "2026-07-01T05:00:00Z" and set(df["unit"]) == {"MWh"}
    assert any("5 line(s) above the header row and 1 row(s) of another service" in c for c in comments)
    everything = every_text(ws.root)
    for word in ("FIXTURE PERSON", "FIXTURE STREET", "0000000000", "Account", "Address", "therms"):
        assert word not in everything


def test_an_export_with_the_unit_in_the_column_name_a_cost_column_and_us_dates_is_typed(tmp_path):
    """A second layout utilities use: USAGE (kWh) with no UNITS column, a COST column written with a currency sign,
    NOTES, quarter hours, and dates written month first. Made up here: invented lines, not anyone's export."""
    ws = Workspace.create(tmp_path / "ws")
    f = tmp_path / "export.csv"
    f.write_text("Name,FIXTURE PERSON (INVENTED)\nAddress,\"1 FIXTURE STREET (INVENTED), NOWHERE\"\n"
                 "Account Number,0000000000\nService,Service 1\n\n"
                 "TYPE,DATE,START TIME,END TIME,USAGE (kWh),COST,NOTES\n"
                 "Electric usage,7/1/2026,00:00,00:14,0.25,$0.07,\n"
                 "Electric usage,7/1/2026,00:15,00:29,0.5,$0.14,estimated\n"
                 "Electric usage,7/1/2026,00:30,00:44,0.75,$0.21,\n"
                 "Electric usage,7/1/2026,00:45,00:59,1,$0.28,\n", encoding="utf-8")
    r = add(ws, f, label="home", kind="meter", tz="America/Los_Angeles")
    comments, df = typed(ws, r["table"])
    assert list(df.columns) == ["entity", "variable", "ts_utc", "value", "unit", "freq", "source", "retrieved_at",
                                "x_license"]
    assert df["ts_utc"].tolist() == ["2026-07-01T07:00:00Z", "2026-07-01T07:15:00Z", "2026-07-01T07:30:00Z",
                                     "2026-07-01T07:45:00Z"]          # 1 July, month first; Pacific summer time
    assert df["value"].tolist() == ["0.00025", "0.0005", "0.00075", "0.001"] and set(df["freq"]) == {"PT15M"}
    everything = every_text(ws.root)
    for word in ("FIXTURE PERSON", "FIXTURE STREET", "0000000000", "$", "estimated", "Service 1", "COST", "NOTES"):
        assert word not in everything, word
    assert any("5 line(s) above the header row" in c for c in comments)


def test_terms_are_typed_with_their_units_converted_by_the_stated_rule(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    r = add(ws, FIX / "fixture_terms.csv", label="home", kind="terms")
    _c, df = typed(ws, r["table"])
    got = {v: (val, unit) for v, val, unit in zip(df["variable"], df["value"], df["unit"])}
    assert got == {
        "energy_rate_peak": ("0.32", "USD/kWh"),      # 32 cents/kWh
        "energy_rate_offpeak": ("0.12", "USD/kWh"),
        "demand_charge": ("0", "USD/kW-month"),
        "fixed_charge_monthly": ("10", "USD"),
        "peak_start_hour": ("16", "hour"), "peak_end_hour": ("21", "hour"),
        "peak_days_monthly": ("30", "count"),
    }
    assert set(df["ts_utc"]) == {"2026-01-01T00:00:00Z"}
    assert set(df["unit"]) <= ownfile.UNITS
    # a file with no `from` column takes one date for every term
    f = write(tmp_path / "t.csv", "term,value,unit\nenergy_rate,150,USD/MWh\nbattery_power,5,kW\n")
    with pytest.raises(PrivateFileRefused, match="from which date"):
        add(ws, f, label="b", kind="terms")
    add(ws, f, label="b", kind="terms", start="2026-03-01")
    _c, df = typed(ws, "private_b_terms")
    assert df[["variable", "value", "unit", "ts_utc"]].values.tolist() == [
        ["energy_rate", "0.15", "USD/kWh", "2026-03-01T00:00:00Z"],
        ["battery_power", "0.005", "MW", "2026-03-01T00:00:00Z"]]


def test_an_entities_and_an_events_file_are_typed_as_what_they_are(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    e = add(ws, FIX / "fixture_entities.csv", label="fleet", kind="standard")
    v = add(ws, FIX / "fixture_events.csv", label="fleet", kind="standard")
    assert (e["table"], e["shape"]) == ("private_fleet_entities", "entities")
    assert (v["table"], v["shape"]) == ("private_fleet_events", "events")
    for table in (e["table"], v["table"]):
        _c, df = typed(ws, table)
        assert set(df["x_license"]) == {LICENSE} and df["retrieved_at"].str.match(ownfile.TS_RE).all()
        assert check(ws.path_of(table))["fits"]
    # a series file of the reader's own, already in the standard's shape, keeps its columns
    s = write(tmp_path / "mine_all_dispatch.csv",
              "entity,variable,ts_utc,value,unit,freq,source\nmine:battery_1,discharge,2026-09-01T05:00:00Z,10,MW,PT1H,"
              "mine:log\n")
    r = add(ws, s, label="fleet", kind="standard")
    assert (r["table"], r["shape"]) == ("private_fleet_series", "series")
    _c, df = typed(ws, r["table"])
    assert list(df.columns) == ["entity", "variable", "ts_utc", "value", "unit", "freq", "source", "retrieved_at",
                                "x_license"]


def test_every_typed_row_carries_its_source_its_read_time_and_the_license(tmp_path):
    ws = filled(tmp_path)
    add(ws, FIX / "fixture_entities.csv", label="fleet", kind="standard")
    add(ws, FIX / "fixture_events.csv", label="fleet", kind="standard")
    assert len(ws.tables()) == 5
    for table in ws.tables():
        comments, df = typed(ws, table)
        assert len(df) > 0
        assert set(df["x_license"]) == {"private"}, table
        assert (df["source"].str.strip() != "").all(), table
        assert df["retrieved_at"].str.match(ownfile.TS_RE).all(), table
        assert comments[0].startswith("# PRIVATE.") and comments[1].startswith("# License: private."), table
    for table in ("private_home_bills", "private_home_meter", "private_home_terms"):
        _c, df = typed(ws, table)
        assert set(df["source"]) == {table.replace("private_", "private:", 1)}


# ------------------------------------------------------------------------------- nothing identifying is copied

def test_the_readers_file_name_and_folder_are_recorded_nowhere(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    named = tmp_path / "customer_folder_7731" / "acct_9999999999_statement.csv"
    named.parent.mkdir()
    shutil.copyfile(FIX / "fixture_bills.csv", named)
    r = add(ws, named, label="home", kind="bills", state="TX")
    everything = every_text(ws.root) + repr(r["summary"]) + str(r["report"]["notes"])
    for word in ("9999999999", "acct_", "statement", "customer_folder_7731", "fixture_bills"):
        assert word not in everything
    log = pd.read_csv(ws.root / "log.csv")
    assert log.columns.tolist() == ["at_utc", "action", "table", "shape", "rows", "detail"]
    assert log.iloc[0][["action", "table", "shape", "rows"]].tolist() == ["add", "private_home_bills", "series", 12]


def test_a_column_the_kind_does_not_name_is_refused_not_dropped(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    f = write(tmp_path / "b.csv", "account,period_start,period_end,kwh,amount_usd\n"
                                  "1234567890,2026-01-01,2026-01-31,500,80\n")
    with pytest.raises(PrivateFileRefused, match="also holds account") as exc:
        add(ws, f, label="home", kind="bills")
    assert "1234567890" not in str(exc.value)
    assert ws.tables() == [] and "1234567890" not in every_text(ws.root)


@pytest.mark.parametrize("label", ["Home", "12 Main St", "a" * 21, "", "home-1", "ho me"])
def test_a_label_is_a_short_plain_name(tmp_path, label):
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateFileRefused, match="label"):
        add(ws, FIX / "fixture_bills.csv", label=label, kind="bills")


# ---------------------------------------------------------------------------------- each misfit, said in words

BILL_HEAD = "period_start,period_end,kwh,amount_usd\n"


@pytest.mark.parametrize("body, said", [
    ("2026-01-01,2026-01-31,\"1,200\",80\n", "not a plain number"),
    ("2026-01-01,2026-01-31,500,$80.00\n", "not a plain number"),
    ("01/01/2026,2026-01-31,500,80\n", "Write a date as 2026-09-01"),
    ("2026-02-30,2026-03-31,500,80\n", "not a real date"),
    ("2026-01-31,2026-01-01,500,80\n", "ends .* before it starts"),
    ("2026-01-01,2026-06-30,500,80\n", "181 days"),
    ("2026-01-01,2026-01-31,-5,80\n", "zero or more"),
    ("2026-01-01,2026-01-31,500,80\n2026-01-31,2026-02-28,400,70\n", "two bills cover 2026-01-31"),
])
def test_a_bills_file_that_does_not_fit_is_refused_in_words(tmp_path, body, said):
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateFileRefused, match=said):
        add(ws, write(tmp_path / "b.csv", BILL_HEAD + body), label="home", kind="bills")
    assert ws.tables() == [] and not list(ws.private.iterdir())


def test_a_spreadsheets_empty_columns_and_rows_are_passed_over(tmp_path):
    """A spreadsheet saves the empty columns to the right of a table and the empty rows under it. Neither is a column
    or a row: the file types as the table the plain file gives."""
    ws = Workspace.create(tmp_path / "ws")
    add(ws, write(tmp_path / "a.csv", BILL_HEAD + "2026-01-01,2026-01-31,500,80\n"), label="one", kind="bills")
    saved = "period_start,period_end,kwh,amount_usd,,\n2026-01-01,2026-01-31,500,80,,\n,,,,,\n,,,,,\n"
    add(ws, write(tmp_path / "b.csv", saved), label="two", kind="bills")
    keep = ["variable", "ts_utc", "value", "unit", "freq", "x_period_end"]
    one, two = typed(ws, "private_one_bills")[1][keep], typed(ws, "private_two_bills")[1][keep]
    assert len(one) == 2 and one.equals(two)


@pytest.mark.parametrize("text, said", [
    # a column without a name that holds a value is not passed over
    ("period_start,period_end,kwh,amount_usd,\n2026-01-01,2026-01-31,500,80,note\n", "column 5 has no name"),
    # the name that appears twice is named, and no other
    ("period_start,period_end,kwh,kwh,amount_usd\n2026-01-01,2026-01-31,500,500,80\n", "more than once: kwh. Keep"),
    # a blank line is passed over by the parser: the refusal still names the row's own line in the file
    # (one line of the test's own header, the header row, a row, a blank line, the row at fault)
    (BILL_HEAD + "2026-01-01,2026-01-31,500,80\n\n2026-02-01,2026-02-28,x,70\n", "line 5: kwh"),
    # an empty row between two bills is a fault of the file, said with its line
    (BILL_HEAD + "2026-01-01,2026-01-31,500,80\n,,,\n2026-02-01,2026-02-28,400,70\n", "line 4: period_start is ''"),
])
def test_a_spreadsheets_other_leavings_are_refused_with_their_place(tmp_path, text, said):
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateFileRefused, match=said):
        add(ws, write(tmp_path / "b.csv", text), label="home", kind="bills")
    assert ws.tables() == [] and not list(ws.private.iterdir())


@pytest.mark.parametrize("body, kw, said", [
    ("start,kwh\n2026-07-01 00:00,1\n2026-07-01 01:00,1\n", {}, "name no zone"),
    ("start,kwh\n2026-07-01 00:00,1\n2026-07-01 01:00,1\n", {"tz": "Mars/Olympus"}, "could not be put on the clock"),
    ("start,kwh\n2026-03-08 02:30,1\n2026-03-08 03:30,1\n", {"tz": "America/Chicago"}, "could not be put on the clock"),
    ("start,kwh\n07/01/2026 00:00,1\n", {"tz": "America/Chicago"}, "Write the start of each interval"),
    ("start,kwh\n2026-07-01T05:00:00Z,1\n2026-07-01T05:00:00Z,2\n", {}, "appears twice"),
    ("start,kwh\n2026-07-01T05:00:00Z,1\n2026-07-01T05:05:00Z,2\n", {}, "5 minutes apart"),
    ("start,kwh\n2026-07-01T05:00:00Z,1\n2026-07-01T06:00:00Z,2\n2026-07-01T07:00:00Z,2\n2026-07-01T07:20:00Z,2\n", {},
     "does not start on the 60-minute grid"),
    ("when,kwh\n2026-07-01T05:00:00Z,1\n", {}, "no header row found"),
    ("TYPE,DATE,START TIME,END TIME,USAGE,UNITS\nElectric usage,2026-07-01,00:00,00:59,1,therms\n",
     {"tz": "America/Chicago"}, "reads kWh only"),
])
def test_a_meter_file_that_does_not_fit_is_refused_in_words(tmp_path, body, kw, said):
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateFileRefused, match=said):
        add(ws, write(tmp_path / "m.csv", body), label="home", kind="meter", **kw)
    assert ws.tables() == []


def test_the_hour_that_happens_twice_written_once_asks_which_it_is(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    f = write(tmp_path / "m.csv", "start,kwh\n2026-11-01 00:00,1\n2026-11-01 01:00,2\n2026-11-01 02:00,4\n")
    with pytest.raises(PrivateFileRefused, match="ambiguous='first'"):
        add(ws, f, label="home", kind="meter", tz="America/Chicago")
    add(ws, f, label="home", kind="meter", tz="America/Chicago", ambiguous="second")
    _c, df = typed(ws, "private_home_meter")
    assert df["ts_utc"].tolist() == ["2026-11-01T05:00:00Z", "2026-11-01T07:00:00Z", "2026-11-01T08:00:00Z"]


@pytest.mark.parametrize("body, said", [
    ("term,value,unit,from\nenergy_price,0.2,USD/kWh,2026-01-01\n", "is not one this kind reads"),
    ("term,value,unit,from\ndemand_charge,12,USD/kW,2026-01-01\n", "is written in USD/kW-month"),
    ("term,value,unit,from\nenergy_rate,0.2,USD/kWh,2026-01-01\nenergy_rate,0.3,USD/kWh,2026-01-01\n", "given twice"),
    ("term,value,unit,from\nenergy_rate,\"0,20\",USD/kWh,2026-01-01\n", "not a plain number"),
])
def test_a_terms_file_that_does_not_fit_is_refused_in_words(tmp_path, body, said):
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateFileRefused, match=said):
        add(ws, write(tmp_path / "t.csv", body), label="home", kind="terms")
    assert ws.tables() == []


def test_a_standard_file_that_does_not_fit_is_refused_with_its_report(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    f = write(tmp_path / "things.csv", "entity_id,entity_type,name,source\nplant one,house,Fixture,mine:list\n")
    with pytest.raises(PrivateFileRefused) as exc:
        add(ws, f, label="fleet", kind="standard")
    report = exc.value.report
    assert {e["check"] for e in report["errors"]} == {"entity_id_format", "entity_type_vocabulary"}
    assert "file_name_pattern" not in str(exc.value)  # the typed table gets its own name
    assert ws.tables() == []


def test_a_table_is_typed_again_only_when_asked(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
    with pytest.raises(PrivateFileRefused, match="already holds private_home_bills"):
        add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
    add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="CA", replace=True)
    _c, df = typed(ws, "private_home_bills")
    assert set(df["geo"]) == {"US-CA"}


def test_the_readers_own_file_is_left_as_it_was(tmp_path):
    import hashlib

    ws = Workspace.create(tmp_path / "ws")
    before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in FIX.glob("fixture_*.csv")}
    filled(tmp_path / "again")
    assert before == {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in FIX.glob("fixture_*.csv")}
    assert ws.tables() == []


# ------------------------------------------------------------------------------------- the entities and events checks

def test_check_types_a_file_from_its_header_row(tmp_path):
    assert check(FIX / "fixture_entities.csv")["shape"] == "entities"
    assert check(FIX / "fixture_events.csv")["shape"] == "events"
    s = write(tmp_path / "mine_all_prices.csv", "entity,variable,ts_utc,value,unit,source\nmine:hub,price,"
                                                "2026-09-01T05:00:00Z,31.5,USD/MWh,mine:desk\n")
    r = check(s)
    assert r["shape"] == "series" and r["fits"]
    assert "Nothing was sent" in str(check(FIX / "fixture_events.csv"))


@pytest.mark.parametrize("header, row, checks", [
    ("entity_id,entity_type,name,source", "mine:p1,plant,P,", {"source_present"}),
    ("entity_id,entity_type,name,geo,lat,lon,source", "mine:p1,plant,P,Texas,95,,mine:l",
     {"geo_format", "lat_range", "lat_lon_pair"}),
    ("entity_id,entity_type,name,capacity_mw,status,status_date,source", "mine:p1,plant,P,ten,running,2026-13-01,mine:l",
     {"capacity_mw_numeric", "status_vocabulary", "status_date_parse"}),
    ("entity_id,entity_type,source,name", "mine:p1,plant,mine:l,P", {"required_order"}),
    ("entity_id,entity_type,name,source,source_url", "mine:p1,plant,P,mine:l,C:/Users/someone/file.pdf",
     {"source_url_format"}),
])
def test_an_entities_misfit_is_named_as_the_validator_names_it(tmp_path, header, row, checks):
    f = write(tmp_path / "mine_things.csv", header + "\n" + row + "\n")
    r = check(f)
    assert r["shape"] == "entities" and not r["fits"]
    assert {e["check"] for e in r["errors"]} == checks
    assert all(e["change"] for e in r["errors"])


@pytest.mark.parametrize("header, row, checks", [
    ("event_id,event_date,event_type,source", "mine:c1,03/01/2026,ppa,mine:f", {"event_date_format"}),
    ("event_id,event_date,event_type,mw,price,currency,source", "mine:c1,2026-03-01,ppa,ten,41.5,dollars,mine:f",
     {"mw_numeric", "currency_format"}),
    ("event_id,event_date,event_type,source", ",2026-03-01,,mine:f", {"event_id_missing", "event_type_present"}),
    ("event_id,event_date,event_type,source,source_url", "mine:c1,2026-03-01,ppa,mine:f,file:///C:/contract.pdf",
     {"source_url_format"}),
])
def test_an_events_misfit_is_named_as_the_validator_names_it(tmp_path, header, row, checks):
    f = write(tmp_path / "mine_deals.csv", header + "\n" + row + "\n")
    r = check(f)
    assert r["shape"] == "events" and not r["fits"]
    assert {e["check"] for e in r["errors"]} == checks


# --------------------------------------------------------------------------------- held to the validator in a clone

def _validator():
    if not VALIDATOR.is_file():
        pytest.skip("not a clone of the repository: no warehouse/validate/erw_validate.py beside the package")
    spec = importlib.util.spec_from_file_location("erw_validate_for_private", VALIDATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_lists_are_the_validators():
    v = _validator()
    assert shapes.ENTITY_TYPES == frozenset(v.ENTITY_TYPES)
    assert shapes.ENTITY_STATUS == frozenset(v.ENTITY_STATUS)
    assert shapes.ENTITIES_COLS == v.ENTITIES_COLS and shapes.EVENTS_COLS == v.EVENTS_COLS
    assert shapes.ENTITIES_REQUIRED == v.ENTITIES_REQUIRED
    # the one column the validator requires of an events row and a private table may leave empty
    assert [c for c in v.EVENTS_REQUIRED if c not in shapes.EVENTS_REQUIRED] == ["source_url"]
    for _name, (_variable, units, _what) in intake.TERMS.items():
        for _written, (unit, _factor) in units.items():
            assert unit in v.UNITS


def test_the_typed_tables_pass_the_warehouses_own_validator(tmp_path):
    v = _validator()
    ws = filled(tmp_path)
    add(ws, FIX / "fixture_entities.csv", label="fleet", kind="standard")
    add(ws, FIX / "fixture_events.csv", label="fleet", kind="standard")
    for table in ws.tables():
        result = v.validate(str(ws.path_of(table)))
        errors = {e["check"] if isinstance(e, dict) else str(e).split(":")[0] for e in result["errors"]}
        if table.endswith("_events"):
            # the stated difference: a private document has no public address
            assert errors == {"source_url_present"}, (table, result["errors"])
        else:
            assert not errors, (table, result["errors"])
