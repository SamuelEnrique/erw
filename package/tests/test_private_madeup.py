"""Chain 915 (session 24007): an answer made from made-up files says so in its first lines.

A reader who tries the private path on the example files of package/tests/fixtures/private gets an answer full of
figures. Those figures are nobody's. So that such an answer is never read, copied or quoted as a finding: a file
that says FIXTURE or MADE UP in its first lines is typed into a table whose header keeps one fixed line, a copy of a
public table whose own header says so is known as such, and every run that reads either opens its answer with the
fact and writes it in run.json. A file that says nothing of itself gets no such line.

Every file read here is a fixture or is written by the test: invented numbers, not data.

    python -m pytest package/tests/test_private_madeup.py -v
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, PUBLIC_TABLES, filled  # noqa: E402

import erw.private.public  # noqa: E402, F401
from erw.private import Workspace, add, pull, run_battery, run_bills, run_load, run_meter  # noqa: E402
from erw.private.workspace import MADE_UP_LINE, MADE_UP_WORDS  # noqa: E402

HISTORY = "ercot_all_hub_prices_history"
CLOSING = "So this answer is a demonstration of the form, not a finding."


def unmarked(tmp_path, name):
    """A copy of a fixture whose first line no longer says what it is: it stands for a file that says nothing of
    itself, as a reader's own file does. It stays under the test's temporary folder."""
    lines = (FIX / name).read_text(encoding="utf-8").splitlines()
    assert any(w in lines[0] for w in MADE_UP_WORDS), name
    lines[0] = "# a file written by a test, to stand for one that says nothing of itself"
    assert not any(w in text for text in lines[:30] for w in MADE_UP_WORDS), name
    folder = tmp_path / "unmarked"
    folder.mkdir(exist_ok=True)
    out = folder / name.replace("fixture_", "plain_")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return out


def opening(answer):
    """The lines of an answer between its second line (PRIVATE ...) and the line that begins 'Made '."""
    lines = answer.splitlines()
    assert lines[1].startswith("PRIVATE. ")
    end = next(i for i, x in enumerate(lines) if x.startswith("Made "))
    return lines[2:end]


def manifest(result):
    return json.loads((Path(result["folder"]) / "run.json").read_text(encoding="utf-8"))


def test_a_typed_fixture_keeps_one_fixed_line_and_none_of_the_files_own_words(tmp_path):
    ws = filled(tmp_path)
    for table in ("private_home_bills", "private_home_meter", "private_home_terms"):
        head = [x for x in ws.path_of(table).read_text(encoding="utf-8").splitlines() if x.startswith("#")]
        assert head[-1] == MADE_UP_LINE, table
        assert sum(1 for x in head if "FIXTURE" in x) == 1, table
        assert "package/tests" not in "\n".join(head), table      # the file's own first line is not copied
    plain = Workspace.create(tmp_path / "plain")
    add(plain, unmarked(tmp_path, "fixture_bills.csv"), label="home", kind="bills", state="TX")
    text = plain.path_of("private_home_bills").read_text(encoding="utf-8")
    assert MADE_UP_LINE not in text and "FIXTURE" not in text


def test_every_run_on_the_fixtures_opens_by_saying_they_are_made_up(tmp_path):
    ws = filled(tmp_path)
    add(ws, FIX / "fixture_contract.csv", label="site1", kind="terms", state="TX")
    pull(ws, HISTORY, from_file=FIX / f"fixture_public_{HISTORY}.csv")
    runs = {"bills": run_bills(ws, "home"), "battery": run_battery(ws, "home", battery_kw=5, battery_kwh=10),
            "load": run_load(ws, "site1"), "meter": run_meter(ws, "home")}
    for name, r in runs.items():
        said = opening(r["answer"])
        assert said[0].startswith("FIXTURE. The file typed as private_"), name
        assert "these are not anyone's figures." in said[0], name
        assert said[-1] == CLOSING, name
        assert manifest(r)["made_up"] is True, name
        written = (Path(r["folder"]) / "answer.txt").read_text(encoding="utf-8")
        assert CLOSING in written, name
    # a run that reads public copies names the made-up ones; the battery run reads none
    assert "FIXTURE. The copy of eia_retail_electricity_prices, ercot_peak_premium_monthly says in its header" \
        in opening(runs["bills"]["answer"])[1]
    assert f"FIXTURE. The copy of {HISTORY} says in its header" in opening(runs["meter"]["answer"])[1]
    assert "FIXTURE. The copy of ercot_peak_premium_monthly says in its header" in opening(runs["load"]["answer"])[1]
    assert len(opening(runs["battery"]["answer"])) == 2
    assert "private_home_terms, private_home_meter" in opening(runs["battery"]["answer"])[0]


def test_files_that_say_nothing_of_themselves_get_no_such_line(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, unmarked(tmp_path, "fixture_bills.csv"), label="home", kind="bills", state="TX")
    add(ws, unmarked(tmp_path, "fixture_meter.csv"), label="home", kind="meter", tz="America/Chicago", state="TX")
    add(ws, unmarked(tmp_path, "fixture_terms.csv"), label="home", kind="terms")
    add(ws, unmarked(tmp_path, "fixture_contract.csv"), label="site1", kind="terms", state="TX")
    for t in list(PUBLIC_TABLES) + [HISTORY]:
        f = unmarked(tmp_path, f"fixture_public_{t}.csv")
        named = f.with_name(f"{t}.csv")
        f.replace(named)
        pull(ws, t, from_file=named)
    for name, r in (("bills", run_bills(ws, "home")), ("battery", run_battery(ws, "home", battery_kw=5,
                                                                                battery_kwh=10)),
                    ("load", run_load(ws, "site1")), ("meter", run_meter(ws, "home"))):
        assert opening(r["answer"]) == [], name
        assert "FIXTURE" not in r["answer"] and CLOSING not in r["answer"], name
        assert manifest(r)["made_up"] is False, name


def test_one_made_up_side_is_enough_and_only_that_side_is_named(tmp_path):
    # the reader's own file beside a made-up copy of the public table
    ws = Workspace.create(tmp_path / "ws")
    add(ws, unmarked(tmp_path, "fixture_meter.csv"), label="home", kind="meter", tz="America/Chicago", state="TX")
    pull(ws, HISTORY, from_file=FIX / f"fixture_public_{HISTORY}.csv")
    r = run_meter(ws, "home")
    said = opening(r["answer"])
    assert len(said) == 2 and said[0].startswith(f"FIXTURE. The copy of {HISTORY}") and said[1] == CLOSING
    assert manifest(r)["made_up"] is True
    # a made-up meter beside a copy that says nothing of itself
    ws2 = Workspace.create(tmp_path / "ws2")
    add(ws2, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
    f = unmarked(tmp_path, f"fixture_public_{HISTORY}.csv")
    named = f.with_name(f"{HISTORY}.csv")
    f.replace(named)
    pull(ws2, HISTORY, from_file=named)
    said = opening(run_meter(ws2, "home")["answer"])
    assert len(said) == 2 and said[0].startswith("FIXTURE. The file typed as private_home_meter") and said[1] == CLOSING


@pytest.mark.parametrize("second", ["# MADE UP for a demonstration", "# an example. FIXTURE.", "#FIXTURE"])
def test_the_words_are_read_in_a_comment_line_of_the_files_first_lines(tmp_path, second):
    body = (FIX / "fixture_bills.csv").read_text(encoding="utf-8").splitlines()[1:]
    f = tmp_path / "bills.csv"
    f.write_text("\n".join(["# invented numbers written by a test, not data", second] + body) + "\n",
                 encoding="utf-8")
    ws = Workspace.create(tmp_path / "ws")
    add(ws, f, label="home", kind="bills", state="TX")
    assert MADE_UP_LINE in ws.path_of("private_home_bills").read_text(encoding="utf-8")


def test_the_word_in_a_row_of_the_file_is_not_read_as_the_file_speaking_of_itself(tmp_path):
    # a file of deals whose rows hold the word in a party's name: the file does not say it is made up, a row does
    lines = unmarked(tmp_path, "fixture_events.csv").read_text(encoding="utf-8").splitlines()
    assert lines[1].startswith("event_id,")
    lines[2:] = [x.replace("Fixture buyer", "ACME LIGHT FIXTURE CO") for x in lines[2:]]
    assert all("FIXTURE" in x for x in lines[2:])
    f = tmp_path / "deals.csv"
    f.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ws = Workspace.create(tmp_path / "ws")
    v = add(ws, f, label="fleet", kind="standard")
    text = ws.path_of(v["table"]).read_text(encoding="utf-8")
    assert MADE_UP_LINE not in text and "ACME LIGHT FIXTURE CO" in text
    # and the fixture itself, which says so in its first line, is known
    ws2 = Workspace.create(tmp_path / "ws2")
    v = add(ws2, FIX / "fixture_events.csv", label="fleet", kind="standard")
    assert MADE_UP_LINE in ws2.path_of(v["table"]).read_text(encoding="utf-8")


def test_an_export_whose_first_line_says_it_is_invented_is_known_as_made_up(tmp_path):
    first = (FIX / "fixture_meter_export.csv").read_text(encoding="utf-8").splitlines()[0]
    assert first.startswith("Name,") and "FIXTURE" in first          # not a comment line: the export's own first line
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_meter_export.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
    assert MADE_UP_LINE in ws.path_of("private_home_meter").read_text(encoding="utf-8")
