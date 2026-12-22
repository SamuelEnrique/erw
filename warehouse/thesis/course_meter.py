#!/usr/bin/env python3
"""Thesis Builder: what each stage of a report's course took, in tokens and in hours (chain 975, session 31025). INTERNAL.

Energy Research Warehouse (ERW). A session standing in for the model hands each stage's task to an agent, and the session keeps a transcript
of each agent with the tokens of every call. An agent's task is a file of the work folder; the transcript is found by that file's name, so
the meter needs no hand. A stage whose transcript is not found is "not measured", never a guess.

  tokens  "at the end": what the last call of the stage read and wrote together (how chain 995 counted an agent); "written": all the words
          the agent wrote; "read, all calls": every call's input, nearly all of it from the cache
  hours   from the first line of the stage to its last, as the transcript dates them; "waited" from the task's file to its answer
  USD     what those tokens would cost through the API at the prices of warehouse/config/model_prices.yaml for the model named: an estimate,
          nothing was charged

    python warehouse/thesis/course_meter.py WORK [WORK ...]        the table; also written as WORK/meter.md and WORK/meter.json
"""
import datetime as dt
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
AS_MODEL = "claude-opus-5-5"      # the newest model with a price in the file


def transcripts(since, folder=None):
    base = folder or os.environ.get("ERW_TRANSCRIPTS") or os.path.join(os.path.expanduser("~"), ".claude", "projects")
    for pat in ("*/*/subagents/*.jsonl", "*/subagents/*.jsonl", "*.jsonl"):
        for p in glob.glob(os.path.join(base, *pat.split("/"))):
            if os.path.getmtime(p) >= since:
                yield p


def words_of(m):
    c = m.get("content")
    if isinstance(c, str):
        return c
    return "\n".join(x.get("text", "") for x in c or [] if isinstance(x, dict) and x.get("type") == "text")


def stages_of(path, names):
    """{task file: usage} of one transcript. names: the task files looked for, as they are written in a prompt. What comes after a
    message that names a task belongs to it until another is named."""
    out, now, seen = {}, None, {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                x = json.loads(line)
            except ValueError:
                continue
            m = x.get("message") or {}
            if x.get("type") == "user":
                t = words_of(m).replace("\\", "/")
                if t:
                    hit = [n for n in names if n in t]
                    if hit:
                        now = min(hit, key=t.index)
            if now is None:
                continue
            s = out.setdefault(now, {"calls": {}, "first": None, "last": None, "searches": 0, "agent": os.path.basename(path)[:-6]})
            when = x.get("timestamp")
            if when:
                s["first"], s["last"] = min(s["first"] or when, when), max(s["last"] or when, when)
            if x.get("type") == "assistant" and m.get("usage"):
                s["calls"][m.get("id")] = m["usage"]
                s["model"] = m.get("model")
            for c in m.get("content") or [] if isinstance(m.get("content"), list) else []:
                if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "WebSearch" and c.get("id") not in seen:
                    seen[c["id"]] = 1
                    s["searches"] += 1
    return out


def reckoned(s, price=None):
    u = list(s["calls"].values())
    g = lambda k: sum(x.get(k) or 0 for x in u)      # noqa: E731
    all_of = lambda x: sum(x.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))      # noqa: E731
    iso = lambda t: dt.datetime.fromisoformat(t.replace("Z", "+00:00"))      # noqa: E731
    row = {"agent": s["agent"], "model": s.get("model"), "calls": len(u), "searches": s["searches"], "at the end": all_of(u[-1]) if u else 0, "written": g("output_tokens"),
           "fresh": g("input_tokens") + g("cache_creation_input_tokens"), "cached": g("cache_read_input_tokens"),
           "hours": round((iso(s["last"]) - iso(s["first"])).total_seconds() / 3600, 2) if s["first"] else None}
    if price:
        row["usd"] = round((g("input_tokens") * price["input"] + g("cache_creation_input_tokens") * price["cache_write_5m"] + g("cache_read_input_tokens") * price["cache_read"]
                            + g("output_tokens") * price["output"]) / 1e6, 2)
    return row


def price_of(model=AS_MODEL):
    import yaml
    with open(os.path.join(ROOT, "warehouse", "config", "model_prices.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)["models"].get(model)


def measure(work, folder=None):
    """[{stage, ...}] of every task file of a work folder, in the order they were written."""
    tasks = sorted((p for p in glob.glob(os.path.join(work, "**", "*.md"), recursive=True) + glob.glob(os.path.join(work, "**", "sheet*.json"), recursive=True) + glob.glob(os.path.join(work, "**", "*_sheet.json"), recursive=True)
                    if re.search(r"(?:^|/)(?:gather|look|mark|write|mend|read|fill)\d+[a-z]?\.md$|/frame/\d\d_[\w-]+\.md$|sheet\d*\.json$", p.replace("\\", "/"))), key=os.path.getmtime)
    tail = {"/".join(os.path.abspath(p).replace("\\", "/").split("/")[-4:]): p for p in tasks}
    got = {}
    if tasks:
        since = min(map(os.path.getmtime, tasks)) - 60
        for t in transcripts(since, folder):
            for n, s in stages_of(t, list(tail)).items():
                got.setdefault(n, []).append(s)
    price, rows = price_of(), []
    for n, p in tail.items():
        name = os.path.relpath(p, work).replace("\\", "/")
        rows += [dict({"stage": name}, **reckoned(s, price)) for s in got.get(n, [])] or ([] if "sheet" in name else [{"stage": name}])
    return rows


def table(rows):
    k = lambda v: "not measured" if v is None else f"{v:,}"      # noqa: E731
    out = ["| Stage | Tokens at the end | Written | Read, all calls | Searches | Hours | At API prices, USD |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        read = None if "fresh" not in r else r["fresh"] + r["cached"]
        out.append(f"| {r['stage']} | {k(r.get('at the end'))} | {k(r.get('written'))} | {k(read)} | {k(r.get('searches'))} | {k(r.get('hours'))} | {k(r.get('usd'))} |")
    m = [r for r in rows if "fresh" in r]
    out.append(f"| **All {len(m)} measured** | {sum(r['at the end'] for r in m):,} | {sum(r['written'] for r in m):,} | {sum(r['fresh'] + r['cached'] for r in m):,} | "
               f"{sum(r['searches'] for r in m):,} | {sum(r['hours'] or 0 for r in m):,.2f} | {sum(r.get('usd') or 0 for r in m):,.2f} |")
    return "\n".join(out) + f"\n\nNothing was charged. The last column prices the same tokens at {AS_MODEL}'s rates in warehouse/config/model_prices.yaml.\n"


def write(work, folder=None):
    rows = measure(work, folder)
    with open(os.path.join(work, "meter.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rows, f, indent=1)
        f.write("\n")
    with open(os.path.join(work, "meter.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(table(rows))
    return rows


if __name__ == "__main__":
    for w_ in sys.argv[1:]:
        print(w_)
        print(table(write(w_)))
