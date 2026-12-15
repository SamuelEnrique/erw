"""Chain 906 (session 22105): the private large-load run (erw/private/large.py).

A large load's own intervals on its own contract, beside the hub's interval price, the grid's average and marginal
CO2 rates and what the public record holds of the wait to connect on the same grid.

What these hold: every figure against a calculation by hand written out here; that each interval takes the terms in
force at its start; that an interval without every hub price inside it or without the terms is counted and left out
of the money sums, and one without the hour's average rate out of the CO2 sums; that the marginal rate is the
profile's for the interval's month and local standard hour; that the waits are the newest rows as written and are
said not to be a load's; that a missing copy, a meter without a state, terms of another place, a missing term, a term
out of range, another place, an unknown hub and a profile held in part are each refused in words; that the run is
sealed; and that its replication file reproduces every figure and fails when one is changed.

Every figure asserted here is a figure of the FIXTURES under package/tests/fixtures/private: invented numbers, not
data, not a real load, contract, rate or wait (make_fixtures_large.py writes them and says the rules).

    python -m pytest package/tests/test_private_large.py -v
"""

import ast
import csv
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, ROOT, Watch  # noqa: E402

import erw.private.large as large_module  # noqa: E402
from erw.private import PrivateRunLeak, Workspace, add, is_sealed, pull, run_large  # noqa: E402
from erw.private.large import PLACES, choose_waits, marginal_profile  # noqa: E402
from erw.private.run import PrivateRunRefused  # noqa: E402

TABLES = ("ercot_all_hub_prices_history", "carbon_intensity_hourly", "epa_avert_marginal_co2_hourly",
          "interconnection_durations_summary", "ercot_large_load_status")
MADE_UP = "# MADE UP by package/tests/test_private_large.py to be checked for its form: invented numbers, not data.\n"


def site(folder, tables=TABLES, terms="fixture_contract_large.csv", state="TX", terms_state="TX"):
    ws = Workspace.create(Path(folder) / "ws")
    add(ws, FIX / "fixture_large_load.csv", label="site", kind="meter", tz="America/Chicago", state=state)
    add(ws, FIX / terms if isinstance(terms, str) else terms, label="site", kind="terms", state=terms_state)
    for t in tables:
        pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
    return ws


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# the fixtures' rules, written again here so that the calculation below is by hand and not the package's. Local
# times are July's daylight time on the grid's clock, UTC-5; AVERT's hours are local standard time, UTC-6.
def mw(day, hour):
    if day == 2 and 12 <= hour <= 17:
        return 60.0
    if day == 3 and hour == 18:
        return 20.0
    return 50.0


def hub(hour, quarter):                       # make_fixtures.py: 20 + the hour, but 80 to 140 across 18:00
    return 80.0 + 20 * quarter if hour == 18 else 20.0 + hour


def contract_price(day, hour):                # 60 from 00:00 UTC on 3 July, which is 19:00 of 2 July on the clock
    return 60.0 if (day, hour) >= (2, 19) else 40.0


def average(day, hour):                       # 300 + 10 x the hour; 03:00 of day 2 is not held
    return None if (day, hour) == (2, 3) else 300.0 + 10 * hour


def marginal(day, hour):
    """The local standard hour is one earlier. 00:00 of 1 July is 23:00 of 30 June: June's cell, 400 + 23 + 6. Every
    other hour is July's: 400 + the hour + 7, and 10 more for July's second day in the profile."""
    if (day, hour) == (1, 0):
        return 400.0 + 23 + 6
    return 400.0 + (hour - 1 if hour else 23) + 7 + 10


def by_hand():
    b = dict(energy_all=0.0, energy=0.0, at_hub=0.0, contracted=0.0, rest=0.0, above=0, compared=0, prices=[],
             e_c=0.0, avg_t=0.0, mar_t=0.0, carbon=0, avg=[], mar=[], block=0.0, on_block=0.0, bought=0.0, sold=0.0,
             below=0)
    for day in (1, 2, 3):
        for hour in range(24):
            for q in range(4):
                e = mw(day, hour) * 0.25
                b["energy_all"] += e
                if (day, hour, q) != (3, 23, 3):          # the hub's last quarter of day 3 is not held
                    p, c = hub(hour, q), contract_price(day, hour)
                    b["compared"] += 1
                    b["energy"] += e
                    b["at_hub"] += p * e
                    b["contracted"] += 0.5 * e * c
                    b["rest"] += 0.5 * p * e
                    b["prices"].append(p)
                    b["above"] += c > p
                    # the fixed block: contract_mw 60 MW from 1 July, 15 MWh a quarter hour at the contract's price,
                    # the load's energy above it bought and below it sold at the hub's price
                    b["block"] += 15.0
                    b["on_block"] += 15.0 * c + (e - 15.0) * p
                    b["bought"] += max(0.0, e - 15.0)
                    b["sold"] += max(0.0, 15.0 - e)
                    b["below"] += e < 15.0
                a = average(day, hour)
                if a is not None:
                    m = marginal(day, hour)
                    b["carbon"] += 1
                    b["e_c"] += e
                    b["avg_t"] += a * e / 1000.0
                    b["mar_t"] += m * e / 1000.0
                    b["avg"].append(a)
                    b["mar"].append(m)
    return b


def test_the_calculation_by_hand_is_the_one_written_out():
    b = by_hand()
    # 288 quarter hours: 260 at 50 MW, 24 at 60 and 4 at 20, each a quarter of an hour
    assert b["energy_all"] == pytest.approx(260 * 12.5 + 24 * 15.0 + 4 * 5.0)
    assert b["compared"] == 287 and b["energy"] == pytest.approx(b["energy_all"] - 12.5)
    assert b["carbon"] == 284 and b["e_c"] == pytest.approx(b["energy_all"] - 4 * 12.5)
    # the block is 60 MW: the 24 quarter hours at 60 MW match it, and every other compared one is below it
    assert b["block"] == 287 * 15.0 and b["bought"] == 0.0 and b["below"] == 287 - 24
    assert b["sold"] == pytest.approx(287 * 15.0 - b["energy"])


def test_the_large_run_against_the_calculation_by_hand(tmp_path):
    r = run_large(site(tmp_path), "site")
    s, b = r["sums"], by_hand()
    assert (s["intervals"], s["priced"], s["on_terms"], s["compared"], s["carbon_intervals"]) == (288, 287, 288, 287,
                                                                                                    284)
    total = b["contracted"] + b["rest"]
    expected = {
        "energy_all_mwh": b["energy_all"], "peak_mw": 60.0, "energy_mwh": b["energy"], "at_hub_usd": b["at_hub"],
        "load_usd_per_mwh": b["at_hub"] / b["energy"], "hub_mean_usd_per_mwh": sum(b["prices"]) / len(b["prices"]),
        "contracted_usd": b["contracted"], "rest_at_hub_usd": b["rest"], "on_contract_usd": total,
        "on_contract_usd_per_mwh": total / b["energy"], "contract_less_hub_usd": total - b["at_hub"],
        "contract_less_hub_usd_per_mwh": (total - b["at_hub"]) / b["energy"], "energy_carbon_mwh": b["e_c"],
        "average_t": b["avg_t"], "average_kg_per_mwh": b["avg_t"] * 1000.0 / b["e_c"],
        "average_mean_kg_per_mwh": sum(b["avg"]) / len(b["avg"]), "marginal_t": b["mar_t"],
        "marginal_kg_per_mwh": b["mar_t"] * 1000.0 / b["e_c"], "marginal_mean_kg_per_mwh": sum(b["mar"]) / len(b["mar"]),
        "marginal_less_average_t": b["mar_t"] - b["avg_t"],
        "block_energy_mwh": b["energy"], "block_contract_mwh": b["block"], "block_at_hub_usd": b["at_hub"],
        "on_block_usd": b["on_block"], "on_block_usd_per_mwh": b["on_block"] / b["energy"],
        "block_less_hub_usd": b["on_block"] - b["at_hub"],
        "block_less_hub_usd_per_mwh": (b["on_block"] - b["at_hub"]) / b["energy"], "block_bought_mwh": b["bought"],
        "block_sold_mwh": b["sold"],
    }
    assert (s["block_compared"], s["intervals_load_below_block"]) == (287, b["below"])
    for key, value in expected.items():
        assert s[key] == pytest.approx(value), key
    assert s["intervals_contract_above_hub"] == b["above"]
    assert [m["month"] for m in r["months"]] == ["2026-07"]
    assert {k: r["months"][0][k] for k in expected} == pytest.approx({k: s[k] for k in expected})
    for name in ("large_intervals.csv", "large_months.csv", "large_figures.csv", "large_waits.csv",
                 "inputs_private_meter.csv", "inputs_private_terms.csv", "inputs_public.csv", "run.json",
                 "replicate.py", "replicate.do", "answer.txt"):
        assert (Path(r["folder"]) / name).is_file(), name


def test_each_interval_takes_the_terms_in_force_at_its_start(tmp_path):
    r = run_large(site(tmp_path), "site")
    rows = {x["local_start"]: x for x in r["rows"]}
    assert rows["2026-07-02T18:45:00-05:00"]["contract_usd_per_mwh"] == 40.0
    assert rows["2026-07-02T19:00:00-05:00"]["contract_usd_per_mwh"] == 60.0
    assert {x["contract_share_pct"] for x in r["rows"]} == {50.0}
    x = rows["2026-07-02T19:00:00-05:00"]                       # 50 MW over a quarter hour, the hub at 20 + 19
    assert x["energy_mwh"] == 12.5 and x["hub_usd_per_mwh"] == 39.0
    assert x["contracted_usd"] == pytest.approx(0.5 * 12.5 * 60.0)
    assert x["rest_at_hub_usd"] == pytest.approx(0.5 * 12.5 * 39.0)
    assert x["on_contract_usd"] == pytest.approx(0.5 * 12.5 * 60.0 + 0.5 * 12.5 * 39.0)
    # the block: 60 MW is 15 MWh a quarter hour; the load's 12.5 MWh is 2.5 below it, sold at the hub's 39
    assert x["contract_mw"] == 60.0 and x["block_mwh"] == 15.0
    assert x["on_block_usd"] == pytest.approx(15.0 * 60.0 - 2.5 * 39.0)
    assert "Not read from the terms" not in r["answer"]
    assert "contract_mw MW 60 from 2026-07-01" in r["answer"]
    assert "The contract as a fixed block" in r["answer"] and "in 263 of the 287 intervals" in r["answer"]
    assert "contract_price USD/MWh 40 from 2026-07-01; 60 from 2026-07-03" in r["answer"]


def test_an_interval_before_the_terms_or_without_a_rate_is_counted_and_left_out(tmp_path):
    late = tmp_path / "late.csv"                                 # from 00:00 UTC on 2 July: 19:00 of 1 July locally
    late.write_text(MADE_UP + "term,value,unit,from\ncontract_price,40,USD/MWh,2026-07-02\n"
                    "contract_share,50,pct,2026-07-02\n", encoding="utf-8")
    r = run_large(site(tmp_path, terms=late), "site")
    s = r["sums"]
    assert s["on_terms"] == 288 - 76 and s["compared"] == 288 - 76 - 1
    assert s["carbon_intervals"] == 284 and s["energy_carbon_mwh"] == pytest.approx(by_hand()["e_c"])
    assert "- Not compared, counted and left out of the money sums below: 77 in 2026-07." in r["answer"]
    assert "- Without the hour's average rate, counted and left out of the CO2 sums below: 4 in 2026-07." in r["answer"]
    first = r["rows"][0]
    assert first["contract_usd_per_mwh"] is None and first["contracted_usd"] is None and first["at_hub_usd"] == 20 * 12.5
    no_rate = [x["local_start"][:16] for x in r["rows"] if x["average_kg_per_mwh"] is None]
    assert no_rate == ["2026-07-02T03:00", "2026-07-02T03:15", "2026-07-02T03:30", "2026-07-02T03:45"]


def test_the_marginal_rate_is_the_profile_of_the_local_standard_hour(tmp_path):
    r = run_large(site(tmp_path), "site")
    rows = {x["local_start"]: x for x in r["rows"]}
    assert rows["2026-07-01T00:00:00-05:00"]["marginal_kg_per_mwh"] == 429.0       # June's cell, 23:00 standard
    assert rows["2026-07-01T00:45:00-05:00"]["marginal_kg_per_mwh"] == 429.0
    assert rows["2026-07-01T01:00:00-05:00"]["marginal_kg_per_mwh"] == 400.0 + 0 + 7 + 10
    assert rows["2026-07-03T18:00:00-05:00"]["marginal_kg_per_mwh"] == 400.0 + 17 + 7 + 10
    assert rows["2026-07-03T18:00:00-05:00"]["marginal_t"] == pytest.approx(434.0 * 5.0 / 1000.0)
    assert rows["2026-07-03T18:00:00-05:00"]["average_t"] == pytest.approx(480.0 * 5.0 / 1000.0)
    # the profile: the plain mean of the hours of a cell, a row with no number passed over
    prof, n = marginal_profile([{"ts_utc": "2023-07-01T06:00:00Z", "value": "10"},
                                {"ts_utc": "2023-07-02T06:00:00Z", "value": "20"},
                                {"ts_utc": "2023-07-03T06:00:00Z", "value": ""},
                                {"ts_utc": "2023-07-01T05:00:00Z", "value": "7"}], -6)
    assert prof == {(7, 0): 15.0, (6, 23): 7.0} and n == 3


def test_the_waits_are_the_newest_rows_as_written_and_said_not_to_be_a_loads(tmp_path):
    r = run_large(site(tmp_path), "site")
    waits = r["waits"]
    durations = {w["variable"]: float(w["value"]) for w in waits if w["what"] == "durations"}
    assert {w["ts_utc"] for w in waits if w["what"] == "durations"} == {"2025-01-01T00:00:00Z"}
    assert durations == {"median_months": 36.5, "p25_months": 24.0, "p75_months": 50.25, "projects": 120.0,
                         "median_months_5y": 34.0, "projects_5y": 450.0}
    status = {w["variable"]: float(w["value"]) for w in waits if w["what"] == "status"}
    assert {w["ts_utc"] for w in waits if w["what"] == "status"} == {"2026-06-19T00:00:00Z"}
    assert status == {"approved_to_energize_mw": 7500.0, "observed_nonsimultaneous_peak_mw": 5000.0,
                      "observed_simultaneous_peak_mw": 3600.0, "new_submissions_count": 40.0}
    assert len(rows_of(Path(r["folder"]) / "large_waits.csv")) == 10
    for words in ("For those that began operating in 2025: median 36.5 months (25th percentile 24.0, 75th 50.2)",
                  "These are generation and storage projects that asked to connect, not a load.",
                  "the report of 2026-06-19: approved_to_energize_mw 7,500 MW",
                  "These are the whole system's totals, not a wait.",
                  "No public table holds a large load's measured wait in Texas"):
        assert words in r["answer"], words
    # no year with a median: no durations row is chosen, and the run says so
    dc, sc = PLACES["US-TX"]["durations"], PLACES["US-TX"]["status"]
    assert choose_waits([{"entity": dc["entity"], "variable": "projects", "ts_utc": "2026-01-01T00:00:00Z",
                          "value": "7"}], [], dc, sc) == []


@pytest.mark.parametrize("missing", TABLES)
def test_a_large_run_without_a_copy_is_refused_with_the_pull_to_make(tmp_path, missing):
    ws = site(tmp_path, tables=[t for t in TABLES if t != missing])
    with pytest.raises(PrivateRunRefused, match=f"python -m erw.private pull {missing}"):
        run_large(ws, "site")
    assert list(ws.runs.iterdir()) == []


def test_what_the_large_run_refuses(tmp_path):
    def refused(ws, said, **k):
        with pytest.raises(PrivateRunRefused, match=said):
            run_large(ws, "site", **k)
        assert list(ws.runs.iterdir()) == []

    ws = Workspace.create(tmp_path / "a" / "ws")                 # a meter typed without its state
    add(ws, FIX / "fixture_large_load.csv", label="site", kind="meter", tz="America/Chicago")
    add(ws, FIX / "fixture_contract_large.csv", label="site", kind="terms", state="TX")
    refused(ws, "names no state")
    refused(site(tmp_path / "b", terms_state="CA"), "one place a run")
    refused(site(tmp_path / "c", state="CA", terms_state="CA"), "no interval price, carbon rate and wait tables")
    refused(site(tmp_path / "d"), "hub is one of", hub="ercot:HB_NOWHERE")
    one = tmp_path / "one_term.csv"
    one.write_text(MADE_UP + "term,value,unit,from\ncontract_price,40,USD/MWh,2026-07-01\n", encoding="utf-8")
    refused(site(tmp_path / "e", terms=one), "hold no contract_share")
    high = tmp_path / "high.csv"
    high.write_text(MADE_UP + "term,value,unit,from\ncontract_price,40,USD/MWh,2026-07-01\n"
                    "contract_share,120,pct,2026-07-01\n", encoding="utf-8")
    refused(site(tmp_path / "f", terms=high), "outside what the run takes")
    # a profile held in part: one hour of March taken out of the copy
    ws = site(tmp_path / "g", tables=[t for t in TABLES if t != "epa_avert_marginal_co2_hourly"])
    table = "epa_avert_marginal_co2_hourly"
    lines = (FIX / f"fixture_public_{table}.csv").read_text(encoding="utf-8").splitlines(keepends=True)
    cut = [x for x in lines if not x.startswith("avert:texas,co2_rate_marginal,2023-03-01T11:00:00Z")]
    assert len(cut) == len(lines) - 1
    part = tmp_path / f"{table}.csv"
    part.write_text("".join(cut), encoding="utf-8")
    pull(ws, table, from_file=part)
    refused(ws, "holds 287 of the 288 months and local standard hours")


def test_the_answer_states_and_compares_and_names_every_source(tmp_path):
    answer = run_large(site(tmp_path), "site")["answer"]
    assert answer.startswith("ERW private run: a large load's own intervals on its own contract")
    assert "FIXTURE. The file typed as private_site_meter, private_site_terms said in its first lines" in answer
    for t in TABLES:
        assert f"- public/{t}.csv. License: " in answer, t
    for word in ("should", "recommend", "we suggest", "better off", "you would save", "saving"):
        assert word not in answer.lower(), word
    assert "a difference between two figures is a difference, not a gain or a loss" in answer
    assert answer.rstrip().endswith("(no connection, no other program, no write outside it).")


@pytest.mark.parametrize("leak, said", [
    (lambda out: socket.create_connection(("127.0.0.1", 9), timeout=1), "reach the network"),
    (lambda out: open(out / "large_copy.csv", "w"), "write outside its workspace"),
    (lambda out: subprocess.run(["curl", "http://example.invalid"]), "start another program"),
])
def test_a_large_run_that_leaks_fails_and_leaves_nothing_outside(tmp_path, monkeypatch, leak, said):
    ws = site(tmp_path)
    out = tmp_path / "outside"
    out.mkdir()
    real = large_module.large_figures

    def leaking(*a):
        leak(out)
        return real(*a)

    monkeypatch.setattr(large_module, "large_figures", leaking)
    with pytest.raises(PrivateRunLeak, match=said):
        run_large(ws, "site")
    assert list(out.iterdir()) == [] and is_sealed() is None and list(ws.runs.iterdir()) == []


def test_the_large_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch, capsys):
    from erw.private.__main__ import main

    root = tmp_path / "ws"
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        ws = Workspace.create(root)
        add(ws, FIX / "fixture_large_load.csv", label="site", kind="meter", tz="America/Chicago", state="TX")
        add(ws, FIX / "fixture_contract_large.csv", label="site", kind="terms", state="TX")
        for t in TABLES:
            pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
        r = run_large(ws, "site")
        code = main(["large", "--label", "site", "--workspace", str(root)])
        refused = main(["large", "--label", "nobody", "--workspace", str(root)])
    assert w.sockets == [] and w.outside(root) == []
    assert code == 0 and refused == 1
    said = capsys.readouterr()
    assert "- Compared: 287 of 288 intervals" in said.out and "Refused" in said.err
    assert "Nothing was sent" in r["answer"]


def test_the_replication_file_reproduces_every_figure_and_reads_only_the_files_beside_it(tmp_path):
    ws = site(tmp_path)
    folder = Path(run_large(ws, "site")["folder"])
    alone = tmp_path / "alone"
    shutil.copytree(folder, alone)
    shutil.rmtree(ws.root)

    def replicate():
        return subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                              encoding="utf-8", cwd=str(tmp_path))

    done = replicate()
    assert done.returncode == 0, done.stdout + done.stderr
    # 288 intervals x 17 (16 figures and the local start), 37 figures for the month and 37 for all, and the waits
    assert "4896 interval figures made again" in done.stdout and "4971 of 4971 figures inside the tolerance" in done.stdout
    # it fails when a figure of the run is changed by hand: a sum, one interval's CO2, one wait
    def changed(name, change, said):
        path = alone / name
        text = path.read_text(encoding="utf-8")
        path.write_text(change(text), encoding="utf-8")
        done = replicate()
        assert done.returncode == 1 and said in done.stdout, (name, done.stdout[-600:])
        path.write_text(text, encoding="utf-8")

    def once(old, new):
        def change(text):
            assert text.count(old) == 1, old
            return text.replace(old, new)
        return change

    def last_field_of(start):                                   # marginal_t is the last column
        def change(text):
            lines = text.split("\n")
            i = next(k for k, x in enumerate(lines) if x.startswith(start))
            cells = lines[i].split(",")
            cells[-1] = repr(float(cells[-1]) + 1.0)
            lines[i] = ",".join(cells)
            return "\n".join(lines)
        return change

    changed("large_figures.csv", once("\ncompared,287.0,count", "\ncompared,286.0,count"), "4970 of 4971")
    changed("large_figures.csv", once("intervals_load_below_block,263.0,count",
                                      "intervals_load_below_block,262.0,count"), "4970 of 4971")
    changed("large_intervals.csv", last_field_of("2026-07-01T05:00:00Z,"), "| marginal_t |")
    changed("large_waits.csv", once(",36.5,", ",37.5,"), "as the run wrote them: NO")
    assert replicate().returncode == 0
    # the two files use the standard library alone, and the Stata file says it was not run
    py = (alone / "replicate.py").read_text(encoding="utf-8")
    assert '"w"' not in py and "write(" not in py and "import socket" not in py and "urllib" not in py
    tree = ast.parse(py)
    tops = ({a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
            | {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module})
    assert tops <= set(sys.stdlib_module_names) and not any(isinstance(n, ast.ImportFrom) and n.level
                                                             for n in ast.walk(tree))
    do = (alone / "replicate.do").read_text(encoding="utf-8")
    assert "Not run: Stata is not on the machine that wrote this file" in do
    assert "local standard = -6" in do and "local minutes = 15" in do and "@" not in do
    for word in ("http", "copy ", "export ", "outsheet", 'save "', "shell"):
        assert word not in do, word


def test_no_figure_of_the_fixtures_answer_is_written_in_a_document(tmp_path):
    docs = [ROOT / "docs" / "private_data.md", ROOT / "docs" / "methods" / "private_data.md",
            ROOT / "docs" / "reviews" / "review-2026-12-14-window2-private.md", ROOT / "package" / "README.md",
            ROOT / "docs" / "state" / "progress_c906.md", ROOT / "docs" / "state" / "note_2026-12-14_portable_c915.md"]
    docs = [d for d in docs if d.is_file()]
    if not docs:
        pytest.skip("not a clone, or the documents are not written yet")
    answer = run_large(site(tmp_path), "site")["answer"]
    figures = set()
    for line in answer.splitlines():
        if line.startswith(("2026-", "- Energy", "- At the", "- On the contract", "- The contract", "- The marginal",
                            "- Load")):
            for token in line.replace("|", " ").split():
                token = token.strip(".,;:()")
                if token.count(".") == 1 and token.replace(".", "").replace(",", "").isdigit() and len(token) >= 5:
                    figures.add(token)
    assert len(figures) >= 8
    for d in docs:
        text = d.read_text(encoding="utf-8")
        found = sorted(f for f in figures if f in text)
        assert not found, f"{d.name} holds figure(s) of a fixture's answer: {found}"


def test_terms_without_a_block_leave_the_block_empty_and_say_so(tmp_path):
    terms = tmp_path / "terms.csv"
    terms.write_text(MADE_UP + "term,value,unit,from\ncontract_price,40,USD/MWh,2026-07-01\n"
                     "contract_share,50,pct,2026-07-01\n", encoding="utf-8")
    r = run_large(site(tmp_path, terms=terms), "site")
    assert r["sums"]["block_compared"] == 0 and r["sums"]["on_block_usd"] is None
    assert {x["on_block_usd"] for x in r["rows"]} == {None}
    assert "hold no contract_mw in force with a price, so the contract is not figured as a fixed block" in r["answer"]
    assert "The contract as a fixed block" not in r["answer"]


def test_a_block_outside_what_the_run_takes_is_refused(tmp_path):
    terms = tmp_path / "terms.csv"
    terms.write_text(MADE_UP + "term,value,unit,from\ncontract_price,40,USD/MWh,2026-07-01\n"
                     "contract_share,50,pct,2026-07-01\ncontract_mw,20000,MW,2026-07-01\n", encoding="utf-8")
    with pytest.raises(PrivateRunRefused, match="contract_power from 2026-07-01 is 20000 MW"):
        run_large(site(tmp_path, terms=terms), "site")
