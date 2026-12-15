"""Chain 915 (session 24008): placing a copy of a public table from a file on the machine, with dates and at length.

`pull --from-file` is how a public table reaches a workspace on a machine that already holds it, and on
14 December 2026 the only way the long interval price table does. What these hold: that a start and an end keep the
rows starting in [start, end), as the erw package's own readers do, and are not passed over in silence; that a file
too long to hold whole is copied in pieces to the same rows as a short one, checked, and leaves nothing behind when
it is refused; that a copy too long to check whole says in its header how much of it was checked; and that the step
opens no connection and writes only in the workspace.

A scale trial is not a test here: on 14 December 2026 a file of 3,141,360 invented rows in the table's shape was
placed whole in 23.5 seconds with 206 MB held at the most, on the laptop that wrote this (it held about 216 MB for
a tenth of it before the copy was made in pieces).

Every file read here is a fixture: invented numbers, not data.

    python -m pytest package/tests/test_private_pull.py -v
"""

import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, Watch  # noqa: E402

import erw.private.public as public_module  # noqa: E402
from erw.private import Workspace, add, pull, run_meter  # noqa: E402
from erw.private.workspace import PrivateWorkspaceRefused  # noqa: E402

HISTORY = "ercot_all_hub_prices_history"
FILE = FIX / f"fixture_public_{HISTORY}.csv"


def fixture_rows():
    with open(FILE, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(x for x in f if not x.startswith("#")))


def placed(ws):
    """(comment lines, data lines with the header row) of the copy in the workspace."""
    lines = (ws.public / f"{HISTORY}.csv").read_text(encoding="utf-8").splitlines()
    return [x for x in lines if x.startswith("#")], [x for x in lines if not x.startswith("#")]


def long(monkeypatch, piece=50, whole=500000):
    """Every file is a long one: copied in pieces of `piece` rows."""
    monkeypatch.setattr(public_module, "LONG_BYTES", 0)
    monkeypatch.setattr(public_module, "PIECE", piece)
    monkeypatch.setattr(public_module, "CHECK_WHOLE", whole)


@pytest.mark.parametrize("pieces", [False, True])
def test_a_start_and_an_end_keep_the_rows_starting_between_them(tmp_path, monkeypatch, pieces):
    if pieces:
        long(monkeypatch)
    rows = fixture_rows()
    ws = Workspace.create(tmp_path / "ws")
    r = pull(ws, HISTORY, start="2026-07-02", end="2026-07-03", from_file=FILE)
    expected = [x for x in rows if "2026-07-02T00:00:00Z" <= x["ts_utc"] < "2026-07-03T00:00:00Z"]
    assert 0 < len(expected) < len(rows) and r["rows"] == len(expected)
    comments, data = placed(ws)
    assert len(data) == len(expected) + 1
    assert "Kept: rows starting from 2026-07-02 to before 2026-07-03 (UTC)." in comments[0]
    stamps = [x.split(",")[2] for x in data[1:]]
    assert min(stamps) == "2026-07-02T00:00:00Z" and max(stamps) == "2026-07-02T23:45:00Z"
    # one side alone
    r = pull(ws, HISTORY, start="2026-07-03", from_file=FILE)
    assert r["rows"] == sum(1 for x in rows if x["ts_utc"] >= "2026-07-03T00:00:00Z")
    assert "Kept: rows starting from 2026-07-03 (UTC)." in placed(ws)[0][0]
    r = pull(ws, HISTORY, end="2026-07-02", from_file=FILE)
    assert r["rows"] == sum(1 for x in rows if x["ts_utc"] < "2026-07-02T00:00:00Z")
    assert "Kept: rows starting before 2026-07-02 (UTC)." in placed(ws)[0][0]
    # and without either, every row, with no such words
    r = pull(ws, HISTORY, from_file=FILE)
    assert r["rows"] == len(rows) and "Kept:" not in placed(ws)[0][0]
    log = (ws.root / "log.csv").read_text(encoding="utf-8")
    assert "rows starting from 2026-07-02 to before 2026-07-03 (UTC)" in log


@pytest.mark.parametrize("pieces", [False, True])
def test_dates_that_keep_nothing_or_make_no_span_are_refused(tmp_path, monkeypatch, pieces):
    if pieces:
        long(monkeypatch)
    ws = Workspace.create(tmp_path / "ws")
    with pytest.raises(PrivateWorkspaceRefused, match="holds no rows starting from 2027-01-01"):
        pull(ws, HISTORY, start="2027-01-01", from_file=FILE)
    with pytest.raises(PrivateWorkspaceRefused, match="start 2026-07-03 is not before end 2026-07-02"):
        pull(ws, HISTORY, start="2026-07-03", end="2026-07-02", from_file=FILE)
    with pytest.raises(PrivateWorkspaceRefused, match="is not before"):
        pull(ws, HISTORY, start="2026-07-02", end="2026-07-02", from_file=FILE)
    with pytest.raises(PrivateWorkspaceRefused, match="has no ts_utc column"):
        pull(ws, "my_plants", start="2026-01-01", from_file=FIX / "fixture_entities.csv")
    assert list(ws.public.iterdir()) == []                    # nothing placed, nothing left behind


def test_a_long_file_is_copied_in_pieces_to_the_same_rows(tmp_path, monkeypatch):
    short = Workspace.create(tmp_path / "short")
    pull(short, HISTORY, from_file=FILE)
    long(monkeypatch)
    ws = Workspace.create(tmp_path / "ws")
    with Watch(monkeypatch) as w:
        r = pull(ws, HISTORY, from_file=FILE)
    assert w.sockets == [] and w.outside(ws.root) == []
    assert r["rows"] == len(fixture_rows()) == 385
    comments, data = placed(ws)
    assert data == placed(short)[1]                            # row for row what the short way writes
    assert not any("A long copy" in c for c in comments)       # 385 rows: checked whole
    assert any("FIXTURE" in c for c in comments)               # the file's own header is kept
    assert [p.name for p in ws.public.iterdir()] == [f"{HISTORY}.csv"]
    log = (ws.root / "log.csv").read_text(encoding="utf-8").splitlines()[-1]
    assert "in pieces" in log and ",385," in log


def test_the_meter_run_gives_the_same_figures_on_a_copy_made_in_pieces(tmp_path, monkeypatch):
    def figures(folder):
        ws = Workspace.create(folder)
        add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
        pull(ws, HISTORY, start="2026-07-01", from_file=FILE)
        return run_meter(ws, "home")["sums"]

    whole = figures(tmp_path / "a")
    long(monkeypatch, piece=7)
    assert figures(tmp_path / "b") == whole


def test_a_copy_too_long_to_check_whole_says_how_much_was_checked(tmp_path, monkeypatch):
    long(monkeypatch, piece=50, whole=100)
    ws = Workspace.create(tmp_path / "ws")
    r = pull(ws, HISTORY, from_file=FILE)
    comments, data = placed(ws)
    assert r["rows"] == 385 and len(data) == 386
    assert comments[0].startswith("# PUBLIC. A copy of the ERW table")
    assert comments[1] == ("# A long copy (385 rows): checked against the standard on its first 50 rows when it was "
                           "placed, not on every row.")
    assert [p.name for p in ws.public.iterdir()] == [f"{HISTORY}.csv"]
    # a run reads it as it reads any copy pull placed
    add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
    assert run_meter(ws, "home")["sums"]["priced"] == 71


def test_a_long_file_that_is_refused_leaves_nothing_behind(tmp_path, monkeypatch):
    long(monkeypatch)
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
    with pytest.raises(PrivateWorkspaceRefused, match="a private table of a workspace"):
        pull(ws, HISTORY, from_file=ws.path_of("private_home_bills"))
    with pytest.raises(PrivateWorkspaceRefused, match="does not fit the ERW standard"):
        pull(ws, HISTORY, from_file=FIX / "fixture_bills.csv")       # four columns of a bill: not a table
    ragged = tmp_path / "ragged.csv"
    lines = FILE.read_text(encoding="utf-8").splitlines()
    lines[200] += ",one,field,too,many"
    ragged.write_text("\n".join(lines) + "\n", encoding="utf-8")
    with pytest.raises(PrivateWorkspaceRefused, match="cannot be read as a CSV"):
        pull(ws, HISTORY, from_file=ragged)
    with pytest.raises(PrivateWorkspaceRefused, match="no such file"):
        pull(ws, HISTORY, from_file=tmp_path / "nowhere.csv")
    assert list(ws.public.iterdir()) == []
    # and a copy already placed is still there after a refusal
    pull(ws, HISTORY, from_file=FILE)
    before = (ws.public / f"{HISTORY}.csv").read_bytes()
    with pytest.raises(PrivateWorkspaceRefused):
        pull(ws, HISTORY, from_file=ragged)
    assert (ws.public / f"{HISTORY}.csv").read_bytes() == before
    assert [p.name for p in ws.public.iterdir()] == [f"{HISTORY}.csv"]


@pytest.mark.parametrize("pieces", [False, True])
def test_a_copy_placed_again_from_a_placed_copy_keeps_its_lines_and_says_what_was_kept(tmp_path, monkeypatch, pieces):
    first = Workspace.create(tmp_path / "first")
    pull(first, HISTORY, from_file=FILE)
    if pieces:
        long(monkeypatch)
    ws = Workspace.create(tmp_path / "ws")
    r = pull(ws, HISTORY, start="2026-07-02", from_file=first.public / f"{HISTORY}.csv")
    comments, data = placed(ws)
    assert comments[:5] == placed(first)[0][:5]                # the first placing's own lines, version line included
    assert comments[-1].startswith("# Placed again at ") and "keeping rows starting from 2026-07-02 (UTC)" in comments[-1]
    assert comments[-1].endswith(f": {r['rows']} rows.") and len(data) == r["rows"] + 1
    assert sum(1 for c in comments if c.startswith("# PUBLIC")) == 1
