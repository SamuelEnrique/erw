"""Chain 950 (session 28000): a stored report in the reader's markdown (docs/state/c930/report_format.md, the form
runs/c905/dump.py prints) read back into the shape `run.market_report` builds, so that a check written for the tool's
report can be measured on the reports chain 930 stored (docs/state/c930/reports/), which agents wrote and readers judged.

Energy Research Warehouse (ERW). No model call, no network, no write. Nothing is added to what the file says: a cell the
file leaves empty stays empty, and a line the parser cannot place is kept in `unread` and counted, never dropped silently.
"""

import re

_IDS = re.compile(r"\s*\[((?:[ES]\d+)(?:,\s*[ES]\d+)*)\]\s*\.?\s*$")
_IDS_ANY = re.compile(r"\s*\[((?:[ES]\d+)(?:,\s*[ES]\d+)*)\]")
_SECTIONS = ("Scope and definitions", "Trends", "Capital", "Policy", "Risks", "Companies", "Timing", "References")
_STAGE_BACK = {"still in pilots": "being installed", "deploying at scale": "deploying"}
_MISSING = {"not disclosed": "not_disclosed", "not confirmed": "not_confirmed"}


def ids_of(text):
    """The ids a line cites, in its order, each once: its closing bracket and any bracket inside it."""
    out = []
    for m in _IDS_ANY.finditer(text or ""):
        for i in re.split(r",\s*", m.group(1)):
            if i not in out:
                out.append(i)
    return out


def cited(text):
    """A line as the report stores it: its words without the brackets of ids, and the ids."""
    return {"text": re.sub(r"\s+([.,;:])", r"\1", _IDS_ANY.sub("", text or "")).strip(), "sources": ids_of(text)}


def _cells(line):
    """The cells of one table row. A cell may hold a pipe only inside backticks, which no stored report does."""
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _ids_cell(c):
    return [i for i in re.split(r"[,\s]+", c or "") if re.fullmatch(r"[ES]\d+", i)]


def _cell(c):
    """A table cell: the placeholder the page writes for a value not held, else the words."""
    key = _MISSING.get((c or "").strip().lower())
    return {"missing": key} if key else (c or "").strip()


def _wrapped(lines):
    """The lines of a section with a wrapped line joined to the line it continues. A new line begins at a heading, a
    bullet, a table row, a label the format names, or after an empty line."""
    out, fresh = [], True
    starts = re.compile(r"(?:#|- |\||Definition:|In scope:|Out of scope:|Sub-segments:|Terms:|Fact:|Chart:|Source:|Values|Stage:|Evidence:|"
                        r"The last twelve months:|Open questions:)")
    for ln in lines:
        if not ln.strip():
            fresh = True
            continue
        if fresh or starts.match(ln) or not out:
            out.append(ln.rstrip())
        else:
            out[-1] = out[-1] + " " + ln.strip()
        fresh = False
    return out


def read(text):
    """The report of a stored markdown file, in the keys `market_report` writes. `head` holds the lines before the
    niche's heading (the line that says who wrote the copy), `unread` every line no rule placed."""
    lines = text.replace("\r\n", "\n").split("\n")
    start = next((i for i, ln in enumerate(lines) if ln.startswith("# ")), None)
    if start is None:
        raise ValueError("no heading of a niche: not a stored report")
    rep = {"niche": lines[start][2:].strip(), "head": [ln for ln in lines[:start] if ln.strip()], "run_line": "", "unread": [],
           "scope": {"definition": {"text": "", "sources": []}, "in_scope": [], "excluded": [], "sub_segments": [], "definitions": []},
           "trends": [], "capital": {"fact": {"text": "", "sources": []}, "rounds": []}, "policy": {"fact": "", "fact_sources": [], "actions": []},
           "risks": [], "open_questions": [], "incumbents": {"fact": {"text": "", "sources": []}, "players": []},
           "timing": {"stage": "", "text": {"text": "", "sources": []}, "evidence": [], "changed": []}, "sources": []}
    parts, name = {}, "head"
    for ln in lines[start + 1:]:
        m = re.match(r"## (.+?)\s*$", ln)
        if m and m.group(1) in _SECTIONS:
            name = m.group(1)
            parts[name] = []
            continue
        parts.setdefault(name, []).append(ln)
    rep["run_line"] = next((ln.strip() for ln in parts.get("head", []) if ln.startswith("Run ")), "")
    _scope(rep, _wrapped(parts.get("Scope and definitions", [])))
    _trends(rep, _wrapped(parts.get("Trends", [])))
    _capital(rep, _wrapped(parts.get("Capital", [])))
    _policy(rep, _wrapped(parts.get("Policy", [])))
    _risks(rep, _wrapped(parts.get("Risks", [])))
    _companies(rep, _wrapped(parts.get("Companies", [])))
    _timing(rep, _wrapped(parts.get("Timing", [])))
    for ln in _wrapped(parts.get("References", [])):
        m = re.match(r"- ([ES]\d+) \(([^)]*)\):\s*(.*)$", ln)
        if not m:
            rep["unread"].append(("References", ln))
            continue
        url = re.search(r"(https?://\S+)\s*$", m.group(3))
        rep["sources"].append({"id": m.group(1), "kind": m.group(2).split(",")[0].strip(), "title": (m.group(3)[:url.start()] if url else m.group(3)).strip(),
                               "url": url.group(1) if url else ""})
    return rep


def _scope(rep, lines):
    sc, at = rep["scope"], ""
    for ln in lines:
        if ln.startswith("Definition:"):
            sc["definition"] = cited(ln[len("Definition:"):])
        elif ln.rstrip() in ("In scope:", "Out of scope:", "Sub-segments:", "Terms:"):
            at = ln.rstrip()
        elif ln.startswith("- ") and at == "In scope:":
            sc["in_scope"].append(cited(ln[2:]))
        elif ln.startswith("- ") and at:
            head, _, rest = ln[2:].partition(": ")
            if at == "Out of scope:":
                sc["excluded"].append({"niche": head.strip(), "why": cited(rest)["text"]})
            elif at == "Sub-segments:":
                sc["sub_segments"].append({"name": head.strip(), "what": cited(rest)})
            else:
                sc["definitions"].append({"term": head.strip(), "meaning": cited(rest)})
        else:
            rep["unread"].append(("Scope and definitions", ln))


def _trends(rep, lines):
    cur = None
    for ln in lines:
        m = re.match(r"### (\d+)\.\s*(.*)$", ln)
        if m:
            cur = {"n": int(m.group(1)), "title": m.group(2).strip(), "fact": {"text": "", "sources": []}, "chart_lines": []}
            rep["trends"].append(cur)
        elif cur is not None and ln.startswith("Fact:"):
            cur["fact"] = cited(ln[len("Fact:"):])
        elif cur is not None and re.match(r"(?:Chart:|Source:|Values)", ln):
            cur["chart_lines"].append(ln)
        else:
            rep["unread"].append(("Trends", ln))


def _table(lines, width):
    """The rows of the one table among the lines, its heading and rule left out; the lines before it and after it."""
    before, rows, after, seen = [], [], [], False
    for ln in lines:
        if ln.lstrip().startswith("|"):
            c = _cells(ln)
            if seen is False:
                seen = True      # the heading row
            elif all(re.fullmatch(r":?-{2,}:?", x) for x in c if x) and c:
                continue
            elif len(c) >= width:
                rows.append(c[:width - 1] + [" | ".join(c[width - 1:])] if len(c) > width else c)
            else:
                after.append(ln)
        elif seen:
            after.append(ln)
        else:
            before.append(ln)
    return before, rows, after


def _capital(rep, lines):
    before, rows, after = _table(lines, 6)
    lead = cited(" ".join(before))
    rep["capital"]["fact"] = lead
    for c in rows:
        rep["capital"]["rounds"].append({"date": _cell(c[0]), "company": c[1], "kind": c[2], "amount": _cell(c[3]), "investors": _cell(c[4]),
                                         "sources": _ids_cell(c[5])})
    rep["unread"] += [("Capital", ln) for ln in after]


def _policy(rep, lines):
    lead = []
    for ln in lines:
        if not ln.startswith("- "):
            lead.append(ln)
            continue
        m = re.match(r"- (\d{4}(?:-\d\d){0,2})\s+(.*)$", ln)
        if not m:
            rep["unread"].append(("Policy", ln))
            continue
        fields = [f.strip() for f in m.group(2).split(" | ")]
        agency, _, title = fields[0].partition(": ")
        act = {"date": m.group(1), "agency": agency.strip(), "title": title.strip(), "why": "", "read": "", "url": "", "sources": []}
        for f in fields[1:]:
            if f.startswith("why:"):
                act["why"] = f[4:].strip()
            elif f.startswith("read:"):
                act["read"] = f[5:].strip()
            elif re.match(r"https?://", f):
                act["url"] = f
            elif _ids_cell(f):
                act["sources"] = _ids_cell(f)
            else:
                act["title"] = f"{act['title']} | {f}".strip(" |")
        act["sources"] = act["sources"] or ids_of(ln)
        for k in ("title", "why"):
            act[k] = cited(act[k])["text"]
        rep["policy"]["actions"].append(act)
    lead = cited(" ".join(lead))
    rep["policy"]["fact"], rep["policy"]["fact_sources"] = lead["text"], lead["sources"]


def _risks(rep, lines):
    cut = next((i for i, ln in enumerate(lines) if ln.rstrip() == "Open questions:"), len(lines))
    before, rows, after = _table(lines[:cut], 4)
    for c in rows:
        rep["risks"].append({"risk": c[0], "how": c[1], "not_known": c[2], "sources": _ids_cell(c[3])})
    rep["unread"] += [("Risks", ln) for ln in before + after]
    for ln in lines[cut + 1:]:
        if not ln.startswith("- "):
            rep["unread"].append(("Risks", ln))
            continue
        body = cited(ln[2:])
        q, mark, why = body["text"].partition("? ")
        rep["open_questions"].append({"question": (q + "?") if mark else body["text"], "why": {"text": why.strip() if mark else "", "sources": body["sources"]}})


def _companies(rep, lines):
    before, rows, after = _table(lines, 8)
    rep["incumbents"]["fact"] = cited(" ".join(before))
    for c in rows:
        rnd = c[5].strip()
        rep["incumbents"]["players"].append({"name": c[0], "ticker": c[1], "status": c[2], "kind": c[3], "value": c[4],
                                             "round": "" if rnd.lower() == "not applicable" else _cell(rnd), "as_of": c[6], "sources": _ids_cell(c[7])})
    rep["unread"] += [("Companies", ln) for ln in after]


def _timing(rep, lines):
    tm, at = rep["timing"], ""
    for ln in lines:
        if ln.startswith("Stage:"):
            body = ln[len("Stage:"):].strip()
            word, _, rest = body.partition(". ")
            word = word.rstrip(".").strip()
            tm["stage"] = _STAGE_BACK.get(word, word)
            tm["text"] = cited(rest)
        elif ln.rstrip() in ("Evidence:", "The last twelve months:"):
            at = ln.rstrip()
        elif ln.startswith("- ") and at == "Evidence:":
            tm["evidence"].append(cited(ln[2:]))
        elif ln.startswith("- ") and at == "The last twelve months:":
            m = re.match(r"- (\d{4}(?:-\d\d){0,2})(?: to \d{4}(?:-\d\d){0,2})?:\s*(.*)$", ln)
            if m:
                tm["changed"].append({"date": m.group(1), "text": cited(m.group(2))})
            else:
                rep["unread"].append(("Timing", ln))
        else:
            rep["unread"].append(("Timing", ln))
