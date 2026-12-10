"""Chain 830 (session 15401): a reader's own file, checked on the reader's machine (erw/ownfile.py).

What these hold: that the check and the read open no socket (the test fails if one opens, and a test shows the guard
does catch a real request); that the module imports only the standard library and pandas; that nothing is written and
the file is left as it was; that each misfit is named as the validator names it, with a sentence that says what to
change; that in a clone the rules are the validator's (the unit vocabulary, the columns, the verdict on a set of
files); and that the README's worked example runs as it is written.

Every file here is made up by the test in a temporary folder, to be checked for its form. None is data, none is
written into the repository.

    python -m pytest package/tests/test_ownfile.py -v
"""

import ast
import hashlib
import importlib.util
import re
import socket
import urllib.request
from pathlib import Path

import pandas as pd
import pytest

import erw
from erw import ownfile

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / "warehouse" / "validate" / "erw_validate.py"
README = ROOT / "package" / "README.md"
MADE_UP = "# MADE UP by package/tests/test_ownfile.py to be checked for its form: invented numbers, not data.\n"


# ---------------------------------------------------------------------------------------------------- the guard

class SocketOpened(AssertionError):
    pass


@pytest.fixture
def no_sockets(monkeypatch):
    """Any socket opened while the fixture holds fails the test."""
    opened = []

    class Refused(socket.socket):
        def __init__(self, *a, **k):
            opened.append(("socket", a))
            raise SocketOpened("a socket was opened")

    def refuse(name):
        def f(*a, **k):
            opened.append((name, a))
            raise SocketOpened(f"{name} was called")
        return f

    monkeypatch.setattr(socket, "socket", Refused)
    for name in ("create_connection", "getaddrinfo", "gethostbyname", "socketpair", "fromfd"):
        if hasattr(socket, name):
            monkeypatch.setattr(socket, name, refuse(name))
    yield opened
    assert opened == [], f"a socket was opened: {opened}"


def test_the_guard_catches_a_real_request(monkeypatch):
    """The guard is not empty: under it, a socket and an ordinary request both fail before anything is sent."""
    opened = []

    def refuse(*a, **k):
        opened.append(a)
        raise SocketOpened("a socket was opened")

    monkeypatch.setattr(socket, "socket", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)
    monkeypatch.setattr(socket, "getaddrinfo", refuse)
    with pytest.raises(SocketOpened):
        socket.socket()
    with pytest.raises(SocketOpened):
        urllib.request.urlopen("http://127.0.0.1:9/never", timeout=1)
    assert len(opened) == 2


# ------------------------------------------------------------------------------------------------ made-up files

def frame(unit="MW", variable="net_dispatch", hours=48):
    ts = pd.date_range("2025-07-07T00:00:00Z", periods=hours, freq="h")
    return pd.DataFrame({
        "entity": "madeup:battery_1",
        "variable": variable,
        "ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "value": [f"{(1.0 if h.hour < 4 else -1.0 if 9 <= h.hour < 13 else 0.0):.1f}" for h in ts],
        "unit": unit,
        "freq": "PT1H",
        "source": "madeup:test",
    })


def write(folder, df, name="madeup_battery_dispatch.csv", comment=MADE_UP, **kw):
    p = Path(folder) / name
    with open(p, "w", encoding=kw.pop("encoding", "utf-8"), newline="") as f:
        f.write(comment)
        df.to_csv(f, index=False, **kw)
    return p


def checks(report, level="errors"):
    return sorted({e["check"] for e in report[level]})


# each: name, how the good frame is changed, the level, the check it must give, words its sentence must hold
def _rename_ts(d): return d.rename(columns={"ts_utc": "timestamp"})
def _no_zone(d): return d.assign(ts_utc=d["ts_utc"].str.replace("T", " ").str.replace(":00Z", ""))
def _offset(d): return d.assign(ts_utc=d["ts_utc"].str.replace("Z", "-05:00"))
def _date_only(d): return d.head(1).assign(ts_utc="2025-07-07", freq="P1D")
def _us_dates(d): return d.head(1).assign(ts_utc="7/7/2025 0:00")
def _unit_lower(d): return d.assign(unit="mw")
def _unit_dollar(d): return d.assign(unit="$/MWh")
def _unit_kw(d): return d.assign(unit="kW")
def _no_source(d): return d.drop(columns=["source"])
def _blank_unit(d): return d.assign(unit=[""] + ["MW"] * (len(d) - 1))
def _na_value(d): return d.assign(value=["NA"] + list(d["value"][1:]))
def _money_value(d): return d.assign(value=["$1,234.50"] + list(d["value"][1:]))
def _empty_value(d): return d.assign(value=[""] + list(d["value"][1:]))
def _repeat(d): return pd.concat([d, d.head(2)], ignore_index=True)
def _bare_entity(d): return d.assign(entity="battery_1")
def _extra(d): return d.assign(Notes="x")
def _half_past(d): return d.assign(ts_utc=d["ts_utc"].str.replace(":00:00Z", ":30:00Z"))
def _geo(d): return d.assign(geo="Texas")[["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "source"]]
def _order(d): return d[["entity", "variable", "value", "ts_utc", "unit", "freq", "source"]]
def _none(d): return d.head(0)
def _bad_freq(d): return d.assign(freq="hourly")
def _reserved_order(d): return d[["entity", "variable", "ts_utc", "value", "source", "unit", "freq"]]
def _month_13(d): return d.head(1).assign(ts_utc="2025-13-07T00:00:00Z")
def _wide(d): return pd.DataFrame({"timestamp": d["ts_utc"], "battery_1": d["value"], "battery_2": d["value"]})


CASES = [
    ("timestamp column", _rename_ts, "errors", "required_columns", ["Rename `timestamp` to `ts_utc`"]),
    ("no zone", _no_zone, "errors", "ts_utc_format", ["name no zone", "daylight saving"]),
    ("an offset", _offset, "errors", "ts_utc_format", ["offset", "utc=True"]),
    ("a date", _date_only, "errors", "ts_utc_format", ["T00:00:00Z"]),
    ("day or month first", _us_dates, "errors", "ts_utc_format", ["exact format"]),
    ("month 13", _month_13, "errors", "ts_utc_parse", ["month 13"]),
    ("unit in lower case", _unit_lower, "errors", "unit_vocabulary", ["'MW'"]),
    ("a dollar sign", _unit_dollar, "errors", "unit_vocabulary", ["'USD/MWh'"]),
    ("kW", _unit_kw, "errors", "unit_vocabulary", ["divide by 1,000"]),
    ("no source", _no_source, "errors", "source_present", ["Add a column `source`"]),
    ("an empty unit", _blank_unit, "errors", "unit_present", ["Fill `unit`"]),
    ("NA", _na_value, "errors", "value_numeric", ["omit those rows"]),
    ("a currency sign", _money_value, "errors", "value_numeric", ["plain numbers"]),
    ("an empty value", _empty_value, "errors", "value_missing", ["omitted row"]),
    ("a row twice", _repeat, "errors", "duplicate_key", ["daylight saving"]),
    ("half past", _half_past, "errors", "ts_freq_alignment", ["grid"]),
    ("geo in words", _geo, "errors", "geo_format", ["US-TX"]),
    ("value before ts_utc", _order, "errors", "required_order", ["required columns first"]),
    ("no rows", _none, "errors", "empty", ["at least one"]),
    ("wide", _wide, "errors", "required_columns", ["melt(", "long"]),
    ("entity with no namespace", _bare_entity, "warnings", "entity_namespace", ["mine:battery_1"]),
    ("a column of its own", _extra, "warnings", "unknown_columns", ["x_notes"]),
    ("freq in words", _bad_freq, "warnings", "freq_format", ["PT1H"]),
    ("source before unit", _reserved_order, "warnings", "reserved_order", ["Order them"]),
]


# -------------------------------------------------------------------------------------------- no socket, no write

def test_checking_and_reading_open_no_socket(tmp_path, no_sockets, capsys):
    good = write(tmp_path, frame())
    for kind in (None, "dispatch", "prices"):
        erw.check_file(good, kind=kind)
    df = erw.read_file(good, kind="dispatch")
    assert len(df) == 48
    assert ownfile.main([str(good), "--kind", "dispatch"]) == 0
    for i, (_, change, _, _, _) in enumerate(CASES):
        p = write(tmp_path, change(frame()), name=f"madeup_case_n{i}.csv")
        str(erw.check_file(p, kind="dispatch"))
        ownfile.main([str(p)])
    for name, kw in (("madeup_semi_colon.csv", {"sep": ";"}), ("madeup_with_mark.csv", {"encoding": "utf-8-sig"})):
        str(erw.check_file(write(tmp_path, frame(), name=name, **kw)))
    capsys.readouterr()
    assert no_sockets == []


def test_the_module_imports_the_standard_library_and_pandas_only():
    tree = ast.parse(Path(ownfile.__file__).read_text(encoding="utf-8"))
    seen = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            seen |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "erw/ownfile.py imports nothing of the package (its backends reach the network)"
            seen.add((node.module or "").split(".")[0])
    assert seen <= {"__future__", "csv", "difflib", "os", "re", "sys", "typing", "warnings", "pandas"}, seen
    src = Path(ownfile.__file__).read_text(encoding="utf-8")
    for word in ("socket", "urllib", "http.client", "requests", "subprocess", "ftplib", "smtplib"):
        assert not re.search(rf"^\s*(import|from)\s+{re.escape(word)}", src, re.M), word


def test_nothing_is_written_and_the_file_is_left_as_it_was(tmp_path, monkeypatch):
    p = write(tmp_path, _rename_ts(frame()))
    good = write(tmp_path, frame(), name="madeup_all_good.csv")
    monkeypatch.chdir(tmp_path)
    before = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in tmp_path.iterdir()}
    str(erw.check_file(p, kind="dispatch"))
    erw.read_file(good)
    ownfile.main([str(p)])
    after = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in tmp_path.iterdir()}
    assert before == after


# ------------------------------------------------------------------------------------------------- the verdicts

def test_a_file_that_fits(tmp_path):
    r = erw.check_file(write(tmp_path, frame()), kind="dispatch")
    assert r["fits"] is True and r["fits_standard"] is True and r["shape"] == "series"
    assert r["errors"] == [] and r["warnings"] == []
    assert r["rows"] == 48 and r["columns"] == 7
    text = str(r)
    assert "fits the ERW Data Standard v0" in text and "does not" not in text
    assert text.endswith(ownfile.SENT) and "opened no connection" in ownfile.SENT


@pytest.mark.parametrize("name,change,level,check,holds", CASES, ids=[c[0] for c in CASES])
def test_each_misfit_is_named_and_says_what_to_change(tmp_path, name, change, level, check, holds):
    r = erw.check_file(write(tmp_path, change(frame())))
    found = [e for e in r[level] if e["check"] == check]
    assert found, (check, r["errors"], r["warnings"])
    for w in holds:
        assert any(w in e["change"] for e in found), (w, [e["change"] for e in found])
    assert all(e["change"].strip() for e in r["errors"] + r["warnings"]), "every line says what to change"
    assert r["fits"] is (level != "errors")
    assert (f"{check}:" in str(r)) and (("does not fit" in str(r)) is (level == "errors"))


def test_the_file_name(tmp_path):
    r = erw.check_file(write(tmp_path, frame(), name="My Dispatch.csv"))
    assert "file_name_pattern" in checks(r) and not r["fits"]
    assert any("source_market_product" in e["change"] for e in r["errors"])
    r = erw.check_file(write(tmp_path, frame(), name="madeup_battery_dispatch_of_the_long_name_that_runs.csv"))
    assert "file_name_length" in checks(r)
    r = erw.check_file(write(tmp_path, frame(), name="madeup_battery_dispatch.txt"))
    assert "file_extension" in checks(r)


def test_no_comment_lines_is_a_warning(tmp_path):
    r = erw.check_file(write(tmp_path, frame(), comment=""))
    assert r["fits"] and checks(r, "warnings") == ["provenance_header"]


def test_where_the_check_is_stricter_than_the_validator(tmp_path):
    r = erw.check_file(write(tmp_path, frame(), name="madeup_with_mark.csv", encoding="utf-8-sig"))
    assert checks(r) == ["byte_order_mark"], "the mark is the one thing to change: the rest of the file was read"
    d = frame()
    p = tmp_path / "madeup_two_values.csv"
    p.write_text(MADE_UP + "entity,variable,ts_utc,value,value,unit,source\n"
                 + "".join(f"{a},{b},{c},{v},{v},MW,madeup:test\n"
                           for a, b, c, v in zip(d["entity"], d["variable"], d["ts_utc"], d["value"])), encoding="utf-8")
    r = erw.check_file(p)
    assert "duplicate_columns" in checks(r) and "value" in r["errors"][0]["detail"] + str(r)


def test_not_comma_separated(tmp_path):
    r = erw.check_file(write(tmp_path, frame(), name="madeup_semi_colon.csv", sep=";"))
    assert checks(r) == ["comma_separated"] and "sep=';'" in r["errors"][0]["change"] and r["shape"] is None
    assert "decimal" not in r["errors"][0]["change"]
    # what a spreadsheet writes where the decimal sign is a comma: semicolons, and 1,0 for 1.0 on every row
    r = erw.check_file(write(tmp_path, frame().assign(value=lambda d: d["value"].str.replace(".", ",")),
                             name="madeup_semi_decimal.csv", sep=";"))
    assert checks(r) == ["comma_separated"] and "sep=';', decimal=','" in r["errors"][0]["change"]
    r = erw.check_file(write(tmp_path, frame(), name="madeup_tab_dispatch.csv", sep="\t"))
    assert checks(r) == ["comma_separated"] and "sep='\\t'" in r["errors"][0]["change"]


def test_the_kinds(tmp_path):
    mw = write(tmp_path, frame())
    usd = write(tmp_path, frame(unit="USD/MWh", variable="spp_dam"), name="madeup_dam_prices.csv")
    r = erw.check_file(mw, kind="prices")
    assert checks(r) == ["kind_unit"] and r["fits"] is False and r["fits_standard"] is True
    r = erw.check_file(usd, kind="dispatch")
    assert checks(r) == ["kind_unit"] and r["fits"] is False and r["fits_standard"] is True
    assert erw.check_file(usd, kind="prices")["fits"] is True
    r = erw.check_file(mw, kind="dispatch")
    assert r["fits"] is True and "kind_sign" in checks(r, "notes")
    gaps = erw.check_file(write(tmp_path, frame().drop(index=[5, 6, 7]), name="madeup_gaps_dispatch.csv"),
                          kind="dispatch")
    assert gaps["fits"] is True and any(n["check"] == "kind_gaps" and "3 hour" in n["detail"] for n in gaps["notes"])
    with pytest.raises(ValueError):
        erw.check_file(mw, kind="load")


def test_another_shape_is_said_not_checked(tmp_path):
    p = tmp_path / "madeup_plants.csv"
    p.write_text(MADE_UP + "entity_id,entity_type,name,source\nmadeup:p1,plant,A made-up plant,madeup:test\n",
                 encoding="utf-8")
    r = erw.check_file(p)
    assert r["fits"] is None and r["shape"] == "entities" and "not checked" in str(r)
    assert ownfile.main([str(p)]) == 2


def test_a_file_that_cannot_be_read(tmp_path, capsys):
    with pytest.raises(erw.ERWFileUnreadable):
        erw.check_file(tmp_path / "madeup_not_there.csv")
    latin = tmp_path / "madeup_latin_one.csv"
    latin.write_bytes("entity,variable,ts_utc,value,unit,source\nmadeup:caf\xe9,x,2025-07-07T00:00:00Z,1,MW,m:t\n"
                      .encode("latin-1"))
    with pytest.raises(erw.ERWFileUnreadable, match="UTF-8"):
        erw.check_file(latin)
    empty = tmp_path / "madeup_only_notes.csv"
    empty.write_text(MADE_UP, encoding="utf-8")
    with pytest.raises(erw.ERWFileUnreadable, match="header row"):
        erw.check_file(empty)
    assert ownfile.main([str(latin)]) == 2 and "cannot be read" in capsys.readouterr().err
    assert ownfile.main([]) == 2 and ownfile.main([str(latin), "--kind", "load"]) == 2


def test_what_a_spreadsheet_leaves_under_a_csv_name(tmp_path):
    """Each is refused with what to do, in words, in place of a decoder's or a parser's message."""
    good = MADE_UP + frame(hours=3).to_csv(index=False, lineterminator="\n")
    sixteen = tmp_path / "madeup_unicode_text.csv"
    sixteen.write_bytes(good.encode("utf-16"))
    with pytest.raises(erw.ERWFileUnreadable, match="UTF-16.*encoding='utf-16'"):
        erw.check_file(sixteen)
    book = tmp_path / "madeup_work_book.csv"
    book.write_bytes(b"PK\x03\x04" + bytes(range(256)))
    with pytest.raises(erw.ERWFileUnreadable, match="workbook.*save the one sheet as CSV"):
        erw.check_file(book)
    cut = tmp_path / "madeup_nul_bytes.csv"
    cut.write_bytes(good.encode("utf-8") + b"\x00\x00")
    with pytest.raises(erw.ERWFileUnreadable, match="NUL bytes"):
        erw.check_file(cut)
    # a decimal comma or a thousands separator makes one row longer than the header: the line and the cure are said
    # on every row (the parser alone would take the first column as an index and read on, every column moved one
    # place), on the first row only, and on a later row only
    every = good.replace(".0,MW", ",0,MW")
    first = good.replace(",1.0,MW", ",1,0,MW", 1)
    later = good.rstrip("\n").rsplit("\n", 1)
    later = later[0] + "\n" + later[1].replace(".0,MW", ",0,MW") + "\n"
    assert every.count(",0,MW") == 3 and first.count(",0,MW") == 1 and later.count(",0,MW") == 1
    for name, text, line in (("every", every, 3), ("first", first, 3), ("later", later, 5)):
        comma = tmp_path / f"madeup_decimal_{name}.csv"
        comma.write_text(text, encoding="utf-8")
        with pytest.raises(erw.ERWFileUnreadable) as e:
            erw.check_file(comma)
        said = str(e.value)
        assert f"line {line} of the file holds 8 fields where the header row names 7" in said, (name, said)
        assert "10.5, not 10,5" in said and "Error tokenizing" not in said


def test_a_required_column_under_another_spelling_is_a_rename(tmp_path):
    """UNIT or ' source' is the column under another spelling: the sentence says rename it, not add one."""
    r = erw.check_file(write(tmp_path, frame().rename(columns={"unit": "UNIT", "source": " source"}),
                             name="madeup_other_spelling.csv"))
    change = {e["check"]: e["change"] for e in r["errors"]}
    assert change["unit_present"] == "Rename `UNIT` to `unit`." and change["source_present"] == "Rename ` source` to `source`."
    r = erw.check_file(write(tmp_path, frame().drop(columns=["unit"]), name="madeup_no_unit.csv"))
    assert {e["check"]: e["change"] for e in r["errors"]}["unit_present"].startswith("Add a column `unit`")


def test_the_shell_form(tmp_path, capsys):
    assert ownfile.main([str(write(tmp_path, frame())), "--kind", "dispatch"]) == 0
    assert "fits the ERW Data Standard v0" in capsys.readouterr().out
    assert ownfile.main([str(write(tmp_path, _rename_ts(frame()), name="madeup_all_misfit.csv"))]) == 1
    out = capsys.readouterr().out
    assert "does not fit" in out and "Rename `timestamp` to `ts_utc`" in out and ownfile.SENT in out


def test_read_file_types_a_file_that_fits_and_refuses_one_that_does_not(tmp_path):
    df = erw.read_file(write(tmp_path, frame()), kind="dispatch")
    assert str(df["ts_utc"].dt.tz) == "UTC" and df["value"].dtype == float
    assert df["value"].sum() == 0.0 and (df["value"] > 0).sum() == 8 and (df["value"] < 0).sum() == 8
    meta = df.attrs["erw"]
    assert meta["own_file"] is True and meta["table"] is None and "not ERW data" in meta["version_line"]
    assert meta["header"] == [MADE_UP.strip()]
    with pytest.raises(erw.ERWFileDoesNotFit) as e:
        erw.read_file(write(tmp_path, _unit_lower(frame()), name="madeup_all_misfit.csv"))
    assert "unit_vocabulary" in str(e.value) and e.value.report["fits"] is False


# ------------------------------------------------------------------------------- the same rules as the validator

def _validator():
    if not VALIDATOR.is_file():
        pytest.skip("not in a clone: the repository's validator (warehouse/validate/erw_validate.py) is not beside "
                    "the package")
    spec = importlib.util.spec_from_file_location("erw_validate_for_ownfile", VALIDATOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_rules_are_the_validators():
    v = _validator()
    assert set(ownfile.UNITS) == set(v.UNITS), sorted(set(ownfile.UNITS) ^ set(v.UNITS))
    assert ownfile.REQUIRED == v.REQUIRED and ownfile.RESERVED == v.RESERVED
    assert ownfile.REQUIRED_BY_VALIDATOR == v.REQUIRED_BY_VALIDATOR
    assert ownfile.STANDARD == v.STANDARD and ownfile.NAME_MAX == v.NAME_MAX and ownfile.TS_FMT == v.TS_FMT
    for name in ("NAME_RE", "TS_RE", "FREQ_RE", "ENTITY_RE", "GEO_RE"):
        assert getattr(ownfile, name).pattern == getattr(v, name).pattern, name
    assert ownfile.REVISIONS_KEPT == v.REVISIONS_KEPT


def test_the_verdict_is_the_validators_on_every_case(tmp_path):
    v = _validator()
    files = [("a file that fits", write(tmp_path, frame())),
             ("no comment lines", write(tmp_path, frame(), name="madeup_no_notes.csv", comment="")),
             ("a name of two words", write(tmp_path, frame(), name="My Dispatch.csv")),
             ("prices", write(tmp_path, frame(unit="USD/MWh", variable="spp_dam"), name="madeup_dam_prices.csv"))]
    files += [(name, write(tmp_path, change(frame()), name=f"madeup_case_n{i}.csv"))
              for i, (name, change, _, _, _) in enumerate(CASES)]
    for name, p in files:
        theirs = v.validate(str(p))
        mine = erw.check_file(p)
        assert checks(mine) == sorted({e["check"] for e in theirs["errors"]}), name
        assert checks(mine, "warnings") == sorted({w["check"] for w in theirs["warnings"]}), name
        assert mine["fits"] is (not theirs["errors"]), name


# ------------------------------------------------------------------------------------- the README's worked example

def _readme_blocks():
    text = README.read_text(encoding="utf-8")
    start = text.index("### A worked example: a made-up dispatch file")
    section = text[start:text.index("\n## ", start)]
    return section, re.findall(r"```python\n(.*?)```", section, re.S)


def test_the_readme_example_runs_as_written(tmp_path, monkeypatch, no_sockets, capsys):
    section, blocks = _readme_blocks()
    assert len(blocks) == 2
    monkeypatch.chdir(tmp_path)
    ns = {}
    exec(compile(blocks[0], "README example, the file and its check", "exec"), ns)
    made = tmp_path / "madeup_battery_dispatch.csv"
    assert made.read_text(encoding="utf-8").startswith("# MADE UP")
    assert ns["report"]["fits"] is True and ns["report"]["warnings"] == [] and ns["report"]["kind"] == "dispatch"
    assert len(ns["own"]) == 48

    # the join, with a price for each hour written by this test (made up too: 20 plus the hour of the day), given in
    # place of erw.fetch so that the arithmetic can be known; the call must name the table and the window, nothing else
    asked = {}

    def fetch(name, **kw):
        asked.update(kw, name=name)
        ts = pd.date_range("2025-07-07T00:00:00Z", periods=48, freq="h")
        return pd.DataFrame({"entity": "ercot:HB_NORTH", "variable": "spp_dam", "ts_utc": ts,
                             "value": [20.0 + h.hour for h in ts], "unit": "USD/MWh"})

    monkeypatch.setattr(erw, "fetch", fetch)
    exec(compile(blocks[1], "README example, the join", "exec"), ns)
    assert asked == {"name": "ercot_all_hub_prices_history", "market": "ercot_dam", "year": 2025,
                     "variable": "spp_dam", "entity": "ercot:HB_NORTH", "start": "2025-07-07", "end": "2025-07-09"}
    out_hours, in_hours = (0, 1, 2, 3), (9, 10, 11, 12)
    want = 2 * (sum(20.0 + h for h in out_hours) - sum(20.0 + h for h in in_hours))
    assert ns["revenue"] == pytest.approx(want) and len(ns["both"]) == 48
    assert "MADE-UP schedule" in capsys.readouterr().out
    assert no_sockets == []


def test_the_readme_says_the_file_is_made_up_and_shows_no_figure_from_it():
    section, blocks = _readme_blocks()
    assert "**made up**" in section and "not a measurement of any battery" in section
    assert "# MADE UP" in blocks[0] and "MADE-UP" in blocks[1]
    prose = re.sub(r"```.*?```", "", section, flags=re.S)
    assert not re.search(r"USD\s*-?[\d,]+(\.\d+)?", prose), "the made-up schedule's revenue is never printed as a figure"
    assert not list((ROOT / "package").rglob("madeup_*.csv")), "the made-up file is written by the reader, never kept"


def test_the_price_table_of_the_example_is_public():
    row = erw.license("ercot_all_hub_prices_history")
    assert row["verdict"] == "public", row
