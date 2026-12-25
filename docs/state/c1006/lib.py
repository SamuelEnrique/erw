"""Chain 1006: small helpers for the recounts. Reads only: Redivis draft by SQL, the live set read only for newer weeks."""
from q import *
import pandas as pd, psycopg
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8")
def live(table, entity):
    u = [l.split("=", 1)[1].strip().strip('"') for l in (ROOT / ".env").read_text(encoding="utf-8").splitlines()
         if l.startswith("SUPABASE_DB_URL=")][0]
    with psycopg.connect(u, connect_timeout=20) as c:
        c.execute("set transaction read only")
        r = c.execute("select ts_utc::date, value from series where table_name=%s and entity=%s order by 1", (table, entity)).fetchall()
    return pd.Series({pd.Timestamp(a): float(b) for a, b in r}).sort_index()
def ser(table, entity, variable=None):
    d = q(f"SELECT CAST(ts_utc AS STRING) t, value v FROM {{{table}}} WHERE entity='{entity}'" + (f" AND variable='{variable}'" if variable else "") + " ORDER BY t")
    s = pd.Series(d.v.astype(float).values, index=pd.to_datetime(d.t.str[:19]))
    assert not s.index.duplicated().any(), (table, entity, "two rows for one time")
    return s
def run(fs):
    def one(f):
        import io, contextlib
        try: return f()
        except Exception as e: return f"ERR {type(e).__name__} {str(e)[:400]}"
    with ThreadPoolExecutor(5) as ex:
        for f, r in zip(fs, ex.map(one, fs)): print("==", f.__name__, "|", (f.__doc__ or "")); print(r)
