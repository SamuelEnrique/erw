"""Chain 998: the terms of use of every host the report and its store cite (the page reader obeys robots files; it does not read terms).

    terms_check.py find     for each host: its front page, the terms pages its links name (or the usual addresses), each read by read_page.py; writes runs/c998/terms/found.json
    terms_check.py words    the sentences of those pages that speak of robots, spiders, scraping, automated means, AI or data mining -> runs/c998/terms/words.md, for a person or an agent to judge

At most five requests a host, hosts side by side, one host never asked twice at once (the reader's own lock). Government hosts are left out: their pages are public records.
No model call. The pages' text stays in runs/ (not published)."""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
from urllib.parse import urljoin, urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
OUT = os.path.join(ROOT, "runs", "c998", "terms")
AG = os.path.join(ROOT, "docs", "state", "c998", "agent", "aipower")
READ = [sys.executable, os.path.join(ROOT, "warehouse", "thesis", "read_page.py")]
GOV = re.compile(r"(\.gov|\.us|\.mil|energia\.pr\.gov|ercot\.com|govdelivery\.com|github\.com|epelectric\.com/none)$")
LINK = re.compile(r"terms|legal|conditions|disclaimer|user-agreement|use-policy|tos\b", re.I)
USUAL = ("/terms", "/terms-of-use", "/terms-of-service", "/terms-and-conditions")
BAR = re.compile(r"robot|spider|scrap|crawl|automated|automatic (?:device|means)|data[- ]?min|harvest|machine learning|artificial intelligence|\bbots?\b|systematic", re.I)


def hosts():
    out = {}
    for name in ("aipower_v4.md", "store4.md", "startups4.md", "funders4.md"):
        with open(os.path.join(AG, name), encoding="utf-8") as f:
            for u in re.findall(r"https?://[^\s)>\]|\"]+", f.read()):
                h = urlparse(u).netloc.lower()
                out.setdefault(h, {"report": 0, "store": 0})["report" if name == "aipower_v4.md" else "store"] += 1
    return {h: n for h, n in out.items() if h and not GOV.search(h)}


def read(*a):
    r = subprocess.run([*READ, *a], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=ROOT, timeout=150)
    return r.returncode, r.stdout, (r.stderr or "")[-300:]


def one(h):
    rec = {"host": h, "terms": [], "why": ""}
    base = f"https://{h}/"
    try:
        code, text, err = read(base, "--links")
        if code:
            rec["why"] = "front page not read: " + (text + err)[-250:].replace("\n", " ")
        links = []
        for m in re.finditer(r"(https?://[^\s|)\"'<>]+|(?<=\s)/[^\s|)\"'<>]*)([^\n]*)", text if not code else ""):
            u = urljoin(base, m.group(1))
            if LINK.search(m.group(0)) and u not in links and not re.search(r"\.(png|jpg|svg|css|js)$", u):
                links.append(u)
        links = sorted(links, key=lambda u: (not re.search(r"terms", u, re.I), len(u)))[:2]
        rec["linked"] = bool(links)
        for u in links or [urljoin(base, p) for p in USUAL]:
            c, t, e = read(u, "--chars", "200000")
            if not c and len(t) > 600:
                rec["terms"].append({"url": u, "text": t})
                if not links:
                    break
            else:
                rec.setdefault("tried", []).append(u)
    except Exception as e:      # one host's trouble is told, never hidden, and stops no other host
        rec["why"] = f"{type(e).__name__}: {e}"[:250]
    return rec


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    F = os.path.join(OUT, "found.json")
    if sys.argv[1] == "find":
        hs = hosts()
        with cf.ThreadPoolExecutor(10) as ex:
            recs = list(ex.map(one, sorted(hs)))
        with open(F, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"hosts": hs, "recs": recs}, f, ensure_ascii=False)
        print(len(hs), "hosts;", sum(bool(r["terms"]) for r in recs), "with a terms page read;", sum(not r["terms"] and not r["why"] for r in recs), "with none found;", sum(bool(r["why"]) for r in recs), "front page not read")
    else:
        x = json.load(open(F, encoding="utf-8"))
        lines, n = [], 0
        for r in x["recs"]:
            for t in r["terms"]:
                hit = []
                for s in re.split(r"(?<=[.;:])\s+|\n+", t["text"]):
                    if BAR.search(s) and s.strip() not in hit:
                        hit.append(s.strip())
                if hit:
                    n += 1
                    c = x["hosts"][r["host"]]
                    lines += [f"## {r['host']} (report {c['report']}, store {c['store']}) {t['url']}", *(f"- {s[:700]}" for s in hit[:12]), ""]
        with open(os.path.join(OUT, "words.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines))
        print(n, "terms pages with such words")
