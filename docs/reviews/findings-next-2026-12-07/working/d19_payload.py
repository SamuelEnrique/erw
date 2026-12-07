"""Chain 805 (s14505, part D): counts from the saved /internal/findings page of the local build (d19_internal_findings.html,
18 MB, kept on the data machine and not copied): the review list's states, the lines "Read again" drawn in the HTML
and those in the page's payload (the drafts the browser's filters show), each against site/data/findings_review.json."""
import io
import json
import re

O = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
b = io.open(O + "d19_internal_findings.html", encoding="utf-8").read()
Q = chr(92) + chr(34)
print("bytes:", len(b))
print("drafts given by the review list:", re.findall(r'data-drafts="(\d+)"', b)[:1], "by state:", re.findall(r'data-n="(\w+)">(\d+)', b))
drawn = re.findall(r'<p[^>]*data-review-id="([^"]+)"[^>]*data-review-flags="(\d+)"', b)
print("lines drawn in the HTML:", len(drawn), "with a flag", sum(1 for _, n in drawn if n != "0"), "with none", sum(1 for _, n in drawn if n == "0"), "with a note", len(re.findall(r'data-review-notes="', b)))
pat = re.compile("data-review-id" + re.escape(Q + ":" + Q) + r"(scan-deep-[0-9a-f]+)" + re.escape(Q + "," + Q + "data-review-flags" + Q + ":") + r"(\d+)" + re.escape("," + Q + "data-review-order" + Q + ":") + r"(\d+)")
fl = pat.findall(b)
ids = {i for i, _, _ in fl}
site = json.load(io.open("C:/Users/Shared/Documents/erw-w2d/site/data/findings_review.json", encoding="utf-8"))["drafts"]
print("lines in the page's payload:", len(fl), "distinct drafts", len(ids), "with no flag", sum(1 for x in fl if x[1] == "0"), "with a place on the reading list", sum(1 for x in fl if x[2] != "0"))
print("payload drafts not in the tool's file:", len([i for i in ids if i not in site]), "; the file's drafts not in the payload:", len([i for i in site if i not in ids]))
print("flag count differs from the file:", sum(1 for i, n, o in fl if len(site[i]["flags"]) != int(n)), "; place differs:", sum(1 for i, n, o in fl if int(site[i]["order"]) != int(o)))
print("dashes in the page:", b.count(chr(0x2014)) + b.count(chr(0x2013)))
