#!/usr/bin/env python3
"""D3, part 5: each draft of the latest day recomputed from its table, by the rule as the code states it.

Reads only:
  C:/Users/Shared/Documents/erw/runs/scanner/<latest>/drafts.json and scan_summary.json
  C:/Users/Shared/Documents/erw/warehouse/output/<table>.csv   (in chunks, the series' rows only)
  C:/Users/Shared/Documents/erw/warehouse/config/scanner.yaml  (the thresholds)
Nothing of findings_scanner.py is imported (the module can load drafts into the review list). COPIED from it, as
written in C:/Users/Shared/Documents/erw/warehouse/analysis/findings/findings_scanner.py (identical to the worktree's
copy by fc): grain_of, first_match, robust_sigma, settle_days, period_end, settled, history_of, rule_record,
weekly_changes, rule_weekly; and the steps of read_series for one series (day sums, the unit and source guards).
One difference in the read, on purpose: the scanner reads with pandas comment="#"; this script counts the header's
"#" lines and passes skiprows (RULES.md). It counts the data lines that hold "#", which the scanner's read would cut.
A held grid's series (ISO-NE, MISO, NYISO, SPP) is not recomputed here and no figure of it is printed.
"""
import datetime as dt
import json
import os
import re
import sys

import numpy as np
import pandas as pd
import yaml

BASE = "C:/Users/Shared/Documents/erw/runs/scanner"
OUT_DIR = "C:/Users/Shared/Documents/erw/warehouse/output"
CONFIG = "C:/Users/Shared/Documents/erw/warehouse/config/scanner.yaml"
D = "datetime64[D]"
PROJECTION_FLAGS = (("x_projected", "projected"), ("x_kind", "forecast"), ("x_history", "projection"))
HELD_GRID = re.compile(r"(?i)^(isone|iso-ne|iso_ne|nyiso|miso|spp)(:|$)|eia930:(MISO|SWPP|NYIS|ISNE)\b|\biso:(isone|nyiso|miso|spp)\b")


# ------------------------------------------------------------------------------------------- copied, unchanged in logic
def grain_of(freq):
    f = (freq or "").upper()
    if f.startswith("PT"):
        return "daily", True
    return {"P1D": "daily", "P1W": "weekly", "P7D": "weekly", "P1M": "monthly", "P1Y": "yearly"}.get(f), False


def first_match(patterns, name):
    for pat, val in (patterns or {}).items():
        if re.search(pat, name):
            return val
    return None


def robust_sigma(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if not len(x):
        return 0.0
    s = 1.4826 * float(np.median(np.abs(x - np.median(x))))
    return s if s > 0 else float(np.std(x))


def settle_days(cfg, table):
    v = first_match(cfg.get("settle_days"), table)
    return int(v if v is not None else cfg["settle_days_default"])


def period_end(days, grain):
    if grain == "monthly":
        return (days.astype("datetime64[M]") + np.timedelta64(1, "M")).astype(D) - np.timedelta64(1, "D")
    if grain == "yearly":
        return (days.astype("datetime64[Y]") + np.timedelta64(1, "Y")).astype(D) - np.timedelta64(1, "D")
    return days


def settled(s, cfg, scan_date):
    last_ok = np.datetime64(scan_date, "D") - np.timedelta64(settle_days(cfg, s.table), "D")
    n = int(np.searchsorted(period_end(s.days, s.grain), last_ok, side="right"))
    if n < 3:
        return n, None
    first_fresh = np.datetime64(scan_date, "D") - np.timedelta64(int(cfg["fresh_days"][s.grain]), "D")
    i = int(np.searchsorted(period_end(s.days[:n], s.grain), first_fresh, side="left"))
    return n, (i if i < n else None)


def history_of(days, n=None):
    days = days if n is None else days[:n]
    return {"first": str(days[0]), "last": str(days[-1]), "points": int(len(days)),
            "years": round(float((days[-1] - days[0]).astype(int)) / 365.25, 2)}


def out_flag(s, rule, i, value, strength, threshold_value, compared, direction, history):
    """The fields of base_flag that this script compares (the id, the label and the words are not rebuilt)."""
    return {"rule": rule, "date": str(s.days[i]), "value": float(value), "direction": direction, "threshold_value": threshold_value,
            "compared": compared, "history": history, "strength": round(float(strength), 4)}


def rule_record(s, cfg, scan_date, n, f):
    if f < cfg["record_min_points"][s.grain]:
        return []
    prior, new = s.v[:f], s.v[f:n]
    sigma = robust_sigma(prior)
    if sigma <= 0:
        return []
    out = []
    for direction, old, j in (("high", prior.max(), int(np.argmax(new))), ("low", prior.min(), int(np.argmin(new)))):
        val = new[j]
        beats = val > old if direction == "high" else val < old
        if not beats:
            continue
        since = int(np.argmax(prior == old))
        stood = f + j - since
        margin = abs(val - old) / sigma
        if stood < cfg["record_stood_points"][s.grain] or margin < cfg["record_min_margin_sigmas"]:
            continue
        cmp_ = {"old_record": float(old), "old_record_date": str(s.days[since]), "stood_points": int(stood), "margin": float(val - old),
                "margin_sigmas": round(float(margin), 4), "sigma": float(sigma)}
        between = new[:j]
        if between.size:
            k = int(np.argmax(between) if direction == "high" else np.argmin(between))
            if (between[k] > old) if direction == "high" else (between[k] < old):
                cmp_.update({"held_record": float(old), "held_record_date": str(s.days[since]), "old_record": float(between[k]),
                             "old_record_date": str(s.days[f + k]), "margin": float(val - between[k]),
                             "margin_sigmas": round(float(abs(val - between[k]) / sigma), 4)})
                margin = abs(val - between[k]) / sigma
        out.append(out_flag(s, "record", f + j, val, margin, float(old), cmp_, direction, history_of(s.days, f)))
    return out


def weekly_changes(days, v, min_days):
    idx = pd.date_range(str(days[0]), str(days[-1]), freq="D")
    x = pd.Series(v, index=pd.to_datetime(days.astype(str))).reindex(idx)
    m = x.rolling(7, min_periods=min_days).mean()
    return idx.to_numpy().astype(D), (m - m.shift(7)).to_numpy(float)


def rule_weekly(s, cfg, scan_date, n, f):
    if s.grain == "daily":
        cal, c = weekly_changes(s.days[:n], s.v[:n], int(cfg["weekly_min_days"]))
        gap = 14
    elif s.grain == "weekly":
        cal, c = s.days[1:n], np.where(np.diff(s.days[:n]).astype(int) <= 8, np.diff(s.v[:n]), np.nan)
        gap = 7
    else:
        return []
    if not len(c) or np.isnan(c[-1]) or cal[-1] != s.days[n - 1]:
        return []
    t, now = cal[-1], float(c[-1])
    a = t - np.timedelta64(int(round(365.25 * cfg["weekly_range_years"])), "D")
    b = t - np.timedelta64(gap, "D")
    m = (cal >= a) & (cal <= b) & ~np.isnan(c)
    hist, hdays = c[m], cal[m]
    if not len(hist) or (t - hdays[0]).astype(int) < 365.25 * cfg["weekly_min_years"] or len(hist) < (300 if s.grain == "daily" else 100):
        return []
    lo, hi = float(hist.min()), float(hist.max())
    width = hi - lo
    if width <= 0:
        return []
    excess = now - hi if now > hi else (lo - now if now < lo else 0.0)
    if excess < cfg["weekly_min_excess_share"] * width:
        return []
    direction = "high" if now > hi else "low"
    sigma = robust_sigma(hist) or 1.0
    i = n - 1
    week_now = float(np.mean(s.v[max(0, i - 6):i + 1])) if s.grain == "daily" else float(s.v[i])
    cmp_ = {"change": now, "range_low": lo, "range_high": hi, "range_low_date": str(hdays[int(np.argmin(hist))]), "range_high_date": str(hdays[int(np.argmax(hist))]),
            "range_points": int(len(hist)), "range_first": str(hdays[0]), "week_mean": week_now, "week_before_mean": week_now - now}
    fl = out_flag(s, "weekly", i, now, excess / sigma, hi if direction == "high" else lo, cmp_, direction, history_of(hdays))
    fl["_extra"] = {"excess": excess, "width": width, "min_excess": cfg["weekly_min_excess_share"] * width, "sigma_of_changes": sigma,
                    "hist_zero_share": float(np.mean(hist == 0))}
    return [fl]


# ------------------------------------------------------------------------------------------- the read of one series
class S:
    pass


def header_lines(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if ln.startswith("#"):
                n += 1
            else:
                return n, ln.rstrip("\r\n").split(",")
    return n, []


def hash_lines(path, n_hdr, entity):
    """Data lines that hold '#', in the whole table and among the lines that begin with the series' entity."""
    total = mine = rows = 0
    pre = entity + ","
    with open(path, encoding="utf-8") as f:
        for i, ln in enumerate(f):
            if i <= n_hdr:
                continue
            rows += 1
            if "#" in ln:
                total += 1
                if ln.startswith(pre):
                    mine += 1
    return rows, total, mine


def read_one(table, sel, cfg):
    """The series named by `sel` (the flag's 'series' dict) as the scanner's read_series builds it; and what was read."""
    path = os.path.join(OUT_DIR, table + ".csv")
    n_hdr, cols = header_lines(path)
    key = [c for c in cfg["key_columns"] + cfg["key_extra_columns"] if c in cols]
    assert sorted(key) == sorted(sel), (key, list(sel))
    use = key + ["ts_utc", "value"] + [c for c in ("unit", "source", "geo") if c in cols and c not in key]
    flags = [(c, v) for c, v in PROJECTION_FLAGS if c in cols and c not in use]
    use += [c for c, _ in flags]
    parts = []
    n_rows = 0
    for ch in pd.read_csv(path, skiprows=n_hdr, dtype=str, usecols=use, chunksize=200000, keep_default_na=False):
        n_rows += len(ch)
        m = pd.Series(True, index=ch.index)
        for c in key:
            m &= ch[c] == sel[c]
        if m.any():
            parts.append(ch[m].copy())
    info = {"header_lines": n_hdr, "data_rows_read": n_rows, "key": key}
    if not parts:
        return None, info
    r = pd.concat(parts, ignore_index=True)
    info["series_rows"] = len(r)
    for c, v in flags:
        proj = r[c].astype(str).str.strip().str.lower() == v
        info["projected_rows"] = info.get("projected_rows", 0) + int(proj.sum())
        r = r[~proj]
    r["value"] = pd.to_numeric(r["value"], errors="coerce")
    bad = int((r["value"].isna() | (r["ts_utc"].str.len() < 10)).sum())
    info["rows_without_a_number_or_a_date"] = bad
    r = r[r["value"].notna() & (r["ts_utc"].str.len() >= 10)]
    r = r.assign(day=r["ts_utc"].str.slice(0, 10))
    g = r.groupby("day", sort=False)["value"].agg(["sum", "count", "min", "max"]).reset_index()
    units = sorted(r["unit"].unique()) if "unit" in r else [""]
    info["units"] = units
    src, changed = "", None
    if "source" in r:
        sg = r.groupby("source", sort=False)["day"].min().reset_index().sort_values("day")
        src, changed = sg["source"].iloc[-1], (sg["day"].iloc[-1] if len(sg) > 1 else None)
        info["sources"] = list(sg["source"])
    info["geo"] = sorted(r["geo"].unique()) if "geo" in r else []
    grain, sub = grain_of(sel.get("freq"))
    info["grain"], info["sub_daily"] = grain, sub
    if grain is None:
        info["stop"] = "no grain from freq (the scanner would take it from the spacing; not copied here)"
        return None, info
    if cfg.get("skip_on_unit_change", True) and len(units) > 1:
        info["stop"] = "unit change: not scanned"
        return None, info
    g = g.sort_values("day")
    cnt = g["count"].to_numpy()
    if sub:
        g = g[cnt >= cfg["partial_day_min_share"] * np.median(cnt)]
    elif cnt.max() > 1:
        info["stop"] = "two values on one day: the key does not name one series"
        return None, info
    note = ""
    if changed and cfg.get("history_from_last_source_change", True):
        g = g[g["day"] >= changed]
        note = f"history from {changed}, when the source became {src}"
    info["note"] = note
    s = S()
    s.table, s.key = table, sel
    s.days = g["day"].to_numpy().astype(D)
    s.v = (g["sum"] / g["count"]).to_numpy(float)
    s.lo, s.hi = g["min"].to_numpy(float), g["max"].to_numpy(float)
    s.unit, s.grain, s.sub, s.source = (units[0] if units else ""), grain, sub, src
    info["points"] = len(s.days)
    return s, info


def same(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str):
        return a == b
    return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(a)), abs(float(b)))


def compare(mine, stored):
    """[differences] between my recomputed flag and the stored one (the fields a card's numbers come from)."""
    diffs = []
    for k, a, b in (("date", mine["date"], stored["date"]), ("value", mine["value"], stored["value"]), ("direction", mine["direction"], stored["direction"]),
                    ("threshold.value", mine["threshold_value"], stored["threshold"]["value"]), ("strength", mine["strength"], stored["strength"])):
        if not same(a, b):
            diffs.append(f"{k}: mine {a!r}, stored {b!r}")
    for k in sorted(set(mine["compared"]) | set(stored["compared"])):
        a, b = mine["compared"].get(k, "(absent)"), stored["compared"].get(k, "(absent)")
        if not same(a, b):
            diffs.append(f"compared.{k}: mine {a!r}, stored {b!r}")
    for k in ("first", "last", "points", "years"):
        if not same(mine["history"][k], stored["history"][k]):
            diffs.append(f"history.{k}: mine {mine['history'][k]!r}, stored {stored['history'][k]!r}")
    return diffs


def main():
    with open(CONFIG, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    latest = days[-1]
    with open(os.path.join(BASE, latest, "drafts.json"), encoding="utf-8") as f:
        drafts = json.load(f)
    with open(os.path.join(BASE, latest, "scan_summary.json"), encoding="utf-8") as f:
        sm = json.load(f)
    print(f"scan of {latest}: computed_at {sm['computed_at']}, scanner version {sm['scanner_version']}; thresholds from {CONFIG} (version {cfg['version']})")
    print(f"fresh_days {cfg['fresh_days']}; settle_days_default {cfg['settle_days_default']}; record_min_points {cfg['record_min_points']}; record_stood_points {cfg['record_stood_points']}; "
          f"record_min_margin_sigmas {cfg['record_min_margin_sigmas']}; weekly: range {cfg['weekly_range_years']} years, min {cfg['weekly_min_years']} years, min days {cfg['weekly_min_days']}, excess share {cfg['weekly_min_excess_share']}")
    verdicts = []
    for i, d in enumerate(drafts, 1):
        fl = d["flag"]
        table, sel = d["table_name"], fl["series"]
        print("=" * 110)
        print(f"draft {i}: {d['id']}   rule {d['rule']}   table {table}")
        print(f"  series: {fl['series_key']}")
        if any(HELD_GRID.search(str(v)) for v in sel.values()) or re.search(r"(^|_)(isone|nyiso|miso|spp)(_|$)", table):
            print("  HELD GRID: not recomputed here, no figure printed")
            verdicts.append((i, d["id"], "held grid"))
            continue
        path = os.path.join(OUT_DIR, table + ".csv")
        if not os.path.exists(path):
            print("  the table is not in warehouse/output: not recomputed")
            verdicts.append((i, d["id"], "table not on disk"))
            continue
        mt = dt.datetime.fromtimestamp(os.path.getmtime(path), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"  table file: {os.path.getsize(path)} bytes, last written {mt} (the scan was computed {sm['computed_at']}: the file is {'NEWER than' if mt > sm['computed_at'] else 'older than'} the scan)")
        s, info = read_one(table, sel, cfg)
        rows, hash_total, hash_mine = hash_lines(path, info["header_lines"], sel["entity"])
        print(f"  read: {info['header_lines']} header lines skipped by count; {info['data_rows_read']} data rows read in chunks ({rows} data lines counted as text); key columns {info['key']}")
        print(f"  data lines holding '#': {hash_total} in the table, {hash_mine} among the lines of this entity (the scanner's comment='#' read would cut those)")
        if s is None:
            print(f"  NOT BUILT: {info.get('stop', 'no row of the series in the table')}")
            verdicts.append((i, d["id"], "differs: the series could not be built: " + info.get("stop", "no row")))
            continue
        print(f"  series rows {info['series_rows']}; rows without a number or a date {info['rows_without_a_number_or_a_date']}; projected rows {info.get('projected_rows', 0)}; units {info['units']}; sources {info.get('sources')}; "
              f"geo {info['geo']}; grain {info['grain']}; note {info['note']!r}")
        print(f"  points {info['points']}, {s.days[0]} to {s.days[-1]}")
        n, f = settled(s, cfg, latest)
        print(f"  settled(): n = {n} (points whose period ended by {np.datetime64(latest, 'D') - np.timedelta64(settle_days(cfg, table), 'D')}), first fresh index f = {f}"
              + (f" (fresh points: {[(str(s.days[k]), float(s.v[k])) for k in range(f, n)]})" if f is not None and n - f <= 12 else (f" ({n - f} fresh points, {s.days[f]} to {s.days[n - 1]})" if f is not None else "")))
        if f is None or f < 2 or len(np.unique(s.v[:n])) < cfg["min_distinct_values"]:
            print("  the scanner's scan_series would not scan this series today (stale, too short or too few distinct values)")
            verdicts.append((i, d["id"], "differs: not scanned on today's table"))
            continue
        rule = {"record": rule_record, "weekly": rule_weekly}.get(d["rule"])
        if rule is None:
            print(f"  rule {d['rule']}: not copied into this script")
            verdicts.append((i, d["id"], "rule not copied"))
            continue
        got = rule(s, cfg, latest, n, f)
        mine = next((g for g in got if g["direction"] == fl["direction"]), None)
        print(f"  the copied {rule.__name__} returns {len(got)} flag(s): {[(g['direction'], g['date']) for g in got]}")
        if mine is None:
            print(f"  DIFFERS: no flag of direction {fl['direction']} from today's table; stored value {fl['value']!r} on {fl['date']}")
            verdicts.append((i, d["id"], "differs: the rule raises no such flag on today's table"))
            continue
        print(f"  stored:     value {fl['value']!r} {fl['unit']} on {fl['date']}, direction {fl['direction']}, threshold {fl['threshold']['value']!r}, strength {fl['strength']}")
        print(f"              compared {json.dumps(fl['compared'])}")
        print(f"              history {json.dumps(fl['history'])}")
        print(f"  recomputed: value {mine['value']!r} on {mine['date']}, direction {mine['direction']}, threshold {mine['threshold_value']!r}, strength {mine['strength']}")
        print(f"              compared {json.dumps(mine['compared'])}")
        print(f"              history {json.dumps(mine['history'])}")
        diffs = compare(mine, fl)
        if diffs:
            print("  DIFFERS:")
            for x in diffs:
                print("    " + x)
            verdicts.append((i, d["id"], "differs: " + "; ".join(diffs)))
        else:
            print("  REPRODUCED: the date, the value, the direction, the threshold, the strength, every 'compared' field and the history are the stored ones (floats to 1e-9 relative)")
            verdicts.append((i, d["id"], "reproduced"))
        # what the rule compared, in the series' own numbers (stated, not judged)
        prior = s.v[:f]
        if d["rule"] == "record":
            med = float(np.median(prior))
            mad = float(np.median(np.abs(prior - med)))
            print(f"  the comparison the rule makes: the fresh window's {'highest' if fl['direction'] == 'high' else 'lowest'} value {mine['value']!r} against the {'highest' if fl['direction'] == 'high' else 'lowest'} of the {f} points before it, "
                  f"{mine['threshold_value']!r} (on {mine['compared'].get('held_record_date', mine['compared']['old_record_date'])}); margin over robust sigma: |{mine['compared']['margin']!r}| / {mine['compared']['sigma']!r} = {mine['compared']['margin_sigmas']}, asked {cfg['record_min_margin_sigmas']}")
            print(f"  the {f} points before the fresh window: median {med!r}, median absolute deviation {mad!r} (robust sigma = 1.4826 x MAD = {1.4826 * mad!r}), min {float(prior.min())!r}, max {float(prior.max())!r}, "
                  f"values equal to zero {int((prior == 0).sum())}, below zero {int((prior < 0).sum())}, distinct values {len(np.unique(prior))}")
            cal = pd.period_range(str(s.days[0])[:7], str(s.days[n - 1])[:7], freq="M")
            print(f"  months from the first point to the last settled one: {len(cal)}; months held: {n}; months with no row: {len(cal) - n}")
            print(f"  the last 8 settled points: {[(str(s.days[k])[:7], float(s.v[k])) for k in range(max(0, n - 8), n)]}")
            uniq, c_ = np.unique(prior, return_counts=True)
            if len(uniq) <= 12:
                print(f"  every value of the history and how often: {[(float(u), int(c)) for u, c in zip(uniq, c_)]}")
        else:
            x = mine["_extra"]
            i_ = n - 1
            print(f"  the comparison the rule makes: mean of the 7 days to {s.days[i_]} ({mine['compared']['week_mean']!r}) minus the mean of the 7 days before ({mine['compared']['week_before_mean']!r}) = {mine['value']!r}; "
                  f"the range of such changes from {mine['compared']['range_first']} to 14 days before: {mine['compared']['range_low']!r} to {mine['compared']['range_high']!r} ({mine['compared']['range_points']} changes)")
            print(f"  past the range's end by {x['excess']!r}; asked: at least {cfg['weekly_min_excess_share']} of the width {x['width']!r} = {x['min_excess']!r}; robust sigma of the changes {x['sigma_of_changes']!r} (strength = excess / sigma); "
                  f"share of the range's changes equal to zero {x['hist_zero_share']:.4f}")
            print(f"  the newest 14 settled days: {[(str(s.days[k]), float(s.v[k])) for k in range(max(0, n - 14), n)]}")
            last5y = s.v[:n][s.days[:n] >= (s.days[n - 1] - np.timedelta64(int(round(365.25 * 5)), 'D'))]
            print(f"  daily values of the last 5 years ({len(last5y)} days): equal to zero on {int((last5y == 0).sum())}, above zero on {int((last5y > 0).sum())}, max {float(last5y.max())!r}")
    print()
    print("verdicts:")
    for v in verdicts:
        print(f"  draft {v[0]} {v[1]}: {v[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
