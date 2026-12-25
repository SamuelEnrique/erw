#!/usr/bin/env python3
"""US exports of wood pellets by country of destination, a month, from the US Census Bureau's customs record (session 31014).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/census_wood_pellet_exports_monthly.csv, from
the Census Bureau's Merchandise Trade Exports files, one ZIP file a month, free to download without a key or a login:

    https://www.census.gov/trade/downloads/<year>/Merch/ex_m/EXDB<yymm>.ZIP      listed on
    https://www.census.gov/foreign-trade/data/dataproducts.html and /foreign-trade/data/EXDB.html

Schedule B 4401.31.0000 is wood pellets, the whole of heading 4401.31 of the Harmonized System. Of each file four members are
read: EXP_DETL.TXT (commodity, country, customs district, month), EXP_COMM.TXT (the commodity's own totals), CONCORD.TXT
(the unit of quantity) and COUNTRY.TXT (the names).

    entity    census_wood_pellets:<the Bureau's country code>, and census_wood_pellets:all for all countries together
    variable  export_quantity (t, metric tons: the Bureau's kilograms over 1,000), export_value (USD, free alongside ship),
              and for all countries domestic_export_quantity (t), the exports without foreign goods sent on
    ts_utc    the month's first day at 00:00:00Z; freq P1M; geo US (the exporter); node the country's name
    x_quantity_kg  the quantity as the Bureau gives it, in kilograms (empty on a value's row)

Exports are domestic and foreign merchandise together, which is what the Bureau calls total exports. The detail must add up to
the commodity's own totals of the same file, and a year's months to the year-to-date figure of its newest file. A zero is the
Bureau's own (a country with exports earlier in the year and none in the month); a country the file does not list has no row.

    python warehouse/connectors/census_wood_pellet_exports.py [--offline | --whole] [--start 2023-01]

A file is about 130 MB, most of it a program for Windows. It is read as it arrives and the connection is closed once the four
members are in, after some 35 MB; the wood pellet records alone are kept in warehouse/raw. A month the table already holds is not
asked for again, except when the Bureau has issued the last ended year again (its yearly revision, about June), or when a year's
months no longer add up to the year to date: then that year is read again. Requests are 3 seconds apart, the crawl delay
of the site's robots file, which allows these addresses. Ceiling: 160 requests a run; a run with the table held makes about four.

License: public (a work of the US government; the Census Bureau is the source and endorses nothing).
"""

import argparse
import datetime as dt
import os
import re
import struct
import sys
import time
import traceback
import types
import zlib

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "census_wood_pellet_exports_monthly"
CONNECTOR = "census_wood_pellet_exports"
SOURCE = "census:merchandise_trade_exports"
HOST = "www.census.gov"
PAGE = f"https://{HOST}/foreign-trade/data/dataproducts.html"
BASE = f"https://{HOST}/trade/downloads/"
UA = {}      # chain 970: no name is sent, here or by the other connectors written since
CODE = b"4401310000"
FIRST = "2023-01"
CEILING, PAUSE = 160, 3
MEMBERS = ("CONCORD.TXT", "COUNTRY.TXT", "EXP_COMM.TXT", "EXP_DETL.TXT")
UNITS = {"KG": 1.0, "T": 1000.0}      # the Bureau's unit of quantity, in kilograms
COLS = ip.SERIES_COLS + ["x_quantity_kg"]
ALL = "census_wood_pellets:all"


def url_of(month):
    return f"{BASE}{month[:4]}/Merch/ex_m/EXDB{month[2:4]}{month[5:7]}.ZIP"


def keep_line(member, line):
    """The lines of a member that are kept: the commodity's own, and every country's name."""
    if member == "COUNTRY.TXT":
        return True
    return (line[0:10] if member == "CONCORD.TXT" else line[1:11]) == CODE


def members(chunks, wanted=MEMBERS):
    """{member: [lines kept]} of a ZIP file read from its first byte on, stopping once the wanted members are in."""
    chunks, buf, out = iter(chunks), b"", {}

    def fill(n):
        nonlocal buf
        while len(buf) < n:
            c = next(chunks, None)
            if c is None:
                raise RuntimeError(f"the file ended early: {len(out)} of {len(wanted)} members read")
            buf += c

    while len(out) < len(wanted):
        fill(4)
        if buf[:4] != b"PK\x03\x04":
            if buf[:2] == b"PK":
                raise RuntimeError(f"the file lacks {', '.join(sorted(set(wanted) - set(out)))}")
            raise RuntimeError(f"not a ZIP file: it begins {buf[:16]!r}")
        fill(30)
        _, _, flags, method, _, _, crc, size, _, n, extra = struct.unpack("<IHHHHHIIIHH", buf[:30])
        fill(30 + n + extra)
        name = buf[30:30 + n].decode("cp437").upper().rsplit("/", 1)[-1]
        buf = buf[30 + n + extra:]
        take = name in wanted and name not in out
        after = bool(flags & 8)      # the sizes stand after the data
        if not take and not after:
            while len(buf) < size:      # skipped without being kept
                size -= len(buf)
                buf = b""
                fill(1)
            buf = buf[size:]
            continue
        if method != 8:
            raise RuntimeError(f"{name}: compression method {method} is not read")
        d, lines, rest, check = zlib.decompressobj(-15), [], b"", 0
        while not d.eof:
            if not buf:
                fill(1)
            data, buf = d.decompress(buf), b""
            check = zlib.crc32(data, check)
            if take:
                parts = (rest + data).split(b"\n")
                rest = parts.pop()
                lines += [p.rstrip(b"\r") for p in parts if keep_line(name, p)]
        buf = d.unused_data
        if after:
            fill(16)
            signed = buf[:4] == b"PK\x07\x08"
            crc = struct.unpack("<I", buf[4:8] if signed else buf[:4])[0]
            buf = buf[16 if signed else 12:]
        if check != crc:
            raise RuntimeError(f"{name}: the checksum does not agree")
        if take:
            out[name] = lines + ([rest.rstrip(b"\r")] if rest.strip(b"\r\x1a ") and keep_line(name, rest) else [])
    return out


def pack(got):
    """The records kept of one file, as the bytes saved in warehouse/raw."""
    return b"".join(b"== " + m.encode() + b"\n" + b"".join(x + b"\n" for x in got[m]) for m in MEMBERS)


def unpack(content):
    out, now = {}, None
    for line in content.split(b"\n"):
        if line.startswith(b"== "):
            now = out.setdefault(line[3:].decode(), [])
        elif line:
            now.append(line)
    if set(out) != set(MEMBERS):
        raise RuntimeError(f"a saved extract holds {sorted(out)}")
    return out


def figure(line, start):
    return int(line[start - 1:start + 14].decode("ascii").strip() or 0)


def month_rows(got, month, base):
    """(rows, the year to date's kilograms and dollars) of one month's records."""
    unit = {x[210:213].decode().strip() for x in got["CONCORD.TXT"]}
    if len(unit) != 1 or next(iter(unit)) not in UNITS:
        raise RuntimeError(f"{month}: the unit of quantity is not as read: {sorted(unit)}")
    kg = UNITS[unit.pop()]
    names = {x[:4].decode(): x[11:61].decode("cp1252").strip() for x in got["COUNTRY.TXT"]}
    by, dom, ytd = {}, 0, [0, 0]
    for x in got["EXP_DETL.TXT"]:
        if x[17:23].decode() != month.replace("-", ""):
            raise RuntimeError(f"{month}: a record of another month: {x[17:23]!r}")
        c, q, v = x[11:15].decode(), figure(x, 39), figure(x, 69)
        a = by.setdefault(c, [0, 0])
        a[0] += q
        a[1] += v
        dom += q if x[:1] == b"1" else 0
        ytd[0] += figure(x, 189)
        ytd[1] += figure(x, 219)
    if not by:
        raise RuntimeError(f"{month}: no record of wood pellets")
    total = [sum(a[i] for a in by.values()) for i in (0, 1)]
    own = [sum(figure(x, at) for x in got["EXP_COMM.TXT"]) for at in (89, 119)]
    if total != own:
        raise RuntimeError(f"{month}: the countries add up to {total}, the commodity's own record gives {own}")
    rows = []

    def add(entity, node, variable, value, unit_, raw=""):
        rows.append(dict(base, entity=entity, variable=variable, ts_utc=f"{month}-01T00:00:00Z", value=value, unit=unit_, freq="P1M", geo="US",
                         market="", node=node, x_quantity_kg=raw))

    for c in sorted(by):
        if c not in names:
            raise RuntimeError(f"{month}: country code {c} has no name")
        q = by[c][0] * kg
        add(f"census_wood_pellets:{c}", names[c], "export_quantity", round(q / 1000, 3), "t", f"{q:.0f}")
        add(f"census_wood_pellets:{c}", names[c], "export_value", float(by[c][1]), "USD")
    q = total[0] * kg
    add(ALL, "All countries", "export_quantity", round(q / 1000, 3), "t", f"{q:.0f}")
    add(ALL, "All countries", "export_value", float(total[1]), "USD")
    add(ALL, "All countries", "domestic_export_quantity", round(dom * kg / 1000, 3), "t", f"{dom * kg:.0f}")
    return rows, (ytd[0] * kg, ytd[1])


def off(frame, year, ytd):
    """How far a year's months in the table are from the year to date of its newest file, in kilograms and dollars."""
    d = frame[(frame["entity"] == ALL) & (frame["ts_utc"].str[:4] == year)]
    kg = pd.to_numeric(d.loc[d["variable"] == "export_quantity", "x_quantity_kg"]).sum()
    usd = pd.to_numeric(d.loc[d["variable"] == "export_value", "value"]).sum()
    return round(kg - ytd[0]), round(usd - ytd[1])


def main(argv=None):
    ap = argparse.ArgumentParser(description="US exports of wood pellets by country, a month (US Census Bureau)")
    ap.add_argument("--offline", action="store_true", help="the saved records only, no request")
    ap.add_argument("--whole", action="store_true", help="ask every month again (not --fresh: the refresh gives that, and the held months stand)")
    ap.add_argument("--start", default=FIRST, help="the first month, YYYY-MM")
    ap.add_argument("--out-dir", help="a trial: the table under this folder, not warehouse/output")
    args = ap.parse_args(argv)
    if args.out_dir:
        raw_dir = ip.RAW_DIR
        ip.set_out_dir(args.out_dir)
        ip.RAW_DIR = raw_dir
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    ip.RAW.open(CONNECTOR, run_id)
    results, asked, read_now, renewed = [], [0], set(), set()
    # The raw capture of iso_prices reads and saves every answer whole; these are read as they arrive and closed early.
    web = requests.Session()
    web.send = types.MethodType(ip._orig_send, web)

    def ask(method, url):
        if asked[0] >= CEILING:
            raise RuntimeError(f"the ceiling of {CEILING} requests is reached; run again, the months read are saved")
        asked[0] += 1
        ip.refresh_gate(url)      # session 30103: the plain session goes round the shared check of robots, pauses and closed hosts
        time.sleep(PAUSE)
        return web.request(method, url, headers=UA, timeout=ip.budget_timeout(url, 180), stream=True, allow_redirects=False)

    def read(month, again=False):
        """The records of one month and where they came from; SourceGap when the Bureau has no such file."""
        url = url_of(month)
        saved = url + "#wood_pellets"      # the records kept, not the file
        hit = None if (again or args.whole) and not args.offline else ip.raw_cached(CONNECTOR, saved)
        if hit:
            log(f"  {month}: the saved records")
            return unpack(hit[0]), hit[1]
        if args.offline:
            raise ip.SourceGap(f"offline: {month} is not in warehouse/raw/{CONNECTOR}/")

        def call():
            with ask("GET", url) as r:
                if r.status_code == 404:
                    raise ip.SourceGap(f"HTTP 404 for {url}")
                if r.status_code != 200:
                    raise RuntimeError(f"HTTP {r.status_code} for {url}")
                return members(r.iter_content(1 << 18)), r.headers
        got, headers = ip.with_retries(url, call, log)
        rec = ip.RAW.record(saved, 200, pack(got), headers)
        read_now.add(month)
        log(f"  {month}: read from {url}, {len(got['EXP_DETL.TXT'])} records of wood pellets")
        return got, {"retrieved_at": ip.utc_iso(rec["retrieved_at"]), "last_modified": rec["last_modified"] or ""}

    def rows_of(month, again=False):
        got, rec = read(month, again)
        return month_rows(got, month, dict(source=SOURCE, source_url=url_of(month), retrieved_at=rec["retrieved_at"], vintage=ip.vintage_of(rec)))

    try:
        if ip.paused(CONNECTOR) or ip.paused("census") or ip.paused_host(HOST):
            raise RuntimeError(f"{HOST} is paused (warehouse/metadata/paused_sources.csv): no request made")
        path = os.path.join(ip.OUT_DIR, NAME + ".csv")
        old = ip.read_series(path, COLS) if os.path.exists(path) and not args.whole else pd.DataFrame(columns=COLS)
        for y in (str(now.year - 1), str(now.year - 2)):      # an ended year the Bureau has issued again
            v = old.loc[old["ts_utc"].str[:7] == f"{y}-12", "vintage"]
            if args.offline or not len(v):
                continue
            with ask("HEAD", url_of(f"{y}-12")) as r:
                new = ip.vintage_of({"last_modified": r.headers.get("Last-Modified")}) if r.status_code == 200 else ""
            if new and new[:10] > v.max()[:10]:
                log(f"  {y}: issued again on {new[:10]} (held: {v.max()[:10]}); its months are read again")
                old = old[old["ts_utc"].str[:4] != y]
                renewed.add(y)
        held = set(old["ts_utc"].str[:7])
        months = [str(m) for m in pd.period_range(args.start, now.strftime("%Y-%m"), freq="M")][:-1]
        frames, ytd, misses = [], {}, 0
        for m in reversed(months):
            if m in held:
                continue
            try:
                rows, to_date = rows_of(m, again=m[:4] in renewed)
            except ip.SourceGap as e:
                if frames or any(h > m for h in held):
                    raise RuntimeError(f"{m} is missing among the months: {e}") from e
                misses += 1
                log(f"  {m}: not published ({e})")
                if misses > 4:
                    raise RuntimeError("five months in a row are not published") from e
                continue
            frames.append(pd.DataFrame(rows))
            ytd.setdefault(m[:4], (m, to_date))
        s = pd.concat([f[COLS] for f in [old, *frames] if len(f)], ignore_index=True) if frames else old
        notes = []
        for y, (m, to_date) in sorted(ytd.items()):
            if int(y) == int(args.start[:4]) and args.start[5:] != "01":
                continue
            gap = off(s, y, to_date)
            stale = {x for x in months if x[:4] == y and x <= m} - read_now      # read before this run
            if gap != (0, 0) and stale and not args.offline:
                log(f"  {y}: the months differ from the year to date of {m} by {gap[0]:,} kg and {gap[1]:,} USD; the year is read again")
                s = s[s["ts_utc"].str[:4] != y]
                fresh = [rows_of(x, again=x in stale)[0] for x in months if x[:4] == y and x <= m]
                s = pd.concat([s] + [pd.DataFrame(f)[COLS] for f in fresh], ignore_index=True)
                gap = off(s, y, to_date)
            if gap != (0, 0):
                notes.append(f"{y}: the months are {gap[0]:+,} kg and {gap[1]:+,} USD from the year to date of {m}")
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("an (entity, variable, ts_utc) given twice")
        s = s.assign(value=pd.to_numeric(s["value"])).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        have = sorted(set(s["ts_utc"].str[:7]))
        if have != [str(x) for x in pd.period_range(have[0], have[-1], freq="M")]:
            raise RuntimeError("a month is missing between the first and the last")
        tot = s[s["entity"] == ALL].set_index(["variable", "ts_utc"])["value"]
        foreign = 1 - tot["domestic_export_quantity"].sum() / tot["export_quantity"].sum()
        header = [
            "Energy Research Warehouse (ERW): US Census Bureau, exports of wood pellets (Schedule B 4401.31.0000) by country of destination, a month (session 31014)",
            "Shape: series (docs/datastandard.md v0). entity census_wood_pellets:<the Bureau's country code> or census_wood_pellets:all; variable export_quantity (t, metric tons), "
            "export_value (USD, free alongside ship) and, for all countries, domestic_export_quantity (t); ts_utc the month's first day; freq P1M; geo US; node the country's name; "
            "x_quantity_kg the quantity in kilograms, the Bureau's own unit.",
            "A customs record of goods leaving the country, in the month they left; EIA's export_quantity (eia_wood_pellets_monthly) is what US manufacturers report they sold for export, in short tons. The two are not the same measure.",
            f"Exports are domestic and foreign merchandise together; foreign goods sent on are {foreign:.2%} of the tonnage held, and domestic_export_quantity leaves them out.",
            "A zero is the Bureau's own; a country a month's file does not list has no row. Nothing is filled. Every month's countries add up to the commodity's own totals in the same file"
            + ("; a year's months add up to its newest year to date." if not notes else "; not every year adds up to its year to date: " + "; ".join(notes) + "."),
            f"Months {have[0]} to {have[-1]}, {s['entity'].nunique() - 1} countries.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/census_wood_pellet_exports.py; {asked[0]} requests of {CEILING}; each row's retrieved_at says when its month was read, vintage when the Bureau last saved that file",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (the wood pellet records of each file, not the files; not in git)",
            f"Source: {SOURCE} U.S. Census Bureau, Merchandise Trade Exports, monthly files (EXP_DETL.TXT), {PAGE}",
            f"  access: {BASE}<year>/Merch/ex_m/EXDB<yymm>.ZIP",
            'License: public (a work of the U.S. government; cite "U.S. Census Bureau, Merchandise Trade Exports"; the Bureau endorses nothing).',
        ]
        ip.write_snapshot(s[COLS], NAME, header, log, COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Census Bureau", report="Merchandise Trade Exports, monthly files: wood pellets (Schedule B 4401.31.0000)",
                                    report_url=PAGE, document_list=PAGE, license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} entities, {have[0]} to {have[-1]}; {asked[0]} requests")
        for n in notes:
            print("  " + n)
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"FAILED, no output file written:\n{tb}")
        print(f"{CONNECTOR} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=NAME, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
