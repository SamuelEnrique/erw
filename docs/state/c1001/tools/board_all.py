"""Chain 1001 (session 43700): every price the board page's preview shows, from main's own site/data/board.json.

    python docs/state/c1001/tools/board_all.py        (after from_main.sh; reads runs/c1001/main/board.json and site/public/board/s)

Writes site/data/design1001/board_all.json:
    built, sources, grids (the grids whose prices are held for a license, with the rows left out of each), groups [id, title]
    rows  one a price: id, g group, l name, a place, u unit, f frequency, s source, t and v newest, w m y moves [percent, change, from], lo hi a year's range, av its mean,
          b its basis (an index into bases), fx its formula, tg its tags, sp the last points [first day, days on, values] (not for the states' groups), nw points newer than the
          history file the reader opens (site/public/board/s/<id>.json, which the branch holds as of an earlier day)
          on: of a hub's day-ahead price, the last day that every hub shown holds [day, price, mean of the seven days to it, mean of the same seven weekdays 52 weeks before]
    autumn  Henry Hub over its last hundred days [day, price, the price a year before]
    five  gas in storage against the mean of the same week in the five years before [mean, percent]; store  the same for each of the last 53 weeks [day, stored, mean]
A row that is not "ok" is left out, and so is every row of a grid whose prices are held, a spread against one included. Nothing is filled, scaled or estimated.
"""
import json
import pathlib
import re
import sys
from datetime import date, timedelta

ROOT = pathlib.Path(__file__).resolve().parents[4]
HELD = {"NYISO": "nyiso", "ISO-NE": "isone", "PJM": "pjm", "MISO": "miso"}
# the prices the page's opening ranks by their week: one a commodity and place, daily or weekly, none a power price (power has its own table)
WATCH = """eia-wti-cushing-spot eia-brent-spot eia-henry-hub-spot eia-eer-epmru-pf4-y35ny-dpg-spot eia-eer-epd2dxl0-pf4-y35ny-dpg-spot eia-eer-epjk-pf4-rgc-dpg-spot eia-eer-epd2f-pf4-y35ny-dpg-spot eia-eer-epllpa-pf4-y44mb-dpg-spot""".split()
HUB = re.compile(r"^(ercot-(hb|lz)-\w+|caiso-th-\w+-gen-apnd|spp-spp(north|south)-hub)-da$")
STORE = "Working gas in storage", "Lower 48 states, weekly"
STATES = {"gasprices", "retailpower", "plantfuel", "heating"}


def held(r):
    g = (r.get("tags") or {}).get("grid")
    return next((n for n, p in HELD.items() if g == n or re.search(rf"(^|-){p}(-|$)", r["id"]) or n in r["label"] or n in (r.get("at") or "")), None)


def moved(pts, t, days):
    """The change in percent from the last price held `days` before t (or up to a week before that), as the board counts a move."""
    t1 = date.fromisoformat(t) - timedelta(days=days)
    old = max((d for d in pts if t1 - timedelta(days=7) <= date.fromisoformat(d) <= t1), default=None)
    return None if old is None or pts[old] <= 0 else round(100 * (pts[t] - pts[old]) / abs(pts[old]), 2)


def main():
    # session 43708: python board_all.py <a copy of main's board.json> <main's commit> reads that copy, so that the copy of 25 December (which the front page was built from) stays
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "runs/c1001/main/board.json"
    b = json.loads(src.read_text(encoding="utf-8"))
    out, gone, bases, years, hubs, five = [], {}, [], {}, {}, None
    for r in b["rows"]:
        if h := held(r):
            gone[h] = gone.get(h, 0) + 1
            continue
        if r["status"] != "ok" or r["group"] == "equities":
            continue
        basis = r.get("basis") or ""
        if basis not in bases:
            bases.append(basis)
        mv = {k: [m["pct"], m["ch"], m["t"]] for k in "wmy" if (m := (r.get("moves") or {}).get(k))}
        x = {"id": r["id"], "g": r["group"], "l": r["label"], "a": r.get("at") or "", "u": r["unit"], "f": r["freq"], "s": r["source"], "t": r["last"]["t"], "v": r["last"]["v"], "b": bases.index(basis), **mv}
        if (g := r.get("range")) and g.get("n", 0) and g["n"] > 3:
            x["lo"], x["hi"] = g["lo"], g["hi"]
        if r.get("avg365"):
            x["av"] = r["avg365"]["v"]
        if r.get("formula"):
            x["fx"] = r["formula"]
        if r.get("tags"):
            x["tg"] = r["tags"]
        sp = r.get("spark")
        if sp:
            t0 = date.fromisoformat(sp["t0"])
            pts = [((t0 + timedelta(days=d)).isoformat(), v) for d, v in zip(sp["d"], sp["v"])]
            h = json.loads((ROOT / f"site/public/board/s/{r['id']}.json").read_text(encoding="utf-8"))
            end = (date.fromisoformat(h["t0"]) + timedelta(days=h["d"][-1])).isoformat()
            new = [p for p in pts if p[0] > end]
            if new:
                x["nw"] = new
            if pts[-1] != (r["last"]["t"], r["last"]["v"]):
                raise SystemExit(f"{r['id']}: the line ends at {pts[-1]}, the row says {r['last']}")
            if r["group"] not in STATES:
                x["sp"] = [sp["t0"], sp["d"], sp["v"]]
        out.append(x)
        if HUB.match(r["id"]):
            hubs[r["id"]] = {(date.fromisoformat(h["t0"]) + timedelta(days=d)).isoformat(): v for d, v in zip(h["d"], h["v"])} | dict(new)
        if (r["label"], r.get("at")) == STORE:
            pts = {(date.fromisoformat(h["t0"]) + timedelta(days=d)).isoformat(): v for d, v in zip(h["d"], h["v"])} | dict(new)
            def usual(t):
                t = date.fromisoformat(t)
                same = [min(pts, key=lambda d, k=k: abs((date.fromisoformat(d) - t).days + round(365.25 * k))) for k in range(1, 6)]
                if any(abs((date.fromisoformat(d) - t).days + 365.25 * k) > 5 for k, d in enumerate(same, 1)):
                    raise SystemExit(f"storage: not five years of the week of {t}: {same}")
                return sum(pts[d] for d in same) / 5
            line = [[t, pts[t], round(usual(t))] for t in sorted(pts)[-53:]]
            five = [line[-1][2], round(100 * (line[-1][1] / usual(line[-1][0]) - 1), 1)]
        if r["id"] in WATCH:   # a year of days, for the opening's chart: the history file, then the days it does not hold yet
            pts = {(date.fromisoformat(h["t0"]) + timedelta(days=d)).isoformat(): v for d, v in zip(h["d"], h["v"])} | dict(new)
            first = (date.fromisoformat(r["last"]["t"]) - timedelta(days=365)).isoformat()
            years[r["id"]] = [[t, pts[t]] for t in sorted(pts) if t >= first]
            if r["id"] == "eia-henry-hub-spot":   # its last hundred days, and the price a year before each (the last one held, no more than five days back)
                ago = lambda t: next((pts[x] for k in range(6) if (x := (date.fromisoformat(t) - timedelta(days=365 + k)).isoformat()) in pts), None)
                autumn = [[t, pts[t], ago(t)] for t in sorted(pts) if t >= (date.fromisoformat(max(pts)) - timedelta(days=100)).isoformat()]
    def mean7(p, t, back):
        """The mean of the seven days to a day, or of the same seven weekdays 52 weeks before; none unless all seven are held."""
        d = [(date.fromisoformat(t) - timedelta(days=back + k)).isoformat() for k in range(7)]
        return round(sum(p[x] for x in d) / 7, 4) if all(x in p for x in d) else None
    last = {z: min(max(p) for i, p in hubs.items() if ("-lz-" in i) == z) for z in (False, True)}   # the load zones come later than the hubs
    for x in out:
        if p := hubs.get(x["id"]):
            common = last["-lz-" in x["id"]]
            x["on"] = [common, p[common], mean7(p, common, 0), mean7(p, common, 364)]
            for k, d in (("w", 7), ("y", 365)):   # where the common day is the board's own newest, the two must agree
                if x["t"] == common and x.get(k) and x[k][0] is not None and abs((moved(p, common, d) or 0) - x[k][0]) > 0.06:
                    raise SystemExit(f"{x['id']}: {k} is {x[k]} on the board and {moved(p, common, d)} here")
    used = sorted({x["s"] for x in out})
    for x in out:
        x["s"] = used.index(x["s"])
    titles = {g["id"]: g["title"] for g in b["groups"]}
    if any(re.search(r"nyiso|iso-ne|isone|pjm|miso(?!n)", json.dumps(x), re.I) for x in out):
        raise SystemExit("a held grid's name is still in a row")
    doc = {"_about": f"Written by docs/state/c1001/tools/board_all.py from site/data/board.json of main at {sys.argv[2] if len(sys.argv) > 2 else (ROOT / 'runs/c1001/main/commit').read_text().strip()}.", "built": b["built"], "sources": [b["sources"][i] for i in used],
           "grids": gone, "groups": [[g, titles.get(g, g), sum(x["g"] == g for x in out)] for g in dict.fromkeys(x["g"] for x in out)], "watch": WATCH, "five": five, "store": line, "years": years, "autumn": autumn, "rows": [{k: v for k, v in x.items() if k != "nw"} for x in out]}
    if missing := set(WATCH) - set(years):
        raise SystemExit(f"not on the board: {missing}")
    # what the reader's browser asks for when a price is opened or looked for: every row without its small line, with the points the history file does not hold yet
    q = ROOT / "site/data/design1001/board_open.json"
    q.write_text(json.dumps({"built": b["built"], "sources": doc["sources"], "bases": bases, "rows": {x["id"]: {k: v for k, v in x.items() if k not in ("id", "sp", "tg", "lo", "hi", "av", "on")} for x in out}}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    p = ROOT / "site/data/design1001/board_all.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(len(out), "prices,", p.stat().st_size, "bytes; held:", gone, "; newer than the history file:", sum("nw" in x for x in out), "; hubs and zones all hold", last, "; storage", five)
    for g in doc["groups"]:
        print("  ", *g)


if __name__ == "__main__":
    main()
