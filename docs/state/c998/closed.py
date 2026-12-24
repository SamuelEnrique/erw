"""Chain 998: no source whose terms of use bar automated readers.
    closed.py scan FILE [FILE ...]     every address in the files that stands on a closed host (closed_hosts.txt); exit 1 when there is one
    closed.py host HOST [HOST ...]     a new host's terms, looked for and read by read_page.py: the sentences on robots, scraping and automated means; exit 0 when the terms were read and hold none
    closed.py scrub FILE [FILE ...]    in the working papers (json): the quoted words of a page on a closed host are taken out, the address stays, so that the record of what was used is kept without the publisher's words
No model call."""
import json
import os
import re
import sys
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
with open(os.path.join(HERE, "closed_hosts.txt"), encoding="utf-8") as f:
    CLOSED = [x.strip() for x in f if x.strip() and x[0] != "#"]
GONE = "(taken out: this host's terms of use bar automated readers; docs/state/c998/hosts_closed.md)"


def shut(u):
    h = urlparse(u).netloc.lower().split(":")[0]
    return next((c for c in CLOSED if h == c or h.endswith("." + c)), None)


def scrub(x):
    """Every dict that names a page on a closed host loses its quoted words; how many."""
    n = 0
    if isinstance(x, dict):
        urls = [v for k, v in x.items() if k in ("url", "final_url") and isinstance(v, str)] + [u for u in x.get("pages") or [] if isinstance(u, str)]
        if any(shut(u) for u in urls):
            for k in ("said", "passage"):
                if isinstance(x.get(k), str) and x[k] != GONE:
                    x[k], n = GONE, n + 1
            if x.get("passages"):
                if x["passages"] != [GONE]:
                    x["passages"], n = [GONE], n + 1
        for v in x.values():
            n += scrub(v)
    elif isinstance(x, list):
        n = sum(scrub(v) for v in x)
    return n


if __name__ == "__main__":
    what, args = sys.argv[1], sys.argv[2:]
    if what == "scan":
        bad = 0
        for p in args:
            with open(p, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    for u in re.findall(r"https?://[^\s)>\]|\"',]+", line):
                        if shut(u):
                            bad += 1
                            print(f"{p}:{i}: {u[:140]}")
        print(bad, "addresses on a closed host in", len(args), "files")
        sys.exit(1 if bad else 0)
    if what == "host":
        import terms_check as tc
        worst = 0
        for h in args:
            if shut(f"https://{h}/"):
                print(h, "| CLOSED, on the list")
                worst = 1
                continue
            r = tc.one(h)
            hit = [(t["url"], s.strip()[:500]) for t in r["terms"] for s in re.split(r"(?<=[.;:])\s+|\n+", t["text"]) if tc.BAR.search(s)]
            print(h, "|", "terms read: " + ", ".join(t["url"] for t in r["terms"]) if r["terms"] else "no terms page found " + r["why"][:150], "|", "no word on automated readers" if r["terms"] and not hit else "")
            for u, s in hit[:8]:
                print("   ", u, "|", s)
            worst = max(worst, 1 if hit or not r["terms"] else 0)
        sys.exit(worst)
    if what == "scrub":
        for p in args:
            with open(p, encoding="utf-8") as f:
                x = json.load(f)
            n = scrub(x)
            if n:
                with open(p, "w", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(x, indent=1, ensure_ascii=False) + "\n")
            print(p, n, "quotations taken out")
