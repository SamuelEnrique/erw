"""Chain 805 (s14505, part D): /internal/findings and /research of the part D worktree's local build, read once as a
stranger (no cookie) and once in the internal view (the cookie jar of /internal/unlock; the token is read from the
worktree's .env.local and never printed). What is counted: each page's status; on /internal/findings the drafts
drawn, the "Read again" lines, their flags and notes against site/data/findings_review.json; dashes; and whether a
line of a held-area draft carries a figure. Usage: python d19_read.py BASE"""
import html
import io
import json
import os
import re
import subprocess
import sys

base = sys.argv[1]
R = "C:/Users/Shared/Documents/erw-w2d/"
O = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
jar = O + "d19_jar.txt"
token = ""
for line in io.open(R + "site/.env.local", encoding="utf-8").read().splitlines():
    if line.startswith("INTERNAL_COSTS_TOKEN="):
        token = line.split("=", 1)[1].strip().strip('"')
assert token, "no internal token in .env.local"


def get(path, cookies):
    args = ["curl", "-s", "-o", O + "d19_page.tmp", "-w", "%{http_code}", "--max-time", "120"]
    if cookies:
        args += ["-b", jar]
    r = subprocess.run(args + [base + path], capture_output=True, text=True, encoding="utf-8")
    body = io.open(O + "d19_page.tmp", encoding="utf-8", errors="replace").read()
    return r.stdout.strip(), body


def words(body):
    main = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", main)))


r = subprocess.run(["curl", "-s", "-o", os.devnull, "-c", jar, "-w", "%{http_code}", "--max-time", "60", base + "/internal/unlock?token=" + token], capture_output=True, text=True)
print("unlock:", r.stdout.strip())
for path in ("/internal/findings", "/research"):
    code, body = get(path, False)
    t = words(body)
    print(f"stranger {path}: {code}; {len(body)} bytes; 'Read again' lines {len(re.findall('data-review-id=', body))}; in review words: {'in review' in t.lower()}")

code, body = get("/internal/findings", True)
io.open(O + "d19_internal_findings.html", "w", encoding="utf-8").write(body)
t = words(body)
print(f"internal /internal/findings: {code}; {len(body)} bytes; dashes {body.count(chr(0x2014)) + body.count(chr(0x2013))}")
site = json.load(io.open(R + "site/data/findings_review.json", encoding="utf-8"))
rows = site["drafts"] if isinstance(site.get("drafts"), dict) else {d["id"]: d for d in site["drafts"]}
drawn = re.findall(r'data-draft-id="([^"]+)"', body)
lines = re.findall(r'<p[^>]*data-review-id="([^"]+)"[^>]*data-review-flags="(\d+)"[^>]*data-review-order="([^"]*)"', body)
notes = re.findall(r'data-review-notes="([^"]+)"', body)
print(f"drafts drawn {len(drawn)} (distinct {len(set(drawn))}); 'Read again' lines {len(lines)}; with a flag {sum(1 for _, n, _ in lines if n != '0')}; with no flag {sum(1 for _, n, _ in lines if n == '0')}; with a note {len(notes)}; with a place on the list {sum(1 for _, _, o in lines if o not in ('', '0'))}")
print(f"the file: drafts {len(rows)}; counts {site.get('counts')}")
wrong = 0
for i, n, o in lines:
    row = rows.get(i)
    if row is None or len(row["flags"]) != int(n):
        wrong += 1
print("lines whose flag count differs from the file's:", wrong, "; drawn drafts with no line:", len([d for d in set(drawn) if d not in {i for i, _, _ in lines}]))
m = re.search(r'<p[^>]*data-review-id="[^"]+"[^>]*>(.*?)</p>', body, re.S)
if m:
    print("first line as drawn:", words(m.group(1))[:400])
held = [i for i, row in rows.items() if "held_area" in row.get("notes", [])]
fig = 0
for i in held:
    m = re.search(r'<p[^>]*data-review-id="' + re.escape(i) + r'"[^>]*>(.*?)</p>', body, re.S)
    if m and re.search(r"\d[\d,]*\.\d", words(m.group(1)).split("what was measured")[0]):
        fig += 1
print(f"held-area drafts in the file {len(held)}; their lines with a decimal figure before the hover text: {fig}")
code, body = get("/research", True)
t = words(body)
print(f"internal /research: {code}; {len(body)} bytes; 'Read again' lines {len(re.findall('data-review-id=', body))}; dashes {body.count(chr(0x2014)) + body.count(chr(0x2013))}; title {re.search(r'<title>([^<]*)</title>', body).group(1) if re.search(r'<title>([^<]*)</title>', body) else '?'}")
os.remove(O + "d19_page.tmp")
os.remove(jar)
