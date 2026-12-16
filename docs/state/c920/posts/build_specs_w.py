"""Chain 920 (session 25001, 16 December 2026): the post specs of Part W's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersW.json. Nothing else is read.
Round Y21 kept one:
- W1, for the trade: solar power on long contracts (q415); four pass-ons, every professional stopped. Mended: "buyers", not
  "companies" (the table names no buyer); solar only (wind holds 5 contracts of 2024); 2025's five contracts named.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_w.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_w.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersW.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- W1: solar power on long contracts (q415) ------------------------------------------------------------------------------------
def ppa():
    f = F["q415"]
    pm = collections.defaultdict(float); mw = collections.defaultdict(float); n = collections.Counter(); unit = set()
    for r in rows("q415"):
        p = r["role"]; x = float(r["value"])
        if not p.endswith(tuple(str(y) for y in range(1990, 2030))) or "_solar_" not in p:
            continue
        y = int(p[-4:])
        if p.startswith("pm_"):
            pm[y] += x
        elif p.startswith("m_"):
            mw[y] += x
        elif p.startswith("p_"):
            n[y] += 1; unit.add(r["label"].split("; ")[-1])
    same("ppa: every solar price in real 2024 dollars", sorted(unit), ["real 2024 dollars"])
    yrs = sorted(mw)
    usd = {y: pm[y] / mw[y] for y in yrs}
    for y in yrs:
        check(f"ppa: solar {y} as route 1", usd[y], f[f"usd_solar_{y}"], tol=1e-9)
        same(f"ppa: solar {y} contracts as route 1", n[y], int(f[f"n_solar_{y}"]))
    same("ppa: solar held 2006 to 2025", (yrs[0], yrs[-1]), (2006, 2025))
    same("ppa: $53 (2024, 24 contracts), $23 (2021), $96 (2012), $51 (2015); more than twice 2021; 2025: 5 contracts, $37",
         (round(usd[2024]), n[2024], round(usd[2021]), round(usd[2012]), round(usd[2015]), usd[2024] > 2 * usd[2021], n[2025], round(usd[2025])),
         (53, 24, 23, 96, 51, True, 5, 37))
    run = list(range(2012, 2025))
    lo = min(run, key=lambda y: usd[y])
    same("ppa: 2021 the lowest of 2012 to 2024 (and of every year held)", (lo, min(yrs, key=lambda y: usd[y])), (2021, 2021))
    same("ppa: 2024 the highest of 2015 to 2024, 2014 above it ($62); no spec says a superlative of 2024", (max(range(2015, 2025), key=lambda y: usd[y]), round(usd[2014])), (2024, 62))
    S.CHECKS.append(f"note ppa: contracts a year 2012 to 2024: {[n[y] for y in run]}; 2023 ${usd[2023]:.1f} ({n[2023]}), 2022 ${usd[2022]:.1f} ({n[2022]})")
    src = ("Source: Berkeley Lab (Utility-Scale Solar, 2025 Data Update) via ERW (lbnl_ppa_prices). Levelized price of the solar power purchase "
           "agreements in Berkeley Lab's sample, weighted by contract MW, by the year each was signed, in 2024 dollars.")
    xs = [str(y) for y in run]
    put({"id": "ppa_run", "kind": "run",
         "title": "What buyers agreed to pay for solar power on long contracts, by the year the contract was signed, 2012 to 2024",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2012", "2015", "2018", "2021", "2024")],
         "runYMin": 0, "yMax": 100, "yTicks": [{"v": 0, "label": "$0"}, {"v": 25, "label": "$25"}, {"v": 50, "label": "$50"}, {"v": 75, "label": "$75"}, {"v": 100, "label": "$100 a MWh"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(usd[y], 4) for y in run]}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a megawatt-hour,\nin 2024 dollars"},
         "endWords": [f"More than twice 2021's ${usd[2021]:.0f},", f"back near 2015's ${usd[2015]:.0f}"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q415", "usd_mwh_2024_dollars": {str(y): round(usd[y], 4) for y in run}, "contracts": {str(y): n[y] for y in run},
                   "not_drawn": {"2025": {"usd": round(usd[2025], 4), "contracts": n[2025]}}}})
    bars = (2012, 2015, 2021, 2024)
    put({"id": "ppa_bars", "kind": "bars",
         "title": "What buyers agreed to pay for solar power on long contracts signed in 2012, 2015, 2021 and 2024",
         "titleLines": 3, "source": src,
         "rows": [{"label": f"Signed in {y}", "value": round(usd[y], 3), "display": f"${usd[y]:.0f}", "tone": "cardinal" if y == 2024 else ("mark" if y == 2021 else "ink"),
                   "tick": True, "name": f"{n[y]} contracts signed in {y}"} for y in bars],
         "yMax": 100, "yTicks": [{"v": 0, "label": "$0"}, {"v": 50, "label": "$50"}, {"v": 100, "label": "$100 a MWh"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": " a MWh", "series": 0, "words": "in 2024 dollars:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q415", "usd_mwh_2024_dollars": {str(y): round(usd[y], 4) for y in bars}, "contracts": {str(y): n[y] for y in bars}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    ppa()
    with open(os.path.join(HERE, "specs_check_w.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
