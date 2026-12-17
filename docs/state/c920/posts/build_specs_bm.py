"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y63's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBM.json. Nothing else is read.
Round Y63 kept one, in the form the readers' faults left it (round_y63.md):
- Y62 (q1246), kept for the trade: from January to August 2026 America spent 44 cents building data centres for every
  dollar it spent building power plants and power lines ($45.2 billion against $102.9 billion); in the same months of 2019
  it was 11 cents, and in 2014, 2 cents. A ratio of two spends of the same months is not moved by inflation, which the
  readers named against the post's 78%; eight months, not one, answer "one month is noise".
No map: the Census Bureau's construction spending is national. Two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bm.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bm.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBM.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y62: data centres against power construction (q1246) -------------------------------------------------------------------
SRC_C30 = ("Value put in place, January to August of each year, not seasonally adjusted, dollars as spent; power is private electric and public power "
           "(state, local and federal). The newest month held is August 2026 (preliminary), read 24 October 2026. "
           "Source: U.S. Census Bureau, Construction Spending (C30), via ERW (census_c30_construction_monthly).")


def dcpower():
    f = F["q1246"]
    v = {}
    for r in rows("q1246"):
        if r["variable"] == "value_put_in_place_jan_aug":
            k, y = r["label"].split()
            v.setdefault(k, {})[y] = float(r["value"])
            check(f"dcpower: {k} {y} as route 1", float(r["value"]), f[f"janaug_{k}_{y}"], tol=1e-6)
    years = sorted(v["private:data_center"])
    pw = {y: v["private:electric"][y] + v["public:power"][y] for y in years}
    dc = v["private:data_center"]
    ct = {y: 100 * dc[y] / pw[y] for y in years}
    for y in years:
        check(f"dcpower: power {y} as route 1", pw[y], f[f"janaug_power_{y}"], tol=1e-6)
        check(f"dcpower: cents {y} as route 1", ct[y], 100 * f[f"janaug_dc_per_power_dollar_{y}"], tol=1e-9)
    same("dcpower: said: 44 cents 2026, $45.2 bn against $102.9 bn; 11 cents 2019, $5.6 bn against $53.3 bn; 2 cents 2014; cents rose every year from 2021; "
         "August 2026 $7.54 bn against $13.66 bn; 2014 to 2026",
         (half(ct["2026"]), half(dc["2026"] / 1e9, 1), half(pw["2026"] / 1e9, 1), half(ct["2019"]), half(dc["2019"] / 1e9, 1), half(pw["2019"] / 1e9, 1), half(ct["2014"]),
          all(ct[str(y)] > ct[str(y - 1)] for y in range(2021, 2027)), half(f["private:data_center_2026"] / 1e9, 2), half(f["electric_total_2026"] / 1e9, 2), years[0], years[-1]),
         (44.0, 45.2, 102.9, 11.0, 5.6, 53.3, 2.0, True, 7.54, 13.66, "2014", "2026"))
    brs = [{"label": y, "value": round(ct[y], 4), "display": f"{half(ct[y]):.0f}", "tone": "cardinal" if y in ("2019", "2026") else "mark",
            "tick": int(y) % 2 == 0 or y == "2019", "name": f"January to August {y}: {ct[y]:.1f} cents on data centres for every dollar on power"} for y in years]
    put({"id": "dcpower_cents_bars", "kind": "bars",
         "title": "Cents America spent building data centres for every dollar it spent building power plants and power lines, January to August of each year",
         "titleLines": 3, "source": SRC_C30,
         "rows": brs, "holdRow": len(years) - 1, "yMax": 50,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}, {"v": 50, "label": "50 cents"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "cents on data centres for every power dollar,"},
         "notes": [{"i": years.index("2019"), "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["11"]},
                   {"i": len(years) - 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["44"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1246", "cents": ct}})
    put({"id": "dcpower_spend_run", "kind": "run",
         "title": "What America spent building power plants and power lines, and building data centres, January to August of each year",
         "titleLines": 3, "source": SRC_C30,
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years) if int(y) % 2 == 0],
         "yMax": 120, "yTicks": [{"v": 0, "label": "0"}, {"v": 30, "label": "30"}, {"v": 60, "label": "60"}, {"v": 90, "label": "90"}, {"v": 120, "label": "$120 billion"}],
         "series": [{"name": "power plants and power lines", "tone": "mark", "values": [round(pw[y] / 1e9, 4) for y in years], "nameI": 5},
                    {"name": "data centres", "tone": "cardinal", "values": [round(dc[y] / 1e9, 4) for y in years], "nameI": 9}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 1, "suffix": "", "series": 1, "words": "billion on data centres, January to August,"},
         "notes": [{"i": len(years) - 1, "dx": -8, "dy": -12, "tone": "mark", "series": 0, "anchor": "right", "text": ["$102.9 billion"]},
                   {"i": len(years) - 1, "dx": -8, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["$45.2 billion"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1246", "power_bn": {y: pw[y] / 1e9 for y in years}, "data_centres_bn": {y: dc[y] / 1e9 for y in years}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    dcpower()
    with open(os.path.join(HERE, "specs_check_bm.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
