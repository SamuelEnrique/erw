# Session 11411: which 7 days the week table's "change on the 7 days before" of real time less day-ahead took, on
# today's board. The board's change implies a prior-week mean (mean less change); this script makes the prior mean
# from the page's own hourly files under three rules and says which one the board's figure matches:
#   A: the 7 calendar days before the week (the hover's words, "the 7 days before")
#   B: the 7 days before that the hub's hourly file holds (the restatement of 26 November)
#   C: as B, but without 16 November (the day the trader table lacks, if the hypothesis holds)
# Public hubs only (ERCOT, CAISO; SPP's real time is not computed by the trader view).
import datetime as dt

import restate_board as rb

SKIP = dt.date(2026, 11, 16)
HUBS = ["ercot-hb-hubavg", "ercot-hb-busavg", "ercot-hb-houston", "ercot-hb-north", "ercot-hb-south", "ercot-hb-west",
        "caiso-th-sp15-gen-apnd", "caiso-th-zp26-gen-apnd", "caiso-th-np15-gen-apnd"]


def spreads(hub):
    h = rb.hourly(hub)
    da, rt = rb.days_of(h, "da"), rb.days_of(h, "rt")
    out = {}
    for d, hs in rt.items():
        if d in da:
            out[d] = sum(v for *_, v in hs) / len(hs) - sum(v for *_, v in da[d]) / len(da[d])
    return out


def mean(xs):
    return sum(xs) / len(xs)


print("hub | board mean, change, implied prior | A calendar 7 before | B 7 held before | C 7 held before without 16 Nov | matches")
rows = []
for hub in HUBS:
    w = next(x for x in rb.B["week"] if x["hub"] == hub)
    m = w["means"]["da_rt_spread_mean_usd"]
    end = rb.day(m["end"])
    sp = spreads(hub)
    held = sorted(d for d in sp if d <= end)
    last7 = held[-7:]
    start = last7[0]
    cal = [start - dt.timedelta(days=k) for k in range(7, 0, -1)]
    A = mean([sp[d] for d in cal]) if all(d in sp for d in cal) else None
    B = mean([sp[d] for d in held[-14:-7]])
    noskip = [d for d in held if d != SKIP]
    C = mean([sp[d] for d in noskip[-14:-7]])
    prior = m["v"] - m["ch"]
    match = [k for k, x in (("A", A), ("B", B), ("C", C)) if x is not None and abs(x - prior) < 0.0015]
    chA = None if A is None else m["v"] - A
    rows.append((hub, m["v"], m["ch"], chA))
    print(f"{hub} | {m['v']} {m['ch']} {prior:.4f} | {A if A is None else round(A, 4)} | {B:.4f} | {C:.4f} | {match} | change on A: {chA if chA is None else round(chA, 4)} | 16 Nov in the hours: {SKIP in sp}")
flips = [r[0] for r in rows if r[3] is not None and (r[2] > 0) != (r[3] > 0)]
print("sign of the change differs between the board and rule A at:", flips)

# The head says the week equals the group's 7-day avg with its sign turned. In a week whose 7 calendar days hold a day
# the trader table lacks, they part. Illustrated on the week to 22 November (the board built 23 November would show it).
print("\nthe week to 22 November: the trader table's 7 days (without 16 Nov) against the 7 calendar days the board's rows hold")
for hub in HUBS[:6]:
    sp = spreads(hub)
    end = dt.date(2026, 11, 22)
    cal = [end - dt.timedelta(days=k) for k in range(6, -1, -1)]
    tbl = [d for d in sorted(sp) if d <= end and d != SKIP][-7:]
    a, b = mean([sp[d] for d in tbl]), mean([sp[d] for d in cal])
    print(f"  {hub}: week (table) {a:.4f} over {tbl[0]} to {tbl[-1]}; the group's 7-day avg with its sign turned {b:.4f}; gap {a - b:.4f}")
