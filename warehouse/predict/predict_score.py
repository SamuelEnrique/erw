"""ERW forecast (predict): the report card. Every place, every method, every cut; no place or period left out.

Session 10600, chain 730 (part D2). Method note: docs/methods/predict.md, section "The scores".

An hour enters a place's comparison only when the actual value and every scored method's forecast are held for it,
the operator's included, so that every method of a place is scored on the same hours; the count is in each row.
"""
import numpy as np
import pandas as pd

CHOICE_DAYS = 730
# the walk-forward choice (chain 795; method note predict.md, section 5): the fewest scored days a choice is made from
# (the band's own minimum, predict_demand.BAND_MIN), the method of a day with fewer, and the rule's name in the files
CHOICE_MIN_DAYS = 60
CHOICE_DEFAULT = "yesterday"
CHOSEN_RULE = "walk_forward_730"
CHOICE_WORDS = (f"for each target day, the method with the lowest mean absolute error over the two years ({CHOICE_DAYS} days) that end the "
                "day before it, counting only the scored days whose outcome was held when that day's forecast was made; with "
                f"fewer than {CHOICE_MIN_DAYS} such days, yesterday's same hour")
COLUMNS = ["place", "series", "method", "cut", "key", "hours", "mae", "mape", "held"]


def common(hr, methods):
    """The hours where the actual and every method in `methods` are held."""
    need = ["actual"] + list(methods)
    return hr.dropna(subset=need)


def metric(x, m, mape_floor=None):
    """(hours, mae, mape) of method m over the frame x. mape over the hours whose actual is above zero, or, for a
    price, at least mape_floor in size (a percent of a price near zero means nothing)."""
    if not len(x):
        return 0, None, None
    err = (x[m] - x["actual"]).abs()
    a = x["actual"].abs() if mape_floor is not None else x["actual"]
    keep = a >= mape_floor if mape_floor is not None else a > 0
    mape = float((err[keep] / a[keep]).mean() * 100) if keep.any() else None
    return int(len(x)), round(float(err.mean()), 2), (round(mape, 3) if mape is not None else None)


def choose(hr, candidates, days=CHOICE_DAYS, extra=()):
    """The candidate with the lowest mean absolute error over the last `days` target days, on the hours every candidate
    and every name in `extra` (the operator) holds. Returns (method, {method: mae})."""
    last = hr["day"].max()
    x = hr[hr["day"] > last - pd.Timedelta(days=days)]
    c = common(x, list(candidates) + list(extra))
    maes = {m: metric(c, m)[1] for m in candidates}
    best = min((v, m) for m, v in maes.items() if v is not None)[1]
    return best, maes


# ---- the walk-forward choice (chain 795, 29 November 2026) ------------------------------------------------------------
#
# The rule, once, for hourly demand, the day's peak and the day-ahead price: the method of target day T is the candidate
# with the lowest mean absolute error over the scored days D with T - 730 days <= D <= T - lag, where lag is the days
# between the last day held and the target day when the forecast is made (demand 2, the day-ahead price 1), so T itself
# and every later day are never read, and neither is a day whose outcome was not held yet. Errors are compared to the
# decimals the files print and a tie goes to the first name in the alphabet, as `choose` does. Fewer than
# CHOICE_MIN_DAYS scored days in the window: CHOICE_DEFAULT, the note's naive line, which needs no fit and is not
# picked by what came later.


def first_held(hr, name):
    """The first day `name` (the operator) is held on, or None when it is not."""
    if name not in hr.columns or not hr[name].notna().any():
        return None
    return hr.loc[hr[name].notna(), "day"].min()


def day_errors(hr, candidates, extra=()):
    """One row a scored day: `n` the hours counted and each candidate's summed absolute error over them. An hour counts
    when the actual and every candidate are held and, from the first day a name in `extra` (the operator) is held, that
    name too: before that day no operator's forecast was there to hold an hour to."""
    c = common(hr, candidates)
    for e in extra:
        first = first_held(hr, e)
        if first is not None:
            c = c[c[e].notna() | (c["day"] < first)]
    g = pd.DataFrame({m: (c[m] - c["actual"]).abs() for m in candidates})
    g["n"] = 1
    return g.groupby(c["day"]).sum().sort_index()


def walk_choice(errors, targets, candidates, lag, default=CHOICE_DEFAULT, days=CHOICE_DAYS, min_days=CHOICE_MIN_DAYS, nd=2):
    """The method of each day of `targets`, by the rule above, from the rows of `day_errors`. `default`: a method, or a
    Series of methods by day. Returns a DataFrame by target day: `method`, `by` ("rule" or "default"), `days` (the scored
    days in its window) and mae_<candidate> (the error over the window, None when the window holds no scored day)."""
    targets = pd.DatetimeIndex(sorted(set(pd.DatetimeIndex(targets))))
    held = pd.DatetimeIndex(errors.index)
    lo = held.searchsorted(targets - pd.Timedelta(days=days), side="left")
    hi = held.searchsorted(targets - pd.Timedelta(days=lag), side="right")
    E = errors[list(candidates)].to_numpy(dtype=float)
    n = errors["n"].to_numpy(dtype=float)
    rows = []
    for t, a, b in zip(targets, lo, hi):
        k = max(0, int(b) - int(a))
        maes = {m: None for m in candidates}
        if k:
            mean = E[a:b].sum(axis=0) / n[a:b].sum()
            maes = {m: round(float(v), nd) for m, v in zip(candidates, mean)}
        if k < min_days:
            method, by = (default if isinstance(default, str) else default[t]), "default"
        else:
            method, by = min((v, m) for m, v in maes.items())[1], "rule"
        rows.append(dict({"method": method, "by": by, "days": k}, **{"mae_" + m: v for m, v in maes.items()}))
    return pd.DataFrame(rows, index=targets)


def choose_walk(hr, candidates, lag, target, extra=()):
    """The hourly forecast chosen day by day: sets hr's `erw`, `erw_lo` and `erw_hi` to each day's method (the candidate
    `walk_choice` gives that day) and returns (the method for `target`, its window's {method: mae}, the walk)."""
    target = pd.Timestamp(target)
    w = walk_choice(day_errors(hr, candidates, extra), list(hr["day"].unique()) + [target], candidates, lag)
    m = hr["day"].map(w["method"])
    for suf in ("", "_lo", "_hi"):
        if all(c + suf in hr.columns for c in candidates):
            hr["erw" + suf] = np.select([m == c for c in candidates], [hr[c + suf] for c in candidates], default=np.nan)
    return w.loc[target, "method"], {c: none_or(w.loc[target, "mae_" + c]) for c in candidates}, w


def none_or(v):
    return None if v is None or pd.isna(v) else float(v)


def choose_walk_peak(hr, pk, candidates, lag, target, hourly, extra=()):
    """The day's peak's own choice, the same rule on the error of the day's highest hour. `pk`: the peak table (`peaks`) of
    the days every candidate and every name in `extra` hold; the days before the operator's first are added from the
    candidates alone. A day with too little history takes the hourly forecast's method of that day (`hourly`, the walk of
    `choose_walk`). Returns (the method for `target`, the walk); the caller sets `erw` with `take_peak`."""
    target = pd.Timestamp(target)
    parts = [pk] if len(pk) else []
    firsts = [d for d in (first_held(hr, e) for e in extra) if d is not None]
    early = hr[hr["day"] < max(firsts)] if firsts else (hr if extra else hr.iloc[0:0])
    if len(early):
        pe = peaks(early, candidates)
        if len(pe):
            parts.insert(0, pe[~pe["day"].isin(pk["day"])] if len(pk) else pe)
    if parts:
        b = pd.concat(parts, ignore_index=True)
        b = b[b["actual"] > 0]
        e = pd.DataFrame({m: (b[m] - b["actual"]).abs().to_numpy() for m in candidates}, index=pd.DatetimeIndex(b["day"])).sort_index()
    else:
        e = pd.DataFrame({m: [] for m in candidates}, index=pd.DatetimeIndex([]))
    e["n"] = 1
    w = walk_choice(e, list(hourly.index) + [target], candidates, lag, default=hourly["method"], nd=1)
    return w.loc[target, "method"], w


def take_peak(pk, w, candidates):
    """Set a peak table's `erw` and `erw_hour` to each day's method of the walk `w`."""
    m = pk["day"].map(w["method"])
    for suf in ("", "_hour"):
        pk["erw" + suf] = np.select([m == c for c in candidates], [pk[c + suf] for c in candidates], default=0 if suf else np.nan)


RUNS_COLUMNS = ["first_day", "last_day", "method", "by"]


def method_runs(w, days):
    """The walk as runs: [[first_day, last_day, method, by]] over `days`, in order, each run the days that follow one
    another in `days` with the same method chosen the same way."""
    out = []
    for d in sorted(set(pd.DatetimeIndex(days))):
        s, m, by = d.strftime("%Y-%m-%d"), w.loc[d, "method"], w.loc[d, "by"]
        if out and out[-1][2] == m and out[-1][3] == by:
            out[-1][1] = s
        else:
            out.append([s, s, m, by])
    return out


def cuts(hr, events, top_n=10, choice_days=CHOICE_DAYS, spike_q=None):
    """[(cut, key, mask)] over the hourly frame: all, last_2_years, month, hour (over the last two years), top10,
    event, and spike (a price: the hours above the series' own spike_q quantile over the whole backtest)."""
    out = [("all", "", np.ones(len(hr), dtype=bool))]
    last = hr["day"].max()
    recent = (hr["day"] > last - pd.Timedelta(days=choice_days)).to_numpy()
    out.append(("last_2_years", "", recent))
    months = hr["day"].dt.strftime("%Y-%m").to_numpy()
    for mo in sorted(set(months)):
        out.append(("month", mo, months == mo))
    hours = hr["hour"].to_numpy()
    for h in range(24):
        out.append(("hour", str(h), recent & (hours == h)))
    peaks = hr.groupby("day")["actual"].max().dropna()
    top = set(peaks.sort_values(ascending=False).index[:top_n])
    out.append(("top10", "", hr["day"].isin(top).to_numpy()))
    for eid, (a, b) in events.items():
        m = ((hr["day"] >= pd.Timestamp(a)) & (hr["day"] <= pd.Timestamp(b))).to_numpy()
        if m.any():
            out.append(("event", eid, m))
    if spike_q is not None:
        thr = hr["actual"].quantile(spike_q)
        out.append(("spike", "", (hr["actual"] > thr).to_numpy()))
    return out


FILING_TOLERANCE_PCT = 5.0
FILING_SHIFTS = (-1, 0, 1)


def filing_check(hr, days=CHOICE_DAYS):
    """The operator's day-ahead forecast as filed on Form EIA-930, tested against the demand it forecasts (chain 730,
    part F; method note section 18). For each month of the place's local days: the hours where both are held and the
    demand is above zero, and the filed forecast's sum as a percent of the demand's sum over those hours; a month whose
    percent is more than FILING_TOLERANCE_PCT from 100 is flagged (a level that far off in a whole month is a footprint
    or filing break, not a forecaster's error). And the filed forecast's MAPE over the last `days` days with its hours
    moved by k (k = -1, 0, 1: k = 1 compares the forecast stamped an hour earlier with each hour's demand).
    Judges the comparator only: no forecast of the ERW reads it, and the choice of method does not."""
    x = hr[(hr["actual"] > 0) & hr["operator"].notna()]
    if not len(x):
        return None
    mo = x["day"].dt.strftime("%Y-%m")
    months = []
    for m, g in x.groupby(mo):
        ratio = float(g["operator"].sum() / g["actual"].sum() * 100)
        months.append([m, int(len(g)), round(ratio, 1), bool(abs(ratio - 100) > FILING_TOLERANCE_PCT)])
    last = hr["day"].max()
    r = hr[hr["day"] > last - pd.Timedelta(days=days)]
    a = pd.Series(r["actual"].to_numpy(float), index=pd.DatetimeIndex(r["ts"]))
    o = pd.Series(hr["operator"].to_numpy(float), index=pd.DatetimeIndex(hr["ts"]))
    shift = {}
    for k in FILING_SHIFTS:
        f = o.shift(k, freq="h").reindex(a.index)
        ok = (a > 0) & f.notna()
        shift[str(k)] = round(float(((f[ok] - a[ok]).abs() / a[ok]).mean() * 100), 3) if ok.any() else None
    held = {k: v for k, v in shift.items() if v is not None}
    best = int(min(held, key=held.get)) if held else None
    return {"tolerance_pct": FILING_TOLERANCE_PCT, "months_columns": ["month", "hours", "operator_pct_of_demand", "flagged"],
            "months": months, "months_flagged": sum(1 for m in months if m[3]), "months_held": len(months),
            "shift_mape_last_2_years": shift, "best_shift_hours": best}


def sound_months(check):
    """The months of a filing check that are not flagged (an empty set when there is no check)."""
    return set() if not check else {m[0] for m in check["months"] if not m[3]}


def rows(place, series, hr, methods, events, mape_floor=None, spike_q=None, sound=None):
    """The score rows of one place and series: hr holds `actual`, each method's column and `erw`. `sound`: the months
    whose operator filing passes the filing check; given, two more cuts are scored on their hours, operator_sound
    (all of them) and operator_sound_last_2_years (those of the last two years)."""
    c = common(hr, methods).reset_index(drop=True)
    out = []
    cs = cuts(c, events, spike_q=spike_q)
    if sound is not None:
        ok = c["day"].dt.strftime("%Y-%m").isin(sorted(sound)).to_numpy()
        recent = (c["day"] > c["day"].max() - pd.Timedelta(days=CHOICE_DAYS)).to_numpy()
        cs += [("operator_sound", "", ok), ("operator_sound_last_2_years", "", ok & recent)]
    for cut, key, mask in cs:
        x = c[mask]
        for m in methods:
            n, mae, mape = metric(x, m, mape_floor)
            out.append([place, series, m, cut, key, n, mae, mape, None])
    return out


def held_rows(place, series, methods, reason):
    """A held series' rows: present, every number null, the reason given."""
    return [[place, series, m, "all", "", None, None, None, reason] for m in methods]


def summary(hr, methods, days=None, mape_floor=None, also=()):
    """{first_day, last_day, hours, mae: {m}, mape: {m}} over the common hours (the last `days` days when given). `also`:
    more methods that must be held for an hour to count (the score file's set), reported or not."""
    x = hr
    if days is not None and len(hr):
        x = hr[hr["day"] > hr["day"].max() - pd.Timedelta(days=days)]
    c = common(x, list(methods) + [m for m in also if m not in methods])
    out = {"first_day": c["day"].min().strftime("%Y-%m-%d") if len(c) else None,
           "last_day": c["day"].max().strftime("%Y-%m-%d") if len(c) else None,
           "hours": int(len(c)), "mae": {}, "mape": {}}
    for m in methods:
        _, mae, mape = metric(c, m, mape_floor)
        out["mae"][m] = mae
        out["mape"][m] = mape
    return out


def coverage(hr, m, days=CHOICE_DAYS):
    """The share of the last `days` days' hours (percent) whose actual fell inside method m's band."""
    last = hr["day"].max()
    x = hr[(hr["day"] > last - pd.Timedelta(days=days))].dropna(subset=["actual", m + "_lo", m + "_hi"])
    if not len(x):
        return None
    inside = (x["actual"] >= x[m + "_lo"]) & (x["actual"] <= x[m + "_hi"])
    return round(float(inside.mean() * 100), 1)


def coverage_detail(hr, m, days=CHOICE_DAYS):
    """The share of past hours inside method m's band, in detail (chain 730, part F, the last item of Samuel's order of
    27 November 2026): over the last `days` days, the share inside, below the low end and above the high end (percent);
    the share inside by the place's local hour; and by month (every month of those days). The band's nominal share is
    80 percent, 10 below and 10 above."""
    last = hr["day"].max()
    x = hr[(hr["day"] > last - pd.Timedelta(days=days))].dropna(subset=["actual", m + "_lo", m + "_hi"])
    if not len(x):
        return None
    below = x["actual"] < x[m + "_lo"]
    above = x["actual"] > x[m + "_hi"]
    inside = ~below & ~above
    by_hour = inside.groupby(x["hour"]).mean().reindex(range(24))
    by_month = inside.groupby(x["day"].dt.strftime("%Y-%m")).agg(["mean", "size"])
    return {"nominal_pct": 80.0, "hours": int(len(x)), "inside_pct": round(float(inside.mean() * 100), 1),
            "below_pct": round(float(below.mean() * 100), 1), "above_pct": round(float(above.mean() * 100), 1),
            "by_local_hour_inside_pct": [None if not np.isfinite(v) else round(float(v * 100), 1) for v in by_hour.to_numpy()],
            "by_month_columns": ["month", "hours", "inside_pct"],
            "by_month": [[k, int(r["size"]), round(float(r["mean"] * 100), 1)] for k, r in by_month.iterrows()]}


def peaks(hr, methods):
    """One row a local day whose every hour is held by the actual and every method: the day's actual peak (MW and
    local hour) and each method's forecast peak (the highest of its hourly forecasts, and the hour of it)."""
    c = common(hr, methods)
    full = c.groupby("day")["hour"].transform("size") == hr.groupby("day")["hour"].transform("size").reindex(c.index)
    c = c[full.to_numpy()]
    rows = []
    for day, g in c.groupby("day"):
        r = {"day": day, "actual": float(g["actual"].max()), "actual_hour": int(g.loc[g["actual"].idxmax(), "hour"])}
        for m in methods:
            r[m] = float(g[m].max())
            r[m + "_hour"] = int(g.loc[g[m].idxmax(), "hour"])
        rows.append(r)
    return pd.DataFrame(rows)


def peak_summary(pk, methods, days=None):
    """{days, first_day, last_day, by method: {mae (MW), mape (percent), hour_exact_pct, hour_within_1_pct}} over the
    peak table (the last `days` days when given)."""
    x = pk
    if days is not None and len(pk):
        x = pk[pk["day"] > pk["day"].max() - pd.Timedelta(days=days)]
    out = {"days": int(len(x)), "first_day": x["day"].min().strftime("%Y-%m-%d") if len(x) else None,
           "last_day": x["day"].max().strftime("%Y-%m-%d") if len(x) else None, "methods": {}}
    for m in methods:
        if not len(x):
            out["methods"][m] = None
            continue
        e = (x[m] - x["actual"]).abs()
        dh = (x[m + "_hour"] - x["actual_hour"]).abs()
        out["methods"][m] = {"mae": round(float(e.mean()), 1), "mape": round(float((e / x["actual"]).mean() * 100), 3),
                             "hour_exact_pct": round(float((dh == 0).mean() * 100), 1), "hour_within_1_pct": round(float((dh <= 1).mean() * 100), 1)}
    return out
