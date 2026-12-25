"""What the flagship's scripts share: where the ERW's tables are, how one is read, the rule for a usable hour, each region's clock.

Tables are read as the warehouse writes them (warehouse/output/<table>.csv, a block of # lines and then a plain CSV). Set ERW_OUTPUT to read
them from another folder. Nothing here writes to a table. Energy Research Warehouse (ERW), chain 1004, 25 December 2026."""

import csv
import datetime as dt
import os

os.environ.setdefault("POLARS_MAX_THREADS", "3")
import polars as pl  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "data"))
TABLES = os.environ.get("ERW_OUTPUT") or os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "warehouse", "output"))

# EIA-930's thirteen regions of the lower 48, and the clock most of each region keeps
CLOCK = {"ne": "America/New_York", "ny": "America/New_York", "mida": "America/New_York", "car": "America/New_York", "fla": "America/New_York",
         "se": "America/Chicago", "ten": "America/Chicago", "midw": "America/Chicago", "cent": "America/Chicago", "tex": "America/Chicago",
         "sw": "America/Phoenix", "nw": "America/Los_Angeles", "cal": "America/Los_Angeles"}
NAME = {"ne": "New England", "ny": "New York", "mida": "Mid-Atlantic (PJM)", "car": "Carolinas", "fla": "Florida", "se": "Southeast", "ten": "Tennessee", "midw": "Midwest",
        "cent": "Plains", "tex": "Texas", "sw": "Southwest", "nw": "Northwest", "cal": "California"}
NIGHT, MIDDAY = [2, 3, 4], [10, 11, 12, 13]      # clock hours, each named by its start: 2 to 5 a.m., 10 a.m. to 2 p.m.


def path(table):
    return os.path.join(TABLES, table + ".csv")


def head(table):
    """The number of # lines at the top of a table."""
    n = 0
    with open(path(table), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                return n
            n += 1
    return n


def retrieved(table):
    """When the table says it was retrieved."""
    with open(path(table), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                return ""
            if line.startswith("# Retrieved:"):
                return line.split(":", 1)[1].split()[0]
    return ""


def scan(table, columns):
    """A table as a lazy frame, every column as text but `value`; ts_utc (the start of the hour) as a time."""
    x = pl.scan_csv(path(table), skip_rows=head(table), infer_schema=False).select(columns)
    e = [pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S", strict=False)] if "ts_utc" in columns else []
    if "value" in columns:
        e.append(pl.col("value").cast(pl.Float64, strict=False))
    return x.with_columns(e)


def usable(d, key, col="value"):
    """The ERW's rule for an hour of EIA-930: above zero and within 25 percent of the median of the four hours around it (two before, two after)."""
    d = d.unique(subset=[key, "ts_utc"], keep="first").sort(key, "ts_utc")
    d = d.with_columns(_m=pl.concat_list([pl.col(col).shift(k).over(key) for k in (-2, -1, 1, 2)]).list.median())
    return d.filter((pl.col(col) > 0) & ((pl.col(col) / pl.col("_m") - 1).abs() <= 0.25)).drop("_m")


def clock(d, zone_of, key):
    """Adds each row's local date, year, month and hour, by the clock its region keeps (daylight time included)."""
    out = []
    for (k,), g in d.group_by([key]):
        out.append(g.with_columns(loc=pl.col("ts_utc").dt.replace_time_zone("UTC").dt.convert_time_zone(zone_of(k)).dt.replace_time_zone(None)))
    d = pl.concat(out)
    return d.with_columns(date=pl.col("loc").dt.date(), y=pl.col("loc").dt.year(), m=pl.col("loc").dt.month(), h=pl.col("loc").dt.hour())


def demand(mended=True):
    """Hourly demand of the thirteen regions from 1 January to 30 November of every year, usable hours only, on each region's own clock.

    EIA's file for California has two known faults (ERW table known_data_faults), and both are mended here, in every year alike:
      its hours sit one hour late from 1 November 2023 to 2 December 2025, and are set back, as warehouse/derived/caiso_join.py does;
      its demand of January to May 2019 stands under the grid operator's own (by 13 percent in March), so California is read from June to November.
    mended=False gives the file as published."""
    d = scan("eia930_region_hourly", ["ba", "variable", "ts_utc", "value"]).filter((pl.col("variable") == "demand_mw") & (pl.col("ts_utc") >= pl.datetime(2018, 12, 31))).select("ba", "ts_utc", "value").collect(engine="streaming")
    d = d.filter(pl.col("ba").is_in(list(CLOCK)))
    if mended:
        late = (pl.col("ba") == "cal") & (pl.col("ts_utc") >= pl.datetime(2023, 10, 31, 23)) & (pl.col("ts_utc") < pl.datetime(2025, 12, 2, 23))
        d = d.with_columns(ts_utc=pl.when(late).then(pl.col("ts_utc") - pl.duration(hours=1)).otherwise(pl.col("ts_utc")))
    d = clock(usable(d, "ba"), CLOCK.get, "ba").filter(pl.col("m") <= 11)
    return d.filter((pl.col("ba") != "cal") | (pl.col("m") >= 6)) if mended else d


CALIFORNIA = "California is read from June to November in every year, because EIA's file understates its demand in early 2019, and its hours of November 2023 to December 2025 are set one hour back (ERW table known_data_faults)"


def write(name, head_lines, fields, rows):
    """data/<name>.csv: # lines that say what it is and where it came from, then the rows."""
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".csv")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("# Energy Research Warehouse (ERW), docs/research/flagship (chain 1004)\n")
        for ln in head_lines:
            f.write("# " + ln + "\n")
        f.write("# Written %sZ\n" % dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"))
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)
    print("wrote data/%s.csv, %d rows" % (name, len(rows)))


def read(name):
    """A file of data/ as a list of dicts."""
    with open(os.path.join(OUT, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if not x.startswith("#")))
