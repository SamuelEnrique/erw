"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y72's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBV.json. Nothing else is read.
Round Y72 kept two for the trade (round_y72.md), each after its faults were checked:
- Y80 (q1425): in 2024 Germany's solar panels could make 91.2 GW at full output, more than all its fuel-burning power plants
  together (90.2 GW); 8 of the 27 EU countries had more solar than fuel-burning capacity, against 1 from 2017 to 2022.
- Y81 (q1426): electricity's share of the energy the EU's end users consumed stayed between 22.7% and 23.2% in every year from
  2011 to 2023, after rising from 17.9% in 1990.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bv.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bv.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBV.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
       "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
       "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}


def cap_(n):
    return n[0].upper() + n[1:]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y80: solar against fuel-burning capacity in the EU (q1425) ------------------------------------------------------------------
SRC_C = ("Net maximum capacity at the end of each year, all operators: solar photovoltaic against combustible fuels (plants burning coal, gas, oil, biomass or "
         "waste); nuclear, hydro and wind are on neither side. Capacity is the most a plant can make at once, not what it makes. Source: Eurostat, electricity "
         "production capacities by main fuel groups (nrg_inf_epc), via ERW (eurostat_electricity_capacity_annual).")


def solar():
    f = F["q1425"]
    c = {}
    for r in rows("q1425"):
        g, y = r["label"].split()
        c[(g, y, r["entity"].split(":")[2])] = float(r["value"])
    ys = [str(y) for y in range(2010, 2025)]
    for y in ys:
        # each country's solar rows are in q1425.csv for 2019, 2023 and 2024 only (chain 900, 17 December 2026); route 1's list_<year> names those counted
        gone = [g for g in EU if not ((g, y, "RA420") in c and (g, y, "CF") in c)]
        if y in ("2019", "2023", "2024"):
            same(f"solar: {y}: every country's rows are in the answer file", gone, [])
        hit = [g for g in EU if g not in gone and c[(g, y, "RA420")] > c[(g, y, "CF")]]
        same(f"solar: countries with solar above fuel {y}, the file's rows against route 1's list", hit, [g for g in f[f"list_{y}"].split() if g not in gone])
        check(f"solar: countries with solar above fuel {y} as route 1", len(f[f"list_{y}"].split()), f[f"count_{y}"])
    for y in ("2019", "2024"):
        check(f"solar: EU solar {y} as route 1", c[("EU27_2020", y, "RA420")], f[f"eu27_solar_mw_{y}"], tol=1e-9)
        check(f"solar: EU fuel {y} as route 1", c[("EU27_2020", y, "CF")], f[f"eu27_cf_mw_{y}"], tol=1e-9)
    above = lambda y: [g for g in EU if (g, y, "RA420") in c and (g, y, "CF") in c and c[(g, y, "RA420")] > c[(g, y, "CF")]]
    same("solar: said: Germany 91.2 GW against 90.2 (2024), 75.5 against 100.4 (2023); 8 of 27 in 2024; 1 (Luxembourg) each year 2017 to 2022, none 2010 to 2016; "
         "EU 306 against 367 GW (2024), 30 against 415 (2010)",
         (half(c[("DE", "2024", "RA420")] / 1000, 1), half(c[("DE", "2024", "CF")] / 1000, 1), half(c[("DE", "2023", "RA420")] / 1000, 1),
          half(c[("DE", "2023", "CF")] / 1000, 1), f["count_2024"], f["held_2024"], [f[f"list_{y}"].split() for y in range(2017, 2023)], [f[f"count_{y}"] for y in range(2010, 2017)],
          half(c[("EU27_2020", "2024", "RA420")] / 1000), half(c[("EU27_2020", "2024", "CF")] / 1000), half(c[("EU27_2020", "2010", "RA420")] / 1000),
          half(c[("EU27_2020", "2010", "CF")] / 1000)),
         (91.2, 90.2, 75.5, 100.4, 8, 27, [["LU"]] * 6, [0] * 7, 306.0, 367.0, 30.0, 415.0))
    sol = [c[("EU27_2020", y, "RA420")] / 1000 for y in ys]; cf = [c[("EU27_2020", y, "CF")] / 1000 for y in ys]
    put({"id": "eu_solar_fuel_run", "kind": "run",
         "title": "Solar panels against power plants that burn fuel, the EU's capacity at the end of each year, 2010 to 2024",
         "titleLines": 3, "source": SRC_C,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if int(y) % 2 == 0],
         "runYMin": 0, "yMax": 450,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "100"}, {"v": 200, "label": "200"}, {"v": 300, "label": "300"}, {"v": 450, "label": "450 GW"}],
         "series": [{"name": "Plants that burn fuel", "tone": "ink", "values": cf, "nameI": 3},
                    {"name": "Solar panels", "tone": "cardinal", "values": sol, "nameI": 11}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": " GW", "series": 1, "words": "solar in the EU,"},
         "notes": [{"i": 14, "dx": -8, "dy": -10, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["306 GW in 2024"]},
                   {"i": 14, "dx": -8, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["367 GW"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1425", "eu_gw": {y: {"solar": s_, "fuel": f_} for y, s_, f_ in zip(ys, sol, cf)},
                   "countries_solar_above_fuel": {y: f[f"count_{y}"] for y in ys}}})
    top = sorted((g for g in EU if (g, "2024", "RA420") in c and (g, "2024", "CF") in c), key=lambda g: -c[(g, "2024", "RA420")])[:10]
    rat = {g: 100 * c[(g, "2024", "RA420")] / c[(g, "2024", "CF")] for g in top}
    eu = 100 * c[("EU27_2020", "2024", "RA420")] / c[("EU27_2020", "2024", "CF")]
    od = sorted(top, key=lambda g: -rat[g])
    same("solar: said: the ten largest solar fleets of 2024 and their solar against fuel, Germany 101%, the EU 83%",
         ([g for g in od], half(rat["DE"]), half(eu)),
         (od, 101.0, 83.0))
    brs = [{"label": cap_(EUN[g]), "value": rat[g], "display": f"{rat[g]:.0f}%", "tone": "cardinal" if rat[g] > 100 else "mark", "tick": True,
            "name": f"{EUN[g]}: solar {c[(g, '2024', 'RA420')] / 1000:.1f} GW against {c[(g, '2024', 'CF')] / 1000:.1f} GW that burns fuel"} for g in od] + \
          [{"label": "The EU", "value": eu, "display": f"{eu:.0f}%", "tone": "ink", "tick": True,
            "name": f"the EU: solar {c[('EU27_2020', '2024', 'RA420')] / 1000:.0f} GW against {c[('EU27_2020', '2024', 'CF')] / 1000:.0f} GW"}]
    put({"id": "eu_solar_fuel_bars", "kind": "bars",
         "title": "Solar capacity as a share of fuel-burning capacity in 2024, the EU's ten largest solar fleets",
         "titleLines": 3, "source": "Solar capacity over the capacity of plants that burn fuel; above 100% there is more solar. " + SRC_C,
         "rows": brs, "yMax": 200,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100"}, {"v": 150, "label": "150"}, {"v": 200, "label": "200%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "solar against fuel,"},
         "notes": [{"i": od.index("DE"), "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["91.2 GW against 90.2"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1425", "solar_over_fuel_pct_2024": {EUN[g]: rat[g] for g in od}, "eu": eu,
                   "gw_2024": {EUN[g]: {"solar": c[(g, "2024", "RA420")] / 1000, "fuel": c[(g, "2024", "CF")] / 1000} for g in od}}})


# ---- Y81: the EU's electrification rate (q1426) ------------------------------------------------------------------------------------
SRC_R = ("Electricity's share of final energy consumption: the energy homes, businesses, industry and transport use, not the fuel burned to make "
         "electricity. 2023 is the newest year. Source: Eurostat, rate of electrification by end-user (nrg_ind_re), via ERW (eurostat_electrification_rate_annual).")


def electrification():
    f = F["q1426"]
    e = {}
    for r in rows("q1426"):
        g, y = r["label"].split()
        e[(g, y)] = float(r["value"])
    ys = [str(y) for y in range(1990, 2024)]
    for y in ("1993", "2013", "2023"):
        check(f"rate: EU {y} as route 1", e[("EU27_2020", y)], f[f"eu27_rate_{y}"], tol=1e-9)
    run = [e[("EU27_2020", y)] for y in ys]
    from2011 = run[ys.index("2011"):]
    same("rate: said: 17.9% in 1990; between 22.7% and 23.2% every year 2011 to 2023 (23.2 in 2014); 22.9% in 2023; Malta 39.2 highest, Latvia 14.3 lowest; 8 of 27 at a quarter",
         (half(run[0], 1), half(min(from2011), 1), half(max(from2011), 1), ys[run.index(max(from2011))], half(run[-1], 1), f["highest_2023"], half(f["highest_rate_2023"], 1),
          f["lowest_2023"], half(f["lowest_rate_2023"], 1), f["count_2023"]),
         (17.9, 22.7, 23.2, "2014", 22.9, "MT", 39.2, "LV", 14.3, 8))
    put({"id": "eu_electrification_run", "kind": "run",
         "title": "Electricity's share of the energy the EU's homes, businesses, industry and transport used, each year from 1990 to 2023",
         "titleLines": 3, "source": SRC_R,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if int(y) % 5 == 0],
         "runYMin": 0, "yMax": 25,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"}, {"v": 20, "label": "20"}, {"v": 25, "label": "25%"}],
         "series": [{"name": "Electricity's share", "tone": "cardinal", "values": run, "nameI": 8}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of the energy used,"},
         "notes": [{"i": 0, "dx": 4, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["17.9% in 1990"]},
                   {"i": ys.index("2011"), "dx": 0, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["22.7% in 2011"]},
                   {"i": 33, "dx": -6, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["22.9% in 2023"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1426", "eu_rate": dict(zip(ys, run))}})
    held = [g for g in EU if (g, "2023") in e and (g, "2013") in e]
    od = sorted(held, key=lambda g: -e[(g, "2023")])
    pick = od[:4] + od[-4:]
    same("rate: said: the four highest and four lowest of 2023", ([EUN[g] for g in pick], len(held)),
         (["Malta", "Sweden", "Finland", "Bulgaria", "Poland", "Lithuania", "Romania", "Latvia"], 27))
    brs = [{"label": cap_(EUN[g]), "value": e[(g, "2023")], "display": f"{e[(g, '2023')]:.0f}%", "tone": "mark", "tick": True,
            "name": f"{EUN[g]}: {e[(g, '2023')]:.1f}% in 2023, {e[(g, '2013')]:.1f}% in 2013"} for g in pick[:4]] + \
          [{"label": "The EU", "value": e[("EU27_2020", "2023")], "display": f"{e[('EU27_2020', '2023')]:.0f}%", "tone": "cardinal", "tick": True,
            "name": f"the EU: {e[('EU27_2020', '2023')]:.1f}% in 2023, {e[('EU27_2020', '2013')]:.1f}% in 2013"}] + \
          [{"label": cap_(EUN[g]), "value": e[(g, "2023")], "display": f"{e[(g, '2023')]:.0f}%", "tone": "mark", "tick": True,
            "name": f"{EUN[g]}: {e[(g, '2023')]:.1f}% in 2023, {e[(g, '2013')]:.1f}% in 2013"} for g in pick[4:]]
    put({"id": "eu_electrification_bars", "kind": "bars",
         "title": "Electricity's share of the energy end users consumed in 2023, the EU and its four highest and four lowest countries",
         "titleLines": 3, "source": SRC_R,
         "rows": brs, "yMax": 40,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "electricity's share,"},
         "notes": [{"i": 4, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["22.7% in 2013"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1426", "rate_2023": {b["label"]: b["value"] for b in brs},
                   "rate_2013": {EUN[g]: e[(g, "2013")] for g in pick}, "eu_2013": e[("EU27_2020", "2013")]}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    solar(); electrification()
    with open(os.path.join(HERE, "specs_check_bv.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
