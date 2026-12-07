"""d17: small counts. Read only."""
import csv, io, collections

DIR = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07"


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    n = 0
    while lines[n].startswith("#"):
        n += 1
    return list(csv.DictReader(io.StringIO("\n".join(lines[n:]))))


def toks(s):
    return [t for t in (s or "").split(";") if t]


rows = load(DIR + "/all_drafts.csv")
forty = [r for r in rows if r["in_forty"] == "yes"]
print("forty with a note:", sum(1 for r in forty if toks(r["notes"])), "with a flag:", sum(1 for r in forty if toks(r["flags"])))
print("all with no flag:", sum(1 for r in rows if not toks(r["flags"])))
ev = [r for r in rows if "event" in toks(r["flags"])]
nc = [r for r in rows if "no_claim" in toks(r["flags"])]
both = [r for r in rows if "event" in toks(r["flags"]) and "no_claim" in toks(r["flags"])]
print("event", len(ev), "no_claim", len(nc), "both", len(both))
print("shape column:", collections.Counter(r["shape"] for r in rows))
print("shape by event/no_claim:", collections.Counter((("event" in toks(r["flags"])), ("no_claim" in toks(r["flags"])), r["shape"] != "") for r in rows))
print("p_trend present:", sum(1 for r in rows if r["p_trend"] != ""))
print("chains:", collections.Counter(r["chain"] for r in rows))
print("forty by chain:", collections.Counter(r["chain"] for r in forty))
lst = load(DIR + "/reading_list.csv")
print("list by chain:", collections.Counter(r["chain"] for r in lst))
