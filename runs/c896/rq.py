"""Run a SQL query on the Redivis draft (read-only), print the result. argv[1]: the query; argv[2] optional csv to write."""
import sys
import redivis_read as rr

rr._env()
from erw.remote import RedivisBackend
b = RedivisBackend(version="next")
df = b.ds.query(sys.argv[1]).to_pandas_dataframe(progress=False)
if len(sys.argv) > 2:
    df.to_csv(sys.argv[2], index=False)
    print(len(df), "rows written")
else:
    print(df.to_string()[:6000])
