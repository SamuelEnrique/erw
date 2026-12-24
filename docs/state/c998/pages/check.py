"""Chain 998 (session 42120): the composed pages against the store. Exit 0 when clean; no model call, a second or two.

    check.py [FILE.pages.json]     the file beside this script when none is named

1. the file is JSON, holds the pages of brief.md, and every mark ([S65], [T5], [a]) is listed in sources.of with the store's address; none stands there unused
2. every figure is held by a source: one that stands before a mark, by a source of that mark; one in a row (a number, or a cell with no mark of its own), by a mark of the row, or else of the `source` line of the block it stands in. With [a], by a sums file or the report. A figure with none of these is told
3. a headline of at most 25 words, a deck of at most two sentences, a text of at most 70 words, no long dash, no closed host, no source that was taken out, no "we", no grid operator that may give no figure
What it cannot judge (a wrong state, a word too strong) is a reader's. It is weak on [a]: any figure of the report's tables or the sums files passes there, so that about half of the wrong figures tried beside an [a] were let through (24 December 2026). Our own sums need a reader too."""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ED = os.path.join(HERE, "..", "editions")
_s = importlib.util.spec_from_file_location("c998_editions_check", os.path.join(ED, "check.py"))      # by its path: both files are named check.py
ed = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ed)

PAGES = "niche wait sellers late map trends cost return compare exit rules capital investors first startups buyers believe unknown sources full".split()
AT = os.path.join(HERE, "on-site-power-for-ai-datacenters.pages.json")
OUT = {"S60", "S605", "S606", "S615"}      # on hosts found closed after the store was made
ISO = re.compile(r"\d{4}-\d\d(-\d\d)?")
PLAIN = {"c", "kind", "key", "from", "to", "step", "min", "max", "file"}      # fields for the drawing, not for a reader; a range's ends stand in its words


def strings(x, at=""):
    if isinstance(x, str):
        yield at, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from strings(v, f"{at}.{k}" if at else k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from strings(v, f"{at}.{i}")


def marks(x):
    return {i for _, s in strings(x) for m in ed.IDS.findall(s) for i in m.split(", ")}


def number(f):
    return ("%g" % f) if abs(f) < 1e6 else str(int(f))


def held_by(f, ids, by, own):
    ok = set().union(*(by.get(i, set()) for i in ids if i != "a"))
    if float(f) and any(number(float(f) * k) in ok for k in (1000, .001)):      # 1.2 GW told as 1,200 MW; by the source beside it only, never by the wide pool of [a]
        return True
    ok |= own if "a" in ids else set()
    return f in ed.SMALL or bool(re.fullmatch(r"20[0-4]\d", f)) or f in ok or bool({g for g in ok if "." in g + f and g.rstrip("0").rstrip(".") == f.rstrip("0").rstrip(".")})


def figures(x, at, near, by, own, bad):
    """near: the marks a figure without its own mark rests on."""
    if isinstance(x, dict):
        here = marks(x.get("source", "")) or marks([v for v in x.values() if isinstance(v, str)]) or near
        for k, v in x.items():
            if k not in PLAIN:      # a headline and a title carry no mark: they rest on their block's
                figures(v, f"{at}.{k}" if at else k, marks(x) if k in ("head", "title", "unit") else here, by, own, bad)
    elif isinstance(x, list):
        flat = [v for v in x if isinstance(v, (str, int, float))]
        here = (marks(flat) if len(flat) > 1 and not all(isinstance(v, str) and len(v.split()) > 14 for v in flat) else set()) or near
        for i, v in enumerate(x):
            figures(v, f"{at}.{i}", here, by, own, bad)
    elif isinstance(x, bool) or x is None:
        return
    elif isinstance(x, (int, float)):
        f = number(x).lstrip("-")
        if not held_by(f, near, by, own):
            bad.append(f"{at}: the number {f} not held by {', '.join(sorted(near)) or 'any mark near it'}")
    elif not ISO.fullmatch(x):
        last = 0
        for m in ed.IDS.finditer(x):
            ids = set(m.group(1).split(", "))
            for f in sorted(ed.figs(x[last:m.start()])):
                if not held_by(f, ids, by, own):
                    bad.append(f"{at}: {f} not held by {', '.join(sorted(ids))}: {x[max(last, m.start() - 90):m.start()]}")
            last = m.end()
        rest = near | (marks(x) if last else set())
        for f in sorted(ed.figs(x[last:])):
            if not held_by(f, rest, by, own):
                bad.append(f"{at}: {f} not held by {', '.join(sorted(rest)) or 'any mark near it'}: {x[last:][:90]}")


def main(path=None):
    p = json.loads(ed.read(path or AT))
    by, urls = ed.held()
    urls = {k: u.rstrip(".") for k, u in urls.items()}      # a reference line ends in a full stop
    bad = [f"no page {k}" for k in PAGES if k not in p]
    own = set()
    for f in [os.path.join(HERE, "sums.md")] + [os.path.join(ED, n + s + "_sums.md") for n in ("seed", "infra", "lab") for s in ("", "_after")]:
        own |= ed.figs(ed.read(f))
    for line in ed.read(os.path.join(ed.AG, "aipower_v4_after.md")).split("## References")[0].split("\n"):
        if "[a]" in line or line.startswith("|"):
            own |= ed.figs(line)
    listed = {q["id"]: q for q in p.get("sources", {}).get("of", [])}
    body = {k: v for k, v in p.items() if k not in ("sources", "about")}
    used, words = marks(body) - {"a"}, 0
    for k, v in body.items():
        figures(v, k, set(), by, own, bad)
    for at, s in strings(body):
        words += len(s.split())
        plain = ed.IDS.sub("", s)
        n, last = len(plain.split()), at.split(".")[-1]
        if last == "head" and n > 25:
            bad.append(f"{at}: a headline of {n} words")
        elif n > 70:
            bad.append(f"{at}: {n} words in one block")
        if last == "deck" and len(re.findall(r"[.?!](?=\s+[A-Z]|\s*$)", plain)) > 2:
            bad.append(f"{at}: a deck of more than two sentences")
        if chr(0x2014) in s or chr(0x2013) in s:
            bad.append(f"{at}: a long dash")
        if re.search(r"\b(PJM|MISO|NYISO|ISO-NE|ISO New England|SPP)\b", s):
            bad.append(f"{at}: names a grid operator that may give no figure")
        if re.search(r"\b[Ww]e\b", s):
            bad.append(f"{at}: says we")
    for i in sorted(used & OUT):
        bad.append(f"{i}: a source that was taken out")
    for i in sorted(used - set(listed)):
        bad.append(f"{i}: used, not in sources.of")
    for i, q in listed.items():
        if i not in used:
            bad.append(f"{i}: in sources.of, not used")
        if i not in urls or q.get("url") != urls[i]:
            bad.append(f"{i}: not the store's address")
        if ed.closed.shut(q.get("url", "")):
            bad.append(f"{i}: a closed host")
        if not q.get("title") or not q.get("publisher"):
            bad.append(f"{i}: no title or no publisher")
    print(f"{len(p)} keys, {words} words, {len(used)} sources, {len(bad)} to look at")
    for b in bad:
        print("  -", b)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
