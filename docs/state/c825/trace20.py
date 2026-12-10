"""Chain 825, part C: twenty figures opened at random, each to its origin (table, publisher, license, read date, row).

From the three reports (their latest assembled states) and the five research answers (site/data/research/answers.json).
Each report gives 3 figures: 2 chart values of an ERW series and 1 figure of a Fact sentence after its first (a figure
from a web page). Each answer gives 2 figures (q1 3, q2 3: eleven in all) from its rows. random.Random(825). Each
figure is opened by reading the warehouse table itself (the corrected copy in runs/c825/tables/ where the run read one)
and finding the row: its line number, its value, its retrieved_at, its source_url. A web figure is opened to its page:
the address, the read day, and whether a passage the run cited holds the figure. Read only.

    python runs/c825/trace20.py NUCLEAR_STATE DATACENTER_STATE STORAGE_STATE > runs/c825/trace20.md
"""
import csv
import datetime as dt
import json
import os
import random
import re
import sys
from zoneinfo import ZoneInfo

IN = "C:/Users/Shared/Documents/erw/warehouse/output"
OVER = "C:/Users/Shared/Documents/erw-w2/runs/c825/tables"
META = "C:/Users/Shared/Documents/erw-w2/warehouse/metadata"
ANSWERS = "C:/Users/Shared/Documents/erw-w2/site/data/research/answers.json"
rng = random.Random(825)


def table_path(t):
    p = os.path.join(OVER, t + ".csv")
    return (p, "corrected copy in runs/c825/tables (its fix waits as a row for window 1)") if os.path.exists(p) else (os.path.join(IN, t + ".csv"), "warehouse/output")


sys.path.insert(0, "C:/Users/Shared/Documents/erw-w2/warehouse/analysis/research")
import research_common as common  # noqa: E402  the research engine's own reading of the license register, coverage and license_status


def publishers(t):
    return common.publishers(t)


def license_of(t):
    held = common.held_publishers(t)
    return common.license_of(t) + (f" (held: {', '.join(sorted(held))}; their rows are never read)" if held else "")


def header_retrieved(path):
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("#"):
                break
            m = re.search(r"Retrieved:?\s*(\S+)", ln)
            if m:
                return m.group(1)
    return ""


def find_rows(t, want, limit=6):
    """The table's lines (1-based, counting comment lines) whose fields equal `want` (a prefix match on ts_utc)."""
    path, where = table_path(t)
    out = []
    with open(path, encoding="utf-8", newline="") as f:
        n, header = 0, None
        for ln in f:
            n += 1
            if ln.startswith("#"):
                continue
            row = next(csv.reader([ln]))
            if header is None:
                header = row
                continue
            r = dict(zip(header, row))
            if all((r.get(k, "").startswith(v) if k == "ts_utc" else r.get(k, "") == v) for k, v in want.items()):
                out.append((n, r))
                if len(out) >= limit:
                    break
    return path, where, out


def opened(t, want, shown, unit=""):
    path, where, rows = find_rows(t, want)
    lines = [f"table `{t}` ({where}); publisher {publishers(t)}; license {license_of(t)}"]
    if not rows:
        return lines + [f"**not opened**: no row with {want}"], False
    n, r = rows[0]
    val = r.get("value", "")
    same = abs(float(val) - float(shown)) <= max(0.0051, abs(float(shown)) * 1e-6) if val not in ("", None) else False
    lines.append(f"row: line {n}, {r.get('entity')} | {r.get('variable')} | {r.get('ts_utc')} | value {val} {r.get('unit', unit)}; "
                 f"read {r.get('retrieved_at') or header_retrieved(path) or 'not stated'}; from {r.get('source_url') or r.get('source') or 'not stated'}")
    lines.append(f"shown {shown}: {'EQUAL to the row' if same else 'DIFFERENT from the row'}")
    return lines, same


def report_figures(state_path):
    s = json.load(open(state_path, encoding="utf-8"))
    rep = s["report"]
    charts, texts = [], []
    for t in rep["trends"]:
        se = t.get("series")
        if se and se.get("source") == "ERW":
            for p, v in t["table"]["rows"]:
                charts.append((t["n"], se, p, v))
        sents = re.split(r"(?<=[.])\s+(?=[A-Z])", t["fact"]["text"] if isinstance(t["fact"], dict) else str(t["fact"]))
        for sent in sents[1:]:
            # a sentence the code wrote from the series ("1% below its highest value of 9,062 MW") is the series', not a page's
            if se and se.get("source") == "ERW" and re.search(r"\b(?:its highest|its lowest|highest value|lowest value|in the series|that peak)\b", sent):
                continue
            for m in re.finditer(r"(?<![\w.,])(\d+(?:,\d{3})*(?:\.\d+)?)", sent):
                if not re.fullmatch(r"(19|20)\d\d", m.group(1)):
                    texts.append((t["n"], m.group(1), sent, t["fact"].get("sources", []) if isinstance(t["fact"], dict) else []))
    return s, rep, charts, texts


def open_chart(se, p, v):
    _, table, ent, var = (se["id"].split(":", 1)[0],) + tuple(se["id"].split(":", 1)[1].split("|"))
    if table == "nrc_license_actions":      # an event table: the figure is a count or a sum of its rows up to the year's end
        path, where = table_path(table)
        with open(path, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
        year = p[:4]
        up = [r for r in rows if r["event_type"] == "power_uprate" and r["status"] == "approved" and r["event_date"][:4] <= year]
        got = sum(float(r["x_uprate_mwt"] or 0) for r in up) if var == "approved_mwt_cumulative" else float(len(up))
        same = abs(got - float(v)) <= 0.051
        lines = [f"table `{table}` ({where}); publisher {publishers(table)}; license {license_of(table)}",
                 f"rows: the {len(up)} rows of {len(rows)} with event_type power_uprate, status approved and event_date in or before {year} (an event table: the figure "
                 f"is their {'sum of x_uprate_mwt' if var == 'approved_mwt_cumulative' else 'count'}); the first {up[0]['event_id']} ({up[0]['x_plant']}, {up[0]['event_date']}), "
                 f"the last {up[-1]['event_id']} ({up[-1]['x_plant']}, {up[-1]['event_date']}); read {max(r['retrieved_at'] for r in up)}; from {up[0]['source_url']}",
                 f"recomputed {got:,.1f} against the shown {v}: {'EQUAL' if same else 'DIFFERENT'}"]
        return lines, same
    return opened(table, {"entity": ent, "variable": var, "ts_utc": p[:10]}, v)


def open_text(s, fig, sent, ids):
    by_id = {x["id"]: x for x in s["report"]["sources"]}
    pages = {x.get("id"): x for x in s["sources"].values()} if isinstance(s.get("sources"), dict) else {}
    out, held = [], False
    for i in ids:
        src = by_id.get(i)
        if not src or src.get("kind") == "erw":
            continue
        page = pages.get(i) or {}
        cited = " ".join(page.get("cited") or []) if isinstance(page.get("cited"), list) else str(page.get("cited") or "")
        has = fig in cited or fig.replace(",", "") in cited.replace(",", "")
        held = held or has
        out.append(f"{i}: {src.get('title', '')[:80]} <{src.get('url')}>, read {src.get('retrieved')}; a cited passage holds {fig}: {'yes' if has else 'no'}")
    return ["a web page, not a table: no warehouse license applies; the figure is quoted with its link"] + (out or ["no web source cited"]), held


def main(paths):
    print("# Part C: twenty figures opened at random (chain 825, 10 December 2026)\n")
    print("Each figure is opened by reading the table itself and finding its row (line numbers count the comment lines), or, for a figure of a web page, the page and the passage the run cited. `random.Random(825)`; script `runs/c825/trace20.py`.\n")
    k, ok, notok = 0, 0, []
    for label, path in zip(("Nuclear restarts and uprates", "Datacenter time to power", "Storage where curtailment is rising"), paths):
        s, rep, charts, texts = report_figures(path)
        # two chart values and one figure of a page; a report with no figure of a page left gives three chart values
        picks = [("chart",) + c for c in rng.sample(charts, min(2 if texts else 3, len(charts)))] + [("text",) + t for t in rng.sample(texts, min(1, len(texts)))]
        for p in picks:
            k += 1
            if p[0] == "chart":
                _, n, se, period, v = p
                print(f"## {k}. {label} (run {s['run_id']}), trend {n}, chart value {v} for {period}\n")
                lines, same = open_chart(se, period, v)
            else:
                _, n, fig, sent, ids = p
                print(f"## {k}. {label} (run {s['run_id']}), trend {n}, {fig} in the sentence: \"{sent[:200]}\"\n")
                lines, same = open_text(s, fig, sent, ids)
            for ln in lines:
                print(f"- {ln}")
            print()
            if same is False:
                notok.append(k)
            else:
                ok += 1
    d = json.load(open(ANSWERS, encoding="utf-8"))
    cards = {c["id"]: c for c in d["cards"] if not c.get("refusal")}
    tz = ZoneInfo("America/Chicago")
    plan = [("premium_batteries_texas", 3), ("battery_half_revenue_texas", 3), ("curtailment_rise_grids", 2), ("large_loads_texas_peak_share", 2), ("flat_load_spread_grids", 1)]
    for cid, m in plan:
        c = cards[cid]
        for r in rng.sample(c["rows"], m):
            k += 1
            if cid == "premium_batteries_texas":
                col = rng.choice(["premium_usd_mwh", "battery_mw"])
                print(f"## {k}. Research: {c['title']}, {col} {r[col]} ({r['year']})\n")
                if col == "premium_usd_mwh":
                    lines, same = opened("ercot_peak_premium_annual", {"entity": "ercot:HB_BUSAVG", "variable": "peak_minus_midday_median", "ts_utc": str(r["year"])}, r[col])
                else:
                    lines, same = opened("storage_buildout_monthly", {"entity": "iso:ercot", "variable": "battery_operating_mw", "ts_utc": r["battery_month"]}, r[col])
            elif cid == "battery_half_revenue_texas":
                loc = dt.datetime.strptime(f"{r['day']} {r['local_hour_start']:02d}", "%Y-%m-%d %H").replace(tzinfo=tz)
                utc = loc.astimezone(dt.timezone.utc)
                print(f"## {k}. Research: {c['title']}, the hour's price {r['price_usd_mwh']} (rank {r['rank']}, {r['day']} {r['local_hour_start']}:00 Central)\n")
                path, where, rows = find_rows("ercot_all_hub_prices_history", {"market": "ercot_rtm", "node": "HB_BUSAVG", "ts_utc": utc.strftime("%Y-%m-%dT%H:")}, limit=8)
                vals = [float(x["value"]) for _, x in rows]
                mean = sum(vals) / len(vals) if vals else float("nan")
                same = bool(vals) and abs(mean - float(r["price_usd_mwh"])) <= 0.0051
                lines = [f"table `ercot_all_hub_prices_history` ({where}); publisher {publishers('ercot_all_hub_prices_history')}; license {license_of('ercot_all_hub_prices_history')}",
                         f"rows: lines {', '.join(str(n) for n, _ in rows)} (the four 15-minute prices of {utc.strftime('%Y-%m-%dT%H')}:00 UTC): {', '.join(x['value'] for _, x in rows)}; "
                         f"read {rows[0][1].get('retrieved_at') if rows else 'not opened'}",
                         f"their mean {mean:.4f} against the shown {r['price_usd_mwh']}: {'EQUAL' if same else 'DIFFERENT'}"]
            elif cid == "curtailment_rise_grids":
                col = rng.choice(["wind_mwh", "solar_mwh"])
                print(f"## {k}. Research: {c['title']}, {r['grid']} {col} {r[col]} ({r['month']})\n")
                lines, same = opened("iso_curtailment_monthly", {"entity": r["entity"], "variable": "curtailed_" + col, "ts_utc": r["month"]}, r[col])
            elif cid == "large_loads_texas_peak_share":
                col = rng.choice(["approved_to_energize_mw", "simultaneous_peak_mw"])
                var = {"approved_to_energize_mw": "approved_to_energize_mw", "simultaneous_peak_mw": "observed_simultaneous_peak_mw"}[col]
                print(f"## {k}. Research: {c['title']}, {col} {r[col]} (report of {r['report_day']})\n")
                lines, same = opened("ercot_large_load_status", {"variable": var, "ts_utc": r["report_day"]}, r[col])
            else:
                print(f"## {k}. Research: {c['title']}, the mean day-ahead price at {r['hub']}: {round(r['mean_usd_mwh'], 2)} over {r['hours']} hours\n")
                hubs = [(x["market"], x["node"]) for x in c["rows"]]
                seen = {h: {} for h in hubs}
                for t in ("ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices"):
                    path, _ = table_path(t)
                    with open(path, encoding="utf-8", newline="") as f:
                        for x in csv.DictReader(ln for ln in f if not ln.startswith("#")):
                            key = (x["market"], x["node"])
                            if key in seen and r["first_hour_utc"] <= x["ts_utc"] <= r["last_hour_utc"] and x["ts_utc"].endswith(":00:00Z"):
                                seen[key].setdefault(x["ts_utc"], (float(x["value"]), t, x.get("retrieved_at", "")))
                common_h = sorted(set.intersection(*(set(v) for v in seen.values())))
                mine = seen[(r["market"], r["node"])]
                mean = sum(mine[h][0] for h in common_h) / len(common_h)
                from_t = {}
                for h in common_h:
                    from_t[mine[h][1]] = from_t.get(mine[h][1], 0) + 1
                same = len(common_h) == r["hours"] and abs(mean - r["mean_usd_mwh"]) <= 0.0001
                tabs = sorted(from_t)
                lines = [f"tables {', '.join('`' + t + '`' for t in tabs)}; publisher {'; '.join(publishers(t) for t in tabs)}; license {'; '.join(license_of(t) for t in tabs)} (rows of {r['grid']} only)",
                         f"rows: the {len(common_h)} hours all five hubs hold, from {common_h[0]} to {common_h[-1]}, this hub's from " + ", ".join(f"{t} {n}" for t, n in from_t.items())
                         + f"; read {max(mine[h][2] for h in common_h)} (latest)",
                         f"mean recomputed from those rows {mean:.6f} against the shown {r['mean_usd_mwh']:.6f}: {'EQUAL' if same else 'DIFFERENT'}"]
            for ln in lines:
                print(f"- {ln}")
            print()
            if same is False:
                notok.append(k)
            else:
                ok += 1
    print(f"**Opened: {k}. Equal to their row or passage, or computed from named rows: {ok}. Not opened or different: {notok or 'none'}.**")


if __name__ == "__main__":
    main(sys.argv[1:4])
