"""Energy Research Warehouse (ERW) site, chain 805 (session 12405): the before and after of the About page.

One real-time hub price as each of three grids publishes it (ERCOT, CAISO, SPP: the publisher's own file, its header
and the one row, verbatim), beside the same price as a row of the ERW's one harmonized table, iso_rtm_hub_prices
(series shape: entity, variable, ts_utc, value, unit). CAISO's and SPP's rows in the table are 15-minute means of three
5-minute prices (the table's header): the three raw rows are shown, and their mean is checked against the table's value. Read from the raw files the connectors kept and the table in a
checkout's warehouse/output; writes site/data/about_sample.json. Nothing is typed by hand: a row that cannot be matched
stops the script (exit 1) and no file is written.

    python site/scripts/write-about-sample.py --root C:/Users/Shared/Documents/erw
"""
import argparse
import datetime as dt
import glob
import io
import json
import os
import sys
import zipfile

import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--root", required=True, help="a checkout holding warehouse/raw and warehouse/output")
a = ap.parse_args()
RAW = os.path.join(a.root, "warehouse", "raw")
TABLE = os.path.join(a.root, "warehouse", "output", "iso_rtm_hub_prices.csv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "about_sample.json")


def table():
    skip = 0
    for line in open(TABLE, encoding="utf-8"):
        if not line.startswith("#"):
            break
        skip += 1
    return pd.read_csv(TABLE, skiprows=skip, dtype=str)


def text_of(path):
    if zipfile.is_zipfile(path):
        z = zipfile.ZipFile(path)
        name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
        return z.read(name).decode("utf-8", "replace"), name
    return open(path, encoding="utf-8", errors="replace").read(), os.path.basename(path)


def rel(p):
    return os.path.relpath(p, a.root).replace("\\", "/")


def find_row(text, test):
    lines = text.splitlines()
    head = lines[0].split(",")
    for line in lines[1:]:
        cells = line.split(",")
        if len(cells) == len(head) and test(dict(zip(head, cells))):
            return head, cells
    raise SystemExit("no row matched")


df = table()
out = []

# ERCOT, NP6-905-CD: one file every 15 minutes, its delivery date and hour in Central time (hour ending)
ercot = df[(df.market == "ercot_rtm") & (df.entity == "ercot:HB_HOUSTON")].sort_values("ts_utc")
pick = ercot.iloc[-200]
url = pick.source_url
man = pd.read_csv(os.path.join(RAW, "ercot_rtm_spp", "zips", "manifest.csv"), dtype=str)
hit = man[man.url == url]
if hit.empty:
    sys.exit(f"ERCOT: the table's source file {url} is not in the raw manifest")
path = os.path.join(RAW, "ercot_rtm_spp", "zips", hit.file.iloc[0])
text, member = text_of(path)
head, cells = find_row(text, lambda r: r.get("SettlementPointName") == "HB_HOUSTON")
if abs(float(cells[head.index("SettlementPointPrice")]) - float(pick.value)) > 1e-9:
    sys.exit("ERCOT: the raw row's price is not the table's value")
out.append({"grid": "ERCOT", "report": "NP6-905-CD Settlement Point Prices at Resource Nodes, Hubs and Load Zones", "file": member,
            "raw": rel(path), "retrieved_at": hit.retrieved_at.iloc[0], "url": url, "header": head, "rows": [cells], "erw": pick.to_dict()})

def three(rows, value):
    """The three 5-minute prices of a quarter hour, and whether their mean, rounded to 4 decimals, is the table's value."""
    if len(rows) != 3:
        return False
    return abs(round(sum(rows) / 3, 4) - float(value)) < 1e-9


# CAISO, OASIS PRC_INTVL_LMP: a zip a query, intervals in GMT, the price split into its parts, one row a part. The table's
# value is the mean of the quarter hour's three 5-minute LMPs (its header)
caiso = df[(df.market == "caiso_rtm") & (df.entity == "caiso:TH_NP15_GEN-APND")].set_index("ts_utc")
done = False
for path in sorted(glob.glob(os.path.join(RAW, "caiso", "*", "*PRC_INTVL_LMP*")), reverse=True):
    if not zipfile.is_zipfile(path):
        continue
    text, member = text_of(path)
    if "TH_NP15_GEN-APND" not in text:
        continue
    lines = text.splitlines()
    head = lines[0].split(",")
    by = {}
    for line in lines[1:]:
        r = dict(zip(head, line.split(",")))
        if r.get("NODE") == "TH_NP15_GEN-APND" and r.get("LMP_TYPE") == "LMP":
            by[r["INTERVALSTARTTIME_GMT"].replace("-00:00", "Z")] = line.split(",")
    for ts in sorted(by):
        q = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
        if q.minute % 15 or ts not in caiso.index:
            continue
        keys = [(q + dt.timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ") for i in range(3)]
        rows = [by[k] for k in keys if k in by]
        vi = head.index("VALUE")
        m = caiso.loc[ts]
        if three([float(x[vi]) for x in rows], m.value):
            out.append({"grid": "CAISO", "report": "OASIS PRC_INTVL_LMP, Interval Locational Marginal Prices, real-time dispatch", "file": member,
                        "raw": rel(path), "retrieved_at": m.retrieved_at, "url": m.source_url, "header": head, "rows": rows,
                        "erw": dict(m.to_dict(), ts_utc=ts)})
            done = True
            break
    if done:
        break
if not done:
    sys.exit("CAISO: no quarter hour of TH_NP15_GEN-APND whose three raw prices give the table's value")

# SPP, RTBM LMP by Settlement Location: one file a day, every location, intervals in Central and GMT (interval ending)
spp = df[(df.market == "spp_rtm") & (df.entity == "spp:SPPSOUTH_HUB")].set_index("ts_utc")
done = False
for path in sorted(glob.glob(os.path.join(RAW, "spp", "*", "*RTBM-LMP-DAILY-SL-*.csv")), reverse=True):
    text, member = text_of(path)
    lines = text.splitlines()
    head = lines[0].split(",")
    by = {}
    for line in lines[1:]:
        r = dict(zip(head, line.split(",")))
        if r.get("Settlement Location Name") == "SPPSOUTH_HUB":
            end = dt.datetime.strptime(r["GMT Interval"], "%m/%d/%Y %H:%M:%S")
            by[(end - dt.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%SZ")] = line.split(",")
    li = head.index("LMP")
    for ts in sorted(by):
        q = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
        if q.minute % 15 or ts not in spp.index:
            continue
        keys = [(q + dt.timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ") for i in range(3)]
        rows = [by[k] for k in keys if k in by]
        m = spp.loc[ts]
        if three([float(x[li]) for x in rows], m.value):
            # session 13507 (first-visit /about): the tip names SPP's own file, as ERCOT's and CAISO's are named (the copy's
            # name carries the ERW's fetch stamp before it), and the day of the one read the rows come from: the copy's own
            # fetch, from its folder's manifest, not the table row's retrieved_at (an earlier read of the same file)
            got = pd.read_csv(os.path.join(os.path.dirname(path), "manifest.csv"), dtype=str)
            got = got[got.file == os.path.basename(path)]
            if got.empty:
                sys.exit(f"SPP: {rel(path)} is not in its folder's manifest")
            src = got.url.iloc[0]
            own = src.rsplit("/", 1)[-1]
            if not os.path.basename(path).endswith(own):
                sys.exit(f"SPP: the copy {rel(path)} is not the file {own} its manifest names")
            out.append({"grid": "SPP", "report": "RTBM LMP by Settlement Location, 5-minute", "file": own, "raw": rel(path),
                        "retrieved_at": got.retrieved_at.iloc[0], "url": src, "header": head, "rows": rows,
                        "erw": dict(m.to_dict(), ts_utc=ts)})
            done = True
            break
    if done:
        break
if not done:
    sys.exit("SPP: no quarter hour of SPPSOUTH_HUB whose three raw prices give the table's value")

doc = {"_about": "Chain 805 (session 12405): the About page's before and after, written by site/scripts/write-about-sample.py from "
                 "the connectors' raw files and iso_rtm_hub_prices; each row verbatim. Not typed by hand.",
       "written_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "table": "iso_rtm_hub_prices", "grids": out}
for g in out:      # an empty cell of the table is null, never NaN (JSON has no NaN)
    g["erw"] = {k: (None if isinstance(v, float) and v != v else v) for k, v in g["erw"].items()}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(doc, f, indent=1, allow_nan=False)
for g in out:
    print(g["grid"], g["file"], "|", len(g["rows"]), "raw rows |", g["erw"]["ts_utc"], g["erw"]["value"], g["erw"]["unit"])
