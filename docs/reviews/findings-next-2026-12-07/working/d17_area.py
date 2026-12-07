"""d17: the tables behind the rows noted 'held_area' (names and counts only, no figure). Read only."""
import csv, io, collections

DIR = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07"
SRC = "C:/Users/Shared/Documents/erw-w2d/warehouse/metadata/sources.csv"


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    n = 0
    while lines[n].startswith("#"):
        n += 1
    return list(csv.DictReader(io.StringIO("\n".join(lines[n:]))))


rows = load(DIR + "/all_drafts.csv")
ha = [r for r in rows if "held_area" in r["notes"].split(";")]
c = collections.Counter()
for r in ha:
    for t in r["tables"].split(";"):
        c[t.strip()] += 1
print("held_area rows:", len(ha))
src = open(SRC, encoding="utf-8").read().split("\n")
for t, n in c.most_common():
    line = next((l for l in src if (":" + t + ",") in l or ("," + t + ",") in l), "")
    pub = line.split(",")[1] if line else "(no source row found)"
    print("  ", n, t, "| sources.csv publisher:", pub[:60])
print("held_area rows on a table whose name does not begin with eia:")
for r in ha:
    if not all(t.strip().startswith("eia") for t in r["tables"].split(";")):
        print("  ", r["family"] + "/" + r["slug"], "|", r["tables"], "| in list:", r["flags"] == "" and r["in_forty"] != "yes")
