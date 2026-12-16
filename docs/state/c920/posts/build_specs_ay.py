"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y49's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAY.json. Nothing else is read.
Round Y49 kept one, for the trade, in the form the readers' faults left it (round_y49.md):
- Y43 (q964): from February to May 2026 the world's crude oil output fell 12.8 million barrels a day (86.8 to 74.0 million), the
  largest three-month fall in EIA's record from 1973 (2020's largest, March to June, 12.1 million). All of it was in eight Gulf
  producers (28.5 to 15.6 million); the rest of the world was unchanged. By June they were back to 19.5 million.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ay.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ay.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAY.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y43: the world's crude oil, each month from January 2025 to June 2026, and the eight Gulf producers (q964) ---------------------------
def worldoil():
    f = F["q964"]
    wm = {}; gm = {}
    for r in rows("q964"):
        if r["role"] == "world, each month (thousand barrels a day)":
            wm[r["ts_utc"][:7]] = float(r["value"])
        elif r["role"].startswith("Iraq, Saudi Arabia, Kuwait, UAE, Qatar, Iran, Oman, Bahrain"):
            gm[r["ts_utc"][:7]] = float(r["value"])
    M = [f"2025-{m:02d}" for m in range(1, 13)] + [f"2026-{m:02d}" for m in range(1, 7)]
    same("worldoil: 18 months each, January 2025 to June 2026", (sorted(wm), sorted(gm)), (M, M))
    for m in M:
        check(f"worldoil: world {m} as route 1", wm[m], f[f"world_kbbl_d_{m}"], tol=1e-9)
        check(f"worldoil: Gulf eight {m} as route 1", gm[m], f[f"gulf8_kbbl_d_{m}"], tol=1e-9)
    same("worldoil: said: 86.8 to 74.0 million b/d, February to May 2026, 12.8 million less; the largest three-month fall since 1973; 2020's largest 12.1",
         (round(wm["2026-02"] / 1e3, 1), round(wm["2026-05"] / 1e3, 1), round(-(wm["2026-05"] - wm["2026-02"]) / 1e3, 1), f["fall3m_1_from"], f["fall3m_1_to"], f["world_first_month"],
          f["fall3m_other_year_from"][:4], round(-f["fall3m_other_year_kbbl_d"] / 1e3, 1)),
         (86.8, 74.0, 12.8, "2026-02", "2026-05", "1973-01", "2020", 12.1))
    same("worldoil: said: the Gulf eight 28.5 to 15.6, 12.8 less; the rest of the world unchanged (within 0.1); 19.5 by June",
         (round(gm["2026-02"] / 1e3, 1), round(gm["2026-05"] / 1e3, 1), round(-(gm["2026-05"] - gm["2026-02"]) / 1e3, 1), abs(f["rest_feb_may_change_kbbl_d"]) < 100, round(gm["2026-06"] / 1e3, 1)),
         (28.5, 15.6, 12.8, True, 19.5))
    G = [("SAU", "Saudi Arabia"), ("IRQ", "Iraq"), ("KWT", "Kuwait"), ("ARE", "UAE"), ("QAT", "Qatar"), ("IRN", "Iran"), ("BHR", "Bahrain"), ("OMN", "Oman")]
    cut = {c: f[f"{c}_kbbl_d_2026-02"] - f[f"{c}_kbbl_d_2026-05"] for c, _ in G}
    same("worldoil: said: seven of the eight fell, Oman rose (1.03 to 1.09); largest cuts Saudi Arabia, Iraq, Kuwait",
         ([c for c, _ in G if cut[c] > 0], round(f["OMN_kbbl_d_2026-02"] / 1e3, 2), round(f["OMN_kbbl_d_2026-05"] / 1e3, 2), sorted(cut, key=lambda c: -cut[c])[:3]),
         (["SAU", "IRQ", "KWT", "ARE", "QAT", "IRN", "BHR"], 1.03, 1.09, ["SAU", "IRQ", "KWT"]))
    check("worldoil: the seven cuts and Oman's rise sum to the Gulf eight's change", sum(cut.values()), gm["2026-02"] - gm["2026-05"], tol=1e-6)
    src = ("Source: US Energy Information Administration, international energy statistics, crude oil including lease condensate, via ERW "
           "(eia_world_oil_monthly); June 2026 the newest month held; 2026 figures subject to EIA's revision.")
    t = lambda x: round(x / 1e3, 3)
    put({"id": "worldoil_run", "kind": "run",
         "title": "Crude oil the world produced each month, January 2025 to June 2026",
         "titleLines": 2, "source": src,
         "x": M, "xTicks": [{"i": i, "label": lab} for i, lab in ((0, "Jan 2025"), (6, "Jul 2025"), (12, "Jan 2026"), (17, "Jun 2026"))],
         "runYMin": 0, "yMax": 90, "yTicks": [{"v": x, "label": f"{x} million b/d" if x == 90 else str(x)} for x in (0, 30, 60, 90)],
         "series": [{"name": "World", "tone": "ink", "values": [t(wm[m]) for m in M], "nameI": 4},
                    {"name": "Eight Gulf producers", "tone": "cardinal", "values": [t(gm[m]) for m in M], "nameI": 4}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million barrels a day"},
         "endWords": ["February to May 2026: 12.8 million b/d less,", "the largest 3-month fall since 1973"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q964", "million_b_d": {m: (wm[m] / 1e3, gm[m] / 1e3) for m in M}}})
    fell = [(c, n) for c, n in G if cut[c] > 0]
    put({"id": "worldoil_bars", "kind": "bars",
         "title": "How much less crude oil each Gulf producer pumped in May 2026 than in February",
         "titleLines": 2,
         "source": src.replace("Source:", f"Oman, the eighth, rose from {f['OMN_kbbl_d_2026-02'] / 1e3:.2f} to {f['OMN_kbbl_d_2026-05'] / 1e3:.2f} million b/d. Source:"),
         "rows": [{"label": n, "value": t(cut[c]), "display": f"{cut[c] / 1e3:.2f}", "tone": "cardinal", "tick": True, "name": n} for c, n in fell],
         "yMax": 5, "yTicks": [{"v": x, "label": f"{x} million b/d" if x == 5 else str(x)} for x in (0, 1, 2, 3, 4, 5)],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million b/d less:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": [f"{f['SAU_kbbl_d_2026-02'] / 1e3:.1f} to {f['SAU_kbbl_d_2026-05'] / 1e3:.1f}"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q964", "cut_million_b_d": {n: cut[c] / 1e3 for c, n in G}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    worldoil()
    with open(os.path.join(HERE, "specs_check_ay.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
