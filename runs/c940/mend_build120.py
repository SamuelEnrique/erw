"""Chain 940 (session 26023), mend 120: a chain 900 deck row that reads not stated takes the stage of the generic
reader's copy of the same document and MW when that copy's stage word is in its own measure words (Exelon's deck of
12 February 2025: "Grew large load pipeline by over 2.5x from 6+ GW to 17+ GW", which chain 900's reader read as
"anticipated large load customer growth"), as within one reader a copy with no stage words is a repeat of the copy
given its stage."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
s = open(P, encoding="utf-8").read()
EDITS = [("""def nwe_rows(par, ops, ul):""", '''def staged_copy(x):
    """session 26023 (mend 120): the stage a generic row dropped for chain 900's copy offers it: its status and stage
    words when the stage word is in the figure's own measure words, else None."""
    w = x.get("x_stage_words", "").strip().lower()
    m = x.get("x_measure_words", "")
    if x["status"] in ("not stated", "none named") or not w or m.startswith("(continues") or w not in m.lower():
        return None  # a copy that continues the figure before it takes that figure's words, not its own
    return x["status"], x["x_stage_words"]


def take_staged_copy(x, staged):
    """session 26023 (mend 120): a chain 900 row read not stated takes the stage of a staged generic copy of the same
    document and MW (one stage only; two copies that disagree give none)."""
    got = staged.get((x["source_url"], float(x["mw"]))) if x["status"] == "not stated" and x["mw"] else None
    if got and len(got) == 1:
        (x["status"], x["x_stage_words"]), = got
        x["x_stage_basis"] = "another sentence of the same document, as the generic reader reads it"
        return True
    return False


def nwe_rows(par, ops, ul):'''),
("""    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900's deck readers took
""", """    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900's deck readers took
    staged900 = {}  # session 26023 (mend 120): (url, MW) -> the stages the dropped generic copies give in their own words
"""),
("""            if x["x_slug"] == "northwestern" or (x["source_url"], float(x["mw"])) in taken900:
""", """            if x["x_slug"] != "northwestern" and (x["source_url"], float(x["mw"])) in taken900 and staged_copy(x):
                staged900.setdefault((x["source_url"], float(x["mw"])), set()).add(staged_copy(x))  # mend 120
            if x["x_slug"] == "northwestern" or (x["source_url"], float(x["mw"])) in taken900:
"""),
("""    for f in (exelon_rows, fe_rows):
        rs, sk = f(par)
""", """    for f in (exelon_rows, fe_rows):
        rs, sk = f(par)
        own = {(x["source_url"], float(x["mw"])) for x in rs if x["mw"] and x["status"] != "not stated"}
        for x in rs:  # mend 120, where chain 900's reader gives that document and MW no stage of its own
            if x["mw"] and (x["source_url"], float(x["mw"])) not in own:
                take_staged_copy(x, staged900)
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 120 written")
