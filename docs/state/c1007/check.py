#!/usr/bin/env python3
"""Chain 1007: a page's new words held to the brief (docs/state/c1007/brief_helpers.md).

    <venv python> docs/state/c1007/check.py                   every file of docs/state/c1007/pages/, and which are still missing
    <venv python> docs/state/c1007/check.py board prices      these pages only

Exit 0: no fault. 1: a fault (a line that begins with E). A line that begins with W is to be looked at and stops nothing.

What it holds: every part is there; lengths; no em dash; no hype and no workshop word in a new sentence; each word quoted as today's stands
near the line of code it names; the one figure of the line under the title is computed again from the page's own data file and must
agree with what is printed, as must its date; no other number stands in that line; a term is defined in under fifteen words.
"""

import csv
import functools
import html
import io
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")
EM = chr(0x2014)
MONTHS = "January February March April May June July August September October November December".split()
HYPE = re.compile(r"(?i)\b(explore|discover|dive|deep[- ]dive|unlock\w*|unleash\w*|empower\w*|leverag\w*|seamless\w*|robust|comprehensive\w*|cutting[- ]edge|state[- ]of[- ]the[- ]art|"
                  r"world[- ]class|powerful|insights?|landscape|journey|game[- ]chang\w*|revolution\w*|at a glance|whether you|look no further|delve\w*|harness\w*|elevat\w*|holistic\w*|"
                  r"ecosystem|one[- ]stop|simply|effortless\w*|easily|stunning|surg(?:e|es|ed|ing)|soar\w*|skyrocket\w*|massive\w*|not just|more than just|and beyond|let's|dramatic\w*|crucial\w*|vital)\b|!")
SHOP = re.compile(r"(?i)\b(sessions?|chain|rulings?|the owner's|live set|warehouse table|backend|entity|in-review)\b|\b[a-z0-9]+_[a-z0-9_]+\b")
BRITISH = re.compile(r"(?i)\b(dearer|dearest|whilst|amongst|sums? (?:gives?|in it))\b")     # readers: nobody in a US control room says dearest
HELD = re.compile(r"(?i)\b(not )?held\b")
OPENER = re.compile(r"(?i)^(this page|here you|here is|welcome|on this page|the erw)\b")
PARTS = ["page", "name", "code", "data", "question", "menu", "title", "line", "first", "controls", "terms", "messages", "uses", "gain", "doubts"]
OK_NUMBER = re.compile(r"\b(?:Lower 48|CO2|COVID-19|SP15|NP15|\d+-(?:hour|minute|day|year|month)|PM2\.5)\b")
NO_FIGURE = {"shared", "not_found", "in_review", "terms", "privacy", "about"}      # a page that answers no question of quantity


def rows():
    with open(os.path.join(HERE, "pages.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm(term):
    return re.sub(r"\s+", " ", term.strip().lower())


@functools.lru_cache(maxsize=None)
def settled():
    """The settled words (terms.csv): each term's one definition, and the words it replaces."""
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        got = list(csv.DictReader(f))
    means = {norm(r["term"]): r["means"] for r in got}
    old = {}
    for r in got:
        for w in (r["instead_of"] or "").split(";"):
            if w.strip():
                old[w.strip()] = r["term"]
    return means, old


@functools.lru_cache(maxsize=None)
def old_words():
    old = settled()[1]
    return re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in sorted(old, key=len, reverse=True) if w.lower() not in ("held", "withheld", "authority")) + r")(?![\w-])")


@functools.lru_cache(maxsize=None)
def text_of(path):
    """A file of the site as text: from the worktree, or from origin/main where it is not checked out (site/public)."""
    full = os.path.join(TREE, *path.split("/"))
    if os.path.exists(full):
        with open(full, encoding="utf-8", errors="replace") as f:
            return f.read()
    got = subprocess.run(["git", "show", f"origin/main:{path}"], cwd=TREE, capture_output=True)
    return got.stdout.decode("utf-8", "replace") if got.returncode == 0 else None


@functools.lru_cache(maxsize=None)
def data_of(path):
    t = text_of(path)
    if t is None:
        return None
    if path.endswith((".json", ".geojson")):
        return json.loads(t)
    if path.endswith(".csv"):
        return list(csv.DictReader(io.StringIO("\n".join(x for x in t.splitlines() if not x.startswith("#")))))
    return t


SAFE = {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k)
        for k in ("abs all any dict enumerate float int isinstance len list max min next range reversed round set sorted str sum tuple zip None True False").split()
        if k not in ("None", "True", "False")}


def compute(expr, path):
    return eval(expr, {"__builtins__": SAFE, "d": data_of(path), "re": re, "json": json})  # the helpers' own short expressions over a committed file


def spoken(raw):
    """The ways a date of a file may be printed in a sentence."""
    s = str(raw)
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        y, mo, d = m.groups()
        return [f"{int(d)} {MONTHS[int(mo) - 1]} {y}"]
    m = re.match(r"(\d{4})-(\d{2})$", s)
    if m:
        return [f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}"]
    m = re.match(r"(\d{4})(\.0)?$", s)
    return [m.group(1)] if m else [s]


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'./%-]*", s or "")


def plain(s):
    """Code or words with the marks around them gone; what a tag carries (a label, a title) stays, for it is read too."""
    return re.sub(r"\{\" \"\}|[{}`\"\\<>=]", " ", html.unescape(s))


def near(today, at):
    """The part of today's words that stands within 60 lines of the line of code named; None when the place cannot be read."""
    m = re.match(r"^(.+?):(\d+)", at or "")
    if not m:
        return None
    t = text_of(m.group(1))
    if t is None:
        return None
    lines = t.splitlines()
    n = int(m.group(2))
    if n > len(lines) + 1:
        return None
    here = set(w.lower() for w in words(plain("\n".join(lines[max(0, n - 60):n + 60]))))
    want = [w.lower() for w in words(plain(today)) if len(w) > 3 and not re.search(r"\d", w)]
    return 1.0 if not want else sum(w in here for w in want) / len(want)


def check(name, listed):
    out = []

    def bad(what):
        out.append(f"E {name}: {what}")

    def look(what):
        out.append(f"W {name}: {what}")
    path = os.path.join(PAGES, name + ".json")
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    if EM in raw:
        bad(f"{raw.count(EM)} em dash(es)")
    try:
        p = json.loads(raw)
    except ValueError as e:
        return [f"E {name}: not JSON: {e}"]
    for k in PARTS:
        if k not in p:
            bad(f"the part '{k}' is missing")
    if out and out[-1].endswith("missing"):
        return out

    def new(where, s, most=None, least=1):
        n = len(words(s))
        if n < least:
            bad(f"{where}: empty")
        if most and n > most:
            bad(f"{where}: {n} words, {most} at most: {s}")
        if HYPE.search(s):
            bad(f"{where}: hype or filler, '{HYPE.search(s).group(0)}': {s}")
        if SHOP.search(s):
            look(f"{where}: a workshop word, '{SHOP.search(s).group(0)}': {s}")
        if BRITISH.search(s):
            look(f"{where}: '{BRITISH.search(s).group(0)}' reads as foreign here (more expensive, highest; our calculation): {s}")
        if HELD.search(s):
            look(f"{where}: 'held' is not a visitor's word: {s}")
        m = old_words().search(re.sub(r"ISO New England|(?:not|to|could|did|cannot) load(?:ed)?", " ", s))
        if m:
            look(f"{where}: '{m.group(1)}', where the settled word is '{settled()[1][m.group(1)]}': {s}")

    def old(where, today, at):
        if not today:
            return
        if at == "":
            bad(f"{where}: today's words with no place in the code")
            return
        r = near(today, at)
        if r is None:
            bad(f"{where}: the place '{at}' cannot be read")
        elif r < 0.6:
            look(f"{where}: only {r:.0%} of today's words stand near {at}: {today[:90]}")
    new("question", p["question"], 18, 3)
    if not p["question"].rstrip().endswith("?"):
        bad("question: not a question")
    for k, most in (("title", 10), ("line", 36), ("first", 24)):
        new(k, p[k].get("new", ""), most, 2 if k != "title" else 1)
        old(k, p[k].get("today", ""), p[k].get("at", ""))
        if k != "line" and re.search(r"\d", OK_NUMBER.sub("", p[k].get("new", ""))) and name not in ("not_found",):
            look(f"{k}: a number: {p[k]['new']}")
    if OPENER.search(p["line"]["new"]) or OPENER.search(p["title"]["new"]):
        bad("title or line begins by talking about the page")
    if ":" in p["title"]["new"]:
        look(f"title: a colon: {p['title']['new']}")
    # ---- the figure
    left = p["line"]["new"]
    figs = p["line"].get("figures", [])
    if not figs and name not in NO_FIGURE:
        (look if p["line"].get("no_file") else bad)(f"line: no figure{'; ' + p['line']['no_file'] if p['line'].get('no_file') else ''}")
    if len(figs) > 1:
        look(f"line: {len(figs)} figures")
    for g in figs:
        if g["text"] not in left:
            bad(f"figure '{g['text']}' is not in the line")
            continue
        try:
            got = compute(g["expr"], g["file"])
        except Exception as e:  # noqa: BLE001  the expression is a helper's; any failure is a fault of the page file
            bad(f"figure '{g['text']}': {type(e).__name__} {e} in {g['expr']} over {g['file']}")
            continue
        num = re.sub(r"[^0-9.\-]", "", g["text"]).strip(".")
        if isinstance(got, (int, float)) and num:
            dec = len(num.split(".")[1]) if "." in num else 0
            if abs(float(num) - float(got) * float(g.get("scale", 1))) > 0.5000001 * 10 ** -dec:
                bad(f"figure '{g['text']}' is {got} in {g['file']}")
        elif str(got) != str(g.get("raw")):
            bad(f"figure '{g['text']}': the file says {got!r}, the page file says {g.get('raw')!r}")
        left = left.replace(g["text"], " ")
        if g.get("date"):
            if g["date"] not in p["line"]["new"]:
                bad(f"the date '{g['date']}' is not in the line")
            try:
                was = compute(g["date_expr"], g["file"])
            except Exception as e:  # noqa: BLE001
                bad(f"the date '{g['date']}': {type(e).__name__} {e} in {g.get('date_expr')}")
            else:
                if not any(s in g["date"] for s in spoken(was)):
                    (look if g.get("date_how") else bad)(f"the date '{g['date']}' is {was!r} in the file{'; ' + g['date_how'] if g.get('date_how') else ''}")
            left = left.replace(g["date"], " ")
        else:
            bad(f"figure '{g['text']}' has no date")
    if re.search(r"\d", OK_NUMBER.sub("", left)):
        bad(f"line: a number with no file: {left.strip()}")
    if figs and p["line"].get("template", "").count("{") < 2:
        bad("line: the template names no field for the figure and its date")
    # ---- a page that stands for many (the stops of the tour, the problem sets): the same rules for each one's title and line
    for e in p.get("each", []):
        w = f"each {e.get('address', '?')}"
        for k, most in (("title", 10), ("line", 36), ("look", 36)):
            if k in e:
                new(f"{w} {k}", e[k].get("new", ""), most)
                old(f"{w} {k}", e[k].get("today", ""), e[k].get("at", ""))
            elif k != "look":
                bad(f"{w}: no {k}")
        if not e.get("line", {}).get("figures") and re.search(r"\d", OK_NUMBER.sub("", e.get("line", {}).get("new", ""))):
            look(f"{w}: a number with no file: {e['line']['new']}")
    # ---- the rest
    for i, c in enumerate(p["controls"] if isinstance(p["controls"], list) else []):
        w = f"control {i + 1} ({c.get('where', '')[:30]})"
        if not c.get("new"):
            bad(f"{w}: no new label")
            continue
        new(w, c["new"], 14)
        old(w, c.get("today", ""), c.get("at", ""))
    seen = set()
    for t in p["terms"] if isinstance(p["terms"], list) else []:
        n = len(words(t["means"]))
        if n > 14:
            bad(f"term '{t['term']}': {n} words, under fifteen asked: {t['means']}")
        if re.search(r"\d", OK_NUMBER.sub("", t["means"])) and settled()[0].get(norm(t["term"])) != t["means"]:      # a settled number has its source in terms.csv
            bad(f"term '{t['term']}': a number in the definition: {t['means']}")
        if t["term"].lower() in seen:
            bad(f"term '{t['term']}' is there twice")
        seen.add(t["term"].lower())
        one = settled()[0].get(norm(t["term"]))
        if one is not None and one != t["means"]:
            look(f"term '{t['term']}': the settled definition has changed since; leave it, the last hand puts it in (sync.py)")
        new(f"term '{t['term']}'", t["means"])
    for i, m in enumerate(p["messages"] if isinstance(p["messages"], list) else []):
        new(f"message {i + 1} ({m.get('when', '')[:40]})", m.get("new", ""), 45)
        old(f"message {i + 1}", m.get("today", ""), m.get("at", ""))
    if not (isinstance(p["gain"], dict) and p["gain"].get("score") in (1, 2, 3, 4, 5) and p["gain"].get("why")):
        bad("gain: a score of 1 to 5 and a why, please")
    for u in p["uses"]:
        if not (u.get("word") and u.get("means_here") and u.get("at")):
            bad(f"uses: each needs word, means_here and at: {u}")
    if listed and p["page"] != listed["address"]:
        look(f"page: '{p['page']}', the list says '{listed['address']}'")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    known = {r["file"]: r for r in rows()}
    asked = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(PAGES) if f.endswith(".json"))
    faults = looks = 0
    for name in asked:
        try:
            out = check(name, known.get(name))
        except Exception as e:  # noqa: BLE001  a file of the wrong shape is a fault, not a crash
            out = [f"E {name}: the file has the wrong shape: {type(e).__name__} {e}"]
        if name not in known:
            out.append(f"E {name}: not a file of pages.csv")
        for x in out:
            print(x)
        faults += sum(x.startswith("E") for x in out)
        looks += sum(x.startswith("W") for x in out)
    if not sys.argv[1:]:
        for term, means in settled()[0].items():
            if len(words(means)) > 14 or HYPE.search(means) or EM in means:
                print(f"E terms.csv: '{term}': {len(words(means))} words: {means}")
                faults += 1
        missing = {}
        for n, r in known.items():
            if n not in asked:
                missing.setdefault(r["helper"], []).append(n)
        for h, ns in sorted(missing.items()):
            print(f"missing, helper {h}: {', '.join(ns)}")
    print(f"check: {len(asked)} files, {faults} faults, {looks} to look at")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
