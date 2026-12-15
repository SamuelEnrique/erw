"""Chain 906 (session 22112): the private battery revenue run (erw/private/revenue.py) and the statements kind.

A battery owner's own statement lines, interval by interval, beside the real-time prices of its own settlement point
and of the hub, the ancillary services' day-ahead clearing prices, and the grid's average and marginal CO2 rates.

What these hold: every figure against a calculation by hand written out here; that an interval without every price of
the point and the hub inside it is counted and left out of the energy sums, one without the price of a service it held
out of the ancillary sums, and a local day with an interval that moved energy and lacks a rate out of the CO2 sums
whole; that an idle interval needs no rate; that the marginal rate is the profile's for the interval's month and local
standard hour; that the statements kind types what it should and refuses what it should; that a missing copy, a
statement without a state, another place, a node not written as ERCOT writes it, an unknown hub, the hub given as the
node and a node the copy does not hold are each refused in words; that the run is sealed; and that its replication
file reproduces every figure and fails when one is changed.

Every figure asserted here is a figure of the FIXTURES under package/tests/fixtures/private: invented numbers, not
data, not a real battery, statement, price or rate (make_fixtures_revenue.py writes them and says the rules).

    python -m pytest package/tests/test_private_revenue.py -v
"""

import ast
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, ROOT, Watch  # noqa: E402

import erw.private.revenue as revenue_module  # noqa: E402
from erw.private import (PrivateFileRefused, PrivateRunLeak, Workspace, add, is_sealed, pull,  # noqa: E402
                         run_revenue)
from erw.private.run import PrivateRunRefused  # noqa: E402

TABLES = ("ercot_rtm_node_prices", "ercot_as_prices", "carbon_intensity_hourly", "epa_avert_marginal_co2_hourly")
MADE_UP = "# MADE UP by package/tests/test_private_revenue.py to be checked for its form: invented numbers, not data.\n"


def owner(folder, tables=TABLES, statements="fixture_statements.csv", state="TX"):
    ws = Workspace.create(Path(folder) / "ws")
    add(ws, FIX / statements if isinstance(statements, str) else statements, label="bess", kind="statements",
        tz="America/Chicago", state=state)
    for t in tables:
        pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
    return ws


# the fixtures' rules, written again here so that the calculation below is by hand and not the package's. Local
# times are July's daylight time on the grid's clock, UTC-5; AVERT's hours are local standard time, UTC-6.
def flows(hour):
    return (0.0, 2.5) if hour in (2, 3) else ((2.15, 0.0) if hour in (18, 19) else (0.0, 0.0))


def node(hour, quarter):
    return 20.0 + 2 * hour + quarter


def hub(hour):
    return 25.0 + 2 * hour


def regup(day, hour):
    return None if (day, hour) == (3, 12) else 10.0 + hour


def average(day, hour):                       # make_fixtures_large.py: 300 + 10 x the hour; 03:00 of day 2 not held
    return None if (day, hour) == (2, 3) else 300.0 + 10 * hour


def marginal(day, hour):
    """make_fixtures_large.py's profile: the local standard hour is one earlier; 00:00 of 1 July is June's cell."""
    if (day, hour) == (1, 0):
        return 400.0 + 23 + 6
    return 400.0 + (hour - 1 if hour else 23) + 7 + 10


def by_hand():
    b = dict(d_all=0.0, c_all=0.0, amount_all=0.0, as_all=0.0, priced=0, d=0.0, c=0.0, amount=0.0, at_node=0.0,
             at_hub=0.0, d_p=0.0, c_p=0.0, nodes=[], hubs=[], as_priced=0, mw_hours=0.0, at_mcpc=0.0, as_compared=0,
             as_amount=0.0, as_mcpc_compared=0.0, dk=0.0, ck=0.0, avg_d=0.0, avg_c=0.0, mar_d=0.0, mar_c=0.0,
             kept=0)
    for day in (1, 2, 3):
        for hour in range(24):
            for q in range(4):
                d, c = flows(hour)
                net = d - c
                amount = net * node(hour, q) + (0.5 if d or c else 0.0)
                b["d_all"] += d
                b["c_all"] += c
                b["amount_all"] += amount
                if (day, hour, q) != (3, 19, 2):          # the point's 19:30 of day 3 is not held
                    b["priced"] += 1
                    b["d"] += d
                    b["c"] += c
                    b["amount"] += amount
                    b["at_node"] += net * node(hour, q)
                    b["at_hub"] += net * hub(hour)
                    b["d_p"] += d * node(hour, q)
                    b["c_p"] += c * node(hour, q)
                    b["nodes"].append(node(hour, q))
                    b["hubs"].append(hub(hour))
                held = day in (1, 3) and 10 <= hour <= 13
                if held:
                    b["as_all"] += 5 * (10.0 + hour) * 0.25 + 0.1
                if not held or regup(day, hour) is not None:
                    b["as_priced"] += 1
                    if held:
                        b["mw_hours"] += 5 * 0.25
                        b["at_mcpc"] += 5 * regup(day, hour) * 0.25
                        b["as_compared"] += 1
                        b["as_amount"] += 5 * (10.0 + hour) * 0.25 + 0.1
                        b["as_mcpc_compared"] += 5 * regup(day, hour) * 0.25
                if day != 2:                              # day 2 charges at 03:00, an hour without the average rate
                    b["kept"] += 1
                    b["dk"] += d
                    b["ck"] += c
                    b["avg_d"] += d * average(day, hour) / 1000.0
                    b["avg_c"] += c * average(day, hour) / 1000.0
                    b["mar_d"] += d * marginal(day, hour) / 1000.0
                    b["mar_c"] += c * marginal(day, hour) / 1000.0
    return b


def test_the_calculation_by_hand_is_the_one_written_out():
    b = by_hand()
    assert b["d_all"] == pytest.approx(3 * 8 * 2.15) and b["c_all"] == pytest.approx(3 * 8 * 2.5)
    assert b["priced"] == 287 and b["d"] == pytest.approx(b["d_all"] - 2.15)
    assert b["as_priced"] == 284 and b["as_compared"] == 28 and b["mw_hours"] == pytest.approx(35.0)
    assert b["kept"] == 192 and b["dk"] == pytest.approx(2 * 17.2) and b["ck"] == pytest.approx(2 * 20.0)


def test_the_revenue_run_against_the_calculation_by_hand(tmp_path):
    r = run_revenue(owner(tmp_path), "bess", node="FIX_RN")
    s, b = r["sums"], by_hand()
    counts = {k: s[k] for k in ("intervals", "priced", "as_priced", "as_compared", "days", "carbon_days",
                                "carbon_intervals")}
    assert counts == {"intervals": 288, "priced": 287, "as_priced": 284, "as_compared": 28, "days": 3,
                      "carbon_days": 2, "carbon_intervals": 192}
    d_rate, c_rate = b["d_p"] / b["d"], b["c_p"] / b["c"]
    expected = {
        "discharged_all_mwh": b["d_all"], "charged_all_mwh": b["c_all"], "round_trip_pct": 86.0,
        "peak_discharge_mw": 8.6, "peak_charge_mw": 10.0, "energy_amount_all_usd": b["amount_all"],
        "as_amount_all_usd": b["as_all"], "discharged_mwh": b["d"], "charged_mwh": b["c"],
        "energy_amount_usd": b["amount"], "at_node_usd": b["at_node"],
        "energy_less_node_usd": b["amount"] - b["at_node"],
        "discharge_node_usd_per_mwh": d_rate, "charge_node_usd_per_mwh": c_rate,
        "node_spread_usd_per_mwh": d_rate - c_rate, "node_mean_usd_per_mwh": sum(b["nodes"]) / len(b["nodes"]),
        "at_hub_usd": b["at_hub"], "node_less_hub_usd": b["at_node"] - b["at_hub"],
        "hub_mean_usd_per_mwh": sum(b["hubs"]) / len(b["hubs"]), "as_at_mcpc_usd": b["at_mcpc"],
        "regup_mw_hours": b["mw_hours"], "regup_at_mcpc_usd": b["at_mcpc"], "regdn_mw_hours": 0.0,
        "regdn_at_mcpc_usd": 0.0, "as_amount_usd": b["as_amount"], "as_at_mcpc_compared_usd": b["as_mcpc_compared"],
        "as_less_mcpc_usd": b["as_amount"] - b["as_mcpc_compared"], "discharged_carbon_mwh": b["dk"],
        "charged_carbon_mwh": b["ck"], "discharge_average_t": b["avg_d"], "charge_average_t": b["avg_c"],
        "average_avoided_t": b["avg_d"] - b["avg_c"], "discharge_average_kg_per_mwh": b["avg_d"] * 1000.0 / b["dk"],
        "charge_average_kg_per_mwh": b["avg_c"] * 1000.0 / b["ck"], "discharge_marginal_t": b["mar_d"],
        "charge_marginal_t": b["mar_c"], "marginal_avoided_t": b["mar_d"] - b["mar_c"],
        "discharge_marginal_kg_per_mwh": b["mar_d"] * 1000.0 / b["dk"],
        "charge_marginal_kg_per_mwh": b["mar_c"] * 1000.0 / b["ck"],
    }
    for key, value in expected.items():
        assert s[key] == pytest.approx(value), key
    # the statements less the point's price is the fixture's 0.5 in each priced interval that moved energy
    assert s["energy_less_node_usd"] == pytest.approx(0.5 * (16 + 16 + 15))
    assert s["as_less_mcpc_usd"] == pytest.approx(0.1 * 28)
    assert [m["month"] for m in r["months"]] == ["2026-07"]
    assert {k: r["months"][0][k] for k in expected} == pytest.approx({k: s[k] for k in expected})
    assert r["days_left_out"] == ["2026-07-02"]
    for name in ("revenue_intervals.csv", "revenue_months.csv", "revenue_figures.csv", "revenue_days_left_out.csv",
                 "inputs_private_statements.csv", "inputs_public.csv", "run.json", "replicate.py", "replicate.do",
                 "answer.txt"):
        assert (Path(r["folder"]) / name).is_file(), name


def test_each_interval_and_what_it_is_left_out_of(tmp_path):
    r = run_revenue(owner(tmp_path), "bess", node="FIX_RN")
    rows = {x["local_start"]: x for x in r["rows"]}
    x = rows["2026-07-03T19:15:00-05:00"]                     # discharging, the point held: 2.15 MWh at 20 + 38 + 1
    assert x["node_usd_per_mwh"] == 59.0 and x["hub_usd_per_mwh"] == 63.0
    assert x["at_node_usd"] == pytest.approx(2.15 * 59.0) and x["energy_less_node_usd"] == pytest.approx(0.5)
    x = rows["2026-07-03T19:30:00-05:00"]                     # the point's price not held: neither price is used
    assert x["node_usd_per_mwh"] is None and x["hub_usd_per_mwh"] is None and x["at_node_usd"] is None
    assert x["energy_amount_usd"] == pytest.approx(2.15 * 60.0 + 0.5)
    x = rows["2026-07-03T12:15:00-05:00"]                     # Regulation Up held, its hour's price not held
    assert x["regup_mw"] == 5.0 and x["regup_mcpc"] is None and x["as_at_mcpc_usd"] is None
    assert x["as_less_mcpc_usd"] is None and x["as_amount_usd"] == pytest.approx(5 * 22 * 0.25 + 0.1)
    x = rows["2026-07-01T13:45:00-05:00"]
    assert x["as_at_mcpc_usd"] == pytest.approx(5 * 23 * 0.25) and x["as_less_mcpc_usd"] == pytest.approx(0.1)
    x = rows["2026-07-01T09:00:00-05:00"]                     # nothing held: 0 at the prices, no statement to compare
    assert x["as_at_mcpc_usd"] == 0.0 and x["as_amount_usd"] is None and x["as_less_mcpc_usd"] is None
    # day 2 charges in the hour without the average rate: the whole day is out, its discharge too
    x = rows["2026-07-02T03:00:00-05:00"]
    assert x["average_kg_per_mwh"] is None and x["average_avoided_t"] is None and x["day_kept"] is False
    assert rows["2026-07-02T18:00:00-05:00"]["average_avoided_t"] is not None
    assert rows["2026-07-02T18:00:00-05:00"]["day_kept"] is False
    # an idle interval avoids nothing, rate or no rate
    assert rows["2026-07-01T09:00:00-05:00"]["average_avoided_t"] == 0.0
    x = rows["2026-07-03T18:00:00-05:00"]                     # 480 kg on average; the marginal cell 400 + 17 + 7 + 10
    assert x["average_avoided_t"] == pytest.approx(480.0 * 2.15 / 1000.0)
    assert x["marginal_kg_per_mwh"] == 434.0 and x["marginal_avoided_t"] == pytest.approx(434.0 * 2.15 / 1000.0)
    x = rows["2026-07-01T02:00:00-05:00"]                     # charging: CO2 added, a negative avoided
    assert x["average_avoided_t"] == pytest.approx(-320.0 * 2.5 / 1000.0)
    answer = r["answer"]
    for words in ("- Priced: 287 of 288 intervals",
                  "- Not priced, counted and left out of the energy sums below: 1 in 2026-07.",
                  "284 of 288 intervals have the price of every service they held.",
                  "- Local days in the CO2 sums: 2 of 3. Left out whole, because an interval of the day that moved "
                  "energy has no average rate for its hour: 2026-07-02.",
                  "the run does not split"):
        assert words in answer, words


def test_the_statements_kind(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    r = add(ws, FIX / "fixture_statements.csv", label="bess", kind="statements", tz="America/Chicago", state="TX")
    assert r["table"] == "private_bess_statements" and r["shape"] == "series"
    text = Path(r["path"]).read_text(encoding="utf-8")
    assert "x_license" in text and "FIXTURE" in text
    import pandas as pd
    df = pd.read_csv(r["path"], comment=None, skiprows=sum(1 for x in text.splitlines() if x.startswith("#")),
                     dtype=str, keep_default_na=False)
    counts = df["variable"].value_counts().to_dict()
    # 288 intervals give three lines each; 32 give the ancillary amount and the Regulation Up held
    assert counts == {"discharged": 288, "charged": 288, "energy_amount": 288, "as_amount": 32, "held_regup": 32}
    assert set(df["unit"]) == {"MWh", "USD", "MW"} and set(df["freq"]) == {"PT15M"} and set(df["geo"]) == {"US-TX"}
    assert df["ts_utc"].min() == "2026-07-01T05:00:00Z"

    def refused(body, said, **k):
        path = tmp_path / "statements_try.csv"
        path.write_text(MADE_UP + body, encoding="utf-8")
        with pytest.raises(PrivateFileRefused, match=said):
            add(ws, path, label="try", kind="statements", **{"tz": "America/Chicago", **k})
        assert not (ws.private / "private_try_statements.csv").exists()

    refused("start,discharged_mwh,charged_mwh\n2026-07-01 00:00,0,1\n", "needs the column")
    refused("start,discharged_mwh,charged_mwh,energy_usd,account\n2026-07-01 00:00,0,1,-20,12345\n",
            "also holds account")
    refused("start,discharged_mwh,charged_mwh,energy_usd\n2026-07-01 00:00,-1,0,-20\n", "charging goes in charged_mwh")
    refused("start,discharged_mwh,charged_mwh,energy_usd,regup_mw\n2026-07-01 00:00,0,1,-20,-5\n", "zero or more")
    refused("start,discharged_mwh,charged_mwh,energy_usd\n2026-07-01 00:00,0,1,$20\n", "not a plain number")
    refused("start,discharged_mwh,charged_mwh,energy_usd\n2026-07-01 00:00,0,1,-20\n2026-07-01 00:00,0,1,-20\n"
            "2026-07-01 00:15,0,1,-20\n", "two batteries")
    refused("start,discharged_mwh,charged_mwh,energy_usd\n2026-07-01 00:00,0,1,-20\n", "name no zone", tz=None)


@pytest.mark.parametrize("missing", TABLES)
def test_a_revenue_run_without_a_copy_is_refused_with_the_pull_to_make(tmp_path, missing):
    ws = owner(tmp_path, tables=[t for t in TABLES if t != missing])
    with pytest.raises(PrivateRunRefused, match=f"python -m erw.private pull {missing}"):
        run_revenue(ws, "bess", node="FIX_RN")
    assert list(ws.runs.iterdir()) == []


def test_what_the_revenue_run_refuses(tmp_path):
    def refused(ws, said, **k):
        with pytest.raises(PrivateRunRefused, match=said):
            run_revenue(ws, "bess", **k)
        assert list(ws.runs.iterdir()) == []

    ws = Workspace.create(tmp_path / "a" / "ws")                 # statements typed without their state
    add(ws, FIX / "fixture_statements.csv", label="bess", kind="statements", tz="America/Chicago")
    refused(ws, "name no state", node="FIX_RN")
    refused(owner(tmp_path / "b", state="CA"), "no settlement point prices", node="FIX_RN")
    ws = owner(tmp_path / "c")
    refused(ws, "as ERCOT writes it", node="fix_rn")
    refused(ws, "as ERCOT writes it", node=None)
    refused(ws, "hub is one of", node="FIX_RN", hub="ercot:HB_NOWHERE")
    refused(ws, "name the battery's own settlement point", node="HB_HUBAVG")
    refused(ws, "holds no price of ercot:NOWHERE_RN", node="NOWHERE_RN")
    # a profile held in part
    ws = owner(tmp_path / "d", tables=[t for t in TABLES if t != "epa_avert_marginal_co2_hourly"])
    table = "epa_avert_marginal_co2_hourly"
    lines = (FIX / f"fixture_public_{table}.csv").read_text(encoding="utf-8").splitlines(keepends=True)
    cut = [x for x in lines if not x.startswith("avert:texas,co2_rate_marginal,2023-03-01T11:00:00Z")]
    part = tmp_path / f"{table}.csv"
    part.write_text("".join(cut), encoding="utf-8")
    pull(ws, table, from_file=part)
    refused(ws, "holds 287 of the 288 months and local standard hours", node="FIX_RN")


def test_statements_without_any_service_need_no_service_prices(tmp_path):
    plain = tmp_path / "plain.csv"
    rows = [x for x in (FIX / "fixture_statements.csv").read_text(encoding="utf-8").splitlines()]
    out = [MADE_UP.rstrip("\n"), "start,discharged_mwh,charged_mwh,energy_usd"]
    out += [",".join(x.split(",")[:4]) for x in rows[2:]]
    plain.write_text("\n".join(out) + "\n", encoding="utf-8")
    ws = owner(tmp_path, tables=[t for t in TABLES if t != "ercot_as_prices"], statements=plain)
    r = run_revenue(ws, "bess", node="FIX_RN")
    assert r["sums"]["as_amount_all_usd"] is None and r["sums"]["as_priced"] == 288
    assert "The ancillary services over" not in r["answer"]
    assert "ercot_as_prices" not in r["answer"]


def test_the_answer_states_and_compares_and_names_every_source(tmp_path):
    answer = run_revenue(owner(tmp_path), "bess", node="FIX_RN")["answer"]
    assert answer.startswith("ERW private run: a battery owner's own statements beside its settlement point's prices")
    assert "FIXTURE. The file typed as private_bess_statements said in its first lines" in answer
    for t in TABLES:
        assert f"- public/{t}.csv. License: " in answer, t
    for word in ("should", "recommend", "we suggest", "better off", "you would", "saving", "lost"):
        assert word not in answer.lower(), word
    assert "a difference between two figures is a difference, not a gain or a loss" in answer
    assert answer.rstrip().endswith("(no connection, no other program, no write outside it).")


@pytest.mark.parametrize("leak, said", [
    (lambda out: socket.create_connection(("127.0.0.1", 9), timeout=1), "reach the network"),
    (lambda out: open(out / "revenue_copy.csv", "w"), "write outside its workspace"),
    (lambda out: subprocess.run(["curl", "http://example.invalid"]), "start another program"),
])
def test_a_revenue_run_that_leaks_fails_and_leaves_nothing_outside(tmp_path, monkeypatch, leak, said):
    ws = owner(tmp_path)
    out = tmp_path / "outside"
    out.mkdir()
    real = revenue_module.revenue_figures

    def leaking(*a):
        leak(out)
        return real(*a)

    monkeypatch.setattr(revenue_module, "revenue_figures", leaking)
    with pytest.raises(PrivateRunLeak, match=said):
        run_revenue(ws, "bess", node="FIX_RN")
    assert list(out.iterdir()) == [] and is_sealed() is None and list(ws.runs.iterdir()) == []


def test_the_revenue_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch, capsys):
    from erw.private.__main__ import main

    root = tmp_path / "ws"
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        ws = Workspace.create(root)
        typed = main(["add", str(FIX / "fixture_statements.csv"), "--label", "bess", "--kind", "statements",
                      "--tz", "America/Chicago", "--state", "TX", "--workspace", str(root)])
        for t in TABLES:
            pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
        r = run_revenue(ws, "bess", node="FIX_RN")
        code = main(["revenue", "--label", "bess", "--node", "FIX_RN", "--workspace", str(root)])
        refused = main(["revenue", "--label", "nobody", "--node", "FIX_RN", "--workspace", str(root)])
    assert w.sockets == [] and w.outside(root) == []
    assert typed == 0 and code == 0 and refused == 1
    said = capsys.readouterr()
    assert "- Priced: 287 of 288 intervals" in said.out and "Refused" in said.err
    assert "Nothing was sent" in r["answer"]


def test_the_replication_file_reproduces_every_figure_and_reads_only_the_files_beside_it(tmp_path):
    ws = owner(tmp_path)
    folder = Path(run_revenue(ws, "bess", node="FIX_RN")["folder"])
    alone = tmp_path / "alone"
    shutil.copytree(folder, alone)
    shutil.rmtree(ws.root)

    def replicate():
        return subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                              encoding="utf-8", cwd=str(tmp_path))

    done = replicate()
    assert done.returncode == 0, done.stdout + done.stderr
    # 288 intervals x 28 (27 figures and the local start) and the days left out; 52 figures for the month and 52 for all
    assert "8065 interval figures made again" in done.stdout
    assert "8169 of 8169 figures inside the tolerance" in done.stdout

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

    def field_of(start, column):
        def change(text):
            lines = text.split("\n")
            names = lines[0].split(",")
            i = next(k for k, x in enumerate(lines) if x.startswith(start))
            cells = lines[i].split(",")
            j = names.index(column)
            cells[j] = repr(float(cells[j]) + 1.0)
            lines[i] = ",".join(cells)
            return "\n".join(lines)
        return change

    changed("revenue_figures.csv", once("priced,287.0,count", "priced,286.0,count"), "8168 of 8169")
    changed("revenue_intervals.csv", field_of("2026-07-01T07:00:00Z,", "marginal_avoided_t"), "| marginal_avoided_t |")
    changed("revenue_intervals.csv", field_of("2026-07-01T15:00:00Z,", "as_at_mcpc_usd"), "| as_at_mcpc_usd |")
    changed("revenue_days_left_out.csv", once("2026-07-02,", "2026-07-01,"), "the days left out of the CO2 sums")
    assert replicate().returncode == 0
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
            ROOT / "docs" / "methods" / "private_data_battery.md",
            ROOT / "docs" / "reviews" / "review-2026-12-14-window2-private.md", ROOT / "package" / "README.md",
            ROOT / "docs" / "state" / "progress_c906.md"]
    docs = [d for d in docs if d.is_file()]
    if not docs:
        pytest.skip("not a clone, or the documents are not written yet")
    answer = run_revenue(owner(tmp_path), "bess", node="FIX_RN")["answer"]
    figures = set()
    for line in answer.splitlines():
        if line.startswith(("2026-", "- Discharged", "- The", "- At the", "- Regulation", "- Together", "- Over the",
                            "- Statements")):
            for token in line.replace("|", " ").split():
                token = token.strip(".,;:()")
                if token.count(".") == 1 and token.replace(".", "").replace(",", "").replace("-", "").isdigit() \
                        and len(token) >= 5:
                    figures.add(token)
    assert len(figures) >= 8
    for d in docs:
        text = d.read_text(encoding="utf-8")
        found = sorted(f for f in figures if f in text)
        assert not found, f"{d.name} holds figure(s) of a fixture's answer: {found}"
