"""Chain 925 (session 24101): read an ERW table from Redivis, read-only, cached under runs/c925/cache/ (not in git).
The tokens are read from the main checkout's .env (this worktree has none) into the process only; nothing is printed.
No model call, no request to a publisher.
    python -I runs/c925/redivis_read.py <table> [next|release]
"""
import os
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = HERE / "cache"
sys.path.insert(0, str(ROOT / "package" / "src"))


def _env():
    for env in (ROOT / ".env", ROOT.parent / "erw" / ".env"):
        if env.exists():
            for line in env.read_text(encoding="utf-8").splitlines():
                if "=" in line and not line.startswith("#"):
                    k, v = line.split("=", 1)
                    if k.strip() in ("REDIVIS_API_TOKEN", "REDIVIS_OWNER"):
                        os.environ.setdefault(k.strip(), v.strip().strip('"'))
            return


def table(name, version="next"):
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{name}.{version}.csv"
    meta = CACHE / f"{name}.{version}.where.txt"
    if f.exists() and meta.exists():
        return pd.read_csv(f, dtype=str, keep_default_na=False), meta.read_text(encoding="utf-8")
    _env()
    from erw.remote import RedivisBackend
    b = RedivisBackend(version=version)
    df = b._read(name)
    where = b.describe()
    df.to_csv(f, index=False)
    meta.write_text(where, encoding="utf-8")
    return df, where


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    df, where = table(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "next")
    print(where, len(df), "rows")
    print(list(df.columns))
    print(df.head(3).to_string()[:2500])
