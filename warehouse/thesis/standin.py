#!/usr/bin/env python3
"""Thesis Builder: a whole run with a session standing in for the model, at USD 0 (chain 975, session 31001). INTERNAL.

Energy Research Warehouse (ERW). Way 1 of docs/reviews/review-2026-12-15-thesis.md had an agent write a report from what
the tool gives its writer; the report did not pass through the tool's own assembly. Here it does. The run's own code
(run.py, execute_market) goes from the niche's name to the finished report. Every call it would make to a model stops the
run, writes the call word for word to a file and names the file its answer goes in; run again, the answers written so far
are replayed and the run goes on to the next. Nothing is sent anywhere: there is no client to send it with.

    python warehouse/thesis/standin.py --niche "US LNG export terminals" --geo "United States" --work DIR --in-dir TABLES
        exit 3   a call waits: its prompt is DIR/NN_name.md, its answer (JSON, in the schema given) goes in DIR/NN_name.json
        exit 0   the report stands: DIR/state.json (as a run saves it), DIR/report.md (as a reader reads it), DIR/log.txt
        exit 1   the run failed; the reason is printed and in DIR/log.txt
        exit 4   the fit check refused the niche, before any call

An answer is kept with the fingerprint of the call it answers. A call whose words changed since (the store was filled, an
instruction was mended) is asked again and the old answer is put beside it as .old; --keep takes the old answers.
The run's paid searches are not made: the niche's store (lists/store/) is what the writer has.
"""

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SKIP = ("classify: the words of the niche's series",)      # the run goes on with the niche's own words, as when the call fails


class Waiting(Exception):
    """A call has no answer yet."""


class NoClient:
    def create(self, **kw):
        raise RuntimeError("no model is called in this run")

    stream = create


def misfit(x, schema, where="answer"):
    """Why an answer is not in the schema a model would be held to, or ""."""
    kind = schema.get("type")
    if isinstance(kind, list):
        whys = [misfit(x, dict(schema, type=k), where) for k in kind]
        return "" if "" in whys else whys[0]
    if schema.get("enum") is not None and x not in schema["enum"]:
        return f"{where}: {x!r} is not one of {schema['enum']}"
    if kind == "object":
        if not isinstance(x, dict):
            return f"{where}: an object is wanted"
        props = schema.get("properties") or {}
        for k in schema.get("required") or ():
            if k not in x:
                return f"{where}: {k} is missing"
        for k, v in x.items():
            if k not in props:
                return f"{where}: {k} is not a field"
            why = misfit(v, props[k], f"{where}.{k}")
            if why:
                return why
    elif kind == "array":
        if not isinstance(x, list):
            return f"{where}: a list is wanted"
        return next((w for w in (misfit(v, schema.get("items") or {}, f"{where}[{i}]") for i, v in enumerate(x)) if w), "")
    elif kind in ("string", "integer", "number", "boolean"):
        ok = {"string": isinstance(x, str), "integer": isinstance(x, int) and not isinstance(x, bool),
              "number": isinstance(x, (int, float)) and not isinstance(x, bool), "boolean": isinstance(x, bool)}[kind]
        return "" if ok else f"{where}: a {kind} is wanted"
    return ""


class Desk:
    """The folder where calls wait and answers are read."""

    def __init__(self, folder, keep=False, log=print):
        self.folder, self.keep, self.log, self.n = folder, keep, log, 0
        os.makedirs(folder, exist_ok=True)

    def answer(self, what, system, message, schema):
        self.n += 1
        name = f"{self.n:02d}_" + re.sub(r"[^a-z0-9]+", "-", what.lower()).strip("-")[:60]
        base = os.path.join(self.folder, name)
        text = f"{system}\n\n{message}\n\n{json.dumps(schema, sort_keys=True)}"
        mark = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
        if os.path.exists(base + ".json"):
            held = open(base + ".mark", encoding="utf-8").read().strip() if os.path.exists(base + ".mark") else ""
            if held == mark or self.keep:
                try:
                    got = json.load(open(base + ".json", encoding="utf-8"))
                except ValueError as exc:
                    raise Waiting(f"{base}.json is not JSON: {exc}") from exc
                why = misfit(got, schema)
                if why:
                    raise Waiting(f"{base}.json does not fit its schema: {why}. Mend it and run again.")
                self.log(f"  call {self.n} ({what}): answered by a session standing in for the model")
                return got
            os.replace(base + ".json", base + ".old")
            self.log(f"  call {self.n} ({what}): its words changed since it was answered; the old answer is {name}.old")
        with open(base + ".md", "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {what}\n\nYou stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the "
                    f"end, as `{name}.json` beside this file.\n\n## System text\n\n{system}\n\n## Message\n\n{message}\n\n## Schema of the answer\n\n"
                    f"```json\n{json.dumps(schema, indent=1)}\n```\n")
        with open(base + ".mark", "w", encoding="utf-8") as f:
            f.write(mark)
        raise Waiting(f"answer {base}.md in {base}.json" + (f" (the last answer, to other words: {name}.old)" if os.path.exists(base + ".old") else ""))


def stand_in(rn, desk, log):
    """A researcher whose every call goes to the desk, and run.py's own ask_json turned to it."""

    class Stand(rn.Careful):
        def __init__(self):      # no client is made, no key is read
            self.client = type("C", (), {"messages": NoClient()})()
            self.model, self.price, self.max_usd, self.log = "a session standing in for the model", (0, 0), 1e9, log
            self.cost, self.calls, self.searches = 0.0, 0, 0
            self.sources, self.erw = {}, []

        def guard(self, stage):
            pass

        def charge(self, *a, **k):
            raise RuntimeError("nothing is charged in this run")

        def research(self, what, system, prompt, *a, **k):
            log(f"  {what}: no search is made in this run")
            return ""

        def structure(self, what, system, notes, schema, model=None):
            self.calls += 1
            message = (f"Research notes (bracketed ids are the sources each passage cites):\n{notes}\n\nNumbered web sources (id, title, URL, the passages "
                       f"cited from each):\n{self.source_list()}\n\nWarehouse sources (id, tool, table, result):\n{self.erw_list()}\n\n{system}")
            return desk.answer(what, rn.tb.STRUCT_SYSTEM + rn.tb.VOICE_NOTE, message, schema)

    def ask(r, what, system, user, schema, model=None, max_tokens=8000):
        if what.startswith(SKIP):
            raise RuntimeError("the small call for the series' words is not made in this run")
        r.calls += 1
        return desk.answer(what, system, user, schema)

    rn.ask_json = rn.ev.ask_json = ask
    # these are caught by the run and turned into "the call failed": a waiting answer is not a failure
    return Stand()


@contextlib.contextmanager
def no_keys():
    held = {k: os.environ.pop(k) for k in list(os.environ) if "ANTHROPIC" in k}
    try:
        yield
    finally:
        os.environ.update(held)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thesis Builder: a run with a session standing in for the model (USD 0)")
    ap.add_argument("--niche", required=True)
    ap.add_argument("--geo", default="United States")
    ap.add_argument("--work", required=True)
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--events-from", default=None)
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args(argv)
    os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
    os.makedirs(a.work, exist_ok=True)
    lines = []

    def finish(code, said):
        lines.append(said)
        with open(os.path.join(a.work, "log.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(str(x) for x in lines) + "\n")
        print(said)
        return code

    with no_keys():
        sys.path.insert(0, HERE)
        import run as rn
        rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)
        desk = Desk(a.work, a.keep, lines.append)
        r = stand_in(rn, desk, lines.append)
        waiting = []
        answer = desk.answer

        def noted(*x, **k):      # a call inside a try of the run's own still stops the run
            if waiting:
                raise waiting[0]
            try:
                return answer(*x, **k)
            except Waiting as exc:
                waiting.append(exc)
                raise
        desk.answer = noted
        try:
            report, request, key, state = rn.execute_market(r, "standin", a.niche, "", a.geo, lines.append, events_from=a.events_from)
        except Waiting as exc:
            return finish(3, f"WAITING: {exc}")
        except rn.Refused as exc:
            return finish(4, f"REFUSED: {exc}")
        except Exception as exc:      # noqa: BLE001  the reason is printed whole
            if waiting:
                return finish(3, f"WAITING: {waiting[0]}")
            import traceback
            return finish(1, "FAILED: " + traceback.format_exc()[-3000:])
        if waiting:
            return finish(3, f"WAITING: {waiting[0]}")
    path = os.path.join(a.work, "state.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(dict(state, report=report), f, default=str)
    got = subprocess.run([sys.executable, os.path.join(ROOT, "runs", "c905", "dump.py"), path], capture_output=True, text=True, encoding="utf-8")
    if got.returncode:
        return finish(1, "FAILED: the report could not be printed: " + got.stderr[-800:])
    with open(os.path.join(a.work, "report.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(got.stdout.replace(chr(0x2014), "-"))
    return finish(0, f"DONE {dt.datetime.now(dt.timezone.utc):%H:%M}: {r.calls} calls answered; {len(report['incumbents']['players'])} companies, "
                     f"{len(report['timing']['changed'])} events, {sum(1 for t in report['trends'] if t.get('series'))} charts; {os.path.join(a.work, 'report.md')}")


if __name__ == "__main__":
    sys.exit(main())
