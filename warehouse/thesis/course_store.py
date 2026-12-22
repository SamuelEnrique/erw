#!/usr/bin/env python3
"""Thesis Builder: a niche's checked store as one text a writer reads whole (chain 975, session 31025, 22 December 2026). INTERNAL.

Energy Research Warehouse (ERW). Chain 995 gave its writers the notes of the tool's own first call, less its rules. Those notes cut a page's
passage at a length and number the sources anew each time. Here the text is made from the store itself: every checked cell, every passage
whole, and a source keeps its number from one version of a report to the next (ids.json in the work folder), so that an editor's report and
the one before it cite one page by one number. Nothing unchecked is given.
"""
import json
import os
import re

import fill as fl
import store_run as st

SPAN = "The twelve months of this report run from {a} to {b}."


class Ids:
    """A page's number, kept from one version to the next."""

    def __init__(self, path):
        self.path = path
        self.of = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
        self.used = []

    def __call__(self, url):
        if url not in self.of:
            self.of[url] = f"S{len(self.of) + 1}"
        if url not in self.used:
            self.used.append(url)
        return self.of[url]

    def save(self):
        with open(self.path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(self.of, f, indent=0, ensure_ascii=False)
            f.write("\n")


def ok(x):
    return isinstance(x, dict) and bool(x.get("checked"))


def text(key, comp, year, today, ids_path, series=(), tables=(), folder=None):
    """(the text, {S id: {"url", "title", "said": [passages], "claims": [what the store says of it]}})."""
    ids, src = Ids(ids_path), {}
    year, comp = json.loads(json.dumps(year)), json.loads(json.dumps(comp))
    st.set_aside(comp, year, lambda *_: None, folder)
    figures = {}
    side = os.path.join(folder or st.STORE, "figures.json")
    if os.path.exists(side):
        figures = json.load(open(side, encoding="utf-8"))

    def cite(url, said, claim, title="", publisher="", read=""):
        i = ids(url)
        s = src.setdefault(i, {"url": url, "title": "", "publisher": "", "read": "", "said": [], "claims": []})
        s["title"], s["publisher"], s["read"] = s["title"] or title, s["publisher"] or publisher, max(s["read"], read)
        for w, t in (("said", said), ("claims", claim)):
            if t and t not in s[w]:
                s[w].append(t)
        return f"[{i}]"

    def event(e):
        c = " ".join(dict.fromkeys(cite(s["url"], p, e["what"], s.get("title") or "", "", s.get("retrieved") or "") for s in e["sources"] for p in s.get("passages") or [] if p))
        line = f"- {e['date']} | rank {e.get('rank')} | {e['kind']} | {e['what']} {c}"
        s = e.get("state") or {}
        if ok(s):
            line += f" Where it stands now ({s['is']}, {s.get('date') or e['date']}): {s['what']} " + " ".join(cite(u, s.get("said"), s["what"], "", s.get("publisher") or "", s.get("read") or "") for u in s["pages"])
        return line

    a = today.replace(year=today.year - 1).isoformat()
    evs = [e for e in year["events"] if ok(e)]
    span = [e for e in evs if a[:len(str(e["date"]))] <= str(e["date"])]
    old = [e for e in evs if e not in span]
    keyed = [e for x in figures.get(key) or [] for e in evs if e["date"] == x["date"] and e["what"].startswith(x["event"])]
    out = [f"# The checked store for one niche ({key})", "", f"Niche: {comp['niche']}", f"Geography: {comp['geography']}",
           SPAN.format(a=a, b=today.isoformat()), "",
           "Everything below was read on the page it cites and marked right there by a second reader. Rank 1 is what a principal opens a report for. "
           "The sources at the end give each page's own words: they often hold a figure the lines do not use.", ""]
    if keyed:
        out += ["## The niche's key figures", ""] + [f"- {e['date']} | {e['what']}" for e in keyed] + [""]
    out += [f"## The year's events ({len(span)}), the latest first", ""] + [event(e) for e in span]
    if old:
        out += ["", "## From before the twelve months, still in force, running or needed (never an event of the year)", ""] + [event(e) for e in old]

    def cell(c, k):
        x = c.get(k)
        if isinstance(x, dict) and x.get("applies") is False:
            return f"{k}: none applies ({x.get('why')})"
        if not ok(x):
            return f"{k}: not found on a primary page"
        if k == "round":
            v = st.round_words(x) + (f" (dated {x['date']})" if x.get("date") else "")
        elif k == "status":
            v = x["value"] + (f" ({x['ticker']})" if x.get("ticker") else "")
        elif k == "owner":
            v = ("named investors: " if x.get("as") == "investors" else "") + str(x["value"])
        else:
            v = str(x["value"]) + (f" (as of {x['as_of']})" if x.get("as_of") else "")
        return f"{k}: {v} " + " ".join(cite(u, x.get("said"), f"{c['name']}, {k}: {v}", "", x.get("publisher") or "", x.get("read") or "") for u in x["pages"])

    out += ["", f"## The niche's companies ({len(comp['companies'])})", ""]
    out += ["- **" + c["name"] + "** | " + " | ".join(cell(c, k) for k in ("role", "status", "owner", "round")) for c in comp["companies"]]
    plants = [p for p in comp.get("plants") or [] if ok(p.get("owner"))]
    if plants:
        out += ["", "## Plants and who owns them", ""]
        out += [f"- {p['plant']}: {p['owner']['value']} " + " ".join(cite(u, p["owner"].get("said"), f"{p['plant']}: {p['owner']['value']}", "", p["owner"].get("publisher") or "", p["owner"].get("read") or "")
                                                                    for u in p["owner"]["pages"]) for p in plants]
    if series:
        out += ["", "## Series of ERW tables chosen for this niche (table | entity | variable | unit | span | what it measures)", ""] + ["- " + s for s in series]
    if tables:
        out += ["", "## Other ERW tables with current US series (any that bears on the niche may be used)", ""] + ["- " + t for t in tables]
    out += ["", f"## Sources ({len(src)}): id | title | address | read on | the page's own words", ""]
    for i in sorted(src, key=lambda x: int(x[1:])):
        s = src[i]
        out.append(f"{i} | {s['title'] or s['publisher'] or fl.rp.pg.host_of(s['url'])} | {s['url']} | {s['read']} | " + " // ".join(re.sub(r"\s+", " ", p) for p in s["said"]))
    ids.save()
    return "\n".join(out).replace(chr(0x2014), "-") + "\n", src
