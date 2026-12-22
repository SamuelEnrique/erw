#!/usr/bin/env python3
"""Thesis Builder: from a niche's name to a report two cold readers have read, as one command (chain 975, session 31025). INTERNAL.

Energy Research Warehouse (ERW). Chain 995 found that an agent writing from the checked store is read at 7 to 8 where the tool's own assembly
is read at 5 to 7. This is that course with no person in it. Every step that is code is done here; every step that is a reader's or a
writer's is a task file, answered by a file, by a session standing in for the model (USD 0). Run again, the command takes what has been
answered and goes on. Tasks that do not wait on one another are named together, so that they can be done at once.

    python warehouse/thesis/course.py --niche "US crude oil exports" --key crude --work DIR [--geo "United States"] [--passes 4]

  lists    only for a niche the store does not hold: new_niche.py, its question, its series, both lists, their second reader
  gather   the store brought to today before anyone writes (course/gather.md): the overtaken cells, the latest issues, the main companies'
           last ninety days, the year's missing deals, what one unit earns; from the second pass on the editor's first half (course/look.md):
           the report read as the next reader will read it. What is found is a fill: code checks that each passage stands in its page, another
           agent marks each cell, and only what is right enters the store
  write    the report from the store's text and the tables (course/writer.md), or the editor's mend of it (course/mend.md); then
           course_check.py: every figure traced, every sum done again. A report with a fault goes back to its writer
  read     two readers, each alone, each given a copy under a name that says nothing of the pass (course/reader.md)
  again    until both give --bar (8), or --passes versions (4) have been read

Exit 0: the course is over: DIR/summary.md (each version's scores, the meter of tokens and hours, course_meter.py). 3: tasks wait, one line each:
TASK file -> the file that answers it. 4: the niche is refused, with the reason. 2: bad input. The keys of figures.json and must.json that name
a rewritten event are pointed at it again.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import course_check as cc  # noqa: E402
import course_meter as cm  # noqa: E402
import course_store as cs  # noqa: E402
import fill as fl  # noqa: E402

BRIEFS = "warehouse/thesis/course"
SCORE = re.compile(r"(?i)\b(SHOW|NOT YET)\b\W{1,6}(\d+(?:\.\d+)?)\s*(?:of|out of|/)\s*10\b")


class Waiting(Exception):
    """Tasks that wait: [(task file, answer file, why)]."""

    def __init__(self, tasks):
        super().__init__("; ".join(f"{t} -> {a}" for t, a, _ in tasks))
        self.tasks = tasks


def rel(p):
    try:
        r = os.path.relpath(p, ROOT)
    except ValueError:
        r = ".."
    return (os.path.abspath(p) if r.startswith("..") else r).replace("\\", "/")


def put(path, t):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(t if isinstance(t, str) else json.dumps(t, indent=1, ensure_ascii=False) + "\n")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def repoint(key, fill, before, year, folder):
    """The side lists' pointers (a date and an event's first words) that a rewritten event left behind, set to it again; the fill's own key
    figures, for a niche that names none. Gives the pointers that still name no event."""
    lost = []
    moved = []      # (old event, new event)
    for e in fill.get("events") or []:
        old = fl.pointed_at(e, before) if before else None
        new = next((o for o in year["events"] if o["date"] == e.get("date") and o["what"] == e.get("what")), None)
        if old and new and (old["date"], old["what"]) != (new["date"], new["what"]):
            moved.append((old, new))
    first = lambda e: " ".join(e["what"].split()[:9])      # noqa: E731
    names = lambda x: sum(o["date"] == x["date"] and o["what"].startswith(x["event"]) for o in year["events"])      # noqa: E731
    for name in ("figures", "must", "aside"):
        path = os.path.join(folder, name + ".json")
        if not os.path.exists(path):
            continue
        side = load(path)
        held = side.get(key) if name != "aside" else (side.get(key) or {}).get("ranks")
        changed = False
        for x in held or []:
            if names(x) == 1:
                continue
            hit = next((n for o, n in moved if o["date"] == x["date"] and o["what"].startswith(x["event"])), None)
            was = [o for o in (before or {}).get("events") or [] if o["date"] == x["date"] and o["what"].startswith(x["event"])]
            if hit:
                x["date"], x["event"], changed = hit["date"], first(hit), True
            elif names(x) > 1 and len(was) == 1:      # a new event of the day opens with the same words: the pointer keeps the one it named
                words = was[0]["what"].split()
                x["event"], changed = next((s for s in (" ".join(words[:i]) for i in range(len(x["event"].split()), len(words) + 1)) if names({"date": x["date"], "event": s}) == 1), was[0]["what"]), True
            else:
                lost.append(f"{name}: {x['date']} {x['event']}")
        if name == "figures" and not held and fill.get("key_figures"):
            good = [dict(date=x["date"], event=x["event"]) for x in fill["key_figures"] if names(x) == 1]
            if good:
                side[key], changed = good, True
        if changed:
            put(path, side)
    return lost


class Course:
    def __init__(self, a, today=None, read=None, series=None, values=None, log=print):
        self.a, self.today, self.read, self.log = a, today or dt.datetime.now(dt.timezone.utc).date(), read, log
        self.folder, self.series, self.values = fl.STORE, series, values or cc.tab.values
        self.dir = os.path.abspath(a.work)
        self.desk = os.path.join(ROOT, "runs", "course_read")      # a reader's copy and verdict, away from the other versions' (outside git)

    def w(self, name):
        return os.path.join(self.dir, name)

    def v(self, n, tail):
        return self.w(f"{self.a.key}_v{n}{tail}")

    def task(self, name, answer, body, why=""):
        """A task file is written once: its age is the stage's beginning. It is written again only when its answer lies elsewhere (a report
        changed before it was read: the copy to read is another one)."""
        path = self.w(name)
        if not os.path.exists(path) or rel(answer) not in open(path, encoding="utf-8").read():
            put(path, f"# Task: {self.a.niche} ({self.a.key})\n\nWork in `{ROOT.replace(chr(92), '/')}`; begin every shell command with a cd to it. Today is {self.today} (read `date -u`). Scripts and files of your own go in `runs/course_work/{self.a.key}_{name.rsplit('.', 1)[0]}/` and nowhere else: others are at work beside you.\n\n" + body.strip() + "\n")
        return (rel(path), rel(answer), why)

    # the store ----------------------------------------------------------------------------------------------------------------------

    def lists(self):
        import new_niche as nn
        if os.path.exists(os.path.join(self.folder, "companies", self.a.key + ".json")):
            return
        import run as rn
        rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(self.a.in_dir)
        x = argparse.Namespace(niche=self.a.niche, geo=self.a.geo, key=self.a.key, work=self.w("lists"), in_dir=self.a.in_dir)
        cat = rn.sr.catalog(rn.TABLE_DIR, lambda *_: None)
        try:
            comp, year, entry, missing, dropped = nn.build(x, cat, rn.sr, rn.ft, self.today, log=self.log, about=lambda t: rn.table_about(t, full=True))
        except nn.si.Waiting as exc:
            raise Waiting([("", "", str(exc).replace(chr(92), "/").replace(ROOT.replace(chr(92), "/") + "/", ""))]) from exc
        nn.keep(comp, year, entry, self.folder)
        put(self.w("lists/lacking.txt"), "\n".join(missing + [f"not kept: {d['claim'][:160]} ({d['mark']}: {d['why'][:160]})" for d in dropped]) + "\n")
        self.log(f"lists: {len(comp['companies'])} companies, {len(year['events'])} events, {len(entry['own'])} series; {len(missing)} things lacking")

    def gather(self, n):
        """Stage n's fill, then once more the cells its second reader refused, written right (session 31029, uranium: the law of 3 December fell
        out of the store because its page was the signing notice and not the bill). A stage whose store is written is past."""
        if os.path.exists(self.w(f"store{n}.md")):
            return
        self.take(n)
        for turn, tag in enumerate(("b", "c")):      # the second turn only for a claim whose words were still off its page
            dropped = load(self.last_dropped(n))["dropped"]
            if not dropped:
                break
            self.take(f"{n}{tag}", dropped, self.last_dropped(n))

    def last_dropped(self, n):
        """The list of a stage's cells that no reader found right: after the round that writes them right, when there was one."""
        return next(p for p in (self.w(f"gather{n}{tag}_merged.json") for tag in ("c", "b", "")) if os.path.exists(p) or p.endswith(f"gather{n}_merged.json"))

    def take(self, n, refused=(), refusals=""):
        k, fill_p, note = self.a.key, self.w(f"gather{n}.json"), self.w(f"gather{n}_note.md")
        done = self.w(f"gather{n}_merged.json")
        if os.path.exists(done):
            return
        if not os.path.exists(fill_p):
            where = (f"- key `{k}`, niche `{self.a.niche}`, geography `{self.a.geo}`\n- the store: `{rel(self.folder)}/companies/{k}.json` and `{rel(self.folder)}/events/{k}.json`; its key figures: `{rel(self.folder)}/figures.json` "
                     f"(\"{k}\"; when it has none, name them in the fill as `\"key_figures\": [{{\"date\", \"event\": the event's first words}}]`)\n")
            if refused:
                t = self.task(f"right{n}.md", fill_p, f"A second reader opened the page of every cell of your fill `{rel(refusals.replace('_merged', ''))}` and refused {len(refused)}. The right ones are in the store. Write the "
                              f"refused ones right, and nothing else.\n\n{where}- the refused cells and why: `{rel(refusals)}` (\"dropped\")\n"
                              f"- write the fill: `{rel(fill_p)}` (\"by\": \"gatherer, {k} {n}\"), in the form at the top of `warehouse/thesis/fill.py` and by `docs/state/c975/fill_instructions.md`\n\n"
                              "Open the page the reason names, or the one that says it, and write the cell with that page's address and words. A cell says only what its own one page says: when the day stands on one page and "
                              "the matter on another, the event tells the one and its state the other. An event whose own line was refused left the store with its state: write "
                              "both. An event whose state alone was refused is in the store: write it whole again with `gap` set to its first eight to twelve words. A company is written under its own name with the "
                              "refused cells only. When the reason is a judgment you cannot answer from a page, leave the cell out. `fill.py check` says clean; with nothing to write, a fill with empty lists. No new "
                              "finds here, at most 6 searches, about 15 minutes, no commit. Reply in at most five lines.")
            elif str(n).endswith("p"):
                m = str(n)[:-1]
                t = self.task(f"more{n}.md", fill_p, f"You wrote `{rel(self.v(m, '.md'))}`. A proof reader opened pages it cites and found words that bear on its claims and that the store does not hold: `{rel(self.v(m, '_proof.md'))}`, the entries "
                              f"that say NOT IN THE STORE or give a page's words with its address. Bring those facts into the store, and nothing else: no new finds, no search.\n\n{where}- write the fill: `{rel(fill_p)}` (\"by\": \"editor, {k} {n}\"), in the form at the top of "
                              "`warehouse/thesis/fill.py` and by `docs/state/c975/fill_instructions.md`\n\nOpen each page yourself and write the cell with its address and words. A fact that completes an event the store holds: write that event whole again with "
                              "`gap` set to its first eight to twelve words. An entry the store does hold already: leave it out. `fill.py check` says clean; with nothing to write, a fill with empty lists. Do not change the report yet: its task comes "
                              "when a second reader has marked the cells. About 10 minutes, no commit. Reply in at most four lines.")
            elif n == 1:
                again = fl.look_again(fl.store_companies(k), fl.store_events(k), self.today)
                put(self.w(f"again{n}.txt"), "\n".join("- " + x for x in again) + "\n")
                t = self.task(f"gather{n}.md", fill_p, f"Follow `{BRIEFS}/gather.md` whole.\n\n{where}- cells time may have overtaken: `{rel(self.w(f'again{n}.txt'))}`\n- write the fill: `{rel(fill_p)}` (\"by\": \"gatherer, {k} {n}\")\n"
                              f"- write the note: `{rel(note)}`")
            else:
                m = n - 1
                t = self.task(f"look{n}.md", fill_p, f"Follow `{BRIEFS}/look.md` whole.\n\n{where}- the report: `{rel(self.v(m, '.md'))}`; its writer's note: `{rel(self.v(m, '_notes.md'))}`; the store as its writer had it: `{rel(self.w(f'store{m}.md'))}`\n"
                              f"- the verdicts: `{rel(self.v(m, '_a.md'))}` and `{rel(self.v(m, '_b.md'))}`\n- the cells the second reader refused last time: `{rel(self.last_dropped(m))}` (\"dropped\")\n- write the fill: `{rel(fill_p)}` (\"by\": \"editor, {k} {n}\")\n- write the note: `{rel(note)}`")
            raise Waiting([t])
        try:
            fill = load(fill_p)
        except ValueError as exc:
            raise Waiting([("mend", rel(fill_p), f"it is not JSON: {exc}")]) from exc
        fill.update(key=k, niche=(fl.store_companies(k) or {}).get("niche") or self.a.niche, geography=self.a.geo)
        comp, year = fl.store_companies(k), fl.store_events(k)
        faults = (fl.check(fill, self.read) if self.read else fl.check(fill)) + fl.told_twice(fill, year)
        if faults:
            put(self.w(f"gather{n}_faults.txt"), "\n".join(faults) + "\n")
            raise Waiting([("mend", rel(fill_p), f"{len(faults)} lines in {rel(self.w(f'gather{n}_faults.txt'))}; the first: {faults[0][:200]}")])
        cells = fl.cells(fill)
        if not cells:
            put(done, {"kept": 0, "dropped": [], "pointers": []})
            return
        sheet, marks_p = self.w(f"gather{n}_sheet.json"), self.w(f"gather{n}_marks.json")
        s = fl.sheet(fill)
        if not os.path.exists(marks_p):
            put(sheet, json.loads(fl.hyphens(json.dumps(s, ensure_ascii=False))))
            raise Waiting([self.task(f"mark{n}.md", marks_p, f"You are the second reader. Follow `docs/state/c975/second_reader.md` whole.\n\n- your sheet: `{rel(sheet)}` ({len(cells)} cells)\n- write the marks: `{rel(marks_p)}` (\"by\": \"second reader, {k} {n}\")\n"
                                     "- the filler's note and fill are not yours to read.")])
        marks = load(marks_p)
        if not marks.get("by") or marks["by"] == fill.get("by"):
            raise Waiting([("mend", rel(marks_p), "it is signed by the filler, or by nobody: the second reader is someone else")])
        unread = [i for i, _, _ in cells if (marks.get("marks") or {}).get(i, {}).get("mark") not in fl.MARKS]
        if unread:
            raise Waiting([("mend", rel(marks_p), "no mark for " + ", ".join(unread[:12]))])
        before = json.loads(json.dumps(year))
        comp, year, kept, dropped = fl.merge(fill, marks, comp, year, self.today.isoformat())
        wrong = fl.cl.validate(comp) + fl.yl.validate(year)
        if wrong:
            raise Waiting([("mend", rel(fill_p), "the merged store would not be sound: " + "; ".join(wrong[:4]))])
        fl.cl.save(comp, os.path.join(self.folder, "companies"))
        fl.yl.save(year, os.path.join(self.folder, "events"))
        lost = repoint(k, fill, before, year, self.folder)
        put(done, {"kept": kept, "dropped": dropped, "pointers": lost})
        self.log(f"gather {n}: {kept} of {len(cells)} cells kept" + (f"; pointers that name no event: {'; '.join(lost)}" if lost else ""))

    def store(self, n, again=False):
        path = self.w(f"store{n}.md")
        if os.path.exists(path) and not again:
            return
        series, tables = self.series(self.a) if self.series else ([], [])
        text, src = cs.text(self.a.key, fl.store_companies(self.a.key), fl.store_events(self.a.key), self.today, self.w("ids.json"), series, tables, self.folder)
        put(self.w(f"sources{n}.json"), src)
        put(path, text)
        self.log(f"store {n}: {len(text):,} characters, {len(src)} sources")

    # the report ---------------------------------------------------------------------------------------------------------------------

    def write(self, n):
        report, figures, note = self.v(n, ".md"), self.v(n, "_figures.json"), self.v(n, "_notes.md")
        full = self.v(n, "_full.md")
        if os.path.exists(full) and os.path.getmtime(full) >= max(os.path.getmtime(report), os.path.getmtime(figures)):
            return
        if not (os.path.exists(report) and os.path.exists(figures)):
            give = (f"- the store: `{rel(self.w(f'store{n}.md'))}`; its sources, for the check: `{rel(self.w(f'sources{n}.json'))}`\n" + "".join(f"- the note of gathering {i}: `{rel(self.w(f'gather{i}_note.md'))}`\n" for i in range(1, n + 1) if n == 1 or i < n)
                    + (f"- the cells the second reader refused, and why: `{rel(self.last_dropped(1))}` (\"dropped\")\n" if n == 1 else "")
                    + f"- write the report: `{rel(report)}`\n- the figures file: `{rel(figures)}`\n- the note: `{rel(note)}`\n"
                    f"- the check: `python {BRIEFS.rsplit('/', 1)[0]}/course_check.py {rel(report)} {rel(figures)} {rel(self.w(f'sources{n}.json'))}`")
            if n == 1:
                raise Waiting([self.task(f"write{n}.md", report, f"Follow `{BRIEFS}/writer.md` whole.\n\n- niche: {self.a.niche}; geography: {self.a.geo}\n{give}")])
            m = n - 1
            raise Waiting([self.task(f"mend{n}.md", report, f"Follow `{BRIEFS}/mend.md` whole.\n\n- the report to mend: `{rel(self.v(m, '.md'))}`, its figures file `{rel(self.v(m, '_figures.json'))}`\n- the verdicts: `{rel(self.v(m, '_a.md'))}` and `{rel(self.v(m, '_b.md'))}`\n"
                                     f"- the first half's note: `{rel(self.w(f'gather{n}_note.md'))}`; the cells not kept: `{rel(self.last_dropped(n))}` (\"dropped\")\n{give}")])
        try:
            fig = load(figures)
        except ValueError as exc:
            raise Waiting([("mend", rel(figures), f"it is not JSON: {exc}")]) from exc
        md, src = open(report, encoding="utf-8").read(), load(self.w(f"sources{n}.json"))
        faults, look = cc.check(md, fig, src, self.values)
        put(self.v(n, "_check.txt"), "\n".join([*(["FAULTS"] + ["- " + x for x in faults] if faults else ["clean"]), "LOOK AT", *("- " + x for x in look)]) + "\n")
        if faults:
            raise Waiting([("mend", rel(report), f"{len(faults)} lines in {rel(self.v(n, '_check.txt'))}; the first: {faults[0][:200]}")])
        put(full, md.rstrip() + "\n\n" + cc.annex(fig, src, self.values))
        self.log(f"write {n}: clean, {len(fig.get('sums') or [])} sums, {len(fig.get('tables') or [])} series")
        old = self.old_tables(fig)
        if old:
            self.log(f"write {n}: its publisher may have a newer release; run the connector again: " + ", ".join(f"{t} (read {d})" for t, d in old))

    def old_tables(self, fig, days=40):
        """The tables of a report last read over 40 days ago (session 31031, renewable gas 2: EIA's vehicle gas of 2025 was 53.1 billion cubic
        feet in a table read on 24 October and 64.8 on EIA's page of 30 November, and a reader stopped there)."""
        out = []
        for t in sorted({str(x.get("table") or "") for x in fig.get("tables") or []} - {""}):
            try:
                d = cc.tab.day_read(t)
            except (OSError, ValueError):
                continue
            if d and (self.today - dt.date.fromisoformat(d)).days > days:
                out.append((t, d))
        return out

    def proof(self, n):
        """Before two strangers read a version, a third tries its claims against its own tables and passages, and the writer mends it in place
        (session 31029: curtailment 2 lost both readers on a first-page claim that its own table contradicts). A version already out with its
        readers is left alone."""
        said, done = self.v(n, "_proof.md"), self.v(n, "_proof_done.md")
        if os.path.exists(done) or os.path.exists(self.w(f"read{n}a.md")) or os.path.exists(self.v(n, "_a.md")):
            return
        k = f"- the report, with its sums: `{rel(self.v(n, '_full.md'))}`\n- its figures file: `{rel(self.v(n, '_figures.json'))}`\n- the store: `{rel(self.w(f'store{n}.md'))}`; its passages: `{rel(self.w(f'sources{n}.json'))}`\n"
        if not os.path.exists(said):
            raise Waiting([self.task(f"proof{n}.md", said, f"Follow `{BRIEFS}/proof.md` whole.\n\n{k}- write: `{rel(said)}`")])
        first = next((l for l in open(said, encoding="utf-8").read().split("\n") if l.strip()), "").strip(" #*`")
        if first.upper().startswith("CLEAN"):
            put(done, "Nothing to mend.\n")
            return
        if not re.match(r"\d+ TO MEND", first, re.I):
            raise Waiting([("mend", rel(said), "its first line is neither CLEAN nor N TO MEND")])
        more = ""
        if re.search(r"not in the store|neither [\w ]{1,30} is in the store", open(said, encoding="utf-8").read(), re.I):
            # what a cited page says and the store lacks goes in by the same door as every fact, before the version is mended (session 31031, crude 3: a page-one claim on what a sale to
            # Europe paid failed on two pages the report cited, and neither figure was in the store)
            late, kept = [f"{n}p", f"{n}pb"], lambda tag: load(self.w(f"gather{tag}_merged.json"))["kept"]
            if not os.path.exists(self.w(f"gather{late[0]}_merged.json")):
                self.take(late[0])
                if kept(late[0]):
                    self.store(n, again=True)
            dropped = load(self.w(f"gather{late[0]}_merged.json"))["dropped"]      # its refused cells go back once, like any other's
            if dropped and not os.path.exists(self.w(f"gather{late[1]}_merged.json")):
                self.take(late[1], dropped, self.w(f"gather{late[0]}_merged.json"))
                if kept(late[1]):
                    self.store(n, again=True)
            if kept(late[0]) or (dropped and kept(late[1])):
                more = f"What it found on the pages and the store lacked has been gathered and marked: the kept cells of `{rel(self.w(f'gather{n}p.json'))}` are in the store now (`{rel(self.w(f'gather{n}p_merged.json'))}` lists any refused), so use them. "
        raise Waiting([self.task(f"answer{n}.md", done, f"You wrote `{rel(self.v(n, '.md'))}`. A proof reader tried its claims against its own tables and the store's passages: `{rel(said)}`. {more}For each entry, open the table or "
                                 "the passage and mend the report in place, or keep the words and say why. A rewording keeps the rules of "
                                 f"`{BRIEFS}/writer.md`: no new figure that is not in the store or a table, no longer than before. A claim mended on the first page is mended in its section too.\n\n{k}"
                                 f"- the check, clean before you finish: `python {BRIEFS.rsplit('/', 1)[0]}/course_check.py {rel(self.v(n, '.md'))} {rel(self.v(n, '_figures.json'))} {rel(self.w(f'sources{n}.json'))}`\n"
                                 f"- last of all, write: `{rel(done)}`: one line for each entry, mended or kept and why. About 15 minutes, no search, no commit. Reply in at most five lines.")])

    def reads(self, n):
        """The two scores of a version, or the readers' tasks."""
        out, wait = [], []
        text = open(self.v(n, "_full.md"), encoding="utf-8").read()
        for who in "ab":
            token = hashlib.sha256(f"{self.a.key} {who} {text}".encode("utf-8")).hexdigest()[:8]
            copy, mine, kept = os.path.join(self.desk, token, "report.md"), os.path.join(self.desk, token, "verdict.md"), self.v(n, f"_{who}.md")
            if not os.path.exists(mine) and not os.path.exists(kept):
                put(copy, text)
                wait.append(self.task(f"read{n}{who}.md", mine, f"Follow `{BRIEFS}/reader.md` whole.\n\n- the report: `{rel(copy)}`\n- write your verdict: `{rel(mine)}`\n- read nothing else in this folder or the one above it."))
                continue
            verdict = open(mine if os.path.exists(mine) else kept, encoding="utf-8").read()
            m = SCORE.search("\n".join([l for l in verdict.split("\n") if l.strip()][:4]))
            if not m:
                wait.append(("mend", rel(mine), "its first line gives no score of the form \"SHOW, 8 of 10\""))
                continue
            if not os.path.exists(kept):
                put(kept, verdict)
            out.append((float(m.group(2)), m.group(1).upper()))
        if wait:
            raise Waiting(wait)
        return out

    def go(self):
        self.lists()
        got = []
        for n in range(1, self.a.passes + 1):
            self.gather(n)
            self.store(n)
            self.write(n)
            self.proof(n)
            self.write(n)      # the version the proof changed is checked again
            got.append(self.reads(n))
            self.log(f"read {n}: " + ", ".join(f"{s:g} {w}" for s, w in got[-1]))
            if all(s >= self.a.bar for s, _ in got[-1]):
                break
        return got


def series_of(a):
    """(the niche's own and near series as lines, the other tables) from the warehouse's catalog."""
    import new_niche as nn
    import run as rn
    rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)
    cat = rn.sr.catalog(rn.TABLE_DIR, lambda *_: None)
    entry, today, lines, used = rn.ft.match(a.niche), dt.date.today(), [], set()
    for kind in ("own", "near"):
        for rule in (entry or {}).get(kind) or []:
            hits = [e for e in rn.ft.offered(cat) if rn.ft.rule_matches(rule, e)]
            for e in hits[:6]:
                if e["id"] in used:
                    continue
                used.add(e["id"])
                lines.append(f"{e.get('table') or e['id']} | {e.get('entity', '')} | {e.get('variable', '')} | {e.get('unit') or ''} | {e.get('span') or ''} | "
                             + ("the niche's own question: " if kind == "own" else "bears on it: ") + str(rule.get("what") or e.get("title") or "")
                             + (f" ({len(hits)} such series in the table)" if len(hits) > 6 else ""))
    return lines, list(nn.us_tables(cat, rn.sr, rn.ft, today, lambda t: rn.table_about(t)[:200]).values())


def summary(c, got):
    rows = cm.write(c.dir)
    best = max(range(len(got)), key=lambda i: (min(s for s, _ in got[i]), sum(s for s, _ in got[i]), i))      # the later of two equal ones: it holds the mends
    t = (f"# {c.a.niche}: the course\n\n" + ("Both readers gave the bar." if all(s >= c.a.bar for s, _ in got[-1]) else f"{len(got)} versions were read and no version has two readers at {c.a.bar:g}.")
         + f" The one to show: `{rel(c.v(best + 1, '_full.md'))}`.\n\n| Version | Reader a | Reader b |\n|---|---|---|\n"
         + "\n".join(f"| {i} | " + " | ".join(f"{s:g}, {w.lower()}" for s, w in g) + " |" for i, g in enumerate(got, 1)) + "\n\n## What it took\n\n" + cm.table(rows))
    put(c.w("summary.md"), t)
    return best + 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thesis Builder: from a niche's name to a report two cold readers have read (USD 0)")
    for x in ("niche", "key", "work"):
        ap.add_argument("--" + x, required=True)
    ap.add_argument("--geo", default="United States")
    ap.add_argument("--in-dir", default=cc.tab.MAIN)
    ap.add_argument("--passes", type=int, default=4)
    ap.add_argument("--bar", type=float, default=8)
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not re.fullmatch(r"[a-z][a-z0-9_]{1,30}", a.key):
        print("the key is lower-case letters, digits and _")
        return 2
    os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
    over = os.environ.get("THESIS_TABLE_OVER")
    if over:      # a reader's or a writer's own python reads the waiting tables too
        put(os.path.join(ROOT, "runs", "tables_over.txt"), over + "\n")
    import standin as si
    c = Course(a, series=series_of)
    with si.no_keys():
        try:
            got = c.go()
        except Waiting as exc:
            for t, answer, why in exc.tasks:
                print(f"MEND {answer}: {why}" if t == "mend" else f"TASK {t} -> {answer}" if t else f"WAITING: {why}")
            return 3
        except Exception as exc:      # noqa: BLE001  a refusal is told, anything else is raised
            if type(exc).__name__ == "Refused":
                print(f"REFUSED: {exc}")
                return 4
            raise
    best = summary(c, got)
    print(f"DONE: {len(got)} versions read; the one to show is version {best}; {rel(c.w('summary.md'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
