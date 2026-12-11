"""Chain 896 (portable-laptop window 3): read-only queries of the ERW live set, for the carbon audit.

Every query runs in a read-only transaction. The connection string comes from the environment or from the
main checkout's .env (read, never printed, never copied). No model is called.
"""
import os
from pathlib import Path

import psycopg

ENV_FILES = [Path(__file__).resolve().parents[2] / ".env", Path(__file__).resolve().parents[3] / "erw" / ".env"]


def _dsn() -> str:
    if os.environ.get("SUPABASE_DB_URL"):
        return os.environ["SUPABASE_DB_URL"]
    for f in ENV_FILES:
        if f.exists():
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("SUPABASE_DB_URL="):
                    return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("SUPABASE_DB_URL is not set")


_conn = None


def conn():
    global _conn
    if _conn is None:
        _conn = psycopg.connect(_dsn(), autocommit=False)
        with _conn.cursor() as c:
            c.execute("set transaction read only")
    return _conn


def q(sql: str, params=()):
    with conn().cursor() as c:
        if params:
            c.execute(sql, params)
        else:
            c.execute(sql)
        return c.fetchall()
