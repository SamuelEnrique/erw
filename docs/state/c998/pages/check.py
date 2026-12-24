"""Chain 998 (session 42120): the composed pages against the store. Exit 0 when clean; no model call, a second or two.

1. the file is JSON, holds the pages of brief.md, and every mark ([S65], [T5], [a]) is listed in sources.of with the store's address; none stands there unused
2. a figure that stands before a mark is held by a source of that mark (the store's claims and words, the report's lines) or, with [a], by a sums file or the report
3. a headline of at most 25 words, a text of at most 75, no long dash, no closed host, no grid operator that may give no figure
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "editions"))
import check as ed  # noqa: E402

PAGES = "niche wait late map trends cost return compare exit rules capital investors first startups buyers believe unknown sources full".split()
AT = os.path.join(HERE, "on-site-power-for-ai-datacenters.pages.json")


def strings(x, at=""):
    if isinstance(x, str):
        yield at, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from strings(v, f"{at}.{k}" if at else k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from strings(v, f"{at}.{i}")


def main():
    p = json.loads(ed.read(AT))
    by, urls = ed.held()
    bad = [f"no page {k}" for k in PAGES if k not in p]
    own = set()
    for f in [os.path.join(HERE, "sums.md")] + [os.path.join(HERE, "..", "editions", n + "_sums.md") for n in ("seed", "infra", "lab")]:
        own |= ed.figs(ed.read(f))
    for line in ed.read(os.path.join(ed.AG, "aipower_v4_after.md")).split("## References")[0].split("\n"):
        if "[a]" in line or line.startswith("|"):
            own |= ed.figs(line)
    listed = {q["id"]: q for q in p.get("sources", {}).get("of", [])}
    used, words = set(), 0
    for at, s in strings({k: v for k, v in p.items() if k not in ("sources", "about")}):
        words += len(s.split())
        marks = ed.IDS.findall(s)
        used |= {i for m in marks for i in m.split(", ")} - {"a"}
        last = 0
        for m in ed.IDS.finditer(s):
            ids = set(m.group(1).split(", "))
            ok = set().union(*(by.get(i, set()) for i in ids if i != "a")) | (own if "a" in ids else set())
            for f in sorted(ed.figs(s[last:m.start()])):
                if f in ed.SMALL or re.fullmatch(r"20[0-4]\d", f) or f in ok or f.rstrip("0").rstrip(".") in ok:
                    continue
                bad.append(f"{at}: {f} not held by {', '.join(sorted(ids))}: {s[max(last, m.start() - 90):m.start()]}")
            last = m.end()
        n = len(ed.IDS.sub("", s).split())
        if at.split(".")[-1] == "head" and n > 25:
            bad.append(f"{at}: a headline of {n} words")
        elif n > 75:
            bad.append(f"{at}: {n} words in one block")
        if chr(0x2014) in s or chr(0x2013) in s:
            bad.append(f"{at}: a long dash")
        if re.search(r"\b(PJM|MISO|NYISO|ISO-NE|ISO New England|SPP)\b", s):
            bad.append(f"{at}: names a grid operator that may give no figure")
    for i in sorted(used - set(listed)):
        bad.append(f"{i}: used, not in sources.of")
    for i, q in listed.items():
        if i not in used:
            bad.append(f"{i}: in sources.of, not used")
        if i not in urls or q.get("url") != urls[i]:
            bad.append(f"{i}: not the store's address")
        if ed.closed.shut(q.get("url", "")):
            bad.append(f"{i}: a closed host")
    print(f"{len(p)} keys, {words} words, {len(used)} sources, {len(bad)} to look at")
    for b in bad:
        print("  -", b)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
