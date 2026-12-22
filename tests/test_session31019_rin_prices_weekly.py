"""Session 31019: epa_rin_prices_weekly. No network: a stand-in for EPA's dashboard, its figures made up for the test.

    python -m unittest tests.test_session31019_rin_prices_weekly -v
"""

import contextlib
import copy
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import epa_rin_prices_weekly as W  # noqa: E402
import erw_validate as V  # noqa: E402

A, B, C = "2010-06-28", "2010-07-05", "2010-12-27"      # the first week, the next, and one that holds 1 January


def day(w):
    t = pd.Timestamp(w)
    return [f"{t.month}/{t.day}/{t.year}", (t - pd.Timestamp("1899-12-30")).days]


def words(*x):
    return [[str(v), "NaN"] for v in x]


def dashboard():
    """{object: its rows}: D3 to D6 in week A; D3 in B of two vintages; D4 in C, on both sides of 1 January."""
    price = [(w, y, r, d, q, p) for w, y, r, d, q, p in [
        (A, 2010, 2010, "D3", "Unverified", 1.0), (A, 2010, 2010, "D4", "Unverified", 0.5), (A, 2010, 2010, "D5", "Unverified", 0.4), (A, 2010, 2010, "D6", "Unverified", 0.02),
        (B, 2010, 2010, "D3", "Unverified", 1.0), (B, 2010, 2010, "D3", "Q-RIN", 2.0), (C, 2010, 2010, "D4", "Unverified", 0.6), (C, 2011, 2010, "D4", "Unverified", 0.8)]]
    chart = [(A, "3", 1.0), (A, "4", 0.5), (A, "5", 0.4), (A, "6", 0.02), (B, "3", 1.23456789), (C, "4", 0.75)]
    volume = [(w, y, r, d, a, q, n) for w, y, r, d, q, _ in price for a, n in (("Separated", 100), ("Assigned", 7))]
    return {"chart": [[day(w), [d, int(d)], ["", p]] for w, d, p in chart], "price": [[day(x[0]), *words(*x[1:-1]), ["", x[-1]]] for x in price],
            "volume": [[day(x[0]), *words(*x[1:-1]), ["", x[-1]]] for x in volume]}


class Socket:
    """EPA's end of the connection. change(name, layout, properties) alters an object before it is given."""

    def __init__(self, rows, change=None):
        self.rows, self.change, self.answers, self.asked = rows, change, [{"method": "OnConnected"}], []

    def __enter__(self):
        return self

    def __exit__(self, *e):
        return False

    def recv(self, timeout=None):
        return json.dumps(self.answers.pop(0))

    def send(self, text):
        q = json.loads(text)
        self.asked.append(q["method"])
        self.answers.append(dict(id=q["id"], result=self.result(q["handle"], q["method"], q["params"])))

    def result(self, handle, method, params):
        names = list(W.OBJECTS)
        if method == "OpenDoc":
            return dict(qReturn=dict(qHandle=1))
        if method == "GetAppLayout":
            return dict(qLayout=dict(qTitle="Public RFS2 Data V2", qLastReloadTime="2026-12-17T13:25:42.645Z"))
        if method == "GetObject":
            return dict(qReturn=dict(qHandle=9 if params[0] == W.THROUGH else 10 + [W.OBJECTS[n]["id"] for n in names].index(params[0])))
        if handle == 9:
            return dict(qLayout=dict(qHyperCube=dict(qGrandTotalRow=[dict(qText="EMTS transactions through Nov, 30, 2026")])))
        name = names[handle - 10]
        o, rows = W.OBJECTS[name], self.rows[name]
        if method == "GetHyperCubeData":
            a = params[1][0]
            assert a["qWidth"] * a["qHeight"] <= W.CELLS
            return dict(qDataPages=[dict(qMatrix=[[dict(qText=c[0], qNum=c[1]) for c in r] for r in rows[a["qTop"]:a["qTop"] + a["qHeight"]]])])
        lay = dict(qMeta=dict(privileges=["read", "exportdata"], title=o["title"]), qSelectionInfo={},
                   qHyperCube=dict(qSize=dict(qcx=len(o["columns"]), qcy=len(rows)), qDimensionInfo=[dict(qFallbackTitle=c) for c in o["columns"][:-1]],
                                   qMeasureInfo=[dict(qFallbackTitle=o["columns"][-1])], qGrandTotalRow=[dict(qNum=sum(r[-1][1] for r in rows))]))
        prop = dict(title=o["title"], qHyperCubeDef=dict(qMeasures=[dict(qDef=dict(qDef=o["formula"]))]))
        if self.change:
            self.change(name, lay, prop)
        return dict(qLayout=lay) if method == "GetLayout" else dict(qProp=prop)


def run_it(folder, rows=None, change=None, args=()):
    """The whole connector over the stand-in: (exit code, header, rows, the connection)."""
    kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
    ws = Socket(rows or dashboard(), change)
    W.ip.RAW.by_hash.clear()      # a run is one process: bytes another test's folder holds are saved again

    class Web:
        cookies = [mock.Mock(value="s")]

        def get(self, url, headers=None, timeout=None):
            assert (url, headers) == (W.TREND, W.UA)
            ws.asked.append("page")
            return mock.Mock(status_code=200)

    try:
        with mock.patch.dict(os.environ, {"ERW_LOCK_EXEMPT": "1"}), mock.patch.object(W.requests, "Session", Web), mock.patch.object(W.ip.time, "sleep"), \
                mock.patch("websockets.sync.client.connect", lambda url, **k: ws), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = W.main(["--out-dir", folder, *args])
    finally:
        for k, v in kept.items():
            setattr(W.ip, k, v)
    path = os.path.join(folder, W.NAME + ".csv")
    if not os.path.exists(path):
        return code, None, None, ws
    with open(path, encoding="utf-8") as h:
        lines = h.read().splitlines()
    return code, "\n".join(x for x in lines if x.startswith("#")), list(csv.DictReader(x for x in lines if not x.startswith("#"))), ws


class TheRun(unittest.TestCase):
    def test_the_table(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(W, "CELLS", 14):      # two rows an answer: the pages are joined
            code, head, rows, ws = run_it(d)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(V.main([os.path.join(d, W.NAME + ".csv")]), 0)
        self.assertEqual((code, ws.asked[:2]), (0, ["page", "OpenDoc"]))
        got = {(r["entity"], r["variable"], r["ts_utc"][:10]): r["value"] for r in rows}
        self.assertEqual(len(got), len(rows))
        self.assertEqual(float(got["epa_rin:d3", "price_weekly_avg", B]), 1.234568)                       # EPA's chart, not our average
        self.assertEqual(float(got["epa_rin:d3:rin2010:q_rin", "price_weekly_avg", B]), 2.0)
        self.assertEqual((got["epa_rin:d3", "volume_separated", B], got["epa_rin:d3", "volume_assigned", B]), ("200", "14"))
        self.assertEqual({(r["unit"], r["variable"][:5]) for r in rows}, {("USD", "price"), ("count", "volum")})
        self.assertEqual({(r["freq"], r["geo"], r["vintage"]) for r in rows}, {("P1W", "US", "2026-12-17T13:25:42Z")})
        self.assertIn("EMTS transactions through Nov, 30, 2026", head)
        self.assertNotIn(("epa_rin:d5", "price_weekly_avg", B), got)                                      # no trade, no row

    def test_a_week_with_1_january(self):
        with tempfile.TemporaryDirectory() as d:
            rows = run_it(d)[2]
        got = {(r["entity"], r["variable"]): float(r["value"]) for r in rows if r["ts_utc"][:10] == C and "price" in r["variable"]}
        self.assertEqual(got, {("epa_rin:d4", "price_weekly_avg"): 0.75, ("epa_rin:d4:rin2010:unverified", "price_weekly_avg"): 0.6,
                               ("epa_rin:d4:rin2010:unverified", "price_weekly_avg_new_year"): 0.8})

    def test_offline_reads_what_was_saved(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run_it(d, args=["--offline"])[0], 1)      # nothing saved yet
            first = run_it(d)[2]
            raw = os.path.join(d, "raw", W.CONNECTOR)
            os.rename(os.path.join(raw, max(os.listdir(raw))), os.path.join(raw, "20260101T000000Z"))      # two runs in one second share a folder
            code, _, rows, ws = run_it(d, args=["--offline"])
        self.assertEqual((code, ws.asked, len(rows)), (0, [], len(first)))


class Stops(unittest.TestCase):
    def test_what_is_not_as_read_writes_nothing(self):
        def cell(name, r, c, v):
            x = copy.deepcopy(dashboard())
            x[name][r][c] = v
            return dict(rows=x)

        def only(name, do):
            return dict(change=lambda n, lay, prop: do(lay, prop) if n == name else None)
        bad = {"a title": only("chart", lambda lay, p: p.update(title="Daily RIN Prices")),
               "a formula": only("price", lambda lay, p: p["qHyperCubeDef"]["qMeasures"][0]["qDef"].update(qDef="Avg(Price)")),
               "a column": only("volume", lambda lay, p: lay["qHyperCube"]["qDimensionInfo"][4].update(qFallbackTitle="Type")),
               "no right to export": only("price", lambda lay, p: lay["qMeta"].update(privileges=["read"])),
               "a selection": only("chart", lambda lay, p: lay.update(qSelectionInfo={"qInSelections": True})),
               "a row short": only("chart", lambda lay, p: lay["qHyperCube"]["qSize"].update(qcy=7)),
               "the total": only("volume", lambda lay, p: lay["qHyperCube"].update(qGrandTotalRow=[dict(qNum=5)])),
               "a Tuesday": cell("chart", 4, 0, day("2010-07-06")), "an empty price": cell("price", 0, 5, ["-", "NaN"]), "a price above the filter": cell("price", 1, 5, ["", 3.01]),
               "a D code": cell("volume", 0, 3, ["D7", "NaN"]), "a QAP type": cell("price", 5, 4, ["A-RIN", "NaN"]), "a transfer year": cell("price", 1, 1, ["2011", 2011]),
               "a chart price outside its vintages": cell("chart", 4, 2, ["", 2.5]), "a week the chart lacks": cell("chart", 4, 0, day("2010-07-12"))}
        for what, k in bad.items():
            with self.subTest(what), tempfile.TemporaryDirectory() as d:
                self.assertEqual(run_it(d, **k)[:2], (1, None))

    def test_a_pause_is_asked_first(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(W.ip, "paused_host", lambda host: {"scope": "epa"}):
            code, head, _, ws = run_it(d)
        self.assertEqual((code, head, ws.asked), (1, None, []))


class TheFiles(unittest.TestCase):
    def test_no_long_dash(self):
        for f in ("warehouse/connectors/epa_rin_prices_weekly.py", "docs/methods/epa_rin_prices_weekly.md", "tests/test_session31019_rin_prices_weekly.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                t = h.read()
            self.assertFalse(chr(0x2014) in t or chr(0x2013) in t, f)


if __name__ == "__main__":
    unittest.main()
