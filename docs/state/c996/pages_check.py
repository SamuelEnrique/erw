"""Chain 996: check a version's pages file against the shape of chain 1002's composed pages.

Usage:
    python docs/state/c996/pages_check.py PAGES.json THESIS.md [--template TEMPLATE.json] [--shape]

The template is origin/wip/c1002-thesis-look:site/data/thesis/next-generation-geothermal.pages.json, saved by
`git show` to runs/c996/c1002_pages.json (the default). What is checked:

1. Shape. Every top-level key of the template is in the file, in the template's order (new keys may follow).
   Under each, every key of the template is present with the same kind of value (text, number, yes or no, list,
   object). A list holds items of the template's kind; a list of lists keeps the template's width; a list of
   objects keeps the template's keys (a key only some of the template's items carry may be absent). An object the
   template keys by a company's or an investor's name (its keys are not fixed words) is checked for the kind of
   its values only: such objects are named in OPEN below.
2. Text. No em dash, no en dash used as a dash between words, none of the barred words of the writer's brief.
3. Ids. Every S, T and R id cited in the file is listed in the thesis's references.
4. Figures. Every number with a decimal point or of four digits or more that stands in the file stands somewhere
   in the thesis (its body, its references or its appendix), so that no figure enters by the pages alone.

Exit 0 when nothing fails. With --shape, only prints the template's shape (to learn the format).
"""
import json
import re
import sys
from pathlib import Path

EM = chr(0x2014)
EN = chr(0x2013)
BARRED = ["the store", "the cells", "the brief", "the second reader", "second-read", "session "]
# objects of the template whose keys are names (of companies, investors, layers), not fixed words
OPEN = {
    "investors.kinds", "startups.groups", "startups.last", "startups.why", "startups.fix",
    "capital.stack.layers",
}


def kind(v):
    if isinstance(v, bool):
        return "yes/no"
    if isinstance(v, (int, float)):
        return "number"
    if isinstance(v, str):
        return "text"
    if isinstance(v, list):
        return "list"
    if isinstance(v, dict):
        return "object"
    return "null"


def compare(t, v, path, fails):
    kt, kv = kind(t), kind(v)
    if kt != kv:
        # a number where the template has a number or text is the one tolerance: none. Report.
        fails.append(f"{path}: the template has {kt}, the file has {kv}")
        return
    if kt == "object":
        if path in OPEN or any(path.startswith(o + ".") for o in OPEN):
            tk = {kind(x) for x in t.values()}
            for k, x in v.items():
                if kind(x) not in tk:
                    fails.append(f"{path}.{k}: a {kind(x)} where the template's values are {sorted(tk)}")
            return
        for k in t:
            if k not in v:
                fails.append(f"{path}.{k}: missing")
            else:
                compare(t[k], v[k], f"{path}.{k}" if path else k, fails)
    elif kt == "list":
        if not t or not v:
            return
        tkinds = {kind(x) for x in t}
        for i, x in enumerate(v):
            if kind(x) not in tkinds:
                fails.append(f"{path}[{i}]: a {kind(x)} where the template's items are {sorted(tkinds)}")
        if tkinds == {"list"}:
            widths = {len(x) for x in t}
            for i, x in enumerate(v):
                if isinstance(x, list) and len(x) not in widths:
                    fails.append(f"{path}[{i}]: {len(x)} parts where the template's rows have {sorted(widths)}")
        if tkinds == {"object"}:
            always = set(t[0])
            for x in t:
                always &= set(x)
            allk = set()
            for x in t:
                allk |= set(x)
            for i, x in enumerate(v):
                if not isinstance(x, dict):
                    continue
                for k in always:
                    if k not in x:
                        fails.append(f"{path}[{i}].{k}: missing")
                for k in x:
                    if k not in allk:
                        fails.append(f"{path}[{i}].{k}: a key the template's items do not have")


def strings(v, path=""):
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from strings(x, f"{path}[{i}]")
    elif isinstance(v, dict):
        for k, x in v.items():
            yield f"{path}.{k}" if path else k, k
            yield from strings(x, f"{path}.{k}" if path else k)


def shape(o, d=0, key="", maxd=3):
    pad = "  " * d
    if isinstance(o, dict):
        print(f"{pad}{key}object, {len(o)} keys")
        if d < maxd:
            for k, v in o.items():
                shape(v, d + 1, k + ": ", maxd)
    elif isinstance(o, list):
        ks = sorted({kind(x) for x in o})
        w = sorted({len(x) for x in o if isinstance(x, list)})
        print(f"{pad}{key}list of {len(o)} {ks}{' width ' + str(w) if w else ''}")
        if o and isinstance(o[0], dict) and d < maxd:
            shape(o[0], d + 1, "[0] ", maxd)
    else:
        s = str(o)
        print(f"{pad}{key}{kind(o)}: {s[:90]}{'...' if len(s) > 90 else ''}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    template = Path("runs/c996/c1002_pages.json")
    if "--template" in sys.argv:
        template = Path(sys.argv[sys.argv.index("--template") + 1])
        args = [a for a in args if a != str(template)]
    t = json.loads(template.read_text(encoding="utf-8"))
    if "--shape" in sys.argv:
        shape(t)
        return 0
    pages_path, thesis_path = Path(args[0]), Path(args[1])
    v = json.loads(pages_path.read_text(encoding="utf-8"))
    thesis = thesis_path.read_text(encoding="utf-8")
    fails = []

    # 1. shape
    tk, vk = list(t), list(v)
    if [k for k in vk if k in t] != tk:
        missing = [k for k in tk if k not in v]
        if missing:
            fails.append(f"top-level keys missing: {missing}")
        else:
            fails.append("top-level keys are not in the template's order")
    for k in tk:
        if k in v:
            compare(t[k], v[k], k, fails)
    new_keys = [k for k in vk if k not in t]

    # 2. text
    n_text = 0
    for path, s in strings(v):
        n_text += 1
        if EM in s:
            fails.append(f"{path}: an em dash")
        if re.search(r"\w " + EN + r" \w", s):
            fails.append(f"{path}: an en dash between words")
        low = s.lower()
        for b in BARRED:
            if b in low and path != "about":
                fails.append(f"{path}: the barred word '{b.strip()}'")

    # 3. ids
    refs = thesis[thesis.find("## References"):] if "## References" in thesis else thesis
    listed = set(re.findall(r"\b([STR]\d{1,3})\b", refs))
    cited = set()
    for path, s in strings(v):
        for block in re.findall(r"\[([^\]]+)\]", s):
            cited |= set(re.findall(r"\b([STR]\d{1,3})\b", block))
    for i in sorted(cited - listed, key=lambda x: (x[0], int(x[1:]))):
        fails.append(f"id {i} is cited in the pages and not listed in the thesis's references")

    # 4. figures
    def numbers(text):
        out = set()
        for m in re.findall(r"(?<![\w.])\d[\d,]*\.\d+|(?<![\w.,])\d{1,3}(?:,\d{3})+|(?<![\w.,])\d{4,}", text):
            out.add(m.replace(",", ""))
        return out

    have = numbers(thesis)
    years = {str(y) for y in range(1990, 2051)}
    stray = {}
    for path, s in strings(v):
        if path == "about":
            continue
        for n in numbers(s):
            if n in years or n in have:
                continue
            # a figure the thesis prints with more or fewer zeros after the point
            if any(n.rstrip("0").rstrip(".") == h.rstrip("0").rstrip(".") for h in have if "." in h or "." in n):
                continue
            stray.setdefault(n, path)
    for n, path in sorted(stray.items()):
        fails.append(f"figure {n} at {path} stands nowhere in the thesis")

    print(f"{pages_path.name}: {len(vk)} top-level keys ({len(new_keys)} new: {new_keys}), {n_text} texts, "
          f"{len(cited)} ids cited, {len(fails)} fails")
    for f in fails[:200]:
        print("FAIL", f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
