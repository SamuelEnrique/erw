#!/usr/bin/env python3
"""Thesis Builder: one public page read by the rules, its text kept, so that a store's cell can be checked against it
(chain 975, session 31000, 21 December 2026). INTERNAL.

Energy Research Warehouse (ERW). A cell of a niche's company list or year list that is filled by hand (a session
standing in for the model) names its page, the passage and the day read. This command is the only way such a page is
read, by the filler and by the second reader alike:

    python warehouse/thesis/read_page.py URL [--find WORDS] [--chars N] [--from N]     the page's text
    python warehouse/thesis/read_page.py --check URL --said "the passage"              exit 0 when the words stand in it

It keeps the rules of pages.py (one plain GET, the ERW's user agent, robots.txt read first, never a paused publisher or a
licensed database, redirects followed by hand with every check again) and adds three:

  * a robots file that shuts Anthropic's agents out by name (ClaudeBot, anthropic-ai, Claude-Web, Claude-User,
    Claude-SearchBot) is a refusal, whatever it says to others: a session that reads for the store is such an agent;
  * sec.gov is asked with the owner's contact string (SEC_USER_AGENT of the main checkout's .env, his ruling of 26
    November 2026), never printed and never written; without it the page is refused;
  * several readers share one clock a host (a lock folder), so that two of them never ask one host at once.

A page's text goes to runs/c975/pages/ (ignored by git: the publishers' words are not republished), named by the
address's hash, with its record (address, final address, day, status, sha256). A page read once is not asked again the
same day unless --again. Refusals are kept in refused.jsonl: the list of sources that need permission.

Exit 0 read (or the passage stands), 1 refused or not read (or the passage does not stand), 2 bad input. No model call.
"""

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import sys
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STORE = os.environ.get("THESIS_PAGES_DIR") or os.path.join(ROOT, "runs", "c975", "pages")
OURS = ("claudebot", "anthropic-ai", "claude-web", "claude-user", "claude-searchbot")
MAX_BYTES = 12_000_000
_spec = importlib.util.spec_from_file_location("erw_thesis_pages_reader", os.path.join(HERE, "pages.py"))
pg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pg)


def today():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")


def key_of(url):
    return hashlib.sha256(url.split("#", 1)[0].encode("utf-8")).hexdigest()[:20]


def flat(t):
    """A text for comparison: one space between words, and one form of quote, dash and space."""
    t = (t or "").replace("\u00a0", " ").replace("\u202f", " ").replace("\u2009", " ").replace("\u200b", "").replace("\u00ad", "")
    t = re.sub("[\u2018\u2019\u201b\u02bc]", "'", t)
    t = re.sub("[\u201c\u201d\u201e]", '"', t)
    t = re.sub("[\u2010-\u2015\u2212]", "-", t)
    return re.sub(r"\s+", " ", t).strip()


def stands(said, text):
    """Whether a passage stands in a text. Three dots join parts that stand in the text in that order."""
    text, at = flat(text).lower(), 0
    parts = [p for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", flat(said).lower()) if p.strip()]
    if not parts:
        return False
    for p in parts:
        i = text.find(p, at)
        if i < 0:
            return False
        at = i + len(p)
    return True


def shuts_us_out(robots, url):
    """The name of an Anthropic agent the robots file disallows for this address, or ""."""
    groups, agents, in_rules = {}, [], False
    for raw in (robots or "").splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = (x.strip() for x in line.split(":", 1))
        k = k.lower()
        if k == "user-agent":
            if in_rules:
                agents, in_rules = [], False
            agents.append(v.lower())
        elif k in ("allow", "disallow"):
            in_rules = True
            for a in agents:
                groups.setdefault(a, [])
                if v:
                    groups[a].append([k == "allow", v])
    for a in OURS:
        if a in groups and not pg.robots_allows(groups[a], url):
            return a
    return ""


def sec_agent():
    """The owner's contact string for sec.gov, from the environment or the main checkout's .env. Never printed."""
    v = os.environ.get("SEC_USER_AGENT", "").strip()
    if v:
        return v
    for p in (os.path.join(ROOT, ".env"), os.path.join(ROOT, "..", "erw", ".env")):
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                for line in f:
                    if line.startswith("SEC_USER_AGENT="):
                        return line.split("=", 1)[1].strip().strip("\"'")
    return ""


def is_sec(host):
    return host == "sec.gov" or host.endswith(".sec.gov")


class Turn:
    """One reader at a time a host, and the host's gap kept between two requests, across processes."""

    def __init__(self, host, gap):
        self.dir = os.path.join(STORE, "_hosts")
        os.makedirs(self.dir, exist_ok=True)
        self.lock = os.path.join(self.dir, re.sub(r"[^a-z0-9.-]", "_", host) + ".lock")
        self.last = self.lock[:-5] + ".last"
        self.gap = gap

    def __enter__(self):
        t0 = time.monotonic()
        while True:
            try:
                os.close(os.open(self.lock, os.O_CREAT | os.O_EXCL))
                break
            except (FileExistsError, PermissionError):
                try:
                    if time.time() - os.path.getmtime(self.lock) > 180:      # its reader was closed
                        os.remove(self.lock)
                        continue
                except OSError:
                    pass
                if time.monotonic() - t0 > 170:
                    raise TimeoutError("another reader holds this host")
                time.sleep(0.3)
        try:
            wait = self.gap - (time.time() - os.path.getmtime(self.last))
        except OSError:
            wait = 0
        if wait > 0:
            time.sleep(min(wait, pg.MAX_CRAWL_DELAY))
        return self

    def __exit__(self, *a):
        with open(self.last, "w", encoding="utf-8") as f:
            f.write("")
        try:
            os.remove(self.lock)
        except OSError:
            pass


def ask(url, gap=pg.HOST_GAP, get=None):
    host = pg.host_of(url)
    headers = dict(pg.HEADERS)
    if is_sec(host):
        agent = sec_agent()
        if not agent:
            raise PermissionError("sec.gov needs the owner's contact string, which is not on this machine")
        headers["User-Agent"] = agent
    with Turn(host, gap):
        return (get or pg.transport)(url, headers=headers, timeout=45, max_bytes=MAX_BYTES)


def robots_of(url, get=None):
    """(rules for all agents, the crawl delay, the file's text, why the host is refused or ""). Read once a day a host."""
    origin = pg.origin_of(url)
    path = os.path.join(STORE, "_robots", re.sub(r"[^a-z0-9.-]", "_", origin.split("//", 1)[-1].lower()) + ".json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            rec = json.load(f)
        if rec["day"] == today():
            rules, delay = pg.robots_rules(rec["text"])
            return rules, delay, rec["text"], rec["why"]
    target, text, why = origin + "/robots.txt", "", ""
    try:
        for _ in range(pg.MAX_REDIRECTS + 1):
            status, head, body, _cut = ask(target, get=get)
            if status in (301, 302, 303, 307, 308) and head.get("location"):
                target = urllib.parse.urljoin(target, head["location"])
                if pg.never(target):
                    why = "robots.txt leads to an address never asked"
                    break
                continue
            if status == 200:
                text = body.decode("utf-8", "replace")
                if re.match(r"\s*<(?:!doctype|html)", text, re.I):      # a page in place of the file: no rules given
                    text = ""
            elif status in (404, 410):
                text = ""
            else:
                why = f"robots.txt cannot be read (HTTP {status})"
            break
        else:
            why = "robots.txt redirects without end"
    except PermissionError as exc:
        why = str(exc)
    except Exception as exc:
        why = f"robots.txt cannot be read ({type(exc).__name__})"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"day": today(), "origin": origin, "text": text, "why": why}, f)
    rules, delay = pg.robots_rules(text)
    return rules, delay, text, why


def read(url, again=False, get=None):
    """The page's record: {"url", "final_url", "day", "status", "ok", "why", "sha256", "text", "vendor"}."""
    url = url.strip().split("#", 1)[0]
    os.makedirs(STORE, exist_ok=True)
    path = os.path.join(STORE, key_of(url) + ".json")
    if os.path.exists(path) and not again:
        with open(path, encoding="utf-8") as f:
            rec = json.load(f)
        if rec["ok"] or rec["day"] == today():
            return rec
    rec = {"url": url, "final_url": url, "day": today(), "status": None, "ok": False, "why": "", "sha256": "", "text": "", "vendor": pg.vendor_of(url) or ""}
    target = url
    try:
        for _ in range(pg.MAX_REDIRECTS + 2):
            why = pg.never(target)
            if why:
                rec["why"] = why
                break
            rules, delay, robots, refused = robots_of(target, get)
            if refused:
                rec["why"] = "not fetched: " + refused
                break
            if not pg.robots_allows(rules, target):
                rec["why"] = "not fetched: robots.txt disallows it"
                break
            named = shuts_us_out(robots, target)
            if named:
                rec["why"] = f"not fetched: robots.txt shuts {named} out by name"
                break
            if (delay or 0) > pg.MAX_CRAWL_DELAY:
                rec["why"] = f"not fetched: robots.txt asks for {delay:.0f} seconds between requests"
                break
            status, head, body, cut = ask(target, max(pg.HOST_GAP, delay or 0), get)
            rec["status"], rec["final_url"] = status, target
            if status in (301, 302, 303, 307, 308) and head.get("location"):
                nxt = urllib.parse.urljoin(target, head["location"]).split("#", 1)[0]
                if pg.to_login(nxt, url):
                    rec["why"] = "leads to a login"
                    break
                target = nxt
                continue
            if status != 200:
                rec["why"] = f"HTTP {status}"
                break
            if cut:
                rec["why"] = f"longer than {MAX_BYTES} bytes"
                break
            text = pg.text_of(head.get("content-type", ""), body)[1]
            rec["sha256"] = hashlib.sha256(body).hexdigest()
            rec["text"], rec["ok"] = text or "", bool((text or "").strip())
            if not rec["ok"]:
                rec["why"] = "no text on the page (" + (head.get("content-type") or "no type given") + ")"
            break
        else:
            rec["why"] = rec["why"] or "redirects without end"
    except Exception as exc:
        rec["why"] = f"not read ({type(exc).__name__}: {str(exc)[:120]})"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False)
    if not rec["ok"]:
        with open(os.path.join(STORE, "refused.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({k: rec[k] for k in ("url", "final_url", "day", "status", "why")}) + "\n")
    return rec


def windows(text, words, width=700, most=8):
    """The parts of a text around each word asked for ("|" between words)."""
    out, end = [], -1
    for m in re.finditer("|".join(re.escape(w.strip()) for w in words.split("|") if w.strip()), text, re.I):
        if m.start() < end:
            continue
        a, end = max(0, m.start() - width // 2), m.end() + width // 2
        out.append(f"[{a}] " + re.sub(r"\s+", " ", text[a:end]))
        if len(out) >= most:
            break
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("url")
    ap.add_argument("--find", default="", help="show only the parts around these words, | between them")
    ap.add_argument("--chars", type=int, default=6000)
    ap.add_argument("--from", dest="start", type=int, default=0)
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--check", action="store_true", help="say whether --said stands in the page")
    ap.add_argument("--said", default="")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not re.match(r"https?://", a.url) or (a.check and not a.said):
        print("an address (http or https) is needed, and --said with --check")
        return 2
    rec = read(a.url, a.again)
    print(f"{rec['url']} | read {rec['day']} | HTTP {rec['status']} | {'ok' if rec['ok'] else 'NOT READ: ' + rec['why']}"
          + (f" | now {rec['final_url']}" if rec["final_url"] != rec["url"] else "") + (f" | VENDOR PAGE ({rec['vendor']}): not a primary page" if rec["vendor"] else "")
          + f" | {len(rec['text'])} characters")
    if not rec["ok"]:
        return 1
    if a.check:
        ok = stands(a.said, rec["text"])
        print("the passage stands in the page" if ok else "the passage does NOT stand in the page")
        return 0 if ok else 1
    if a.find:
        got = windows(rec["text"], a.find)
        print("\n---\n".join(got) if got else f"none of {a.find!r} is on the page")
    else:
        print(rec["text"][a.start:a.start + a.chars])
        if len(rec["text"]) > a.start + a.chars:
            print(f"... ({len(rec['text']) - a.start - a.chars} characters more: --from {a.start + a.chars}, or --find WORDS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
