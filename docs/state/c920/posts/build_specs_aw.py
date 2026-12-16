"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y47's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAW.json. Nothing else is read.
Round Y47 kept one, for the trade, in the form the readers' faults left it (round_y47.md):
- Y41 (q939): in EIA's 2026 outlook, its baseline case, the average price of electricity in the Texas Reliability Entity region
  rises from 9.2 cents a kWh in 2026 to 10.5 cents in 2030 after inflation, 14%, the largest rise of its 25 regions (9.7 cents in
  2025), while the US average falls 2.5%, from 13.5 to 13.1 cents. A projection, in 2025 dollars.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_aw.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_aw.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAW.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y41: the Texas region's price and the US's in EIA's 2026 outlook (q939) -------------------------------------------------------------
def trepr():
    f = F["q939"]
    yr = {}; cat = {}
    for r in rows("q939"):
        if r["role"] == "year (USD/kWh, 2025 dollars)":
            yr[(r["label"], r["ts_utc"][:4])] = float(r["value"])
        elif r["role"] == "service category (USD/kWh)":
            cat[(r["label"], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    Y = [str(y) for y in range(2025, 2051)]
    same("trepr: 26 years for the Texas region and the US", sorted(yr) == sorted((t, y) for t in ("tre", "us") for y in Y), True)
    for t in ("tre", "us"):
        for y in Y:
            check(f"trepr: {t} {y} as route 1", yr[(t, y)], f[f"{t}_all_{y}"], tol=1e-12)
    check("trepr: Texas 2026 as the ranking's figure", yr[("tre", "2026")], f["top_2026"], tol=1e-12)
    check("trepr: Texas 2030 as the ranking's figure", yr[("tre", "2030")], f["top_2030"], tol=1e-12)
    check("trepr: US 2026 as the ranking's figure", yr[("us", "2026")], f["us_2026"], tol=1e-12)
    for t in ("tre", "us"):
        for c in ("generation", "transmission", "distribution"):
            for y in ("2026", "2030"):
                check(f"trepr: {t} {c} {y} as route 1", cat[(t, f"price, {c}", y)], f[f"{t}_{c}_{y}"], tol=1e-12)
    pc = lambda a, b: 100 * (a / b - 1)
    same("trepr: said: Texas region 9.2 to 10.5 cents, 14%, the largest of 25 regions; 9.7 cents in 2025",
         (round(100 * yr[("tre", "2026")], 1), round(100 * yr[("tre", "2030")], 1), round(pc(yr[("tre", "2030")], yr[("tre", "2026")])), f["top_region"], f["regions"], round(100 * yr[("tre", "2025")], 1)),
         (9.2, 10.5, 14, "Texas Reliability Entity", 25, 9.7))
    same("trepr: said: US 13.5 to 13.1 cents, 2.5% less", (round(100 * yr[("us", "2026")], 1), round(100 * yr[("us", "2030")], 1), round(-pc(yr[("us", "2030")], yr[("us", "2026")]), 1)), (13.5, 13.1, 2.5))
    same("trepr: said: generation 5.4 to 6.5 cents, most of the rise", (round(100 * cat[("tre", "price, generation", "2026")], 1), round(100 * cat[("tre", "price, generation", "2030")], 1),
         cat[("tre", "price, generation", "2030")] - cat[("tre", "price, generation", "2026")] > 0.5 * (yr[("tre", "2030")] - yr[("tre", "2026")])), (5.4, 6.5, True))
    src = ("Source: EIA, Annual Energy Outlook 2026, Table 54, the Counterfactual Baseline case, via ERW (eia_aeo_emm_regions): average price of "
           "electricity to all customers, by Electricity Market Module region, in 2025 dollars. Texas: the Texas Reliability Entity region, not the state. A projection.")
    c = lambda t, y: round(100 * yr[(t, y)], 3)
    put({"id": "trepr_bars", "kind": "bars",
         "title": "Price of electricity in EIA's 2026 outlook, 2026 and 2030: the Texas region and the US",
         "titleLines": 2, "source": src,
         "rows": [{"label": "Texas 2026", "value": c("tre", "2026"), "display": f"{100 * yr[('tre', '2026')]:.1f}", "tone": "ink", "tick": True, "name": "Texas region, 2026"},
                  {"label": "Texas 2030", "value": c("tre", "2030"), "display": f"{100 * yr[('tre', '2030')]:.1f}", "tone": "cardinal", "tick": True, "name": "Texas region, 2030"},
                  {"label": "US 2026", "value": c("us", "2026"), "display": f"{100 * yr[('us', '2026')]:.1f}", "tone": "ink", "tick": True, "name": "US, 2026"},
                  {"label": "US 2030", "value": c("us", "2030"), "display": f"{100 * yr[('us', '2030')]:.1f}", "tone": "cardinal", "tick": True, "name": "US, 2030"}],
         "yMax": 15, "yTicks": [{"v": x, "label": f"{x} cents a kWh" if x == 15 else str(x)} for x in (0, 5, 10, 15)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kWh:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["14% more"]},
                   {"i": 3, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.5% less"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q939", "usd_kwh": {f"{t} {y}": yr[(t, y)] for t in ("tre", "us") for y in ("2025", "2026", "2030")}}})
    put({"id": "trepr_run", "kind": "run",
         "title": "Price of electricity each year in EIA's 2026 outlook, 2025 to 2050: the Texas region and the US",
         "titleLines": 2, "source": src,
         "x": Y, "xTicks": [{"i": i, "label": Y[i]} for i in (0, 5, 15, 25)],
         "runYMin": 0, "yMax": 15, "yTicks": [{"v": x, "label": f"{x} cents a kWh" if x == 15 else str(x)} for x in (0, 5, 10, 15)],
         "series": [{"name": "Texas region", "tone": "cardinal", "values": [c("tre", y) for y in Y], "nameI": 13},
                    {"name": "US", "tone": "ink", "values": [c("us", y) for y in Y], "nameI": 13}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kWh,\nTexas region"},
         "endWords": [f"2030: Texas region {100 * yr[('tre', '2030')]:.1f} cents,", f"US {100 * yr[('us', '2030')]:.1f} (2025 dollars)"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q939", "usd_kwh": {f"{t} {y}": yr[(t, y)] for t in ("tre", "us") for y in Y}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    trepr()
    with open(os.path.join(HERE, "specs_check_aw.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
