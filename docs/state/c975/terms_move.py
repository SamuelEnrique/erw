"""Samuel's ruling on question 6 (22 December 2026): a checked cell on a site whose terms bar automated readers moves to the company's own page, where the same
release stands, or goes.
  python docs/state/c975/terms_move.py make NICHE    writes terms/NICHE_fill.json from terms/map.json ({old address: {"url", "publisher", "title"}}): a cell is carried
                                                      over only when its passage stands in the new page (or in a page the cell already had); prints what does not
  python docs/state/c975/terms_move.py drop NICHE    after the marks are merged: what still rests on such a site leaves the store, listed in terms/dropped.json
terms/said.json gives a cell another passage of the new page ({"NICHE|name or date|cell|old value's first 40 letters": {"said", and any field to change}}).
fill.py check, sheet and merge go between the two, as for any fill."""
import json, os, sys, re, datetime
sys.path.insert(0, "warehouse/thesis")
import fill as fl, read_page as rp, pages as pg

D = "docs/state/c975/terms/"
load = lambda p, d=None: json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d      # noqa: E731
def save(p, d): open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")      # noqa: E302,E704
barred = lambda u: "terms need permission" in str(pg.never(u) or "")      # noqa: E731


def text_of(u):
    r = rp.read(u)
    return r.get("text") or ""


def place(pages, said):
    """The page a passage is carried to: one the cell already has, or the mapped page of its barred one."""
    for u in [p for p in pages if not barred(p)] + [MAP[p]["url"] for p in pages if p in MAP]:
        if rp.stands(said, text_of(u)):
            return u
    return None


MONTH = {m[:3]: m for m in "January February March April May June July August September October November December".split()}


def strip(said, long):
    """The passage without the wire's dateline: its date alone, with the month whole or as it stood."""
    out = []
    for part in said.split(" ... "):
        if "newswire/" in part.lower():
            head, _, tail = re.split(r"(/ ?PR ?Newswire/)", part, maxsplit=1, flags=re.I) if re.search(r"/ ?PR ?Newswire/", part, re.I) else (part, "", "")
            d = re.search(r"([A-Z][a-z]{2})[a-z]*\.? (\d{1,2}, \d{4})", head)
            tail = tail.strip(" -")
            part = " ... ".join(x for x in ((f"{MONTH[d.group(1)]} {d.group(2)}" if long else d.group(0)) if d else "", tail) if x)
        out.append(part)
    return " ... ".join(x for x in out if x.strip(" ."))


def carry(key, who, cell, value, pages, said):
    o = SAID.get(f"{key}|{who}|{cell}|{str(value)[:40]}") or {}
    u = None
    for said in [o["said"]] if o.get("said") else list(dict.fromkeys([said, strip(said, True), strip(said, False)])):
        u = place(pages, said) if not o.get("url") else (o["url"] if rp.stands(said, text_of(o["url"])) else None)
        if u:
            break
    if not u:
        LEFT.append(f"{who} / {cell}: {str(value)[:70]}" + ("" if any(p in MAP for p in pages) or o else "   (no page known)"))
        return None
    m = next((x for x in MAP.values() if x["url"] == u), {})
    return dict({"url": u, "said": said, "publisher": m.get("publisher", ""), "title": m.get("title", "")}, **{k: v for k, v in o.items() if k not in ("said", "url")})


def make(key):
    comp, year = fl.store_companies(key), fl.store_events(key)
    out = {"key": key, "niche": comp["niche"], "geography": comp["geography"], "by": f"chain 975, {key} terms", "day": rp.today(), "companies": [], "plants": [], "events": []}
    for c in comp["companies"]:
        new = {"name": c["name"]}
        for k in ("role", "status", "owner", "round"):
            x = c.get(k)
            if not isinstance(x, dict) or not any(barred(u) for u in x.get("pages") or []):
                continue
            got = carry(key, c["name"], k, x.get("value"), x["pages"], x.get("said") or "")
            if got:
                keep = {f: x[f] for f in ("value", "ticker", "as", "as_of", "date", "kind", "amount", "investors") if x.get(f)}
                if k == "round":
                    keep.pop("value", None)
                new[k] = {**keep, **got, "publisher": got["publisher"] or x.get("publisher", "")}
                new[k].pop("title")
        if len(new) > 1:
            gap = {g.split(":")[0]: g.split(": ", 1)[-1] for g in c.get("gaps") or []}
            new["not_found"] = {k: gap.get(k, "as the store holds it; not looked for again") for k in ("role", "status", "owner", "round") if k not in new}
            out["companies"].append(new)
    for e in year["events"]:
        bad = any(barred(s["url"]) for s in e["sources"])
        st = e.get("state") or {}
        bad_st = any(barred(u) for u in st.get("pages") or [])
        if not bad and not bad_st:
            continue
        new = {"gap": f"{e['date']} {e['what'][:80]}", **{k: e.get(k) for k in ("date", "what", "kind", "parties", "law", "rank")}}
        if bad:
            clean = next((s for s in e["sources"] if not barred(s["url"]) and s.get("passages")), None)
            got = carry(key, e["date"], "event", e["what"], [s["url"] for s in e["sources"]], (clean or {}).get("passages", [e["said"]])[0] if clean else e["said"])
            if not got:
                continue      # an event that stays on a barred page alone goes, its state with it
            new.update({**got, "publisher": got["publisher"] or (clean or {}).get("title", ""), "title": got["title"] or (clean or {}).get("title", "")})
        if bad_st:
            got = carry(key, e["date"], "state", st.get("what"), st["pages"], st.get("said") or "")
            if got:
                new["state"] = {**{k: st.get(k, "") for k in ("is", "date", "what")}, **got, "publisher": got["publisher"] or st.get("publisher", "")}
                new["state"].pop("title")
        elif bad and st.get("pages"):
            new["state"] = {"is": st["is"], "date": st.get("date", ""), "what": st["what"], "url": st["pages"][0], "said": st["said"], "publisher": st.get("publisher", "")}
        if bad and clean and "state" not in new:
            continue      # it has an open page already: drop takes the barred one away
        if "state" not in new and (key + "|" + e["date"] + "|new state") in SAID:
            new["state"] = SAID[key + "|" + e["date"] + "|new state"]
        if new.get("url") or (new.get("state") or {}).get("url"):
            out["events"].append(new)
    save(f"{D}{key}_fill.json", out)
    print(f"{key}: {len(fl.cells(out))} cells carried over; not carried {len(LEFT)}")
    for x in LEFT:
        print("  -", x)


def drop(key):
    comp, year = fl.store_companies(key), fl.store_events(key)
    gone = load(D + "dropped.json", [])
    note = lambda **x: gone.append({k: v for k, v in dict(x, niche=key, day=rp.today()).items() if k != "value"})      # noqa: E731  (the site's own words and figures are not kept)
    for c in list(comp["companies"]):
        hit = False
        for k in ("role", "status", "owner", "round"):
            x = c.get(k)
            if isinstance(x, dict) and any(barred(u) for u in x.get("pages") or []):
                note(name=c["name"], cell=k, value=x.get("value"), page=x["pages"][0])
                c[k], hit = None, True
        if hit:
            fl.settle(c, {k: "its only page is on a site whose terms bar automated readers (Samuel's ruling, 22 December 2026)" for k in ("status", "owner", "round")}, {}, 0)
            if not c.get("role") and not fl.cl.filled(c.get("status")):
                comp["companies"].remove(c)
                note(name=c["name"], cell="the row", value="nothing of it is left on an open page", page="")
    fill, marks = load(f"{D}{key}_fill.json", {}), load(f"{D}{key}_marks.json", {}).get("marks", {})
    refused = {(e["date"], e["what"][:60]) for i, e in enumerate(fill.get("events", []), 1) if e.get("url") and marks.get(f"e{i}", {}).get("mark") != "right"}
    for e in list(year["events"]):
        clean = [s for s in e["sources"] if not barred(s["url"])]
        if clean and len(clean) < len(e["sources"]) and (e["date"], e["what"][:60]) in refused:
            clean = []      # its open page does not carry what it tells (queue, 23 December: a regulator's order beside a newsletter's count)
        if not clean:
            note(name=e["date"], cell="event", value=e["what"], page=e["sources"][0]["url"])
            year["events"].remove(e)
            continue
        e["sources"] = clean
        if e.get("said") not in [t for x in clean for t in x.get("passages") or []]:
            e["said"] = next((x["passages"][0] for x in clean if x.get("passages")), e.get("said"))
        st = e.get("state") or {}
        if any(barred(u) for u in st.get("pages") or []):
            note(name=e["date"], cell="state", value=st.get("what"), page=st["pages"][0])
            e["state"] = {"is": "not known"}
    comp["gaps"] = fl.comp_gaps(comp)
    leads = [g for g in year.get("gaps") or [] if g.startswith(fl.yl.LEAD)]
    year["gaps"] = [g for g in (fl.yl.gap_of(e) for e in year["events"]) if g] + leads
    save(os.path.join(fl.STORE, "companies", key + ".json"), comp)
    save(os.path.join(fl.STORE, "events", key + ".json"), year)
    save(D + "dropped.json", gone)
    print(f"{key}: dropped {sum(x['niche'] == key for x in gone)}; left on a barred site", sum(barred(u) for u in re.findall(r'"(https?://[^"]+)"', json.dumps([comp, {k: v for k, v in year.items() if k != "left_out"}]))))


MAP, SAID, LEFT = load(D + "map.json", {}), load(D + "said.json", {}), []
if __name__ == "__main__":
    {"make": make, "drop": drop}[sys.argv[1]](sys.argv[2])
