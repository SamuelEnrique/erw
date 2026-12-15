"""Chain 915 (session 24005): the private load run (erw/private/load.py).

A flat load's last twelve whole months at a hub's price, beside the same months on the reader's own contract: the
contract arithmetic of the ERW's Datacenters page (site/lib/datacenter.ts, contractResult) with the reader's typed
terms where the page has two typed fields and a starting size.

What these hold: every figure against a calculation by hand written out here; that the twelve months are the last
twelve held whole and a month held in part is never used; that with fewer than twelve in a row the run is refused,
not shortened; that the terms in force are those of the last day of the twelve months; that a missing price or share
is refused, never assumed; that a place without a public wholesale table is refused with the reason; that the run is
sealed; and that its replication file reproduces every figure.

Every figure asserted here is a figure of the FIXTURES under package/tests/fixtures/private: invented numbers, not
data, not a real contract and not ERCOT's prices.

    python -m pytest package/tests/test_private_load.py -v
"""

import csv
import json
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, ROOT, Watch  # noqa: E402

import erw.private.load as load_module  # noqa: E402
import erw.private.public  # noqa: E402, F401
from erw.private import PrivateRunLeak, Workspace, add, is_sealed, pull, run_load  # noqa: E402
from erw.private.load import LOAD_FIELDS, last_whole_months, load_figures  # noqa: E402
from erw.private.run import PrivateRunRefused  # noqa: E402

ERCOT = "ercot_peak_premium_monthly"
MADE_UP = "# MADE UP by package/tests/test_private_load.py to be checked for its form: invented numbers, not data.\n"

# the fixture's twelve whole months, July 2025 to June 2026: (month, the made-up mean in USD/MWh, 15-minute intervals)
TWELVE = [("2025-07", 27.0, 2976), ("2025-08", 28.0, 2976), ("2025-09", 29.0, 2880), ("2025-10", 30.0, 2976),
          ("2025-11", 31.0, 2884), ("2025-12", 32.0, 2976), ("2026-01", 30.0, 2976), ("2026-02", 32.0, 2688),
          ("2026-03", 34.0, 2972), ("2026-04", 36.0, 2880), ("2026-05", 38.0, 2976), ("2026-06", 40.0, 2880)]


def site(tmp_path, state="TX", terms=None):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, terms or FIX / "fixture_contract.csv", label="site1", kind="terms", state=state)
    pull(ws, ERCOT, from_file=FIX / f"fixture_public_{ERCOT}.csv")
    return ws


def terms_file(tmp_path, body):
    f = tmp_path / "terms.csv"
    f.write_text(MADE_UP + "term,value,unit,from\n" + body, encoding="utf-8")
    return f


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# ----------------------------------------------------------------------------------------------------- the rules

def test_the_last_whole_months_are_twelve_in_a_row_ending_with_the_newest_whole_one():
    prices = {m: p for m, p, _n in TWELVE}
    counts = {m: float(n) for m, _p, n in TWELVE}
    span, missing = last_whole_months(prices, counts, "America/Chicago", 15)
    assert span == [m for m, _p, _n in TWELVE] and missing == []
    # the month in progress is held in part: it is not the end of the span
    prices["2026-07"], counts["2026-07"] = 42.0, 1500.0
    assert last_whole_months(prices, counts, "America/Chicago", 15) == (span, [])
    # a month inside the span that lost one interval is named, and no older month is taken in its place
    counts["2025-11"] = 2883.0
    assert last_whole_months(prices, counts, "America/Chicago", 15) == (span, ["2025-11"])
    assert last_whole_months({}, {}, "America/Chicago", 15) == ([], [])
    assert load_module._months_ending("2026-02", 3) == ["2025-12", "2026-01", "2026-02"]
    assert len(load_module._months_ending("2026-06", 12)) == 12


def test_the_arithmetic_is_the_pages_contract_arithmetic():
    """site/lib/datacenter.ts, contractResult, per megawatt: cost is the sum of the hourly prices (USD per MW),
    energy the hours. contracted = share x energy x mw x price; market = (1 - share) x cost x mw."""
    months = [{"month": "2026-01", "intervals": 2976, "hours": 744.0, "hub": 30.0},
              {"month": "2026-02", "intervals": 2688, "hours": 672.0, "hub": 50.0}]
    f = load_figures(2.0, 40.0, 25.0, months)
    cost, energy, mw, share, price = 30.0 * 744 + 50.0 * 672, 744.0 + 672.0, 2.0, 0.25, 40.0     # the page's names
    contracted, market = share * energy * mw * price, (1 - share) * cost * mw
    s = f["sums"]
    assert s["contracted_usd"] == pytest.approx(contracted) and s["rest_at_hub_usd"] == pytest.approx(market)
    assert s["on_contract_usd"] == pytest.approx(contracted + market)
    assert s["on_contract_usd_per_mwh"] == pytest.approx((contracted + market) / (energy * mw))   # the page's `per`
    assert s["at_hub_usd"] == pytest.approx(cost * mw)                                             # `without`
    assert s["hub_usd_per_mwh"] == pytest.approx(cost / energy)                                    # `perWithout`
    assert s["energy_mwh"] == pytest.approx(energy * mw) and s["months_contract_price_above_hub"] == 1
    # no contract and a whole contract are the two ends
    assert load_figures(2.0, 40.0, 0.0, months)["sums"]["contract_less_hub_usd"] == 0.0
    assert load_figures(2.0, 40.0, 100.0, months)["sums"]["on_contract_usd_per_mwh"] == pytest.approx(40.0)
    if (ROOT / "site" / "lib" / "datacenter.ts").is_file():
        ts = (ROOT / "site" / "lib" / "datacenter.ts").read_text(encoding="utf-8")
        assert "const contracted = share * s.energy * mw * c.price;" in ts
        assert "const market = (1 - share) * s.cost * mw;" in ts
        assert "mw: [0.1, 10000]" in ts and "DEFAULTS = { mw: 100," in ts
        assert [f[:4] for f in LOAD_FIELDS if f[0] == "mw"] == [("mw", 0.1, 10000.0, 100.0)]


# ------------------------------------------------------------------------------------------------------- the run

def test_the_load_run_against_a_calculation_by_hand(tmp_path):
    ws = site(tmp_path)
    r = run_load(ws, "site1")
    got = {i["field"]: (float(i["value"]), i["from"]) for i in r["inputs"]}
    assert got["mw"] == (10.0, "the reader's terms: contract_power of private_site1_terms, holding from 2025-01-01")
    # the fixture's price of 15 July 2026 is after the twelve months end (30 June 2026): it is not the one in force
    assert got["price"] == (35.0, "the reader's terms: contract_price of private_site1_terms, holding from 2025-01-01")
    assert got["share"][0] == 60.0
    assert [x["month"] for x in r["rows"]] == [m for m, _p, _n in TWELVE]
    # by hand: the intervals of the twelve months are a year of hours
    intervals = sum(n for _m, _p, n in TWELVE)
    assert intervals == 35040 and intervals * 0.25 == 8760.0
    per_mw = sum(p * n * 0.25 for _m, p, n in TWELVE)             # USD for one MW through the twelve months
    assert per_mw == 282357.0
    s = r["sums"]
    assert s["hours"] == 8760.0 and s["energy_mwh"] == pytest.approx(87600.0)        # 10 MW
    assert s["at_hub_usd"] == pytest.approx(2823570.0)                                # 10 x 282,357
    assert s["hub_usd_per_mwh"] == pytest.approx(282357.0 / 8760.0)
    assert s["contracted_usd"] == pytest.approx(0.6 * 87600.0 * 35.0)                 # 1,839,600
    assert s["rest_at_hub_usd"] == pytest.approx(0.4 * 2823570.0)                     # 1,129,428
    assert s["on_contract_usd"] == pytest.approx(2969028.0)
    assert s["on_contract_usd_per_mwh"] == pytest.approx(2969028.0 / 87600.0)
    assert s["contract_less_hub_usd"] == pytest.approx(145458.0)
    assert s["months_contract_price_above_hub"] == 9                                  # the nine months below 35
    march = r["rows"][8]
    assert march["month"] == "2026-03" and march["hours"] == 743.0                    # daylight saving begins
    assert march["at_hub_usd"] == pytest.approx(34.0 * 743.0 * 10.0)
    assert march["on_contract_usd"] == pytest.approx(0.6 * 7430.0 * 35.0 + 0.4 * 34.0 * 7430.0)
    assert sorted(p.name for p in Path(r["folder"]).iterdir()) == [
        "answer.txt", "inputs_private_terms.csv", "inputs_public.csv", "load_figures.csv", "load_inputs.csv",
        "load_months.csv", "replicate.do", "replicate.py", "run.json"]
    manifest = json.loads((Path(r["folder"]) / "run.json").read_text(encoding="utf-8"))
    assert manifest["months"][0] == "2025-07" and manifest["months"][-1] == "2026-06" and manifest["sealed"] is True


def test_what_is_typed_for_the_run_stands_in_place_of_the_terms_and_the_size_alone_has_a_starting_value(tmp_path):
    ws = site(tmp_path, terms=terms_file(tmp_path, "contract_price,35,USD/MWh,2025-01-01\n"
                                                   "contract_share,60,pct,2025-01-01\n"))
    r = run_load(ws, "site1", price=41.5)
    got = {i["field"]: (float(i["value"]), i["from"]) for i in r["inputs"]}
    assert got["price"] == (41.5, "typed for this run")
    assert got["mw"] == (100.0, load_module.SIZE_FROM) and "starting value" in got["mw"][1]
    assert r["sums"]["energy_mwh"] == pytest.approx(876000.0)
    assert "- Load: 100 MW, flat (the Datacenters page's starting value" in r["answer"]
    # a price in USD per kWh is typed as USD per MWh
    ws2 = site(tmp_path / "b", terms=terms_file(tmp_path, "contract_price,0.035,USD/kWh,2025-01-01\n"
                                                          "contract_share,60,pct,2025-01-01\n"))
    assert float(run_load(ws2, "site1")["inputs"][1]["value"]) == pytest.approx(35.0)


@pytest.mark.parametrize("body, kw, said", [
    ("contract_share,60,pct,2025-01-01\n", {}, "no contract_price .* no price is assumed"),
    ("contract_price,35,USD/MWh,2025-01-01\n", {}, "no contract_share .* no share is assumed"),
    ("contract_price,35,USD/MWh,2026-07-15\ncontract_share,60,pct,2025-01-01\n", {}, "no contract_price on the last day"),
    ("contract_price,35,USD/MWh,2025-01-01\ncontract_share,160,pct,2025-01-01\n", {}, "share is 160 pct, outside"),
    ("contract_price,35,USD/MWh,2025-01-01\ncontract_share,60,pct,2025-01-01\n", {"mw": 0}, "mw is 0 MW, outside"),
    ("contract_price,35,USD/MWh,2025-01-01\ncontract_share,60,pct,2025-01-01\n", {"price": -1}, "price is -1"),
    ("contract_price,35,USD/MWh,2025-01-01\ncontract_share,60,pct,2025-01-01\n", {"hub": "ercot:HB_NOWHERE"},
     "hub is one of"),
])
def test_a_missing_or_impossible_number_is_refused_never_assumed(tmp_path, body, kw, said):
    ws = site(tmp_path, terms=terms_file(tmp_path, body))
    with pytest.raises(PrivateRunRefused, match=said):
        run_load(ws, "site1", **kw)
    assert list(ws.runs.iterdir()) == []


def test_a_place_without_a_public_wholesale_table_is_refused_with_the_reason(tmp_path):
    ws = site(tmp_path, state="CA")
    with pytest.raises(PrivateRunRefused, match="no wholesale price table under a public license for US-CA .* No "
                                                "price is borrowed"):
        run_load(ws, "site1")
    ws = Workspace.create(tmp_path / "none")
    add(ws, FIX / "fixture_contract.csv", label="site1", kind="terms")   # typed without a state
    with pytest.raises(PrivateRunRefused, match="name no state"):
        run_load(ws, "site1")
    add(ws, FIX / "fixture_contract.csv", label="site1", kind="terms", state="TX", replace=True)
    with pytest.raises(PrivateRunRefused, match="pull ercot_peak_premium_monthly"):
        run_load(ws, "site1")                                             # the public copy is not in the workspace
    assert list(ws.runs.iterdir()) == []


def test_fewer_than_twelve_whole_months_in_a_row_is_refused_not_shortened(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_contract.csv", label="site1", kind="terms", state="TX")
    text = (FIX / f"fixture_public_{ERCOT}.csv").read_text(encoding="utf-8")
    short = tmp_path / f"{ERCOT}.csv"
    # November 2025 with one interval missing
    short.write_text(text.replace("n_intervals,2025-11-01T00:00:00Z,2884,", "n_intervals,2025-11-01T00:00:00Z,2883,"),
                     encoding="utf-8")
    pull(ws, ERCOT, from_file=short)
    with pytest.raises(PrivateRunRefused, match="not held whole: 2025-11"):
        run_load(ws, "site1")
    # a copy that begins in 2026 holds six whole months
    lines = [x for x in text.splitlines() if ",2025-" not in x]
    short.write_text("\n".join(lines) + "\n", encoding="utf-8")
    pull(ws, ERCOT, from_file=short)
    with pytest.raises(PrivateRunRefused, match="does not hold 12 whole months in a row"):
        run_load(ws, "site1")
    assert list(ws.runs.iterdir()) == []


def test_the_answer_states_and_compares_and_names_every_source(tmp_path):
    ws = site(tmp_path)
    answer = run_load(ws, "site1")["answer"]
    assert answer.splitlines()[1].startswith("PRIVATE.")
    for line in ("- Months: 2025-07 to 2026-06, the last 12 the copy holds whole (8,760 hours).",
                 "private/private_site1_terms.csv: the reader's own rows. License: private.",
                 "public/ercot_peak_premium_monthly.csv. License: public",
                 "a difference, not a gain or a loss the reader would have had",
                 "no delivery, no ancillary service or uplift charges, no capacity charge",
                 "Nothing was sent: the run was sealed to this workspace"):
        assert line in answer, line
    for word in ("should", "recommend", "better", "worse", "advice", "you would save", "cheaper", "good deal"):
        assert word not in answer.lower(), word
    log = rows_of(ws.root / "log.csv")
    assert log[-1]["action"] == "run" and "35" not in log[-1]["detail"]


# ------------------------------------------------------------------------------------------ sealed, and proved

@pytest.mark.parametrize("leak, said", [
    (lambda out: socket.create_connection(("127.0.0.1", 9), timeout=1), "reach the network"),
    (lambda out: open(out / "contract_copy.csv", "w"), "write outside its workspace"),
    (lambda out: subprocess.run(["curl", "http://example.invalid"]), "start another program"),
])
def test_a_load_run_that_leaks_fails_and_leaves_nothing_outside(tmp_path, monkeypatch, leak, said):
    ws = site(tmp_path)
    out = tmp_path / "outside"
    out.mkdir()
    real = load_module.load_figures

    def leaking(*a):
        leak(out)
        return real(*a)

    monkeypatch.setattr(load_module, "load_figures", leaking)
    with pytest.raises(PrivateRunLeak, match=said):
        run_load(ws, "site1")
    assert list(out.iterdir()) == [] and is_sealed() is None and list(ws.runs.iterdir()) == []


def test_the_load_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch, capsys):
    from erw.private.__main__ import main

    root = tmp_path / "ws"
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        ws = Workspace.create(root)
        add(ws, FIX / "fixture_contract.csv", label="site1", kind="terms", state="TX")
        pull(ws, ERCOT, from_file=FIX / f"fixture_public_{ERCOT}.csv")
        r = run_load(ws, "site1")
        code = main(["load", "--label", "site1", "--mw", "50", "--share", "25", "--workspace", str(root)])
        refused = main(["load", "--label", "nobody", "--workspace", str(root)])
    assert w.sockets == [] and w.outside(root) == []
    assert code == 0 and refused == 1
    said = capsys.readouterr()
    assert "- Load: 50 MW, flat (typed for this run)." in said.out and "Refused" in said.err
    assert "Nothing was sent" in r["answer"]


def test_the_replication_file_reproduces_every_figure_and_reads_only_the_files_beside_it(tmp_path):
    ws = site(tmp_path)
    folder = Path(run_load(ws, "site1")["folder"])
    alone = tmp_path / "alone"
    shutil.copytree(folder, alone)
    shutil.rmtree(ws.root)
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8", cwd=str(tmp_path))
    assert done.returncode == 0, done.stdout + done.stderr
    assert "108 of 108 figures inside the tolerance" in done.stdout          # 12 months x 8, and 12 for the year
    # it fails when a figure of the run is changed by hand
    path = alone / "load_figures.csv"
    text = path.read_text(encoding="utf-8")
    assert "on_contract_usd,2969028.0,USD" in text
    path.write_text(text.replace("on_contract_usd,2969028.0,USD", "on_contract_usd,2969128.0,USD"), encoding="utf-8")
    done = subprocess.run([sys.executable, "-I", str(alone / "replicate.py")], capture_output=True, text=True,
                          encoding="utf-8")
    assert done.returncode == 1 and "107 of 108" in done.stdout
    # the two files use the standard library alone, and the Stata file says it was not run
    py = (alone / "replicate.py").read_text(encoding="utf-8")
    assert '"w"' not in py and "write(" not in py and "import socket" not in py and "urllib" not in py
    do = (alone / "replicate.do").read_text(encoding="utf-8")
    assert "Not run: Stata is not on the machine that wrote this file" in do
    for word in ("http", "copy ", "export ", "outsheet", 'save "', "shell"):
        assert word not in do, word


def test_no_figure_of_the_fixtures_answer_is_written_in_a_document(tmp_path):
    docs = [ROOT / "docs" / "private_data.md", ROOT / "docs" / "methods" / "private_data.md",
            ROOT / "docs" / "methods" / "private_data_battery.md",
            ROOT / "docs" / "reviews" / "review-2026-12-14-private.md", ROOT / "package" / "README.md",
            ROOT / "docs" / "state" / "progress_c915.md", ROOT / "docs" / "state" / "note_2026-12-14_portable_c915.md"]
    docs = [d for d in docs if d.is_file()]
    if not docs:
        pytest.skip("not a clone, or the documents are not written yet")
    r = run_load(site(tmp_path), "site1")
    figures = {f"{v:,.0f}" for k, v in r["sums"].items() if k.endswith("_usd")}
    figures |= {f"{v:,.2f}" for k, v in r["sums"].items() if k.endswith("_per_mwh")}
    figures |= {f"{x['at_hub_usd']:,.0f}" for x in r["rows"]} | {f"{x['on_contract_usd']:,.0f}" for x in r["rows"]}
    assert len(figures) > 25
    for d in docs:
        text = d.read_text(encoding="utf-8")
        found = sorted(f for f in figures if f in text)
        assert not found, f"{d.name} holds figure(s) of a fixture's answer: {found}"
