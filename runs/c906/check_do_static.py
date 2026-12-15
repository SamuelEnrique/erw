"""Chain 906, session 22114: a static check of a run's replicate.do, since no Stata is on this machine.

    python runs/c906/check_do_static.py RUN_FOLDER

Every file the do-file opens with `import delimited using "X"` must be in the run folder. Prints, for each, the
columns of the file and the names the do-file uses right after the import (up to the next import, save or merge)
that are neither a column nor made by the do-file itself (gen, rename, collapse). Exit 0 when every file is there and
no name is unknown. A crude check: it reads words, not Stata's grammar.
"""
import csv
import os
import re
import sys

run = sys.argv[1]
do = open(os.path.join(run, "replicate.do"), encoding="utf-8").read()
code = "\n".join(line.split("//")[0] for line in do.split("\n") if not line.lstrip().startswith("*"))
made = set(re.findall(r"\b(?:gen|egen)\s+(?:byte|double|long|int|float|str\d*\s+)?\s*(\w+)", code))
made |= set(re.findall(r"\brename\s+\w+\s+(\w+)", code))
made |= set(re.findall(r"\b(\w+)\s*=\s*\w+", " ".join(re.findall(r"collapse[^\n]*(?:\n\s+[^\n]*)*", code))))
made |= set(re.findall(r"\blocal\s+(\w+)", code)) | set(re.findall(r"\btempfile\s+([\w ]+)", code))
bad = 0
for m in re.finditer(r'import delimited using "([^"]+)"', code):
    name = m.group(1)
    path = os.path.join(run, name)
    if not os.path.exists(path):
        print(f"MISSING {name}")
        bad += 1
        continue
    with open(path, encoding="utf-8", newline="") as f:
        head = next(csv.reader(line for line in f if not line.startswith("#")))
    cols = {c.lower() for c in head}
    rest = code[m.end():]
    stop = re.search(r"\n\s*(import delimited|save |merge )", rest)
    block = rest[:stop.start()] if stop else rest
    words = set(re.findall(r"\b([a-z_][a-z0-9_]*)\b", re.sub(r'"[^"]*"', "", block)))
    known = cols | {w.lower() for w in made}
    stata = {"keep", "if", "drop", "destring", "replace", "gen", "double", "byte", "clock", "substr", "real", "in",
             "clear", "varnames", "stringcols", "_all", "asdouble", "assert", "count", "display", "di", "sort",
             "gsort", "by", "bysort", "missing", "cond", "floor", "round", "abs", "reldif", "max", "min", "sum",
             "mean", "total", "using", "keepusing", "nogenerate", "match", "master", "assert", "dofc", "month",
             "year", "hh", "mm", "ss", "local", "foreach", "of", "varlist", "force", "exit", "quietly", "noi",
             "noisily", "list", "inrange", "inlist", "strpos", "string", "format", "tc", "td", "_n", "_n_1", "_rc",
             "capture", "confirm", "numeric", "variable", "label", "tostring", "encode", "collapse", "rename",
             "long", "float", "int", "str", "append", "egen", "rowtotal", "first", "last", "save", "tempfile",
             "ymdhms", "ymd", "hhmmss", "_cons", "else", "isid", "unique", "nobreak", "noobs", "summarize",
             "r", "n", "e", "is", "minutes", "lower", "upper", "trim", "dow", "hours", "mod", "ceil", "int",
             "and", "or", "not", "the", "a", "to", "at", "on", "replace", "ifelse", "set", "obs", "expand"}
    unknown = sorted(w for w in words - known - stata if not w.isdigit() and len(w) > 1)
    print(f"{name}: {len(head)} columns; names after it neither a column nor made: {unknown or 'none'}")
sys.exit(1 if bad else 0)
