#!/usr/bin/env python3
"""Chain 996: the checked startup cells of every gatherer joined into one file for the writer, each page with a
source id from S201 up (the market store's ids end below that).

    python docs/state/c996/store_build.py CHECKED.json [CHECKED.json ...]

Writes docs/state/c996/store/startups_checked.json and startups_checked.md. Reads only cells a second reader marked
right (the output of cells_check.py join). No model call, no page read.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "store")
CELLS = ("place", "founded", "founders", "problem", "solution", "people", "raised_total", "status", "us_work")
FIRST = 201


# Hosts whose terms of use bar automated readers, as the gatherers read them on 24 December 2026 (their notes hold
# the words). A robots file may allow what terms forbid, and a host's first page is read before its terms are seen:
# a cell that rests on such a page is not kept.
BARRED = ("dandelionenergy.com", "cthermal.com", "elementalimpact.com", "primary.vc", "bvp.com", "collabfund.com",
          "quaise.com", "mazamaenergy.com", "thinkgeoenergy.com", "substack.com", "prnewswire.com",
          "blog.humbaventures.com")      # the last is a Substack under its own name: the same terms, not read


def barred(url):
    host = url.split("//", 1)[-1].split("/", 1)[0].lower()
    return any(host == b or host.endswith("." + b) for b in BARRED)


def main(paths):
    startups, refused, dropped, permission, by_name = [], [], [], [], {}
    for p in paths:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for s in d.get("startups", []):
            for k in list(s["cells"]):
                if barred(s["cells"][k]["url"]):
                    refused.append({"id": f"{s['name']}|{k}", "mark": "not kept", "reason": "its page is on a host whose terms bar automated readers"})
                    del s["cells"][k]
                    s.setdefault("not_found", {})[k] = "the only page read is on a host whose terms bar automated readers"
            shut = lambda r: barred(r["url"]) or barred((r.get("more") or {}).get("url", ""))
            kept = [r for r in s["rounds"] if not shut(r)]
            refused += [{"id": f"{s['name']}|round", "mark": "not kept", "reason": "its page is on a host whose terms bar automated readers"} for r in s["rounds"] if shut(r)]
            s["rounds"] = kept
            old = by_name.get(s["name"])
            if old is None:
                s["gathered_in"] = os.path.basename(p)
                by_name[s["name"]] = s
                startups.append(s)
                continue
            # a later gatherer's rows for a company already gathered: its cells fill what is missing, its rounds are added
            old["gathered_in"] += ", " + os.path.basename(p)
            mend = os.path.basename(p).startswith("m")      # a mender's file: its cell replaces the one it mends
            for k, c in s["cells"].items():
                if mend or k not in old["cells"]:
                    old["cells"][k] = c
                    (old.get("not_found") or {}).pop(k, None)
            same = lambda a, b: a.get("date", "")[:4] == b.get("date", "")[:4] and a.get("amount", "") == b.get("amount", "")
            for r in s["rounds"]:
                twin = [o for o in old["rounds"] if same(o, r)]
                if twin and mend:
                    old["rounds"] = [o for o in old["rounds"] if not same(o, r)] + [r]
                elif not twin:
                    old["rounds"].append(r)
            old["rounds"].sort(key=lambda r: r.get("date", ""))
        refused += d.get("refused", [])
        dropped += d.get("dropped", [])
        permission += d.get("permission", [])
    ids, order = {}, []

    def sid(url, publisher):
        url = url.strip()
        if url not in ids:
            ids[url] = f"S{FIRST + len(order)}"
            order.append((ids[url], publisher or "", url))
        return ids[url]

    for s in startups:
        for k in CELLS:
            c = s["cells"].get(k)
            if c:
                c["sid"] = sid(c["url"], c.get("publisher"))
        for r in s["rounds"]:
            r["sid"] = sid(r["url"], r.get("publisher"))
            if r.get("more"):
                r["more"]["sid"] = sid(r["more"]["url"], r["more"].get("publisher"))
    doc = {"startups": startups, "sources": [{"id": i, "publisher": pub, "url": u} for i, pub, u in order], "refused": refused, "dropped": dropped, "permission": permission}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "startups_checked.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    L = ["# The checked startup cells (chain 996)", "",
         f"{len(startups)} companies, {sum(len(s['cells']) for s in startups)} profile cells and {sum(len(s['rounds']) for s in startups)} rounds, each read on its page and marked right by a second reader. A cell that is missing was not found on a primary page or was refused by the second reader. The words after each value are the page's own.", ""]
    for s in startups:
        L += [f"## {s['name']}", "", f"In the niche: {s.get('in_niche', '')}", ""]
        for k in CELLS:
            c = s["cells"].get(k)
            if c:
                L.append(f"- **{k}** [{c['sid']}] (as of {c.get('as_of', 'the page')}): {c['value']}")
                L.append(f"  - page's words: \"{c['said']}\"")
            else:
                L.append(f"- **{k}**: not given ({(s.get('not_found') or {}).get(k, 'no primary page found')})")
        L.append("")
        if s["rounds"]:
            L.append("Rounds, oldest first:")
            L.append("")
            for r in s["rounds"]:
                both = r["sid"] + (", " + r["more"]["sid"] if r.get("more") else "")
                L.append(f"- {r.get('date', '')} | {r.get('kind', '')} | {r.get('amount', '')} | lead: {r.get('lead') or 'not named'} | investors: {', '.join(r.get('investors') or []) or 'not named'} [{both}]")
                L.append(f"  - page's words: \"{r['said']}\"")
                if r.get("more"):
                    L.append(f"  - second page's words [{r['more']['sid']}]: \"{r['more']['said']}\"")
        else:
            L.append("Rounds: none given on a primary page.")
        L.append("")
    L += ["## Sources", ""]
    L += [f"- {i} | {pub} | {u}" for i, pub, u in order]
    L += ["", "## Cells a second reader refused", "", "A cell refused and then written again and marked right stands above under its company, in its mended words. What is listed here and is not above was not kept: the thesis may not state it.", ""]
    L += [f"- {r['id']}: {r.get('mark')}: {r.get('reason', '')}" for r in refused] or ["- none"]
    L += ["", "## Candidates dropped by the gatherers", ""]
    L += [f"- {d.get('name')}: {d.get('why', '')}" for d in dropped] or ["- none"]
    L += ["", "## Pages that need permission (refused by a robots file or by terms; not read)", ""]
    L += [f"- {p.get('url')}: {p.get('why', '')}" for p in permission] or ["- none"]
    with open(os.path.join(OUT, "startups_checked.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    print(f"{len(startups)} companies, {len(order)} pages, {len(refused)} refused cells, {len(dropped)} dropped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
