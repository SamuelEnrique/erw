"""Chain 900, part E (session 21036): NorthWestern Energy Group's Montana data-center requests as each quarterly earnings
release (Form 8-K Item 2.02, exhibit 99.1) states them, from the 12 releases sec_slides.py saved under
runs/c900/raw_northwestern/ (filed 15 February 2024 to 5 November 2026). No request. Each figure is taken only by a
pattern that holds its own words, and the sentence is printed beside it, so a figure traces to the release's text. The
combined requirement is the company's own figure for the requests it names; nothing here adds one release's figure to
another's, and no wait is made from it.
    python -I runs/c900/sec_pipe/nwe_requests.py            prints the rows
    python -I runs/c900/sec_pipe/nwe_requests.py --csv OUT  also writes them (header lines name the source)
"""
import csv
import datetime as dt
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "raw_northwestern")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING

# the combined requirement: a first-year figure with its timing, and the figure by 2030, in one sentence
COMBINED = (r"(?:[Tt]he|a) combined energy service requirement(?: associated with (?:these|our remaining) (?:letters of intent|development agreements))?"
            r" (?:is |is currently )?expected to be (\d[\d,]*) megawatts beginning in ([a-z]+ \d{4})(, or earlier)?,? with growth of up to"
            r" (approximately )?(\d[\d,]*) megawatts or more by (\d{4})")
# a named request's own figures (the release of 31 July 2025 states Quantica's alone)
QUANTICA = r"Quantica Infrastructure to evaluate .{0,120}?Phase 1 need of (\d[\d,]*) megawatts in (\d{4}) with growth up to (\d[\d,]*) megawatts by (\d{4})"
STAGES = [("letter of intent", r"nonbinding letters? of intent"), ("development agreement", r"development agreements?"),
          ("electric service agreement signed", r"(?:executed|signed|entered into) (?:an |the )?electric service agreements?"),
          ("terminated", r"has been terminated")]
NAMES = ["Sabey", "Atlas", "Quantica"]


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s.replace("’", "'"))


def paragraph(t):
    """The data-center paragraph: from its heading to the next heading the releases use after it. The release of 30 April
    2025 has none and names no data center anywhere in its text."""
    m = re.search(r"(Montana Data Centers|Data Center Development) (.*?)(?= Colstrip Acquisitions| Montana Electric Transmission| \[The remainder| NorthWestern Reports)", t)
    return m.group(2) if m else ""


def rows():
    out = []
    for x in sorted(json.load(open(os.path.join(RAW, "slides.json"))), key=lambda y: y["filed"]):
        t = text_of(os.path.join(RAW, x["file"]))
        p = paragraph(t)
        base = dict(release_filed=x["filed"], source_url=x["url"],
                    names=";".join(n for n in NAMES if n in p),
                    stages=";".join(s for s, pat in STAGES if re.search(pat, p)))
        if not p:
            out.append(dict(base, measure="(no data-center paragraph in the release)", value="", unit="", when="", x_words=""))
            continue
        found = 0
        for m in re.finditer(COMBINED, p):
            found += 1
            words = p[p.rfind(". ", 0, m.start()) + 2: m.end()]  # the whole sentence: it says which requests the figure covers
            out.append(dict(base, measure="combined requirement, first year", value=m.group(1).replace(",", ""), unit="MW",
                            when=m.group(2) + (" or earlier" if m.group(3) else ""), x_words=words))
            out.append(dict(base, measure="combined requirement, by the year named" + (" (about)" if m.group(4) else ""),
                            value=m.group(5).replace(",", ""), unit="MW", when=m.group(6), x_words=words))
        m = re.search(QUANTICA, p)
        if m:
            found += 1
            out.append(dict(base, measure="Quantica, phase 1 need", value=m.group(1), unit="MW", when=m.group(2), x_words=m.group(0)))
            out.append(dict(base, measure="Quantica, growth up to", value=m.group(3).replace(",", ""), unit="MW", when=m.group(4), x_words=m.group(0)))
        if not found:
            out.append(dict(base, measure="(a paragraph, no figure taken)", value="", unit="", when="", x_words=p[:300]))
    return out


if __name__ == "__main__":
    rs = rows()
    for r in rs:
        print(f"{r['release_filed']} {r['names']:<20} {r['stages']:<55} {r['value']:>5} {r['unit']:<3} {r['when']:<22} {r['measure']}")
    print(f"{len(rs)} rows from {len({r['release_filed'] for r in rs})} releases")
    if "--csv" in sys.argv:
        p = sys.argv[sys.argv.index("--csv") + 1]
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        head = ["# Energy Research Warehouse (ERW): NorthWestern Energy's Montana data-center requests as its quarterly earnings releases state them (INTERNAL: outside coverage, the live set and every release; read by no page)",
                "# Shape: one row a figure and release. names and stages are the words found in the release's data-center paragraph. The combined requirement is the company's own figure; no row is added to another and no wait is made from it.",
                f"# Retrieved: {now} (UTC) by runs/c900/sec_pipe/nwe_requests.py (chain 900, session 21036) from the 12 releases saved under runs/c900/raw_northwestern/ by runs/c900/sec_slides.py (fetched 2026-12-15 06:51 UTC), through warehouse/connectors/sec_edgar.py's client",
                "# Source: sec:edgar NorthWestern Energy Group, Inc., Form 8-K (Item 2.02) exhibit 99.1, earnings releases, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001993004&type=8-K",
                "# License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher)."]
        with open(p, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=["release_filed", "names", "stages", "measure", "value", "unit", "when", "source_url", "x_words"], lineterminator="\n")
            w.writeheader()
            w.writerows(rs)
        print(f"{p}: {len(rs)} rows")
