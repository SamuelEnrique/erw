"""Chain 1006: server-side SQL on the ERW's Redivis dataset. Read only. {name} in the SQL becomes the table's full reference."""
import os, re, sys
from pathlib import Path
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(r"C:\Users\lossa\Documents\erw")
for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
    if line.startswith("REDIVIS_API_TOKEN="):
        os.environ["REDIVIS_API_TOKEN"] = line.split("=", 1)[1].strip().strip('"')
import redivis
VER = "next"
def q(sql):
    s = re.sub(r"\{(\w+)\}", lambda m: f"`datapages.erw:b9wm:{VER}.{m.group(1)}`", sql)
    return redivis.query(s).to_pandas_dataframe(progress=False, dtype_backend="numpy")
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import pandas as pd
    pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 60)
    print(q(open(sys.argv[1], encoding="utf-8").read()).to_string())
