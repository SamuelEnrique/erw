"""Chain 900, part E (session 21023): large_load_waits before (16 November) and after (14 December) the copies of
14 December, by publisher: requests, rows by label, and the first and last copy read. No request.
    python runs/c900/waits_compare.py OLD.csv NEW.csv
"""
import sys

import pandas as pd


def read(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(p, skiprows=n, low_memory=False)  # header lines by count, never comment='#'


def summ(d):
    g = d.groupby("entity_group")
    out = pd.DataFrame({"requests": g.request_id.nunique(), "rows": g.size(),
                        "measured": g.apply(lambda x: (x.label == "measured").sum()),
                        "lower_bound": g.apply(lambda x: x.label.astype(str).str.startswith("lower").sum()),
                        "last_copy": g.apply(lambda x: x.last_copy_date.max() if "last_copy_date" in x else "")})
    return out


old, new = read(sys.argv[1]), read(sys.argv[2])
print("labels:", sorted(new.label.astype(str).unique()))
a, b = summ(old), summ(new)
print(a.join(b, lsuffix="_16nov", rsuffix="_14dec").T.to_string())
# requests whose energized or completed interval is newly measured
key = ["entity_group", "request_id", "interval", "stage_as_worded"]
m = new.merge(old[key + ["label"]], on=key, how="left", suffixes=("", "_old"))
ch = m[(m.label == "measured") & (m.label_old != "measured")]
print(f"\nrows measured on 14 December that were not measured on 16 November: {len(ch)}")
print(ch.groupby(["entity_group", "interval", "label_old"], dropna=False).size().to_string())
