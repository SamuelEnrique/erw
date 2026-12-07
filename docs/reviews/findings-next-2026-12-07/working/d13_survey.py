"""Part D, third run (chain 805): a survey of the NEW drafts of the reading list BEFORE any is run.

The new drafts are the list's rows whose slug is not in runs/c805/partd/d9_result.csv (matched by slug: the list's
order column was renumbered). Reads only: the list, d9_result.csv, each draft's reproduce.py, .csv and .md under
docs/findings/, and the names and sizes of the tables in the data machine's output folder. Prints:
  1. the list's size, the slugs of d9_result.csv still in it, and the new drafts;
  2. one line a new draft: files, the tables of its command line and their sizes, imports, any word that could
     mean a write or a request, any upper limit on the year, whether its shape is one of the 119 already read;
  3. each shape among the new scripts in full (docstring left out), and for every other member the lines that
     differ;
  4. each new draft's .csv: years, observations and full_year flags.

Run: python d13_survey.py > d13_survey.out 2>&1
"""
import ast
import csv
import hashlib
import os
import re

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"

RISK = re.compile(r"to_csv|to_parquet|to_excel|to_json|\.write\(|open\([^)]*['\"][wax]b?\+?['\"]|requests|urllib|http|socket|subprocess|os\.|shutil|environ|redivis|supabase|"
                  r"\berw\b|exec\(|eval\(|__import__|importlib|pathlib|tempfile|pickle|glob|remove|unlink|mkdir|rename")
LIMIT = re.compile(r"<= ?20\d\d|< ?20\d\d\b|range\(\d{4}, ?\d{4}\)|between\(|iloc\[|\.max\(\)|!= ?20\d\d|tail\(|head\(|\[:-1\]")
HELD = re.compile(r"new york|new england|nyiso|iso-ne|isone|\bmiso\b|midcontinent|\bspp\b|southwest power pool", re.I)
ALLOWED = {"sys", "math", "numpy", "pandas"}


def no_hash_lines(path):
    return [ln for ln in open(path, encoding="utf-8").read().splitlines() if not ln.startswith("#")]


def strip_doc(src):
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


def code_of(src):
    return "\n".join(ln for ln in strip_doc(src).splitlines()[1:] if ln.strip())


def shape_of(code):
    return hashlib.sha1("\n".join(mask(ln) for ln in code.splitlines()).encode()).hexdigest()[:8]


def main():
    R = list(csv.DictReader(no_hash_lines(LIST)))
    head = [ln for ln in open(LIST, encoding="utf-8").read().splitlines() if ln.startswith("#")]
    D9 = list(csv.DictReader(no_hash_lines(PARTD + "/d9_result.csv")))
    old = {r["slug"] for r in D9}
    old_pairs = {(r["family"], r["slug"]) for r in D9}
    slugs = [r["slug"] for r in R]
    print(f"# d13_survey.py: {LIST}: {len(R)} rows, {len(head)} '#' lines; columns {list(R[0].keys())}")
    for h in head:
        print(f"#   list header: {h[:300]}")
    print(f"# slugs in the list: {len(slugs)}, distinct {len(set(slugs))}; d9_result.csv rows {len(D9)}, distinct slugs {len(old)}")
    print(f"# d9 slugs still in the list: {len(old & set(slugs))} of {len(old)}; same family for each: {sum(1 for r in R if (r['family'], r['slug']) in old_pairs)}")
    new = [r for r in R if r["slug"] not in old]
    print(f"# new drafts (slug not in d9_result.csv): {len(new)}; their orders: {[int(r['order']) for r in new]}")
    old_shapes = {}
    for r in R:
        if r["slug"] in old:
            p = f"{ROOT}/docs/findings/{r['family']}/{r['slug']}.reproduce.py"
            old_shapes.setdefault(shape_of(code_of(open(p, encoding="utf-8").read())), []).append(r["slug"])
    print(f"# shapes among the {len(old)} scripts already read: {len(old_shapes)}")
    shapes, info, sizes = {}, {}, {}
    for r in new:
        o = int(r["order"])
        base = f"{ROOT}/docs/findings/{r['family']}/{r['slug']}"
        have = {e: os.path.exists(base + e) for e in (".md", ".csv", ".reproduce.py", ".reproduce.do")}
        if not have[".reproduce.py"]:
            print(f"{o} {r['family']}/{r['slug']}: NO reproduce.py; files {have}")
            continue
        src = open(base + ".reproduce.py", encoding="utf-8").read()
        usage = re.search(r"python \{this file\} (.*)", src)
        tabs = re.findall(r"<([a-z0-9_]+)\.csv>", usage.group(1)) if usage else []
        dots = "..." in (usage.group(1) if usage else "")
        imports = set()
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Import):
                imports |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                imports.add((node.module or "").split(".")[0])
        code = code_of(src)
        risky = sorted(set(m.group(0) for ln in code.splitlines() if not ln.strip().startswith("with open(") for m in RISK.finditer(ln)))
        limits = sorted(set(m.group(0) for ln in code.splitlines() for m in LIMIT.finditer(ln)))
        opens = [ln.strip() for ln in code.splitlines() if "open(" in ln]
        argv = sorted(set(re.findall(r"sys\.argv\[[^\]]*\]", code)))
        for t in tabs:
            p = f"{TABLES}/{t}.csv"
            sizes[t] = os.path.getsize(p) if os.path.exists(p) else None
        key = shape_of(code)
        shapes.setdefault(key, []).append(o)
        info[o] = (r, code, tabs)
        listed = [t.strip() for t in re.split(r"[;,]", r["tables"]) if t.strip()]
        held = HELD.search(r["sentence"] + " " + src)
        print(f"{o} {r['family']}/{r['slug']} [{r['candidate']}/{r['region']}] shape {key} ({'a shape read in D9, e.g. ' + old_shapes[key][0] if key in old_shapes else 'A NEW SHAPE'}); "
              f"lines {len(src.splitlines())}; files ok {all(have.values())}; "
              f"tables {[(t, None if sizes[t] is None else round(sizes[t] / 1e6, 1)) for t in tabs]}{' (and more: ...)' if dots else ''}"
              f"{'' if sorted(set(listed)) == sorted(set(tabs)) or dots else ' LIST SAYS ' + str(listed)}; "
              f"imports {sorted(imports)}{'' if imports <= ALLOWED else ' OTHER IMPORT'}; argv {argv}; opens {opens}; risk words {risky or 'none'}; "
              f"year limits {limits or 'none'}; held grid word {held.group(0) if held else 'none'}; first line: {src.splitlines()[0][:150]}")
        print(f"    list: first_year {r['first_year']}, last_year {r['last_year']}, years {r.get('years')}, shape {r.get('shape')}, break_year {r.get('break_year')}; sentence: {r['sentence']}")
    print(f"\n# shapes: {len(shapes)} over {len(info)} new scripts; new shapes: {[k for k in shapes if k not in old_shapes]}")
    print("# tables and sizes (MB): " + "; ".join(f"{t} {'NOT ON DISK' if s is None else round(s / 1e6, 1)}" for t, s in sorted(sizes.items(), key=lambda x: -(x[1] or 0))))
    for key, members in sorted(shapes.items(), key=lambda kv: kv[1][0]):
        o = members[0]
        r, code, tabs = info[o]
        print(f"\n################ shape {key}: {len(members)} script(s): {members}; {'read in D9' if key in old_shapes else 'NEW'}")
        print(f"#### in full (docstring left out): {o} {r['family']}/{r['slug']}")
        print(code)
        base_lines = code.splitlines()
        for m in members[1:]:
            r2, code2, _ = info[m]
            diff = [(a, b) for a, b in zip(base_lines, code2.splitlines()) if a != b]
            print(f"#### {m} {r2['family']}/{r2['slug']}: {len(diff)} line(s) differ; same count of lines: {len(base_lines) == len(code2.splitlines())}")
            for a, b in diff:
                print(f"    {b.strip()}")
    print("\n# the new drafts' .csv files")
    for o, (r, code, tabs) in sorted(info.items()):
        p = f"{ROOT}/docs/findings/{r['family']}/{r['slug']}.csv"
        lines = open(p, encoding="utf-8").read().splitlines()
        hd = [ln for ln in lines if ln.startswith("#")]
        rows = list(csv.DictReader([ln for ln in lines if not ln.startswith("#")]))
        comp = next((m.group(1) for m in (re.search(r"Computed (\S+Z)", h) for h in hd) if m), "")
        print(f"{o} {r['slug']}: computed {comp}; columns {list(rows[0].keys()) if rows else []}; rows {len(rows)}; "
              + "; ".join(f"{x.get('year')} n={x.get('n_observations')} full={x.get('full_year')}" for x in rows))
        for h in hd:
            if h.startswith("# Rows") or h.startswith("# Tables"):
                print(f"    {h[:260]}")


if __name__ == "__main__":
    main()
