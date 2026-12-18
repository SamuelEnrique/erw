"""Chain 940 (session 26023): across the eye reads whose verdict files name their Known limits ("known limits: ..."),
how many kept rows each kind of Known limit takes. Reads only.   python -I runs/c940/eye_known_share.py"""
import collections, csv, glob
c = collections.Counter(); tot = reads = kl = 0; names = []
for d in sorted(glob.glob("runs/c940/eye*/kept_60.csv")):
    rows = list(csv.DictReader(open(d, encoding="utf-8")))
    if not any(r["note"].startswith("known limits:") for r in rows):
        continue
    reads += 1; tot += len(rows); names.append(d.replace("\\", "/").split("/")[-2])
    for r in rows:
        if r["verdict"] != "known limits":
            continue
        kl += 1; n = r["note"].lower()
        k = ("WEC's copies with no state" if "wec" in n and "no state" in n else
             "CenterPoint's charts and slides" if "centerpoint" in n else
             "Oncor's slides and Batch Zero classes" if ("oncor" in n or "batch zero" in n) else
             "CMS's charts" if "cms" in n else
             "WEC's footnote naming companies" if "wec" in n else "other")
        c[k] += 1
print(reads, "eye reads:", ", ".join(names))
print(tot, "kept rows,", kl, "Known limits")
for k, v in c.most_common():
    print(f"  {k}: {v}")
