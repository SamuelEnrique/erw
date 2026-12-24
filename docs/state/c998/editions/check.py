"""Chain 998 (session 42110): a short edition against the store.

    check.py NAME.md [NAME.md ...]     run from anywhere; exit 0 when clean

1. every id in the text is in sources5.json (or a table T3 to T8 of the report) and has its line under ## Sources, with the store's address; no line stands there unused
2. every figure of a sentence, or of a table's row, stands with one of the ids beside it: in the report's own line that cites the id, in the store's claims or quoted words for it, or in NAME_sums.md when the line is marked [a]
3. no address on a closed host, no em dash, no named grid operator that may give no figure, at most 14 words in a table's cell, at most five tables
What the script cannot judge (a wrong state, a word too strong) is the second reader's. No model call."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AG = os.path.join(HERE, "..", "agent", "aipower")
sys.path.insert(0, os.path.join(HERE, ".."))
import closed  # noqa: E402

IDS = re.compile(r"\[((?:a|[ST]\d+)(?:, (?:a|[ST]\d+))*)\]")
FIG = re.compile(r"\d[\d,]*(?:\.\d+)?")
SMALL = {str(i) for i in range(0, 13)}


def read(p):
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read()


def ids(s):
    out = {i for m in IDS.findall(s) for i in m.split(", ")}
    if s.lstrip().startswith("|"):      # a row's source cell carries its ids without brackets
        out |= set(re.findall(r"\b[ST]\d+\b", s))
    return out


def figs(s):
    s = IDS.sub(" ", s)
    s = re.sub(r"\b[ST]\d+\b", " ", s)
    s = re.sub(r"\((?:section|annex)[^)]*\)|\bsections? [\d., and]+", " ", s)
    s = re.sub(r"^\s*\d+\. ", " ", s)
    return {f.rstrip(",").replace(",", "") for f in FIG.findall(s)}


def held():
    """id -> the figures the store and the report hold for it."""
    src = json.loads(read(os.path.join(AG, "sources5.json")))
    by = {k: figs(" ".join([*v.get("claims", []), *[x or "" for x in v.get("said", [])], v.get("title") or ""])) for k, v in src.items()}
    rep = read(os.path.join(AG, "aipower_v4_after.md"))
    body = rep.split("## References")[0]
    head = []
    for line in body.split("\n"):
        if line.startswith("|"):
            head.append(line)
        else:
            head = []
        fs = figs(line) | (figs(head[0]) if head else set())
        for i in ids(line):
            by.setdefault(i, set()).update(fs)
    for store in ("store4.md", "startups4.md", "funders4.md", "store5.md"):
        for line in read(os.path.join(AG, store)).split("\n"):
            for i in set(re.findall(r"\b[ST]\d+\b", line)):
                by.setdefault(i, set()).update(figs(line))
    urls = {k: v["url"] for k, v in src.items()}
    for i, u in re.findall(r"(?m)^- (T\d+)\. .*?(https?://\S+)", rep):
        urls[i] = u
    return by, urls


def one(p, by, urls):
    bad, md = [], read(p)
    body, _, tail = md.partition("## Sources")
    sums = figs(read(re.sub(r"\.md$", "_sums.md", p)))
    used = set().union(*(ids(x) for x in body.split("\n"))) - {"a"}
    lines = {m.group(1): m.group(2) for m in re.finditer(r"(?m)^(?:- )?([ST]\d+)\.? (.*)$", tail)}
    for i in sorted(used - set(urls)):
        bad.append(f"{i}: not in the store")
    for i in sorted(used - set(lines)):
        bad.append(f"{i}: used and not listed under Sources")
    for i in sorted(set(lines) - used):
        bad.append(f"{i}: listed and not used")
    for i, s in lines.items():
        if i in urls and urls[i].rstrip("/") not in s.replace("/ ", " ") and urls[i] not in s:
            bad.append(f"{i}: its line does not carry the store's address {urls[i][:90]}")
    for u in re.findall(r"https?://[^\s)>\]|\"]+", md):
        if closed.shut(u):
            bad.append(f"closed host: {u[:90]}")
    if chr(0x2014) in md or chr(0x2013) in md:
        bad.append("a long dash")
    for m in re.finditer(r"\b(PJM|MISO|NYISO|ISO-NE|ISO New England|SPP)\b", md):
        bad.append(f"names {m.group(1)}: check that no figure of its own stands here")
    tables, row0 = 0, None
    for n, line in enumerate(body.split("\n"), 1):
        if line.startswith("|"):
            if row0 is None:
                tables, row0 = tables + 1, line
            for c in line.strip().strip("|").split("|"):
                if len(IDS.sub("", c).split()) > 14:
                    bad.append(f"line {n}: a cell of {len(c.split())} words: {c.strip()[:70]}")
            parts, whole = [line], line
        else:
            row0 = None
            whole = line
            parts = re.split(r"(?<=[.;:?])\s+(?=[A-Z*\"])", line)
        all_ids = ids(whole)
        for s in parts:
            fs = {f for f in figs(s) if f not in SMALL and not re.fullmatch(r"20[0-4]\d", f)}
            if not fs or line.startswith("#") or n < 4:
                continue
            here = ids(s) or all_ids
            if not here:
                bad.append(f"line {n}: figures with no source: {', '.join(sorted(fs))} in: {s.strip()[:110]}")
                continue
            ok = set().union(*(by.get(i, set()) for i in here if i != "a")) | (sums if "a" in here else set())
            miss = sorted(f for f in fs if f not in ok and f.rstrip("0").rstrip(".") not in ok)
            if miss:
                bad.append(f"line {n}: not found with {', '.join(sorted(here))}: {', '.join(miss)} in: {s.strip()[:110]}")
    if tables > 5:
        bad.append(f"{tables} tables")
    print(f"{os.path.basename(p)}: {len(body.split())} words, {len(used)} sources, {tables} tables, {len(bad)} to look at")
    for b in bad:
        print("  -", b)
    return bool(bad)


if __name__ == "__main__":
    b, u = held()
    sys.exit(1 if [1 for q in sys.argv[1:] if one(q, b, u)] else 0)
