"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y53's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBC.json. Nothing else is read.
Round Y53 kept one, for the trade, in the form the readers' faults left it (round_y53.md):
- Y46 (q1042): in their highest hour of 2026 (to 13 December), the hour from 7 pm on 19 August, California's batteries gave the
  grid 12,681 MW: 18.4% more than in their highest hour of 2025 (10,707 MW), and 54 times that of 2020. At one five-minute
  moment they gave 13,441 MW, at 8:10 pm on 18 August 2026.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bc.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bc.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBC.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:  # chain 920, Y46: same() recorded a DIFF line without a failure, so a spec could be written past it
        S.FAIL.append(what)


# ---- Y46: California's batteries, each year's highest hour 2020 to 2026 and every five minutes of 18 August 2026 (q1042) -------
def battpeak():
    f = F["q1042"]
    hr = {}; d5 = {}
    for r in rows("q1042"):
        if r["role"] == "the year's highest hour (MW)":
            hr[r["label"]] = (r["ts_utc"], float(r["value"]))
        elif r["role"] == "18 August 2026, every five minutes (MW)":
            d5[r["ts_utc"]] = float(r["value"])
    Y = [str(y) for y in range(2020, 2027)]
    same("battpeak: the hours held, 2018 to 2026; 288 five-minute values", (sorted(hr), len(d5), f["day5_count"]), ([str(y) for y in range(2018, 2027)], 288, 288))
    for y in sorted(hr):
        check(f"battpeak: {y} highest hour as route 1", hr[y][1], f[f"hr_max_mw_{y}"], tol=1e-9)
        same(f"battpeak: {y} the hour", hr[y][0], f[f"hr_max_ts_{y}"])
    T5 = sorted(d5)
    same("battpeak: five-minute times 07:00 UTC 18 August to 06:55 UTC 19 August, every five minutes",
         (T5[0], T5[-1], all((int(t[11:13]) * 60 + int(t[14:16]) - 420) % 1440 == 5 * i for i, t in enumerate(T5))), ("2026-08-18T07:00:00Z", "2026-08-19T06:55:00Z", True))
    for t in T5:
        check(f"battpeak: {t} as route 1", d5[t], f[f"day5_{t}"], tol=1e-9)
    pk = max(range(288), key=lambda i: (d5[T5[i]], -i))
    same("battpeak: said: 13,441 MW at 8:10 pm on 18 August (03:10 UTC on 19 August), the five-minute most of 2026", (pk, T5[pk], d5[T5[pk]], f["max_mw_2026"], f["max_ts_2026"]),
         (242, "2026-08-19T03:10:00Z", 13441.0, 13441.0, "2026-08-19T03:10:00Z"))
    same("battpeak: said: 12,681 MW in 2026's highest hour, from 7 pm on 19 August (02:00 UTC on 20 August); 18.4% above 2025's 10,707 (from 7 pm on 6 August); 54 times 2020's 234",
         (int(hr["2026"][1] + 0.5), hr["2026"][0], round(f["hr_change_pct"], 1), int(hr["2025"][1] + 0.5), hr["2025"][0], int(hr["2026"][1] / hr["2020"][1] + 0.5), int(hr["2020"][1] + 0.5)),
         (12681, "2026-08-20T02:00:00Z", 18.4, 10707, "2025-08-07T02:00:00Z", 54, 234))
    same("battpeak: said: each year from 2020 above the year before", all(hr[Y[k]][1] > hr[Y[k - 1]][1] for k in range(1, len(Y))), True)
    lo = min(d5.values()); hi = max(d5.values())
    same("battpeak: the day's axis, -12 to 14 GW, holds every value; the bars' 0 to 14 GW every bar", (lo > -12000, hi < 14000, max(hr[y][1] for y in Y) < 14000), (True, True, True))
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    import datetime as dt

    def pacific(ts):
        """a UTC time as California's local time: PDT (UTC-7) from 10:00 UTC on the second Sunday of March to 09:00 UTC on the first Sunday of November, else PST (UTC-8)."""
        t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ"); y = t.year
        mar = dt.datetime(y, 3, 8) + dt.timedelta(days=(6 - dt.datetime(y, 3, 8).weekday()) % 7)
        nov = dt.datetime(y, 11, 1) + dt.timedelta(days=(6 - dt.datetime(y, 11, 1).weekday()) % 7)
        return t - dt.timedelta(hours=7 if mar + dt.timedelta(hours=10) <= t < nov + dt.timedelta(hours=9) else 8)

    def hourname(ts):
        t = pacific(ts)
        return f"the hour from {(t.hour % 12) or 12} {'am' if t.hour < 12 else 'pm'} on {t.day} {MN[t.month - 1]}"
    same("battpeak: California time: 2026's highest hour from 7 pm on 19 August, 2025's from 7 pm on 6 August, 2020's from 9 am on 16 December; the five-minute peak 8:10 pm on 18 August",
         (hourname(hr["2026"][0]), hourname(hr["2025"][0]), hourname(hr["2020"][0]), pacific(T5[242]).strftime("%H:%M %d")),
         ("the hour from 7 pm on 19 Aug", "the hour from 7 pm on 6 Aug", "the hour from 9 am on 16 Dec", "20:10 18"))
    same("battpeak: the day's points are California's 18 August, midnight to 11:55 pm", (pacific(T5[0]).strftime("%d %H:%M"), pacific(T5[-1]).strftime("%d %H:%M")), ("18 00:00", "18 23:55"))

    def clock(i):
        m = i * 5; h = m // 60; mm = m % 60
        return f"{(h % 12) or 12}:{mm:02d} {'am' if h < 12 else 'pm'}"
    put({"id": "battpeak_bars", "kind": "bars",
         "title": "California's batteries in their highest hour of each year, 2020 to 2026",
         "titleLines": 2,
         "source": ("The mean of the hour's five-minute values, CAISO's grid; 2026 to 13 December. Source: California ISO (CAISO), Today's Outlook, "
                    "supply by fuel, batteries, via ERW (caiso_fuel_supply, caiso_fuel_supply_history)."),
         "rows": [{"label": y, "value": round(hr[y][1] / 1e3, 3), "display": f"{hr[y][1] / 1e3:.1f}", "tone": "cardinal" if y == "2026" else "ink", "tick": True,
                   "name": f"{y}, {hourname(hr[y][0])}"} for y in Y],
         "yMax": 14,
         "yTicks": [{"v": x, "label": f"{x} GW" if x == 12 else str(x)} for x in (0, 4, 8, 12)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW in the year's highest hour:"},
         "notes": [{"i": 6, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: 12.7 GW, 18% above 2025"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1042", "highest_hour_mw": {y: hr[y][1] for y in Y}, "highest_hour_utc": {y: hr[y][0] for y in Y}}})
    put({"id": "battpeak_day", "kind": "run",
         "title": "California's batteries every five minutes on 18 August 2026",
         "titleLines": 2,
         "source": ("California time; above zero the batteries give the grid power, below zero they charge. Source: California ISO (CAISO), Today's Outlook, "
                    "batteries, via ERW (caiso_battery_storage)."),
         "x": [clock(i) for i in range(288)], "xTicks": [{"i": i, "label": l} for i, l in ((0, "midnight"), (72, "6 am"), (144, "noon"), (216, "6 pm"))],
         "runYMin": -12, "yMax": 14,
         "yTicks": [{"v": x, "label": f"{x} GW" if x == 10 else str(x)} for x in (-10, -5, 0, 5, 10)],
         "series": [{"name": "All batteries", "tone": "cardinal", "values": [round(d5[t] / 1e3, 3) for t in T5], "nameI": 60}],
         "ref": {"v": 0, "label": ""},
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW (below 0: charging) at"},
         "notes": [{"i": 242, "dx": -8, "dy": -14, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["8:10 pm: 13.4 GW,", "the most at one moment"]}],
         "holdI": 242,
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1042", "five_minute_mw": {T5[i]: d5[T5[i]] for i in range(288)}}})
    same("battpeak: bars 2020 to 2026, 2026 at row 6; the day's peak at point 242", (Y[0], Y[6], clock(242)), ("2020", "2026", "8:10 pm"))


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    battpeak()
    with open(os.path.join(HERE, "specs_check_bc.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
