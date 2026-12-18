"""Print each kept row of an eye read with its key, and the digest's parts that hold the key.

Since C940-666. Eye read 394 marked a row a Known limit by matching the number of a covers entry
and not its figure as written (Oncor's "19 gigawatts" of 5 November 2026 against the entry
"19 GW" of the same filing, C940-665). The key is the one listed_kinds_digest.py prints for
every entry since C940-663: the figure as written, the filing date, the form, the filer and
the state as read. A row whose key stands in no part is on no list; a row whose key stands
in a part is on that part's list. The read of each row stays the reader's: this script says
only where a key is listed, not what the row's verdict is.

Usage: python -I runs/c940/probe_ids/eye_keys.py runs/c940/eyeN
"""
import csv
import hashlib
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
eye = sys.argv[1]
digest = open("runs/c940/probe_ids/listed_kinds_digest.out", encoding="utf-8").read()
parts = re.split(r"^# ", digest, flags=re.M)
table = "runs/c940/table138/large_load_utility_filings.csv"
rows = {
    t["event_id"]: t
    for t in csv.DictReader(l for l in open(table, encoding="utf-8") if not l.startswith("#"))
}
sentences = {}


def sentence_of(t):
    """The row's sentence from the extract, by its sha1, whitespace made single."""
    slug = t["x_slug"]
    if slug not in sentences:
        sentences[slug] = {}
        for line in open(f"runs/c925/extract/{slug}.jsonl", encoding="utf-8"):
            rec = json.loads(line)
            sentences[slug][hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest()] = rec["sentence"]
    return re.sub(r"\s+", " ", sentences[slug].get(t["x_sentence_sha1"], ""))


def figure_places(t, s):
    """Each place the row's figure as written stands in s, not inside a longer number."""
    # The figure as written may stand with or without a space before its unit ("500MW", C940-680's test),
    # with a "+" after its value ("17+ GW", "130+ GW") and a footnote mark after its unit ("~2,100 MW2"),
    # as C940-687's test found in 23 rows of eye reads 380 to 409.
    fig = re.escape(t["x_value_as_written"].strip()) + r"\+? ?" + re.escape(t["x_unit_as_written"].strip())
    return list(re.finditer(r"(?<![\d.,])" + fig, s))


def words_at(t):
    """Since C940-687: the words around each place the row's figure stands, up to three places.

    Eye read 409's item first described Oncor's 24 GW of 6 August 2024 by the slide's "Current $24B
    capital plan", the end of the printed line cut at 230 characters; the figure's own words,
    "Includes 24 GW demand in the Permian Basin", came after the cut (C940-686). Eye read 404's slip
    had the same cause (C940-679). This prints 90 characters before and 50 after each place, so a
    row is read and described by its own figure's words whatever the cut.
    """
    s = sentence_of(t)
    places = figure_places(t, s)
    if not places:
        return "   at: the figure as written is not in the sentence"
    out = []
    for m in places[:3]:
        a, b = max(0, m.start() - 90), min(len(s), m.end() + 50)
        out.append(("..." if a else "") + s[a:b] + ("..." if b < len(s) else ""))
    more = f" (and {len(places) - 3} more places)" if len(places) > 3 else ""
    return "   at: " + " || ".join(out) + more


def own_status(t, written):
    """Since C940-680: on a slide that lists companies, the status the row's own figure carries.

    Eye read 404 marked NorthWestern's Atlas Power row of 10 November 2025 not sure: the printed
    line, cut at 230 characters, ended on Sabey's "Agreement Status: Letter of Intent + Development
    Agreement", the row before, and Atlas's own status, "Letter of Intent (Existing transmission
    customer)", came after the cut (C940-679). For a sentence holding "Agreement Status:", this
    gives the first status after each place the figure as written stands, so the row's own status
    is printed whatever the cut. Other rows print nothing more.
    """
    s = sentence_of(t)
    if "Agreement Status:" not in s or not written:
        return ""
    found = []
    for m in figure_places(t, s):
        st = re.search(r"Agreement Status: (.*?)(?= ✓| ▪|$)", s[m.end():])
        if st and st.group(1) not in found:
            found.append(st.group(1))
    return " | own status: " + " / ".join(found) if found else " | own status: none after the figure"


for n, k in enumerate(csv.DictReader(open(f"{eye}/kept_60_sample.csv", encoding="utf-8")), 1):
    t = rows[k["event_id"]]
    written = (t["x_value_as_written"] + " " + t["x_unit_as_written"]).strip()
    key = f"{written} ({t['event_date'][:10]} {t['x_form']}, {t['parties']}, {t['x_state'] or 'no state'})"
    # Since C940-675: the key must start where an entry starts, not inside a longer figure. Eye read
    # 401's Oncor "4 GW (2026-11-05 8-K, ...)" was found inside the covers entry "24 GW (2026-11-05 8-K, ...)".
    # An entry starts a covers list ("covers: "), follows "; " in it, or starts a list line ("- ", "- slug: ").
    pattern = re.compile(r"(?:^- |^- [a-z]+: |covers: |; )" + re.escape(key), re.M)
    where = [p.split("\n", 1)[0] for p in parts if pattern.search(p)]
    print(f"K{n} {key} -> {'; '.join(where) if where else 'on no list'}{own_status(t, written)}")
    print(words_at(t))
