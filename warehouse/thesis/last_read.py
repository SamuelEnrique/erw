"""Thesis Builder: the last read of a finished report (chain 975).

Why: over a hundred verdicts of fresh readers found nearly no wrong figure, and yet no niche passed 7 for long. What held
the scores down was of one kind: a sentence the report's own other line, its own cited page or its own checked fact
speaks against. LNG try 6: "Eleven large terminals were exporting", four lines from "the ninth US LNG export terminal".
Wood pellets try 6: 9.0 million tonnes of mills that sell to the UK, read as tonnes the UK stops buying. Home solar try 4:
Sunrun's "should not be impacted", said of a notice and quoted of a court's ruling. Crude try 5: "nothing published since
shows what would bring the trade back".

No rule on one sentence sees these, since each sentence passes every check by itself. This stage lays the finished report,
the passages it cites and the store's checked facts side by side for one more call, which did not write them. The call
names faults; it changes nothing. The code does, and only when:
  1. the words it faults stand in a line of the report the tool may change (never a checked company cell or a Capital row);
  2. the words it gives as proof stand in the line, passage or checked fact it names;
  3. the sentence it offers instead passes the same number check as every other sentence (run.only_confirmed), with the
     pages it names as its sources.
A fault whose sentence fails the third is cut when the line keeps another sentence, and left as it was otherwise. Every
fault, taken or refused, is in the run's log and in its state (state["last_read"]), so that a saved run assembled again
takes the same mends with no call.
"""
import re

KINDS = ["contradicts another line", "says more than its page", "a figure given another meaning", "a quotation of another thing",
         "overtaken by a later fact", "said to be unknown and known", "title says more than its series", "told twice", "left out"]
MOST = 16
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["faults"], "properties": {"faults": {"type": "array", "items": {
    "type": "object", "additionalProperties": False, "required": ["line", "words", "kind", "where", "other", "replacement", "sources"], "properties": {
        "line": {"type": "string"}, "words": {"type": "string"}, "kind": {"type": "string"}, "where": {"type": "string"},
        "other": {"type": "string"}, "replacement": {"type": "string"}, "sources": {"type": "array", "items": {"type": "string"}}}}}}}

SYSTEM = (
    "You read a finished market report once more before an investor does. You did not write it. You are given its lines, each with an id; "
    "the passages of the pages it cites; and the facts of the market a second reader has checked on their pages. Name the faults that would "
    "make a careful investor stop trusting it, worst first, at most sixteen. Look for these, by name:\n"
    "- contradicts another line: two lines give different counts, sizes, dates or states of one thing (eleven terminals here, the ninth there).\n"
    "- says more than its page: the sentence claims a cause, a scope or a certainty its passage does not give.\n"
    "- a figure given another meaning: a capacity read as an output or a loss, a forecast as a record, a part as the whole, one firm's throughput set beside a country's exports, another country's "
    "units in a US count, a sum of years read as one year's.\n"
    "- a quotation of another thing: quoted words that speak, in the passage, of something else than the sentence says.\n"
    "- overtaken by a later fact: the line gives a state that a later checked fact has changed.\n"
    "- said to be unknown and known: the line says no count, page or decision exists, or asks what a passage or a checked fact answers.\n"
    "- title says more than its series: a trend's title that its own Fact does not bear out.\n"
    "- told twice: a sentence whose whole content another line already gives.\n"
    "- left out: a checked fact or a passage that is the first thing an investor asks on that line's subject, and no line of the report tells it; or "
    "the cause, in a passage, of the largest move a line gives; or the link between two lines that change each other's meaning and stand apart "
    "(the port whose pipeline blocked another gave up its license); or who and what a line means by a thing no line introduces (the war, the ban).\n"
    "For each: line is the id of the line to change; words are its exact words at fault, copied; where is the id of the line (L), page (S) or "
    "checked fact (F) that proves it; other is that proof's exact words, copied; replacement is the whole sentence written again so that it is "
    "true, at most twenty-five words longer than the old one, or an empty string to take the sentence out; for left out, the old sentence "
    "and after it one new sentence; sources are the ids of the pages (S or E) the replacement rests on. A fact's own pages stand in brackets "
    "after it. Use only figures that stand in what you are given, in digits as they stand there. Lines marked fixed cannot be written again: use them as proof, or name a fault in "
    "them with an empty replacement, for the store's keeper. One thing may be done to them: for told twice, a whole sentence of a fixed line, "
    "not its first, is taken out when another line gives all it gives; words are then that sentence whole, and where is the other line. Never predict, never recommend, never praise. A report with no such fault gets an empty list.")


def flat(t):
    return re.sub(r"[^\w%$.]+", " ", str(t or "").replace("’", "'")).strip(" .").lower()


def holds(text, words):
    w = flat(words)
    return bool(w) and w in flat(text)


def slots(report):
    """[(section, holder, key, sources holder, may change)] of every line of the report, in its order."""
    out = []

    def add(section, holder, key, src, free=True):
        if isinstance(holder, dict) and isinstance(holder.get(key), str) and holder[key].strip():
            out.append((section, holder, key, src, free))
    for t in report.get("trends") or []:
        add(f"trend {t.get('n')}, title", t, "title", t.get("fact"))
        add(f"trend {t.get('n')}, Fact", t.get("fact"), "text", t.get("fact"))
    timing = report.get("timing") or {}
    add("timing, stage", timing.get("text"), "text", timing.get("text"))
    for e in timing.get("evidence") or []:
        add("timing, key figure", e, "text", e, False)
    for e in timing.get("changed") or []:
        add(f"the year, {e.get('date')}", e.get("text"), "text", e.get("text"), False)
    cap = report.get("capital") or {}
    add("capital, lead", cap.get("fact"), "text", cap.get("fact"), False)
    for x in cap.get("rounds") or []:
        words = " | ".join(str(x.get(k)) for k in ("date", "company", "kind", "amount", "investors") if isinstance(x.get(k), str))
        out.append(("capital, row", {"row": words}, "row", x, False))
    for a in (report.get("policy") or {}).get("actions") or []:
        add(f"policy, action of {a.get('date')}, {a.get('agency')}", a, "title", a, False)
    pol = report.get("policy") or {}
    if isinstance(pol.get("fact"), str) and pol["fact"].strip():
        out.append(("policy, lead", pol, "fact", pol, True))
    for x in (report.get("incumbents") or {}).get("players") or []:
        words = f"{x.get('name')}: {x.get('status') or ''}. {x.get('value') or ''} Latest round: {x.get('latest_round') or ''}"
        out.append(("company", {"row": words}, "row", x, False))
    for x in report.get("risks") or []:
        for k in ("risk", "how", "not_known"):
            add(f"risk, {k.replace('_', ' ')}", x, k, x)
    for x in report.get("open_questions") or []:
        add("open question", x, "question", x.get("why"))
        add("open question, why it is open", x.get("why"), "text", x.get("why"))
        add("open question, not known", x, "not_known", x.get("why"))
    return out


def src_key(holder):
    return "fact_sources" if isinstance(holder, dict) and "fact_sources" in holder else "sources"


def facts_of(events):
    """[(id, words, page ids)] of the checked facts offered to the run."""
    out = []
    for i, e in enumerate(events or [], 1):
        state = str((e.get("state") or {}).get("what") or "").strip()
        out.append((f"F{i}", f"{e.get('date')}: {e.get('what')}" + (f" Now: {state}" if state else ""), list(e.get("ids") or [])))
    return out


def message(report, sources, events):
    """The report's lines, the passages of the pages it cites, and the checked facts, as the call reads them."""
    lines = slots(report)
    by_id = {s["id"]: s for s in sources}
    cited = [i for i in dict.fromkeys(i for *_, src, _f in lines for i in ((src or {}).get(src_key(src)) or []) if isinstance(src, dict)) if i in by_id]
    told = [f"L{n} [{sec}{'' if free else '; fixed'}] {h[k]}" + (f" [{', '.join((src or {}).get(src_key(src)) or [])}]" if isinstance(src, dict) and (src or {}).get(src_key(src)) else "")
            for n, (sec, h, k, src, free) in enumerate(lines, 1)]
    pages = []
    for i in cited:
        said = [str(p) for p in by_id[i].get("cited") or [] if not str(p).startswith("Checked on this page")]
        pages.append(f"{i} {by_id[i].get('title') or ''}: " + " / ".join(dict.fromkeys(said))[:1400])
    known = [f"{f} {words} [{', '.join(ids)}]" for f, words, ids in facts_of(events)]
    return (f"Niche: {report.get('niche')}\n\nThe report's lines:\n" + "\n".join(told) + "\n\nThe pages it cites:\n" + "\n".join(pages)
            + "\n\nThe checked facts of the market:\n" + ("\n".join(known) or "none"))


def mend(report, answer, r, confirmed, sentences, log, sources=None, events=None):
    """The report with the faults mended that pass the three rules above, and how many were. `confirmed` is
    run.only_confirmed; `sentences` is run.sentences."""
    by_id = {s["id"]: s for s in (sources if sources is not None else list(r.sources.values()) + list(r.erw))}
    facts, done = {f: (words, ids) for f, words, ids in facts_of(events)}, 0
    for f in (answer.get("faults") or [])[:MOST]:
        lines, name = slots(report), f"last read, {f.get('kind')}"
        n = int(f["line"][1:]) if re.fullmatch(r"L\d+", str(f.get("line") or "")) else 0
        order = ([lines[n - 1]] if 0 < n <= len(lines) else []) + lines
        hit = next((x for x in order if holds(x[1][x[2]], f.get("words"))), None)
        if hit is None:
            log(f"    {name}: its words stand in no line of the report; not taken: {str(f.get('words'))[:100]!r}")
            continue
        sec, holder, key, src, free = hit
        twice = not free and f.get("kind") == "told twice" and not str(f.get("replacement") or "").strip() and re.match(r"the year|timing, key figure|policy, action", sec)
        if twice:
            # a checked cell is never written again; a later sentence of it may go when another line holds the proof and every figure of it
            parts = sentences(holder[key])
            i_ = next((i for i in range(1, len(parts)) if holds(parts[i], f["words"]) and len(flat(f["words"]).split()) >= 0.7 * len(flat(parts[i]).split())), 0)
            figs = set(re.findall(r"\d[\d,.]*\d|\d", parts[i_])) if i_ else set()
            twin = next((h[k] for _, h, k, _, _ in lines if h is not holder and holds(h[k], f.get("other")) and all(g in h[k] for g in figs)), None) if i_ else None
            if twin and not (i_ + 1 < len(parts) and re.match(r"(?:It|Its|They|Their|That|This|These|Both|He|She)\b", parts[i_ + 1])):
                holder[key] = " ".join(parts[:i_] + parts[i_ + 1:])
                done += 1
                log(f"    {name} ({sec}): {parts[i_][:160]!r} -> taken out; another line tells it")
                continue
        if not free:
            log(f"    {name}: a checked cell or row ({sec}); for the store's keeper: {str(f.get('words'))[:120]!r} against {f.get('where')}: {str(f.get('other'))[:120]!r}")
            continue
        where = str(f.get("where") or "")
        texts = [" ".join(str(p) for p in by_id[where].get("cited") or [by_id[where].get("result") or ""])] if where in by_id else [facts[where][0]] if where in facts else []
        texts += [h[k] for _, h, k, _, _ in lines if h is not holder or k != key]      # another line, whatever its number is today
        if not any(holds(t, part) for t in texts for part in [f.get("other")]) and not any(all(holds(t, p) for p in str(f.get("other")).split(" ... ")) for t in texts):
            log(f"    {name}: its proof does not stand in {where or 'what it names'}; not taken: {str(f.get('other'))[:100]!r}")
            continue
        old = holder[key]
        # (geothermal try 4: a risk of three sentences, one of them mended, lost the two that held its figures)
        parts = [old] if key == "title" else sentences(old)
        # the fewest sentences that hold the words: a sentence before them is not touched
        at, upto = next(((i, i + n_) for n_ in range(1, len(parts) + 1) for i in range(len(parts) - n_ + 1) if holds(" ".join(parts[i:i + n_]), f["words"])), (0, len(parts)))
        was, new = " ".join(parts[at:upto]), str(f.get("replacement") or "").strip()
        alone = upto - at == len(parts)
        if new and len(new.split()) > len(was.split()) + 35:
            log(f"    {name}: its sentence is {len(new.split())} words for {len(was.split())}; not taken")
            continue
        ids = [i for i in f.get("sources") or [] if i in by_id]
        ids += [i for i in (facts[where][1] if where in facts else [where] if where in by_id else []) if i not in ids and i in by_id]
        kept = [i for i in (src or {}).get(src_key(src)) or []] if isinstance(src, dict) else []
        pool = list(dict.fromkeys(kept + ids))
        known = list(pool)
        if new and key == "title":
            fact = (src or {}).get("text") or ""
            figs = set(re.findall(r"\d+(?:\.\d+)?", new)) - set(re.findall(r"\d+(?:\.\d+)?", fact))
            if figs or len(new) > 130:
                log(f"    {name}: the title offered holds figures its Fact does not, or is too long; not taken: {new[:120]!r}")
                continue
            new = new.rstrip(".")
        elif new:
            good, cut = confirmed(r, new, pool, lambda *_: None, name)
            if cut or not flat(good):
                log(f"    {name}: the sentence offered holds a number no cited page holds, or may not be written: {new[:120]!r}")
                new = ""
                if alone:
                    continue
            else:
                new = good
        if not new and alone:
            log(f"    {name}: the line has no other sentence, so it is not taken out: {was[:100]!r}")
            continue
        holder[key] = " ".join([*parts[:at], *([new] if new else []), *parts[upto:]])
        if isinstance(src, dict) and new and key != "title":
            src[src_key(src)] = list(dict.fromkeys(kept + [i for i in ids if i in (f.get("sources") or []) or not kept] + [i for i in pool if i not in known]))
        done += 1
        log(f"    {name} ({sec}): {was[:160]!r} -> {new[:200] or 'taken out'!r}")
    log(f"  last read: {len(answer.get('faults') or [])} fault(s) named, {done} mended")
    return report, done
