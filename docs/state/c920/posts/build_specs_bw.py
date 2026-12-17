"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y73's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/q1453.csv, and each figure said in words is checked against answersBW.json. Nothing else is read.
Round Y73 kept one for the trade (round_y73.md), after its faults were checked:
- Y82 (q1453): over 2024 America's data processing and hosting firms took in $375 billion, 65% of what its electric power
  companies took in ($579 billion); in 2010, the first year the table holds both, it was 20% ($85 billion against $428 billion).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bw.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bw.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBW.json"), encoding="utf-8"))["answers"]}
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


SRC = ("Revenue of each whole year, in dollars of that year, not adjusted for the season. Data processing and hosting is the Census "
       "Bureau's industry 518; electric power its industry 2211. The table holds electric power from 2010; its newest quarter is October to "
       "December 2024. Source: U.S. Census Bureau, Quarterly Services Survey, 2024 benchmark, via ERW (census_qss_utilities_hosting_quarterly).")


def hosting():
    f = F["q1453"]
    q = {}
    for r in rows("q1453"):
        n, ym = r["label"].split()
        q[(n, ym)] = float(r["value"])
    ys = [str(y) for y in range(2010, 2025)]
    yr = {}
    for n in ("518", "2211"):
        for y in ys:
            qs = [f"{y}-{m}" for m in ("01", "04", "07", "10")]
            assert all((n, k) in q for k in qs), (n, y)
            yr[(n, y)] = sum(q[(n, k)] for k in qs)
            check(f"hosting: {n} {y} from the quarters as route 1", yr[(n, y)], f[f"year_{n}_{y}"], tol=1e-3)
    sh = {y: 100 * yr[("518", y)] / yr[("2211", y)] for y in ys}
    same("hosting: said: 2024 $375bn against $579bn, 65%; 2010 $85bn against $428bn, 20%; Q4 2024 $99.8bn against $136.4bn, 73%; "
         "the share fell only in 2014 from the year before",
         (half(yr[("518", "2024")] / 1e9), half(yr[("2211", "2024")] / 1e9), half(sh["2024"]), half(yr[("518", "2010")] / 1e9),
          half(yr[("2211", "2010")] / 1e9), half(sh["2010"]), half(q[("518", "2024-10")] / 1e9, 1), half(q[("2211", "2024-10")] / 1e9, 1),
          half(100 * q[("518", "2024-10")] / q[("2211", "2024-10")]), [y for i, y in enumerate(ys[1:]) if sh[y] < sh[ys[i]]]),
         (375.0, 579.0, 65.0, 85.0, 428.0, 20.0, 99.8, 136.4, 73.0, ["2014"]))
    put({"id": "hosting_power_revenue_run", "kind": "run",
         "title": "What America's data processing and hosting firms took in, against its electric power companies, each year from 2010 to 2024",
         "titleLines": 3, "source": SRC,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if int(y) % 2 == 0],
         "runYMin": 0, "yMax": 600,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 150, "label": "150"}, {"v": 300, "label": "300"}, {"v": 450, "label": "450"}, {"v": 600, "label": "$600 bn"}],
         "series": [{"name": "Electric power companies", "tone": "ink", "values": [yr[("2211", y)] / 1e9 for y in ys], "nameI": 2},
                    {"name": "Data processing and hosting", "tone": "cardinal", "values": [yr[("518", y)] / 1e9 for y in ys], "nameI": 8}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": " bn", "series": 1, "words": "data processing and hosting,"},
         "notes": [{"i": 14, "dx": -8, "dy": -10, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["$375 bn in 2024"]},
                   {"i": 14, "dx": -8, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["$579 bn"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1453", "revenue_usd_bn": {y: {"518": yr[("518", y)] / 1e9, "2211": yr[("2211", y)] / 1e9} for y in ys}}})
    pick = [y for y in ys if int(y) % 2 == 0]
    brs = [{"label": y, "value": sh[y], "display": f"{sh[y]:.0f}%", "tone": "cardinal" if y == "2024" else "mark", "tick": True,
            "name": f"{y}: data processing and hosting ${yr[('518', y)] / 1e9:.0f} bn against electric power ${yr[('2211', y)] / 1e9:.0f} bn"} for y in pick]
    same("hosting: said: the bars' years and their rounded shares", [(b["label"], b["display"]) for b in brs],
         [("2010", "20%"), ("2012", "25%"), ("2014", "26%"), ("2016", "30%"), ("2018", "39%"), ("2020", "48%"), ("2022", "55%"), ("2024", "65%")])
    put({"id": "hosting_power_share_bars", "kind": "bars",
         "title": "Data processing and hosting revenue as a share of electric power companies' revenue, America, every other year from 2010 to 2024",
         "titleLines": 3, "source": "Data processing and hosting revenue over electric power revenue, the same year's dollars. " + SRC,
         "rows": brs, "yMax": 100,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50"}, {"v": 75, "label": "75"}, {"v": 100, "label": "100%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of electric power's revenue,"},
         "notes": [{"i": 7, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["$375 bn against $579 bn"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1453", "share_pct": {y: sh[y] for y in ys}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    hosting()
    with open(os.path.join(HERE, "specs_check_bw.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
