"""Chain 900, part E (session 21036): of the large loads that asked in a year, how many were energized within 24 (and 36)
months, by publisher, from large_load_waits. A cohort count: a request enters only when it asked (the later bound of
its request date, from a row of an interval that begins at the request) at least the horizon before its publisher's
newest copy, so that every request of a counted year has had the whole horizon; a year whose requests have not is not
printed. Requests whose megawatts as last written are below zero (reductions of contracted demand, Alberta) are set
apart and counted. Each request is one of:

  yes       its request-to-energized range lies wholly inside the horizon (measured, or ended before the first copy);
  no        withdrawn (a withdrawal row and no energized row: wdr), energized after the horizon (a measured range
            wholly past it: later), or still waiting past it (a lower bound or two-copies-only range at least as long
            as the horizon, or no energized row and watched that long: wait);
  possible  its range straddles the horizon, or it ended before the first copy and the range reaches past the horizon,
            or its last copy says "BPA COMPLETED" with no energized row (the connector does not class that word);
  left out  watched less than the horizon and not settled inside it.

The share energized is printed as a range: yes over the counted, to yes and possible over the counted, only where five
or more are counted. Nothing is interpolated and no request is named. No request is made.
    python runs/c900/waits_by_year.py [table.csv]
"""
import sys

import pandas as pd

MONTH = 30.4375


def read(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(p, skiprows=n, low_memory=False, dtype=str, keep_default_na=False)  # header lines by count


def num(x):
    return float(x) if x not in ("", None) else None


def classify(rows, horizon, newest):
    """One request's rows -> (year, outcome); outcome None when left out, "young" when it asked less than the horizon
    before its publisher's newest copy, "no date" when no row of an interval from the request dates it."""
    req = rows[rows.interval.str.startswith("request to")]
    if not len(req):
        return None, "no date"
    first = req.iloc[0]
    y0, y1 = first.start_earlier_date[:4], first.start_later_date[:4]
    if not y1 or (y0 and y0 != y1):
        return None, "no date"
    start = pd.Timestamp(first.start_later_date)
    if (newest - start).days < horizon:
        return y1, "young"
    watched = (pd.Timestamp(rows.last_copy_date.max()) - start).days
    e = rows[rows.interval == "request to energized"]
    if len(e):
        r = e.iloc[0]
        lo, hi = num(r.days_at_least), num(r.days_at_most)
        if r.label == "measured":
            if hi <= horizon:
                return y1, "yes"
            if lo > horizon:
                return y1, "no-later"
            return y1, "possible"
        if r.label == "upper bound":
            return y1, "yes" if hi <= horizon else "possible"
        # lower bound, two copies only: the end had not come by the last copy
        if lo >= horizon:
            return y1, "no-waiting"
        return y1, None
    if rows.interval.str.contains("withdraw").any():
        return y1, "no-withdrawn"
    if (rows.status_in_last_copy == "BPA COMPLETED").any():
        return y1, "possible"
    return (y1, "no-waiting") if watched >= horizon else (y1, None)


def main(path):
    d = read(path)
    for months in (24, 36):
        horizon = months * MONTH
        out = []
        newest = {pub: pd.Timestamp(g.last_copy_date.max()) for pub, g in d.groupby("entity_group")}
        reductions = {}
        for (pub, rid), rows in d.groupby(["entity_group", "request_id"]):
            mw = pd.to_numeric(rows.mw_last, errors="coerce")
            if (mw < 0).any():
                reductions[pub] = reductions.get(pub, 0) + 1
                continue
            year, outcome = classify(rows, horizon, newest[pub])
            out.append((pub, year, outcome, rows.size_class.iloc[-1]))
        t = pd.DataFrame(out, columns=["publisher", "year", "outcome", "size_class"])
        print(f"\n(newest copies: " + "; ".join(f"{p[:30]} {v.date()}" for p, v in newest.items()) + ")")
        print("set apart as reductions (megawatts below zero): " + (", ".join(f"{p[:30]} {n}" for p, n in reductions.items()) or "none"))
        nodate = int((t.outcome == "no date").sum())
        young = t[t.outcome == "young"].groupby("publisher").size()
        print(f"no request date: {nodate}; asked less than {months} months before the newest copy (not counted): "
              + ", ".join(f"{p[:30]} {n}" for p, n in young.items()))
        t = t[~t.outcome.isin(["no date", "young"])]
        print(f"\nEnergized within {months} months of the request (its later bound), by publisher and the year it asked")
        print(f"{'publisher':42s} {'year':>5s} {'counted':>7s} {'yes':>4s} {'poss':>4s} {'no':>4s} {'(wdr':>4s} {'later':>5s} {'wait)':>5s} {'left out':>8s}  share energized")
        for (pub, year), g in t.groupby(["publisher", "year"], dropna=False):
            c = g.outcome.value_counts()
            yes, pos = int(c.get("yes", 0)), int(c.get("possible", 0))
            wd, lat, wt = int(c.get("no-withdrawn", 0)), int(c.get("no-later", 0)), int(c.get("no-waiting", 0))
            no = wd + lat + wt
            left = int(g.outcome.isna().sum())
            n = yes + pos + no
            share = f"{100 * yes / n:5.1f} to {100 * (yes + pos) / n:5.1f} percent" if n >= 5 else "(fewer than five counted)"
            print(f"{pub[:42]:42s} {str(year):>5s} {n:7d} {yes:4d} {pos:4d} {no:4d} {wd:4d} {lat:5d} {wt:5d} {left:8d}  {share}")
        print(f"\nThe same, every counted year together, by publisher and size class (megawatts as last written)")
        print(f"{'publisher':42s} {'size class':>22s} {'counted':>7s} {'yes':>4s} {'poss':>4s} {'no':>4s} {'(wdr':>4s} {'later':>5s} {'wait)':>5s}  share energized")
        for (pub, sc), g in t[t.outcome.notna()].groupby(["publisher", "size_class"], dropna=False):
            c = g.outcome.value_counts()
            yes, pos = int(c.get("yes", 0)), int(c.get("possible", 0))
            wd, lat, wt = int(c.get("no-withdrawn", 0)), int(c.get("no-later", 0)), int(c.get("no-waiting", 0))
            n = yes + pos + wd + lat + wt
            share = f"{100 * yes / n:5.1f} to {100 * (yes + pos) / n:5.1f} percent" if n >= 5 else "(fewer than five counted)"
            print(f"{pub[:42]:42s} {str(sc)[:22]:>22s} {n:7d} {yes:4d} {pos:4d} {wd + lat + wt:4d} {wd:4d} {lat:5d} {wt:5d}  {share}")
        ys = t[t.outcome == "yes"].groupby(["publisher", "size_class"]).size()
        print("the yes by size class (megawatts as last written): " + "; ".join(f"{p[:20]} {sc} {k}" for (p, sc), k in ys.items()))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/large_load_waits.csv")
