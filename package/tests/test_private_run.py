"""Chain 915 (session 24002), part B: the two private runs (erw/private/run.py).

What these hold: each figure of the bills run against a calculation by hand written out here; that a month the copy
does not hold, or holds in part, leaves the cell empty and is named, never filled; that a place with no public
wholesale table gets the retail side and a reason; that the battery run is the ERW's own customer battery arithmetic
(in a clone, held to every case of replication/battery_customer/) with each of the nine numbers said to come from the
reader's terms, the reader's meter, the command or the tool's starting value; that a missing term is refused, never
assumed; that the answer and its files stay in the workspace; and that the replication files reproduce every figure.

Every figure asserted here is a figure of the FIXTURES under package/tests/fixtures/private: invented numbers, not
data. The last test holds the documents to that: no figure of a fixture's answer is written in them.

    python -m pytest package/tests/test_private_run.py -v
"""

import csv
import importlib.util
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, PUBLIC_TABLES, ROOT, filled  # noqa: E402

from erw.private import Workspace, add, pull, run_battery, run_bills  # noqa: E402
from erw.private import run as run_module  # noqa: E402
from erw.private.run import FIELDS, PrivateRunRefused, intervals_in_month, period_price, saving  # noqa: E402

TOOL = ROOT / "replication" / "battery_customer"
MADE_UP = "# MADE UP by package/tests/test_private_run.py to be checked for its form: invented numbers, not data.\n"


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# ----------------------------------------------------------------------------------------------------- the rules

def test_a_monthly_price_over_a_bills_days_is_the_mean_over_the_days():
    by_month = {"2026-01": 150.0, "2026-02": 152.0}
    # 15 January to 13 February: 17 days of January and 13 of February
    price, missing = period_price(date(2026, 1, 15), date(2026, 2, 13), by_month)
    assert missing == [] and price == pytest.approx((17 * 150.0 + 13 * 152.0) / 30)
    assert period_price(date(2026, 1, 1), date(2026, 1, 31), by_month) == (150.0, [])
    # a month that is not held: no price, and the month is named; nothing is carried over from January
    assert period_price(date(2026, 2, 20), date(2026, 3, 19), by_month) == (None, ["2026-03"])
    assert period_price(date(2025, 12, 20), date(2026, 3, 2), by_month) == (None, ["2025-12", "2026-03"])


def test_the_intervals_of_a_month_follow_the_local_clock():
    assert intervals_in_month("2026-01", "America/Chicago", 15) == 31 * 96
    assert intervals_in_month("2026-02", "America/Chicago", 15) == 28 * 96
    assert intervals_in_month("2026-03", "America/Chicago", 15) == 31 * 96 - 4   # daylight saving begins 8 March
    assert intervals_in_month("2026-11", "America/Chicago", 15) == 30 * 96 + 4   # and ends 1 November
    assert intervals_in_month("2026-12", "America/Chicago", 15) == 31 * 96
    assert intervals_in_month("2026-03", "America/Chicago", 60) == 743


# ----------------------------------------------------------------------------------------------------- the bills

def test_the_bills_run_against_a_calculation_by_hand(tmp_path):
    ws = filled(tmp_path)
    r = run_bills(ws, "home")
    rows = {x["period_start"]: x for x in r["rows"]}
    first = rows["2026-01-15"]
    # the fixture's first bill: 900 kWh for USD 135.00 over 30 days, 17 of them in January
    assert first["days"] == 30 and first["energy_mwh"] == 0.9 and first["amount_usd"] == 135.0
    assert first["bill_usd_per_mwh"] == pytest.approx(135.0 / 0.9)                       # 150.00
    retail = (17 * 150.0 + 13 * 152.0) / 30                                              # 150.8667
    assert first["retail_usd_per_mwh"] == pytest.approx(retail)
    assert first["bill_less_retail_usd_per_mwh"] == pytest.approx(150.0 - retail)
    assert first["at_retail_usd"] == pytest.approx(retail * 0.9)
    assert first["amount_less_at_retail_usd"] == pytest.approx(135.0 - retail * 0.9)
    wholesale = (17 * 30.0 + 13 * 32.0) / 30                                             # 30.8667
    assert first["wholesale_usd_per_mwh"] == pytest.approx(wholesale)
    assert first["wholesale_energy_usd"] == pytest.approx(wholesale * 0.9)
    assert first["wholesale_share_pct"] == pytest.approx(100 * wholesale * 0.9 / 135.0)  # 20.58
    # the second bill crosses the month daylight saving begins: March counts because it holds 2,972 intervals
    second = rows["2026-02-14"]
    assert second["wholesale_usd_per_mwh"] == pytest.approx((15 * 32.0 + 15 * 34.0) / 30)
    sums = r["sums"]
    assert sums["all"]["bills"] == 6 and sums["all"]["energy_mwh"] == pytest.approx(5.6)
    assert sums["all"]["amount_usd"] == pytest.approx(901.9)
    assert sums["with_retail"]["bills"] == 5 and sums["with_retail"]["amount_usd"] == pytest.approx(667.3)
    by_hand = sum(x["retail_usd_per_mwh"] * x["energy_mwh"] for x in r["rows"][:5])
    assert sums["with_retail"]["at_retail_usd"] == pytest.approx(by_hand)
    assert sums["with_retail"]["amount_less_at_retail_usd"] == pytest.approx(667.3 - by_hand)


def test_a_month_not_held_or_held_in_part_leaves_the_cell_empty_and_is_named(tmp_path):
    ws = filled(tmp_path)
    r = run_bills(ws, "home")
    last = r["rows"][-1]   # 14 June to 14 July: the fixture's retail copy ends in June, its July wholesale is short
    assert last["period_start"] == "2026-06-14" and last["bill_usd_per_mwh"] == pytest.approx(170.0)
    for key in ("retail_usd_per_mwh", "bill_less_retail_usd_per_mwh", "at_retail_usd", "amount_less_at_retail_usd",
                "wholesale_usd_per_mwh", "wholesale_energy_usd", "wholesale_share_pct"):
        assert last[key] is None, key
    assert last["retail_missing"] == "2026-07" and last["wholesale_missing"] == "2026-07"
    assert "Months with no retail price in the copy: 2026-07." in r["answer"]
    assert "Months the wholesale table holds in part only, not used: 2026-07." in r["answer"]
    written = rows_of(Path(r["folder"]) / "bills_vs_prices.csv")[-1]
    assert written["retail_usd_per_mwh"] == "" and written["wholesale_usd_per_mwh"] == ""
    manifest = json.loads((Path(r["folder"]) / "run.json").read_text(encoding="utf-8"))
    assert manifest["wholesale"]["partial_months"] == ["2026-07"]


def test_a_place_with_no_public_wholesale_table_gets_the_retail_side_and_a_reason(tmp_path):
    ws = filled(tmp_path, state="CA")
    r = run_bills(ws, "home")
    assert all(x["wholesale_usd_per_mwh"] is None for x in r["rows"])
    assert r["rows"][0]["retail_usd_per_mwh"] == pytest.approx((17 * 300.0 + 13 * 302.0) / 30)
    assert "holds no wholesale price table under a public license for US-CA" in r["answer"]
    manifest = json.loads((Path(r["folder"]) / "run.json").read_text(encoding="utf-8"))
    assert manifest["wholesale"] is None and "US-CA" in manifest["wholesale_empty_because"]
    assert [t["table"] for t in manifest["tables"]] == ["eia_retail_electricity_prices"]
    assert set(run_module.WHOLESALE) == {"US-TX"}  # one place on 14 December 2026; a new one is a new public table


def test_the_wholesale_side_is_optional_and_the_retail_side_is_not(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
    with pytest.raises(PrivateRunRefused, match="pull eia_retail_electricity_prices"):
        run_bills(ws, "home")
    pull(ws, PUBLIC_TABLES[0], from_file=FIX / f"fixture_public_{PUBLIC_TABLES[0]}.csv")
    r = run_bills(ws, "home")
    assert "ercot_peak_premium_monthly.csv is not in the workspace" in r["answer"]
    assert all(x["wholesale_usd_per_mwh"] is None for x in r["rows"])


def test_what_the_bills_run_refuses(tmp_path):
    ws = filled(tmp_path)
    with pytest.raises(PrivateRunRefused, match="sector is one of"):
        run_bills(ws, "home", sector="HOME")
    with pytest.raises(PrivateRunRefused, match="hub is one of"):
        run_bills(ws, "home", hub="ercot:HB_NOWHERE")
    with pytest.raises(PrivateRunRefused, match="holds no row for eia:retail_price:TX:IND"):
        run_bills(ws, "home", sector="IND")
    with pytest.raises(PrivateRunRefused, match="no private table 'private_shop_bills'"):
        run_bills(ws, "shop")
    add(ws, FIX / "fixture_bills.csv", label="nowhere", kind="bills")  # typed without a state
    with pytest.raises(PrivateRunRefused, match="name no state"):
        run_bills(ws, "nowhere")
    assert list(ws.runs.iterdir()) == []  # a refused run writes nothing


def test_a_public_copy_is_read_for_what_it_says_and_nothing_is_converted_or_chosen(tmp_path):
    """The copy's own unit is read, not assumed. A row in another unit and a month held twice are refused; a row
    without a number is a month not held, named as such."""
    ws = filled(tmp_path)
    copy = ws.public / "eia_retail_electricity_prices.csv"
    as_pulled = copy.read_text(encoding="utf-8")
    january = "eia:retail_price:TX:RES,retail_price,2026-01-01T00:00:00Z,150.0,USD/MWh,"
    assert as_pulled.count(january) == 1

    def rewrite(old, new):
        copy.write_text(as_pulled.replace(old, new), encoding="utf-8", newline="\n")

    rewrite(january, january.replace("150.0,USD/MWh", "15.0,cents/kWh"))
    with pytest.raises(PrivateRunRefused, match="in cents/kWh, where the run reads USD/MWh. Nothing is converted"):
        run_bills(ws, "home")
    rewrite(january, january + "P1M,US-TX,fixture:made_up,2026-12-14T00:00:00Z\n" + january)
    with pytest.raises(PrivateRunRefused, match="more than once for 2026-01"):
        run_bills(ws, "home")
    assert list(ws.runs.iterdir()) == []
    rewrite(january, january.replace("150.0,", ","))
    r = run_bills(ws, "home")
    first = r["rows"][0]   # 15 January to 13 February: January is not held now
    assert first["retail_usd_per_mwh"] is None and first["retail_missing"] == "2026-01"
    assert first["wholesale_usd_per_mwh"] is not None


def test_the_answer_states_and_compares_and_names_every_source(tmp_path):
    ws = filled(tmp_path)
    r = run_bills(ws, "home")
    answer = r["answer"]
    assert answer.splitlines()[1].startswith("PRIVATE.")
    for line in ("private/private_home_bills.csv: the reader's own rows. License: private.",
                 "public/eia_retail_electricity_prices.csv. License: public",
                 "public/ercot_peak_premium_monthly.csv. License: public",
                 "A difference from it is a difference, not an overcharge or a saving.",
                 "Nothing was sent: the run was sealed to this workspace"):
        assert line in answer, line
    for word in ("should", "recommend", "better", "worse", "overpaid", "advice", "you are paying"):
        assert word not in answer.lower(), word
    assert Path(r["folder"]).parent == ws.runs
    private = rows_of(Path(r["folder"]) / "inputs_private.csv")
    assert len(private) == 12 and {x["x_license"] for x in private} == {"private"}
    public = rows_of(Path(r["folder"]) / "inputs_public.csv")
    assert {x["role"] for x in public} == {"retail", "wholesale", "wholesale_count"}
    assert {x["license"] for x in public} == {"public"} and {x["entity"] for x in public} == {
        "eia:retail_price:TX:RES", "ercot:HB_HUBAVG"}
    log = rows_of(ws.root / "log.csv")
    assert log[-1]["action"] == "run" and "135" not in ",".join(log[-1].values())


# --------------------------------------------------------------------------------------------------- the battery

def test_the_battery_run_takes_each_number_from_where_it_says(tmp_path):
    ws = filled(tmp_path)
    r = run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
    got = {i["field"]: (float(i["value"]), i["from"]) for i in r["inputs"]}
    assert got["peakKw"][0] == pytest.approx(3.6)          # the fixture meter's highest hour, 3.6 kWh in one hour
    assert "the reader's meter" in got["peakKw"][1] and "2026-07-02T23:00Z" in got["peakKw"][1]
    assert got["demandCharge"] == (0.0, "the reader's terms: demand_charge of private_home_terms, holding from 2026-01-01")
    assert got["peakRate"][0] == 0.32 and got["offPeakRate"][0] == 0.12
    assert got["peakHours"][0] == 5.0 and "peak_end_hour less peak_start_hour" in got["peakHours"][1]   # 16 to 21
    assert got["days"][0] == 30.0 and "the reader's terms" in got["days"][1]
    assert got["batteryKw"] == (5.0, "typed for this run") and got["batteryKwh"] == (13.5, "typed for this run")
    assert got["roundTrip"] == (86.0, "the tool's starting value (docs/methods/battery_customer.md, section 2)")
    # by hand, the note's section 3: the battery holds 2.7 hours, so its whole power counts; its energy over the
    # peak's 5 hours, 2.7 kW, is the smallest of the three; no demand charge; one cycle a day of 13.5 kWh
    f = r["figures"]
    assert f["shaved_kw"] == pytest.approx(13.5 / 5) and f["limit"] == "the battery's energy"
    assert f["demand_saving_month_usd"] == 0.0
    per_day = 13.5 * 0.32 - (13.5 / 0.86) * 0.12
    assert f["moving_energy_pays"] is True and f["energy_saving_month_usd"] == pytest.approx(per_day * 30)
    assert f["saving_year_usd"] == pytest.approx(12 * per_day * 30)
    assert "give no payback and no return" in r["answer"] and "No ERW table is read" in r["answer"]
    assert sorted(p.name for p in Path(r["folder"]).iterdir()) == [
        "answer.txt", "battery_figures.csv", "battery_inputs.csv", "inputs_private_meter.csv",
        "inputs_private_terms.csv", "replicate.do", "replicate.py", "run.json"]


def test_the_terms_in_force_are_those_of_the_meters_last_day(tmp_path):
    ws = filled(tmp_path)
    later = tmp_path / "t.csv"
    later.write_text(MADE_UP + "term,value,unit,from\nenergy_rate_peak,0.32,USD/kWh,2026-01-01\n"
                     "energy_rate_peak,0.50,USD/kWh,2026-07-02\nenergy_rate_peak,0.90,USD/kWh,2027-01-01\n"
                     "energy_rate_offpeak,0.12,USD/kWh,2026-01-01\ndemand_charge,0,USD/kW-month,2026-01-01\n"
                     "battery_power,5,kW,2026-01-01\nbattery_energy,13.5,kWh,2026-01-01\nround_trip,90,pct,2026-01-01\n",
                     encoding="utf-8")
    add(ws, later, label="home", kind="terms", replace=True)
    r = run_battery(ws, "home")
    got = {i["field"]: (float(i["value"]), i["from"]) for i in r["inputs"]}
    # the meter ends on 3 July 2026 (local), so the rate of 2 July holds and the rate of 2027 does not yet
    assert got["peakRate"] == (0.5, "the reader's terms: energy_rate_peak of private_home_terms, holding from 2026-07-02")
    assert got["batteryKw"][0] == pytest.approx(5.0) and "battery_power" in got["batteryKw"][1]
    assert got["batteryKwh"][0] == pytest.approx(13.5) and got["roundTrip"][0] == 90.0
    # no peak hours and no days in these terms: the tool's own starting values, said as such
    assert got["peakHours"] == (4.0, run_module.DEFAULT_FROM) and got["days"] == (21.0, run_module.DEFAULT_FROM)


@pytest.mark.parametrize("terms, kw, said", [
    ("energy_rate_peak,0.3,USD/kWh\nenergy_rate_offpeak,0.1,USD/kWh\n", {"battery_kw": 5, "battery_kwh": 10},
     "no demand_charge"),
    ("demand_charge,0,USD/kW-month\n", {"battery_kw": 5, "battery_kwh": 10}, "no energy rate"),
    ("demand_charge,0,USD/kW-month\nenergy_rate,0.2,USD/kWh\n", {}, "no battery is named"),
    ("demand_charge,0,USD/kW-month\nenergy_rate,32,USD/kWh\n", {"battery_kw": 5, "battery_kwh": 10},
     "most often a rate written in cents"),
    ("demand_charge,0,USD/kW-month\nenergy_rate,0.2,USD/kWh\n", {"battery_kw": 5, "battery_kwh": 10, "round_trip": 0},
     "roundTrip is 0"),
    ("demand_charge,0,USD/kW-month\nenergy_rate,0.2,USD/kWh\n", {"battery_kw": float("nan"), "battery_kwh": 10},
     "batteryKw is nan"),
])
def test_a_missing_or_impossible_number_is_refused_never_assumed(tmp_path, terms, kw, said):
    ws = filled(tmp_path)
    f = tmp_path / "t.csv"
    f.write_text(MADE_UP + "term,value,unit\n" + terms, encoding="utf-8")
    add(ws, f, label="home", kind="terms", start="2026-01-01", replace=True)
    with pytest.raises(PrivateRunRefused, match=said):
        run_battery(ws, "home", **kw)
    assert list(ws.runs.iterdir()) == []


def test_a_plan_with_one_rate_never_pays_to_move_energy(tmp_path):
    ws = filled(tmp_path)
    f = tmp_path / "t.csv"
    f.write_text(MADE_UP + "term,value,unit\ndemand_charge,10,USD/kW-month\nenergy_rate,0.2,USD/kWh\n", encoding="utf-8")
    add(ws, f, label="home", kind="terms", start="2026-01-01", replace=True)
    r = run_battery(ws, "home", battery_kw=2, battery_kwh=8)
    s = r["figures"]
    assert s["moving_energy_pays"] is False and "does not pay at these rates" in r["answer"]
    assert s["shaved_kw"] == pytest.approx(0.85 * 2)                      # 4 hours: 85 percent of its power
    assert s["demand_saving_month_usd"] == pytest.approx(0.85 * 2 * 10)
    out = 0.85 * 2 * 4
    assert s["energy_saving_month_usd"] == pytest.approx((out * 0.2 - (out / 0.86) * 0.2) * 21)   # a cost
    assert s["energy_saving_month_usd"] < 0


def test_the_arithmetic_is_the_erws_own_tool_case_by_case():
    """In a clone: every case of replication/battery_customer/cases.json with nine numbers, through this module's
    saving and through the tool's own replication, figure by figure."""
    if not (TOOL / "replicate.py").is_file():
        pytest.skip("not a clone of the repository: no replication/battery_customer beside the package")
    spec = importlib.util.spec_from_file_location("battery_customer_replicate", TOOL / "replicate.py")
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    assert [(f[0], f[1], f[2], f[3], None if f[4] is None else float(f[4])) for f in tool.FIELDS] == [
        f[:5] for f in FIELDS]
    same = {"shaved_kw": "shaved", "demand_saving_month_usd": "demand", "demand_before_month_usd": "demand_before",
            "duration_hours": "hours", "moving_energy_pays": "shifts", "out_kwh_day": "out_kwh", "in_kwh_day": "in_kwh",
            "energy_saving_month_usd": "energy", "saving_month_usd": "month", "saving_year_usd": "year",
            "break_even_peak_rate_usd_per_kwh": "break_even"}
    cases = json.loads((TOOL / "cases.json").read_text(encoding="utf-8"))["cases"]
    compared = 0
    for case in cases:
        x, missing = tool.read_all(case["typed"])
        if missing:
            continue
        theirs, mine = tool.saving(x), saving(x)
        for key, their_key in same.items():
            assert mine[key] == pytest.approx(theirs[their_key]), (case["id"], key)
        compared += 1
    assert compared >= 9  # the nine tariff cases and the page's own check case


# --------------------------------------------------------------------------------------- the replication files

def test_the_replication_files_reproduce_every_figure(tmp_path):
    ws = filled(tmp_path)
    bills = run_bills(ws, "home")
    battery = run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
    for folder, said in ((bills["folder"], "48 of 48 figures inside the tolerance"),
                         (battery["folder"], "12 of 12 figures inside the tolerance")):
        done = subprocess.run([sys.executable, "-I", str(Path(folder) / "replicate.py")], capture_output=True,
                              text=True, encoding="utf-8")
        assert done.returncode == 0, done.stdout + done.stderr
        assert said in done.stdout
    # and it does fail when a figure of the run is changed by hand
    path = Path(bills["folder"]) / "bills_vs_prices.csv"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("150.866667", "151.866667", 1), encoding="utf-8")
    done = subprocess.run([sys.executable, "-I", str(Path(bills["folder"]) / "replicate.py")], capture_output=True,
                          text=True, encoding="utf-8")
    assert done.returncode == 1 and "47 of 48" in done.stdout


def test_the_replication_reads_only_the_files_beside_it(tmp_path):
    """The run's folder, copied alone to another place with the workspace gone, still reproduces the answer."""
    import shutil

    ws = filled(tmp_path)
    folder = Path(run_bills(ws, "home")["folder"])
    alone = tmp_path / "alone"
    shutil.copytree(folder, alone)
    shutil.rmtree(ws.root)
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8", cwd=str(tmp_path))
    assert done.returncode == 0 and "48 of 48" in done.stdout


# ------------------------------------------------------------------------- no fixture figure as a real figure

def test_no_figure_of_a_fixtures_answer_is_written_in_a_document(tmp_path):
    """The fixtures are invented. The figures their answers hold appear in no document of the repository that
    describes the private path, so none can be read as a real figure."""
    docs = [ROOT / "docs" / "private_data.md", ROOT / "docs" / "methods" / "private_data.md",
            ROOT / "docs" / "methods" / "private_data_battery.md",
            ROOT / "docs" / "reviews" / "review-2026-12-14-private.md", ROOT / "package" / "README.md",
            ROOT / "docs" / "state" / "progress_c915.md", ROOT / "docs" / "state" / "note_2026-12-14_portable_c915.md"]
    docs = [d for d in docs if d.is_file()]
    if not docs:
        pytest.skip("not a clone, or the documents are not written yet")
    ws = filled(tmp_path)
    bills = run_bills(ws, "home")
    battery = run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
    figures = set()
    for line in (bills["answer"] + battery["answer"]).splitlines():
        if line.startswith(("2026-", "- All", "- The ", "- Off the peak", "- Moving energy", "- Together")):
            for token in line.replace("|", " ").replace("%", " ").split():
                token = token.strip(".,;:()")
                if token.count(".") == 1 and token.replace(".", "").replace(",", "").isdigit() and len(token) >= 5:
                    figures.add(token)
    assert len(figures) > 30
    for d in docs:
        text = d.read_text(encoding="utf-8")
        found = sorted(f for f in figures if f in text)
        assert not found, f"{d.name} holds figure(s) of a fixture's answer: {found}"


def test_the_open_method_note_names_no_page_a_reviewer_may_not_open():
    """Every note of docs/methods is a page a reviewer can open unless site/lib/reviewer.ts shuts it by its name
    (Samuel's ruling of 4 December 2026: no battery, storage, seller or game name in what a reviewer receives). So
    the path's note names none of them, and the second run has a note whose own name shuts it."""
    import re

    note = ROOT / "docs" / "methods" / "private_data.md"
    if not note.is_file():
        pytest.skip("not a clone, or the note is not written yet")
    found = sorted(set(re.findall(r"batter\w*|storage|shoulder|seller|game\w*", note.read_text(encoding="utf-8"), re.I)))
    assert not found, found
    assert (ROOT / "docs" / "methods" / "private_data_battery.md").is_file()
    reviewer = ROOT / "site" / "lib" / "reviewer.ts"
    if reviewer.is_file():
        assert "export const NEVER = /batter|" in reviewer.read_text(encoding="utf-8")
