"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y71's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBU.json. Nothing else is read.
Round Y71 kept two for the trade (round_y71.md), each mended after its faults were checked:
- Y78 (q1412): from March to September 2026 Brent crude averaged 46.5% more than in the same months of 2025, while natural gas in
  the US averaged 9.8% less, the only one of the World Bank's nine energy prices lower.
- Y79 (q1415): from January to June 2026, 17.0% of the crude oil the EU imported came from the United States, against 3.6% in 2019
  and 0.6% in 2016.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bu.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bu.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBU.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y78: the World Bank's energy prices, March to September (q1412) ----------------------------------------------------------
SRC_P = ("Monthly average prices in nominal dollars, the mean of March to September of each year: crude oil a barrel, coal a tonne, natural gas and LNG "
         "a million Btu. Source: World Bank, Commodity Price Data (the Pink Sheet), via ERW (wb_commodity_prices_monthly).")
NAME = {"natural_gas_europe": "Gas in Europe", "crude_oil_brent": "Brent crude", "crude_oil_wti": "WTI crude", "coal_australian": "Australian coal",
        "crude_oil_dubai": "Dubai crude", "liquefied_natural_gas_japan": "LNG in Japan", "coal_south_african": "South African coal",
        "natural_gas_us": "Natural gas in the US"}


def prices():
    f = F["q1412"]
    m = collections.defaultdict(dict)
    for r in rows("q1412"):
        lab = r["label"].split()
        if len(lab) == 2 and len(lab[1]) == 7:
            m[lab[0]][lab[1]] = float(r["value"])
    mean = {(k, y): sum(m[k][f"{y}-{i:02d}"] for i in range(3, 10)) / 7 for k in NAME for y in ("2025", "2026")}
    for k in NAME:
        for y in ("2025", "2026"):
            check(f"prices: {k} March to September {y} as route 1", mean[(k, y)], f[f"{k}_mar_sep_{y}"], tol=1e-9)
    ch = {k: 100 * (mean[(k, "2026")] / mean[(k, "2025")] - 1) for k in NAME}
    od = sorted(NAME, key=lambda k: -ch[k])
    same("prices: said: Brent $69.03 and $101.16 (+46.5%), WTI +38.5%, Europe gas +56.2%, LNG Japan +12.0%, Australian coal +28.3%, US gas $3.25 and $2.93 (-9.8%), "
         "the one lower of the nine; Brent by month 2026 66.80 71.10 103.70 120.40 107.50 85.40 83.40 90.90 116.80; January 2026 US gas $7.58; Brent less WTI September $19.90",
         (half(mean[("crude_oil_brent", "2025")], 2), half(mean[("crude_oil_brent", "2026")], 2), half(ch["crude_oil_brent"], 1), half(ch["crude_oil_wti"], 1),
          half(ch["natural_gas_europe"], 1), half(ch["liquefied_natural_gas_japan"], 1), half(ch["coal_australian"], 1),
          half(mean[("natural_gas_us", "2025")], 2), half(mean[("natural_gas_us", "2026")], 2), half(ch["natural_gas_us"], 1), f["count_lower_mar_sep"],
          [half(m["crude_oil_brent"][f"2026-{i:02d}"], 2) for i in range(1, 10)], half(m["natural_gas_us"]["2026-01"], 2), half(f["brent_wti_gap_2026_09"], 2)),
         (69.03, 101.16, 46.5, 38.5, 56.2, 12.0, 28.3, 3.25, 2.93, -9.8, 1, [66.8, 71.1, 103.7, 120.4, 107.5, 85.4, 83.4, 90.9, 116.8], 7.58, 19.9))
    put({"id": "prices_marsep_bars", "kind": "bars",
         "title": "How much energy prices changed, March to September 2026 against the same months of 2025",
         "titleLines": 3, "source": SRC_P + " The World Bank's average of three crudes is left out.",
         "rows": [{"label": NAME[k], "value": round(ch[k], 3), "display": f"{ch[k]:+.0f}%", "tone": "cardinal" if k == "natural_gas_us" else "mark",
                   "tick": False, "name": f"{NAME[k]}: {ch[k]:+.1f}%"} for k in od],
         "barYMin": -20, "yMax": 60,
         "yTicks": [{"v": x, "label": (f"+{x}%" if x > 0 else f"{x}%" if x < 0 else "0") + (" on 2025" if x == 60 else "")} for x in (-20, 0, 20, 40, 60)],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "change on 2025:"},
         "notes": [{"i": od.index("natural_gas_us"), "dx": 0, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["the one lower"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1412", "change_pct_mar_sep": {NAME[k]: ch[k] for k in od},
                   "mean_mar_sep": {NAME[k]: {"2025": mean[(k, "2025")], "2026": mean[(k, "2026")]} for k in od}}})
    ms = [f"2025-{i:02d}" for i in range(1, 13)] + [f"2026-{i:02d}" for i in range(1, 10)]
    for k in ("crude_oil_brent", "natural_gas_us"):
        assert all(x in m[k] for x in ms), k
    idx = {k: [100 * m[k][x] / mean[(k, "2025")] for x in ms] for k in ("crude_oil_brent", "natural_gas_us")}
    same("prices: the run's peaks: Brent April 2026 at 174 and US gas January 2026 at 233 (March to September 2025 = 100)",
         (half(max(idx["crude_oil_brent"])), ms[idx["crude_oil_brent"].index(max(idx["crude_oil_brent"]))],
          half(max(idx["natural_gas_us"])), ms[idx["natural_gas_us"].index(max(idx["natural_gas_us"]))]),
         (174.0, "2026-04", 233.0, "2026-01"))
    put({"id": "brent_usgas_run", "kind": "run",
         "title": "Brent crude and natural gas in the US, each month from January 2025 to September 2026",
         "titleLines": 3, "source": "Each price as a share of its own mean of March to September 2025 (= 100); Brent a barrel, US gas a million Btu. " + SRC_P,
         "x": [f"{MON[int(x[5:]) - 1]} {x[:4]}" for x in ms],
         "xTicks": [{"i": i, "label": f"{MON[int(x[5:]) - 1]} {x[:4]}"} for i, x in enumerate(ms) if x[5:] in ("01", "07")],
         "runYMin": 0, "yMax": 250,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "100"}, {"v": 200, "label": "200"}, {"v": 250, "label": "250, March to September 2025 = 100"}],
         "series": [{"name": "Brent crude", "tone": "mark", "values": idx["crude_oil_brent"], "nameI": 17},
                    {"name": "Natural gas in the US", "tone": "cardinal", "values": idx["natural_gas_us"], "nameI": 19}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "US gas,\nMarch to September 2025 = 100"},
         "notes": [{"i": ms.index("2026-04"), "dx": 6, "dy": -10, "tone": "mark", "series": 0, "anchor": "left", "text": ["Brent $120.40, April 2026"]},
                   {"i": ms.index("2026-01"), "dx": -6, "dy": -6, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["US gas $7.58, January 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1412", "base": "each price's mean of March to September 2025",
                   "usd": {k: {x: m[k][x] for x in ms} for k in ("crude_oil_brent", "natural_gas_us")}}})


# ---- Y79: American crude in the EU (q1415) ---------------------------------------------------------------------------------------
SRC_E = ("Crude oil imported from the United States as a share of all crude oil imported, January to June of each year, tonnes; the partner as Eurostat "
         "records it; 2026's months are partly provisional. Source: Eurostat, imports of crude oil by partner (nrg_ti_oilm), via ERW (eurostat_crude_imports_monthly).")
EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EL": "Greece", "FI": "Finland", "FR": "France",
       "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania",
       "SE": "Sweden", "SK": "Slovakia"}


def eucrude():
    f = F["q1415"]
    eu = collections.defaultdict(float); cn = collections.Counter(); c = {}
    for r in rows("q1415"):
        lab = r["label"].split()
        if lab[0] == "EU27" and len(lab) == 3:
            eu[(lab[1], lab[2][:4])] += float(r["value"]); cn[(lab[1], lab[2][:4])] += 1
        elif len(lab) == 3 and lab[0] in EUN and lab[1] in ("US", "TOTAL"):
            c[(lab[0], lab[1], lab[2])] = float(r["value"])
    ys = [str(y) for y in range(2016, 2027)]
    sh = {}
    for y in ys:
        assert cn[("US", y)] == 6 and cn[("TOTAL", y)] == 6, y
        sh[y] = 100 * eu[("US", y)] / eu[("TOTAL", y)]
        check(f"eucrude: the EU's share {y} as route 1", sh[y], f[f"EU27_run_{y}"], tol=1e-9)
    same("eucrude: said: 0.6 0.6 2.3 3.6 7.5 8.0 9.6 12.2 15.3 12.7 17.0 from 2016; 37.5 of 221.3 million t (2026), 8.9 of 250.3 (2019); Germany 7.9 million t (20%), "
         "France 6.3 (28%); 9 countries at a tenth, 3 in 2019; Ireland 1.4 million t",
         ([half(sh[y], 1) for y in ys], half(eu[("US", "2026")] / 1e6, 1), half(eu[("TOTAL", "2026")] / 1e6, 1), half(eu[("US", "2019")] / 1e6, 1),
          half(eu[("TOTAL", "2019")] / 1e6, 1), half(c[("DE", "US", "2026")] / 1e6, 1), half(f["DE_2026"]), half(c[("FR", "US", "2026")] / 1e6, 1), half(f["FR_2026"]),
          f["count_2026"], f["count_2019"], half(c[("IE", "TOTAL", "2026")] / 1e6, 1)),
         ([0.6, 0.6, 2.3, 3.6, 7.5, 8.0, 9.6, 12.2, 15.3, 12.7, 17.0], 37.5, 221.3, 8.9, 250.3, 7.9, 20.0, 6.3, 28.0, 9, 3, 1.4))
    put({"id": "eu_us_crude_run", "kind": "run",
         "title": "Share of the EU's crude oil imports that came from the United States, January to June of each year, 2016 to 2026",
         "titleLines": 3, "source": SRC_E,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if int(y) % 2 == 0],
         "runYMin": 0, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"}, {"v": 20, "label": "20%"}],
         "series": [{"name": "From the United States", "tone": "cardinal", "values": [sh[y] for y in ys], "nameI": 6}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of the EU's crude,\nJanuary to June"},
         "notes": [{"i": 3, "dx": 0, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["3.6% in 2019"]},
                   {"i": 10, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["17.0%"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1415", "eu_share_from_us_jan_jun": sh,
                   "tonnes": {y: {"from_us": eu[("US", y)], "all": eu[("TOTAL", y)]} for y in ("2019", "2026")}}})
    big = sorted((g for g in EUN if (g, "TOTAL", "2026") in c and f.get(f"{g}_2026") is not None), key=lambda g: -c[(g, "TOTAL", "2026")])[:8]
    od = sorted(big, key=lambda g: -f[f"{g}_2026"])
    for g in od:
        check(f"eucrude: {g} share 2026 from the rows as route 1", 100 * c.get((g, "US", "2026"), 0.0) / c[(g, "TOTAL", "2026")], f[f"{g}_2026"], tol=1e-9)
    brs = [{"label": "The EU", "value": sh["2026"], "display": f"{sh['2026']:.0f}%", "tone": "cardinal", "tick": True, "name": f"the EU: {sh['2026']:.1f}%"}] + \
          [{"label": EUN[g][0].upper() + EUN[g][1:], "value": f[f"{g}_2026"], "display": f"{f[f'{g}_2026']:.0f}%", "tone": "mark", "tick": True,
            "name": f"{EUN[g]}: {f[f'{g}_2026']:.1f}% ({f.get(f'{g}_2019', 0.0):.1f}% in 2019)"} for g in od]
    put({"id": "eu_us_crude_bars", "kind": "bars",
         "title": "Share of crude oil imports that came from the United States, January to June 2026, the EU and its eight largest importers",
         "titleLines": 3, "source": SRC_E + " The largest importers by tonnes in 2026; Spain's 2026 months are incomplete and it is left out.",
         "rows": brs, "yMax": 40, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "from the US,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["3.6% in 2019"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1415", "share_2026": {b["label"]: b["value"] for b in brs},
                   "share_2019": {EUN[g]: f.get(f"{g}_2019") for g in od}, "eu_2019": sh["2019"]}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    prices(); eucrude()
    with open(os.path.join(HERE, "specs_check_bu.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF") or c.startswith("note")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    import glob
    others = [open(p_, encoding="utf-8").read() for p_ in glob.glob(os.path.join(HERE, "build_specs*.py")) if os.path.basename(p_) != os.path.basename(__file__)]
    taken = [k for k in S.SPECS if any(f'"id": "{k}"' in o for o in others)]
    if taken:
        print("ids made by another builder:", taken)
        return 1
    os.makedirs(S.OUT, exist_ok=True)
    for k, s in S.SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
