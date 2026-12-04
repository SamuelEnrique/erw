"""Chain 810 (session 12600, portable-laptop): read an ERW table from Redivis, the warehouse of record, for the Research
queue. Cached under runs/c810/cache/ (never warehouse/output). Read-only. No model call.

    from wh import table
    df, where = table("eia_uranium_marketing_annual")     # the draft ("next") if this token can read it

    python runs/c810/wh.py <table> [<table> ...]          # pull and describe each
"""
import datetime
import os
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(__file__).resolve().parent / "cache"
sys.path.insert(0, str(ROOT / "package" / "src"))


def _env():
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            if k.strip() in ("REDIVIS_API_TOKEN", "REDIVIS_OWNER"):
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


def table(name: str, version: str = "next"):
    """The table as strings, and one line saying where and when it was read."""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{name}.{version}.csv"
    meta = CACHE / f"{name}.{version}.where.txt"
    if f.exists() and meta.exists():
        return pd.read_csv(f, dtype=str, keep_default_na=False), meta.read_text(encoding="utf-8")
    _env()
    from erw.remote import RedivisBackend
    b = RedivisBackend(version=version)
    df = b._read(name)
    where = b.describe() + " Read " + datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") + "."
    df.to_csv(f, index=False)
    meta.write_text(where, encoding="utf-8")
    return df, where


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for name in sys.argv[1:]:
        try:
            df, where = table(name)
        except Exception as e:  # a failed pull is said, and the next table is tried
            print(f"FAILED {name}: {type(e).__name__}: {str(e)[:300]}")
            continue
        print(f"== {name}: {len(df)} rows. {where}")
        print("   columns:", list(df.columns))
        for col in ("entity", "variable", "unit"):
            if col in df.columns:
                vals = sorted(df[col].unique())
                print(f"   {col}: {len(vals)} distinct, e.g. {vals[:12]}")
        if "ts_utc" in df.columns:
            print("   ts_utc:", df["ts_utc"].min(), "to", df["ts_utc"].max())
