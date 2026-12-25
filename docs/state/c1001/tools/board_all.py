"""Chain 1001 (session 43700): every price the board page's preview shows, from main's own site/data/board.json.

    python docs/state/c1001/tools/board_all.py        (after from_main.sh; reads runs/c1001/main/board.json and site/public/board/s)

Writes site/data/design1001/board_all.json:
    built, sources, grids (the grids whose prices are held for a license, with the rows left out of each), groups [id, title]
    rows  one a price: id, g group, l name, a place, u unit, f frequency, s source, t and v newest, w m y moves [percent, change, from], lo hi a year's range, av its mean,
          b its basis (an index into bases), fx its formula, tg its tags, sp the last points [first day, days on, values] (not for the states' groups), nw points newer than the
          history file the reader opens (site/public/board/s/<id>.json, which the branch holds as of an earlier day)
A row that is not "ok" is left out, and so is every row of a grid whose prices are held, a spread against one included. Nothing is filled, scaled or estimated.
"""
import json
import pathlib
import re
from datetime import date, timedelta

ROOT = pathlib.Path(__file__).resolve().parents[4]
HELD = {"NYISO": "nyiso", "ISO-NE": "isone", "PJM": "pjm", "MISO": "miso"}
# the prices the page's opening ranks by their week: one a commodity and place, daily or weekly, none a power price (power has its own table)
WATCH = """eia-wti-cushing-spot eia-brent-spot eia-henry-hub-spot eia-eer-epmru-pf4-y35ny-dpg-spot eia-eer-epd2dxl0-pf4-y35ny-dpg-spot eia-eer-epjk-pf4-rgc-dpg-spot eia-eer-epd2f-pf4-y35ny-dpg-spot eia-eer-epllpa-pf4-y44mb-dpg-spot""".split()
STATES = {"gasprices", "retailpower", "plantfuel", "heating"}


def held(r):
    g = (r.get("tags") or {}).get("grid")
    return next((n for n, p in HELD.items() if g == n or re.search(rf"(^|-){p}(-|$)", r["id"]) or n in r["label"] or n in (r.get("at") or "")), None)


def main():
    b = json.loads((ROOT / "runs/c1001/main/board.json").read_text(encoding="utf-8"))
    out, gone, bases, years = [], {}, [], {}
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
        if r["id"] in WATCH:   # a year of days, for the opening's chart: the history file, then the days it does not hold yet
            pts = {(date.fromisoformat(h["t0"]) + timedelta(days=d)).isoformat(): v for d, v in zip(h["d"], h["v"])} | dict(new)
            first = (date.fromisoformat(r["last"]["t"]) - timedelta(days=365)).isoformat()
            years[r["id"]] = [[t, pts[t]] for t in sorted(pts) if t >= first]
    used = sorted({x["s"] for x in out})
    for x in out:
        x["s"] = used.index(x["s"])
    titles = {g["id"]: g["title"] for g in b["groups"]}
    if any(re.search(r"nyiso|iso-ne|isone|pjm|miso(?!n)", json.dumps(x), re.I) for x in out):
        raise SystemExit("a held grid's name is still in a row")
    doc = {"_about": f"Written by docs/state/c1001/tools/board_all.py from site/data/board.json of main at {(ROOT / 'runs/c1001/main/commit').read_text().strip()}.", "built": b["built"], "sources": [b["sources"][i] for i in used],
           "grids": gone, "groups": [[g, titles.get(g, g), sum(x["g"] == g for x in out)] for g in dict.fromkeys(x["g"] for x in out)], "watch": WATCH, "years": years, "rows": [{k: v for k, v in x.items() if k != "nw"} for x in out]}
    if missing := set(WATCH) - set(years):
        raise SystemExit(f"not on the board: {missing}")
    # what the reader's browser asks for when a price is opened or looked for: every row without its small line, with the points the history file does not hold yet
    q = ROOT / "site/data/design1001/board_open.json"
    q.write_text(json.dumps({"built": b["built"], "sources": doc["sources"], "bases": bases, "rows": {x["id"]: {k: v for k, v in x.items() if k not in ("id", "sp", "tg", "lo", "hi", "av")} for x in out}}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    p = ROOT / "site/data/design1001/board_all.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(len(out), "prices,", p.stat().st_size, "bytes; held:", gone, "; newer than the history file:", sum("nw" in x for x in out))
    for g in doc["groups"]:
        print("  ", *g)


if __name__ == "__main__":
    main()
