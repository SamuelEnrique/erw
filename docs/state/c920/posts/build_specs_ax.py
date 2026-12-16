"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y48's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAX.json. Nothing else is read.
Round Y48 kept one, for the trade, in the form the readers' faults left it (round_y48.md):
- Y42 (q949): from January to September 2026 Norway imported 13.5 TWh of electricity, the most in those months of any of the 34
  years held (since 1993; 7.9 TWh in 2025), and used 104.8 TWh, also the most. Its exports fell from 25.3 TWh to 17.3, its hydro
  output 10%, and its net exports from 17.3 TWh to 3.8; it was a net importer in February, March and April.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ax.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ax.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAX.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y42: Norway's imports and exports, January to September of each year held (q949) ------------------------------------------------------
def notrade():
    f = F["q949"]
    js = {}; mo = {}
    for r in rows("q949"):
        if r["role"] == "January to September (MWh)" and r["variable"] in ("import, sum", "export, sum", "hydro_power_generation, sum", "gross_electricity_consumption, sum"):
            js[(r["variable"].split(",")[0], r["label"])] = float(r["value"])
        elif r["role"] == "month (MWh)":
            mo[r["ts_utc"][:7]] = float(r["value"])
    Y = [str(y) for y in range(1993, 2027)]
    same("notrade: 34 years, four measures", sorted(js) == sorted((k, y) for k in ("import", "export", "hydro_power_generation", "gross_electricity_consumption") for y in Y), True)
    for y in Y:
        check(f"notrade: import {y} as route 1", js[("import", y)], f[f"jan_sep_import_mwh_{y}"], tol=1e-9)
        check(f"notrade: export {y} as route 1", js[("export", y)], f[f"jan_sep_export_mwh_{y}"], tol=1e-9)
        check(f"notrade: use {y} as route 1", js[("gross_electricity_consumption", y)], f[f"jan_sep_gross_use_mwh_{y}"], tol=1e-9)
    for m, v in mo.items():
        check(f"notrade: net export {m} as route 1", v, f[f"net_export_mwh_{m}"], tol=1e-9)
    imp = {y: js[("import", y)] for y in Y}; exp_ = {y: js[("export", y)] for y in Y}; use = {y: js[("gross_electricity_consumption", y)] for y in Y}
    hyd = {y: js[("hydro_power_generation", y)] for y in Y}
    pc = lambda a, b: 100 * (a / b - 1)
    same("notrade: said: imported 13.5 TWh, the most of 34 years since 1993; 7.9 in 2025; next 2010, 11.4",
         (round(imp["2026"] / 1e6, 1), max(Y, key=lambda y: imp[y]), len(Y), round(imp["2025"] / 1e6, 1), sorted(Y, key=lambda y: imp[y])[-2], round(imp["2010"] / 1e6, 1)),
         (13.5, "2026", 34, 7.9, "2010", 11.4))
    same("notrade: said: used 104.8 TWh, the most; next 2021, 101.6", (round(use["2026"] / 1e6, 1), max(Y, key=lambda y: use[y]), sorted(Y, key=lambda y: use[y])[-2], round(use["2021"] / 1e6, 1)),
         (104.8, "2026", "2021", 101.6))
    same("notrade: said: exports 25.3 to 17.3 TWh, 32% less; imports 70% more", (round(exp_["2025"] / 1e6, 1), round(exp_["2026"] / 1e6, 1), round(-pc(exp_["2026"], exp_["2025"])), round(pc(imp["2026"], imp["2025"]))),
         (25.3, 17.3, 32, 70))
    same("notrade: said: net exports 17.3 to 3.8 TWh; hydro 10% less", (round((exp_["2025"] - imp["2025"]) / 1e6, 1), round((exp_["2026"] - imp["2026"]) / 1e6, 1), round(-pc(hyd["2026"], hyd["2025"]))), (17.3, 3.8, 10))
    same("notrade: said: a net importer in February, March and April 2026, in no month of 2025",
         ([m for m in sorted(mo) if m[:4] == "2026" and mo[m] < 0], [m for m in sorted(mo) if m[:4] == "2025" and mo[m] < 0]), (["2026-02", "2026-03", "2026-04"], []))
    src = ("Source: Statistics Norway (SSB), monthly electricity balance, via ERW (ssb_norway_electricity_monthly): imports and exports of "
           "electricity, January to September of each year, 1993 to 2026 (September 2026 the newest month held).")
    t = lambda x: round(x / 1e6, 3)
    put({"id": "notrade_bars", "kind": "bars",
         "title": "Electricity Norway imported and exported, January to September, 2025 and 2026",
         "titleLines": 2, "source": src,
         "rows": [{"label": "Imports 2025", "value": t(imp["2025"]), "display": f"{imp['2025'] / 1e6:.1f}", "tone": "ink", "tick": True, "name": "Imports, 2025"},
                  {"label": "Imports 2026", "value": t(imp["2026"]), "display": f"{imp['2026'] / 1e6:.1f}", "tone": "cardinal", "tick": True, "name": "Imports, 2026"},
                  {"label": "Exports 2025", "value": t(exp_["2025"]), "display": f"{exp_['2025'] / 1e6:.1f}", "tone": "ink", "tick": True, "name": "Exports, 2025"},
                  {"label": "Exports 2026", "value": t(exp_["2026"]), "display": f"{exp_['2026'] / 1e6:.1f}", "tone": "cardinal", "tick": True, "name": "Exports, 2026"}],
         "yMax": 30, "yTicks": [{"v": x, "label": f"{x} TWh" if x == 30 else str(x)} for x in (0, 10, 20, 30)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "TWh:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["most since 1993"]},
                   {"i": 3, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["32% less"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q949", "twh": {f"{k} {y}": d[y] / 1e6 for k, d in (("import", imp), ("export", exp_)) for y in ("2025", "2026")}}})
    put({"id": "notrade_run", "kind": "run",
         "title": "Electricity Norway imported and exported, January to September of each year, 1993 to 2026",
         "titleLines": 2, "source": src,
         "x": Y, "xTicks": [{"i": i, "label": Y[i]} for i in (0, 7, 17, 27, 33)],
         "runYMin": 0, "yMax": 30, "yTicks": [{"v": x, "label": f"{x} TWh" if x == 30 else str(x)} for x in (0, 10, 20, 30)],
         "series": [{"name": "Imports", "tone": "cardinal", "values": [t(imp[y]) for y in Y], "nameI": 3},
                    {"name": "Exports", "tone": "ink", "values": [t(exp_[y]) for y in Y], "nameI": 23}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "TWh imported"},
         "endWords": [f"2026: imported {imp['2026'] / 1e6:.1f} TWh,", "the most of 34 years"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q949", "twh": {f"{k} {y}": d[y] / 1e6 for k, d in (("import", imp), ("export", exp_)) for y in Y}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    notrade()
    with open(os.path.join(HERE, "specs_check_ax.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
