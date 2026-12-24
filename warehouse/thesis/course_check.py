#!/usr/bin/env python3
"""Thesis Builder: a written report against its store, its tables and its own sums (chain 975, session 31025). INTERNAL.

Energy Research Warehouse (ERW). The tool's writer may use no figure its page does not hold, and that rule also stops arithmetic, which
is what thirty readers called analysis (chain 995). Here a writer may work a figure out, and the sum is done again by code. Beside the
report the writer leaves a figures file:

  {"tables":  [{"name": "ruus", "t": "T1", "table": "eia_uranium_supply_annual", "entity": "eia_uranium_supply:us", "variable": "enrichment_from_russia",
                "by": "year", "how": "value", "from": "2020-01-01", "to": "2025-12-31", "times": 0.001}],            tab.values()'s own words
   "sums":    [{"name": "share", "figure": "26", "what": "Russia's part of the enrichment bought in 2025, percent", "how": "100 * a / b",
                "in": {"a": ["ruus", "2025"], "b": [12710, "S12"], "c": [365, "days in a year"], "d": ["othersum"]}}],
   "counts":  [{"figure": "18", "of": "rows of the table of agreements"}],
   "answers": [{"said": "the first words of the sentence, copied", "why": "what was searched and what it showed",
                "words": ["per SWU", "a SWU"], "seen": {"S48": "the market's price, not a cost"}}]}

A sentence that says a thing is absent (nobody says it, no page gives it) is searched for by code: its answers entry names the words, the
whole saved text of every source is searched (search_pages.py), and each source with a hit must stand in "seen" with what it says instead.

check() gives the faults, as lines a writer can act on: a figure no source, table or sum gives; a sum that does not come out; an input its
source does not hold; an id cited and not listed; a first-page figure no section carries; a "not given" nobody tested; words that show
the machinery; a grid whose figures may not be shown. annex() prints every sum, so that a reader sees each one. No model call, no network.
"""
import ast
import json
import math
import operator
import os
import re

import search_pages
import tab

DASH = chr(0x2014)
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}
HELD_GRID = re.compile(r"\b(PJM|MISO|Midcontinent I(?:SO|ndependent System Operator)|NYISO|New York I(?:SO|ndependent System Operator)|ISO-NE|ISO New England|SPP|Southwest Power Pool)\b")
ABSENT = re.compile(r"\b(?:not (?:given|stated|found|disclosed|published|reported|known|named)|no (?:page|source|company|figure|price|one|owner|buyer|seller|developer|operator|plant|firm)\b[^.|]{0,60}\b(?:says?|gives?|states?|tells?|names?|publish\w*|found)|"
                    r"nobody|pages? (?:cited|read)(?: here)? (?:gives?|says?|names?) no|"
                    r"none (?:of|is|was|has|gives?|states?)|the only|(?:does|do|did) not (?:say|state|give|name|disclose|publish))\b", re.I)
NOT_ABSENT = re.compile(r"\bthe only\b", re.I)      # a claim to test, but not one that a search for words can settle
WORKINGS = re.compile(r"\b(?:the (?:checked )?store|the tool|the brief|the notes|this session|second reader)\b", re.I)
WITHHELD = re.compile(r"\bno primary page|not used here|\bcould(?: not)? be read\b", re.I)      # once, on the method, at the report's end
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
WORDS = tuple(int(x) for x in os.environ.get("THESIS_COURSE_WORDS", "5000,7500").split(","))      # chain 998: a thesis with a card for each startup asks for more


class Bad(ValueError):
    pass


def parts(md):
    """(the report before its references, the references)."""
    m = re.search(r"(?m)^#{1,3}\s*(?:\d+\.?\s*)?(?:References|Sources)\s*$", md)
    return (md[:m.start()], md[m.start():]) if m else (md, "")


def strip(t):
    """A text without what holds digits and is no figure: ids, addresses, dates, years, section numbers, list numbers."""
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"\[?\b[ST]\d+\b\]?", " ", t)
    t = re.sub(rf"\b\d{{1,2}}(?:\s*(?:,|and|to)\s*\d{{1,2}})*\s+{MONTH}\b", " ", t)
    t = re.sub(rf"\b{MONTH}\s+\d{{1,2}}(?:,\s*\d{{4}})?\b", " ", t)
    t = re.sub(r"\b(?:19|20)\d\d-\d\d(?:-\d\d)?\b", " ", t)
    t = re.sub(r"\b(?:Q[1-4]|[1-4]Q)\b", " ", t)
    t = re.sub(r"(?i)\b(?:sections?|tables?|findings?|rows?|parts?|steps?)\s+\d+(?:\.\d+)?(?:\s*(?:,|and|to)\s*\d+(?:\.\d+)?)*", " ", t)
    t = re.sub(r"(?m)^\s*(?:#+\s*)?\**\d+(?:\.\d+)*[.)]?\**\s+", " ", t)
    return t


NUM = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\d])")


def numbers(t):
    """[(as written, value, the words about it, whether a word of size follows: million, GW)] of the figures of a text; a year alone (1900 to 2099) and a number that opens a name (45Z, 10-Q) is none."""
    out, s = [], strip(t)
    for m in NUM.finditer(s):
        raw, after = m.group(1), s[max(0, m.start() - 60):m.end() + 50].replace("\n", " ").strip()
        if "," not in raw and "." not in raw and 1900 <= int(raw) <= 2099:
            continue
        out.append((raw, float(raw.replace(",", "")), after, bool(re.match(r"\s*(?:thousand|million|billion|trillion|[kMGT]Wh?|[MB]cf|Mt)\b", s[m.end():m.end() + 12]))))
    return out


def slack(raw):
    """Half of the last digit written; a round whole number (700,000) is read to its last digit that is not a nought, two digits kept."""
    p = len(raw.partition(".")[2])
    if p:
        return 0.5 * 10 ** -p
    d = raw.replace(",", "")
    z = len(d) - len(d.rstrip("0"))
    return 0.5 * 10 ** max(0, min(z, len(d) - 2))


def near(raw, n, pool, sized=False):
    """Whether one of the pool's sorted values is this figure, in its own unit or by thousands."""
    import bisect
    tol = slack(raw) * 1.0001
    sig = len(raw.replace(",", "").replace(".", "").strip("0"))
    for s in ((1, 1e3, 1e-3, 1e6, 1e-6, 1e9, 1e-9) if sig >= 2 or sized else (1,)):
        i = bisect.bisect_left(pool, (n - tol) / s)
        if i < len(pool) and pool[i] <= (n + tol) / s:
            return True
    return False


def reckon(how, names):
    """The value of a plain sum over named inputs."""
    def go(x):
        if isinstance(x, ast.Expression):
            return go(x.body)
        if isinstance(x, ast.Constant) and isinstance(x.value, (int, float)) and not isinstance(x.value, bool):
            return float(x.value)
        if isinstance(x, ast.Name):
            if x.id not in names:
                raise Bad(f"{x.id} is not among its inputs")
            return names[x.id]
        if isinstance(x, ast.BinOp) and type(x.op) in OPS:
            if isinstance(x.op, ast.Pow) and abs(go(x.right)) > 60:
                raise Bad("a power over 60")
            return OPS[type(x.op)](go(x.left), go(x.right))
        if isinstance(x, ast.UnaryOp) and isinstance(x.op, (ast.USub, ast.UAdd)):
            return -go(x.operand) if isinstance(x.op, ast.USub) else go(x.operand)
        raise Bad("only + - * / ** and brackets over its inputs")
    try:
        return go(ast.parse(how, mode="eval"))
    except (SyntaxError, ZeroDivisionError) as exc:
        raise Bad(str(exc)) from exc


def held_numbers(texts):
    out = set()
    for t in texts:
        for raw in re.findall(r"\d[\d,]*(?:\.\d+)?", t or ""):
            try:
                out.add(float(raw.rstrip(",").replace(",", "")))
            except ValueError:
                pass
        for raw in re.findall(r"(?<![\d.,])\d{1,3},\d{1,2}(?![\d,])", t or ""):      # 79,2 on a European page
            out.add(float(raw.replace(",", ".")))
    return sorted(out)


def work(fig, src, values=tab.values):
    """(the tables' values by name, the sums' values by name, the inputs that are plain constants, the faults)."""
    faults, tables, sums, plain = [], {}, {}, []
    of_source = {i: held_numbers([s["url"], *s["said"], *s["claims"]]) for i, s in src.items()}
    for x in fig.get("tables") or []:
        n = str(x.get("name") or "")
        if not re.fullmatch(r"[A-Za-z]\w*", n) or n in tables:
            faults.append(f"tables: {n!r} is no name, or is used twice")
            continue
        if HELD_GRID.search(f"{x.get('entity')} {x.get('variable')} {x.get('where')}".upper().replace("_", " ").replace(":", " ")):
            faults.append(f"tables: {n} is a series of a grid whose figures may not be shown")
        try:
            tables[n] = values(x)
        except Exception as exc:      # noqa: BLE001  the reason is given to the writer
            faults.append(f"tables: {n}: {type(exc).__name__}: {str(exc)[:200]}")
    for x in fig.get("sums") or []:
        n, raw = str(x.get("name") or ""), str(x.get("figure") or "")
        w = f"sum {n or raw!r}"
        if not re.fullmatch(r"[A-Za-z]\w*", n) or n in sums or n in tables:
            faults.append(f"{w}: no name, or a name used twice")
            continue
        if not x.get("what"):
            faults.append(f"{w}: it does not say what it is")
        got, wrong = {}, False
        for k, v in (x.get("in") or {}).items():
            try:
                if len(v) == 1:
                    if v[0] not in sums:
                        raise Bad(f"{v[0]!r} is no sum before it")
                    got[k] = sums[v[0]]
                elif isinstance(v[0], str):
                    if v[0] not in tables:
                        raise Bad(f"{v[0]!r} is no table entry")
                    if str(v[1]) not in tables[v[0]]:
                        raise Bad(f"{v[0]} has no value for {v[1]}")
                    got[k] = tables[v[0]][str(v[1])]
                else:
                    got[k] = float(v[0])
                    if re.fullmatch(r"S\d+", str(v[1])):
                        if v[1] not in src:
                            raise Bad(f"{v[1]} is no source of the store")
                        if not near(f"{v[0]:.10f}".rstrip("0").rstrip(".") if isinstance(v[0], float) else str(v[0]), abs(got[k]), of_source[v[1]]):
                            raise Bad(f"{v[1]} does not hold {v[0]}")
                    elif len(str(v[1])) < 4 or re.fullmatch(r"T\d+", str(v[1])):
                        raise Bad(f"{v[0]} is said to come from {v[1]!r}: name a source S, a table entry with its period, or say what constant it is")
                    else:
                        plain.append(f"{w}: {v[0]:g}, {v[1]}")
            except (Bad, TypeError, IndexError, ValueError) as exc:
                faults.append(f"{w}: input {k}: {exc}")
                wrong = True
        if wrong:
            continue
        try:
            val = reckon(str(x.get("how") or ""), got)
        except Bad as exc:
            faults.append(f"{w}: {x.get('how')!r}: {exc}")
            continue
        sums[n] = val
        r = raw.replace("USD", "").replace("%", "").strip()
        try:
            want = float(r.replace(",", ""))
        except ValueError:
            faults.append(f"{w}: its figure {raw!r} is not one number")
            continue
        if not math.isfinite(val) or abs(abs(val) - abs(want)) > max(slack(r), 10 ** -9) * 1.02:
            faults.append(f"{w}: {x.get('how')} is {val:,.6g}, not {raw}")
    return tables, sums, plain, faults


def first_page(body):
    """The first section after the title that holds findings: the text before the second heading of the report's own level."""
    heads = [m.start() for m in re.finditer(r"(?m)^##\s", body)]
    if len(heads) < 2:
        return body, ""
    return body[heads[0]:heads[1]], body[heads[1]:]


def sentences(body):
    for line in body.split("\n"):
        if not line.strip() or re.fullmatch(r"[|\s:-]+", line):
            continue
        for s in ([line] if line.lstrip().startswith("|") else re.split(r"(?<=[.?!])\s+(?=[A-Z*(])", line)):
            yield s.strip()


def check(md, fig, src, values=tab.values, today=None):
    """(faults, things to look at) as lines."""
    body, refs = parts(md)
    faults, look = [], []
    tables, sums, plain, f = work(fig, src, values)
    faults += f
    look += [f"a constant: {p}" for p in plain]
    # its form
    if DASH in md:
        faults.append("an em dash: " + "; ".join(l.strip()[:80] for l in md.split("\n") if DASH in l)[:400])
    second = [l for l in md.split("\n") if l.strip()][1:2]
    if not second or not re.match(r"Geography .+\| written .+\| \d+ sources cited \|", second[0]):
        faults.append("the second line is not \"Geography ... | written ... | N sources cited | ...\"")
    if not refs:
        faults.append("no heading \"## References\"")
    n = len([w for l in body.split("\n") if not re.fullmatch(r"[|\s:-]*", l) for w in l.replace("|", " ").split() if re.search(r"\w", w)])
    if not WORDS[0] - 1000 <= n <= WORDS[1] + 300:
        faults.append(f"{n} words before the references: {WORDS[0]:,} to {WORDS[1]:,} are wanted")
    for m in WORKINGS.finditer(body):
        faults.append(f"it speaks of its own workings: ...{body[max(0, m.start() - 60):m.end() + 40]!r}")
    told = [m for m in WITHHELD.finditer(body)]
    lines = {body.count("\n", 0, m.start()): m for m in told}
    for m in list(lines.values())[:-1]:
        faults.append(f"it tells the reader of a page it could not read or a sum it does not use: once is enough, at the end: ...{body[max(0, m.start() - 60):m.end() + 30]!r}")
    for l in body.split("\n"):
        if l.startswith("#") and re.search(r"(?i)\b(?:battery|batteries|storage)\b", l):
            faults.append(f"a title about batteries or storage: {l.strip()}")
        lead = re.match(r"\s*(?:\d+\.|[-*])\s+\*\*(.+?)\*\*", l)      # the bold claim that opens a finding is its title
        if lead and re.search(r"(?i)\b(?:battery|batteries|storage)\b", lead.group(1)) and len(lead.group(1).split()) > 4:
            faults.append(f"a finding whose claim is about batteries or storage (tell it as the surplus, the price or the wait, and leave them to the words after): {lead.group(1)}")
    # ids both ways, and each source's own address
    cited, listed = set(re.findall(r"\b[ST]\d+\b", body)), {}
    for l in refs.split("\n"):
        m = re.match(r"\W*([ST]\d+)\b", l)
        if m:
            listed[m.group(1)] = l
    for i in sorted(cited - set(listed)):
        faults.append(f"{i} is cited and not in the references")
    for i in sorted(set(listed) - cited):
        faults.append(f"{i} is in the references and cited nowhere")
    for i, l in listed.items():
        if i[0] == "S" and i not in src:
            faults.append(f"{i} is no source of the store")
        elif i[0] == "S" and src[i]["url"] not in l:
            faults.append(f"{i}: its address in the references is not the store's, {src[i]['url']}")
        elif i[0] == "T" and "http" not in l:
            faults.append(f"{i}: a table with no publisher's address")
    m = re.search(r"\| (\d+) sources cited", second[0]) if second else None
    if m and int(m.group(1)) != len(listed):
        faults.append(f"the second line says {m.group(1)} sources; the references list {len(listed)}")
    # every figure from a source, a table or a sum
    pool = sorted(set(held_numbers([t for s in src.values() for t in (*s["said"], *s["claims"])])) | {abs(v) for t in tables.values() for v in t.values()} | {abs(v) for v in sums.values()})
    said = set()
    for x in fig.get("counts") or []:
        said.add(str(x.get("figure")))
        look.append(f"a count: {x.get('figure')}, {x.get('of')}")
    lost = {}
    for raw, v, where, sized in numbers(body.replace(second[0], "", 1) if second else body):
        if raw in said or v <= 12 and "." not in raw or near(raw, v, pool, sized):
            continue
        lost.setdefault(raw, where)
    faults += [f"figure {raw}: no source, table entry, sum or count gives it: ...{w}..." for raw, w in lost.items()]
    # the first page against the body
    front, rest = first_page(body)
    below = {raw for raw, *_ in numbers(rest)}
    faults += [f"first page: {raw} stands in no section below: ...{w}..." for raw, v, w, _ in numbers(front) if raw not in below and not (v <= 12 and "." not in raw)]
    # what a writer must have tested
    entries = [(re.sub(r"\W+", " ", str(a.get("said") or "")).strip().lower(), a) for a in fig.get("answers") or [] if a.get("why")]
    answered = [a for a, _ in entries]
    for s in sentences(body):
        flat, why = re.sub(r"\W+", " ", s).strip().lower(), ""
        if ABSENT.search(s):
            why = "says a thing is not given, none, or the only one"
        g = HELD_GRID.search(s)
        if g and re.search(r"\d", re.sub(r"\b(?:19|20)\d\d\b", "", strip(s))):
            why = f"names {g.group(1)} beside a figure"
        if why and not any(a and a[:60] in flat for a in answered):
            faults.append(f"untested: a sentence {why}, and no entry of \"answers\" says how that was tested: {s[:160]!r}")
        elif ABSENT.search(NOT_ABSENT.sub("", s)) and not s.lstrip().startswith("#"):
            faults += unsearched(s, next(a for t, a in entries if t and t[:60] in flat), {i: src[i] for i in src if i in cited} or src)
    return faults, look


def unsearched(s, entry, src):
    """What an "answers" entry for an absent thing still owes: words to search for, and a word on each source whose whole page holds them."""
    words = [w for w in entry.get("words") or [] if len(str(w).strip()) >= 3]
    if not words:
        return [f"not searched for: {s[:120]!r}. Give its answers entry \"words\": the phrases a page would use if it did give the thing"]
    seen = entry.get("seen") or {}
    found, _ = search_pages.hits(src, [str(w) for w in words], each=2)
    return [f"{i} may give what {s[:90]!r} says is absent: \"...{got[0]}...\". Mend the sentence, or say in \"seen\" what {i} says instead" for i, got in found.items() if not seen.get(i)]


def annex(fig, src, values=tab.values):
    """Every sum of the report, as a reader can redo it."""
    tables, sums, _, _ = work(fig, src, values)
    t_of = {x["name"]: x.get("t") or x["table"] for x in fig.get("tables") or []}
    out = ["## The sums behind this report", "", "Each figure worked out here, with its inputs and where each comes from. Every sum was done again by a script.", "",
           "| Figure | What it is | How it is worked out |", "|---|---|---|"]
    fmt = lambda v: f"{v:,.4f}".rstrip("0").rstrip(".") if abs(v) < 1000 else f"{v:,.0f}" if float(v).is_integer() or abs(v) >= 1e5 else f"{v:,.2f}".rstrip("0").rstrip(".")      # noqa: E731
    figure = {x["name"]: x["figure"] for x in fig.get("sums") or []}
    for x in fig.get("sums") or []:
        if x["name"] not in sums:
            continue
        how = str(x["how"])

        def put(m):
            v = x["in"].get(m.group(0))
            if v is None:
                return m.group(0)
            if len(v) == 1:
                return f"{figure[v[0]]}"
            if isinstance(v[0], str):
                return f"{fmt(tables[v[0]][str(v[1])])} [{t_of[v[0]]}" + ("" if str(v[1]) == "all" else f", {v[1]}") + "]"
            return f"{fmt(float(v[0]))} [{v[1]}]"
        shown = re.sub(r"(?<![\w.])[A-Za-z]\w*", put, how).replace("**", "^").replace("*", "x")
        out.append(f"| {x['figure']} | {str(x['what']).replace('|', '/')} | {shown.replace('|', '/')} |")
    return "\n".join(out) + "\n"


def of_files(report, figures, sources):
    md = open(report, encoding="utf-8").read()
    fig = json.load(open(figures, encoding="utf-8")) if os.path.exists(figures) else {}
    src = json.load(open(sources, encoding="utf-8"))
    return md, fig, src


if __name__ == "__main__":
    # python warehouse/thesis/course_check.py REPORT.md FIGURES.json SOURCES.json     exit 0 clean, 1 faults
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    md_, fig_, src_ = of_files(*sys.argv[1:4])
    f_, l_ = check(md_, fig_, src_)
    print("\n".join(["FAULTS", *("- " + x for x in f_)] if f_ else ["clean"]))
    print("\n".join(["LOOK AT", *("- " + x for x in l_)] if l_ else []))
    sys.exit(1 if f_ else 0)
