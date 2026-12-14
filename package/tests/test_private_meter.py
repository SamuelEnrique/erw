"""Chain 915 (session 24006): the private meter run (erw/private/meter.py).

The reader's own meter intervals at a hub's interval price, beside the same energy spread evenly over the same
intervals.

What these hold: every figure against a calculation by hand written out here; that a meter interval is priced only
when every price inside it is held, and that one that is not is counted, named and left out of every sum; that the
month is the grid's clock's; that a place without a public interval price table, a meter typed without a state, a
copy that holds no price for the meter's days, a copy in another unit and a price held twice are each refused in
words; that only the hub's rows of the meter's span are read from a long copy; that the run is sealed; and that its
replication file reproduces every figure.

Every figure asserted here is a figure of the FIXTURES under package/tests/fixtures/private: invented numbers, not
data, not a real meter and not ERCOT's prices.

    python -m pytest package/tests/test_private_meter.py -v
"""

import csv
import json
import shutil
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, ROOT, Watch  # noqa: E402

import erw.private.meter as meter_module  # noqa: E402
import erw.private.public  # noqa: E402, F401
from erw.private import PrivateRunLeak, Workspace, add, is_sealed, pull, run_meter  # noqa: E402
from erw.private.meter import INTERVAL, meter_figures, price_intervals  # noqa: E402
from erw.private.public import read_public_rows  # noqa: E402
from erw.private.run import PrivateRunRefused  # noqa: E402

HISTORY = "ercot_all_hub_prices_history"
MADE_UP = "# MADE UP by package/tests/test_private_meter.py to be checked for its form: invented numbers, not data.\n"


def home(tmp_path, state="TX", prices=True):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state=state)
    if prices:
        pull(ws, HISTORY, from_file=FIX / f"fixture_public_{HISTORY}.csv")
    return ws


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# the fixtures' two rules, written again here so that the calculation below is by hand and not the package's
def kwh(day, hour):
    if 16 <= hour <= 20:
        return (3.6 if day == 2 else 3.4) - 0.5 * abs(hour - 18)
    return 1.1 if 7 <= hour <= 15 else 0.6


def hub(hour):
    return 110.0 if hour == 18 else 20.0 + hour      # the hour of 18:00 holds 80, 100, 120, 140: their mean


def by_hand():
    """The 72 hours of the fixture meter, less the one whose last quarter hour the fixture prices leave out."""
    hours = [(d, h) for d in (1, 2, 3) for h in range(24) if (d, h) != (3, 23)]
    energy = sum(kwh(d, h) for d, h in hours) / 1000.0                      # MWh
    cost = sum(kwh(d, h) / 1000.0 * hub(h) for d, h in hours)               # USD
    mean = sum(hub(h) for _d, h in hours) / len(hours)                      # USD/MWh, each hour once
    return len(hours), energy, cost, mean


def test_the_calculation_by_hand_is_the_one_written_out():
    n, energy, cost, mean = by_hand()
    # a day: ten hours at 0.6, nine at 1.1, and the evening 5 x top - 3; day 2's top is 3.6, the others' 3.4
    assert energy * 1000 == pytest.approx((6.0 + 9.9 + 14.0) * 2 + (6.0 + 9.9 + 15.0) - 0.6)
    # a day's prices: 20 to 43 is 756, with 38 replaced by 110
    assert n == 71 and mean == pytest.approx((3 * (756 - 38 + 110) - 43) / 71)
    assert cost * 1000 == pytest.approx(1255.9 + 1308.3 + 1255.9 - 0.6 * 43)


def test_a_meter_interval_is_priced_only_with_every_price_inside_it():
    t = datetime(2026, 7, 1, 5, 0, tzinfo=timezone.utc)
    prices = {"2026-07-01T05:00:00Z": 10.0, "2026-07-01T05:15:00Z": 20.0, "2026-07-01T05:30:00Z": 30.0,
              "2026-07-01T05:45:00Z": 60.0, "2026-07-01T06:00:00Z": 100.0}
    hour, half, quarter = ({"ts": t, "minutes": m, "energy_mwh": 2.0} for m in (60, 30, 15))
    assert price_intervals([hour], prices, 15)[0] == {"ts_utc": "2026-07-01T05:00:00Z", "energy_mwh": 2.0,
                                                      "hub_usd_per_mwh": 30.0, "cost_usd": 60.0}
    assert price_intervals([half], prices, 15)[0]["hub_usd_per_mwh"] == 15.0
    assert price_intervals([quarter], prices, 15)[0]["cost_usd"] == 20.0
    del prices["2026-07-01T05:45:00Z"]
    short = price_intervals([hour], prices, 15)[0]
    assert short["hub_usd_per_mwh"] is None and short["cost_usd"] is None     # three of four: not priced, not filled
    assert price_intervals([half], prices, 15)[0]["hub_usd_per_mwh"] == 15.0  # the half hour still holds its two
    # an interval that is not a whole number of price intervals is not priced
    assert price_intervals([{"ts": t, "minutes": 20, "energy_mwh": 1.0}], prices, 15)[0]["hub_usd_per_mwh"] is None


def test_the_sums_are_over_the_priced_intervals_month_by_month():
    rows = [{"month": "2026-06", "energy_mwh": 1.0, "hub_usd_per_mwh": 10.0, "cost_usd": 10.0},
            {"month": "2026-06", "energy_mwh": 3.0, "hub_usd_per_mwh": 30.0, "cost_usd": 90.0},
            {"month": "2026-06", "energy_mwh": 5.0, "hub_usd_per_mwh": None, "cost_usd": None},
            {"month": "2026-07", "energy_mwh": 2.0, "hub_usd_per_mwh": None, "cost_usd": None}]
    f = meter_figures(rows)
    june, july = f["months"]
    assert (june["month"], june["intervals"], june["priced"]) == ("2026-06", 3, 2)
    assert june["energy_all_mwh"] == 9.0 and june["energy_mwh"] == 4.0 and june["at_hub_usd"] == 100.0
    assert june["meter_usd_per_mwh"] == 25.0 and june["hub_mean_usd_per_mwh"] == 20.0     # 100 / 4; (10 + 30) / 2
    assert june["meter_less_mean_usd_per_mwh"] == 5.0
    assert june["spread_evenly_usd"] == 80.0 and june["at_hub_less_even_usd"] == 20.0     # 20 x 4; 100 - 80
    assert (july["intervals"], july["priced"], july["energy_all_mwh"], july["energy_mwh"]) == (1, 0, 2.0, 0)
    for key in ("at_hub_usd", "meter_usd_per_mwh", "hub_mean_usd_per_mwh", "meter_less_mean_usd_per_mwh",
                "spread_evenly_usd", "at_hub_less_even_usd"):
        assert july[key] is None, key                                                     # no price: no figure
    assert f["sums"]["intervals"] == 4 and f["sums"]["priced"] == 2 and f["sums"]["at_hub_usd"] == 100.0


def test_the_meter_run_against_the_calculation_by_hand(tmp_path):
    ws = home(tmp_path)
    r = run_meter(ws, "home")
    n, energy, cost, mean = by_hand()
    s = r["sums"]
    assert (s["intervals"], s["priced"]) == (72, n)
    assert s["energy_mwh"] == pytest.approx(energy) and s["energy_all_mwh"] == pytest.approx(energy + 0.0006)
    assert s["at_hub_usd"] == pytest.approx(cost)
    assert s["meter_usd_per_mwh"] == pytest.approx(cost / energy)
    assert s["hub_mean_usd_per_mwh"] == pytest.approx(mean)
    assert s["meter_less_mean_usd_per_mwh"] == pytest.approx(cost / energy - mean)
    assert s["spread_evenly_usd"] == pytest.approx(mean * energy)
    assert s["at_hub_less_even_usd"] == pytest.approx(cost - mean * energy)
    assert [m["month"] for m in r["months"]] == ["2026-07"] and r["months"][0]["priced"] == n
    # the hour of 18:00 on day 1 (23:00 UTC): the mean of its four quarter hours, times its energy
    six = next(x for x in r["rows"] if x["ts_utc"] == "2026-07-01T23:00:00Z")
    assert six["hub_usd_per_mwh"] == pytest.approx(110.0) and six["cost_usd"] == pytest.approx(0.0034 * 110.0)
    assert six["local_start"] == "2026-07-01T18:00:00-05:00" and six["month"] == "2026-07"
    # the one hour whose last quarter the copy does not hold: counted, named, in no sum
    last = r["rows"][-1]
    assert last["ts_utc"] == "2026-07-04T04:00:00Z" and last["hub_usd_per_mwh"] is None and last["cost_usd"] is None
    assert "- Priced: 71 of 72 intervals." in r["answer"]
    assert "- Not priced, counted and left out of every sum below: 1 in 2026-07. Nothing is estimated" in r["answer"]

    folder = Path(r["folder"])
    assert sorted(p.name for p in folder.iterdir()) == [
        "answer.txt", "inputs_private_meter.csv", "inputs_public.csv", "meter_figures.csv", "meter_intervals.csv",
        "meter_months.csv", "replicate.do", "replicate.py", "run.json"]
    written = rows_of(folder / "meter_intervals.csv")
    assert len(written) == 72 and written[-1]["hub_usd_per_mwh"] == "" and written[-1]["cost_usd"] == ""
    month = rows_of(folder / "meter_months.csv")[0]
    assert (month["month"], month["intervals"], month["priced"]) == ("2026-07", "72", "71")
    assert float(month["at_hub_usd"]) == pytest.approx(cost)
    figures = {x["key"]: x for x in rows_of(folder / "meter_figures.csv")}
    assert figures["meter_usd_per_mwh"]["unit"] == "USD/MWh" and figures["priced"]["unit"] == "count"
    # only the hub's real-time rows of the meter's span were read: no day-ahead row, no other hub
    public = rows_of(folder / "inputs_public.csv")
    assert len(public) == 287 and {x["entity"] for x in public} == {"ercot:HB_HUBAVG"}
    assert {x["variable"] for x in public} == {"spp_rtm"} and {x["license"] for x in public} == {"public"}
    manifest = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert manifest["run"] == "meter" and manifest["sealed"] is True and manifest["license"] == "private"
    assert manifest["wholesale"]["table"] == HISTORY and manifest["months"] == ["2026-07"]
    log = rows_of(ws.root / "log.csv")[-1]
    assert (log["action"], log["table"], log["rows"]) == ("run", "private_home_meter", "72")


def test_another_hub_is_read_when_named_and_only_its_days_are_priced(tmp_path):
    ws = home(tmp_path)
    r = run_meter(ws, "home", hub="ercot:HB_NORTH")          # the fixture holds this hub for day 1 only
    s = r["sums"]
    assert (s["intervals"], s["priced"]) == (72, 24)
    assert s["hub_mean_usd_per_mwh"] == pytest.approx((756 - 38 + 110) / 24 + 1.0)
    assert "48 in 2026-07" in r["answer"] and "ercot:HB_NORTH" in r["answer"]
    assert set(INTERVAL) == {"US-TX"}     # one place on 14 December 2026; a new one is a new public table


def test_the_month_is_the_grids_clocks_and_a_month_without_a_price_has_no_figure(tmp_path):
    ws = home(tmp_path)
    f = tmp_path / "eve.csv"                                  # the hour before July on the grid's clock, and the next
    f.write_text(MADE_UP + "start,kwh\n2026-06-30 23:00,2\n2026-07-01 00:00,4\n", encoding="utf-8")
    add(ws, f, label="eve", kind="meter", tz="America/Chicago", state="TX")
    r = run_meter(ws, "eve")
    june, july = r["months"]
    assert (june["month"], june["intervals"], june["priced"], june["at_hub_usd"]) == ("2026-06", 1, 0, None)
    assert (july["month"], july["priced"]) == ("2026-07", 1)
    assert july["at_hub_usd"] == pytest.approx(0.004 * 20.0) and r["sums"]["priced"] == 1
    assert r["rows"][0]["local_start"] == "2026-06-30T23:00:00-05:00"
    assert "2026-06 | 1 | 0 | 0.0000 |  |  |  | " in r["answer"]
    written = rows_of(Path(r["folder"]) / "meter_months.csv")[0]
    assert written["month"] == "2026-06" and written["at_hub_usd"] == "" and written["meter_usd_per_mwh"] == ""


def test_what_the_meter_run_refuses(tmp_path):
    ws = home(tmp_path, prices=False)
    with pytest.raises(PrivateRunRefused, match=f"pull {HISTORY} --start 2026-07-01"):
        run_meter(ws, "home")
    pull(ws, HISTORY, from_file=FIX / f"fixture_public_{HISTORY}.csv")
    with pytest.raises(PrivateRunRefused, match="hub is one of"):
        run_meter(ws, "home", hub="ercot:HB_NOWHERE")
    with pytest.raises(PrivateRunRefused, match="no private table 'private_shop_meter'"):
        run_meter(ws, "shop")
    add(ws, FIX / "fixture_meter.csv", label="nowhere", kind="meter", tz="America/Chicago")   # typed without a state
    with pytest.raises(PrivateRunRefused, match="names no state"):
        run_meter(ws, "nowhere")
    add(ws, FIX / "fixture_meter.csv", label="coast", kind="meter", tz="America/Los_Angeles", state="CA")
    with pytest.raises(PrivateRunRefused, match="no interval price table under a public license for US-CA"):
        run_meter(ws, "coast")
    add(ws, FIX / "fixture_terms.csv", label="plan", kind="terms")
    with pytest.raises(PrivateRunRefused, match="no private table 'private_plan_meter'"):
        run_meter(ws, "plan")
    assert list(ws.runs.iterdir()) == []                      # a refused run writes nothing


def test_a_copy_is_read_for_what_it_says(tmp_path):
    ws = home(tmp_path)
    copy = ws.public / f"{HISTORY}.csv"
    as_pulled = copy.read_text(encoding="utf-8")
    first = "ercot:HB_HUBAVG,spp_rtm,2026-07-01T05:00:00Z,20.0,USD/MWh,"
    assert as_pulled.count(first) == 1

    def rewrite(old, new):
        copy.write_text(as_pulled.replace(old, new), encoding="utf-8", newline="\n")

    rewrite(first, first.replace("20.0,USD/MWh", "2.0,cents/kWh"))
    with pytest.raises(PrivateRunRefused, match="in cents/kWh, where the run reads USD/MWh. Nothing is converted"):
        run_meter(ws, "home")
    line = next(x for x in as_pulled.splitlines() if x.startswith(first))
    rewrite(line, line + "\n" + line)
    with pytest.raises(PrivateRunRefused, match="more than once for 2026-07-01T05:00:00Z"):
        run_meter(ws, "home")
    rewrite("2026-07-0", "2025-07-0")                         # the copy holds another year's days
    with pytest.raises(PrivateRunRefused, match="holds no price of ercot:HB_HUBAVG from 2026-07-01 05:00"):
        run_meter(ws, "home")
    rewrite(":00:00Z,", ":05:00Z,")                           # no price starts on the hour: no hour holds its four
    with pytest.raises(PrivateRunRefused, match="none of the meter's 72 intervals has every 15-minute price"):
        run_meter(ws, "home")
    assert list(ws.runs.iterdir()) == []
    rewrite(first + "US-TX", first + "US-TX")                 # as pulled again
    rewrite(first, first.replace("20.0,", ","))               # a row without a number: an interval not held
    r = run_meter(ws, "home")
    assert r["sums"]["priced"] == 70 and r["rows"][0]["hub_usd_per_mwh"] is None
    # a file dropped into public/ by hand is not read
    copy.write_text("\n".join(x for x in as_pulled.splitlines() if not x.startswith("# PUBLIC")) + "\n",
                    encoding="utf-8", newline="\n")
    with pytest.raises(PrivateRunRefused, match="was not placed by pull"):
        run_meter(ws, "home")


def test_a_long_copy_is_read_in_pieces_and_only_the_rows_asked(tmp_path):
    ws = home(tmp_path)
    whole, facts = read_public_rows(ws, HISTORY, "ercot:HB_HUBAVG", "spp_rtm", "2026-07-01T05:00:00Z",
                                    "2026-07-04T04:45:00Z")
    pieces, _ = read_public_rows(ws, HISTORY, "ercot:HB_HUBAVG", "spp_rtm", "2026-07-01T05:00:00Z",
                                 "2026-07-04T04:45:00Z", chunk=50)
    assert len(whole) == 287 and whole.equals(pieces)
    assert facts["table"] == HISTORY and facts["license"].startswith("public")
    day, _ = read_public_rows(ws, HISTORY, "ercot:HB_HUBAVG", "spp_rtm", "2026-07-02T05:00:00Z",
                              "2026-07-03T04:45:00Z", chunk=50)
    assert len(day) == 96 and set(day["variable"]) == {"spp_rtm"}
    none, _ = read_public_rows(ws, HISTORY, "ercot:HB_WEST", "spp_rtm", "2026-07-01T05:00:00Z",
                               "2026-07-04T04:45:00Z")
    assert len(none) == 0 and "ts_utc" in none.columns


def test_the_answer_states_and_compares_and_names_every_source(tmp_path):
    ws = home(tmp_path)
    answer = run_meter(ws, "home")["answer"]
    for line in ("PRIVATE. This folder holds the reader's own figures. License: private. Not ERW data.",
                 "What the figures are not", "Nothing was sent: the run was sealed to this workspace"):
        assert line in answer, line
    assert "- private/private_home_meter.csv: the reader's own rows. License: private." in answer
    assert f"- public/{HISTORY}.csv. License: public" in answer
    assert "is a difference, not a gain or a loss the reader would have had" in answer
    low = answer.lower()
    for word in ("should", "recommend", "better", "worse", "advice", "you would save", "cheaper", "good deal"):
        assert word not in low, word


@pytest.mark.parametrize("leak, said", [
    (lambda out: socket.create_connection(("127.0.0.1", 9), timeout=1), "reach the network"),
    (lambda out: open(out / "meter_copy.csv", "w"), "write outside its workspace"),
    (lambda out: subprocess.run(["curl", "http://example.invalid"]), "start another program"),
])
def test_a_meter_run_that_leaks_fails_and_leaves_nothing_outside(tmp_path, monkeypatch, leak, said):
    ws = home(tmp_path)
    out = tmp_path / "outside"
    out.mkdir()
    real = meter_module.meter_figures

    def leaking(*a):
        leak(out)
        return real(*a)

    monkeypatch.setattr(meter_module, "meter_figures", leaking)
    with pytest.raises(PrivateRunLeak, match=said):
        run_meter(ws, "home")
    assert list(out.iterdir()) == [] and is_sealed() is None and list(ws.runs.iterdir()) == []


def test_the_meter_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch, capsys):
    from erw.private.__main__ import main

    root = tmp_path / "ws"
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        ws = Workspace.create(root)
        add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
        pull(ws, HISTORY, from_file=FIX / f"fixture_public_{HISTORY}.csv")
        r = run_meter(ws, "home")
        code = main(["meter", "--label", "home", "--hub", "ercot:HB_NORTH", "--workspace", str(root)])
        refused = main(["meter", "--label", "nobody", "--workspace", str(root)])
    assert w.sockets == [] and w.outside(root) == []
    assert code == 0 and refused == 1
    said = capsys.readouterr()
    assert "- Priced: 24 of 72 intervals." in said.out and "Refused" in said.err
    assert "Nothing was sent" in r["answer"]


def test_the_replication_file_reproduces_every_figure_and_reads_only_the_files_beside_it(tmp_path):
    ws = home(tmp_path)
    folder = Path(run_meter(ws, "home")["folder"])
    alone = tmp_path / "alone"
    shutil.copytree(folder, alone)
    shutil.rmtree(ws.root)
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8", cwd=str(tmp_path))
    assert done.returncode == 0, done.stdout + done.stderr
    # 72 intervals x 4 (energy, price, cost, the local start), then 10 figures for the month and 10 for all
    assert "288 interval figures made again" in done.stdout and "308 of 308 figures inside the tolerance" in done.stdout
    # it fails when a figure of the run is changed by hand: a sum, then one interval's price
    path = alone / "meter_figures.csv"
    text = path.read_text(encoding="utf-8")
    assert text.count("priced,71.0,count") == 1
    path.write_text(text.replace("priced,71.0,count", "priced,72.0,count"), encoding="utf-8")
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8")
    assert done.returncode == 1 and "307 of 308" in done.stdout
    path.write_text(text, encoding="utf-8")
    path = alone / "meter_intervals.csv"
    text = path.read_text(encoding="utf-8")
    assert text.count(",110.0,") == 3
    path.write_text(text.replace(",110.0,", ",111.0,", 1), encoding="utf-8")
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8")
    assert done.returncode == 1 and "| hub_usd_per_mwh |" in done.stdout and "307 of 308" in done.stdout
    # the two files use the standard library alone, and the Stata file says it was not run
    py = (alone / "replicate.py").read_text(encoding="utf-8")
    assert '"w"' not in py and "write(" not in py and "import socket" not in py and "urllib" not in py
    do = (alone / "replicate.do").read_text(encoding="utf-8")
    assert "Not run: Stata is not on the machine that wrote this file" in do
    for word in ("http", "copy ", "export ", "outsheet", 'save "', "shell"):
        assert word not in do, word


def test_a_meter_of_power_is_priced_as_its_energy_over_each_interval(tmp_path):
    ws = home(tmp_path)
    hourly = tmp_path / "power_hourly.csv"                    # kW over an hour is that many kWh
    hourly.write_text(MADE_UP + "start,kw\n2026-07-01 00:00,2000\n2026-07-01 01:00,4000\n", encoding="utf-8")
    add(ws, hourly, label="plant", kind="meter", tz="America/Chicago", state="TX")
    r = run_meter(ws, "plant")
    assert [x["energy_mwh"] for x in r["rows"]] == [2.0, 4.0]
    assert r["sums"]["at_hub_usd"] == pytest.approx(2.0 * 20.0 + 4.0 * 21.0)
    assert r["sums"]["hub_mean_usd_per_mwh"] == pytest.approx(20.5)
    assert r["sums"]["meter_usd_per_mwh"] == pytest.approx(124.0 / 6.0)
    quarter = tmp_path / "power_quarter.csv"                  # 4,000 kW over a quarter hour is 1 MWh
    quarter.write_text(MADE_UP + "start,kw\n" + "".join(f"2026-07-01 18:{m:02d},4000\n" for m in (0, 15, 30, 45)),
                       encoding="utf-8")
    add(ws, quarter, label="shop", kind="meter", tz="America/Chicago", state="TX")
    r = run_meter(ws, "shop")
    assert [x["energy_mwh"] for x in r["rows"]] == [1.0] * 4
    assert [x["hub_usd_per_mwh"] for x in r["rows"]] == [80.0, 100.0, 120.0, 140.0]     # each quarter its own price
    assert r["sums"]["at_hub_usd"] == pytest.approx(440.0) and r["sums"]["at_hub_less_even_usd"] == pytest.approx(0.0)
    done = subprocess.run([sys.executable, "-I", str(Path(r["folder"]) / "replicate.py")], capture_output=True,
                          text=True, encoding="utf-8")
    assert done.returncode == 0 and "36 of 36 figures inside the tolerance" in done.stdout, done.stdout + done.stderr


def test_the_night_the_clocks_go_back_keeps_both_hours_of_one_oclock(tmp_path):
    # 1 November 2026 on America/Chicago: 01:00 happens twice, at 06:00 and at 07:00 UTC
    ws = Workspace.create(tmp_path / "ws")
    meter = tmp_path / "night.csv"
    meter.write_text(MADE_UP + "start,kwh\n" + "".join(f"2026-11-01T{h:02d}:00:00Z,{1000 * (h - 4)}\n"
                                                        for h in (5, 6, 7, 8)), encoding="utf-8")
    add(ws, meter, label="night", kind="meter", state="TX")
    prices = tmp_path / f"{HISTORY}.csv"
    rows = [f"ercot:HB_HUBAVG,spp_rtm,2026-11-01T{5 + k // 4:02d}:{15 * (k % 4):02d}:00Z,{10 + k}.0,USD/MWh,PT15M,"
            "US-TX,ercot_rtm,HB_HUBAVG,fixture:made_up,2026-12-14T00:00:00Z,2026" for k in range(16)]
    head = (FIX / f"fixture_public_{HISTORY}.csv").read_text(encoding="utf-8").splitlines()[1]
    prices.write_text(MADE_UP + head + "\n" + "\n".join(rows) + "\n", encoding="utf-8")
    pull(ws, HISTORY, from_file=prices)
    r = run_meter(ws, "night")
    assert [x["local_start"] for x in r["rows"]] == [
        "2026-11-01T00:00:00-05:00", "2026-11-01T01:00:00-05:00", "2026-11-01T01:00:00-06:00",
        "2026-11-01T02:00:00-06:00"]
    assert [x["hub_usd_per_mwh"] for x in r["rows"]] == [11.5, 15.5, 19.5, 23.5]
    assert r["sums"]["priced"] == 4 and [m["month"] for m in r["months"]] == ["2026-11"]
    assert r["sums"]["at_hub_usd"] == pytest.approx(1 * 11.5 + 2 * 15.5 + 3 * 19.5 + 4 * 23.5)
    done = subprocess.run([sys.executable, "-I", str(Path(r["folder"]) / "replicate.py")], capture_output=True,
                          text=True, encoding="utf-8")
    assert done.returncode == 0 and "36 of 36 figures inside the tolerance" in done.stdout, done.stdout + done.stderr


def test_no_figure_of_the_fixtures_answer_is_written_in_a_document(tmp_path):
    docs = [ROOT / "docs" / "private_data.md", ROOT / "docs" / "methods" / "private_data.md",
            ROOT / "docs" / "methods" / "private_data_battery.md",
            ROOT / "docs" / "reviews" / "review-2026-12-14-private.md", ROOT / "package" / "README.md",
            ROOT / "docs" / "state" / "progress_c915.md", ROOT / "docs" / "state" / "note_2026-12-14_portable_c915.md"]
    docs = [d for d in docs if d.is_file()]
    if not docs:
        pytest.skip("not a clone, or the documents are not written yet")
    ws = home(tmp_path)
    answer = run_meter(ws, "home")["answer"] + run_meter(ws, "home", hub="ercot:HB_NORTH")["answer"]
    figures = set()
    for line in answer.splitlines():
        if line.startswith(("2026-", "- Energy", "- At the hub", "- The plain mean", "- The meter's price", "- Meter")):
            for token in line.replace("|", " ").split():
                token = token.strip(".,;:()")
                if token.count(".") == 1 and token.replace(".", "").replace(",", "").isdigit() and len(token) >= 5:
                    figures.add(token)
    assert len(figures) >= 6
    for d in docs:
        text = d.read_text(encoding="utf-8")
        found = sorted(f for f in figures if f in text)
        assert not found, f"{d.name} holds figure(s) of a fixture's answer: {found}"
