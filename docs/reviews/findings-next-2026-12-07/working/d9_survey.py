"""Part D, second run (chain 805): a survey of the reading list's reproduce.py files BEFORE any is run.

Reads only: the reading list, each draft's reproduce.py and .csv under docs/findings/, and the names and sizes of
the tables in the data machine's output folder. Prints, for a person to read:
  1. one line a draft: files present, the tables of its command line, their sizes, its imports, and any word that
     could mean a write or a request;
  2. the scripts grouped by shape (string and number literals masked): the first of each shape in full (docstring
     left out), and for every other member the lines that differ.

Run: python d9_survey.py > d9_survey.out 2>&1
"""
import ast
import csv
import hashlib
import os
import re
import sys

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"

RISK = re.compile(r"to_csv|to_parquet|to_excel|to_json|\.write\(|open\([^)]*['\"][wax]b?\+?['\"]|requests|urllib|http|socket|subprocess|os\.|shutil|environ|redivis|supabase|"
                  r"\berw\b|exec\(|eval\(|__import__|importlib|pathlib|tempfile|pickle|glob|remove|unlink|mkdir|rename")
ALLOWED = {"sys", "math", "numpy", "pandas"}


def reading_list():
    lines = [ln for ln in open(LIST, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def strip_doc(src):
    """The source without its module docstring."""
    tree = ast.parse(src)
    if tree.body and isinstance(tree.body[0], ast.Expr) and isinstance(getattr(tree.body[0], "value", None), ast.Constant) and isinstance(tree.body[0].value.value, str):
        a, b = tree.body[0].lineno, tree.body[0].end_lineno
        L = src.splitlines()
        return "\n".join(L[:a - 1] + L[b:])
    return src


def mask(line):
    line = re.sub(r"f?'[^']*'", "S", line)
    line = re.sub(r'f?"[^"]*"', "S", line)
    line = re.sub(r"\b\d+(\.\d+)?(e-?\d+)?\b", "N", line)
    return line


def main():
    R = reading_list()
    print(f"# d9_survey.py: {LIST}: {len(R)} rows; columns {list(R[0].keys())}")
    shapes, info = {}, {}
    sizes = {}
    for r in R:
        o = int(r["order"])
        base = f"{ROOT}/docs/findings/{r['family']}/{r['slug']}"
        have = {e: os.path.exists(base + e) for e in (".md", ".csv", ".reproduce.py", ".reproduce.do")}
        if not have[".reproduce.py"]:
            print(f"{o} {r['family']}/{r['slug']}: NO reproduce.py; files {have}")
            continue
        src = open(base + ".reproduce.py", encoding="utf-8").read()
        first = src.splitlines()[0]
        usage = re.search(r"python \{this file\} (.*)", src)
        tabs = re.findall(r"<([a-z0-9_]+)\.csv>", usage.group(1)) if usage else []
        dots = "..." in (usage.group(1) if usage else "")
        tree = ast.parse(src)
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                imports.add((node.module or "").split(".")[0])
        body = strip_doc(src)
        code = "\n".join(ln for ln in body.splitlines()[1:] if ln.strip())
        risky = sorted(set(m.group(0) for ln in code.splitlines() if not ln.strip().startswith("with open(") for m in RISK.finditer(ln)))
        opens = [ln.strip() for ln in code.splitlines() if "open(" in ln]
        argv = sorted(set(re.findall(r"sys\.argv\[[^\]]*\]", code)))
        for t in tabs:
            p = f"{TABLES}/{t}.csv"
            sizes[t] = os.path.getsize(p) if os.path.exists(p) else None
        key = hashlib.sha1("\n".join(mask(ln) for ln in code.splitlines()).encode()).hexdigest()[:8]
        shapes.setdefault(key, []).append(o)
        info[o] = (r, code, tabs)
        listed = [t.strip() for t in re.split(r"[;,]", r["tables"]) if t.strip()]
        print(f"{o} {r['family']}/{r['slug']} [{r['candidate']}/{r['region']}] shape {key}; lines {len(src.splitlines())}; files ok {all(have.values())}; "
              f"tables {[(t, None if sizes[t] is None else round(sizes[t] / 1e6, 1)) for t in tabs]}{' (and more: ...)' if dots else ''}"
              f"{'' if sorted(set(listed)) == sorted(set(tabs)) or dots else ' LIST SAYS ' + str(listed)}; "
              f"imports {sorted(imports)}{'' if imports <= ALLOWED else ' OTHER IMPORT'}; argv {argv}; opens {opens}; risk words {risky or 'none'}; "
              f"first line: {first[:150]}")
    print(f"\n# shapes: {len(shapes)} over {len(info)} scripts")
    print("# tables and sizes (MB): " + "; ".join(f"{t} {'NOT ON DISK' if s is None else round(s / 1e6, 1)}" for t, s in sorted(sizes.items(), key=lambda x: -(x[1] or 0))))
    for key, members in sorted(shapes.items(), key=lambda kv: kv[1][0]):
        o = members[0]
        r, code, tabs = info[o]
        print(f"\n################ shape {key}: {len(members)} script(s): {members}")
        print(f"#### in full (docstring left out): {o} {r['family']}/{r['slug']}")
        print(code)
        base_lines = code.splitlines()
        for m in members[1:]:
            r2, code2, _ = info[m]
            diff = [(a, b) for a, b in zip(base_lines, code2.splitlines()) if a != b]
            print(f"#### {m} {r2['family']}/{r2['slug']}: {len(diff)} line(s) differ")
            for a, b in diff:
                print(f"    {b.strip()}")


if __name__ == "__main__":
    main()
