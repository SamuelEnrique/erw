"""Energy Research Warehouse (ERW), chain 985 (session 33008): the fourteen prices of the two price board directions.

    python docs/state/c985/tools/design_board_data.py

Copies, from the board's own file (site/data/board.json), the latest value, the moves, the year's low and high and the
last 90 days of fourteen rows whose status is "ok", and writes site/data/design985/board.json. Nothing is computed.
"""
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "site", "data"))
WANT = [
    ("ercot-hb-hubavg-da", "Power, Texas", "ERCOT hub average, day-ahead"), ("caiso-th-sp15-gen-apnd-da", "Power, Southern California", "CAISO SP15, day-ahead"),
    ("spp-sppnorth-hub-da", "Power, northern Plains", "SPP North hub, day-ahead"), ("eia-henry-hub-spot", "Natural gas", "Henry Hub, spot"),
    ("eia-nw2-epg0-swo-r48-bcf", "Gas in storage", "Lower 48, weekly"), ("eia-wti-cushing-spot", "Oil, US", "WTI at Cushing, spot"), ("eia-brent-spot", "Oil, world", "Brent, spot"),
    ("eia-eer-epmru-pf4-rgc-dpg-spot", "Gasoline", "Gulf Coast, spot"), ("eia-eer-epd2dxl0-pf4-rgc-dpg-spot", "Diesel", "Gulf Coast, spot"), ("eia-eer-epjk-pf4-rgc-dpg-spot", "Jet fuel", "Gulf Coast, spot"),
    ("eia-eer-epllpa-pf4-y44mb-dpg-spot", "Propane", "Mont Belvieu, spot"), ("erw-crack-321-gulf-coast", "Refining margin", "3-2-1 crack spread, Gulf Coast"),
    ("carb-lcfs-avg", "California fuel credits", "low-carbon fuel standard, weekly"), ("fred-dgs10", "The cost of money", "US Treasury, 10-year"),
]


def main():
    with open(os.path.join(DATA, "board.json"), encoding="utf-8") as f:
        board = json.load(f)
    rows = {r["id"]: r for r in (board["rows"].values() if isinstance(board["rows"], dict) else board["rows"])}
    out = []
    for i, name, where in WANT:
        r = rows[i]
        assert r["status"] == "ok", i
        s = r["spark"]
        t0 = dt.date.fromisoformat(s["t0"])
        days = [(t0 + dt.timedelta(days=k)).isoformat() for k in s["d"]]
        out.append({"id": i, "name": name, "where": where, "unit": r["unit"], "freq": r["freq"], "last": r["last"], "moves": r["moves"], "range": r["range"], "days": days, "v": s["v"], "source": board["sources"][r["source"]] if isinstance(r["source"], int) else r["source"]})
        print(i, r["last"], "range", r["range"], "week", r["moves"].get("w"), "n", len(days), days[0], days[-1])
    with open(os.path.join(DATA, "design985", "board.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_about": "Written by docs/state/c985/tools/design_board_data.py for the design directions of chain 985.", "built": board["built"], "rows": out}, f, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
