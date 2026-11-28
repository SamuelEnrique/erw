# Session 11411: the week's real time less day-ahead, day by day, from a hub's hourly file, to see which 7 days
# the board's "change on the 7 before" took. Reuses restate_board.py's day rules. Public hubs only.
#   python spread_days.py <hub> [<hub> ...]
import datetime as dt
import sys

import restate_board as rb

for hub in sys.argv[1:]:
    h = rb.hourly(hub)
    da, rt = rb.days_of(h, "da"), rb.days_of(h, "rt")
    w = next(x for x in rb.B["week"] if x["hub"] == hub)
    m = w["means"]["da_rt_spread_mean_usd"]
    end = rb.day(m["end"])
    sp = {}
    for d, hs in rt.items():
        if d in da:
            sp[d] = sum(v for *_, v in hs) / len(hs) - sum(v for *_, v in da[d]) / len(da[d])
    print(hub, "board", m)
    lo = end - dt.timedelta(days=21)
    d = lo
    while d <= end:
        print("  ", d, d.strftime("%a"), "da" if d in da else "--", "rt" if d in rt else "--",
              round(sp[d], 4) if d in sp else None)
        d += dt.timedelta(days=1)
    ds = sorted(x for x in sp if x <= end)
    last7, prev7 = ds[-7:], ds[-14:-7]
    a = sum(sp[x] for x in last7) / 7
    p = sum(sp[x] for x in prev7) / 7
    print("   last7", last7[0], last7[-1], round(a, 4), "prev7 (days the hub holds)", prev7[0], prev7[-1], round(p, 4), "change", round(a - p, 4))
    # the board's change implies a prior mean of:
    print("   prior mean the board's change implies:", round(m["v"] - m["ch"], 4))
    # try calendar 7 days before
    cal = [end - dt.timedelta(days=k) for k in range(13, 6, -1)]
    held = [x for x in cal if x in sp]
    print("   the 7 calendar days before:", cal[0], cal[-1], "held", len(held), round(sum(sp[x] for x in held) / len(held), 4) if held else None)
