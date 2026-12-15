"""Chain 900, part E (session 21036): Exelon's large-load and data-center pipeline as each quarter's earnings slides
(Form 8-K Item 2.02, exhibit 99.2) print it, from the 12 decks sec_slides.py saved under runs/c900/raw_exelon/ (filed
21 February 2024 to 30 October 2026). No request. Each figure is taken only by a pattern that holds its own words, and
the words are printed beside it, so a figure traces to the slide's text. The measure is named as the deck names it:
the decks change it (expected data-center growth, anticipated large load, committed, high probability, future
pipeline), and nothing here adds one measure to another or carries one across a change.
    python -I runs/c900/sec_pipe/exelon_pipeline.py            prints the rows
    python -I runs/c900/sec_pipe/exelon_pipeline.py --csv OUT  also writes them (header lines name the source)
"""
import csv
import datetime as dt
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "raw_exelon")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING

# (measure, scope, bound, pattern, group of the GW figure); a pattern with several figures is listed once a figure
PATS = [
    ("expected data center growth", "Exelon", "more than", r"(\d+)\+ GW of expected data center growth within Exelon.s service territory", 1),
    ("identified potential data center growth", "Exelon", "more than", r"(\d+)\+ GW of identified potential data center growth within Exelon.s service territory", 1),
    ("high-density load projects in the engineering queue (over 30 projects, eventual demand)", "ComEd", "more than",
     r"over 30 high-density load projects which represent over (\d+) GWs of eventual demand in ComEd engineering queue", 1),
    ("anticipated large load customer growth", "Exelon", "more than", r"(\d+)\+ GW\(\d\) of anticipated large load customer growth", 1),
    ("large load pipeline, as of Q4 2024", "Exelon", "more than", r"Q4 pipeline of (\d+)\+ GW\(\d\) of anticipated large load", 1),
    ("additional load undergoing analysis and design", "Exelon", "about", r"(\d+) GW of additional load in Q\d 20\d\d now undergoing analysis and design", 1),
    ("of which phase 1 load in a cluster study", "ComEd", "about", r"Includes (\d+) GW of [Pp]hase 1 load being studied as a part of a", 1),
    ("of which other phase 1 additions in 2025", "Exelon", "about", r"Includes \d+ GW of [Pp]hase 1 load being studied as a part of a .{0,40}?along with (\d+) GW of other", 1),
    ("large load pipeline", "Exelon", "more than", r"Large load pipeline increasing to (\d+)\+ GW", 1),
    ("data center pipeline, year to date", "Exelon", "more than", r"(\d+)\+ GW\(\d\) and growing data center pipeline", 1),
    ("committed large load pipeline", "Exelon", "about", r"securing ~\d+% of ~(\d+) GW large load committed pipeline", 1),
    ("share of the committed pipeline secured with Transmission Security Agreements (percent)", "Exelon", "about",
     r"securing ~(\d+)% of ~\d+ GW large load committed pipeline", 1),
    ("committed data center pipeline, as of Q4 2025 (excludes other large load projects)", "Exelon", "about",
     r"Committed data center pipeline of ~(\d+) GW \(excludes \d+ GW of other large load projects\)", 1),
    ("other large load projects excluded from it", "Exelon", "about", r"Committed data center pipeline of ~\d+ GW \(excludes (\d+) GW of other large load projects\)", 1),
]
HP = (r"ComEd ~(\d+) GW Advanced phases of design or backed by FERC-approved TSAs \(~(\d+)% with TSAs, backed by ~\$([\d.]+)B in "
      r"collateral\) ?MidAtlantic ~(\d+) GW ~(\d+) GW High Probability Load ComEd ~(\d+) GW Within current or future cluster studies "
      r"\(2026 and 2027 conclusion\) ?MidAtlantic ~(\d+) GW Future Pipeline ~(\d+) GW")
HP_ROWS = [("high probability load: advanced phases of design or backed by FERC-approved TSAs", "ComEd", 1),
           ("share of it with TSAs (percent)", "ComEd", 2),
           ("collateral backing the TSAs (USD billion)", "ComEd", 3),
           ("high probability load", "Mid-Atlantic", 4),
           ("high probability load", "Exelon", 5),
           ("future pipeline: within current or future cluster studies (2026 and 2027 conclusion)", "ComEd", 6),
           ("future pipeline", "Mid-Atlantic", 7),
           ("future pipeline", "Exelon", 8)]


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s.replace("’", "'"))


def quarter_reported(filed):
    y, m = int(filed[:4]), int(filed[5:7])
    q = (m - 1) // 3  # a deck filed in a quarter reports the one before
    return f"Q4 {y - 1}" if q == 0 else f"Q{q} {y}"


def rows():
    out = []
    for x in sorted(json.load(open(os.path.join(RAW, "slides.json"))), key=lambda y: y["filed"]):
        t = text_of(os.path.join(RAW, x["file"]))
        base = dict(deck_filed=x["filed"], quarter_reported=quarter_reported(x["filed"]), source_url=x["url"])
        found = 0
        for measure, scope, bound, pat, g in PATS:
            m = re.search(pat, t)
            if m:
                found += 1
                unit = "percent" if "(percent)" in measure else "GW"
                out.append(dict(base, measure=measure, scope=scope, bound=bound, value=m.group(g), unit=unit, x_words=m.group(0)))
        m = re.search(HP, t)
        if m:
            for measure, scope, g in HP_ROWS:
                found += 1
                unit = "percent" if "(percent)" in measure else ("USD billion" if "USD billion" in measure else "GW")
                out.append(dict(base, measure=measure, scope=scope, bound="about", value=m.group(g), unit=unit, x_words=m.group(0)))
        if not found:
            out.append(dict(base, measure="(no pipeline figure in the deck's text)", scope="", bound="", value="", unit="", x_words=""))
    return out


if __name__ == "__main__":
    rs = rows()
    for r in rs:
        print(f"{r['deck_filed']} ({r['quarter_reported']}) {r['scope']:<12} {r['bound']:<9} {r['value']:>5} {r['unit']:<11} {r['measure']}")
    print(f"{len(rs)} rows from {len({r['deck_filed'] for r in rs})} decks")
    if "--csv" in sys.argv:
        p = sys.argv[sys.argv.index("--csv") + 1]
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        head = ["# Energy Research Warehouse (ERW): Exelon's large-load and data-center pipeline as its quarterly earnings slides print it (INTERNAL: outside coverage, the live set and every release; read by no page)",
                "# Shape: one row a figure and deck. The measure is the deck's own; the decks change it, and no row is added to another or carried across a change. bound: the deck's own sign (+ is 'more than', ~ is 'about').",
                f"# Retrieved: {now} (UTC) by runs/c900/sec_pipe/exelon_pipeline.py (chain 900, session 21036) from the 12 decks saved under runs/c900/raw_exelon/ by runs/c900/sec_slides.py (fetched 2026-12-15 06:15 UTC), through warehouse/connectors/sec_edgar.py's client",
                "# Source: sec:edgar Exelon Corporation, Form 8-K (Item 2.02) exhibit 99.2, earnings conference call presentations, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001109357",
                "# License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher)."]
        with open(p, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=["deck_filed", "quarter_reported", "scope", "measure", "bound", "value", "unit", "source_url", "x_words"], lineterminator="\n")
            w.writeheader()
            w.writerows(rs)
        print(f"{p}: {len(rs)} rows")
