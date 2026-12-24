"""Chain 998 (session 42102): the fifth pass's cells joined to the store.

    p5_join.py PART [PART ...]     every cell a second reader marked right, or whose right words he gave, takes a source id (an address the store has keeps its own; a new one the next number)
                                   -> docs/state/c998/agent/aipower/sources5.json (all sources) and store5.md (the new cells only, by part, each with its id)
A cell without a mark stops the run. A cell marked wrong with no right words is left out and counted. No model call."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AG = os.path.join(HERE, "agent", "aipower")
sys.path.insert(0, HERE)
import closed  # noqa: E402  (the hosts whose terms bar automated readers)


LEFT = {"l36"}      # left out though right: a host whose terms ask consent for any reuse of its words; l23 carries the same facts


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def plain(s):
    return re.sub(r"\s*[\u2013\u2014]\s*", " - ", s or "").strip()


def main(parts):
    src = load(os.path.join(AG, "sources4.json"))
    with open(os.path.join(AG, "aipower_v4_after.md"), encoding="utf-8") as f:
        for i, title, url in re.findall(r"^- (S\d+)\. (.+?)\.? (https?://\S+)$", f.read(), re.M):      # what the corrected copy added
            src.setdefault(i, {"url": url, "title": title, "publisher": "", "read": "2026-12-24", "said": [], "claims": []})
    by = {v["url"].rstrip("/"): k for k, v in src.items()}
    n = max(int(k[1:]) for k in src)
    out, new = ["# The store's fifth pass: what was missing (chain 998, session 42102)", "",
                "Each line was marked by a second reader against its page. The id stands in `sources5.json`.", ""], 0
    for p in parts:
        fill = load(os.path.join(HERE, "fills", p + ".json"))
        mk = load(os.path.join(HERE, "marks", p + "_marks.json"))
        marks = mk["marks"]
        gone = []
        # the second reader's words on the part's table: a row takes its new words, matched by the row's first key; a fix that finds no row stops the run
        for x in [] if fill.get("table_done") else mk.get("table_fixes") or []:
            k = next(iter(fill["table"][0]))
            row = [r for r in fill["table"] if isinstance(x, dict) and r[k] == x.get(k)]
            if not row or not isinstance(x.get("change"), dict):
                print(f"{p}: a table fix to put in by hand (docs/state/c998/fills/{p}.json): {json.dumps(x, ensure_ascii=False)[:300]}")
                return 1
            row[0].update(x["change"])
        out += [f"## {p}", ""]
        for c in fill["cells"]:
            m = marks.get(c["id"])
            if not m or m.get("mark") not in ("right", "wrong"):
                print(f"{p} {c['id']}: no mark")
                return 1
            claim = c["claim"] if m["mark"] == "right" else m.get("right_claim")
            url = m.get("right_url") or c["url"]
            if not claim or closed.shut(url) or c["id"] in LEFT:
                gone.append(c["id"])
                continue
            k = by.get(url.rstrip("/"))
            if not k:
                n, new = n + 1, new + 1
                k = by[url.rstrip("/")] = f"S{n}"
                src[k] = {"url": url, "title": plain(c.get("title")), "publisher": plain(c.get("publisher")), "read": fill["day"], "said": [], "claims": []}
            src[k]["said"].append(plain(c.get("said")))
            src[k]["claims"].append(plain(claim))
            out.append(f"- [{k}] ({c['id']}, {c.get('date') or 'open'}) {plain(claim)}")
        out.append("")
        for key, head in (("table", "A table to print, each row resting on the cells it names"), ("not_found", "Looked for and not found"), ("press_only", "Told only by the press: no figure, no source number")):
            v = fill.get(key)
            if v:
                out += [f"**{head}**", ""] + [f"- {plain(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))}" for x in v] + [""]
        print(p, len(fill["cells"]), "cells,", len(gone), "left out", " ".join(gone))
    with open(os.path.join(AG, "sources5.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(src, indent=1, ensure_ascii=False) + "\n")
    with open(os.path.join(AG, "store5.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out).rstrip() + "\n")
    print(new, "new sources; the last is", f"S{n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
