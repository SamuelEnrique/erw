"""Part D, fourth run (chain 805): a survey of the three new drafts BEFORE any is run.

Reads only: the list, d9_result.csv and d13_result.csv (for the slugs already run), each draft's reproduce.py and
.csv under docs/findings/, and the names and sizes of the tables. For a held area draft (d16_spec.held) the
sentence, the script's comment lines and the .csv's values are NOT printed: only the code, the years, the counts
of observations and the full_year flags.

Run: python d16_survey.py > d16_survey.out 2>&1
"""
import ast
import csv
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402
from d13_survey import ALLOWED, LIMIT, RISK, code_of, shape_of  # noqa: E402


def main():
    R = S.reading_list()
    print(f"# d16_survey.py: {S.LIST}: {len(R)} rows; distinct slugs {len(set(r['slug'] for r in R))}")
    done = {}
    for name in ("d9_result.csv", "d13_result.csv"):
        for r in csv.DictReader(S.no_hash_lines(f"{S.PARTD}/{name}")):
            done[r["slug"]] = name
    in_list = {r["slug"] for r in R}
    print(f"# slugs already run: {len(done)} (d9 {sum(1 for v in done.values() if v.startswith('d9'))}, d13 {sum(1 for v in done.values() if v.startswith('d13'))}); "
          f"of them still in the list: {len(set(done) & in_list)}; no longer in the list: {sorted(set(done) - in_list)}")
    fresh = [r for r in R if r["slug"] not in done]
    print(f"# rows of the list not yet run: {len(fresh)}: {[(r['order'], r['family'], r['slug']) for r in fresh]}")
    print(f"# the three named by the coordinator are exactly those: {sorted(r['slug'] for r in fresh) == sorted(S.SLUGS)}")
    notes = {}
    for r in R:
        for k in (r.get("notes") or "").split(";"):
            if k:
                notes[k] = notes.get(k, 0) + 1
    print(f"# the list's notes column, counts by word: {notes}")
    print(f"# rows with held_area in notes: {[(r['order'], r['slug']) for r in R if 'held_area' in (r.get('notes') or '')]}")
    old_shapes = {}
    for r in R:
        if r["slug"] in done:
            p = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}.reproduce.py"
            old_shapes.setdefault(shape_of(code_of(open(p, encoding="utf-8").read())), []).append(r["slug"])
    for r in S.the_three():
        held = S.held(r)
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        have = {e: os.path.exists(base + e) for e in (".md", ".csv", ".reproduce.py", ".reproduce.do")}
        src = open(base + ".reproduce.py", encoding="utf-8").read()
        usage = re.search(r"python \{this file\} (.*)", src)
        tabs = re.findall(r"<([a-z0-9_]+)\.csv>", usage.group(1)) if usage else []
        imports = set()
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Import):
                imports |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                imports.add((node.module or "").split(".")[0])
        code = code_of(src)
        risky = sorted(set(m.group(0) for ln in code.splitlines() if not ln.strip().startswith("with open(") for m in RISK.finditer(ln)))
        limits = sorted(set(m.group(0) for ln in code.splitlines() for m in LIMIT.finditer(ln)))
        key = shape_of(code)
        sizes = [(t, round(os.path.getsize(S.table_path(t)) / 1e6, 1) if os.path.exists(S.table_path(t)) else None) for t in tabs]
        print(f"\n== {r['order']} {r['family']}/{r['slug']} [{r['candidate']}/{r['region']}] held area: {'YES (no figure printed)' if held else 'no'}; notes {r.get('notes')!r}; flags {r.get('flags')!r}; license {r.get('license')!r}")
        print(f"shape {key} ({'a shape already read, e.g. ' + old_shapes[key][0] if key in old_shapes else 'A NEW SHAPE'}); lines {len(src.splitlines())}; files ok {all(have.values())}; "
              f"usage: {usage.group(1) if usage else 'none'}; tables {sizes}; the list's tables: {r['tables']}; imports {sorted(imports)}{'' if imports <= ALLOWED else ' OTHER IMPORT'}; "
              f"argv {sorted(set(re.findall(r'sys.argv.[^]]*.', code)))}; risk words {risky or 'none'}; year limits {limits or 'none'}")
        print(f"list: first_year {r['first_year']}, last_year {r['last_year']}, years {r.get('years')}, shape {r.get('shape')}, one_observation_a_year {r.get('one_observation_a_year')!r}")
        if held:
            print("sentence and the script's first line: not printed (held area)")
        else:
            print(f"sentence: {r['sentence']}")
            print(f"first line: {src.splitlines()[0]}")
        print("#### the script (docstring and first line left out" + ("; comment lines not printed" if held else "") + ")")
        for ln in code.splitlines():
            print("[a comment line, not printed]" if held and ln.strip().startswith("#") else ln)
        doc = ast.get_docstring(ast.parse(src)) or ""
        print("#### its docstring: " + (" / ".join(x.strip() for x in doc.splitlines() if x.strip()) if not held else " / ".join(re.sub(r"\d[\d,.]*", "[n]", x.strip()) if "python" not in x else x.strip() for x in doc.splitlines() if x.strip())))
        lines = open(base + ".csv", encoding="utf-8").read().splitlines()
        hd = [ln for ln in lines if ln.startswith("#")]
        rows = list(csv.DictReader([ln for ln in lines if not ln.startswith("#")]))
        comp = next((m.group(1) for m in (re.search(r"Computed (\S+Z)", h) for h in hd) if m), "")
        print(f"#### its .csv: computed {comp}; columns {list(rows[0].keys()) if rows else []}; rows {len(rows)}; "
              + "; ".join(f"{x.get('year')} n={x.get('n_observations')} full={x.get('full_year')}" for x in rows))
        for h in hd:
            if h.startswith("# Rows") or h.startswith("# Tables"):
                print(f"    {h[:300]}")


if __name__ == "__main__":
    main()
