"""d17: the 'Read with care' claims against the drafts' own files. Read only."""
import csv, io, os, re, collections

BASE = "C:/Users/Shared/Documents/erw-w2d/docs/reviews"
DIR = BASE + "/findings-next-2026-12-07"
MD = BASE + "/findings-next-2026-12-07.md"
FIND = "C:/Users/Shared/Documents/erw-w2d/docs/findings"
PARTD = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    n = 0
    while lines[n].startswith("#"):
        n += 1
    return n, list(csv.DictReader(io.StringIO("\n".join(lines[n:]))))


nl, lst = load(DIR + "/reading_list.csv")
by = {r["order"]: r for r in lst}
named = {"132": "wind-solar-cf-ercot-wind-solar-cf", "124": "request-size-us-type-wind-size", "104": "hosting-jobs-jobs518-ca",
         "118": "solar-midday-share-ercot-mix", "128": "solar-midday-share-caiso-mix", "125": "ami-share-ami-il", "126": "ami-share-ami-us",
         "111": "util-commercial-price-u861-13756-in", "112": "util-commercial-price-u861-15500-wa", "65": "months-by-region-pjm-lbnl-months",
         "74": "sub-p99-pjm-sub-dom", "108": "sub-night-share-pjm-sub-bc", "114": "sub-night-share-pjm-sub-ce",
         "55": "months-by-region-us-lbnl-months", "56": "months-by-type-us-type-wind-months", "77": "months-by-type-us-type-solar-months"}
print("order to slug as the section names them:")
for o, s in named.items():
    r = by[o]
    print("  ", o, s, "OK" if r["slug"] == s else "DIFFERS: " + r["slug"], "| notes", r["notes"], "| known", r["known"], "| years", r["years"], r["first_year"], r["last_year"], "| tables", r["tables"])
print("list rows naming pjm:", [(r["order"], r["slug"]) for r in lst if re.search("pjm", r["slug"] + r["region"] + r["sentence"], re.I)])
print("list rows on the queue table or lbnl:", [(r["order"], r["slug"], r["tables"]) for r in lst if re.search("lbnl|queue", r["slug"] + r["tables"], re.I)])
print("list rows on grid_stress_yearly:", [(r["order"], r["slug"]) for r in lst if "grid_stress" in r["tables"]])
print("list rows on generation_mix_hourly_profile:", [(r["order"], r["slug"]) for r in lst if "generation_mix_hourly_profile" in r["tables"]])
print("list rows of candidate ami or util_commercial_price:", [(r["order"], r["slug"], r["candidate"]) for r in lst if re.search("ami|util_commercial_price|hosting", r["candidate"])])


def show(family, slug, md_pat=None):
    p = FIND + "/" + family + "/" + slug
    print("\n=====", family + "/" + slug)
    with open(p + ".csv", encoding="utf-8") as f:
        t = f.read().split("\n")
    n = 0
    while t[n].startswith("#"):
        n += 1
    print("  csv comment lines", n)
    for l in t[n:n + 60]:
        if l.strip():
            print("   ", l[:160])
    m = open(p + ".md", encoding="utf-8").read()
    for l in m.split("\n"):
        if l.startswith("# ") or "The finding" in l or "limit" in l.lower() or (md_pat and re.search(md_pat, l, re.I)):
            print("  md:", l[:600])


for o in ("124", "104", "132", "125", "111"):
    r = by[o]
    show(r["family"], r["slug"], "capacity|widen|2022 codes|nominal|What commercial|advanced|title")
for o in ("118",):
    r = by[o]
    show(r["family"], r["slug"], "month|December")

# the two event drafts no longer on the list: were their tables written after the draft?
for name in ("d13_result_public.csv",):
    n, rows = load(PARTD + "/" + name)
    for r in rows:
        if r["slug"] in ("cold-2026-fla", "east-heat-2025-car"):
            print("\n", name, r["slug"], "table_written_after_draft:", r["table_written_after_draft"], "| years_differ:", r["years_differ_from_draft_csv"])
tot = collections.Counter(); chg = collections.Counter()
for path in (DIR + "/working/d9_result.csv", PARTD + "/d13_result_public.csv", PARTD + "/d16_result.csv"):
    n, rows = load(path)
    for r in rows:
        if r["slug"] in ("cold-2026-fla", "east-heat-2025-car"):
            continue
        tot[r["table_written_after_draft"]] += 1
        chg[(r["table_written_after_draft"], r["years_differ_from_draft_csv"])] += 1
print("the 147: table written after the draft:", dict(tot))
print("  by (written after, years that differ):", dict(chg))
t = open("C:/Users/Shared/Documents/erw-w2d/site/lib/reviewer.ts", encoding="utf-8").read()
print("\nreviewer.ts lines with pjm:", [l.strip()[:200] for l in t.split("\n") if re.search("pjm", l, re.I)][:4])
md = open(MD, encoding="utf-8").read().split("\n")
print("\nmd lines naming a held grid or region word (line numbers only, with the word):")
for i, l in enumerate(md, 1):
    for m in re.finditer(r"New York|New England|Midwest|\bCentral\b|NYISO|MISO|ISO-NE|\bSPP\b|Southwest Power|Midcontinent", l):
        print("  ", i, m.group(0), "|", l[:70].replace("|", "/"))
        break
