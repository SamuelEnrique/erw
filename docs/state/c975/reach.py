"""Chain 975: which checked events of the store a run is never offered, and why it matters. For every niche the events of the last twelve
months that a second reader went through are registered as a run registers them; each one not offered is printed, and the key figures
(figures.json) and the events the year cannot be told without (must.json) among them are marked. Exit 1 when a marked one is lost.
Usage: python docs/state/c975/reach.py"""
import datetime as dt
import json
import os
import re
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "warehouse", "thesis"))
import build as tb  # noqa: E402
import events as ev  # noqa: E402
import store_run as st  # noqa: E402

today, bad = dt.date.today(), 0
named = {n: json.load(open(os.path.join(st.STORE, n + ".json"), encoding="utf-8")) for n in ("figures", "must")}
for key in sorted(f[:-5] for f in os.listdir(os.path.join(st.STORE, "events")) if f.endswith(".json")):
    r = tb.Researcher.__new__(tb.Researcher)
    r.sources, r.erw, r.log = {}, {}, lambda *_: None
    path = os.path.join(st.STORE, "events", key + ".json")
    store, pages = ev.load_store(path), ev.load_pages(path)
    st.set_aside({"key": key, "companies": []}, store, lambda *_: None)
    offered = ev.register(r, store, today, pages=pages) + ev.register(r, store, today, pages=pages, older=True)
    start = lambda e: (e["date"], re.sub(r"(?i)\bdata (center)", r"data\1", e["what"])[:40])  # noqa: E731
    have = {start(e) for e in offered}
    lost = [e for e in store["events"] if ev.in_span(e["date"], today) and (e.get("state") or {}).get("checked") and start(e) not in have]
    print(f"{key}: {len(offered)} offered, {len(lost)} checked events of the year not offered")
    for e in lost:
        mark = [n for n, d in named.items() if any(x["date"] == e["date"] and e["what"].startswith(x["event"]) for x in d.get(key) or [])]
        bad += len(mark)
        print("  ", e["date"], "rank", e.get("rank"), "/".join(mark).upper(), e["what"][:130])
    # an event a mender rewrote no longer opens as the side list names it (crude try 5: two must events left out by weight for it)
    aside_ = json.load(open(os.path.join(st.STORE, "aside.json"), encoding="utf-8")).get(key) or {}
    for n, d in [*named.items(), ("ranks", {key: aside_.get("ranks") or []})]:
        for x in d.get(key) or []:
            if sum(e["date"] == x["date"] and e["what"].startswith(x["event"]) for e in store["events"]) != 1:
                bad += 1
                print("   NOT ONE EVENT", n, x["date"], x["event"])
sys.exit(1 if bad else 0)
