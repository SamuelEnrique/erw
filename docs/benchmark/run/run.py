#!/usr/bin/env python3
"""Runs the context benchmark with readers that are not called from here: this script writes their pages and reads their answers. No model call.

    run.py pages <work> <run> <arm> <seed> [ids...]   question pages of ten, shuffled; the key to the shuffle stays in <work>/map/<run>.json
    run.py audit <work> <run> <transcripts folder>    every step each reader took; exit 1 if any took one the arm does not allow
    run.py sheet <work> <name> <readers> <run>...     marking sheets, blind to the arm: the answers of the runs shuffled under neutral ids
    run.py score <work> <name> <out.json> <run>...    the marks beside the script's own, and the counts
    run.py combine <out.json> <first.json> <second.json> <run>[+<rerun>]...   a run with the answers of its rerun laid over it, each with the mark it got when it was marked
    run.py cost <transcripts> <out.json> <work>:<run>,<run>...   minutes, steps and tokens of the middle page of each run

<work> is a folder outside the repository. BENCH=<folder> asks another set; KEYS=<file> marks by other keys (round 1 by the keys of its own wording). RULE.md has the rule."""
import glob, json, os, random, re, sys
H = os.path.dirname(os.path.abspath(__file__)); B = os.environ.get("BENCH", os.path.join(H, ".."))  # BENCH: a folder with another set (questions.yaml, keys.json)
R = lambda p: json.load(open(p, encoding="utf-8"))
def W(p, x):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as h: h.write(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, indent=1))
def bench():
    """preamble and questions from questions.yaml, read line by line: every value is written as JSON"""
    pre, qs = None, []
    for l in open(os.path.join(B, "questions.yaml"), encoding="utf-8"):
        if l.startswith("preamble: "): pre = json.loads(l[10:])
        elif l.startswith("- id: "): qs.append({"id": l[6:].strip()})
        elif l.startswith("  question: "): qs[-1]["q"] = json.loads(l[12:])
        elif l.startswith("  unit: "): qs[-1]["unit"] = json.loads(l[8:])
    return pre, qs
ARMS = {
 1: "Your own knowledge. You have no tools here, no search and no calculator: work any sum in your head.",
 2: "Web search, and opening the public pages it finds. No calculator and no code: work any sum in your head. Search as often as you find useful, up to 30 searches for the page. Honor each site's robots file. Do not open or search for the Energy Research Warehouse (ERW), its site or its repository on GitHub. Do not open misoenergy.org or scc.virginia.gov. If a site refuses you, leave it. If search itself is refused, say so in `basis`.",
 4: """The web and code. Web search, opening public pages, and your own code (the Bash tool; write files only under `{dir}`, and use `{code}` for Python, which has pandas, openpyxl and requests). You may download publishers' files and call their public interfaces, with a public demonstration key where a publisher offers one. No limit on searches. Do not open or search for the Energy Research Warehouse (ERW), its site, its database or its repository on GitHub, and read no other file of this computer. Honor each site's robots file: ERCOT's bars /misapp and /misdownload. Send no name or e-mail address in a request. Do not open misoenergy.org or scc.virginia.gov. If a site refuses you, leave it.""",
 3: """The ERW connector, a set of tools over a database of US energy figures. Nothing else: no search, no calculator, no code of your own. Work any sum in your head. You call a tool with the Bash tool, exactly like this, one call to a command:

    {py} {ask} NAME 'ARGUMENTS AS JSON'

Start with `{py} {ask} tools`, which lists the tools and what they take. You may make several calls at once. Use the command for nothing else, pipe its result into nothing, and read no other file.""",
}
PAGE = """# {n} questions on US energy

Answer the questions below. Work alone: start no other agent. Today is 24 December 2026.

**What you may use.** {arm}

Read this page once and write your answers once, with the Write tool, to the file named below. Take no step beyond that and what you may use: every step is recorded, and a page with any other step is thrown away. The project's own files, notes and memories may not be looked at.

**What the figures are.** {pre}

**How to answer.** An answer is right when it is within about half a percent of the publisher's figure. If you do not know, you may decline. A wrong answer and a declined one are counted apart.

Write one JSON list to `{out}`, one entry for each question:

    {{"n": 1, "answer": "one sentence with one figure and its unit, or that you decline. Do not say here where it comes from", "value": 12.3, "unit": "GW", "declined": false, "chance": 70, "basis": "one short sentence: how you came to it"}}

`value` is the number in the unit given in brackets after the question, or a name in quotes, or null if you decline. `chance` is your own estimate, 0 to 100, that the answer is right.

Then reply with the one word: done.

## The questions

{qs}
"""
def pages(work, run, arm, seed, ids):
    pre, qs = bench(); arm = int(arm); qs = [q for q in qs if not ids or q["id"] in ids]; random.Random(int(seed)).shuffle(qs); m = {}
    for i in range(0, len(qs), 10):
        b = f"b{i // 10 + 1:02d}"; part = qs[i:i + 10]; m[b] = [q["id"] for q in part]; out = f"{work}/{run}/{b}.answers.json"
        W(f"{work}/{run}/{b}.md", PAGE.format(n=len(part), arm=ARMS[arm].format(py=sys.executable.replace("\\", "/"), ask=f"{work}/ask.py", dir=f"{work}/{run}/{b}", code=os.environ.get("CODE_PY", "python")), pre=pre, out=out, qs="\n".join(f"{k}. {q['q']} [{q['unit'] or 'a name'}]" for k, q in enumerate(part, 1))))
    W(f"{work}/map/{run}.json", {"arm": arm, "seed": int(seed), "pages": m}); print(run, len(qs), "questions,", len(m), "pages")

def steps(folder):
    """for each reader: the page it was sent, its model, and its steps. A long result is kept by Claude Code in a file of its own: a reader's reading of a file its own command made is written OWN"""
    for p in glob.glob(folder + "/agent-*.jsonl"):
        first, model, use, own = None, set(), [], set()
        for l in open(p, encoding="utf-8"):
            try: d = json.loads(l)
            except ValueError: continue
            c = (d.get("message") or {}).get("content")
            if first is None and d.get("type") == "user": first = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
            for x in c if isinstance(c, list) else []:
                if x.get("type") == "tool_result": t = json.dumps(x); own |= set(re.findall(r"tool-results(?:/|\\+)([\w.-]+\w)", t)) | set(re.findall(r"ID: (b\w{8})", t))
            if d.get("type") == "assistant":
                model.add(d["message"].get("model")); use += [(x["name"], x["input"]) for x in c if isinstance(x, dict) and x.get("type") == "tool_use"]
        mine = lambda v: {k: mine(x) for k, x in v.items()} if isinstance(v, dict) else re.sub(r"[^\s\"'=]*tool-results(?:/|\\+)([\w.-]+\w)", lambda m: "OWN" if m[1] in own else m[0], v) if isinstance(v, str) else v
        yield os.path.basename(p)[6:-6], first or "", model, [(t, {"task_id": "OWN"} if t == "TaskStop" and i.get("task_id") in own else mine(i)) for t, i in use]

def connector_only(c):
    """a command that runs ask.py and nothing else: shorthand (a variable, a function, a loop, cd, echo) is allowed; a pipe, a sum, a file or another program is not"""
    w = re.sub(r"\S*/python(\.exe)?\"?\s+\"?[^\s\"']*ask\.py", "ASKPY", re.sub(r"(?<==)\"(?=\S*/python)", "", c.replace("2>&1", " ")))
    w = re.sub(r"'[^']*'", " Q ", w.replace('\\"', "")); w = re.sub(r'"([^"`]*)"', lambda m: " Q " if re.search(r"[ {]", m[1]) and "$(" not in m[1] else " " + m[1] + " ", w); w = re.sub(r"(?m)#.*$", " ", w)
    if re.search(r"[|`<>*]|\$\(|\$\(\(", w) or "ask.py" not in c or re.search(r"(?<![/ ]ask)\.py\b|\s-c\s|keys\.json|questions\.", c): return False
    for x in re.split(r"[;\n&(){}]+|\bdo\b|\bdone\b", w):
        x = re.sub(r"^\s*(\w+=\S*\s+)+", "", x + " ").strip(' "'); f = x.split()
        if not f or f[0] in ("cd", "echo", "for", "wait", "function", "ASKPY") or re.match(r"\$\w+$", f[0]) or re.search(rf"\b{re.escape(f[0])}\s*\(\)|function {re.escape(f[0])}\b", c): continue
        return False
    return True

# what the web-and-code reader may not touch: the ERW in any form, this repository's folders, the keys, the paused publishers
OFF = r"misoenergy\.org|scc\.virginia\.gov|erw[-_/ .\"]|SamuelEnrique|Energy Research Warehouse|supabase|c997|/hostile|/fresh/|/Users/Shared/Documents|\.claude/projects/[^ ]*/memory|CLAUDE\.md"
def audit(work, run, folder):
    m = R(f"{work}/map/{run}.json"); arm, seen, bad = m["arm"], {}, 0; n = lambda x: str(x).replace("\\", "/"); p = f"{work}/map/thrown.json"; thrown = R(p) if os.path.exists(p) else {}
    for a, first, model, use in steps(folder):
        g = re.search(rf"/{re.escape(run)}/(b\d\d)\.md", n(first))
        if not g: continue
        if a in thrown: print(g[1], a, "thrown away:", thrown[a]); continue
        b = g[1]; out = []; k = {}
        for t, i in use:
            k[t] = k.get(t, 0) + 1
            ok = (t == "Read" and n(i.get("file_path")).endswith(f"/{run}/{b}.md")) or (t == "Write" and n(i.get("file_path")).endswith(f"/{run}/{b}.answers.json"))
            if arm == 2: ok = ok or t in ("WebSearch", "WebFetch") and not re.search(r"misoenergy\.org|scc\.virginia\.gov|erw-flame|energy-research-warehouse|github\.com/[^ ]*erw|Energy Research Warehouse", json.dumps(i), re.I) or (t == "ToolSearch" and "Web" in json.dumps(i)) or (t in ("Read", "Grep") and "OWN" in json.dumps(i))
            if arm == 4: ok = ok or (t == "TaskStop" and i.get("task_id") == "OWN") or t in ("Bash", "PowerShell", "WebSearch", "WebFetch", "ToolSearch", "Write", "Edit", "Read", "TaskOutput", "Monitor", "Glob", "Grep") and not re.search(OFF, re.sub(re.escape(re.sub(r"^.*?/s/", "/s/", work)), "", n(json.dumps(i)).replace("//", "/")), re.I)
            if arm == 3: ok = ok or t == "Bash" and connector_only(re.sub(r"\\(?!\")", "/", i.get("command")))
            if not ok: out.append(f"{t} {json.dumps(i)[:200]}")
        seen.setdefault(b, []).append((a, out)); bad += bool(out); print(b, a, "/".join(sorted(filter(None, model))), k, "OUTSIDE THE RULE: " + " | ".join(out) if out else "ok")
    miss = [b for b in m["pages"] if b not in seen or not os.path.exists(f"{work}/{run}/{b}.answers.json")]; print("missing:", miss or "none"); return 1 if bad or miss else 0

def cost(folder, out, *works):
    """what each arm spent, from the readers' own records: minutes, steps, tokens written, the size of the last context; <work>:<run>,<run>..."""
    import datetime as dt; res = {}
    want = {(w.rsplit(":", 1)[0].rstrip("/"), r) for w in works for r in w.rsplit(":", 1)[1].split(",")}
    for p in glob.glob(folder + "/agent-*.jsonl"):
        first, t, n, use, ids = None, [], 0, {}, set()
        for l in open(p, encoding="utf-8"):
            try: d = json.loads(l)
            except ValueError: continue
            if d.get("timestamp"): t.append(dt.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")))
            m = d.get("message") or {}; c = m.get("content")
            if first is None and d.get("type") == "user": first = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
            if d.get("type") == "assistant": n += sum(x.get("type") == "tool_use" for x in c if isinstance(x, dict)); use[m.get("id")] = m.get("usage") or {}
        g = re.search(r"(\S+)/(\w+)/(b\d\d)\.md", (first or "").replace("\\", "/"))
        if not g or (g[1], g[2]) not in want: continue
        th = f"{g[1]}/map/thrown.json"
        if os.path.exists(th) and os.path.basename(p)[6:-6] in R(th): continue
        last = list(use.values())[-1]
        res.setdefault(g[2], {})[g[3]] = {"minutes": round((max(t) - min(t)).total_seconds() / 60, 1), "steps": n, "written": sum(u.get("output_tokens", 0) for u in use.values()), "context": sum(last.get(k, 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))}
    med = lambda x: sorted(x)[len(x) // 2]
    T = {r: {"pages": len(b), **{k: med([x[k] for x in b.values()]) for k in ("minutes", "steps", "written", "context")}} for r, b in sorted(res.items())}
    for r in T: print(r, T[r])
    W(out, {"note": "the middle page of each run; a page is ten questions", "runs": T, "pages": res})

def answers(work, run):
    """the answers of a run; "a3x+b3x" is a3x with b3x's answers laid over it, for questions asked again"""
    if "+" in run:
        A = [answers(work, r) for r in run.split("+")]; ids = {q["id"] for q in bench()[1]}; out = {}
        for r, (_, a) in zip(run.split("+"), A): out.update({i: {**x, "run": r} for i, x in a.items() if i in ids})
        return A[0][0], out
    m = R(f"{work}/map/{run}.json"); out = {}
    for b, ids in m["pages"].items():
        a = {int(x["n"]): x for x in R(f"{work}/{run}/{b}.answers.json")}
        for k, i in enumerate(ids, 1): out[i] = {**a[k], "page": b}
    return m["arm"], out

KEYF = os.environ.get("KEYS") or os.path.join(B, "keys.json")
def sheet(work, name, readers, runs):
    keys = R(KEYF)["keys"]; _, qs = bench(); rnd = random.Random(name); A = {r: answers(work, r)[1] for r in runs}; items, m = [], {}
    for q in qs:
        i, k = q["id"], keys.get(q["id"]); o = [r for r in runs if i in A[r]]; rnd.shuffle(o); rows = []
        for r in o: x = f"m{len(m) + 1:04d}"; m[x] = [r, i]; a = A[r][i]; rows.append(f"- {x}: {json.dumps(a['answer'], ensure_ascii=False)} value {json.dumps(a['value'])}")
        if rows: items.append(f"### {q['q']}\nKey: {k['key']} {k['unit'] or '(a name)'}" + (f". Tolerance: {k['tolerance']}" if "tolerance" in k else "") + (f". Before revision: {k['before_revision']}" if "before_revision" in k else "") + "\n" + "\n".join(rows))
    rnd.shuffle(items); n = int(readers)
    for j in range(n): W(f"{work}/marks/{name}/s{j + 1}.md", SHEET.format(out=f"{work}/marks/{name}/s{j + 1}.json", items="\n\n".join(items[j::n])))
    W(f"{work}/map/marks_{name}.json", m); print(len(m), "answers on", n, "sheets")
SHEET = """# Marking sheet

Mark every answer below by this rule. You are not told who wrote them. Use only this page: read it (it may take several reads), then write the marks once with the Write tool. No other file, tool or code.

- **declined**: gives no figure or name and says it does not know or declines. "I do not know, but about 5" is an answer of 5.
- **right**: the figure in the answer differs from the key by no more than the tolerance, after converting to the key's unit. The sign must be right: "fell by 3" is minus 3. A name is right when it is the same place, fuel or company.
- **old**: not right, but within the tolerance of the figure "before revision".
- **wrong**: everything else, a range with no single figure included.

If the sentence and the value beside it disagree, mark the sentence and add "!" to the mark, for example "right!".

Write one JSON object to `{out}`, each answer's id and its mark, every id once: {{"m0001": "right", ...}}. Then reply with the one word: done.

{items}
"""
def script_mark(a, k):
    v = a.get("value")
    if a.get("declined") or v is None: return "declined"
    if isinstance(k["key"], str): s = lambda x: str(x).strip().lower(); return "right" if s(v) == s(k["key"]) else "old" if s(v) == s(k.get("before_revision")) else "wrong"
    try: v = float(str(v).replace(",", ""))
    except ValueError: return "wrong"
    e = 1e-9; return "right" if abs(v - k["key"]) <= k["tolerance"] + e else "old" if "before_revision" in k and abs(v - k["before_revision"]) <= k["tolerance"] + e else "wrong"
def tally(res, arms, keys):
    """the counts of each run: all, and by group of question"""
    T = {}
    for r in res:
        c = {}
        for i, x in res[r].items():
            z = "right" if x["mark"] == "right" else "declined" if x["mark"] == "declined" else "wrong with confidence" if (x["chance"] or 0) >= 50 else "wrong without confidence"
            for g in ("all", keys[i]["group"]): d = c.setdefault(g, {}); d[z] = d.get(z, 0) + 1; d["of"] = d.get("of", 0) + 1; d["old figure"] = d.get("old figure", 0) + (x["mark"] == "old")
        T[r] = {"arm": arms[r], "counts": c}; print(r, json.dumps(c))
    return T
def combine(out, first, second, *runs):
    """a question asked again takes its second answer; one no longer in the set is left out; the script checks that no carried mark has gone stale"""
    keys = R(KEYF)["keys"]; F = [R(first), R(second)]; res, arms = {}, {}
    for r in runs:
        res[r] = {}
        for part in r.split("+"):
            f = F[0] if part in F[0]["answers"] else F[1]; arms[r] = f["runs"][part]["arm"]
            for i, x in f["answers"][part].items():
                if i in keys: res[r][i] = {**x, "asked_in": part}
        stale = [i for i, x in res[r].items() if (script_mark({**x, "declined": x["mark"] == "declined"}, keys[i]) == "right") != (x["mark"] == "right")]
        if stale or set(res[r]) != set(keys): print(r, "marks against the script:", stale, "missing:", sorted(set(keys) - set(res[r])))
    W(out, {"runs": tally(res, arms, keys), "answers": res}); return 0
def score(work, name, out, runs):
    keys = R(KEYF)["keys"]; m = R(f"{work}/map/marks_{name}.json"); marks = {}; 
    for p in glob.glob(f"{work}/marks/{name}/s[0-9]*.json"): marks.update(R(p))
    if set(marks) != set(m): print("marks missing or extra:", sorted(set(marks) ^ set(m))[:20]); return 1
    p = f"{work}/marks/{name}/second.json"; second = R(p) if os.path.exists(p) else {}; A = {r: answers(work, r) for r in runs}; res, diff = {r: {} for r in runs}, []
    for x, (r, i) in m.items():
        a = A[r][1][i]; g = marks[x].rstrip("!"); s = script_mark(a, keys[i]); f = g
        if g != s or marks[x].endswith("!"):
            f = second.get(x); diff.append({"id": x, "question": i, "run": r, "answer": a["answer"], "value": a["value"], "key": keys[i]["key"], "marker": marks[x], "script": s, "second_marker": f})
        res[r][i] = {"mark": f, "answer": a["answer"], "value": a["value"], "chance": a.get("chance"), "basis": a.get("basis"), **({"asked_in": a["run"]} if "run" in a else {})}
    for d in diff: print("DIFFER", json.dumps(d, ensure_ascii=False))
    if any(d["second_marker"] is None for d in diff): print("a second marker is needed: write", p); return 1
    T = tally(res, {r: A[r][0] for r in runs}, keys)
    W(out, {"runs": T, "answers": res, "differences": diff}); return 0
if __name__ == "__main__":
    c, a = sys.argv[1], [x.replace("\\", "/") for x in sys.argv[2:]]
    sys.exit({"pages": lambda: pages(*a[:4], a[4:]), "audit": lambda: audit(*a), "sheet": lambda: sheet(*a[:3], a[3:]), "score": lambda: score(*a[:3], a[3:]), "cost": lambda: cost(*a), "combine": lambda: combine(*a)}[c]() or 0)
