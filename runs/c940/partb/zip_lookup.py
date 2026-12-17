"""Chain 940, Part B (session 26011): read the SEC's bulk submissions file already on the data machine (warehouse/raw/
sec_edgar/submissions_20261126.zip, asked 26 November 2026 by the SEC connector): find filers by name and list a filer's
10-K, 10-Q and 8-K filings from 2024. No request.
    python -I runs/c940/partb/zip_lookup.py ZIP "NAME REGEX" CIK [CIK ...]
"""
import json, re, sys, zipfile
sys.stdout.reconfigure(encoding="utf-8")
zp, pat, ciks = sys.argv[1], re.compile(sys.argv[2], re.I), [int(c) for c in sys.argv[3:]]
z = zipfile.ZipFile(zp)
names = [n for n in z.namelist() if re.fullmatch(r"CIK\d{10}\.json", n)]
print(f"{len(names)} filers in the file")
for n in names:
    head = z.open(n).read(600).decode("utf-8", "replace")
    m = re.search(r'"name"\s*:\s*"([^"]*)"', head)
    if m and pat.search(m.group(1)):
        print("name match:", n, m.group(1))
for c in ciks:
    d = json.loads(z.read(f"CIK{c:010d}.json"))
    r = d.get("filings", {}).get("recent", {})
    rows = [(r["filingDate"][i], r["form"][i], r["accessionNumber"][i], r.get("items", [""] * len(r["form"]))[i], r["primaryDocument"][i])
            for i in range(len(r.get("form", []))) if r["filingDate"][i] >= "2024-01-01" and r["form"][i] in ("10-K", "10-Q", "8-K", "15-12B", "15-15D", "15-12G")]
    print(f"== {c} {d.get('name')} sic {d.get('sic')}: {len(rows)} filings from 2024")
    for x in sorted(rows):
        print("  ", *x)
