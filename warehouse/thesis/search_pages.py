#!/usr/bin/env python3
"""Thesis Builder: search the whole saved text of a report's sources (chain 975, session 31033). INTERNAL.

Energy Research Warehouse (ERW). The store holds a passage of each page; the page itself is kept whole where read_page.py left it. A
report that says "no owner says what a unit costs" was wrong twice because its writer searched the passages, and the figure stood in the
page (a prospectus of 840,000 characters). This searches the pages.

  python warehouse/thesis/search_pages.py SOURCES.json WORDS [WORDS ...]      each WORDS is a phrase, any case; a hit prints the source and its words

course_check.py runs the same search for every "answers" entry that says a thing is absent: hits(). No network, no model call.
"""
import json
import os
import re
import sys

import read_page as rp

SPACE = re.compile(r"\s+")
_TEXT = {}


def whole(url):
    """The page's saved text in one line, or None when this machine holds none."""
    if url not in _TEXT:
        path = os.path.join(rp.STORE, rp.key_of(url) + ".json")
        text = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
            text = SPACE.sub(" ", rec.get("text") or "") if rec.get("ok") else None
        _TEXT[url] = text or None
    return _TEXT[url]


def hits(src, words, each=3, room=110):
    """{source id: [the words round each hit]} over the whole pages, and the ids whose page is not held here."""
    pats = [re.compile(r"(?<!\w)" + r"\s+".join(re.escape(p) for p in w.split()) + r"(?!\w)" if re.match(r"\w", w) and re.search(r"\w$", w)
                       else r"\s*".join(re.escape(p) for p in w.split()), re.I) for w in words if w.strip()]
    found, missing = {}, []
    for i, s in src.items():
        text = whole(s["url"])
        if text is None:
            missing.append(i)
            continue
        got = [text[max(0, m.start() - room):m.end() + room] for p in pats for m in list(p.finditer(text))[:each]]
        if got:
            found[i] = got
    return found, missing


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f_:
        src_ = json.load(f_)
    found_, missing_ = hits(src_, sys.argv[2:])
    for i_, got_ in found_.items():
        print(f"{i_}  {src_[i_]['url'][:110]}")
        for g_ in got_:
            print("    ... " + g_)
    print(f"{len(found_)} of {len(src_)} sources hold it" + (f"; not saved here: {', '.join(missing_)}" if missing_ else ""))
