"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y64's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBN.json. Nothing else is read.
Round Y64 kept one, in the form the readers' faults left it (round_y64.md):
- Y63 (q1262), kept for the trade: in 2025 Puerto Rico added 45,572 home solar installations that send power back to the
  grid, second only to California (150,398) and, for the first time in the four years EIA has counted installations,
  more than Florida (29,637). In capacity too it was second: 413 MW added, against Florida's 318. The readers asked for
  capacity beside counts, and whether a change of reporter moved the count: one utility reports Puerto Rico every year.
No map: the finding is one place against two. Two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bn.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bn.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBN.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
NAME = {"CA": "California", "PR": "Puerto Rico", "FL": "Florida", "NY": "New York", "MA": "Massachusetts"}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y63: Puerto Rico's home solar (q1262) ------------------------------------------------------------------------------------
SRC_NM = ("Homes' solar installations on net metering, summed over the utilities reporting each place; EIA counts installations from 2021 "
          "(customers before), and an installation is close to a home, not exactly one. 2025 is the newest year, read 23 October 2026. "
          "Source: U.S. Energy Information Administration, Form EIA-861 net metering, via ERW (eia861_net_metering).")


def prsolar():
    f = F["q1262"]
    n, mw = {}, {}
    for r in rows("q1262"):
        x, y = r["label"].split()
        if r["variable"] == "photovoltaic_installations_residential":
            n.setdefault(x, {})[y] = float(r["value"])
        if r["variable"] == "photovoltaic_capacity_mw_residential":
            mw.setdefault(x, {})[y] = float(r["value"])
    for x in ("CA", "PR", "FL"):
        for y in ("2021", "2022", "2023", "2024", "2025"):
            check(f"prsolar: {x} {y} as route 1", n[x][y], f[f"installations_{x}_{y}"], tol=1e-9)
    top5 = sorted((x for x in n if "2024" in n[x] and "2025" in n[x]), key=lambda x: -(n[x]["2025"] - n[x]["2024"]))
    add = {x: n[x]["2025"] - n[x]["2024"] for x in top5}
    check("prsolar: five places in the file", len(top5), 5, tol=0)
    for i, x in enumerate(top5[:3]):
        check(f"prsolar: rank {i + 1} as route 1", add[x], f[f"rank{i + 1}_added"], tol=1e-9)
    yrs = ["2022", "2023", "2024", "2025"]
    ad = {x: {y: n[x][y] - n[x][str(int(y) - 1)] for y in yrs} for x in ("PR", "FL")}
    for x in ("PR", "FL"):
        for y in yrs:
            check(f"prsolar: {x} added {y} as route 1", ad[x][y], f[f"added_{x}_{y}"], tol=1e-9)
    mwa = {x: mw[x]["2025"] - mw[x]["2024"] for x in mw}
    same("prsolar: said: PR 45,572 second to CA 150,398, above FL 29,637; first year above Florida of 2022 to 2025; 187,527 in 2025 against 39,082 in 2021 (4.8 times); "
         "413 MW added, second, against Florida's 318 and California's 1,079; one reporter",
         (top5[:3], add["PR"], add["CA"], add["FL"], [y for y in yrs if ad["PR"][y] > ad["FL"][y]], n["PR"]["2025"], n["PR"]["2021"], half(n["PR"]["2025"] / n["PR"]["2021"], 1),
          half(mwa["PR"]), f["pr_mw_rank"], half(mwa["FL"]), half(mwa["CA"]), f["mw_rank1"], f["mw_rank2"]),
         (["CA", "PR", "FL"], 45572.0, 150398.0, 29637.0, ["2025"], 187527.0, 39082.0, 4.8, 413.0, 2, 318.0, 1079.0, "CA", "PR"))
    brs = [{"label": NAME[x], "value": add[x], "display": f"{add[x]:,.0f}", "tone": "cardinal" if x == "PR" else "mark", "tick": True,
            "name": f"{NAME[x]}: {add[x]:,.0f} home solar installations added in 2025"} for x in top5]
    put({"id": "prsolar_added_bars", "kind": "bars",
         "title": "Home solar installations sending power back to the grid, added in 2025: the five places that added the most",
         "titleLines": 3, "source": SRC_NM,
         "rows": brs, "holdRow": 1, "yMax": 160000,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 40000, "label": "40,000"}, {"v": 80000, "label": "80,000"}, {"v": 120000, "label": "120,000"},
                    {"v": 160000, "label": "160,000 installations"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "home solar installations added in 2025,"},
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["45,572"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1262", "added_2025": add}})
    put({"id": "prsolar_vs_florida_run", "kind": "run",
         "title": "Home solar installations sending power back to the grid, added each year: Puerto Rico and Florida, 2022 to 2025",
         "titleLines": 3, "source": SRC_NM,
         "x": yrs, "xTicks": [{"i": i, "label": y} for i, y in enumerate(yrs)],
         "yMax": 80000, "yTicks": [{"v": 0, "label": "0"}, {"v": 20000, "label": "20,000"}, {"v": 40000, "label": "40,000"}, {"v": 60000, "label": "60,000"},
                                   {"v": 80000, "label": "80,000 installations"}],
         "series": [{"name": "Florida", "tone": "mark", "values": [ad["FL"][y] for y in yrs], "nameI": 0},
                    {"name": "Puerto Rico", "tone": "cardinal", "values": [ad["PR"][y] for y in yrs], "nameI": 1}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "installations Puerto Rico added,"},
         "notes": [{"i": 3, "dx": -8, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["45,572"]},
                   {"i": 3, "dx": -8, "dy": 14, "tone": "mark", "series": 0, "anchor": "right", "text": ["29,637"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1262", "added": ad, "mw_added_2025": mwa}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    prsolar()
    with open(os.path.join(HERE, "specs_check_bn.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
